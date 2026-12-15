/* Binaural sound that turns with the 3D room.
   The recording is stored as 13 signals (a third-order Ambisonics master already convolved with
   the HRIRs and split by azimuthal order m = 0..3), so any horizontal rotation is only a mix:
     L = S + sum_m cos(m a) P_m + sin(m a) Q_m,   R = S + sum_m cos(m a) Pr_m + sin(m a) Qr_m
   The file is Ogg Opus with 13 channels, decoded in a worker (ogg-opus-decoder, MIT, vendored)
   and streamed a few seconds ahead into an AudioWorklet. window.SpxRotate.create(src, onState). */
(function () {
  "use strict";
  const RATE = 48000, AHEAD = 6, NCH = 13;
  const DEC_SRC = document.currentScript && document.currentScript.src.replace(/spatial-rotate\.js.*$/, "vendor/ogg-opus-decoder.min.js");

  const WORKLET = `
  class SpxRot extends AudioWorkletProcessor {
    constructor() {
      super(); this.q = []; this.off = 0; this.queued = 0; this.played = 0; this.on = false; this.g = 0;
      this.co = [1, 0, 1, 0, 1, 0]; this.tg = [1, 0, 1, 0, 1, 0]; this.tick = 0; this.done = false;
      this.port.onmessage = e => { const d = e.data;
        if (d.data) { this.q.push(d.data); this.queued += d.data[0].length; }
        if (d.reset) { this.q = []; this.off = 0; this.queued = 0; this.played = 0; this.g = 0; this.done = false; }
        if (d.end) this.done = true;
        if ("on" in d) this.on = d.on;
        if ("yaw" in d) { const a = d.yaw; this.tg = [Math.cos(a), Math.sin(a), Math.cos(2 * a), Math.sin(2 * a), Math.cos(3 * a), Math.sin(3 * a)]; }
      };
    }
    process(inp, out) {
      const L = out[0][0], R = out[0][1], n = L.length, c = this.co.slice(), t = this.tg, d = [];
      for (let k = 0; k < 6; k++) d[k] = (t[k] - c[k]) / n;
      for (let i = 0; i < n; i++) {
        for (let k = 0; k < 6; k++) c[k] += d[k];
        const gt = this.on && this.q.length ? 1 : 0; this.g += (gt - this.g) * 0.004;
        if (!this.q.length || (!this.on && this.g < 1e-4)) { L[i] = R[i] = 0; continue; }
        const b = this.q[0], j = this.off, s = b[0][j];
        const l = s + c[0] * b[1][j] + c[1] * b[2][j] + c[2] * b[5][j] + c[3] * b[6][j] + c[4] * b[9][j] + c[5] * b[10][j];
        const r = s + c[0] * b[3][j] + c[1] * b[4][j] + c[2] * b[7][j] + c[3] * b[8][j] + c[4] * b[11][j] + c[5] * b[12][j];
        L[i] = Math.max(-1, Math.min(1, l * this.g)); R[i] = Math.max(-1, Math.min(1, r * this.g));
        this.played++; this.queued--;
        if (++this.off >= b[0].length) { this.q.shift(); this.off = 0; }
      }
      this.co = t.slice();
      if (++this.tick % 8 === 0 || (!this.q.length && this.done)) this.port.postMessage({ played: this.played, queued: this.queued, empty: !this.q.length });
      return true;
    }
  }
  registerProcessor("spx-rot", SpxRot);`;

  let decLib = null;
  function loadDecoder() {
    if (decLib) return decLib;
    decLib = new Promise((ok, no) => {
      if (window["ogg-opus-decoder"]) return ok(window["ogg-opus-decoder"]);
      const s = document.createElement("script"); s.src = DEC_SRC; s.charset = "UTF-8";
      s.onload = () => window["ogg-opus-decoder"] ? ok(window["ogg-opus-decoder"]) : no(new Error("decoder"));
      s.onerror = () => no(new Error("decoder")); document.head.appendChild(s);
    });
    return decLib;
  }

  /* is this browser able to do it at all? */
  function supported() {
    const AC = window.AudioContext || window.webkitAudioContext;
    return !!(AC && window.AudioWorkletNode && window.WebAssembly && window.Worker && window.fetch && window.ReadableStream);
  }

  function create(src, onState) {
    const st = { ready: false, playing: false, duration: 0, loaded: 0, total: 0, error: null };
    const emit = () => onState && onState(st);
    let ctx = null, node = null, dec = null, bytes = new Uint8Array(0), have = 0, complete = false;
    const pages = []; let scan = 0, preskip = 312, firstAudio = -1;
    let feedPage = -1, base = 0, drop = 0, played = 0, queued = 0, busy = false, gen = 0, yaw = 0, ended = false;

    function parsePages() {
      while (scan + 27 <= have) {
        if (bytes[scan] !== 0x4f || bytes[scan + 1] !== 0x67) { st.error = "format"; return; }
        const ns = bytes[scan + 26]; if (scan + 27 + ns > have) return;
        let size = 27 + ns; for (let i = 0; i < ns; i++) size += bytes[scan + 27 + i];
        if (scan + size > have) return;
        const dv = new DataView(bytes.buffer, scan + 6, 8);
        const g = dv.getUint32(0, true) + dv.getInt32(4, true) * 4294967296;
        if (pages.length === 0) preskip = new DataView(bytes.buffer, scan + 27 + ns + 10, 2).getUint16(0, true);
        pages.push({ o: scan, e: scan + size, g, cont: bytes[scan + 5] & 1 });
        if (firstAudio < 0 && g > 0) firstAudio = pages.length - 1;
        scan += size;
      }
    }
    async function download() {
      const res = await fetch(src); if (!res.ok) throw new Error("http " + res.status);
      const len = +res.headers.get("content-length") || 0; st.total = len;
      bytes = new Uint8Array(len || 1 << 22);
      const rd = res.body.getReader();
      for (;;) {
        const { done, value } = await rd.read(); if (done) break;
        if (have + value.length > bytes.length) { const nb = new Uint8Array(Math.max(bytes.length * 2, have + value.length)); nb.set(bytes.subarray(0, have)); bytes = nb; }
        bytes.set(value, have); have += value.length; st.loaded = have; parsePages();
        if (pages.length && pages[pages.length - 1].g > 0) st.duration = Math.max(st.duration, (pages[pages.length - 1].g - preskip) / RATE);
        pump();
      }
      complete = true; parsePages(); if (pages.length) st.duration = (pages[pages.length - 1].g - preskip) / RATE; emit(); pump();
    }

    /* start decoding from the page that holds time t (seconds) */
    async function startAt(t) {
      const my = ++gen; await dec.reset();
      if (my !== gen) return;
      const T = Math.max(0, Math.round(t * RATE));
      let p = firstAudio;
      while (p + 1 < pages.length && pages[p].g - preskip <= T - 4800) p++;
      if (p <= firstAudio) { p = firstAudio; base = 0; drop = T; }
      else { const s = pages[p - 1].g + (pages[p].cont ? 960 : 0); base = s; drop = Math.max(0, T - s); }
      base += drop; played = 0; queued = 0; ended = false;
      node.port.postMessage({ reset: true });
      const head = bytes.slice(0, pages[firstAudio].o);
      feedPage = p; const r = await dec.decode(head); if (my !== gen) return; post(r);
      pump();
    }
    function post(r) {
      if (!r || !r.samplesDecoded || !r.channelData || r.channelData.length < NCH) return;
      let ch = r.channelData;
      if (drop > 0) { const k = Math.min(drop, r.samplesDecoded); drop -= k; if (k === r.samplesDecoded) return; ch = ch.map(a => a.subarray(k)); }
      ch = ch.slice(0, NCH).map(a => new Float32Array(a));
      queued += ch[0].length; node.port.postMessage({ data: ch }, ch.map(a => a.buffer));
    }
    async function pump() {
      if (busy || !node || feedPage < 0) return;
      busy = true;
      try {
        while (queued / RATE < AHEAD && feedPage < pages.length) {
          const my = gen; let e = feedPage; while (e < pages.length && pages[e].e - pages[feedPage].o < 98304) e++;
          if (e === feedPage) e++;
          const chunk = bytes.slice(pages[feedPage].o, pages[e - 1].e); feedPage = e;
          const r = await dec.decode(chunk); if (my !== gen) break; post(r);
        }
        if (complete && feedPage >= pages.length) { const r = await dec.flush(); post(r); node.port.postMessage({ end: true }); feedPage = pages.length + 1; }
      } catch (err) { st.error = String(err); emit(); }
      busy = false;
    }

    async function init() {
      const AC = window.AudioContext || window.webkitAudioContext;
      try { ctx = new AC({ sampleRate: RATE, latencyHint: "playback" }); } catch (e) { ctx = new AC(); }
      if (navigator.audioSession) try { navigator.audioSession.type = "playback"; } catch (e) {}
      const url = URL.createObjectURL(new Blob([WORKLET], { type: "application/javascript" }));
      const lib = await loadDecoder();
      await ctx.audioWorklet.addModule(url);
      node = new AudioWorkletNode(ctx, "spx-rot", { numberOfInputs: 0, numberOfOutputs: 1, outputChannelCount: [2] });
      node.connect(ctx.destination);
      node.port.onmessage = e => {
        played = e.data.played; queued = e.data.queued;
        if (e.data.empty && complete && feedPage > pages.length && st.playing) { st.playing = false; ended = true; node.port.postMessage({ on: false }); emit(); }
        pump();
      };
      node.port.postMessage({ yaw });
      dec = new lib.OggOpusDecoderWebWorker(); await dec.ready;
      download().catch(err => { st.error = String(err); emit(); });
      await new Promise(ok => { const w = () => firstAudio >= 0 ? ok() : st.error ? ok() : setTimeout(w, 50); w(); });
      if (st.error) throw new Error(st.error);
      await startAt(0);
      st.ready = true; emit();
    }
    let booting = null;
    const api = {
      state: st,
      /* call from a click: the audio context may only start inside a user gesture */
      play() {
        if (!booting) { booting = init().catch(err => { st.error = String(err); emit(); }); }
        if (ctx && ctx.state !== "running") ctx.resume();
        st.playing = true; emit();
        booting.then(async () => {
          if (st.error || !st.playing) return;
          if (ctx.state !== "running") await ctx.resume();
          if (ended) await startAt(0);
          node.port.postMessage({ on: true });
        });
      },
      pause() { st.playing = false; if (node) node.port.postMessage({ on: false }); emit(); },
      toggle() { st.playing ? api.pause() : api.play(); },
      seek(t) { if (!booting || !node || firstAudio < 0) return; startAt(Math.min(t, Math.max(0, st.duration - 0.1))); },
      time() { return Math.min(st.duration || 0, (base + played) / RATE); },
      /* a: how far the listener has turned, in radians (positive = towards the left) */
      setYaw(a) { yaw = -a; if (node) node.port.postMessage({ yaw }); },
      buffering() { return st.playing && (!st.ready || queued < 2400); },
      destroy() { gen++; st.playing = false; try { node && node.disconnect(); ctx && ctx.close(); dec && dec.free(); } catch (e) {} }
    };
    return api;
  }
  window.SpxRotate = { create, supported };
})();
