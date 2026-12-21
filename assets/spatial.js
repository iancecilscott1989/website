/* Ian Cecil Scott — the 16.1 room in 3D (Research page, and the playable preview on Home).
   Reads the room and the works from <script id="spx-data">, draws the Black Box Theatre with its sixteen
   loudspeakers, and moves the instruments to their places when a work is chosen.
   Needs three.js r128 and OrbitControls (assets/vendor). Renders only when something changes. */
(function () {
  const root = document.querySelector("[data-spx]") || document.getElementById("spatial"); /* Home: the preview marks its box with data-spx */
  const dataEl = document.getElementById("spx-data");
  const canvas = root && root.querySelector(".spx-canvas");
  if (!root || !dataEl || !canvas || !window.THREE || !THREE.OrbitControls) return;
  root.classList.add("spx-on"); /* hides the still plan used when scripts are off */
  const DATA = JSON.parse(dataEl.textContent);
  const ROOM = DATA.room, HALLS = DATA.halls || {}, PRESETS = DATA.presets.filter(p => p.ready);
  const reduce = matchMedia("(prefers-reduced-motion: reduce)").matches;
  const H = ROOM.speaker_height || 2.5;

  /* colours come from the site's own variables, so the room follows light and dark mode */
  const probe = document.createElement("span");
  probe.style.display = "none"; root.appendChild(probe);
  function cssColor(v) { probe.style.color = `var(${v})`; return getComputedStyle(probe).color; }
  let C = {};
  function readColors() { C = { ink: cssColor("--ink"), ink2: cssColor("--ink2"), line: cssColor("--line"), accent: cssColor("--accent"), red: cssColor("--red"), bg: cssColor("--lowest"), low: cssColor("--low"), outline: cssColor("--outline") }; }
  /* instrument families: one colour each, the same as the legend under the room */
  const FAM = { strings: 0xD85A30, woodwinds: 0x1D9E75, brass: 0xBA7517, percussion: 0x7F77DD, voice: 0xD4537E, harp: 0xA8652E };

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
  /* camera positions for each room: the Black Box (default) and the halls of other works */
  const VIEWSETS = { box: { t: [0, 1.2, 0.6], "3d": [10, 9.5, 16], top: [0, 27, 1.001], side: [22, 3, 1], eye: [0, 1.2, 0.9] },
    hall: { t: [0, 1.0, -1.2], "3d": [9, 7.5, 11], top: [0, 24, -1.199], side: [16, 3, -1.2], eye: [0, 1.35, 0.25] } };
  let VIEWS = VIEWSETS.box;
  /* "Inside": the camera sits at the listening point and turns on the spot, so you look around as the sound turns around you */
  let inside = false, insideFov = 75;
  const listener = [];
  function setView(v) {
    const was = inside; inside = v === "inside";
    if (inside) {
      const a = controls.getAzimuthalAngle(), e = VIEWS.eye; /* keep the direction you were facing, so the sound does not jump */
      controls.minPolarAngle = 1.15; controls.maxPolarAngle = 1.95;
      controls.target.set(e[0], e[1], e[2]);
      camera.position.set(e[0] + 0.05 * Math.sin(a), e[1], e[2] + 0.05 * Math.cos(a));
    } else {
      controls.minPolarAngle = 0; controls.maxPolarAngle = Math.PI / 2 - 0.02;
      const p = VIEWS[v]; camera.position.set(p[0], p[1], p[2]); controls.target.set(VIEWS.t[0], VIEWS.t[1], VIEWS.t[2]);
    }
    listener.forEach(m => m.visible = !inside);
    root.querySelectorAll("[data-view]").forEach(b => b.setAttribute("aria-pressed", String(b.dataset.view === v)));
    controls.update(); resize(); render();
  }

  let pending = false;
  function render() { if (pending) return; pending = true; requestAnimationFrame(() => { pending = false; renderer.render(scene, camera); }); }
  controls.addEventListener("change", render);

  function resize() {
    const w = canvas.clientWidth, h = canvas.clientHeight;
    if (!w || !h) return;
    renderer.setSize(w, h, false); camera.aspect = w / h;
    camera.fov = inside ? (camera.aspect < 1 ? Math.min(100, insideFov + 20) : insideFov) : camera.aspect < 1 ? 54 : 40; /* narrow screens: wider lens so the whole room fits */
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
    /* neutral greys taken from a photograph of the theatre: grey stage floor, black walls, pale metal gantry */
    const floorMat = solid(dark ? 0x2E2E2E : 0xC4C4C0), blockMat = solid(dark ? 0x4A4A4A : 0xE2E2DE);
    roomGroup.add(box(W, 0.06, D, floorMat, cx, -0.03, cz));
    for (let x = Math.ceil(x0); x <= x1; x++) roomGroup.add(line([V(x, 0.005, z0), V(x, 0.005, z1)], dark ? 0x3C3C3C : 0xAEAEAA, 0.9));
    for (let z = Math.ceil(z0); z <= z1; z++) roomGroup.add(line([V(x0, 0.005, z), V(x1, 0.005, z)], dark ? 0x3C3C3C : 0xAEAEAA, 0.9));
    /* the walls: drawn from the inside only, so the near walls disappear and the far ones stay behind the room */
    const walls = new THREE.Mesh(new THREE.BoxGeometry(W, CEIL, D), new THREE.MeshLambertMaterial({ color: dark ? 0x161616 : 0xB4B4B0, side: THREE.BackSide }));
    walls.position.set(cx, CEIL / 2 - 0.07, cz); walls.scale.y = (CEIL + 0.07) / CEIL; roomGroup.add(walls);
    /* the mid gantry (about 2.3 m) along the front and the sides, with its railing on the inner edge */
    const GY = 2.29, metal = solid(dark ? 0x8C8C88 : 0x6E6E6A, 0.5), railC = dark ? 0xB8B8B2 : 0x55554F;
    const zEnd = (ROOM.stairs && ROOM.stairs[0]) ? ROOM.stairs[0].rect[1] : 2.8, xin = 4.95, zin = -6.0;
    [-1, 1].forEach(s => {
      const xa = s * xin, xb = s * (W / 2 - 0.02), w = Math.abs(xb - xa);
      roomGroup.add(box(w, 0.06, zEnd - z0, metal, (xa + xb) / 2, GY, (z0 + zEnd) / 2));
      [0.5, 1.0].forEach(h => roomGroup.add(line([V(xa, GY + h, zin), V(xa, GY + h, zEnd)], railC, 0.85)));
      for (let z = zin; z <= zEnd + 0.01; z += 1.2) roomGroup.add(line([V(xa, GY, z), V(xa, GY + 1.0, z)], railC, 0.85));
    });
    roomGroup.add(box(2 * xin, 0.06, zin - z0, metal, 0, GY, (z0 + zin) / 2));
    [0.5, 1.0].forEach(h => roomGroup.add(line([V(-xin, GY + h, zin), V(xin, GY + h, zin)], railC, 0.85)));
    for (let x = -xin; x <= xin + 0.01; x += 1.24) roomGroup.add(line([V(x, GY, zin), V(x, GY + 1.0, zin)], railC, 0.85));
    /* the control room above the seating, with its lit windows */
    const crZ0 = 6.45, crD = z1 - crZ0, crY0 = 3.0, crH = Math.min(2.3, CEIL - crY0 - 0.6);
    /* see-through, so it never hides the players when the room is seen from the back */
    const cr = box(9.0, crH, crD, new THREE.MeshLambertMaterial({ color: dark ? 0x3A3A3A : 0x7A7A76, transparent: true, opacity: 0.16, depthWrite: false }), 0, crY0 + crH / 2, crZ0 + crD / 2);
    roomGroup.add(cr);
    const cre = new THREE.LineSegments(new THREE.EdgesGeometry(cr.geometry), new THREE.LineBasicMaterial({ color: C.ink2, transparent: true, opacity: 0.5 }));
    cre.position.copy(cr.position); roomGroup.add(cre);
    const glass = new THREE.MeshBasicMaterial({ color: dark ? 0xCFE3EA : 0xE6F1F4 });
    [-2.6, 0, 2.6].forEach(x => { const g = new THREE.Mesh(new THREE.PlaneGeometry(2.1, 0.95), glass); g.position.set(x, crY0 + crH * 0.58, crZ0 - 0.01); g.rotation.y = Math.PI; roomGroup.add(g); });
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
    listener.length = 0; listener.push(head, nose); head.visible = nose.visible = !inside;
  }

  /* other halls (a work can name one in "room"): stage, slatted back wall, raked seating, piano, microphone stand.
     Origin = the listening point (the microphone stand); front = negative z. */
  const hallGroup = new THREE.Group(); hallGroup.visible = false; scene.add(hallGroup);
  let hallId = null;
  const tube = (pts, r, m) => new THREE.Mesh(new THREE.TubeGeometry(new THREE.CatmullRomCurve3(pts), 24, r, 8, false), m);
  const cyl = (r, h, m) => new THREE.Mesh(new THREE.CylinderGeometry(r, r, h, 16), m);
  function segs(points, color, opacity) {
    return new THREE.LineSegments(new THREE.BufferGeometry().setFromPoints(points), new THREE.LineBasicMaterial({ color, transparent: opacity < 1, opacity }));
  }
  function buildHall(id) {
    hallGroup.clear(); const Hh = HALLS[id]; if (!Hh) return;
    const dark = document.documentElement.dataset.scheme === "dark";
    const floorM = solid(dark ? 0x5A4630 : 0xD6B48A), woodM = solid(dark ? 0x6B5136 : 0xE3C49B, 0.92), darkM = solid(dark ? 0x1E1B19 : 0x3A3632);
    const tierM = solid(dark ? 0x3E3630 : 0xCDBDA6), seatM = solid(dark ? 0x5C5650 : 0x6E6862);
    const [x0, x1] = Hh.x, W = x1 - x0, cx = (x0 + x1) / 2, back = Hh.back, front = Hh.stage_front;
    hallGroup.add(box(W, 0.06, front - back, floorM, cx, -0.03, (back + front) / 2));
    hallGroup.add(box(W, Hh.wood, 0.12, woodM, cx, Hh.wood / 2, back - 0.06));
    hallGroup.add(box(W, Hh.ceiling - Hh.wood, 0.12, darkM, cx, (Hh.ceiling + Hh.wood) / 2, back - 0.06));
    const sl = []; for (let x = x0 + 0.25; x < x1; x += 0.25) sl.push(V(x, 0, back + 0.01), V(x, Hh.wood, back + 0.01));
    hallGroup.add(segs(sl, dark ? 0x4A3826 : 0xB58F62, 0.7));
    (Hh.panels || []).forEach(x => hallGroup.add(box(2.2, 2.9, 0.05, darkM, x, 2.35, back + 0.04)));
    (Hh.doors || []).forEach(x => hallGroup.add(box(1.4, 2.4, 0.05, darkM, x, 1.2, back + 0.04)));
    const len = Hh.tiers_end - back, mid = (Hh.tiers_end + back) / 2;
    [x0, x1].forEach(x => hallGroup.add(box(0.12, Hh.wood, len, solid(dark ? 0x6B5136 : 0xE3C49B, 0.35), x, Hh.wood / 2, mid)));
    const rd = (Hh.tiers_end - front) / Hh.rows, rise = Hh.tiers_rise / Hh.rows;
    for (let i = 0; i < Hh.rows; i++) {
      const h = (i + 1) * rise, z = front + rd * (i + 0.5);
      hallGroup.add(box(W - 2.4, h, rd, tierM, cx, h / 2, z)); hallGroup.add(box(W - 4, 0.42, 0.5, seatM, cx, h + 0.21, z + rd * 0.15));
    }
    const e = new THREE.LineSegments(new THREE.EdgesGeometry(new THREE.BoxGeometry(W, Hh.ceiling, len)), new THREE.LineBasicMaterial({ color: C.ink2, transparent: true, opacity: 0.4 }));
    e.position.set(cx, Hh.ceiling / 2, mid); hallGroup.add(e);
    if (Hh.piano) {
      const pg = new THREE.Group(), pm = solid(0x1E1C1B); pg.add(box(1.5, 0.3, 2.0, pm, 0, 0.85, 0));
      [[-0.6, -0.8], [0.6, -0.8], [0, 0.8]].forEach(([x, z]) => { const l = cyl(0.05, 0.7, pm); l.position.set(x, 0.35, z); pg.add(l); });
      pg.position.set(Hh.piano[0], 0, Hh.piano[1]); pg.rotation.y = Hh.piano[2]; hallGroup.add(pg);
    }
    /* microphone stand: double ORTF (front pair in accent, rear pair dark) and the large-diaphragm cardioid */
    const standM = solid(dark ? 0xBDB6AA : 0x2C2C2C), capM = solid(C.accent);
    const pole = cyl(0.015, 1.55, standM); pole.position.set(0, 0.78, 0); hallGroup.add(pole);
    (Hh.capsules || []).forEach(([az, kind]) => {
      const a = THREE.MathUtils.degToRad(az), dir = V(-Math.sin(a), 0, -Math.cos(a)), nt = kind === "nt1";
      const c = cyl(nt ? 0.03 : 0.012, nt ? 0.18 : 0.12, kind === "rear" ? standM : capM);
      c.position.copy(nt ? V(0, 1.42, 0.14) : dir.clone().multiplyScalar(0.09).add(V(0, 1.6, 0)));
      c.quaternion.setFromUnitVectors(V(0, 1, 0), nt ? V(0, 1, 0) : dir); hallGroup.add(c);
    });
    const ring = new THREE.Mesh(new THREE.RingGeometry(0.45, 0.5, 48), new THREE.MeshBasicMaterial({ color: C.accent, side: THREE.DoubleSide }));
    ring.rotation.x = -Math.PI / 2; ring.position.y = 0.01; hallGroup.add(ring);
  }
  /* which room a work uses: the Black Box (with its loudspeakers and seating) or one of the halls */
  function useRoom(id) {
    const hall = !!(id && HALLS[id]);
    if ((hall ? id : null) === hallId) return false;
    hallId = hall ? id : null;
    if (hall) buildHall(id);
    hallGroup.visible = hall; roomGroup.visible = !hall; seatGroup.visible = !hall; audGroup.visible = !hall;
    VIEWS = hall ? VIEWSETS.hall : VIEWSETS.box;
    const sb = root.querySelector("[data-seating]"); if (sb) sb.hidden = hall;
    return true;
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
    const tierMat = solid(dark ? 0x3A3A3A : 0xD6D6D2), chairMat = solid(dark ? 0x8E8E8A : 0x9A9A96); /* grey chairs, as in the theatre */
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
  /* a seated harpist with a lever harp; local +z points to the listening point */
  function harpist(ins) {
    const dark = document.documentElement.dataset.scheme === "dark";
    const g = new THREE.Group(), bodyM = solid(dark ? 0xA39B8E : 0x8C857C), harpM = solid(FAM.harp), stoolM = solid(dark ? 0x77706A : 0x6E6862);
    g.add(box(0.42, 0.46, 0.36, stoolM, 0, 0.23, -0.15));
    g.add(box(0.36, 0.16, 0.3, bodyM, 0, 0.54, -0.12));
    const torso = new THREE.Mesh(new THREE.CylinderGeometry(0.13, 0.17, 0.58, 16), bodyM); torso.position.set(0, 0.88, -0.14); torso.rotation.x = 0.12; g.add(torso);
    const head = new THREE.Mesh(new THREE.SphereGeometry(0.11, 20, 14), bodyM); head.position.set(0, 1.3, -0.08); g.add(head);
    [-1, 1].forEach(sd => {
      g.add(tube([V(0.13 * sd, 0.52, 0), V(0.13 * sd, 0.5, 0.32)], 0.065, bodyM));
      g.add(tube([V(0.13 * sd, 0.5, 0.32), V(0.13 * sd, 0.03, 0.4)], 0.05, bodyM));
      g.add(tube([V(0.17 * sd, 1.08, -0.1), V(0.22 * sd, 0.9, 0.12), V(0.12 * sd, 1.0, 0.4)], 0.04, bodyM));
    });
    const base = V(0.02, 0.05, 0.42), shoulder = V(0.12, 1.15, -0.02), top = V(0.02, 1.62, 0.95);
    g.add(tube([base, V(0.06, 0.6, 0.2), shoulder], 0.06, harpM));
    g.add(tube([V(0.02, 0.05, 0.95), V(0.02, 0.85, 0.98), top], 0.035, harpM));
    g.add(tube([shoulder, V(0.08, 1.38, 0.2), V(0.05, 1.42, 0.55), V(0.03, 1.62, 0.8), top], 0.035, harpM));
    g.add(box(0.2, 0.06, 0.62, harpM, 0.02, 0.03, 0.68));
    const st = [];
    for (let i = 1; i <= 10; i++) { const t = i / 11, a = base.clone().lerp(shoulder, t); st.push(a, V(a.x, Math.min(1.2 + 0.42 * t, 1.6), Math.max(0.12 + 0.75 * t, a.z + 0.15))); }
    g.add(segs(st, dark ? 0xE8E3DA : 0x5A4630, 0.6));
    const [x, z] = ins.xz; g.rotation.y = Math.atan2(-x, -z);
    const lab = textSprite(ins.name.toUpperCase(), C.ink, 0.3); lab.position.set(0, 1.95, 0); lab.visible = labels; g.add(lab);
    g.userData = { lab, stem: null, figure: true };
    return g;
  }
  function makePlayer(ins) {
    if (ins.family === "harp") return harpist(ins);
    const g = new THREE.Group();
    const ball = new THREE.Mesh(new THREE.SphereGeometry(0.22, 24, 16), solid(FAM[ins.family] || FAM.voice)); g.add(ball);
    const stem = line([V(0, -1, 0), V(0, 0, 0)], C.line, 0.9); g.add(stem);
    const lab = textSprite(ins.name.toUpperCase(), C.ink, 0.3); lab.position.set(0, 0.5, 0); lab.visible = labels; g.add(lab);
    g.userData = { lab, stem };
    return g;
  }
  function place(g, p, k) {
    g.position.set(p.x, p.y, p.z); g.scale.setScalar(k);
    if (g.userData.stem) g.userData.stem.geometry.setFromPoints([V(0, -p.y, 0), V(0, 0, 0)]);
  }
  const target = ins => ({ x: ins.xz[0], y: ins.family === "harp" ? 0 : 1.0 + (ins.y || 0), z: ins.xz[1] });

  function show(preset, instant) {
    const switched = useRoom(preset.room);
    if (switched) { players.forEach(g => band.remove(g)); players.clear(); instant = true; setView(inside ? "inside" : "3d"); }
    current = preset;
    buildAudience(preset);
    if (!hallId) setSeating(preset.seating !== "closed", instant);
    const next = new Map(preset.instruments.map(i => [i.id, i]));
    const moves = [];
    players.forEach((g, id) => { if (!next.has(id)) moves.push({ g, from: g.position.clone(), to: g.position.clone(), k0: g.scale.x, k1: 0, drop: id }); });
    next.forEach((ins, id) => {
      let g = players.get(id), fresh = false;
      if (!g) { g = makePlayer(ins); players.set(id, g); band.add(g); fresh = true; const t0p = target(ins); place(g, switched ? t0p : { x: 0, y: 1.0, z: 1 }, 0); }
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
  const put = (s, k, v) => { const el = $(s); if (el) el[k] = v; }; /* the Home preview has only some of these parts */
  const esc = s => String(s).replace(/[&<>"]/g, c => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]));
  function nearest(xz) {
    let best = null, d = 1e9;
    ROOM.speakers.forEach(s => { const dd = Math.hypot(s.xz[0] - xz[0], s.xz[1] - xz[1]); if (dd < d) { d = dd; best = s.n; } });
    return best;
  }
  function describe(p) {
    put(".spx-title", "textContent", p.title);
    put(".spx-sub", "textContent", [p.sub, p.year].filter(Boolean).join(" · "));
    put(".spx-text", "textContent", p.text || "");
    /* the source line, with links to the paper and the dataset when the work gives them */
    put(".spx-src", "innerHTML", esc(p.source || "") + ((p.cite || []).length ? " · " + p.cite.map(c => `<a href="${esc(c.url)}" target="_blank" rel="noopener">${esc(c.label)}</a>`).join(" · ") : ""));
    const au = $(".spx-audio");
    engines.forEach(e => e.pause());
    if (turning(p)) turnPlayer(p, au);
    else if (p.audio) {
      au.hidden = false; au.innerHTML = `<span class="mono">Listen with headphones · binaural</span><audio controls preload="none" src="${esc(p.audio)}"></audio>`;
      const el = au.querySelector("audio");
      ["play", "pause", "ended"].forEach(ev => el.addEventListener(ev, () => syncPlaying(p.id, !el.paused)));
    } else { au.hidden = true; au.innerHTML = ""; }
    /* the AmbiX master for your own decoder or loudspeakers (kept on Drive: too large for the site) */
    let amb = $(".spx-ambix");
    if (p.ambix) {
      if (!amb) { amb = document.createElement("p"); amb.className = "spx-ambix mono"; au.after(amb); }
      amb.hidden = false;
      amb.innerHTML = `<a href="${esc(p.ambix.url)}" target="_blank" rel="noopener">Download the AmbiX master ↗</a> · third-order Ambisonics, 16 channels (ACN/SN3D), 48 kHz / 24 bit${p.ambix.size ? " · " + esc(p.ambix.size) : ""}. For your own decoder, Ambisonics plug-ins or loudspeaker array.`;
    } else if (amb) { amb.hidden = true; amb.innerHTML = ""; }
    /* a warning before playing, when a work needs one (for example very wide dynamics) */
    let warn = $(".spx-warn");
    if (p.warn) {
      if (!warn) { warn = document.createElement("p"); warn.className = "spx-warn mono"; au.before(warn); }
      warn.hidden = false; warn.textContent = "Attention · " + p.warn;
    } else if (warn) { warn.hidden = true; warn.textContent = ""; }
    syncPlaying(p.id, false);
    const hall = !!(p.room && HALLS[p.room]), dirs = hall || !!p.directions; /* Ambisonics works list a direction, not a loudspeaker */
    const th = root.querySelector(".spx-tbl th:nth-child(3)"); if (th) th.textContent = dirs ? "Direction" : "Nearest speaker";
    const sm = root.querySelector(".spx-tbl summary"); if (sm) sm.textContent = hall ? "Players and microphones" : dirs ? "Players and directions" : "Players and loudspeakers";
    const nt = $(".spx-note"); if (nt) nt.textContent = hall ? (HALLS[p.room].note || "") : (ROOM.note || "");
    const deg = a => a === 0 ? "front" : `${Math.abs(a)}° ${a > 0 ? "left" : "right"}`;
    put(".spx-rows", "innerHTML", p.instruments.map(i => `<tr><td>${esc(i.name)}</td><td>${esc(i.family)}</td><td>${dirs ? deg(i.az || 0) : nearest(i.xz)}</td></tr>`).join(""));
    let ph = $(".spx-photo");
    if (p.photo) {
      if (!ph) { ph = document.createElement("figure"); ph.className = "spx-photo"; ($(".spx-ambix") || $(".spx-audio")).after(ph); }
      ph.hidden = false; ph.innerHTML = `<img src="${esc(p.photo.src)}" alt="${esc(p.photo.alt || "")}" loading="lazy"><figcaption class="mono">${esc(p.photo.credit || "")}</figcaption>`;
    } else if (ph) { ph.hidden = true; ph.innerHTML = ""; }
    root.querySelectorAll(".spx-list button").forEach(b => b.setAttribute("aria-pressed", String(b.dataset.id === p.id)));
  }
  /* sound that turns with the room: works with a "rotate" file get their own player (assets/spatial-rotate.js);
     dragging the room turns the listener, so what is in front on screen is in front in the headphones */
  const engines = new Map(), broken = new Set();
  const turning = p => !!(p.rotate && window.SpxRotate && SpxRotate.supported() && !broken.has(p.id));
  const yaw = () => controls.getAzimuthalAngle();
  const mmss = t => { t = Math.max(0, Math.floor(t || 0)); return Math.floor(t / 60) + ":" + String(t % 60).padStart(2, "0"); };
  function engineFor(p) {
    let e = engines.get(p.id);
    if (!e) {
      e = SpxRotate.create(p.rotate, st => {
        if (st.error && !broken.has(p.id)) {   /* this browser could not do it: back to the plain binaural file */
          broken.add(p.id); e.destroy(); engines.delete(p.id);
          if (current === p) describe(p);
          return;
        }
        if (current === p) { syncPlaying(p.id, st.playing); paintTurn(p); }
      });
      e.setYaw(yaw()); engines.set(p.id, e);
    }
    return e;
  }
  function turnPlayer(p, au) {
    au.hidden = false;
    au.innerHTML = `<span class="mono">Listen with headphones · drag the room and the sound turns with it</span>
      <div class="spx-turn"><button type="button" class="spx-turn-play" aria-label="Play">▶</button>
      <input type="range" class="spx-turn-bar" min="0" max="1000" value="0" aria-label="Position in the recording">
      <span class="spx-turn-time mono">0:00</span></div><span class="spx-turn-state mono" aria-live="polite"></span>`;
    au.querySelector(".spx-turn-play").addEventListener("click", () => engineFor(p).toggle());
    const bar = au.querySelector(".spx-turn-bar");
    bar.addEventListener("input", () => { bar.dataset.drag = ""; });
    bar.addEventListener("change", () => { delete bar.dataset.drag; const e = engineFor(p); e.seek(bar.value / 1000 * (e.state.duration || 0)); });
    paintTurn(p);
  }
  function paintTurn(p) {
    const au = $(".spx-audio"), e = engines.get(p.id), st = e ? e.state : { playing: false, duration: 0 };
    const b = au.querySelector(".spx-turn-play"); if (!b) return;
    b.textContent = st.playing ? "❚❚" : "▶"; b.setAttribute("aria-label", st.playing ? "Pause" : "Play");
    const bar = au.querySelector(".spx-turn-bar"), t = e ? e.time() : 0;
    if (!("drag" in bar.dataset)) bar.value = st.duration ? Math.round(t / st.duration * 1000) : 0;
    au.querySelector(".spx-turn-time").textContent = mmss(t) + (st.duration ? " / " + mmss(st.duration) : "");
    au.querySelector(".spx-turn-state").textContent = e && e.buffering() ? "Loading the 3D sound…" : "";
  }
  setInterval(() => { const e = current && engines.get(current.id); if (e && (e.state.playing || e.buffering())) paintTurn(current); }, 250);
  controls.addEventListener("change", () => { const a = yaw(); engines.forEach(e => e.setYaw(a)); });

  /* the triangle beside a work with a recording becomes a pause sign while it plays */
  function syncPlaying(id, on) {
    root.querySelectorAll(".spx-list button").forEach(b => { if (on && b.dataset.id === id) b.dataset.playing = ""; else delete b.dataset.playing; });
  }
  /* choosing a work shows its room; if it has a recording, the same click plays it (a second click pauses) */
  root.querySelectorAll(".spx-list button").forEach(b => b.addEventListener("click", () => {
    const p = PRESETS.find(q => q.id === b.dataset.id); if (!p) return;
    if (p !== current) show(p);
    if (turning(p)) { engineFor(p).toggle(); return; }
    const el = p.audio && root.querySelector(".spx-audio audio");
    if (el) { if (el.paused) el.play().catch(() => {}); else el.pause(); }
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
    if (inside) { insideFov = Math.min(100, Math.max(35, insideFov * f)); resize(); return; }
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
    readColors(); buildRoom(); buildSeating(); buildAudience(current); if (hallId) buildHall(hallId);
    const keep = current; players.forEach(g => band.remove(g)); players.clear();
    if (keep) show(keep, true); else render();
  }
  new MutationObserver(repaint).observe(document.documentElement, { attributes: true, attributeFilter: ["data-scheme", "data-theme"] });

  readColors(); buildRoom(); buildSeating(); setView("3d"); resize();
  if (PRESETS.length) show(PRESETS[0], true);
})();
