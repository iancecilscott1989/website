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
  function readColors() { C = { ink: cssColor("--ink"), ink2: cssColor("--ink2"), line: cssColor("--line"), accent: cssColor("--accent"), red: cssColor("--red"), bg: cssColor("--lowest") }; }

  /* renderer, camera, controls */
  const renderer = new THREE.WebGLRenderer({ canvas, antialias: true, alpha: true });
  renderer.setPixelRatio(Math.min(devicePixelRatio, 2));
  const scene = new THREE.Scene();
  const camera = new THREE.PerspectiveCamera(40, 1, 0.1, 200);
  const controls = new THREE.OrbitControls(camera, canvas);
  controls.enablePan = false; controls.enableZoom = false; controls.enableDamping = false;
  controls.target.set(0, 0.8, 1);
  controls.maxPolarAngle = Math.PI / 2 - 0.02;
  canvas.style.touchAction = "pan-y"; /* vertical swipes scroll the page, horizontal drags turn the room */
  const VIEWS = { "3d": [11, 10.5, 17.5], top: [0, 27, 1.001], side: [22, 2.6, 1] };
  function setView(v) { const p = VIEWS[v]; camera.position.set(p[0], p[1], p[2]); controls.target.set(0, 0.8, 1); controls.update(); render(); }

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
  /* instrument families: shape and colour, the same as the legend under the room */
  function glyph(family) {
    const c = document.createElement("canvas"); c.width = c.height = 96; const x = c.getContext("2d");
    const acc = C.accent, ink = C.ink; x.lineWidth = 12;
    if (family === "strings") { x.fillStyle = acc; x.beginPath(); x.arc(48, 48, 34, 0, 7); x.fill(); }
    else if (family === "woodwinds") { x.strokeStyle = acc; x.beginPath(); x.arc(48, 48, 30, 0, 7); x.stroke(); }
    else if (family === "brass") { x.fillStyle = ink; x.fillRect(16, 16, 64, 64); }
    else if (family === "percussion") { x.strokeStyle = ink; x.strokeRect(20, 20, 56, 56); }
    else { x.fillStyle = acc; x.beginPath(); x.moveTo(48, 8); x.lineTo(88, 48); x.lineTo(48, 88); x.lineTo(8, 48); x.closePath(); x.fill(); }
    const s = new THREE.Sprite(new THREE.SpriteMaterial({ map: new THREE.CanvasTexture(c), transparent: true, depthWrite: false }));
    s.scale.set(0.5, 0.5, 1); return s;
  }

  /* the room: floor outline, 1 m grid, loudspeakers on the catwalk supports, the ring that joins them, the listener */
  const roomGroup = new THREE.Group(); scene.add(roomGroup);
  const ORDER = [1, 2, 4, 6, 8, 10, 12, 14, 16, 15, 13, 11, 9, 7, 5, 3, 1];
  const SPK = {}; ROOM.speakers.forEach(s => SPK[s.n] = s.xz);
  function buildRoom() {
    roomGroup.clear();
    const [x0, z0, x1, z1] = ROOM.outline;
    roomGroup.add(line([V(x0, 0, z0), V(x1, 0, z0), V(x1, 0, z1), V(x0, 0, z1), V(x0, 0, z0)], C.ink2, 0.7));
    for (let x = Math.ceil(x0); x <= x1; x++) roomGroup.add(line([V(x, 0, z0), V(x, 0, z1)], C.line, 0.55));
    for (let z = Math.ceil(z0); z <= z1; z++) roomGroup.add(line([V(x0, 0, z), V(x1, 0, z)], C.line, 0.55));
    roomGroup.add(line(ORDER.map(n => V(SPK[n][0], H, SPK[n][1])), C.ink2, 0.8));
    const boxMat = new THREE.MeshBasicMaterial({ color: C.ink });
    const coneMat = new THREE.MeshBasicMaterial({ color: C.accent });
    ROOM.speakers.forEach(s => {
      const [x, z] = s.xz;
      roomGroup.add(line([V(x, 0, z), V(x, H, z)], C.ink2, 0.5));
      const b = new THREE.Mesh(new THREE.BoxGeometry(0.26, 0.4, 0.26), boxMat);
      b.position.set(x, H, z); b.lookAt(0, 1.2, 1); roomGroup.add(b);
      const d = new THREE.Mesh(new THREE.CircleGeometry(0.07, 20), coneMat);
      d.position.set(0, 0.05, 0.131); b.add(d);
      const n = textSprite(String(s.n), C.red, 0.42, 600); n.position.set(x, H + 0.55, z); roomGroup.add(n);
    });
    const head = new THREE.Mesh(new THREE.SphereGeometry(0.2, 24, 16), coneMat); head.position.set(0, 1.2, 1); roomGroup.add(head);
    const nose = new THREE.Mesh(new THREE.ConeGeometry(0.08, 0.22, 16), coneMat); nose.rotation.x = -Math.PI / 2; nose.position.set(0, 1.2, 0.72); roomGroup.add(nose);
    const you = textSprite("LISTENER", C.ink2, 0.26); you.position.set(0, 0.75, 1); roomGroup.add(you);
  }

  /* instruments: one group per instrument id, so the same player moves when the work changes */
  const band = new THREE.Group(); scene.add(band);
  const players = new Map();
  let labels = false, current = null, anim = null;
  function makePlayer(ins) {
    const g = new THREE.Group();
    const gl = glyph(ins.family); g.add(gl);
    const stem = line([V(0, -1, 0), V(0, 0, 0)], C.line, 0.9); g.add(stem);
    const lab = textSprite(ins.name.toUpperCase(), C.ink, 0.28); lab.position.set(0, 0.45, 0); lab.visible = labels; g.add(lab);
    g.userData = { lab, stem };
    return g;
  }
  function place(g, p, k) {
    g.position.set(p.x, p.y, p.z); g.scale.setScalar(k);
    g.userData.stem.geometry.setFromPoints([V(0, -p.y, 0), V(0, 0, 0)]);
  }
  const target = ins => ({ x: ins.xz[0], y: 1.0 + (ins.y || 0), z: ins.xz[1] });
  const ease = t => t < .5 ? 4 * t * t * t : 1 - Math.pow(-2 * t + 2, 3) / 2;

  function show(preset, instant) {
    current = preset;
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
    readColors(); buildRoom();
    const keep = current; players.forEach(g => band.remove(g)); players.clear();
    if (keep) show(keep, true); else render();
  }
  new MutationObserver(repaint).observe(document.documentElement, { attributes: true, attributeFilter: ["data-scheme", "data-theme"] });

  readColors(); buildRoom(); setView("3d"); resize();
  if (PRESETS.length) show(PRESETS[0], true);
})();
