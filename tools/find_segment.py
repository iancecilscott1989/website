"""Find where the ScientificHi-Fi segment starts in each episode, from the theme music.

Every Scientificast episode opens with the same theme ("Investigation Short"), and the
same theme comes back, in a short version, when the show hands over to Ian's segment
(the "esterna"), roughly 12 to 25 minutes in. This script listens for that return:

1. decode each episode (ffmpeg, mono, 16 kHz) and turn it into a log-mel spectrogram;
2. compare the middle (FROM to TO minutes) of the episode with the middle of a neighbouring
   episode: the theme is the same recording every time while the talk never is, so the one
   4-second stretch that occurs in both is the theme;
3. walk back along that match to where the two episodes stop sounding the same: that is
   where the theme, and the segment, begins.
   Two neighbours are used; the result is saved only if they agree (within 6 s) and at least
   one match is strong and clearly beats the runner-up. Otherwise it is logged as unsure.

The audio is downloaded only onto GitHub's temporary machine to be analysed, never kept or
published: the site keeps playing every episode from Spreaker, the official host.

It only fills episodes whose "start" is empty, unless --force is given, so a start
second set by hand is never overwritten. Results and scores go to tools/segment_log.txt.

Run by .github/workflows/podcast.yml (the site's own machine has no access to the
audio host). Needs ffmpeg and numpy.
"""
import json, pathlib, subprocess, sys, tempfile, urllib.request
import numpy as np

ROOT = pathlib.Path(__file__).resolve().parent.parent
DATA = ROOT / "podcast.json"
LOG = ROOT / "tools" / "segment_log.txt"
SR, HOP, NFFT, MELS = 16000, 1600, 2048, 48   # 10 frames per second
WIN_S = 4                                    # 4-second stretches
FROM_S, TO_S = 6 * 60, 36 * 60               # where the segment can start
MIN_SCORE, MIN_MARGIN = 0.65, 0.12            # the theme must match well and clearly beat the runner-up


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


def top_pair(A, B, W, block=1500):
    """Best diagonal match between two feature sequences: (i, j, score, runner-up score)."""
    n1, n2 = A.shape[0] - W, B.shape[0] - W
    best = np.full(n2, -1.0, np.float32); arg = np.zeros(n2, np.int64)
    for s0 in range(0, n1, block):
        e0 = min(n1, s0 + block)
        M = A[s0:e0 + W] @ B.T
        acc = np.zeros((e0 - s0, n2), np.float32)
        for q in range(W):
            acc += M[q:q + e0 - s0, q:q + n2]
        acc /= W
        r = acc.argmax(axis=0); v = acc[r, np.arange(n2)]
        upd = v > best; best[upd] = v[upd]; arg[upd] = r[upd] + s0
    j = int(best.argmax()); c = best.copy()
    c[max(0, j - int(30 * SR / HOP)):j + int(30 * SR / HOP)] = -1
    return int(arg[j]), j, float(best[j]), float(c.max())


def find(X, R):
    """Where the theme returns in episode X, found by matching it against another episode R.

    The theme is the same recording in every episode and the talk never is, so the one stretch
    of X's middle that also occurs in R's middle is the theme. Then walk back along the match
    to the first frame where the two still sound the same: that is where the theme starts.
    Returns (start second, score, runner-up)."""
    fps = SR / HOP
    a0, a1 = int(FROM_S * fps), int(TO_S * fps)
    W = int(WIN_S * fps)
    i, j, score, second = top_pair(X[a0:a1], R[a0:a1], W)
    i += a0; j += a0
    sim = lambda k: float(np.mean(np.sum(X[i - k:i - k + 5] * R[j - k:j - k + 5], axis=1)))
    k = 0
    while i - k - 1 >= 0 and j - k - 1 >= 0 and k < 60 * fps and sim(k + 1) > 0.6:
        k += 1
    return round((i - k) / fps), score, second


def load(url):
    with tempfile.NamedTemporaryFile(suffix=".mp3") as f:
        req = urllib.request.Request(url, headers={"User-Agent": "iancecilscott.com segment finder"})
        f.write(urllib.request.urlopen(req, timeout=300).read()); f.flush()
        return melspec(decode(f.name))


def main():
    force = "--force" in sys.argv
    dry = "--dry" in sys.argv                     # only write the log, leave podcast.json alone
    data = json.loads(DATA.read_text())
    eps = data["episodes"]
    todo = [e for e in eps if force or e.get("start") in (None, "", 0)]
    if not todo or len(eps) < 2:
        return
    F = {}
    def feats(e):
        if e["n"] not in F: F[e["n"]] = load(e["mp3"])
        return F[e["n"]]
    lines = []
    for e in todo:
        k = eps.index(e)
        refs = [eps[r] for r in (k - 1, k + 1, k - 2) if 0 <= r < len(eps) and r != k][:2]
        res = [find(feats(e), feats(r)) for r in refs]
        starts = [r[0] for r in res]
        ok = any(sc >= MIN_SCORE and sc - sec >= MIN_MARGIN for _, sc, sec in res) and max(starts) - min(starts) <= 6
        start = min(starts)
        lines.append(f'{e["n"]}\t{e.get("date")}\tstart {start // 60}:{start % 60:02d} ({start} s)\t'
                     + "  ".join(f"vs {r['n']}: {st}s score {sc:.2f} next {sec:.2f}" for r, (st, sc, sec) in zip(refs, res))
                     + f'\t{"OK" if ok else "UNSURE, not saved"}')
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
