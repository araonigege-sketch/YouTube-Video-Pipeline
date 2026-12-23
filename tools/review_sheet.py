"""Contact sheets of every shot in an edit: two frames per shot (just after its in-point, just before its out-point),
labelled with the start time and the narration phrase. Crops are applied, so burned-in captions that survive show up.

    python tools/review_sheet.py projects/<slug> <out_prefix>     -> <out_prefix>00.jpg, 01.jpg, ... (48 shots per sheet)

Review every sheet before a full render: does each frame show what its words say? Wrong person on a named line,
title cards, subtitles, clocks, logos and black frames are the usual misses.
"""
import io
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from PIL import Image, ImageDraw  # noqa: E402

from channels.by_design_with_joe.compose import load, plan_shots, played_speed  # noqa: E402

P, OUT = Path(sys.argv[1]), sys.argv[2]
ep, edit, ch, words = load(P)
shots = plan_shots(edit, words, ch["fps"], P)
W, H = 300, 169


def frame(src, t, crop=None):
    cf = f"crop=iw*{crop[2]}:ih*{crop[3]}:iw*{crop[0]}:ih*{crop[1]}," if crop else ""
    p = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{t:.2f}", "-i", str(P / "media" / src), "-frames:v", "1", "-vf",
                        cf + f"scale={W}:{H}:force_original_aspect_ratio=decrease,pad={W}:{H}:(ow-iw)/2:(oh-ih)/2",
                        "-f", "image2pipe", "-vcodec", "png", "-"], capture_output=True).stdout
    return Image.open(io.BytesIO(p)) if p else Image.new("RGB", (W, H), "red")


tiles = []
for s in shots:
    lab = f"{s['t0']:.0f}s {str(s.get('at'))[:44]}"
    if s.get("page") == "photo":
        try:
            im = Image.open(P / "media" / s["src"]).convert("RGB")
            im.thumbnail((W, H))
            a = b = im
        except FileNotFoundError:
            a = b = Image.new("RGB", (W, H), "red")
            lab += " MISSING"
    elif s.get("src"):
        f = float(s.get("from", 0))
        d = (s["t1"] - s["t0"]) * played_speed(P, s, ch["fps"])
        a, b = frame(s["src"], f + 0.3, s.get("crop")), frame(s["src"], f + max(0.4, d - 0.3), s.get("crop"))
    else:
        a = b = Image.new("RGB", (W, H), (60, 50, 40))
        lab += f" [{s.get('page')} {s.get('name', '')}]"
    tiles.append((lab, a, b))

cols, rows = 4, 12
for k in range(0, len(tiles), cols * rows):
    chunk = tiles[k:k + cols * rows]
    sh = Image.new("RGB", (cols * (2 * W + 10), ((len(chunk) + cols - 1) // cols) * (H + 16)), "black")
    d = ImageDraw.Draw(sh)
    for i, (lab, a, b) in enumerate(chunk):
        x, y = (i % cols) * (2 * W + 10), (i // cols) * (H + 16)
        sh.paste(a, (x, y))
        sh.paste(b, (x + W, y))
        d.text((x + 2, y + H + 2), lab, fill="yellow")
    sh.save(f"{OUT}{k // (cols * rows):02d}.jpg", quality=70)
print(len(tiles), "shots")
