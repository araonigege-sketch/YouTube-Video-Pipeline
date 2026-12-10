"""HyperFrames composition builder shared by every channel.

A channel composer subclasses Composition, adds its own page types, and calls
`write()` to produce build/index.html (+ assets). Everything visible is a GSAP
tween on one paused timeline, so renders are deterministic.
"""
from __future__ import annotations

import html
import re
import shutil
import subprocess
from pathlib import Path

from .config import ROOT
from .util import PipelineError
from .words import Words

NODE = ROOT / "node_modules"


import re as _re

_NEG_POS = _re.compile(r",(-\d+(?:\.\d+)?)\);\s*$")


def _in_range(js: list[str]) -> list[str]:
    """Drop tweens positioned before 0 s. A section render that starts mid-episode (range [a, b]) offsets every
    time by -a; GSAP answers a negative position by shifting the whole timeline later, so every page went blank."""
    return [c for c in js if not ((m := _NEG_POS.search(c)) and float(m.group(1)) < -0.001)]


class Composition:
    W, H, FPS = 1920, 1080, 30

    def __init__(self, words: Words, out: Path):
        self.words = words
        self.out = Path(out)
        self.els: list[str] = []
        self.js: list[str] = []
        self._n = 0
        self._assets: set[str] = set()
        for d in ("assets/js", "assets/fonts", "assets/img"):
            (self.out / d).mkdir(parents=True, exist_ok=True)

    # ---- timing ----
    def T(self, phrase, after=0.0, end=False):
        return self.words.T(phrase, after, end)

    def at(self, x, t0):
        return self.words.at(x, t0)

    # ---- elements ----
    def nid(self, prefix="e") -> str:
        self._n += 1
        return f"{prefix}{self._n}"

    @staticmethod
    def clip_div(id_, t0, t1, inner, style="", cls=""):
        return (f'<div id="{id_}" class="clip {cls}" data-start="{t0:.3f}" data-duration="{t1 - t0:.3f}" '
                f'style="{style}">{inner}</div>')

    def asset(self, src: Path, sub="img") -> str:
        """Copy a media file into build/assets/<sub>/ once; return its relative path."""
        src = Path(src)
        if not src.exists():
            raise PipelineError(f"missing media: {src}")
        if sub == "img" and src.suffix.lower() in (".jpg", ".jpeg", ".png", ".webp"):
            head = src.read_bytes()[:16]          # a failed download (e.g. a 429 error page) saved under an image name
            if not (head.startswith(b"\xff\xd8") or head.startswith(b"\x89PNG") or head[8:12] == b"WEBP"):
                raise PipelineError(f"not an image (failed download?): {src}")
        rel = f"assets/{sub}/{src.name}"
        if rel not in self._assets:
            shutil.copy(src, self.out / rel)
            self._assets.add(rel)
        return rel

    # ---- tweens ----
    def tw(self, code: str):
        self.js.append(code)

    def fade_in(self, sel, t, d=0.45):
        self.js.append(f'tl.fromTo("{sel}",{{opacity:0}},{{opacity:1,duration:{d},ease:"power1.inOut"}},{t:.3f});')

    def fade_out(self, sel, t, d=0.3):
        self.js.append(f'tl.to("{sel}",{{opacity:0,duration:{d}}},{t:.3f});')

    def kb(self, sel, t0, t1, m):
        """Ken Burns: m = (scale0, scale1, x0, x1, y0, y1)."""
        s0, s1, x0, x1, y0, y1 = m
        self.js.append(f'tl.fromTo("{sel}",{{scale:{s0},x:{x0},y:{y0}}},'
                       f'{{scale:{s1},x:{x1},y:{y1},duration:{t1 - t0:.3f},ease:"none"}},{t0:.3f});')

    def write_on(self, sel, t, d=0.6):
        self.js.append(f'tl.fromTo("{sel}",{{clipPath:"inset(0 100% 0 0)"}},'
                       f'{{clipPath:"inset(0 0% 0 0)",duration:{d},ease:"none"}},{t:.3f});')

    def draw(self, sel, t, d=0.8, length=2000):
        self.js.append(f'tl.fromTo("{sel}",{{strokeDashoffset:{length}}},'
                       f'{{strokeDashoffset:0,duration:{d},ease:"power1.inOut"}},{t:.3f});')

    def pop(self, sel, t, d=0.35):
        self.js.append(f'tl.fromTo("{sel}",{{opacity:0,scale:0.3}},{{opacity:1,scale:1,duration:{d},ease:"back.out(2)"}},{t:.3f});')

    # ---- captions ----
    def captions(self, max_words=5, max_chars=32, until=None) -> str:
        out = []
        for k, (s, e, txt) in enumerate(self.words.caption_groups(max_words, max_chars)):
            if until is not None and s >= until:
                break
            out.append(f'<div id="cp{k}" class="clip capwrap" data-start="{s:.3f}" data-duration="{e - s:.3f}">'
                       f'<div class="cap">{html.escape(txt)}</div></div>')
            self.js.append(f'tl.fromTo("#cp{k} .cap",{{opacity:0,y:8}},{{opacity:1,y:0,duration:0.15}},{s:.3f});')
        return "".join(out)

    # ---- output ----
    def write(self, css: str, end: float, layers_after: str = "", audio: str | None = "assets/audio.wav",
              fonts: dict[str, Path] | None = None) -> Path:
        gsap = NODE / "gsap/dist/gsap.min.js"
        if not gsap.exists():
            raise PipelineError("node_modules missing — run `npm install` in the repo root")
        shutil.copy(gsap, self.out / "assets/js/gsap.min.js")
        for name, path in (fonts or {}).items():
            shutil.copy(path, self.out / "assets/fonts" / name)
        for f in ("hyperframes.json", "meta.json"):
            shutil.copy(ROOT / "pipeline/hf_template" / f, self.out / f)
        audio_tag = (f'<audio id="vo" class="clip" src="{audio}" data-start="0" data-duration="{end:.3f}"></audio>'
                     if audio else "")
        page = f'''<!doctype html>
<html lang="en"><head><meta charset="UTF-8" /><meta name="viewport" content="width={self.W}, height={self.H}" />
<script src="assets/js/gsap.min.js"></script><style>{css}</style></head><body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{end:.3f}" data-width="{self.W}" data-height="{self.H}">
{"".join(self.els)}
{layers_after}
{audio_tag}
</div>
<script>
const tl = gsap.timeline({{ paused: true }});
{chr(10).join(_in_range(self.js))}
tl.to({{}},{{duration:{end:.3f}}},0);
window.__timelines["main"] = tl;
tl.seek(0);
</script></body></html>'''
        (self.out / "index.html").write_text(page, encoding="utf-8")
        return self.out / "index.html"


def render(build: Path, out: Path, fps: int = 30, quality: str = "standard", log=print, span=None) -> Path:
    """Render a HyperFrames build dir to MP4 with the local Chromium (blocking)."""
    import os
    env = dict(os.environ, HYPERFRAMES_NO_TELEMETRY="1")
    for cand in ("/opt/pw-browsers/chromium", shutil.which("google-chrome") or "", shutil.which("chromium") or ""):
        if cand and Path(cand).exists():
            env.setdefault("HYPERFRAMES_BROWSER_PATH", cand)
            break
    cmd = ["npx", "-y", "hyperframes@0.9.7", "render", str(build), "-o", str(out), "--fps", str(fps),
           "--quality", quality, "--workers", str(max(1, os.cpu_count() or 1))]
    if span:
        cmd += ["--start", f"{span[0]:.4f}", "--end", f"{span[1]:.4f}"]
    log("rendering: " + " ".join(cmd))
    proc = subprocess.run(cmd, env=env, capture_output=True, text=True)
    if proc.returncode != 0 or not Path(out).exists():
        raise PipelineError(f"hyperframes render failed:\n{proc.stdout[-2000:]}\n{proc.stderr[-2000:]}")
    return Path(out)


# ---- segmented render (owner, 2026-11-30: faster renders, same quality) ----
_CLIP = re.compile(r'(<(?:div|video|audio)\b[^>]*?\bid="([^"]+)"[^>]*?\bclass="clip[^"]*"[^>]*?)'
                   r'data-start="([\d.]+)" data-duration="([\d.]+)"')
_ENC = ["-c:v", "libx264", "-preset", "fast", "-crf", "15", "-bf", "0", "-x264-params",
        "aq-mode=3:aq-strength=0.8:deblock=1,1:colorprim=bt709:transfer=bt709:colormatrix=bt709",
        "-colorspace:v", "bt709", "-color_primaries:v", "bt709", "-color_trc:v", "bt709", "-color_range", "tv",
        "-pix_fmt", "yuv420p", "-video_track_timescale", "90000"]   # the same x264 settings HyperFrames uses


def overlay_spans(page: str, end: float, fps: int, pad=0.5, gap=4.0) -> list[tuple[float, float]]:
    """Time spans where anything besides the base footage is on screen, padded, merged, snapped to frames."""
    iv = sorted((float(m.group(3)), float(m.group(3)) + float(m.group(4)))
                for m in _CLIP.finditer(page) if m.group(2) not in ("base", "vo"))
    out: list[list[float]] = []
    for a, b in iv:
        a, b = max(0.0, a - pad), min(end, b + pad)
        if out and a <= out[-1][1] + gap:
            out[-1][1] = max(out[-1][1], b)
        else:
            out.append([a, b])
    snap = lambda t: round(t * fps) / fps   # noqa: E731
    return [(snap(a), snap(b)) for a, b in out if snap(b) > snap(a)]


def render_segmented(build: Path, out: Path, fps: int = 30, quality: str = "high", log=print,
                     min_gap: float = 12.0) -> Path:
    """OPTIONAL (off by default; compose --segmented). Measured 2026-11-30 on a 4-CPU box: same colour and sharpness,
    but HyperFrames samples the base video with its own ±1-frame jitter, so a join can step one frame, and each
    browser run costs ~37 s to start: only ~15% faster on a footage-heavy episode. Prefer render() (all workers).
    Same picture as render(), faster on footage-heavy edits: spans with overlays are rendered by HyperFrames
    (--start/--end on the one build), footage-only stretches longer than `min_gap` s are encoded straight from
    assets/base.mp4 with HyperFrames' own x264 settings (a browser run costs ~35 s to start, so shorter gaps stay
    in the browser span). Pieces are joined without re-encoding; the soundtrack is muxed once."""
    from .util import ffmpeg, duration
    build, out = Path(build), Path(out)
    page = (build / "index.html").read_text(encoding="utf-8")
    base = build / "assets/base.mp4"
    if 'id="base"' not in page or not base.exists():
        return render(build, out, fps, quality, log)
    end = float(re.search(r'id="root"[^>]*data-duration="([\d.]+)"', page).group(1))
    spans = overlay_spans(page, end, fps, pad=0.5, gap=min_gap)
    work = build.parent / "segs"
    shutil.rmtree(work, ignore_errors=True)
    work.mkdir(parents=True)
    pieces, t = [], 0.0
    for a, b in spans + [(end, end)]:
        if a - t > 1 / fps / 2:
            pieces.append(("base", t, a))
        if b > a:
            pieces.append(("hf", a, b))
        t = b
    n_hf = sum(1 for p in pieces if p[0] == "hf")
    log(f"segmented render: {n_hf} span(s), {sum(b - a for k, a, b in pieces if k == 'hf'):.0f}s of {end:.0f}s "
        f"through the browser")
    files = []
    for i, (kind, a, b) in enumerate(pieces):
        f = work / f"p{i:03d}.mp4"
        if kind == "base":
            ffmpeg(["-ss", f"{a:.4f}", "-i", base, "-frames:v", round((b - a) * fps), "-an", "-r", fps, *_ENC, f])
        else:
            tmp = work / f"hf{i:03d}.mp4"
            render(build, tmp, fps, quality, log=lambda *_: None, span=(a, b))
            ffmpeg(["-i", tmp, "-map", "0:v", "-c", "copy", f])
            tmp.unlink()
            log(f"  span {a:7.1f}-{b:7.1f}s done ({sum(1 for k in pieces[:i + 1] if k[0] == 'hf')}/{n_hf})")
        files.append(f)
    (work / "list.txt").write_text("".join(f"file '{f.name}'\n" for f in files))
    ffmpeg(["-f", "concat", "-safe", "0", "-i", work / "list.txt", "-i", build / "assets/audio.wav", "-map", "0:v",
            "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", out])
    log(f"joined {len(files)} pieces → {out.name} ({duration(out):.2f}s)")
    return out
