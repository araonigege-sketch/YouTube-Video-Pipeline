"""Find flash frames: footage shots whose first or last frames belong to a neighbouring scene of the source.
  python tools/edge_flash.py projects/<slug>      (reads edit.yaml; run after `compose --check` is clean)"""
import subprocess, sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import numpy as np
import yaml
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from channels.by_design_with_joe.compose import played_speed
from pipeline.words import Words
P = Path(sys.argv[1]); E = yaml.safe_load((P / "edit.yaml").read_text()); W = Words.load(P / "words.json")
T, prev = [], 0.0
for s in E["shots"]:
    prev = 0.0 if s["at"] in (0, "0") else W.T(s["at"], after=max(0, prev - 1)); T.append(prev)
T.append(E["range"][1])


def grab(src, a, n):
    r = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{max(0, a):.3f}", "-i", str(src), "-frames:v", str(n), "-vf", "scale=64:36,format=gray",
                        "-f", "rawvideo", "-"], capture_output=True).stdout
    return np.frombuffer(r, np.uint8).reshape(-1, 36, 64).astype(float)


def one(i):
    s = E["shots"][i]; src = P / "media" / str(s.get("src"))
    if src.suffix != ".mp4" or not str(s["src"]).startswith("pd/"): return None
    d = T[i + 1] - T[i]; a = float(s.get("from", 0)); b = a + d * played_speed(P, s, 30); out = []
    for name, f in (("start", grab(src, a, 8)), ("end", grab(src, b - .3, 9))):
        if len(f) < 3: out.append(name + " missing"); continue
        step = np.abs(np.diff(f, axis=0)).mean((1, 2))
        if step.max() > 12 and step.max() > 4 * np.median(step): out.append(f"{name} jump {step.max():.0f} at frame {step.argmax() + 1}")
    return (T[i], s["src"], a, s["at"], out) if out else None


with ThreadPoolExecutor(3) as ex:
    for r in filter(None, ex.map(one, range(len(E["shots"])))): print(f"{r[0]:7.1f} {r[1]}@{r[2]} | {str(r[3])[:40]} | {'; '.join(r[4])}")
