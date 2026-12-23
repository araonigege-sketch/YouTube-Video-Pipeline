"""Find dissolves and leftover frames from the neighbouring scene inside the shots of an edit (vlogs and newsreels dissolve
between scenes; a hard-cut scan misses them). Run after the shot list is final, before the full render.
  python tools/baked_dissolves.py projects/<slug>
Prints suspects only: camera pans also match, so look at each one. Fix = move `from` into one scene (or split the shot)."""
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from channels.by_design_with_joe.compose import load, plan_shots, played_speed  # noqa: E402

W, H, FPS, C = 160, 90, 12, 6


def scan(P, s, fps):
    if s.get("page") or not str(s.get("src", "")).startswith("pd/"):
        return None
    d, v, f0 = (s["f1"] - s["f0"]) / fps, played_speed(P, s, fps), float(s.get("from", 0))
    st = max(0.0, f0 - 0.7)
    raw = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{st:.3f}", "-i", str(P / "media" / s["src"]), "-t", f"{f0 - st + d * v + 0.7:.3f}",
                          "-vf", f"fps={FPS},scale={W}:{H},format=gray", "-f", "rawvideo", "-"], capture_output=True).stdout
    a = np.frombuffer(raw, np.uint8).reshape(-1, H, W).astype(float)
    best = None
    for j in range(C, len(a) - C):
        p, m = a[j - C], a[j]
        w = a[j + C] - p
        diff = np.abs(w).mean()
        if diff < 9:
            continue
        al = float((m - p).ravel() @ w.ravel() / (w.ravel() @ w.ravel()))     # m = blend of the frames 0.5 s either side?
        res = np.abs(m - (p + al * w)).mean() / diff
        if 0.2 < al < 0.8 and res < 0.38 and (best is None or res < best[1]):
            best = (j / FPS + st, res, diff)
    if best and -0.45 < (best[0] - f0) / v < d + 0.45:
        return f"{s['t0']:8.2f}s  +{(best[0] - f0) / v:5.2f} of {d:.2f}s  residual {best[1]:.2f}  {s['src']}@{f0}  {s['at']}"


if __name__ == "__main__":
    P = Path(sys.argv[1])
    ep, edit, ch, words = load(P)
    shots = plan_shots(edit, words, ch["fps"], P)
    with ThreadPoolExecutor(3) as ex:
        for r in ex.map(lambda s: scan(P, s, ch["fps"]), shots):
            if r:
                print(r)
