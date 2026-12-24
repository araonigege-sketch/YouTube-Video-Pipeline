"""Contact sheets with the first and last frame of every owner-clip shot (media/pd/yt_*), read from the built base clips.
Run after `compose <project> --no-render` and before the full render, and look at every sheet:
  python tools/shot_edges.py projects/<slug> <out folder> [--all]      (--all: stock clips too; --only 12,40: just these)
Catches what the automatic scans miss (ep10: a Dutch subtitle, a sliding name bar, half-faded dissolves, a tilted dark edge)."""
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from PIL import Image, ImageDraw

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from channels.by_design_with_joe.compose import load, plan_shots  # noqa: E402

W, H, PER = 480, 270, 24


def main():
    P, out = Path(sys.argv[1]), Path(sys.argv[2])
    out.mkdir(parents=True, exist_ok=True)
    ep, edit, ch, words = load(P)
    pre = "" if "--all" in sys.argv else "pd/yt_"
    shots = [(i, s) for i, s in enumerate(plan_shots(edit, words, ch["fps"], P))
             if not s.get("page") and str(s.get("src", "")).startswith(pre)]
    if "--only" in sys.argv:
        only = {int(x) for x in sys.argv[sys.argv.index("--only") + 1].split(",")}
        shots = [(i, s) for i, s in shots if i in only]

    def grab(i, s):
        clip, last = P / f"build/base/s{i:03d}.mp4", s["f1"] - s["f0"] - 1
        raw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(clip), "-vf", f"select='eq(n,0)+eq(n,{last})',scale={W}:{H}",
                              "-fps_mode", "passthrough", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True).stdout
        n = W * H * 3
        return [Image.frombytes("RGB", (W, H), raw[k * n:(k + 1) * n]) for k in range(len(raw) // n)]

    with ThreadPoolExecutor(4) as ex:
        frames = list(ex.map(lambda a: grab(*a), shots))
    for p in range(0, len(shots), PER):
        part = shots[p:p + PER]
        im = Image.new("RGB", (W * 4, H * ((len(part) + 1) // 2)))
        for j, ((i, s), fr) in enumerate(zip(part, frames[p:p + PER])):
            for t, a in enumerate(fr[:2]):
                ImageDraw.Draw(a).text((6, 4), f"{i} {('first', 'last')[t]} {s['t0']:.0f}s", fill="yellow", stroke_width=2,
                                       stroke_fill="black", font_size=20)
                im.paste(a, ((j % 2) * W * 2 + t * W, (j // 2) * H))
        f = out / f"edges{p // PER}.jpg"
        im.save(f, quality=88)
        print(f)
    print(f"{len(shots)} shots")


main()
