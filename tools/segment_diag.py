"""Diagnostic for find_segment.py: which stretches of audio recur ACROSS episodes.

The theme music is the same recording in every episode, while the talk is always different,
so a stretch that matches between two different episodes is almost certainly the theme.
Writes tools/segment_diag.txt (times only, no audio). Run by .github/workflows/segment.yml, mode "diag".
"""
import json, pathlib, tempfile, urllib.request, time
import numpy as np
from find_segment import decode, melspec, SR, HOP, ROOT, DATA

FPS = SR / HOP
W = int(4 * FPS)  # 4-second stretches


def top_matches(A, B, k=5, block=1500):
    """Best 4-second diagonal matches between A and B: list of (i, j, score) in frames."""
    n1, n2 = A.shape[0] - W, B.shape[0] - W
    best = np.full(n2, -1.0, np.float32); arg = np.zeros(n2, np.int64)
    for s in range(0, n1, block):
        e = min(n1, s + block)
        M = A[s:e + W] @ B.T
        acc = np.zeros((e - s, n2), np.float32)
        for q in range(W):
            acc += M[q:q + e - s, q:q + n2]
        acc /= W
        i = acc.argmax(axis=0); v = acc[i, np.arange(n2)]
        upd = v > best; best[upd] = v[upd]; arg[upd] = i[upd] + s
    out, c = [], best.copy()
    for _ in range(k):
        j = int(c.argmax()); out.append((int(arg[j]), j, float(c[j])))
        c[max(0, j - int(30 * FPS)):j + int(30 * FPS)] = -1
    return out


def mmss(f, off=0):
    t = round(f / FPS + off); return f"{t // 60}:{t % 60:02d}"


def main():
    eps = json.loads(DATA.read_text())["episodes"]
    F = {}
    for e in eps:
        with tempfile.NamedTemporaryFile(suffix=".mp3") as f:
            req = urllib.request.Request(e["mp3"], headers={"User-Agent": "iancecilscott.com segment finder"})
            f.write(urllib.request.urlopen(req, timeout=300).read()); f.flush()
            F[e["n"]] = melspec(decode(f.name))
    lines = []
    O, M0, M1 = int(240 * FPS), int(6 * 60 * FPS), int(36 * 60 * FPS)
    ns = [e["n"] for e in eps]
    lines.append("OPENING (first 4 min), episode pairs: time in A / time in B / score")
    for a, b in zip(ns, ns[1:]):
        r = top_matches(F[a][:O], F[b][:O], k=3)
        lines.append(f"ep{a} vs ep{b}: " + "  ".join(f"{mmss(i)}/{mmss(j)} {s:.2f}" for i, j, s in r))
    lines.append("")
    lines.append("MIDDLE (6 to 36 min), episode pairs: time in A / time in B / score")
    for a, b in zip(ns, ns[1:]):
        t = time.time()
        r = top_matches(F[a][M0:M1], F[b][M0:M1], k=5)
        lines.append(f"ep{a} vs ep{b}: " + "  ".join(f"{mmss(i, 360)}/{mmss(j, 360)} {s:.2f}" for i, j, s in r) + f"   ({time.time() - t:.0f}s)")
        print(lines[-1], flush=True)
    (ROOT / "tools" / "segment_diag.txt").write_text("\n".join(lines) + "\n")


if __name__ == "__main__":
    main()
