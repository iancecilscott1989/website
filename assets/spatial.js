/* Ian Cecil Scott — the 16.1 room in 3D (Research page).
   Reads the room and the works from <script id="spx-data">, draws the Black Box Theatre with its sixteen
   loudspeakers, and moves the instruments to their places when a work is chosen.
   Needs three.js r128 and OrbitControls (assets/vendor). Renders only when something changes. */
(function () {
  const root = document.getElementById("spatial");
  const dataEl = document.getElementById("spx-data");
  const canvas = root && root.querySelector(".spx-canvas");
  if (!root || !dataEl || !canvas || !window.THREE || !THREE.OrbitControls) return;
  root.classList.add("spx-on"); /* hides the still plan used when scripts are off */
  const DATA = JSON.parse(dataEl.textContent);
  const ROOM = DATA.room, PRESETS = DATA.presets.filter(p => p.ready);
  const reduce = matchMedia("(prefers-reduced-motion: reduce)").matches;
  const H = ROOM.speaker_height || 2.5;

  /* colours come from the site's own variables, so the room follows light and dark mode */
  const probe = document.createElement("span");
  probe.style.display = "none"; root.appendChild(probe);
  function cssColor(v) { probe.style.color = `var(${v})`; return getComputedStyle(probe).color; }
  let C = {};
  function readColors() { C = { ink: cssColor("--ink"), ink2: cssColor("--ink2"), line: cssColor("--line"), accent: cssColor("--accent"), red: cssColor("--red"), bg: cssColor("--lowest"), low: cssColor("--low"), outline: cssColor("--outline") }; }
  /* instrument families: one colour each, the same as the legend under the room */
  const FAM = { strings: 0xD85A30, woodwinds: 0x1D9E75, brass: 0xBA7517, percussion: 0x7F77DD, voice: 0xD4537E };

  /* renderer, camera, controls */
  const renderer = new THREE.WebGLRenderer({ canvas, antialias: true, alpha: true });
  renderer.setPixelRatio(Math.min(devicePixelRatio, 2));
  const scene = new THREE.Scene();
  const camera = new THREE.PerspectiveCamera(40, 1, 0.1, 200);
  scene.add(new THREE.HemisphereLight(0xffffff, 0x777777, 0.72));
  const sun = new THREE.DirectionalLight(0xffffff, 0.38); sun.position.set(6, 14, 9); scene.add(sun);
  const controls = new THREE.OrbitControls(camera, canvas);
  controls.enablePan = false; controls.enableZoom = false; controls.enableDamping = false;
  controls.target.set(0, 1.2, 0.6);
  controls.maxPolarAngle = Math.PI / 2 - 0.02;
  canvas.style.touchAction = "pan-y"; /* vertical swipes scroll the page, horizontal drags turn the room */
  const VIEWS = { "3d": [10, 9.5, 16], top: [0, 27, 1.001], side: [22, 3, 1] };
  function setView(v) { const p = VIEWS[v]; camera.position.set(p[0], p[1], p[2]); controls.target.set(0, 1.2, 0.6); controls.update(); render(); }

  let pending = false;
  function render() { if (pending) return; pending = true; requestAnimationFrame(() => { pending = false; renderer.render(scene, camera); }); }
  controls.addEventListener("change", render);

  function resize() {
    const w = canvas.clientWidth, h = canvas.clientHeight;
    if (!w || !h) return;
    renderer.setSize(w, h, false); camera.aspect = w / h;
    camera.fov = camera.aspect < 1 ? 54 : 40; /* narrow screens: wider lens so the whole room fits */
    camera.updateProjectionMatrix(); render();
  }
  new ResizeObserver(resize).observe(canvas);

  /* small helpers */
  const V = (x, y, z) => new THREE.Vector3(x, y, z);
  function line(points, color, opacity) {
    const m = new THREE.LineBasicMaterial({ color, transparent: opacity < 1, opacity });
    return new THREE.Line(new THREE.BufferGeometry().setFromPoints(points), m);
  }
  function textSprite(txt, color, h, weight) {
    const c = document.createElement("canvas"), x = c.getContext("2d");
    const font = `${weight || 500} 48px "Spline Sans Mono", ui-monospace, monospace`;
    x.font = font; const w = Math.ceil(x.measureText(txt).width) + 16;
    c.width = w; c.height = 64; x.font = font; x.fillStyle = color; x.textBaseline = "middle"; x.textAlign = "center";
    x.fillText(txt, w / 2, 34);
    const t = new THREE.CanvasTexture(c); t.anisotropy = 4;
    const s = new THREE.Sprite(new THREE.SpriteMaterial({ map: t, transparent: true, depthWrite: false }));
    s.scale.set(h * w / 64, h, 1); return s;
  }
  const solid = (c, o) => new THREE.MeshLambertMaterial({ color: c, transparent: o < 1, opacity: o === undefined ? 1 : o });
  function box(w, h, d, mat, x, y, z) { const m = new THREE.Mesh(new THREE.BoxGeometry(w, h, d), mat); m.position.set(x, y, z); return m; }

  /* the room: floor outline, 1 m grid, loudspeakers on the catwalk supports, the ring that joins them, the listener */
  const roomGroup = new THREE.Group(); scene.add(roomGroup);
  const ORDER = [1, 2, 4, 6, 8, 10, 12, 14, 16, 15, 13, 11, 9, 7, 5, 3, 1];
  const SPK = {}; ROOM.speakers.forEach(s => SPK[s.n] = s.xz);
  function buildRoom() {
    roomGroup.clear();
    const [x0, z0, x1, z1] = ROOM.outline, W = x1 - x0, D = z1 - z0, cx = (x0 + x1) / 2, cz = (z0 + z1) / 2;
    const CEIL = ROOM.ceiling || 7;
    const dark = document.documentElement.dataset.scheme === "dark";
    /* warm greys so floor, stage, stairs and seats read as solid blocks in both themes */
    const floorMat = solid(dark ? 0x2B2724 : 0xBDB5A8), blockMat = solid(dark ? 0x57514A : 0xF8F5EF), seatMat = solid(dark ? 0x77706A : 0x9A938A, 0.55);
    roomGroup.add(box(W, 0.06, D, floorMat, cx, -0.03, cz));
    for (let x = Math.ceil(x0); x <= x1; x++) roomGroup.add(line([V(x, 0.005, z0), V(x, 0.005, z1)], dark ? 0x3D3833 : 0xA39B8E, 0.9));
    for (let z = Math.ceil(z0); z <= z1; z++) roomGroup.add(line([V(x0, 0.005, z), V(x1, 0.005, z)], dark ? 0x3D3833 : 0xA39B8E, 0.9));
    /* the room as a wire box up to the ceiling */
    const e = new THREE.LineSegments(new THREE.EdgesGeometry(new THREE.BoxGeometry(W, CEIL, D)), new THREE.LineBasicMaterial({ color: C.ink2, transparent: true, opacity: 0.45 }));
    e.position.set(cx, CEIL / 2, cz); roomGroup.add(e);
    /* the two staircases up to the gantry */
    (ROOM.stairs || []).forEach(st => {
      const [a0, b0, a1, b1] = st.rect, n = st.steps, dz = (b1 - b0) / n;
      for (let i = 0; i < n; i++) { const h = (n - i) * st.rise; roomGroup.add(box(a1 - a0, h, dz, blockMat, (a0 + a1) / 2, h / 2, b0 + dz * (i + 0.5))); }
    });
    /* loudspeakers on the catwalk supports, joined by the ring */
    roomGroup.add(line(ORDER.map(n => V(SPK[n][0], H, SPK[n][1])), C.ink2, 0.8));
    const boxMat = solid(0x5E5E5E);
    const coneMat = new THREE.MeshBasicMaterial({ color: C.accent });
    ROOM.speakers.forEach(s => {
      const [x, z] = s.xz;
      roomGroup.add(line([V(x, 0, z), V(x, H, z)], C.ink2, 0.55));
      const b = new THREE.Mesh(new THREE.BoxGeometry(0.3, 0.45, 0.3), boxMat);
      b.position.set(x, H, z); b.lookAt(0, 1.2, 1); roomGroup.add(b);
      const d = new THREE.Mesh(new THREE.CircleGeometry(0.08, 20), new THREE.MeshBasicMaterial({ color: 0x2C2C2C }));
      d.position.set(0, 0.04, 0.151); b.add(d);
      const n = textSprite(String(s.n), C.red, 0.42, 600); n.position.set(x, H + 0.6, z); roomGroup.add(n);
    });
    /* the listener, facing speaker 1 */
    const head = new THREE.Mesh(new THREE.SphereGeometry(0.22, 24, 16), solid(C.accent)); head.position.set(0, 1.2, 0.9); roomGroup.add(head);
    const nose = new THREE.Mesh(new THREE.ConeGeometry(0.09, 0.25, 16), solid(C.accent)); nose.rotation.x = -Math.PI / 2; nose.position.set(0, 1.2, 0.6); roomGroup.add(nose);
  }

  const ease = t => t < .5 ? 4 * t * t * t : 1 - Math.pow(-2 * t + 2, 3) / 2;
  /* retractable seating at the rear (from the section drawing): open = six rising rows with chairs,
     closed = folded into a low block against the rear wall. Each work says which state it uses. */
  const SEAT = ROOM.seating, seatGroup = new THREE.Group(); scene.add(seatGroup);
  let seatOpen = false, seatAnim = null; const rows = [];
  function seatShape(i, open) {
    const [x0, x1] = SEAT.x, n = SEAT.heights.length;
    if (!open) { const [z0, z1] = SEAT.closed.z; return { x: (x0 + x1) / 2, w: x1 - x0, z: (z0 + z1) / 2, d: z1 - z0, h: SEAT.closed.h, chairs: 0 }; }
    const d = SEAT.depth, zb = SEAT.back - (n - 1 - i) * d; /* row 0 is the front, lowest row */
    return { x: (x0 + x1) / 2, w: x1 - x0, z: zb - d / 2, d, h: SEAT.heights[i], chairs: 1 };
  }
  function buildSeating() {
    seatGroup.clear(); rows.length = 0;
    if (!SEAT) return;
    const dark = document.documentElement.dataset.scheme === "dark";
    const tierMat = solid(dark ? 0x4A4540 : 0xE4DED4), chairMat = solid(dark ? 0x8A837B : 0x8C857B);
    SEAT.heights.forEach((h, i) => {
      const tier = new THREE.Mesh(new THREE.BoxGeometry(1, 1, 1), tierMat); seatGroup.add(tier);
      const chairs = new THREE.Group(); seatGroup.add(chairs);
      const [x0, x1] = SEAT.x;
      for (let x = x0 + 0.4; x <= x1 - 0.3; x += SEAT.seat_pitch) {
        const c = new THREE.Group();
        const seat = new THREE.Mesh(new THREE.BoxGeometry(0.46, 0.1, 0.42), chairMat); seat.position.set(0, 0.42, 0); c.add(seat);
        const back = new THREE.Mesh(new THREE.BoxGeometry(0.46, 0.45, 0.08), chairMat); back.position.set(0, 0.66, 0.19); c.add(back);
        c.position.x = x; chairs.add(c);
      }
      rows.push({ tier, chairs });
    });
    applySeating(seatOpen ? 1 : 0);
  }
  function applySeating(t) {
    rows.forEach((r, i) => {
      const a = seatShape(i, false), b = seatShape(i, true), L = (u, v) => u + (v - u) * t;
      const w = L(a.w, b.w), d = L(a.d, b.d), h = L(a.h, b.h), z = L(a.z, b.z);
      r.tier.scale.set(w, h, d); r.tier.position.set(a.x, h / 2, z);
      r.chairs.position.set(0, h, z); r.chairs.scale.setScalar(Math.max(0.001, t)); r.chairs.visible = t > 0.02;
    });
  }
  function setSeating(open, instant) {
    if (!SEAT) return;
    const from = seatOpen ? 1 : 0, to = open ? 1 : 0; seatOpen = open;
    const sb = root.querySelector("[data-seating]"); if (sb) sb.setAttribute("aria-pressed", String(open));
    if (seatAnim) cancelAnimationFrame(seatAnim);
    const t0 = performance.now(), D = instant || reduce ? 0 : 1100;
    const step = now => {
      const k = D ? Math.min(1, (now - t0) / D) : 1;
      applySeating(from + (to - from) * ease(k)); renderer.render(scene, camera);
      seatAnim = k < 1 ? requestAnimationFrame(step) : null;
    };
    seatAnim = requestAnimationFrame(step);
  }
  /* audience placed in the room by a work (I Am Legend: in the middle, surrounded by the orchestra) */
  const audGroup = new THREE.Group(); scene.add(audGroup);
  function buildAudience(p) {
    audGroup.clear();
    const dark = document.documentElement.dataset.scheme === "dark";
    const m = solid(dark ? 0x77706A : 0x9A938A, 0.55);
    ((p && p.audience) || []).forEach(([x, z]) => audGroup.add(box(0.45, 0.45, 0.45, m, x, 0.225, z)));
  }

  /* instruments: one group per instrument id, so the same player moves when the work changes */
  const band = new THREE.Group(); scene.add(band);
  const players = new Map();
  let labels = false, current = null, anim = null;
  function makePlayer(ins) {
    const g = new THREE.Group();
    const ball = new THREE.Mesh(new THREE.SphereGeometry(0.22, 24, 16), solid(FAM[ins.family] || FAM.voice)); g.add(ball);
    const stem = line([V(0, -1, 0), V(0, 0, 0)], C.line, 0.9); g.add(stem);
    const lab = textSprite(ins.name.toUpperCase(), C.ink, 0.3); lab.position.set(0, 0.5, 0); lab.visible = labels; g.add(lab);
    g.userData = { lab, stem };
    return g;
  }
  function place(g, p, k) {
    g.position.set(p.x, p.y, p.z); g.scale.setScalar(k);
    g.userData.stem.geometry.setFromPoints([V(0, -p.y, 0), V(0, 0, 0)]);
  }
  const target = ins => ({ x: ins.xz[0], y: 1.0 + (ins.y || 0), z: ins.xz[1] });

  function show(preset, instant) {
    current = preset;
    buildAudience(preset);
    setSeating(preset.seating !== "closed", instant);
    const next = new Map(preset.instruments.map(i => [i.id, i]));
    const moves = [];
    players.forEach((g, id) => { if (!next.has(id)) moves.push({ g, from: g.position.clone(), to: g.position.clone(), k0: g.scale.x, k1: 0, drop: id }); });
    next.forEach((ins, id) => {
      let g = players.get(id), fresh = false;
      if (!g) { g = makePlayer(ins); players.set(id, g); band.add(g); fresh = true; place(g, { x: 0, y: 1.0, z: 1 }, 0); }
      const t = target(ins);
      moves.push({ g, from: g.position.clone(), to: V(t.x, t.y, t.z), k0: fresh ? 0 : g.scale.x, k1: 1 });
    });
    if (anim) cancelAnimationFrame(anim);
    const t0 = performance.now(), D = instant || reduce ? 0 : 900;
    const step = now => {
      const k = D ? Math.min(1, (now - t0) / D) : 1, e = ease(k);
      moves.forEach(m => place(m.g, { x: m.from.x + (m.to.x - m.from.x) * e, y: m.from.y + (m.to.y - m.from.y) * e, z: m.from.z + (m.to.z - m.from.z) * e }, m.k0 + (m.k1 - m.k0) * e));
      renderer.render(scene, camera);
      if (k < 1) anim = requestAnimationFrame(step);
      else { anim = null; moves.filter(m => m.drop).forEach(m => { band.remove(m.g); players.delete(m.drop); }); render(); }
    };
    anim = requestAnimationFrame(step);
    describe(preset);
  }

  /* the text beside the room, the positions table and the buttons */
  const $ = s => root.querySelector(s);
  const esc = s => String(s).replace(/[&<>"]/g, c => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]));
  function nearest(xz) {
    let best = null, d = 1e9;
    ROOM.speakers.forEach(s => { const dd = Math.hypot(s.xz[0] - xz[0], s.xz[1] - xz[1]); if (dd < d) { d = dd; best = s.n; } });
    return best;
  }
  function describe(p) {
    $(".spx-title").textContent = p.title;
    $(".spx-sub").textContent = [p.sub, p.year].filter(Boolean).join(" · ");
    $(".spx-text").textContent = p.text || "";
    $(".spx-src").textContent = p.source || "";
    const au = $(".spx-audio");
    if (p.audio) { au.hidden = false; au.innerHTML = `<span class="mono">Listen with headphones · binaural</span><audio controls preload="none" src="${esc(p.audio)}"></audio>`; }
    else { au.hidden = true; au.innerHTML = ""; }
    $(".spx-rows").innerHTML = p.instruments.map(i => `<tr><td>${esc(i.name)}</td><td>${esc(i.family)}</td><td>${nearest(i.xz)}</td></tr>`).join("");
    root.querySelectorAll(".spx-list button").forEach(b => b.setAttribute("aria-pressed", String(b.dataset.id === p.id)));
  }
  root.querySelectorAll(".spx-list button").forEach(b => b.addEventListener("click", () => {
    const p = PRESETS.find(q => q.id === b.dataset.id); if (p && p !== current) show(p);
  }));
  root.querySelectorAll("[data-view]").forEach(b => b.addEventListener("click", () => setView(b.dataset.view)));
  const sbtn = $("[data-seating]");
  if (sbtn) sbtn.addEventListener("click", () => setSeating(!seatOpen));
  const nb = $("[data-names]");
  if (nb) nb.addEventListener("click", () => {
    labels = !labels; nb.setAttribute("aria-pressed", String(labels));
    players.forEach(g => g.userData.lab.visible = labels); render();
  });
  function zoom(f) {
    const off = camera.position.clone().sub(controls.target);
    const len = Math.min(48, Math.max(6, off.length() * f));
    camera.position.copy(controls.target).add(off.setLength(len)); controls.update(); render();
  }
  root.querySelectorAll("[data-zoom]").forEach(b => b.addEventListener("click", () => zoom(b.dataset.zoom === "in" ? 0.8 : 1.25)));
  /* keyboard: arrows turn the room, + and - zoom */
  canvas.addEventListener("keydown", e => {
    if (e.key === "ArrowLeft" || e.key === "ArrowRight") {
      const a = (e.key === "ArrowLeft" ? -1 : 1) * Math.PI / 18;
      const off = camera.position.clone().sub(controls.target); off.applyAxisAngle(V(0, 1, 0), a);
      camera.position.copy(controls.target).add(off); controls.update(); render(); e.preventDefault();
    } else if (e.key === "+" || e.key === "=") { zoom(0.8); e.preventDefault(); }
    else if (e.key === "-") { zoom(1.25); e.preventDefault(); }
  });

  /* light and dark: redraw everything in the new colours, keeping the current work and view */
  function repaint() {
    readColors(); buildRoom(); buildSeating(); buildAudience(current);
    const keep = current; players.forEach(g => band.remove(g)); players.clear();
    if (keep) show(keep, true); else render();
  }
  new MutationObserver(repaint).observe(document.documentElement, { attributes: true, attributeFilter: ["data-scheme", "data-theme"] });

  readColors(); buildRoom(); buildSeating(); setView("3d"); resize();
  if (PRESETS.length) show(PRESETS[0], true);
})();
