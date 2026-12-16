"""Split a long owner-supplied reel (media/pd/<file>.mp4) into its shots and write them to media/pd/shots.json,
plus a labelled contact sheet of each shot's middle frame.

    python tools/reel_scenes.py projects/<slug>/media/pd/<reel>.mp4 <sheet.jpg>

compose --check uses shots.json to count uses per segment and to warn when a shot runs across a scene cut
(into a title card, an interview, another location). Pick in-points from the sheet; keep every `from` at least
0.1 s inside its segment, or the shot lands in the previous one (ep9: the wrong person on a named line).
Long single drone takes have no cuts: split them by hand every ~20 s in shots.json.
"""
import io
import json
import re
import subprocess
import sys
from pathlib import Path

from PIL import Image, ImageDraw

f, out = Path(sys.argv[1]), Path(sys.argv[2])
dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(f)],
                           capture_output=True, text=True).stdout)
r = subprocess.run(["ffmpeg", "-i", str(f), "-vf", "scale=320:-1,scdet=threshold=12", "-an", "-f", "null", "-"],
                   capture_output=True, text=True).stderr
cuts = [0.0] + [float(x) for x in re.findall(r"lavfi.scd.time: ([\d.]+)", r)] + [dur]
shots = [{"s": round(a, 2), "e": round(b, 2)} for a, b in zip(cuts, cuts[1:]) if b - a >= 1.2]
sj = f.parent / "shots.json"
d = json.loads(sj.read_text()) if sj.exists() else {}
d[f.name] = shots
sj.write_text(json.dumps(d, indent=1))
W, H, cols = 320, 180, 8
rows = (len(shots) + cols - 1) // cols
sheet = Image.new("RGB", (cols * W, rows * (H + 18)), "black")
dr = ImageDraw.Draw(sheet)
for i, s in enumerate(shots):
    t = (s["s"] + s["e"]) / 2
    p = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{t:.2f}", "-i", str(f), "-frames:v", "1", "-vf", f"scale={W}:{H}",
                        "-f", "image2pipe", "-vcodec", "png", "-"], capture_output=True).stdout
    x, y = (i % cols) * W, (i // cols) * (H + 18)
    if p:
        sheet.paste(Image.open(io.BytesIO(p)), (x, y))
    dr.text((x + 3, y + H + 2), f"#{i} {s['s']:.1f}-{s['e']:.1f}", fill="yellow")
sheet.save(out)
print(f.name, len(shots), "shots,", round(dur, 1), "s ->", out)
