"""Find where the ScientificHi-Fi segment starts in each episode, from the theme music.

Every Scientificast episode opens with the same theme ("Investigation Short"), and the
same theme comes back, in a short version, when the show hands over to Ian's segment
(the "esterna"), roughly 12 to 25 minutes in. This script listens for that return:

1. decode the episode (ffmpeg, mono, 16 kHz) and turn it into a log-mel spectrogram;
2. compare every 3-second window of the first two minutes (where the opening theme is)
   with every window between FROM and TO minutes, using cosine similarity of frames;
3. the best-matching later window is the theme coming back: its time is the start.
   It is saved only if it clearly beats the runner-up (MIN_MARGIN); otherwise it is logged as unsure.

It only fills episodes whose "start" is empty, unless --force is given, so a start
second set by hand is never overwritten. Results, scores and margins go to tools/segment_log.txt.

Run by .github/workflows/podcast.yml (the site's own machine has no access to the
audio host). Needs ffmpeg and numpy.
"""
import json, pathlib, subprocess, sys, tempfile, urllib.request
import numpy as np

ROOT = pathlib.Path(__file__).resolve().parent.parent
DATA = ROOT / "podcast.json"
LOG = ROOT / "tools" / "segment_log.txt"
SR, HOP, NFFT, MELS = 16000, 1600, 2048, 48   # 10 frames per second
OPEN_S, WIN_S = 120, 3                       # opening theme looked for in the first 2 minutes; 3-second windows
FROM_S, TO_S = 8 * 60, 35 * 60               # where the segment can start
MIN_MARGIN = 0.08                            # how clearly the best match beats the runner-up; below this it is not trusted


def decode(src):
    out = subprocess.run(["ffmpeg", "-v", "error", "-i", src, "-t", str(TO_S + 60), "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"],
                         check=True, capture_output=True).stdout
    return np.frombuffer(out, dtype=np.float32)


def melspec(x):
    n = 1 + (len(x) - NFFT) // HOP
    win = np.hanning(NFFT).astype(np.float32)
    spec = np.empty((n, NFFT // 2 + 1), dtype=np.float32)
    for s in range(0, n, 2000):                   # in chunks, to keep memory low
        e = min(n, s + 2000)
        idx = np.arange(NFFT)[None, :] + HOP * np.arange(s, e)[:, None]
        spec[s:e] = np.abs(np.fft.rfft(x[idx] * win, axis=1)) ** 2
    hz = lambda m: 700 * (10 ** (m / 2595) - 1)
    mel = lambda f: 2595 * np.log10(1 + f / 700)
    pts = hz(np.linspace(mel(60), mel(7000), MELS + 2))
    bins = np.floor((NFFT + 1) * pts / SR).astype(int)
    fb = np.zeros((MELS, spec.shape[1]), dtype=np.float32)
    for m in range(1, MELS + 1):
        a, b, c = bins[m - 1], bins[m], bins[m + 1]
        if b > a: fb[m - 1, a:b] = (np.arange(a, b) - a) / (b - a)
        if c > b: fb[m - 1, b:c] = (c - np.arange(b, c)) / (c - b)
    L = np.log(spec @ fb.T + 1e-6)
    L -= L.mean(axis=1, keepdims=True)            # remove loudness, keep timbre and pitch shape
    D = np.vstack([np.zeros((1, MELS), np.float32), np.diff(L, axis=0)])   # how the sound changes: onsets, chord changes
    S = np.hstack([L / (np.linalg.norm(L, axis=1, keepdims=True) + 1e-9),
                   D / (np.linalg.norm(D, axis=1, keepdims=True) + 1e-9)]) / np.sqrt(2)
    return S.astype(np.float32)


def find(x):
    S = melspec(x)
    fps = SR / HOP
    A = S[: int(OPEN_S * fps)]
    B0 = int(FROM_S * fps)
    B = S[B0: int(TO_S * fps)]
    W = int(WIN_S * fps)
    M = A @ B.T                                   # frame-by-frame similarity
    n1, n2 = M.shape[0] - W, M.shape[1] - W
    acc = np.zeros((n1, n2), dtype=np.float32)
    for k in range(W):                            # average along diagonals: a 3-second stretch that matches in order
        acc += M[k:k + n1, k:k + n2]
    acc /= W
    col = acc.max(axis=0)                         # best match for every later moment
    j = int(np.argmax(col)); i = int(np.argmax(acc[:, j]))
    away = np.abs(np.arange(n2) - j) > 30 * fps   # the runner-up, at least 30 s away
    margin = float(col[j] - col[away].max()) if away.any() else 1.0
    c, top = col.copy(), []
    for _ in range(3):                            # the three best candidates, for the log
        k = int(np.argmax(c)); top.append(f"{round((B0 + k) / fps)}s:{c[k]:.2f}")
        c[max(0, k - int(30 * fps)):k + int(30 * fps)] = -1
    find.top = " ".join(top)
    return round((B0 + j) / fps), round(i / fps), float(col[j]), margin


def features():
    """Diagnostic mode: save the raw log-mel spectrogram of each episode (no audio) for analysis elsewhere."""
    out = ROOT / "features"; out.mkdir(exist_ok=True)
    for e in json.loads(DATA.read_text())["episodes"]:
        with tempfile.NamedTemporaryFile(suffix=".mp3") as f:
            req = urllib.request.Request(e["mp3"], headers={"User-Agent": "iancecilscott.com segment finder"})
            f.write(urllib.request.urlopen(req, timeout=300).read()); f.flush()
            x = decode(f.name)
        n = 1 + (len(x) - NFFT) // HOP
        win = np.hanning(NFFT).astype(np.float32)
        spec = np.empty((n, NFFT // 2 + 1), dtype=np.float32)
        for s0 in range(0, n, 2000):
            e0 = min(n, s0 + 2000)
            idx = np.arange(NFFT)[None, :] + HOP * np.arange(s0, e0)[:, None]
            spec[s0:e0] = np.abs(np.fft.rfft(x[idx] * win, axis=1)) ** 2
        hz = lambda m: 700 * (10 ** (m / 2595) - 1)
        mel = lambda f: 2595 * np.log10(1 + f / 700)
        pts = hz(np.linspace(mel(60), mel(7000), 66)); bins = np.floor((NFFT + 1) * pts / SR).astype(int)
        fb = np.zeros((64, spec.shape[1]), dtype=np.float32)
        for m in range(1, 65):
            a, b, c = bins[m - 1], bins[m], bins[m + 1]
            if b > a: fb[m - 1, a:b] = (np.arange(a, b) - a) / (b - a)
            if c > b: fb[m - 1, b:c] = (c - np.arange(b, c)) / (c - b)
        np.save(out / f'ep{e["n"]}.npy', np.log(spec @ fb.T + 1e-6).astype(np.float16))
        print("features", e["n"], n, flush=True)


def main():
    if "--features" in sys.argv:
        return features()
    force = "--force" in sys.argv
    dry = "--dry" in sys.argv                     # only write the log, leave podcast.json alone
    data = json.loads(DATA.read_text())
    lines = []
    for e in data["episodes"]:
        if e.get("start") not in (None, "", 0) and not force:
            continue
        with tempfile.NamedTemporaryFile(suffix=".mp3") as f:
            req = urllib.request.Request(e["mp3"], headers={"User-Agent": "iancecilscott.com segment finder"})
            f.write(urllib.request.urlopen(req, timeout=300).read()); f.flush()
            start, ref, score, margin = find(decode(f.name))
        ok = margin >= MIN_MARGIN
        lines.append(f'{e.get("n")}\t{e.get("date")}\tstart {start // 60}:{start % 60:02d} ({start} s)\t'
                     f'theme at {ref} s in the opening\tscore {score:.3f}\tmargin {margin:.3f}\t{"OK" if ok else "UNSURE, not saved"}\ttop {find.top}')
        print(lines[-1], flush=True)
        if ok and not dry:
            e["start"] = start
            e["start_auto"] = True
    if lines and not dry:
        DATA.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n")
    if lines:
        with LOG.open("a") as g:
            g.write("\n".join(lines) + "\n")


if __name__ == "__main__":
    main()
