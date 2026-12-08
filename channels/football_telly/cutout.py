"""Cut a person out of a photo or a video frame for the Football Telly cut-out pages.

  python -m channels.football_telly.cutout <image|video> <out.png> [--at SECONDS] [--crop l,t,r,b] [--height 1000]

--at takes a frame from a video; --crop (fractions) narrows to one person first. The result is trimmed to the
person, scaled so its height is --height px (never upscaled past 1.6x) and saved as RGBA PNG.
"""
from __future__ import annotations

import argparse
import io
import subprocess
from pathlib import Path

from PIL import Image


def frame(video: Path, at: float) -> Image.Image:
    png = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{at:.3f}", "-i", str(video), "-frames:v", "1", "-f", "image2pipe",
                          "-vcodec", "png", "-"], capture_output=True, check=True).stdout
    return Image.open(io.BytesIO(png)).convert("RGB")


def _main_figure(out: Image.Image) -> Image.Image:
    """Keep only the largest solid shape (the person); drop stray limbs, logos and faint ghosts."""
    import numpy as np
    from scipy import ndimage
    a = np.array(out.getchannel("A")).astype(np.float32)
    lab, n = ndimage.label(a > 128)
    if n > 1:
        sizes = ndimage.sum(np.ones_like(a), lab, range(1, n + 1))
        keep = ndimage.binary_dilation(lab == (1 + int(np.argmax(sizes))), iterations=4)
        a = np.where(keep, a, 0)
    a = np.where(a < 60, 0, a)                     # faint halo of background the matte half-kept
    out.putalpha(Image.fromarray(a.astype(np.uint8)))
    return out


def cut(im: Image.Image, crop=None, height=1000) -> Image.Image:
    from rembg import new_session, remove
    if crop:
        l, t, r, b = crop
        W, H = im.size
        im = im.crop((int(W * l), int(H * t), int(W * (1 - r)), int(H * (1 - b))))
    out = remove(im, session=new_session("isnet-general-use"), alpha_matting=True,
                 alpha_matting_foreground_threshold=235, alpha_matting_background_threshold=20)
    out = _main_figure(out)
    box = out.getchannel("A").point(lambda v: 255 if v > 24 else 0).getbbox()
    if box:
        out = out.crop(box)
    k = min(height / out.height, 1.6)
    if abs(k - 1) > 0.01:
        out = out.resize((round(out.width * k), round(out.height * k)), Image.LANCZOS)
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("src")
    ap.add_argument("out")
    ap.add_argument("--at", type=float)
    ap.add_argument("--crop")
    ap.add_argument("--height", type=int, default=1000)
    a = ap.parse_args()
    src = Path(a.src)
    im = frame(src, a.at) if a.at is not None else Image.open(src).convert("RGB")
    crop = [float(v) for v in a.crop.split(",")] if a.crop else None
    out = cut(im, crop, a.height)
    Path(a.out).parent.mkdir(parents=True, exist_ok=True)
    out.save(a.out)
    print(f"{a.out}: {out.width}x{out.height}")


if __name__ == "__main__":
    main()
