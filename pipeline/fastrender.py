"""Fast full render (owner, 2026-12-23: "the render has to be way faster"). Same picture as hf.render(), a fraction of the time.

HyperFrames sends every frame of the video through a browser. Here:
  - a shot without graphics is not rendered at all: its finished clip from build/base goes into the master untouched;
  - for a shot with graphics the browser draws only the graphics, on a transparent layer (several browsers at once, a held
    picture once), and ffmpeg lays them over the shot's clip;
  - every drawn shot is cached under build/fast by its content, so a fix to one shot re-renders only that shot.
"""
from __future__ import annotations

import hashlib
import json
import os
import re
import shutil
import subprocess
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from .util import PipelineError, ffmpeg

VERSION = "4"
PART = 60          # frames per piece of work: long pages are shared between the browsers
_CLIP = re.compile(r'id="([^"]+)"[^>]*?data-start="([\d.]+)" data-duration="([\d.]+)"')


def _plan(build: Path, shots: list[dict], fps: int, cache: Path) -> tuple[list[dict], list[list[Path]]]:
    """Work units for the shots with graphics, and the files that make up each shot."""
    parts = json.loads((build / "parts.json").read_text(encoding="utf-8"))
    clips = []
    for el in parts["els"]:
        m = _CLIP.search(el)
        if not m or m.group(1) in ("base", "vo"):
            continue
        a, b = float(m.group(2)), float(m.group(2)) + float(m.group(3))
        clips.append((a, b, el, set(re.findall(r'\bid="([^"]+)"', el))))
    js = [(set(re.findall(r"#([\w-]+)", line)), line) for line in parts["js"]]
    img: dict[str, str] = {}

    def asset(rel):
        if rel not in img:
            img[rel] = hashlib.md5((build / rel).read_bytes()).hexdigest() if (build / rel).exists() else "-"
        return img[rel]

    units, files = [], []
    base = build.parent / "base"
    for i, s in enumerate(shots):
        f0, f1 = s["f0"], s["f1"]
        clip = base / f"s{i:03d}.mp4"
        if not clip.exists():                                     # working ahead: this footage has not arrived yet
            files.append([])
            continue
        on = [c for c in clips if c[0] < f1 / fps - 1e-6 and c[1] > f0 / fps + 1e-6]
        vis = [[max(f0, -int(-(c[0] * fps - 1e-4) // 1)), min(f1, -int(-(c[1] * fps - 1e-4) // 1))] for c in on]
        vis = [v for v in vis if v[1] > v[0]]
        if not vis:
            files.append([clip])
            continue
        ids = set().union(*(c[3] for c in on))
        h = hashlib.md5()
        # ids carry a running number (pn3, ph4): name them by their place in this shot, so a page added earlier in the film
        # does not make every later drawing look new
        names = {m.group(1): f"{re.sub(r'[0-9]', '', m.group(1))}@{k}" for k, m in enumerate(_CLIP.search(c[2]) for c in on)}
        plain = lambda x: re.sub(r"\b(" + "|".join(names) + r")(?!\d)", lambda m: names[m.group(1)], x)   # noqa: E731
        for x in (VERSION, parts["css"], clip.with_suffix(".key").read_text(), str(f0), str(f1), *(plain(c[2]) for c in on),
                  *(plain(line) for k, line in js if not k or k & ids),
                  *(asset(a) for a in sorted(set(re.findall(r"assets/img/[^\"')& ]+", "".join(c[2] for c in on)))))):
            h.update(x.encode())
        n = max(1, round((f1 - f0) / PART))
        cut = [f0 + round(k * (f1 - f0) / n) for k in range(n + 1)]
        files.append([])
        for k, (a, b) in enumerate(zip(cut, cut[1:])):
            out = cache / f"{h.hexdigest()[:16]}_{k}.mp4"
            files[-1].append(out)
            if not out.exists():
                units.append(dict(out=str(out), f0=a, f1=b, clip=str(clip), skip=a - f0,
                                  vis=[[max(a, v[0]), min(b, v[1])] for v in vis if v[1] > a and v[0] < b],
                                  edges=sorted({e for v in vis for e in v})))
    return units, files


def _frames(f: Path) -> int:
    return int(subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v", "-show_entries", "stream=nb_frames", "-of", "csv=p=0",
                               str(f)], capture_output=True, text=True).stdout.strip() or 0)


def render(build: Path, shots: list[dict], out: Path, fps: int = 30, log=print, workers: int | None = None, sound=None,
           join: bool = True, ahead: bool = False) -> Path:
    """Draw what is new, check every piece, write the piece list (build/fast/list.txt) and, with `join`, one joined file.
    `ahead`: only draw what can be drawn now. `sound`: a future that writes assets/audio.wav. Without `join`, pipeline.deliver encodes straight from the shots."""
    build, out, t0 = Path(build).resolve(), Path(out), time.time()
    cache = build.parent / "fast"
    cache.mkdir(parents=True, exist_ok=True)
    units, per_shot = _plan(build, shots, fps, cache)
    files = [f for fs in per_shot for f in fs]
    if units:
        tmp = cache / "frames"
        shutil.rmtree(tmp, ignore_errors=True)
        tmp.mkdir()
        end = float(json.loads((build / "parts.json").read_text())["end"])
        exe = Path("/opt/pw-browsers/chromium")
        (cache / "job.json").write_text(json.dumps(dict(html=str(build / "index.html"), fps=fps, end=end, tmp=str(tmp), units=units,
                                                        browser=str(exe) if exe.exists() else None,
                                                        workers=workers or max(1, os.cpu_count() or 1))))
        log(f"drawing {sum(u['f1'] - u['f0'] for u in units)} of {shots[-1]['f1']} frames in {len(units)} pieces")
        r = subprocess.run(["node", str(Path(__file__).with_suffix(".js")), str(cache / "job.json")],
                           stdout=open(cache / "draw.log", "w"), stderr=subprocess.PIPE, text=True)
        shutil.rmtree(tmp, ignore_errors=True)
        if r.returncode:
            raise PipelineError(f"fast render failed:\n{r.stderr[-3000:]}")
        log(f"  {(cache / 'draw.log').read_text().splitlines()[-1]} in {time.time() - t0:.0f}s")
    (cache / "shots.json").write_text(json.dumps([dict(n=s["f1"] - s["f0"], files=[str(f.resolve()) for f in fs])
                                                  for s, fs in zip(shots, per_shot)]))          # pipeline.deliver reads this
    if ahead:
        return cache / "shots.json"
    if sound:
        sound.result()
    (cache / "list.txt").write_text("".join(f"file '{f.resolve()}'\n" for f in files))
    with ThreadPoolExecutor(8) as ex:
        got = sum(ex.map(_frames, files))
    want = shots[-1]["f1"]
    if got != want:
        raise PipelineError(f"the pieces hold {got} frames, the edit has {want}")
    if join:
        out.parent.mkdir(parents=True, exist_ok=True)
        ffmpeg(["-f", "concat", "-safe", "0", "-i", cache / "list.txt", "-i", build / "assets/audio.wav", "-map", "0:v", "-map", "1:a",
                "-c:v", "copy", "-c:a", "aac", "-b:a", "320k", out])
    log(f"picture and sound ready: {want} frames, {want / fps:.2f}s, {len(files)} pieces, {time.time() - t0:.0f}s of work")
    return out if join else cache / "list.txt"
