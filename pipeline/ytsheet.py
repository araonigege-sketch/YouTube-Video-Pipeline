"""Preview a YouTube video from this sandbox, where YouTube serves no video (bot check) but does serve storyboards.

  python -m pipeline.ytsheet <url-or-id> <out.jpg> [--cols 8]

Downloads the largest storyboard (the preview frames YouTube shows when you scrub, usually 160x90 or 320x180, one
frame every few seconds) and lays the frames out as one contact sheet, each stamped with its time in the video.
Use it to pick clips and timestamps before the owner's PC downloads the real file (pipeline.yt / PC_DOWNLOAD_PROMPT).
Prints licence, channel, duration and the frame interval.
"""
from __future__ import annotations

import argparse
import io
import json
import subprocess
import sys
import urllib.request

from PIL import Image, ImageDraw

UA = "youtube-video-pipeline/1.0 (documentary editing; contact via repo)"


def info(url: str) -> dict:
    if not url.startswith("http"):
        url = f"https://www.youtube.com/watch?v={url}"
    r = subprocess.run(["yt-dlp", "-J", "--no-warnings", "--skip-download", "--ignore-no-formats-error",
                        "--extractor-args", "youtube:player_client=web_safari", url], capture_output=True, text=True)
    if r.returncode or not r.stdout.strip() or r.stdout.strip() == "null":
        sys.exit(r.stderr.strip()[-400:] or "no info")
    return json.loads(r.stdout)


def sheet(url: str, out: str, cols: int = 8):
    d = info(url)
    sbs = [f for f in d.get("formats", []) if f.get("format_id", "").startswith("sb")]
    if not sbs:
        sys.exit("no storyboard")
    sb = max(sbs, key=lambda f: f["width"])
    w, h, rows, cs = sb["width"], sb["height"], sb["rows"], sb["columns"]
    dur = d.get("duration") or 0
    frames = []
    for frag in sb["fragments"]:
        req = urllib.request.Request(frag["url"], headers={"User-Agent": UA})
        img = Image.open(io.BytesIO(urllib.request.urlopen(req, timeout=60).read())).convert("RGB")
        for r in range(rows):
            for c in range(cs):
                frames.append(img.crop((c * w, r * h, (c + 1) * w, (r + 1) * h)))
    n = len(frames)
    step = dur / n if n else 0
    # drop trailing blank tiles (the last sheet is often part-filled)
    while frames and max(frames[-1].convert("L").getextrema()) < 8:
        frames.pop()
    n = len(frames)
    sc = 2 if w <= 160 else 1
    tw, th = w * sc, h * sc
    lab = 16
    R = (n + cols - 1) // cols
    canvas = Image.new("RGB", (cols * tw, R * (th + lab)), (20, 20, 20))
    dr = ImageDraw.Draw(canvas)
    for i, f in enumerate(frames):
        x, y = (i % cols) * tw, (i // cols) * (th + lab)
        canvas.paste(f.resize((tw, th)), (x, y + lab))
        t = i * step
        dr.text((x + 3, y + 2), f"{int(t // 60)}:{t % 60:04.1f}", fill=(255, 220, 0))
    canvas.save(out, quality=88)
    print(f"{d['id']} | {d.get('license') or 'standard'} | {d.get('channel')} | {dur}s | {n} frames, every {step:.1f}s, "
          f"{w}x{h} | {d.get('title')}")


if __name__ == "__main__":
    ap = argparse.ArgumentParser(prog="ytsheet")
    ap.add_argument("url")
    ap.add_argument("out")
    ap.add_argument("--cols", type=int, default=8)
    a = ap.parse_args()
    sheet(a.url, a.out, a.cols)
