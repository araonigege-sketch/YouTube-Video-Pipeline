"""YouTube storyboard contact sheets: see a video's frames from this sandbox, where video downloads are blocked.

    python -m pipeline.storyboard <id|url> <out_dir> [--level sb0] [--from S] [--to S] [--per 12]

Fetches the storyboard sprite sheets (sb0 = 320x180 frames, one every few seconds) and writes contact sheets
sheet_NN.jpg with each frame's timestamp printed on it, plus frames.json (time of each frame). Use it to study a
reference video's look, or to pick in-points for clips the owner then downloads on their PC.
Timestamps are approximate (± one storyboard interval); confirm exact in-points on the downloaded file.
"""
from __future__ import annotations

import argparse
import json
import subprocess
import time
import urllib.request
from pathlib import Path

UA = "youtube-video-pipeline/1.0 (storyboard reference frames)"
META = ["--extractor-args", "youtube:player_client=web_safari", "--ignore-no-formats-error"]


def info(vid: str) -> dict:
    url = vid if vid.startswith("http") else f"https://www.youtube.com/watch?v={vid}"
    out = subprocess.run(["yt-dlp", *META, "-j", url], capture_output=True, text=True, check=True).stdout
    return json.loads(out)


def frames(d: dict, level: str = "sb0"):
    """Yield (time, sheet_index, x, y, w, h) for every storyboard frame."""
    f = next(f for f in d["formats"] if f["format_id"] == level)
    w, h, rows, cols = f["width"], f["height"], f["rows"], f["columns"]
    per = rows * cols
    n = 0
    t = 0.0
    for si, fr in enumerate(f["fragments"]):
        step = fr["duration"] / per
        for k in range(per):
            if t >= d["duration"]:
                return
            yield round(t, 1), si, (k % cols) * w, (k // cols) * h, w, h, fr["url"]
            t += step
            n += 1


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("video")
    ap.add_argument("out")
    ap.add_argument("--level", default="sb0")
    ap.add_argument("--from", dest="t0", type=float, default=0)
    ap.add_argument("--to", dest="t1", type=float, default=1e9)
    ap.add_argument("--per", type=int, default=12, help="frames per contact sheet")
    a = ap.parse_args(argv)
    out = Path(a.out)
    (out / "raw").mkdir(parents=True, exist_ok=True)
    d = info(a.video)
    sel = [f for f in frames(d, a.level) if a.t0 <= f[0] <= a.t1]
    got = {}
    for t, si, x, y, w, h, url in sel:
        p = out / "raw" / f"{si:03d}.jpg"
        if si not in got and not p.exists():
            req = urllib.request.Request(url, headers={"User-Agent": UA})
            p.write_bytes(urllib.request.urlopen(req, timeout=30).read())
            time.sleep(0.3)
        got[si] = p
    tiles = []
    for i, (t, si, x, y, w, h, _) in enumerate(sel):
        tp = out / "raw" / f"t{i:04d}.jpg"
        m, s = divmod(t, 60)
        lab = f"{int(m)}\\:{s:04.1f}"
        subprocess.run(["ffmpeg", "-v", "error", "-i", str(got[si]), "-vf",
                        f"crop={w}:{h}:{x}:{y},scale=480:-2,drawtext=text='{lab}':x=6:y=6:fontsize=22:"
                        "fontcolor=white:box=1:boxcolor=black@0.7", "-y", str(tp)], check=True)
        tiles.append(tp)
    for k in range(0, len(tiles), a.per):
        chunk = tiles[k:k + a.per]
        cols = 4
        ins = sum([["-i", str(p)] for p in chunk], [])
        while len(chunk) % cols:
            chunk.append(chunk[-1]); ins += ["-i", str(chunk[-1])]
        n = len(chunk)
        layout = "|".join(f"{(i % cols) * 480}_{(i // cols) * 270}" for i in range(n))
        subprocess.run(["ffmpeg", "-v", "error", *ins, "-filter_complex",
                        f"xstack=inputs={n}:layout={layout}", "-y", str(out / f"sheet_{k // a.per:02d}.jpg")], check=True)
    (out / "frames.json").write_text(json.dumps({"id": d["id"], "title": d.get("title"), "channel": d.get("channel"),
                                                 "duration": d["duration"], "times": [f[0] for f in sel]}, indent=1))
    print(f"{d['id']} | {d.get('channel')} | {d.get('title')} | {d['duration']}s | {len(sel)} frames, "
          f"{(len(sel) + a.per - 1) // a.per} sheets → {out}")


if __name__ == "__main__":
    main()
