"""List every stretch of a finished film where the page sits empty (≥ 0.6 s): nothing drawn yet, waiting for the narrator.

  python3 -m channels.paper_explainer.blank_check projects/<ep>/out/<ep>.mp4

The black-to-white brand intro and the last seconds of the outro are expected to show up; anything else is a scene to fill sooner.
"""
import subprocess
import sys

import numpy as np

W, H, FPS = 320, 180, 5


def run(path, least=.6, level=.0022):
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-i", str(path), "-an", "-vf", f"fps={FPS},scale={W}:{H},format=gray",
                          "-f", "rawvideo", "-"], stdout=subprocess.PIPE)
    found, start, i = [], None, 0
    while True:
        raw = p.stdout.read(W * H)
        empty = False
        if len(raw) == W * H:
            a = np.frombuffer(raw, np.uint8).reshape(H, W).astype(int)
            edges = np.abs(np.diff(a, axis=1))[:-1] + np.abs(np.diff(a, axis=0))[:, :-1]
            empty = (edges > 40).mean() < level
        if empty and start is None:
            start = i
        if not empty and start is not None:
            if (i - start) / FPS >= least:
                found.append((start / FPS, (i - start) / FPS))
            start = None
        if len(raw) < W * H:
            return found
        i += 1


if __name__ == "__main__":
    for t, d in run(sys.argv[1]):
        print(f"{int(t // 60)}:{t % 60:04.1f}  empty for {d:.1f} s")
