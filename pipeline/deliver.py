"""The owner's delivery copy, straight from the rendered shots: 1080p x264 (preset slow), AAC 192k, about 210 MB.

  python -m pipeline.deliver projects/<slug> [--mb 210]        after compose; writes out/<slug>_share.mp4

Every shot starts on a hard cut, so each is encoded on its own (four at once) at one constant quality set by the film's length;
if the file comes out too big, the shots that cost most (grain, water, leaves) give up a little until it fits. Measured on ep10: the
picture of the old 2-pass encode at the same size. Encoded shots are cached in build/deliver, so most are done ahead of time
(compose --ahead) and a fix costs only the changed shots. Whites and blacks are held to the video range; the sound is taken down
0.6 dB because AAC overshoots.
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
    h = hashlib.md5(f"2 {crf}".encode())
    for f in files:
        st = os.stat(f)                              # not the name: a clip keeps its content when the shot number moves
        h.update(f"{st.st_size} {st.st_mtime_ns}".encode())
    out = work / f"{h.hexdigest()[:20]}.mp4"
    if out.exists():
        return out
    lst, tmp = out.with_suffix(".txt"), out.with_suffix(".part.mp4")
    lst.write_text("".join(f"file '{f}'\n" for f in files))
    ffmpeg(["-threads", "1", "-f", "concat", "-safe", "0", "-i", lst, "-map", "0:v:0", "-vf", "limiter=min=16:max=235:planes=1,format=yuv420p",
            "-c:v", "libx264", "-preset", "slow", "-crf", crf, "-threads", "1", "-x264-params", "stitchable=1", "-r", FPS,
            "-video_track_timescale", "15360", tmp])
    lst.unlink()
    tmp.rename(out)
    return out


def deliver(P: Path, mb: float = 210, log=print, ahead: bool = False) -> Path | None:
    P, t0 = Path(P).resolve(), time.time()
    shots = json.loads((P / "build/fast/shots.json").read_text())          # [{"n": frames, "files": [...]}, ...]
    frames = sum(s["n"] for s in shots)
    work = P / "build/deliver"
    work.mkdir(parents=True, exist_ok=True)
    budget = mb * 1e6 - frames / FPS * AUDIO_KBPS * 125
    # ep10: quality 34 cost about 3,870 bytes a frame, and one step changes the size by about 12%
    crf = min(34.5, max(18.0, round((34 + math.log(3870 * frames / budget) / 0.115) * 2) / 2))
    with ThreadPoolExecutor(max(1, os.cpu_count() or 1)) as ex:
        ready = [s for s in shots if s["files"]]
        parts = list(ex.map(lambda s: _encode(s["files"], crf, work), sorted(ready, key=lambda s: -s["n"])))   # longest first
        if ahead:
            log(f"encoded ahead: {len(ready)} of {len(shots)} shots at quality {crf}, {time.time() - t0:.0f}s")
            if len(ready) < len(shots):
                return None                          # with every shot in, also fit the size budget now (ep14: that pass cost 12 min at the end)
        if len(ready) < len(shots):
            raise PipelineError(f"{len(shots) - len(ready)} shot(s) have no picture yet")
        q = [crf] * len(shots)
        while True:
            parts = list(ex.map(lambda sq: _encode(sq[0]["files"], sq[1], work), zip(shots, q)))
            sizes = [f.stat().st_size for f in parts]
            over = sum(sizes) - budget
            if over <= 0.03 * budget:
                break
            est, moved = list(sizes), True
            while over > 0 and moved:                # plan every step before encoding again (ep13: one step at a time cost whole extra passes)
                moved = False
                for i in sorted(range(len(shots)), key=lambda i: -est[i] / shots[i]["n"]):
                    if over > 0 and q[i] < crf + 4:
                        q[i], moved = q[i] + 1, True
                        over -= est[i] * 0.11
                        est[i] *= 0.89
            if over > 0:
                raise PipelineError(f"{sum(sizes) / 1e6:.0f} MB of picture does not fit {mb:.0f} MB: send it in two parts or a bigger file")
            log(f"{sum(sizes) / 1e6:.0f} MB of picture, budget {budget / 1e6:.0f}: easing {sum(x > crf for x in q)} heavy shot(s)")
    log(f"quality {crf} ({sum(x > crf for x in q)} heavy shot(s) eased), {sum(sizes) / 1e6:.0f} MB of picture")
    if ahead:
        return None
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
