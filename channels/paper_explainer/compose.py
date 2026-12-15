"""Paper Explainer composer: code-drawn puppets and props on cream paper, word-timed pops, soft SFX.

projects/<slug>/episode.yaml   title, channel: paper_explainer, voice: [vo/part1.mp3, ...]
projects/<slug>/words.json     word timings
projects/<slug>/edit.yaml      the edit as data:

  range: [a, b]          seconds of narration to use (voice is cut at b with a short fade)
  end_cta: 3.6           seconds of like & subscribe card after b (owner rule; 0 = none)
  shots:                 each runs until the next one starts
    - {at: "phrase" | seconds, scene: <function in projects/<slug>/scenes.py>, cam: push|pull|left|right|none, ...fields}

A scene function is `name(c, sh, t0, t1, **fields)`: it draws into the shot `sh` (SVG + HTML layers) and
schedules tweens on the shared timeline `c`. Helpers below: items that pop/drop/slide in, text pops,
stroke draw-ons, SFX cues. Characters: channels/paper_explainer/rig.py. Props: props.py. Maps: geo.py.

Owner rules carried in: every shot anchored to its words, a new composition every 2–4 s and something
moving at least every ~2 s (`--check`), no captions, like & subscribe at the end.

  python -m channels.paper_explainer.compose <project_dir> [--check | --no-render | --preview t1,t2,...]
"""
from __future__ import annotations

import html
import importlib.util
import json
import math
import random
import sys
from pathlib import Path

import yaml

from pipeline.config import ROOT
from pipeline.hf import Composition, render
from pipeline.util import PipelineError, ffmpeg
from pipeline.words import Words

HERE = Path(__file__).resolve().parent
CH = yaml.safe_load((HERE / "channel.yaml").read_text())
PAL = CH["palette"]
INK, PAPER = PAL["ink"], PAL["paper"]
FONT = ROOT / "node_modules/@fontsource/nunito/files"
FONTS = {"nunito-900.woff2": FONT / "nunito-latin-900-normal.woff2",
         "nunito-800.woff2": FONT / "nunito-latin-800-normal.woff2"}


def load_channel():
    return CH


def _f(v):
    return f"{v:.2f}".rstrip("0").rstrip(".")


class Shot:
    def __init__(self, c: "PE", idx: int, t0: float, t1: float, cam: str):
        self.c, self.i, self.t0, self.t1, self.cam = c, idx, t0, t1, cam
        self.id = f"s{idx}"
        self.svg: list[str] = []      # inside <svg viewBox="0 0 1920 1080">
        self.top: list[str] = []      # HTML layer above the SVG (text)
        self.defs: list[str] = []
        self.cta = False

    def add(self, s: str):
        self.svg.append(s)
        return self


class PE(Composition):
    def __init__(self, words: Words, out: Path):
        super().__init__(words, out)
        self.sfx: list[tuple[float, str, float]] = []
        self.marks: list[float] = []
        self.shots: list[Shot] = []
        self._uid = 0

    def uid(self, p="i"):
        self._uid += 1
        return f"{p}{self._uid}"

    # ---------------------------------------------------------------- cues
    def sfx_at(self, t: float, name: str, gain: float = 0.0):
        self.sfx.append((round(t, 3), name, gain))
        self.marks.append(t)

    def mark(self, t: float):
        self.marks.append(t)

    def tw(self, code: str):
        super().tw(code)

    # ---------------------------------------------------------------- items
    def item(self, sh: Shot, svg: str, x: float, y: float, s: float = 1.0, t: float | None = None,
             how: str = "pop", d: float = 0.4, rot: float = 0, sfx: str | None = "default", id_: str | None = None) -> str:
        """Place `svg` (drawn around its own origin) at (x, y). Animate its entrance at t (None = present from the start)."""
        i = id_ or self.uid()
        sh.add(f'<g transform="translate({_f(x)} {_f(y)}) rotate({_f(rot)})"><g id="{i}" transform="translate(0 0) scale({_f(s)})">{svg}</g></g>')
        if t is None:
            return i
        snd = {"pop": "pop", "drop": "thud", "left": "whoosh", "right": "whoosh", "up": "whoosh", "down": "whoosh",
               "grow": "rise", "fade": None, "stamp": "stamp"}.get(how)
        if sfx != "default":
            snd = sfx
        if how == "pop":
            frm, to, ease = f"translate(0 0) scale(0.001)", f"translate(0 0) scale({_f(s)})", "back.out(2)"
        elif how == "grow":
            frm, to, ease = f"translate(0 0) scale(0.001)", f"translate(0 0) scale({_f(s)})", "power3.out"
        elif how == "drop":
            frm, to, ease = f"translate(0 -1300) scale({_f(s)})", f"translate(0 0) scale({_f(s)})", "bounce.out"
            d = max(d, 0.7)
        elif how == "stamp":
            frm, to, ease = f"translate(0 0) scale({_f(s * 2.4)})", f"translate(0 0) scale({_f(s)})", "power4.in"
            d = 0.22
        elif how in ("left", "right", "up", "down"):
            dx, dy = {"left": (-1500, 0), "right": (1500, 0), "up": (0, 1100), "down": (0, -1100)}[how]
            frm, to, ease = f"translate({dx} {dy}) scale({_f(s)})", f"translate(0 0) scale({_f(s)})", "power3.out"
        elif how == "fade":
            self.tw(f'tl.fromTo("#{i}",{{opacity:0}},{{opacity:1,duration:{d},immediateRender:false}},{t:.3f});'
                    f'tl.set("#{i}",{{opacity:0}},0);')
            self.mark(t)
            return i
        else:
            raise PipelineError(f"unknown entrance {how!r}")
        self.tw(f'tl.set("#{i}",{{attr:{{transform:"{frm}"}}}},{sh.t0:.3f});'
                f'tl.fromTo("#{i}",{{attr:{{transform:"{frm}"}}}},{{attr:{{transform:"{to}"}},duration:{d:.3f},ease:"{ease}",immediateRender:false}},{t:.3f});')
        if snd:
            self.sfx_at(t + (d * 0.75 if how == "drop" else 0.18 if how == "stamp" else 0), snd)
        else:
            self.mark(t)
        return i

    def tween(self, i: str, t: float, d: float, frm: str, to: str, ease="power2.inOut", repeat=0, yoyo=False):
        self.tw(f'tl.fromTo("#{i}",{{attr:{{transform:"{frm}"}}}},{{attr:{{transform:"{to}"}},duration:{d:.3f},ease:"{ease}",'
                f'repeat:{repeat},yoyo:{"true" if yoyo else "false"},immediateRender:false}},{t:.3f});')
        self.mark(t)

    def hide(self, i: str, t: float, d: float = 0.25, sfx: str | None = None):
        self.tw(f'tl.to("#{i}",{{opacity:0,duration:{d}}},{t:.3f});')
        if sfx:
            self.sfx_at(t, sfx)

    def show(self, i: str, t: float, d: float = 0.25):
        self.tw(f'tl.set("#{i}",{{opacity:0}},0);tl.to("#{i}",{{opacity:1,duration:{d}}},{t:.3f});')
        self.mark(t)

    def draw_on(self, sel: str, t: float, d: float, length: float = 3000, sfx: str | None = None):
        """Stroke draw-on for paths that carry stroke-dasharray=length."""
        self.tw(f'tl.set("{sel}",{{attr:{{"stroke-dashoffset":{length}}}}},0);'
                f'tl.fromTo("{sel}",{{attr:{{"stroke-dashoffset":{length}}}}},{{attr:{{"stroke-dashoffset":0}},duration:{d:.3f},ease:"power1.inOut",immediateRender:false}},{t:.3f});')
        if sfx:
            self.sfx_at(t, sfx)
        else:
            self.mark(t)

    # ---------------------------------------------------------------- text
    def text(self, sh: Shot, t: float, txt: str, x: float, y: float, size: int = 120, color: str = INK,
             style: str = "plain", how: str = "pop", rot: float = 0, sfx: str | None = "default", out: float | None = None,
             weight: int = 900, spacing: float = 0.01) -> str:
        """A keyword pop: bold rounded caps centred on (x, y). style: plain | pill (mustard) | tag (ink) | card (paper)."""
        i = self.uid("t")
        bg = {"plain": "", "pill": f"background:{PAL['mustard']};border:6px solid {INK};padding:8px 34px 14px;border-radius:999px;",
              "tag": f"background:{INK};color:{PAPER};padding:8px 30px 14px;border-radius:22px;",
              "card": f"background:#FBF5E6;border:6px solid {INK};padding:10px 36px 16px;border-radius:26px;box-shadow:8px 9px 0 rgba(22,90,92,.22);",
              "red": f"background:{PAL['brick']};color:#FBF5E6;padding:8px 30px 14px;border-radius:22px;border:6px solid {INK};"}[style]
        col = PAPER if style in ("tag",) else ("#FBF5E6" if style == "red" else color)
        sh.top.append(f'<div class="tx" style="left:{x}px;top:{y}px;transform:translate(-50%,-50%) rotate({rot}deg);">'
                      f'<div id="{i}" class="txi" style="font-size:{size}px;color:{col};font-weight:{weight};letter-spacing:{spacing}em;{bg}">{txt}</div></div>')
        if how == "pop":
            self.tw(f'tl.fromTo("#{i}",{{scale:0,opacity:0}},{{scale:1,opacity:1,duration:0.42,ease:"back.out(2.4)",immediateRender:false}},{t:.3f});'
                    f'tl.set("#{i}",{{scale:0,opacity:0}},{sh.t0:.3f});')
        elif how == "drop":
            self.tw(f'tl.fromTo("#{i}",{{y:-700,opacity:1}},{{y:0,duration:0.7,ease:"bounce.out",immediateRender:false}},{t:.3f});'
                    f'tl.set("#{i}",{{y:-700}},{sh.t0:.3f});')
        elif how == "type":
            n = len(txt)
            self.tw(f'tl.fromTo("#{i}",{{clipPath:"inset(0 100% 0 0)"}},{{clipPath:"inset(0 0% 0 0)",duration:{0.04 * n:.2f},ease:"steps({n})",immediateRender:false}},{t:.3f});'
                    f'tl.set("#{i}",{{clipPath:"inset(0 100% 0 0)"}},{sh.t0:.3f});')
        snd = {"pop": "pop", "drop": "thud", "type": "type"}[how] if sfx == "default" else sfx
        if snd:
            self.sfx_at(t + (0.45 if how == "drop" else 0), snd)
        else:
            self.mark(t)
        if out is not None:
            self.tw(f'tl.to("#{i}",{{scale:0,opacity:0,duration:0.22,ease:"back.in(2)"}},{out:.3f});')
        return i

    def strike(self, sh: Shot, t: float, x: float, y: float, w: float, rot: float = -8, color=None, width=16):
        """A red marker strike through (x, y) – w wide."""
        i = self.uid("k")
        col = color or PAL["brick"]
        L = w + 40
        sh.top.append(f'<svg class="stage" viewBox="0 0 1920 1080"><path id="{i}" d="M{x - w / 2} {y + 6} q {w / 2} {-14} {w} -6" transform="rotate({rot} {x} {y})" fill="none" '
                      f'stroke="{col}" stroke-width="{width}" stroke-linecap="round" stroke-dasharray="{L}" stroke-dashoffset="{L}"/></svg>')
        self.draw_on(f"#{i}", t, 0.3, L, sfx="scribble")
        return i

    # ---------------------------------------------------------------- shots
    def shot(self, t0: float, t1: float, cam: str = "push") -> Shot:
        sh = Shot(self, len(self.shots), t0, t1, cam)
        self.shots.append(sh)
        return sh

    def finish_shots(self):
        for sh in self.shots:
            d = sh.t1 - sh.t0
            cam = {"push": ("scale(1)", "scale(1.045)"), "pull": ("scale(1.05)", "scale(1)"),
                   "left": ("translateX(20px) scale(1.03)", "translateX(-20px) scale(1.03)"),
                   "right": ("translateX(-20px) scale(1.03)", "translateX(20px) scale(1.03)"),
                   "none": None}[sh.cam]
            inner = (f'<div class="cam" id="{sh.id}-cam"><svg class="stage" viewBox="0 0 1920 1080" xmlns="http://www.w3.org/2000/svg">'
                     f'<defs>{"".join(sh.defs)}</defs>{"".join(sh.svg)}</svg>{"".join(sh.top)}</div>')
            self.els.append(self.clip_div(sh.id, sh.t0, sh.t1, inner, cls="shot"))
            if cam:
                self.tw(f'tl.fromTo("#{sh.id}-cam",{{transform:"{cam[0]}"}},{{transform:"{cam[1]}",duration:{d:.3f},ease:"none",immediateRender:false}},{sh.t0:.3f});')


# -------------------------------------------------------------------- build
CSS = f"""
@font-face {{ font-family: Nunito; font-weight: 900; src: url(assets/fonts/nunito-900.woff2) format('woff2'); }}
@font-face {{ font-family: Nunito; font-weight: 800; src: url(assets/fonts/nunito-800.woff2) format('woff2'); }}
html, body {{ margin:0; padding:0; background:{PAPER}; }}
#root {{ position:relative; width:1920px; height:1080px; overflow:hidden; background:{PAPER}; font-family:Nunito, sans-serif; }}
.paper {{ position:absolute; inset:0; width:1920px; height:1080px; }}
.clip {{ position:absolute; inset:0; }}
.cam {{ position:absolute; inset:0; transform-origin:50% 55%; }}
.stage {{ position:absolute; inset:0; width:1920px; height:1080px; overflow:visible; }}
.tx {{ position:absolute; white-space:nowrap; }}
.txi {{ display:inline-block; line-height:1; text-transform:uppercase; font-family:Nunito, sans-serif; }}
.grainfx {{ position:absolute; inset:0; pointer-events:none; mix-blend-mode:multiply; opacity:.55; }}
"""


def load_scenes(P: Path):
    spec = importlib.util.spec_from_file_location(f"scenes_{P.name.replace('-', '_')}", P / "scenes.py")
    mod = importlib.util.module_from_spec(spec)
    sys.path.insert(0, str(ROOT))
    spec.loader.exec_module(mod)
    return mod


def plan(P: Path):
    ep = yaml.safe_load((P / "episode.yaml").read_text())
    edit = yaml.safe_load((P / ep.get("edit", "edit.yaml")).read_text())
    words = Words.load(P / "words.json")
    a, b = edit["range"]
    cta = float(edit.get("end_cta", 3.6))
    shots, prev = [], a
    for s in edit["shots"]:
        at = s["at"]
        t = float(at) if isinstance(at, (int, float)) else words.T(at, after=max(0, prev - 1.0)) - 0.08
        t = max(a, t)
        shots.append({**s, "_t": t})
        prev = t
    for k in range(len(shots)):
        shots[k]["_t1"] = shots[k + 1]["_t"] if k + 1 < len(shots) else b
        if shots[k]["_t1"] <= shots[k]["_t"]:
            raise PipelineError(f"shot {k} ({shots[k]['at']!r}) has no length")
    return ep, edit, words, shots, a, b, cta


def build(P: Path, log=print) -> tuple[PE, float]:
    P = Path(P)
    ep, edit, words, shots, a, b, cta = plan(P)
    if a != 0:
        raise PipelineError("range must start at 0 for now")
    out = P / "build"
    c = PE(words, out)
    scenes = load_scenes(P)
    from channels.paper_explainer import paper
    tex = paper.texture(HERE / "cache")
    c.els.append(f'<img class="paper" src="{c.asset(tex)}"/>')
    for k, s in enumerate(shots):
        fn = getattr(scenes, s["scene"])
        fields = {kk: v for kk, v in s.items() if kk not in ("at", "scene", "cam", "_t", "_t1")}
        sh = c.shot(s["_t"], s["_t1"], s.get("cam", "push"))
        fn(c, sh, s["_t"], s["_t1"], **fields)
    end = b
    if cta > 0:
        from channels.paper_explainer import endcard
        sh = c.shot(b, b + cta, "none")
        sh.cta = True
        endcard.like_subscribe(c, sh, b, b + cta)
        end = b + cta
    c.finish_shots()
    c.end = end
    return c, end


def check(c: PE, log=print) -> list[str]:
    r = CH["retention"]
    warns = []
    marks = sorted(set(round(m, 2) for m in c.marks))
    body = [sh for sh in c.shots if not sh.cta]
    for sh in body:
        d = sh.t1 - sh.t0
        if d > r["max_shot"] + 1e-6:
            warns.append(f"shot {sh.i} at {sh.t0:.1f}s runs {d:.1f}s (> {r['max_shot']}s)")
        if d < r["min_shot"] - 1e-6:
            warns.append(f"shot {sh.i} at {sh.t0:.1f}s is only {d:.1f}s")
        inside = [sh.t0] + [m for m in marks if sh.t0 <= m < sh.t1] + [sh.t1]
        gaps = [(inside[k], inside[k + 1]) for k in range(len(inside) - 1) if inside[k + 1] - inside[k] > r["max_static"] + 0.4]
        for g in gaps:
            warns.append(f"shot {sh.i}: nothing new {g[0]:.1f}–{g[1]:.1f}s ({g[1] - g[0]:.1f}s)")
    lens = [sh.t1 - sh.t0 for sh in body]
    log(f"{len(c.shots)} shots, average {sum(lens) / len(lens):.2f}s, longest {max(lens):.2f}s; {len(c.sfx)} SFX cues")
    for w in warns:
        log("  WARN " + w)
    return warns


def mix_audio(P: Path, c: PE, b: float, end: float, log=print) -> Path:
    """Voice (cut at b with a short fade) + music bed (music.json) + synthesised SFX → build/assets/audio.wav."""
    from channels.paper_explainer import sfx as S
    ep = yaml.safe_load((P / "episode.yaml").read_text())
    au = CH["audio"]
    tmp = P / "build/_mix"
    tmp.mkdir(parents=True, exist_ok=True)
    voice = tmp / "voice.wav"
    v0 = P / ep["voice"][0]
    ffmpeg(["-i", v0, "-af", f"atrim=0:{b + 0.05:.3f},afade=t=out:st={b - 0.12:.3f}:d=0.17,aresample=44100,aformat=channel_layouts=mono,"
            f"loudnorm=I={au['voice_lufs']}:TP=-1.5:LRA=11,aresample=44100,apad=whole_dur={end:.3f}", "-t", f"{end:.3f}", voice])
    fx = S.render_track(c.sfx, end, tmp / "sfx.wav", au["sfx_db"])
    mj = P / "music.json"
    tracks = json.loads(mj.read_text())["tracks"] if mj.exists() else []
    out = P / "build/assets/audio.wav"
    if tracks:
        t = tracks[0]
        src = P / t["file"]
        o = t.get("offset", 0)
        mus = tmp / "music.wav"
        ffmpeg(["-i", src, "-af", f"atrim={o}:{o + end:.3f},asetpts=PTS-STARTPTS,aresample=44100,aformat=channel_layouts=stereo,"
                f"loudnorm=I={au['music_lufs']}:TP=-2,aresample=44100,afade=t=in:d=0.6,afade=t=out:st={end - 2.2:.3f}:d=2.2", mus])
        ffmpeg(["-i", voice, "-i", mus, "-i", fx, "-filter_complex",
                f"[0]aformat=channel_layouts=stereo,asplit=2[v1][v2];"
                f"[1]volume=1.0[mu];[mu][v2]sidechaincompress=threshold=0.03:ratio=4:attack=30:release=500[duck];"
                f"[2]aformat=channel_layouts=stereo[fx];"
                f"[v1][duck][fx]amix=inputs=3:duration=first:normalize=0,loudnorm=I={au['master_lufs']}:TP=-1.0:LRA=11,aresample=44100[o]",
                "-map", "[o]", "-ar", "44100", "-t", f"{end:.3f}", out])
    else:
        ffmpeg(["-i", voice, "-i", fx, "-filter_complex",
                f"[0]aformat=channel_layouts=stereo[v];[1]aformat=channel_layouts=stereo[f];[v][f]amix=inputs=2:normalize=0,"
                f"loudnorm=I={au['master_lufs']}:TP=-1.0,aresample=44100[o]", "-map", "[o]", "-t", f"{end:.3f}", out])
    log(f"audio → {out}")
    return out


def compose(P: Path, check_only=False, no_render=False, preview: str | None = None, log=print):
    P = Path(P)
    c, end = build(P, log)
    check(c, log)
    if check_only:
        return
    _, _, _, _, a, b, cta = plan(P)
    c.write(CSS, end, fonts=FONTS)
    if preview:
        from pipeline.hfpreview import sheet, shots
        ts = [float(x) for x in preview.split(",")]
        out = P / "build/preview.jpg"
        sheet(shots(P / "build", ts, 0.5), ts, out, cols=3)
        log(f"preview → {out}")
        return
    mix_audio(P, c, b, end, log)
    if no_render:
        return
    mp4 = P / "out" / f"{P.name}.mp4"
    mp4.parent.mkdir(exist_ok=True)
    render(P / "build", mp4, fps=CH["fps"], log=log)
    log(f"video → {mp4}")
    return mp4


if __name__ == "__main__":
    args = sys.argv[1:]
    pv = args[args.index("--preview") + 1] if "--preview" in args else None
    compose(Path(args[0]), check_only="--check" in args, no_render="--no-render" in args, preview=pv)
