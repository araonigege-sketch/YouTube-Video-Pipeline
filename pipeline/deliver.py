"""The owner's delivery copy, straight from the rendered shots: 1080p x264 (preset slow), AAC 192k, about 210 MB.

  python -m pipeline.deliver projects/<slug> [--mb 210]        after compose; writes out/<slug>_share.mp4

Every shot starts on a hard cut, so each is encoded on its own (four at once) at one constant quality, chosen from a sample so the
file lands on the target size. That gives the picture of a 2-pass encode without the first pass, and the encoded shots are cached in
build/deliver: after a fix, only the changed shots are encoded again. Whites and blacks are held to the video range; the sound is
taken down 0.6 dB because AAC overshoots.
"""
from __future__ import annotations

import hashlib
import json
import math
import os
import subprocess
import sys
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from .util import PipelineError, duration, ffmpeg

FPS = 30
AUDIO_KBPS = 192


def _encode(files: list[str], crf: float, work: Path) -> Path:
    h = hashlib.md5(f"1 {crf}".encode())
    for f in files:
        st = os.stat(f)
        h.update(f"{f} {st.st_size} {st.st_mtime_ns}".encode())
    out = work / f"{h.hexdigest()[:20]}.mp4"
    if out.exists():
        return out
    lst, tmp = out.with_suffix(".txt"), out.with_suffix(".part.mp4")
    lst.write_text("".join(f"file '{f}'\n" for f in files))
    ffmpeg(["-threads", "1", "-f", "concat", "-safe", "0", "-i", lst, "-an", "-vf", "limiter=min=16:max=235:planes=1,format=yuv420p",
            "-c:v", "libx264", "-preset", "slow", "-crf", crf, "-threads", "1", "-x264-params", "stitchable=1", "-r", FPS,
            "-video_track_timescale", "15360", tmp])
    lst.unlink()
    tmp.rename(out)
    return out


def deliver(P: Path, mb: float = 210, log=print) -> Path:
    P, t0 = Path(P).resolve(), time.time()
    shots = json.loads((P / "build/fast/shots.json").read_text())          # [{"n": frames, "files": [...]}, ...]
    frames = sum(s["n"] for s in shots)
    work = P / "build/deliver"
    work.mkdir(parents=True, exist_ok=True)
    budget = mb * 1e6 - frames / FPS * AUDIO_KBPS * 125
    size = lambda fs: sum(f.stat().st_size for f in fs)                    # noqa: E731
    with ThreadPoolExecutor(max(1, os.cpu_count() or 1)) as ex:
        run = lambda sel, q: list(ex.map(lambda s: _encode(s["files"], q, work), sel))   # noqa: E731
        sample = shots[::12]
        share = sum(s["n"] for s in sample) / frames
        a, b = size(run(sample, 26)) / share, size(run(sample, 30)) / share
        slope = math.log(a / b) / 4
        crf = min(30.0, max(17.0, round((26 + math.log(a / budget) / slope) * 4) / 4))
        log(f"quality {crf} chosen from {len(sample)} shots ({time.time() - t0:.0f}s)")
        for _ in range(3):
            parts = run(shots, crf)
            got = size(parts)
            if got <= budget * 1.03 or crf >= 32:
                break
            crf = math.ceil((crf + math.log(got / budget) / slope) * 4) / 4    # the sample misjudged it: too big to send
            log(f"{got / 1e6:.0f} MB is over; again at quality {crf}")
    lst = work / "list.txt"
    lst.write_text("".join(f"file '{f}'\n" for f in parts))
    out = P / "out" / f"{P.name}_share.mp4"
    out.parent.mkdir(exist_ok=True)
    ffmpeg(["-f", "concat", "-safe", "0", "-i", lst, "-i", P / "build/hf/assets/audio.wav", "-map", "0:v", "-map", "1:a", "-c:v", "copy",
            "-af", "volume=-0.6dB", "-c:a", "aac", "-b:a", f"{AUDIO_KBPS}k", "-movflags", "+faststart", out])
    r = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v", "-show_entries", "packet=pts", "-of", "csv=p=0", str(out)],
                       capture_output=True, text=True).stdout.split()
    pts = sorted(int(x.strip(",")) for x in r)
    if len(pts) != frames or any(y - x != 15360 // FPS for x, y in zip(pts, pts[1:])):
        raise PipelineError(f"{out.name}: {len(pts)} frames (the edit has {frames}) or uneven frame times")
    log(f"{out.name}: {out.stat().st_size / 1e6:.0f} MB, {duration(out):.2f}s, {frames} evenly spaced frames, {time.time() - t0:.0f}s of work")
    return out


if __name__ == "__main__":
    deliver(Path(sys.argv[1]), float(sys.argv[sys.argv.index("--mb") + 1]) if "--mb" in sys.argv else 210)
