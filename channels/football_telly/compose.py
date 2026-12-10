"""Football Telly composer: Athletic Interest-style sports-business essay, in the channel's own brass-and-pitch colours.

Most of the picture is graphics on a warm, grainy near-black (or on dimmed, blurred footage: `under:`): large cut-outs
of the real people with a gold rim glow, glowing keywords, giant numbers beside people, headline and profile cards,
highlighted tables, charts and maps. Proper nouns keep their capitals; nothing is forced to lower case. Footage is either full-frame (stock, cinematic) or, for club / broadcast clips,
inside the premium box (rounded, thin gold stroke with a soft glow, source tag). Something new lands every 1.5-2 s,
each with a small sound (pop, whoosh, shutter, low hit). No continuous subtitles; the bottom-centre stays clear.

projects/<slug>/episode.yaml   title, channel: football_telly, voice
projects/<slug>/words.json     word timings
projects/<slug>/edit.yaml      the edit as data:

  range: [a, b]
  tail: 1.5                         seconds of picture + music after b (end hold)
  shots:                            picture track; each runs until the next one starts
    - {at: "phrase" | seconds, src: broll/<id>.mp4, from: 2.0, move: push|pull|left|right|none, crop: [l,t,r,b]}
    - {at: ..., page: box, src: yt/<id>.mp4, from: 12.0, tag: "Brighton & Hove Albion", pos: center|left|right,
       zoom: 0.04, crop: [l,t,r,b], side: {text: "...", at: "phrase"}}     club / broadcast clip in the box
    - {at: ..., page: boxphoto, src: archive/<key>.jpg, tag: "...", pos: ...}
    - {at: ..., page: number, prefix: "£", value: 4000000, land: "phrase", sub: "..."}
    - {at: ..., page: map, focus: [...], show: [...], center: [lon, lat], scale: 4200, pin: [lon, lat], label: "brighton",
       pin_at: "phrase"}
    - {at: ..., page: sat, pin: [lon, lat], start: [lon, lat], z: [6.0, 12.2], layers: [6, 9, 12], label: "Brighton",
       pin_at: "phrase", land: 0.85, outline: "Paris, France", outline_at: "phrase", route: [[lon, lat], ...]}
                                    real satellite fly-in (Sentinel-2 cloudless 2017, CC BY 4.0; credit is drawn on screen);
                                    outline: the place's OpenStreetMap boundary drawn in glowing gold (ODbL credit added)
    - {at: ..., page: cutout, src: cut/<key>.png, side: left|right|center, back: "£115m", word: "...", word_at: "...",
       tag: "...", sticker: true, ring: true, flag: "EC"}
    - {at: ..., page: pair, left: {src, label, value}, right: {src, label, value}}
    - {at: ..., page: ledger, rows: [{t: "bought", y: "2021", v: "£4m", a: "phrase"}], total: {t: "profit",
       value: 111000000, prefix: "£", a: "phrase"}}
    - {at: ..., page: strike, word: "lucky", strike_at: "phrase"}
    - {at: ..., page: years, start: 2009, end: 2024, label: "15 years", fill_at: "phrase"}
    - {at: ..., page: grid}                                          numbers ticking: the model nobody understands
    - {at: ..., page: sting}              opening ident after the hook (~4 s): the telly (logo.py SVG) switches on to the
                                          Telly Ident (ident.py); the music bed is cut dead under it
    - {at: ..., page: chapter, n: "Chapter 1", title: "..."}   ~1.4 s diagonal gold/black shutter on the chapter stinger
    - {at: ..., page: outro}              closing ident (~9 s+): logo, then end-screen frames for YouTube's elements
    - {at: ..., page: silhouette, src: cut/<key>.png}
    - {at: ..., page: icons, items: [{icon: tv|phone|mic, t: "television", a: "phrase"}]}
    - {at: ..., page: dossier, title: "...", field: "known as", answer: "the lizard"}
    - {at: ..., page: stat, rank: "1st", t: "poker masters", sub: "..."}
    - {at: ..., page: tv, src: yt/<id>.mp4, from: 30, word: "2000s", word_at: "phrase"}
    - {at: ..., page: list, src: cut/<key>.png, items: [{t: "...", a: "phrase"}]}
    - {at: ..., page: triple, src: cut/<key>.png, word: "..."}
    - {at: ..., page: cards, hands: [{cards: ["7c", "2d"], t: "bluff"}, {cards: ["As","Ah","Ad","Ac"], t: "quad aces",
       a: "phrase"}], word: "same tony.", word_at: "phrase", src: cut/<key>.png}
  text:                             over full-frame footage
    - {at: "phrase", until: ">phrase" | dur: 2.5, kind: glow, text: "the lizard", pos: center|low|top}
    - {at: ..., kind: big, prefix: "$", value: 3000000, suffix: "+", sub: "won on the tour"}
    - {at: ..., kind: tag, text: "Tony Bloom", sub: "Owner, Brighton"}
  sfx: [{at: "phrase", kind: pop|whoosh|shutter|hit}]   extra cues (pages add their own)
  silence: [{at: "phrase", until: "phrase" | dur: 2.0}]   the music drops out (a dramatic beat); back in over 0.6 s
  punch: [{at: "word", big: false}]   the frame kicks on a stressed word (+6 %, or +9 % big) with a sub hit
  shots can carry  in: whip|zoom|glitch|leak  (transition into that shot); hard cuts are the default
  New pages (pages2.py): wop, lineup, bars, pie, stack; headline paper: true. Sounds: sfx.py. Ident: ident.py.

  python -m channels.football_telly.compose <project_dir> [--check | --no-render | --frames t1,t2,...]
"""
from __future__ import annotations

import json
import re
import subprocess
import sys
from pathlib import Path

import yaml

from channels.mr_davos.typo import esc
from pipeline.hf import Composition, render
from pipeline.util import PipelineError, duration, ffmpeg, short_hash
from pipeline.words import Words

from channels.football_telly.logo import svg as logo_svg
from channels.football_telly.pages2 import Pages2

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent
FONTS = {f"sora-latin-{w}-normal.woff2": ("Sora", w) for w in (400, 600, 700, 800)}
FONTS.update({f"roboto-slab-latin-{w}-normal.woff2": ("Slab", w) for w in (700, 800)})
FONT_SRC = {n: ROOT / "node_modules/@fontsource" / ("sora" if n.startswith("sora") else "roboto-slab") / "files" / n
            for n in FONTS}
PAGES = ("flip", "box", "boxphoto", "number", "map", "cutout", "pair", "ledger", "strike", "years", "grid", "sting",
         "silhouette", "icons", "dossier", "stat", "tv", "list", "triple", "cards", "blank",
         "hero", "headline", "profile", "table", "chart", "sat", "outro", "chapter", "wop", "lineup", "bars", "pie", "stack",
         "brand", "brands", "eras", "quote")
VIDEO_PAGES = ("box", "tv")          # pages that carry their own <video> element
BOX = {"center": (280, 150, 1360, 765), "left": (100, 200, 1200, 675), "right": (620, 200, 1200, 675)}


def _fit(pre, v, suf="") -> str:
    """Shrink the 230 px big number when its longest form would run off the frame (€1,000,000,000 and up)."""
    n = len(f"{pre}{int(v):,}{suf}")
    return f' style="font-size:{int(230 * 11.5 / n)}px"' if n > 12 else ""


def load(P: Path, edit_name: str | None = None):
    P = Path(P)
    ep = yaml.safe_load((P / "episode.yaml").read_text())
    edit = yaml.safe_load((P / (edit_name or ep.get("edit", "edit.yaml"))).read_text())
    ch = yaml.safe_load((HERE / "channel.yaml").read_text())
    words = Words.load(P / "words.json")
    return ep, edit, ch, words


def resolve(words: Words, at, after=0.0, lead=0.0) -> float:
    if isinstance(at, (int, float)):
        return float(at)
    end = at.startswith(">")
    return words.T(at[1:] if end else at, after=max(0.0, after - 1.0), end=end) - lead


def span(edit) -> tuple[float, float, float]:
    a, b = edit["range"]
    return a, b, b + float(edit.get("tail", 0.0))


# ---------------------------------------------------------------- picture track
def plan_shots(edit, words, fps) -> list[dict]:
    a, _, b = span(edit)
    shots, prev = [], 0.0
    for s in edit["shots"]:
        t = resolve(words, s["at"], prev, lead=0.04)
        shots.append({**s, "_t": t})
        prev = t
    for i in range(1, len(shots)):
        if shots[i]["_t"] <= shots[i - 1]["_t"]:
            raise PipelineError(f"shot {i} ({shots[i]['at']!r}) starts before shot {i - 1} ({shots[i - 1]['at']!r})")
    first = max((i for i, s in enumerate(shots) if s["_t"] <= a + 1e-6), default=0)
    out = []
    for i, s in enumerate(shots):
        if i < first or s["_t"] >= b - 0.01:
            continue
        out.append({**s, "t0": max(a, s["_t"])})
    for i, s in enumerate(out):
        s["t1"] = out[i + 1]["t0"] if i + 1 < len(out) else b
        s["f0"], s["f1"] = round((s["t0"] - a) * fps), round((s["t1"] - a) * fps)
        s.pop("_t", None)
    for s in out:
        s["t0"], s["t1"] = a + s["f0"] / fps - 0.0005, a + s["f1"] / fps - 0.0005
    return out


def _grade(ch) -> str:
    g = ch["grade"]
    vf = f"eq=contrast={g['contrast']}:saturation={g['saturation']}:gamma={g['gamma']}"
    if g.get("sharpen"):
        vf += f",unsharp=5:5:{g['sharpen']}:5:5:0"
    if g.get("vignette"):
        vf += f",vignette=angle={g['vignette']}"
    if g.get("grain"):
        vf += f",noise=alls={g['grain']}:allf=t"
    return vf


def _motion(move: str, ch, secs: float) -> str:
    z, p = ch["motion"]["push"], ch["motion"]["pan"]
    T = f"(t/{secs:.3f})"
    if move == "push":
        return f"scale=w='trunc(1920*(1+{z}*{T})/2)*2':h=-2:eval=frame,crop=1920:1080"
    if move == "pull":
        return f"scale=w='trunc(1920*(1+{z}-{z}*{T})/2)*2':h=-2:eval=frame,crop=1920:1080"
    if move in ("left", "right"):
        W = int(1920 * (1 + p)) // 2 * 2
        dx = f"({W - 1920})*{T}" if move == "left" else f"({W - 1920})*(1-{T})"
        return f"scale={W}:-2,crop=1920:1080:x='{dx}':y='(ih-1080)/2'"
    return "null"


def _src(P: Path, s: dict) -> Path:
    src = P / "media" / s["src"]
    if not src.exists():
        raise PipelineError(f"missing media {src}")
    return src


def _crop(s) -> str:
    if not s.get("crop"):
        return ""
    l, t, r, b = (float(v) for v in s["crop"])
    return f"crop=trunc(iw*{1 - l - r:.4f}/2)*2:trunc(ih*{1 - t - b:.4f}/2)*2:trunc(iw*{l:.4f}):trunc(ih*{t:.4f}),"


def _footage(P: Path, s: dict, n: int, fps: int, ch, clip: Path, w=1920, h=1080, move=None, grade=True, extra=""):
    """A clip trimmed to n frames, cover-fit to w x h, graded. Never loops: starts earlier or slows slightly."""
    src = _src(P, s)
    speed = float(s.get("speed", 1.0))
    secs = n / fps
    need = secs * speed
    start = float(s.get("from", 0.0))
    d = duration(src)
    if start + need > d - 0.05:
        start = max(0.0, d - need - 0.05)
        if d - 0.05 < need:
            speed = max(0.6, (d - 0.1) / secs)
    pts = f"setpts={1 / speed:.4f}*PTS," if abs(speed - 1) > 0.01 else ""
    fit = f"scale={w}:{h}:force_original_aspect_ratio=increase:flags=lanczos,crop={w}:{h}"
    mv = _motion(move or s.get("move", "push"), ch, secs) if w == 1920 else "null"
    g = _grade(ch) if grade else "eq=contrast=1.06:saturation=1.06"
    vf = f"{pts}{_crop(s)}fps={fps},{fit},{mv},{g}{extra},tpad=stop_mode=clone:stop_duration=30,setsar=1,format=yuv420p"
    ffmpeg(["-ss", f"{start:.3f}", "-i", src, "-vf", vf, "-frames:v", n, "-an", "-c:v", "libx264", "-preset",
            "veryfast", "-crf", "14", "-r", fps, clip])


def _grain(P: Path, ch, fps) -> Path:
    """A 6 s loop of warm near-black with moving film grain and a soft vignette: the stage under every page."""
    out = P / "build/grain.mp4"
    if not out.exists():
        bg = ch["palette"]["bg"].lstrip("#")
        ffmpeg(["-f", "lavfi", "-i", f"color=c=0x{bg}:s=1920x1080:r={fps}:d=6",
                "-vf", "noise=alls=9:allf=t+u,vignette=angle=0.75,eq=brightness=0.012,format=yuv420p",
                "-c:v", "libx264", "-preset", "veryfast", "-crf", "16", out])
    return out


def build_base(P: Path, edit, ch, words, log=print) -> tuple[Path, list[dict]]:
    fps = ch["fps"]
    shots = plan_shots(edit, words, fps)
    out = P / "build/base"
    out.mkdir(parents=True, exist_ok=True)
    grain = _grain(P, ch, fps)
    lines = []
    for i, s in enumerate(shots):
        n = s["f1"] - s["f0"]
        if n <= 0:
            raise PipelineError(f"shot {i} ({s['at']!r}) has no duration")
        clip = out / f"s{i:03d}.mp4"
        key = short_hash(s.get("src") if not s.get("page") else s.get("page"), s.get("from"), s.get("move"),
                         s.get("speed"), n, ch["grade"], ch["motion"], s.get("crop"), "ft1", i % 5, s.get("under"))
        kf = clip.with_suffix(".key")
        if not (clip.exists() and kf.exists() and kf.read_text() == key):
            if s.get("page") and s.get("under"):     # the page sits on dimmed, softened footage
                u = s["under"]
                dim = float(u.get("dim", 0.55))
                blur = float(u.get("blur", 6))
                ex = f",gblur=sigma={blur}" if blur else ""
                ex += f",eq=brightness={-0.32 * dim:.3f}:saturation={1 - 0.5 * dim:.2f},vignette=angle=0.9"
                _footage(P, u, n, fps, ch, clip, move=u.get("move", "push"), extra=ex)
            elif s.get("page"):
                off = (i * 1.37) % 4.0           # vary the grain so consecutive pages don't repeat it
                ffmpeg(["-stream_loop", "-1", "-ss", f"{off:.2f}", "-i", grain, "-frames:v", n, "-c:v", "libx264",
                        "-preset", "veryfast", "-crf", "16", "-r", fps, "-pix_fmt", "yuv420p", clip])
            else:
                _footage(P, s, n, fps, ch, clip)
            kf.write_text(key)
        lines.append(f"file '{clip.name}'")
        if s.get("page") in VIDEO_PAGES:        # the boxed clip itself: trimmed, lightly graded, played in the page
            w, h = (1600, 900) if s["page"] == "box" else (960, 720)
            vc = P / "build/hf/assets/vid" / f"v{i:03d}.mp4"
            vc.parent.mkdir(parents=True, exist_ok=True)
            vk = vc.with_suffix(".key")
            k2 = short_hash(s["src"], s.get("from"), n, s.get("crop"), w, "v1")
            if not (vc.exists() and vk.exists() and vk.read_text() == k2):
                _footage(P, s, n, fps, ch, vc, w=w, h=h, grade=False)
                vk.write_text(k2)
            s["_vid"] = f"assets/vid/{vc.name}"
    (out / "list.txt").write_text("\n".join(lines) + "\n")
    base = P / "build/hf/assets/base.mp4"
    base.parent.mkdir(parents=True, exist_ok=True)
    ffmpeg(["-f", "concat", "-safe", "0", "-i", out / "list.txt", "-c", "copy", base])
    log(f"base: {len(shots)} shots, {duration(base):.2f}s")
    return base, shots


# ---------------------------------------------------------------- overlay
def _mark(text: str, color: str) -> str:
    """*word* -> gold."""
    return re.sub(r"\*(.+?)\*", lambda m: f'<span style="color:{color}">{m.group(1)}</span>', esc(text))


def _fmt(prefix, value, suffix="") -> str:
    return f"{prefix}{value:,}{suffix}"


CARD_SUIT = {"s": ("♠", "#15120F"), "c": ("♣", "#15120F"), "h": ("♥", "#C8322B"), "d": ("♦", "#C8322B")}
ICONS = {
    "tv": '<rect x="14" y="30" width="92" height="66" rx="10"/><path d="M44 12l16 16 16-16M40 106h40"/>',
    "phone": '<rect x="36" y="10" width="48" height="100" rx="10"/><circle cx="60" cy="94" r="4"/>'
             '<path d="M48 30h24M48 44h24M48 58h14"/>',
    "mic": '<rect x="44" y="10" width="32" height="56" rx="16"/><path d="M30 52a30 30 0 0 0 60 0M60 82v24M44 106h32"/>',
}


class Telly(Pages2, Composition):
    def __init__(self, words, out, ch, offset, proj):
        super().__init__(words, out)
        self.W, self.H, self.FPS = 1920, 1080, ch["fps"]
        self.ch, self.p, self.off, self.proj = ch, ch["palette"], offset, proj
        self.dips: list[float] = []
        self.sfx: list[tuple[float, str]] = []
        self.idents: list[tuple[float, str]] = []           # (t, intro|outro|sting): the Telly Ident cues
        self.silence: list[tuple[float, float]] = []        # windows where the music bed is cut dead
        self.pages: list[tuple[str, float, float]] = []

    # ---- helpers
    def t(self, at, after=0.0, lead=0.0) -> float:
        return resolve(self.words, at, after + self.off, lead) - self.off

    def cue(self, t, kind):
        self.sfx.append((t, kind))

    def add(self, gid, t0, t1, inner, style="position:absolute;inset:0", z=20, cls="gfx"):
        self.els.append(self.clip_div(gid, t0, t1, inner, f"{style};z-index:{z}", cls))
        if "page" in cls.split():
            self.pages.append((gid, t0, t1))

    # ---- motion system (LEVEL_UP.md 1): applied to every page after it is built
    NO_PUSH = ("sp", "sg", "eo", "chp", "mp")           # pages that move their own camera

    def motion(self, gid, t0, t1, push=0.085):
        """Constant push with a slow Y-tilt on the page, the halo drifting the other way (parallax), cut-outs
        floating in 3D."""
        if gid.rstrip("0123456789") in self.NO_PUSH or t1 - t0 < 0.3:
            return
        d = t1 - t0
        self.tw(f'tl.fromTo("#{gid}",{{scale:1,rotationY:-1.4,transformPerspective:1800}},{{scale:{1 + push:.3f},rotationY:1.4,'
                f'duration:{d:.3f},ease:"sine.inOut",immediateRender:false}},{t0:.3f});')
        self.tw(f'tl.fromTo("#{gid} .halo",{{scale:1.12,x:40}},{{scale:1,x:-40,duration:{d:.3f},ease:"none",immediateRender:false}},{t0:.3f});')
        self.tw(f'tl.fromTo("#{gid} .co,#{gid} .lu-img",{{rotationY:-5,rotationX:1.5,transformPerspective:1400}},{{rotationY:4,rotationX:-1,'
                f'duration:{d:.3f},ease:"sine.inOut",immediateRender:false}},{t0:.3f});')

    def punch(self, t, big=False):
        """Stressed word: the whole frame kicks (+6-9 %), a two-frame shake, a sub hit."""
        k = 1.09 if big else 1.06
        self.tw(f'tl.to("#root",{{keyframes:[{{scale:{k},x:-7,y:4,duration:0.001}},{{x:6,y:-4,duration:0.033}},{{x:-3,y:2,duration:0.033}},'
                f'{{scale:1,x:0,y:0,duration:0.32,ease:"expo.out"}}]}},{t:.3f});')
        self.cue(t, "sub")

    def transition(self, kind, t):
        """Into a shot: whip (geography jumps), zoom (through a map), glitch (internet things), leak (warm flash)."""
        if kind == "whip":
            self.tw(f'tl.to("#root",{{keyframes:[{{x:-140,scale:1.12,filter:"blur(18px)",duration:0.001}},{{x:0,scale:1,filter:"blur(0px)",duration:0.24,'
                    f'ease:"expo.out"}}]}},{t:.3f});')
            self.cue(t - 0.12, "swish")
        elif kind == "zoom":
            self.tw(f'tl.to("#root",{{keyframes:[{{scale:1.35,filter:"blur(12px)",duration:0.001}},{{scale:1,filter:"blur(0px)",'
                    f'duration:0.4,ease:"expo.out"}}]}},{t:.3f});')
            self.cue(t - 0.7, "riser")
        elif kind == "glitch":
            gid = self.nid("gx")
            bars = "".join(f'<i style="top:{(k * 137) % 1000}px;height:{18 + (k * 53) % 70}px;--x:{((k * 71) % 120) - 60}px"></i>' for k in range(9))
            self.add(gid, t - 0.02, t + 0.22, f'<div class="gx">{bars}</div>', z=60)
            self.tw(f'tl.to("#root",{{keyframes:[{{x:12,filter:"hue-rotate(40deg) saturate(1.8)",duration:0.001}},{{x:-9,duration:0.05}},'
                    f'{{x:4,duration:0.05}},{{x:0,filter:"none",duration:0.06}}]}},{t:.3f});')
            self.cue(t, "glitch")
        if kind in ("leak", "whip", "zoom"):
            self.leak(t)

    def leak(self, t):
        gid = self.nid("lk")
        self.add(gid, t - 0.05, t + 0.7, '<div class="leak"></div>', z=58)
        self.tw(f'tl.fromTo("#{gid} .leak",{{opacity:0,xPercent:-30}},{{keyframes:[{{opacity:0.85,xPercent:0,duration:0.12}},'
                f'{{opacity:0,xPercent:25,duration:0.55}}]}},{t - 0.05:.3f});')

    def dust(self, end):
        """Slow drifting dust over everything (texture, LEVEL_UP.md 12)."""
        import random
        r = random.Random(5)
        motes = []
        for k in range(34):
            sz = r.uniform(2, 6.5)
            motes.append(f'<i style="left:{r.uniform(0, 1920):.0f}px;top:{r.uniform(0, 1080):.0f}px;width:{sz:.1f}px;height:{sz:.1f}px;'
                         f'opacity:{r.uniform(.12, .45):.2f};filter:blur({r.uniform(0, 2.2):.1f}px)"></i>')
        self.add("dust", 0, end, f'<div class="dust">{"".join(motes)}</div>', z=55)
        for k in range(34):
            dx, dy, d = r.uniform(-160, 160), r.uniform(-260, -60), r.uniform(9, 16)
            self.tw(f'tl.fromTo(".dust i:nth-child({k + 1})",{{x:0,y:0}},{{x:{dx:.0f},y:{dy:.0f},duration:{d:.1f},ease:"sine.inOut",'
                    f'repeat:{int(end / d) + 1},yoyo:true}},0);')

    def rise(self, sel, t, d=0.45, y=24, delay=0.0):
        """Snap up into place: a slight overshoot, motion blur while it moves."""
        d = min(d, 0.42)
        self.tw(f'tl.fromTo("{sel}",{{opacity:0,y:{y * 1.6:.0f},filter:"blur(6px)"}},{{opacity:1,y:0,filter:"blur(0px)",'
                f'duration:{d},ease:"back.out(1.5)"}},{t + delay:.3f});')

    def popin(self, sel, t, d=0.42, s0=0.6):
        self.tw(f'tl.fromTo("{sel}",{{opacity:0,scale:{s0}}},{{opacity:1,scale:1,duration:{d},ease:"back.out(1.8)"}},{t:.3f});')

    def slide(self, sel, t, x=-160, d=0.55):
        """Snap in sideways: fast, a small overshoot, horizontal motion blur."""
        d = min(d, 0.42)
        self.tw(f'tl.fromTo("{sel}",{{opacity:0,x:{x * 1.5:.0f},filter:"blur(10px)"}},{{opacity:1,x:0,filter:"blur(0px)",'
                f'duration:{d},ease:"back.out(1.3)"}},{t:.3f});')

    def drift(self, sel, t0, t1, s0=1.0, s1=1.05, y0=0, y1=-10):
        self.tw(f'tl.fromTo("{sel}",{{scale:{s0},y:{y0}}},{{scale:{s1},y:{y1},duration:{max(0.1, t1 - t0):.3f},ease:"none"}},{t0:.3f});')

    def counter(self, sel, t, d, v0, v1, prefix="", suffix="", ease="power2.out"):
        if d > 0.35:
            self.cue(t, "tick")
        self.tw(f'(function(){{var o={{v:{v0}}},el=document.querySelector("{sel}");tl.fromTo(o,{{v:{v0}}},{{v:{v1},duration:{d:.3f},'
                f'ease:"{ease}",onUpdate:function(){{el.textContent="{prefix}"+Math.round(o.v).toLocaleString("en-GB")+"{suffix}";}}}},{t:.3f});}})();')

    def word(self, gid, text, t, cls="kw", style=""):
        """Glowing keyword, popped in with a sound."""
        self.add(gid, t, self._end, f'<div class="{cls}" style="{style}">{_mark(text, self.p["gold"])}</div>', z=30)
        self.popin(f"#{gid} .{cls}", t, 0.4, 0.82)
        self.cue(t, "pop")

    def cut(self, src) -> str:
        return self.asset(self.proj / "media" / src)

    # ---- text over full-frame footage
    def glow(self, g, t0, t1):
        gid = self.nid("gl")
        pos = {"center": "top:50%;transform:translateY(-50%)", "low": "bottom:190px", "top": "top:150px"}[g.get("pos", "center")]
        self.add(gid, t0, t1, f'<div class="scrim"></div><div class="kw-wrap" style="{pos}"><div class="kw">{_mark(g["text"], self.p["gold"])}</div></div>')
        self.tw(f'tl.fromTo("#{gid} .scrim",{{opacity:0}},{{opacity:1,duration:0.4}},{t0:.3f});')
        self.popin(f"#{gid} .kw", t0, 0.42, 0.82)
        self.cue(t0, "pop")

    def big(self, g, t0, t1):
        gid = self.nid("bg")
        v, pre, suf = int(g["value"]), g.get("prefix", ""), g.get("suffix", "")
        sub = f'<div class="big-sub">{_mark(g["sub"], self.p["gold"])}</div>' if g.get("sub") else ""
        self.add(gid, t0, t1, f'<div class="scrim"></div><div class="big-wrap"><div class="big num"{_fit(pre, v, suf)}>{_fmt(pre, v, suf)}</div>{sub}</div>')
        self.tw(f'tl.fromTo("#{gid} .scrim",{{opacity:0}},{{opacity:1,duration:0.4}},{t0:.3f});')
        self.popin(f"#{gid} .big", t0, 0.45, 0.85)
        self.counter(f"#{gid} .big", t0, min(1.1, (t1 - t0) * 0.5), 0, v, pre, suf)
        if sub:
            self.rise(f"#{gid} .big-sub", t0, 0.4, 14, 0.35)
        self.cue(t0, "hit")

    def tag(self, g, t0, t1):
        gid = self.nid("tg")
        sub = f'<div class="tag-sub">{esc(g["sub"])}</div>' if g.get("sub") else ""
        self.add(gid, t0, t1, f'<div class="tag"><div class="tag-bar"></div><div class="tag-t">{esc(g["text"])}</div>{sub}</div>')
        self.tw(f'tl.fromTo("#{gid} .tag-bar",{{scaleY:0}},{{scaleY:1,duration:0.35,ease:"power3.out"}},{t0:.3f});')
        self.slide(f"#{gid} .tag-t", t0 + 0.05, -40, 0.45)
        if sub:
            self.slide(f"#{gid} .tag-sub", t0 + 0.18, -30, 0.45)
        self.cue(t0, "pop")

    # ---- the box
    def _frame(self, gid, x, y, w, h, t0, tag):
        """Thin gold stroke drawing on around the box, soft glow, source tag above its top-left corner."""
        per = 2 * (w + h)
        svg = (f'<svg class="bx-svg" width="{w + 40}" height="{h + 40}" style="left:{x - 20}px;top:{y - 20}px">'
               f'<rect x="20" y="20" width="{w}" height="{h}" rx="16" ry="16" pathLength="{per}" '
               f'stroke-dasharray="{per}" stroke-dashoffset="{per}"/></svg>')
        tg = (f'<div class="bx-tag" style="left:{x}px;top:{y - 46}px"><i></i>{esc(tag)}</div>') if tag else ""
        self.add(gid + "f", t0, self._end_of[gid], svg + tg, z=26)
        self.tw(f'tl.to("#{gid}f rect",{{strokeDashoffset:0,duration:0.55,ease:"power2.inOut"}},{t0 + 0.05:.3f});')
        if tag:
            self.slide(f"#{gid}f .bx-tag", t0 + 0.25, -24, 0.4)

    def box(self, s, t0, t1):
        gid = self.nid("bx")
        x, y, w, h = BOX[s.get("pos", "center")]
        self._end_of[gid] = t1
        self.els.append(f'<video id="{gid}" class="clip bx-vid" src="{s["_vid"]}" muted data-start="{t0:.3f}" '
                        f'data-duration="{t1 - t0:.3f}" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px"></video>')
        self.tw(f'tl.fromTo("#{gid}",{{opacity:0,scale:0.94}},{{opacity:1,scale:1,duration:0.45,ease:"power3.out"}},{t0:.3f});')
        self._frame(gid, x, y, w, h, t0, s.get("tag"))
        self.cue(t0, "whoosh")
        if s.get("side"):
            sd = s["side"]
            ta = self.t(sd["at"], t0, 0.05) if "at" in sd else t0 + 0.5
            sx = x + w + 50 if s.get("pos") == "left" else 70
            self.add(gid + "s", ta, t1, f'<div class="side kw" style="left:{sx}px">{_mark(sd["text"], self.p["gold"])}</div>', z=30)
            self.popin(f"#{gid}s .side", ta, 0.4, 0.8)
            self.cue(ta, "pop")

    def boxphoto(self, s, t0, t1):
        gid = self.nid("bp")
        x, y, w, h = BOX[s.get("pos", "center")]
        self._end_of[gid] = t1
        src = self.cut(s["src"])
        self.add(gid, t0, t1, f'<div class="bx-ph" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px">'
                              f'<img src="{src}" style="object-position:{s.get("origin", "50% 50%")}"/></div>', z=22)
        self.tw(f'tl.fromTo("#{gid} .bx-ph",{{opacity:0,scale:0.94}},{{opacity:1,scale:1,duration:0.45,ease:"power3.out"}},{t0:.3f});')
        self.drift(f"#{gid} .bx-ph img", t0, t1, 1.0, 1.06, 0, 0)
        self._frame(gid, x, y, w, h, t0, s.get("tag"))
        self.cue(t0, "shutter")

    def tv(self, s, t0, t1):
        """The channel's own device: the logo's retro telly, playing the clip."""
        gid = self.nid("tv")
        self._end_of[gid] = t1
        self.els.append(f'<video id="{gid}" class="clip tv-vid" src="{s["_vid"]}" muted data-start="{t0:.3f}" '
                        f'data-duration="{t1 - t0:.3f}"></video>')
        set_ = (f'<div class="tv-set"><div class="tv-ant"></div><div class="tv-knobs"><i></i><i></i><b></b></div></div>'
                f'<div class="tv-glass"></div>')
        self.add(gid + "s", t0, t1, set_, z=21)
        self.add(gid + "g", t0, t1, '<div class="tv-scan"></div>', z=24)
        for sel in (f"#{gid}s .tv-set", f"#{gid}"):
            self.tw(f'tl.fromTo("{sel}",{{opacity:0,y:40}},{{opacity:1,y:0,duration:0.5,ease:"power3.out"}},{t0:.3f});')
        self.tw(f'tl.fromTo("#{gid}",{{filter:"brightness(3) contrast(0.6)"}},{{filter:"brightness(1) contrast(1)",duration:0.5}},{t0 + 0.15:.3f});')
        self.cue(t0, "whoosh")
        if s.get("word"):
            ta = self.t(s["word_at"], t0, 0.05) if s.get("word_at") else t0 + 0.6
            self.word(gid + "w", s["word"], ta, "kw tv-word")

    # ---- full-frame graphic pages (over the grain base)
    def number(self, s, t0, t1):
        gid = self.nid("nm")
        tl_ = self.t(s["land"], t0, 0.0) if s.get("land") else t0 + 1.0
        pre, v = s.get("prefix", ""), int(s["value"])
        sub = f'<div class="big-sub">{_mark(s["sub"], self.p["gold"])}</div>' if s.get("sub") else ""
        self.add(gid, t0, t1, f'<div class="halo"></div><div class="big-wrap"><div class="big num"{_fit(pre, v)}>{pre}0</div>{sub}</div>', z=10, cls="page")
        self.tw(f'tl.fromTo("#{gid} .big",{{opacity:0,filter:"blur(12px)"}},{{opacity:1,filter:"blur(0px)",duration:0.5}},{t0 + 0.1:.3f});')
        self.counter(f"#{gid} .big", t0 + 0.1, max(0.4, tl_ - t0 - 0.05), 0, v, pre, ease="power3.in")
        self.tw(f'tl.fromTo("#{gid} .big",{{scale:1.12}},{{scale:1,duration:0.5,ease:"back.out(2)"}},{tl_:.3f});')
        self.tw(f'tl.fromTo("#{gid} .halo",{{opacity:0,scale:0.6}},{{opacity:1,scale:1,duration:0.6}},{tl_:.3f});')
        if sub:
            self.rise(f"#{gid} .big-sub", tl_, 0.4, 14, 0.25)
        self.cue(tl_, "hit")
        self.drift(f"#{gid} .big-wrap", t0, t1, 1.0, 1.04, 0, 0)

    def map(self, s, t0, t1):
        gid = self.nid("mp")
        arg = {k: s[k] for k in ("focus", "show", "center", "scale") if k in s}
        arg["pins"] = [s["pin"]] if s.get("pin") else []
        geo = json.loads(subprocess.run(["node", str(HERE / "geo.cjs"), json.dumps(arg)], capture_output=True,
                                        text=True, check=True).stdout)
        paths = "".join(f'<path class="{"mp-f" if g["focus"] else "mp-o"}" d="{g["d"]}"/>' for g in geo["paths"])
        pin = ""
        if geo["pins"]:
            px, py = geo["pins"][0]
            pin = (f'<g class="mp-pin" transform="translate({px},{py})"><circle class="mp-ring" r="34"/><circle class="mp-dot" r="11"/></g>')
            label = (f'<div class="mp-label kw" style="left:{px + 50}px;top:{py - 70}px">{esc(s.get("label", ""))}</div>')
        svg = f'<svg class="mp-svg" viewBox="0 0 1920 1080" width="1920" height="1080">{paths}{pin}</svg>'
        self.add(gid, t0, t1, f'<div class="mp-zoom">{svg}{label if geo["pins"] else ""}</div>', z=10, cls="page")
        self.tw(f'tl.fromTo("#{gid} .mp-f",{{strokeDashoffset:9000,fillOpacity:0}},{{strokeDashoffset:0,fillOpacity:1,duration:1.2,ease:"power2.inOut"}},{t0:.3f});')
        self.tw(f'tl.fromTo("#{gid} .mp-o",{{opacity:0}},{{opacity:1,duration:0.8}},{t0:.3f});')
        self.cue(t0, "whoosh")
        if geo["pins"]:
            tp = self.t(s["pin_at"], t0, 0.05) if s.get("pin_at") else t0 + 1.0
            px, py = geo["pins"][0]
            self.tw(f'tl.fromTo("#{gid} .mp-zoom",{{scale:1}},{{scale:{s.get("zoom", 1.35)},duration:{t1 - t0:.3f},ease:"power1.inOut",'
                    f'transformOrigin:"{px}px {py}px"}},{t0:.3f});')
            self.popin(f"#{gid} .mp-dot", tp, 0.35, 0.1)
            self.tw(f'tl.fromTo("#{gid} .mp-ring",{{scale:0.3,opacity:1}},{{scale:1.6,opacity:0,duration:1.1,repeat:1,ease:"power1.out"}},{tp:.3f});')
            self.popin(f"#{gid} .mp-label", tp + 0.1, 0.4, 0.8)
            self.cue(tp, "pop")

    def sat(self, s, t0, t1):
        """Satellite fly-in: real Sentinel-2 imagery, wide view easing down onto a gold pin (see sat.py for the licence)."""
        from . import sat as S
        gid = self.nid("sp")
        lon, lat = s["pin"]
        slon, slat = s.get("start", s["pin"])
        v0, v1 = s.get("z", [6.0, 12.3])
        layers = s.get("layers", [6, 9, 12])
        zb = layers[0]
        land = float(s.get("land", 0.85))                 # share of the shot the fly-in takes; the rest holds and drifts
        px0, py0 = S.px(lon, lat, zb)
        sx, sy = S.px(slon, slat, zb)
        cx0, cy0 = sx - px0, sy - py0                     # start view centre, base-zoom pixels from the pin

        def ease(u):                                      # power2.inOut over the landing part, then a slow creep to the end
            a = min(1.0, u / land)
            e = 2 * a * a if a < 0.5 else 1 - (-2 * a + 2) ** 2 / 2
            return 0.97 * e + 0.03 * max(0.0, u - land) / max(1e-6, 1 - land)

        def alpha(i, v):
            if i == 0:
                return 1.0
            return min(1.0, max(0.0, (v - (layers[i] - 1.2)) / 0.7))

        n = max(8, int((t1 - t0) * 15))
        frames = []
        for k in range(n + 1):
            u = k / n
            e = ease(u)
            v = v0 + (v1 - v0) * e
            sc = 2 ** (v - zb)
            w = min(1.0, e / 0.55)
            w = w * w * (3 - 2 * w)
            cx, cy = cx0 * (1 - w), cy0 * (1 - w)
            frames.append((t0 + u * (t1 - t0), 960 - sc * cx, 540 - sc * cy, sc, [alpha(i, v) for i in range(len(layers))]))
        # each layer's size: enough to cover the screen whenever it can be seen
        imgs = []
        for i, z in enumerate(layers):
            hw = hh = 0.0
            for k, (_, X, Y, sc, al) in enumerate(frames):
                covered = i + 1 < len(layers) and al[i + 1] >= 1.0
                if al[i] <= 0 or covered:
                    continue
                k_ = 2 ** (z - zb) / sc                   # screen px -> layer-i px
                hw = max(hw, max(abs(X), abs(1920 - X)) * k_)
                hh = max(hh, max(abs(Y), abs(1080 - Y)) * k_)
            w_, h_ = min(4096, int(hw * 2) + 96), min(4096, int(hh * 2) + 96)
            name = f"sat_{lon:.4f}_{lat:.4f}_z{z}_{w_}x{h_}.jpg"
            path = S.still(self.proj / "media" / "sat" / name, lon, lat, z, w_, h_, cache=self.proj / "media" / "sat" / "tiles")
            f = 2 ** (zb - z)
            imgs.append(f'<img class="sp-img sp-l{i}" src="{self.asset(path)}" style="left:{-w_ * f / 2:.2f}px;top:{-h_ * f / 2:.2f}px;'
                        f'width:{w_ * f:.3f}px;height:{h_ * f:.3f}px"/>')
        pin = ('<div class="sp-pin"><svg width="240" height="240" viewBox="-120 -120 240 240" style="position:absolute;left:-120px;top:-120px">'
               '<circle class="mp-ring" r="34"/><circle class="mp-dot" r="11"/></svg>'
               f'<div class="mp-label kw sp-label">{esc(s.get("label", ""))}</div></div>')
        geo = ""                                          # maps v2: a glowing boundary outline and dashed routes
        if s.get("outline") or s.get("route"):
            def W(lo, la):
                x_, y_ = S.px(lo, la, zb)
                return x_ - px0, y_ - py0
            ds = []
            if s.get("outline"):
                for ring in S.outline(s["outline"], self.proj / "media" / "sat"):
                    ds.append(("sp-out", "M" + " L".join(f"{a:.1f} {b:.1f}" for a, b in (W(*p) for p in ring)) + " Z"))
            if s.get("route"):
                ds.append(("sp-route", "M" + " L".join(f"{a:.1f} {b:.1f}" for a, b in (W(*p) for p in s["route"]))))
            k = 2 ** (v1 - zb)                            # the world layer is CSS-scaled: size lines for the landing zoom
            sty = {"sp-out": f"stroke-width:{5 / k:.3f}px;filter:drop-shadow(0 0 {6 / k:.3f}px rgba(242,203,114,.95)) "
                             f"drop-shadow(0 0 {20 / k:.3f}px rgba(217,168,69,.7))",
                   "sp-route": f"stroke-width:{5 / k:.3f}px;filter:drop-shadow(0 0 {6 / k:.3f}px rgba(217,168,69,.8))"}
            geo = ('<svg class="sp-geo" width="1" height="1">' +
                   "".join(f'<path class="{c}" d="{d}" pathLength="1" style="{sty[c]}"/>' for c, d in ds) + '</svg>')
        cred = S.CREDIT + (" · " + S.OSM_CREDIT if s.get("outline") else "")
        credit = f'<div class="sp-credit">{esc(cred)}</div>'
        self.add(gid, t0, t1, f'<div class="sp-world">{"".join(imgs)}{geo}</div><div class="sp-grade"></div>{pin}{credit}', z=10, cls="page")
        for (ta, xa, ya, sa, aa), (tb, xb, yb, sb, ab) in zip(frames, frames[1:]):
            d = tb - ta
            self.tw(f'tl.fromTo("#{gid} .sp-world",{{x:{xa:.2f},y:{ya:.2f},scale:{sa:.5f}}},{{x:{xb:.2f},y:{yb:.2f},scale:{sb:.5f},'
                    f'duration:{d:.4f},ease:"none",force3D:false,immediateRender:false}},{ta:.4f});')
            self.tw(f'tl.fromTo("#{gid} .sp-pin",{{x:{xa:.2f},y:{ya:.2f}}},{{x:{xb:.2f},y:{yb:.2f},duration:{d:.4f},ease:"none",'
                    f'force3D:false,immediateRender:false}},{ta:.4f});')
            for i in range(1, len(layers)):
                if aa[i] != ab[i]:
                    self.tw(f'tl.fromTo("#{gid} .sp-l{i}",{{opacity:{aa[i]:.3f}}},{{opacity:{ab[i]:.3f},duration:{d:.4f},ease:"none",'
                            f'immediateRender:false}},{ta:.4f});')
        _, X0, Y0, S0, A0 = frames[0]
        self.tw(f'gsap.set("#{gid} .sp-world",{{x:{X0:.2f},y:{Y0:.2f},scale:{S0:.5f},transformOrigin:"0 0",force3D:false}});')
        self.tw(f'gsap.set("#{gid} .sp-pin",{{x:{X0:.2f},y:{Y0:.2f},force3D:false}});')
        for i in range(1, len(layers)):
            self.tw(f'gsap.set("#{gid} .sp-l{i}",{{opacity:{A0[i]:.3f}}});')
        self.tw(f'tl.fromTo("#{gid} .sp-world",{{opacity:0}},{{opacity:1,duration:0.35}},{t0:.3f});')
        self.cue(t0, "whoosh")
        tp = self.t(s["pin_at"], t0, 0.05) if s.get("pin_at") else t0 + (t1 - t0) * land
        tp = min(tp, t1 - 0.6)
        self.popin(f"#{gid} .mp-dot", tp, 0.35, 0.1)
        self.tw(f'tl.fromTo("#{gid} .mp-ring",{{scale:0.3,opacity:1}},{{scale:1.6,opacity:0,duration:1.1,repeat:1,ease:"power1.out",'
                f'immediateRender:false}},{tp:.3f});')
        self.popin(f"#{gid} .sp-label", tp + 0.1, 0.4, 0.8)
        self.cue(tp, "pop")
        if s.get("outline"):
            to = self.t(s["outline_at"], t0, 0.05) if s.get("outline_at") else max(t0 + 0.3, tp - 0.9)
            self.tw(f'tl.fromTo("#{gid} .sp-out",{{strokeDashoffset:1,fillOpacity:0}},{{strokeDashoffset:0,fillOpacity:1,duration:1.1,'
                    f'ease:"power2.inOut",immediateRender:false}},{to:.3f});')
            self.cue(to, "riser")
        if s.get("route"):
            tr = self.t(s["route_at"], t0, 0.05) if s.get("route_at") else tp + 0.3
            self.tw(f'tl.fromTo("#{gid} .sp-route",{{strokeDashoffset:1}},{{strokeDashoffset:0,duration:0.9,ease:"power2.inOut",'
                    f'immediateRender:false}},{tr:.3f});')
            self.cue(tr, "whoosh")

    def _cutimg(self, src, cls="co", sticker=False, extra=""):
        return f'<img class="{cls}{" sticker" if sticker else ""}" src="{self.cut(src)}" style="{extra}"/>'

    def cutout(self, s, t0, t1):
        gid = self.nid("co")
        side = s.get("side", "right")
        pos = {"right": "right:120px", "left": "left:120px", "center": "left:50%;margin-left:-480px"}[side]
        back = f'<div class="back num" style="{"left:90px" if side == "right" else "right:90px"}">{esc(s["back"])}</div>' if s.get("back") else ""
        ring = '<div class="ring"></div>' if s.get("ring") else ""
        img = self._cutimg(s["src"], sticker=s.get("sticker", False))
        self.add(gid, t0, t1, f'<div class="halo"></div>{back}<div class="co-wrap" style="{pos}">{ring}{img}</div>', z=10, cls="page")
        self.slide(f"#{gid} .co-wrap", t0, 140 if side == "right" else -140, 0.55)
        self.drift(f"#{gid} .co", t0, t1, 1.0, 1.04, 0, -8)
        self.cue(t0, "whoosh")
        if back:
            tb = self.t(s["back_at"], t0, 0.05) if s.get("back_at") else t0 + 0.15
            self.tw(f'tl.fromTo("#{gid} .back",{{opacity:0,scale:1.15}},{{opacity:1,scale:1,duration:0.6,ease:"power3.out"}},{tb:.3f});')
            self.cue(tb, "hit")
        if ring:
            self.tw(f'tl.fromTo("#{gid} .ring",{{scale:0.7,opacity:0}},{{scale:1,opacity:1,duration:0.6,ease:"back.out(1.6)"}},{t0 + 0.2:.3f});')
        if s.get("word"):
            ta = self.t(s["word_at"], t0, 0.05) if s.get("word_at") else t0 + 0.5
            left = side == "right"
            self.word(gid + "w", s["word"], ta, "kw co-word", f'{"left:150px" if left else "right:150px;text-align:right"}')
        if s.get("tag"):
            tt = self.t(s["tag_at"], t0, 0.05) if s.get("tag_at") else t0 + 0.35
            self.tag({"text": s["tag"], "sub": s.get("tag_sub")}, tt, t1)

    def pair(self, s, t0, t1):
        gid = self.nid("pr")
        cols = []
        for k, sd in enumerate(("left", "right")):
            it = s[sd]
            cols.append(f'<div class="pr-col pr-{sd}">{self._cutimg(it["src"], "pr-img")}'
                        f'<div class="pr-v num">{esc(it.get("value", ""))}</div><div class="pr-l">{esc(it.get("label", ""))}</div></div>')
        arrow = '<svg class="pr-arrow" width="200" height="60" viewBox="0 0 200 60"><path d="M10 30h170M150 8l30 22-30 22"/></svg>'
        self.add(gid, t0, t1, f'<div class="halo"></div><div class="pr-row">{cols[0]}{arrow}{cols[1]}</div>', z=10, cls="page")
        tr = self.t(s["right"]["at"], t0, 0.05) if s["right"].get("at") else t0 + 0.8
        self.slide(f"#{gid} .pr-left", t0, -120, 0.5)
        self.cue(t0, "whoosh")
        self.tw(f'tl.fromTo("#{gid} .pr-arrow path",{{strokeDashoffset:400}},{{strokeDashoffset:0,duration:0.5}},{tr - 0.2:.3f});')
        self.slide(f"#{gid} .pr-right", tr, 120, 0.5)
        self.cue(tr, "whoosh")
        self.drift(f"#{gid} .pr-row", t0, t1, 1.0, 1.035, 0, 0)

    def ledger(self, s, t0, t1):
        gid = self.nid("lg")
        rows = "".join(f'<div class="lg-row" id="{gid}r{k}"><span class="lg-t">{esc(r["t"])}</span><span class="lg-y">{esc(r.get("y", ""))}</span>'
                       f'<span class="lg-v num">{esc(r["v"])}</span></div>' for k, r in enumerate(s["rows"]))
        tot = s["total"]
        inner = (f'<div class="halo"></div><div class="lg-card"><div class="lg-head">{esc(s.get("title", "the deal"))}</div>{rows}'
                 f'<div class="lg-rule"></div><div class="lg-row lg-tot"><span class="lg-t">{esc(tot["t"])}</span><span class="lg-y"></span>'
                 f'<span class="lg-v num lg-big">{tot.get("prefix", "")}0</span></div></div>')
        self.add(gid, t0, t1, inner, z=10, cls="page")
        self.rise(f"#{gid} .lg-card", t0, 0.5, 30)
        self.cue(t0, "whoosh")
        for k, r in enumerate(s["rows"]):
            ta = self.t(r["a"], t0, 0.05) if r.get("a") else t0 + 0.3 + 0.4 * k
            self.slide(f"#{gid}r{k}", ta, -40, 0.4)
            self.cue(ta, "pop")
        ta = self.t(tot["a"], t0, 0.0) if tot.get("a") else t0 + 1.2
        self.tw(f'tl.fromTo("#{gid} .lg-rule",{{scaleX:0}},{{scaleX:1,duration:0.4,ease:"power2.out"}},{ta - 0.5:.3f});')
        self.rise(f"#{gid} .lg-tot", ta - 0.35, 0.35, 10)
        self.counter(f"#{gid} .lg-big", ta - 0.35, 1.0, 0, int(tot["value"]), tot.get("prefix", ""), tot.get("suffix", ""))
        self.tw(f'tl.fromTo("#{gid} .lg-big",{{textShadow:"0 0 0px rgba(79,191,115,0)"}},{{textShadow:"0 0 46px rgba(79,191,115,.75)",duration:0.5}},{ta + 0.6:.3f});')
        self.cue(ta + 0.6, "hit")

    def strike(self, s, t0, t1):
        gid = self.nid("st")
        self.add(gid, t0, t1, f'<div class="halo"></div><div class="st-wrap"><div class="kw st-w">{esc(s["word"])}</div>'
                              f'<svg class="st-line" width="760" height="60"><path d="M10 34 C200 18, 520 46, 750 26"/></svg></div>', z=10, cls="page")
        self.popin(f"#{gid} .st-w", t0 + 0.05, 0.4, 0.8)
        self.cue(t0 + 0.05, "pop")
        ts = self.t(s["strike_at"], t0, 0.0) if s.get("strike_at") else t0 + 0.6
        self.tw(f'tl.fromTo("#{gid} .st-line path",{{strokeDashoffset:900}},{{strokeDashoffset:0,duration:0.3,ease:"power2.in"}},{ts:.3f});')
        self.tw(f'tl.to("#{gid} .st-w",{{opacity:0.45,duration:0.3}},{ts + 0.25:.3f});')
        self.cue(ts, "whoosh")

    def years(self, s, t0, t1):
        gid = self.nid("yr")
        a, b = int(s["start"]), int(s["end"])
        ticks = "".join(f'<div class="yr-tick" style="left:{100 * (y - a) / (b - a):.2f}%"><span>{y}</span></div>'
                        for y in range(a, b + 1) if y in (a, b) or (y - a) % 3 == 0)
        self.add(gid, t0, t1, f'<div class="halo"></div><div class="yr-wrap"><div class="yr-label kw">{esc(s["label"])}</div>'
                              f'<div class="yr-track"><div class="yr-fill"></div>{ticks}</div></div>', z=10, cls="page")
        tf = self.t(s["fill_at"], t0, 0.05) if s.get("fill_at") else t0 + 0.3
        self.rise(f"#{gid} .yr-track", t0, 0.4, 16)
        self.tw(f'tl.fromTo("#{gid} .yr-fill",{{scaleX:0}},{{scaleX:1,duration:{max(0.8, t1 - tf - 0.4):.2f},ease:"power1.inOut"}},{tf:.3f});')
        self.tw(f'tl.fromTo("#{gid} .yr-tick",{{opacity:0,y:10}},{{opacity:1,y:0,duration:0.3,stagger:0.12}},{tf:.3f});')
        self.popin(f"#{gid} .yr-label", tf + 0.2, 0.4, 0.8)
        self.cue(tf + 0.2, "pop")

    def grid(self, s, t0, t1):
        """A wall of match odds re-pricing itself: the model nobody understands."""
        gid = self.nid("gd")
        import random
        r = random.Random(7)
        cells = []
        for row in range(9):
            for col in range(8):
                v = f"{r.uniform(1.2, 9.5):.2f}"
                hot = r.random() < 0.08
                cells.append(f'<span class="gd-c{" gd-hot" if hot else ""}" style="--d:{r.random():.2f}">{v}</span>')
        self.add(gid, t0, t1, f'<div class="gd">{"".join(cells)}</div><div class="gd-fade"></div>', z=10, cls="page")
        self.tw(f'tl.fromTo("#{gid} .gd-c",{{opacity:0}},{{opacity:1,duration:0.25,stagger:{{each:0.012,from:"random"}}}},{t0:.3f});')
        self.tw(f'tl.fromTo("#{gid} .gd-hot",{{color:"#8E8578",textShadow:"0 0 0 rgba(0,0,0,0)"}},'
                f'{{color:"{self.p["gold"]}",textShadow:"0 0 24px rgba(217,168,69,.8)",duration:0.3,stagger:0.25}},{t0 + 0.6:.3f});')
        self.drift(f"#{gid} .gd", t0, t1, 1.08, 1.0, 0, 0)
        if s.get("word"):
            ta = self.t(s["word_at"], t0, 0.05) if s.get("word_at") else t0 + 0.5
            self.tw(f'tl.to("#{gid} .gd",{{opacity:0.28,filter:"blur(3px)",duration:0.35}},{ta - 0.1:.3f});')
            self.word(gid + "w", s["word"], ta, "kw gd-word")

    def _logo(self, gid, t0, hit, mark=True, pickups=True):
        """The Telly switching on, timed to the ident: CRT line, glass lights up, floodlights, pitch lines draw,
        the three pickup notes light the speaker slats and knobs, and on `hit` the badge punches, a gold sweep
        crosses the body and the wordmark slams in."""
        G = f"#{gid}"
        tw = self.tw
        tw(f'tl.fromTo("{G} .sg-line",{{immediateRender:false,scaleX:0,opacity:1}},{{scaleX:1,duration:0.16,ease:"power2.out"}},{t0 + 0.02:.3f});')
        tw(f'tl.to("{G} .sg-line",{{scaleY:40,opacity:0,duration:0.22,ease:"power2.in"}},{t0 + 0.18:.3f});')
        tw(f'tl.fromTo("{G} .lg",{{immediateRender:false,opacity:0,scaleY:0.02,scaleX:1.08,filter:"brightness(2.6)"}},'
           f'{{opacity:1,scaleY:1,scaleX:1,filter:"brightness(1)",duration:0.42,ease:"expo.out"}},{t0 + 0.2:.3f});')
        tw(f'tl.fromTo("{G} .lg-screen",{{immediateRender:false,opacity:0.06}},{{keyframes:[{{opacity:0.7,duration:0.05}},{{opacity:0.25,duration:0.06}},'
           f'{{opacity:1,duration:0.12}}]}},{t0 + 0.42:.3f});')
        tw(f'tl.fromTo("{G} .lg-flood",{{immediateRender:false,opacity:0}},{{opacity:1,duration:0.08,stagger:0.07}},{t0 + 0.62:.3f});')
        tw(f'tl.fromTo("{G} .lg-line",{{immediateRender:false,strokeDashoffset:1}},{{strokeDashoffset:0,duration:0.75,ease:"power2.inOut",stagger:0.1}},{t0 + 0.72:.3f});')
        tw(f'tl.fromTo("{G} .lg-spot",{{immediateRender:false,scale:0,transformOrigin:"50% 50%"}},{{scale:1,duration:0.3,ease:"back.out(3)"}},{hit - 0.55:.3f});')
        if pickups:
            for i in range(3):
                tp = hit - (3 - i) * 0.5 / 3
                tw(f'tl.to("{G} .lg-slat:nth-child({i + 1}),{G} .lg-slat:nth-child({5 - i})",{{fill:"#FFD873",duration:0.05}},{tp:.3f});')
                tw(f'tl.to("{G} .lg-knob",{{keyframes:[{{scale:1.12,transformOrigin:"50% 50%",duration:0.001}},{{scale:1,duration:0.15}}]}},{tp:.3f});')
                tw(f'tl.to("{G} .lg-dial",{{rotation:"+=40",svgOrigin:"709 443",duration:0.12}},{tp:.3f});')
        tw(f'tl.to("{G} .lg-slat",{{fill:"#FFD873",duration:0.05}},{hit:.3f});')
        tw(f'tl.to("{G} .lg-slat",{{fill:"#8C6A28",duration:0.8}},{hit + 0.35:.3f});')
        tw(f'tl.to("{G} .sg-badge",{{keyframes:[{{scale:1.09,duration:0.001}},{{scale:1,duration:0.6,ease:"expo.out"}}]}},{hit:.3f});')
        tw(f'tl.fromTo("{G} .lg-shine",{{immediateRender:false,x:0,opacity:1}},{{x:1250,opacity:1,duration:0.85,ease:"power2.inOut"}},{hit + 0.02:.3f});')
        tw(f'tl.to("{G} .lg-ball",{{keyframes:[{{scale:1.6,transformOrigin:"50% 50%",filter:"brightness(1.8)",duration:0.001}},'
           f'{{scale:1,filter:"brightness(1)",duration:0.5}}]}},{hit:.3f});')
        tw(f'tl.to("{G} .sg-flash",{{keyframes:[{{opacity:0.42,duration:0.001}},{{opacity:0,duration:0.5,ease:"power2.out"}}]}},{hit:.3f});')
        tw(f'tl.to("{G} .sg-halo",{{keyframes:[{{opacity:0.2,scale:0.8,duration:0.001}},{{opacity:1,scale:1,duration:0.7,ease:"expo.out"}}]}},{hit:.3f});')
        tw(f'tl.fromTo("{G} .sg-stage",{{immediateRender:false,x:0,y:0}},{{keyframes:[{{x:-7,y:4,duration:0.04}},{{x:6,y:-5,duration:0.04}},'
           f'{{x:-3,y:2,duration:0.05}},{{x:0,y:0,duration:0.08}}]}},{hit:.3f});')
        if mark:
            tw(f'tl.fromTo("{G} .sg-mark span",{{immediateRender:false,opacity:0,scale:1.7,filter:"blur(8px)"}},{{opacity:1,scale:1,filter:"blur(0px)",'
               f'duration:0.38,ease:"expo.out",stagger:0.022}},{hit - 0.03:.3f});')
            tw(f'tl.fromTo("{G} .sg-rule",{{immediateRender:false,scaleX:0}},{{scaleX:1,duration:0.6,ease:"expo.out"}},{hit + 0.15:.3f});')

    def _logo_html(self, gid, mark=True, extra=""):
        letters = "".join(f"<span>{c if c != ' ' else '&nbsp;'}</span>" for c in "FOOTBALL TELLY")
        wm = f'<div class="sg-mark">{letters}</div><div class="sg-rule"></div>' if mark else ""
        return (f'<div class="halo sg-halo"></div><div class="sg-line"></div><div class="sg-stage">'
                f'<div class="sg-badge">{logo_svg(gid)}</div>{wm}</div>{extra}<div class="sg-flash"></div>')

    def _ident(self, kind, t, until):
        """Play an ident cue (channels/football_telly/media/ident_*.wav) and cut the music bed dead under it."""
        self.idents.append((t, kind))
        self.silence.append((t - 0.04, until))

    def sting(self, s, t0, t1):
        """Opening ident (after the hook): the telly switches on to the Telly Ident; the logo locks on the brass hit."""
        from channels.football_telly.ident import IDENT_INTRO_HIT
        gid = self.nid("sg")
        self.add(gid, t0, t1, self._logo_html(gid), z=10, cls="page")
        hit = t0 + IDENT_INTRO_HIT
        self._logo(gid, t0, hit)
        self.drift(f"#{gid} .sg-stage", hit + 0.6, t1, 1.0, 1.03, 0, 0)
        self._ident("intro", t0, t1 - 0.2)

    def outro(self, s, t0, t1):
        """Closing ident under the end screen: the theme twice; the logo lands on the first hit, the end-screen
        frames (where YouTube puts its video and subscribe elements) on the second."""
        from channels.football_telly.ident import IDENT_OUTRO_HITS
        gid = self.nid("eo")
        h1, h2 = (t0 + h for h in IDENT_OUTRO_HITS)
        boxes = ('<div class="eo-box eo-a"><span>Watch next</span></div><div class="eo-box eo-b"><span>Recommended</span></div>'
                 '<div class="eo-sub"></div>')
        self.add(gid, t0, t1, f'<div class="eo">{self._logo_html(gid, extra=boxes)}</div>', z=10, cls="page")
        self._logo(gid, t0, h1)
        self.tw(f'tl.to("#{gid} .sg-stage",{{scale:0.42,y:-330,duration:0.9,ease:"expo.inOut"}},{h2 - 1.4:.3f});')
        self.tw(f'tl.fromTo("#{gid} .eo-box",{{immediateRender:false,opacity:0,y:40,scale:0.94}},{{opacity:1,y:0,scale:1,duration:0.55,ease:"expo.out",stagger:0.09}},{h2 - 0.05:.3f});')
        self.tw(f'tl.fromTo("#{gid} .eo-sub",{{immediateRender:false,opacity:0,scale:0.6}},{{opacity:1,scale:1,duration:0.5,ease:"back.out(2)"}},{h2 + 0.1:.3f});')
        self.tw(f'tl.to("#{gid} .sg-flash",{{keyframes:[{{opacity:0.3,duration:0.001}},{{opacity:0,duration:0.5}}]}},{h2:.3f});')
        self._ident("outro", t0, t1 + 1)

    def chapter(self, s, t0, t1):
        """Chapter stinger: a diagonal gold/black shutter wipes across, the chapter title lands on the hit."""
        from channels.football_telly.ident import IDENT_STING_HIT
        gid = self.nid("chp")
        hit = t0 + IDENT_STING_HIT
        num = f'<div class="chp-n">{esc(str(s["n"]))}</div>' if s.get("n") else ""
        self.add(gid, t0, t1, f'<div class="chp-bar chp-gold"></div><div class="chp-bar chp-ink"></div>'
                              f'<div class="chp-t">{num}<div class="chp-title">{esc(s["title"])}</div></div>', z=45, cls="page")
        self.tw(f'tl.fromTo("#{gid} .chp-gold",{{xPercent:-130}},{{xPercent:0,duration:0.38,ease:"expo.inOut"}},{t0:.3f});')
        self.tw(f'tl.fromTo("#{gid} .chp-ink",{{xPercent:-130}},{{xPercent:0,duration:0.38,ease:"expo.inOut"}},{t0 + 0.07:.3f});')
        self.tw(f'tl.fromTo("#{gid} .chp-t",{{opacity:0,x:-80}},{{opacity:1,x:0,duration:0.5,ease:"expo.out"}},{hit - 0.05:.3f});')
        self.tw(f'tl.fromTo("#{gid} .chp-title",{{letterSpacing:"0.12em"}},{{letterSpacing:"-0.01em",duration:1.2,ease:"expo.out"}},{hit:.3f});')
        self.tw(f'tl.to("#{gid} .chp-ink,#{gid} .chp-gold,#{gid} .chp-t",{{xPercent:130,duration:0.4,ease:"expo.in",stagger:0.05}},{t1 - 0.4:.3f});')
        self.cue(t0, "whoosh")    # owner, 2026-12-10: the theme plays only after the hook and at the outro, never here

    def silhouette(self, s, t0, t1):
        gid = self.nid("sl")
        img = self._cutimg(s["src"], "co sl-img")
        self.add(gid, t0, t1, f'<div class="halo"></div><div class="co-wrap" style="left:50%;margin-left:-480px">{img}'
                              f'<div class="sl-q">?</div></div>', z=10, cls="page")
        self.rise(f"#{gid} .co-wrap", t0, 0.6, 40)
        self.cue(t0, "whoosh")
        self.drift(f"#{gid} .sl-img", t0, t1, 1.0, 1.05, 0, 0)
        if s.get("word"):
            self.els[-1] = self.els[-1].replace('<div class="sl-q">?</div>', "").replace("left:50%;margin-left:-480px", "right:100px")
            ta = self.t(s["word_at"], t0, 0.05) if s.get("word_at") else t0 + 0.5
            self.word(gid + "w", s["word"], ta, "kw sl-word")
        else:
            tq = self.t(s["q_at"], t0, 0.05) if s.get("q_at") else t0 + 0.5
            self.popin(f"#{gid} .sl-q", tq, 0.45, 0.5)
            self.cue(tq, "pop")

    def icons(self, s, t0, t1):
        gid = self.nid("ic")
        tiles = "".join(f'<div class="ic-tile" id="{gid}i{k}"><svg viewBox="0 0 120 120" width="200" height="200">{ICONS[it["icon"]]}</svg>'
                        f'<svg class="ic-x" viewBox="0 0 220 220" width="220" height="220"><circle cx="110" cy="110" r="100" pathLength="1"/>'
                        f'<path d="M181 39L39 181" pathLength="1"/></svg>'
                        f'<div class="ic-t">{esc(it["t"])}</div></div>' for k, it in enumerate(s["items"]))
        person = f'<div class="co-wrap ic-person">{self._cutimg(s["src"], "co ic-img")}</div>' if s.get("src") else ""
        self.add(gid, t0, t1, f'<div class="halo"></div>{person}<div class="ic-row{" ic-orbit" if person else ""}">{tiles}</div>', z=10, cls="page")
        if person:
            self.rise(f"#{gid} .ic-person", t0, 0.55, 40)
            self.drift(f"#{gid} .ic-img", t0, t1, 1.0, 1.04, 0, -6)
        for k, it in enumerate(s["items"]):
            ta = self.t(it["a"], t0, 0.05) if it.get("a") else t0 + 0.2 + k
            self.rise(f"#{gid}i{k}", ta - 0.25, 0.4, 30)
            self.cue(ta - 0.25, "pop")
            # "not any more": a gold ring closes round the icon, one thin slash crosses it, icon and label dim
            self.tw(f'tl.fromTo("#{gid}i{k} .ic-x circle",{{strokeDashoffset:1}},{{strokeDashoffset:0,duration:0.4,ease:"power2.inOut"}},{ta + 0.2:.3f});')
            self.tw(f'tl.fromTo("#{gid}i{k} .ic-x path",{{strokeDashoffset:1}},{{strokeDashoffset:0,duration:0.28,ease:"power3.in"}},{ta + 0.45:.3f});')
            self.tw(f'tl.to("#{gid}i{k} svg:first-child",{{opacity:0.28,filter:"grayscale(1)",duration:0.35}},{ta + 0.6:.3f});')
            self.tw(f'tl.to("#{gid}i{k} .ic-t",{{opacity:0.5,duration:0.35}},{ta + 0.6:.3f});')
            self.cue(ta + 0.45, "swish")

    def dossier(self, s, t0, t1):
        gid = self.nid("ds")
        inner = (f'<div class="halo"></div><div class="ds-card"><div class="ds-head">{esc(s.get("title", "industry file"))}</div>'
                 f'<div class="ds-row"><span>{esc(s.get("field", "name"))}</span><b>{esc(s.get("name", "Tony Bloom"))}</b></div>'
                 f'<div class="ds-row"><span>{esc(s.get("field2", "known as"))}</span><b class="ds-red"><i>{esc(s["answer"])}</i></b></div></div>')
        self.add(gid, t0, t1, inner, z=10, cls="page")
        self.tw(f'tl.fromTo("#{gid} .ds-card",{{opacity:0,rotation:-3,y:40}},{{opacity:1,rotation:-1.2,y:0,duration:0.55,ease:"power3.out"}},{t0:.3f});')
        self.cue(t0, "paper")
        self.drift(f"#{gid} .ds-card", t0, t1, 1.0, 1.04, 0, 0)

    def stat(self, s, t0, t1):
        gid = self.nid("sa")
        trophy = ('<svg viewBox="0 0 120 120" width="150" height="150"><path d="M36 18h48v26a24 24 0 0 1-48 0zM36 26H18v8a18 18 0 0 0 18 18'
                  'M84 26h18v8a18 18 0 0 1-18 18M60 68v18M42 102h36M48 86h24v16H48z"/></svg>')
        self.add(gid, t0, t1, f'<div class="halo"></div><div class="sa-card">{trophy}<div class="sa-rank num">{esc(s["rank"])}</div>'
                              f'<div class="sa-t">{esc(s["t"])}</div><div class="sa-sub">{esc(s.get("sub", ""))}</div></div>', z=10, cls="page")
        self.popin(f"#{gid} .sa-card", t0, 0.5, 0.85)
        self.tw(f'tl.fromTo("#{gid} svg path",{{strokeDashoffset:700}},{{strokeDashoffset:0,duration:0.9,ease:"power2.inOut"}},{t0 + 0.1:.3f});')
        self.cue(t0, "hit")

    def list(self, s, t0, t1):
        gid = self.nid("ls")
        img = self._cutimg(s["src"]) if s.get("src") else ""
        rows = "".join(f'<div class="ls-row" id="{gid}r{k}"><span class="ls-n num">{k + 1}</span><span class="ls-t">{_mark(it["t"], self.p["gold"])}</span></div>'
                       for k, it in enumerate(s["items"]))
        self.add(gid, t0, t1, f'<div class="halo"></div><div class="co-wrap" style="right:80px">{img}</div><div class="ls">{rows}</div>', z=10, cls="page")
        self.slide(f"#{gid} .co-wrap", t0, 140, 0.55)
        self.drift(f"#{gid} .co", t0, t1, 1.0, 1.04, 0, -6)
        self.cue(t0, "whoosh")
        prev = None
        for k, it in enumerate(s["items"]):
            ta = self.t(it["a"], t0, 0.05) if it.get("a") else t0 + 0.4 + 0.7 * k
            self.slide(f"#{gid}r{k}", ta, -50, 0.4)
            self.cue(ta, "pop")
            if prev is not None:
                self.tw(f'tl.to("#{gid}r{prev}",{{opacity:0.4,duration:0.3}},{ta:.3f});')
            prev = k

    def triple(self, s, t0, t1):
        gid = self.nid("tr")
        srcs = s.get("srcs") or [s["src"]] * 3
        labs = s.get("labels", [""] * len(srcs))
        imgs = "".join(f'<div class="tr-cell" id="{gid}c{k}">{self._cutimg(src, "tr-img")}<div class="tr-l">{esc(lab)}</div></div>'
                       for k, (src, lab) in enumerate(zip(srcs, labs)))
        self.add(gid, t0, t1, f'<div class="halo"></div><div class="tr-row">{imgs}</div>', z=10, cls="page")
        for k in range(len(srcs)):
            self.rise(f"#{gid}c{k}", t0 + 0.25 * k, 0.45, 30)
            self.cue(t0 + 0.25 * k, "pop")
        if s.get("word"):
            ta = self.t(s["word_at"], t0, 0.05) if s.get("word_at") else t0 + 1.0
            self.word(gid + "w", s["word"], ta, "kw tr-word")

    def cards(self, s, t0, t1):
        gid = self.nid("cd")
        hands = []
        for k, h in enumerate(s["hands"]):
            cs = "".join(f'<div class="card" style="--r:{(j - (len(h["cards"]) - 1) / 2) * 7:.1f}deg;color:{CARD_SUIT[c[1]][1]}">'
                         f'<b>{c[0].replace("T", "10")}</b><i>{CARD_SUIT[c[1]][0]}</i></div>' for j, c in enumerate(h["cards"]))
            hands.append(f'<div class="hand" id="{gid}h{k}"><div class="fan">{cs}</div><div class="hand-t kw">{esc(h["t"])}</div></div>')
        mid = f'<div class="cd-mid">{self._cutimg(s["src"], "cd-img")}</div>' if s.get("src") else '<div class="cd-or">or</div>'
        self.add(gid, t0, t1, f'<div class="halo"></div><div class="cd-row">{hands[0]}{mid}{hands[1]}</div>', z=10, cls="page")
        for k, h in enumerate(s["hands"]):
            ta = self.t(h["a"], t0, 0.05) if h.get("a") else t0 + 0.1 + 0.55 * k
            m = len(h["cards"])
            for j in range(m):
                r = (j - (m - 1) / 2) * 7
                self.tw(f'tl.fromTo("#{gid}h{k} .card:nth-child({j + 1})",{{opacity:0,y:80,rotation:0}},'
                        f'{{opacity:1,y:0,rotation:{r:.1f},duration:0.4,ease:"back.out(1.5)"}},{ta + 0.07 * j:.3f});')
            self.rise(f"#{gid}h{k} .hand-t", ta + 0.25, 0.35, 12)
            self.cue(ta, "whoosh")
        if s.get("src"):
            tm = self.t(s["src_at"], t0, 0.05) if s.get("src_at") else t0 + 0.8
            self.rise(f"#{gid} .cd-mid", tm, 0.5, 40)
        if s.get("word"):
            ta = self.t(s["word_at"], t0, 0.05) if s.get("word_at") else t0 + 1.2
            self.word(gid + "w", s["word"], ta, "kw cd-word")

    def flip(self, s, t0, t1):
        """One year (or word) turning into the next, split-flap style."""
        gid = self.nid("fl")
        tt = self.t(s["to_at"], t0, 0.05) if s.get("to_at") else t0 + 0.45
        self.add(gid, t0, t1, f'<div class="halo"></div><div class="fl"><div class="fl-a num">{esc(s["from"])}</div>'
                              f'<div class="fl-b num">{esc(s["to"])}</div></div>', z=10, cls="page")
        self.popin(f"#{gid} .fl-a", t0, 0.35, 0.85)
        self.tw(f'tl.to("#{gid} .fl-a",{{rotationX:90,opacity:0,duration:0.22,ease:"power2.in"}},{tt - 0.22:.3f});')
        self.tw(f'tl.fromTo("#{gid} .fl-b",{{rotationX:-90,opacity:0}},{{rotationX:0,opacity:1,duration:0.3,ease:"back.out(1.6)"}},{tt:.3f});')
        self.cue(t0, "pop")
        self.cue(tt, "whoosh")
        if s.get("sub"):
            self.word(gid + "w", s["sub"], tt + 0.15, "kw fl-sub")

    def blank(self, s, t0, t1):
        pass

    # ---- the reference's signature frames: big person + number, headlines, profiles, receipts, charts
    def hero(self, s, t0, t1):
        """A big cut-out of the person (gold rim) with a glowing number or title beside them."""
        gid = self.nid("hr")
        side = s.get("side", "right")
        g = self.p["gold"]
        img = self._cutimg(s["src"], "co hr-img")
        pos = f'{"right" if side == "right" else "left"}:{s.get("inset", 40)}px'
        tpos = ("left:130px;text-align:left;align-items:flex-start" if side == "right"
                else "right:130px;text-align:right;align-items:flex-end")
        pre, suf = s.get("prefix", ""), s.get("suffix", "")
        parts = []
        if s.get("label"):
            parts.append(f'<div class="hr-lab">{_mark(s["label"], g)}</div>')
        if "value" in s:
            parts.append(f'<div class="hr-v num">{esc(pre)}0{esc(suf)}</div>')
        elif s.get("big"):
            parts.append(f'<div class="hr-v num">{esc(s["big"])}</div>')
        if s.get("title"):
            parts.append(f'<div class="hr-t">{_mark(s["title"], g)}</div>')
        if s.get("sub"):
            parts.append(f'<div class="hr-sub">{_mark(s["sub"], g)}</div>')
        self.add(gid, t0, t1, f'<div class="halo"></div><div class="co-wrap hr-person" style="{pos}">{img}</div>'
                              f'<div class="hr-txt" style="{tpos}">{"".join(parts)}</div>', z=10, cls="page")
        self.tw(f'tl.fromTo("#{gid} .hr-person",{{opacity:0,x:{90 if side == "right" else -90}}},{{opacity:1,x:0,duration:0.6,ease:"power3.out"}},{t0:.3f});')
        self.drift(f"#{gid} .hr-img", t0, t1, 1.0, 1.05, 0, -6)
        self.cue(t0, "whoosh")
        tt = self.t(s["text_at"], t0, 0.05) if s.get("text_at") else t0 + 0.3
        k = 0
        for cls in ("hr-lab", "hr-v", "hr-t", "hr-sub"):
            if f'class="{cls}' in "".join(parts):
                self.rise(f"#{gid} .{cls}", tt + 0.12 * k, 0.45, 26)
                k += 1
        if "value" in s:
            tl_ = self.t(s["land"], t0, 0.0) if s.get("land") else tt + 1.0
            self.counter(f"#{gid} .hr-v", tt, max(0.4, tl_ - tt), 0, int(s["value"]), pre, suf, ease="power3.in")
            self.tw(f'tl.fromTo("#{gid} .hr-v",{{scale:1.1}},{{scale:1,duration:0.5,ease:"back.out(2)"}},{tl_:.3f});')
            self.cue(tl_, "hit")
        else:
            self.cue(tt, "pop")

    def headline(self, s, t0, t1):
        """A news headline as the outlet ran it: masthead, gold rule, byline/date, headline with a marker sweep."""
        gid = self.nid("hl")
        side = s.get("side", "left")                      # where the person stands; the headline takes the other side
        if s.get("logo"):
            mast = f'<img class="hl-logo" src="{self.cut(s["logo"])}"/>'
        else:
            mast = f'<div class="hl-name">{esc(s["outlet"])}</div>'
        paper = s.get("paper", False)
        box = '<i class="hl-box"></i>' if paper else ""
        head = re.sub(r"\*(.+?)\*", lambda m: f'<span class="hl-mark">{m.group(1)}{box}</span>', esc(s["headline"]))
        meta = " · ".join(esc(x) for x in (s.get("byline"), s.get("date")) if x)
        person = ""
        if s.get("src"):
            pos = f'{side}:{s.get("inset", 0)}px'
            person = f'<div class="co-wrap hl-person" style="{pos}">{self._cutimg(s["src"], "co hl-img")}</div>'
        cpos = "right:110px" if (s.get("src") and side == "left") else ("left:110px" if s.get("src") else "left:50%;margin-left:-640px")
        card = (f'<div class="hl" style="{cpos}"><div class="hl-mast">{mast}</div><div class="hl-rule"></div>'
                f'<div class="hl-meta">{meta}</div><div class="hl-h">{head}</div></div>')
        self.add(gid, t0, t1, f'<div class="halo"></div>{person}{card}', z=10, cls="page hl-paper" if paper else "page")
        if paper:
            self.tw(f'tl.fromTo("#{gid} .hl",{{rotationY:-28,x:160,opacity:0}},{{rotationY:0,x:0,opacity:1,duration:0.55,ease:"expo.out",'
                    f'immediateRender:false}},{t0:.3f});')
        if person:
            self.tw(f'tl.fromTo("#{gid} .hl-person",{{opacity:0,x:{-90 if side == "left" else 90}}},{{opacity:1,x:0,duration:0.6,ease:"power3.out"}},{t0:.3f});')
            self.drift(f"#{gid} .hl-img", t0, t1, 1.0, 1.04, 0, -6)
        self.rise(f"#{gid} .hl-mast", t0 + 0.1, 0.45, 20)
        self.tw(f'tl.fromTo("#{gid} .hl-rule",{{scaleX:0}},{{scaleX:1,duration:0.5,ease:"power2.out"}},{t0 + 0.25:.3f});')
        self.rise(f"#{gid} .hl-meta", t0 + 0.35, 0.4, 12)
        self.rise(f"#{gid} .hl-h", t0 + 0.45, 0.5, 24)
        self.cue(t0, "paper")
        if "hl-mark" in head and paper:
            th = self.t(s["mark_at"], t0, 0.05) if s.get("mark_at") else t0 + 1.0
            self.tw(f'tl.fromTo("#{gid} .hl-box",{{clipPath:"inset(0% 100% 0% 0%)"}},{{clipPath:"inset(0% 0% 0% 0%)",duration:0.45,'
                    f'ease:"power2.inOut"}},{th:.3f});')
            self.cue(th, "ding")
        elif "hl-mark" in head:
            th = self.t(s["mark_at"], t0, 0.05) if s.get("mark_at") else t0 + 1.0
            self.tw(f'tl.fromTo("#{gid} .hl-mark",{{backgroundSize:"0% 100%",color:"{self.p["cream"]}"}},'
                    f'{{backgroundSize:"100% 100%",color:"{self.p["ink"]}",duration:0.45,ease:"power2.inOut"}},{th:.3f});')
            self.cue(th, "ding")
        self.drift(f"#{gid} .hl", t0, t1, 1.0, 1.025, 0, 0)

    def profile(self, s, t0, t1):
        """A rich-list style profile card: photo, name, facts; one fact gets the marker."""
        gid = self.nid("pf")
        rows = []
        for k, r in enumerate(s["rows"]):
            v = re.sub(r"\*(.+?)\*", lambda m: f'<span class="pf-mark">{m.group(1)}</span>', esc(r["v"]))
            rows.append(f'<div class="pf-row" id="{gid}r{k}"><span class="pf-k">{esc(r["k"])}</span><span class="pf-v">{v}</span></div>')
        photo = f'<div class="pf-ph"><img src="{self.cut(s["photo"])}" style="object-position:{s.get("photo_pos", "50% 30%")}"/></div>' if s.get("photo") else ""
        inner = (f'<div class="halo"></div><div class="pf"><div class="pf-body"><div class="pf-lab"><i></i>{esc(s.get("label", "Profile"))}</div>'
                 f'<div class="pf-name">{esc(s["name"])}</div>{"".join(rows)}'
                 f'<div class="pf-src">{esc(s.get("source", ""))}</div></div>{photo}</div>')
        self.add(gid, t0, t1, inner, z=10, cls="page")
        self.tw(f'tl.fromTo("#{gid} .pf",{{opacity:0,y:50,scale:0.96}},{{opacity:1,y:0,scale:1,duration:0.55,ease:"power3.out"}},{t0:.3f});')
        self.cue(t0, "paper")
        for k, r in enumerate(s["rows"]):
            ta = self.t(r["a"], t0, 0.05) if r.get("a") else t0 + 0.35 + 0.18 * k
            self.slide(f"#{gid}r{k}", ta, -30, 0.4)
            if "pf-mark" in rows[k]:
                tm = self.t(r["mark_at"], t0, 0.05) if r.get("mark_at") else ta + 0.4
                self.tw(f'tl.fromTo("#{gid}r{k} .pf-mark",{{backgroundSize:"0% 100%",color:"{self.p["ink"]}"}},'
                        f'{{backgroundSize:"100% 100%",color:"#FFF8EA",duration:0.45,ease:"power2.inOut"}},{tm:.3f});')
                self.cue(tm, "ding")
        self.drift(f"#{gid} .pf", t0, t1, 1.0, 1.03, 0, 0)

    def table(self, s, t0, t1):
        """A record table (transfer history, tournament results) with the key row boxed in glowing gold."""
        gid = self.nid("tb")
        cols = s["cols"]
        widths = " ".join(c.get("w", "1fr") for c in cols)
        head = "".join(f'<span style="text-align:{c.get("align", "left")}">{esc(c["t"])}</span>' for c in cols)
        rows = []
        for k, r in enumerate(s["rows"]):
            cells = "".join(f'<span class="{"num " if cols[j].get("num") else ""}{r.get("tone", "") if j == len(cols) - 1 else ""}" '
                            f'style="text-align:{cols[j].get("align", "left")}">{_mark(str(c), self.p["gold"])}</span>'
                            for j, c in enumerate(r["c"]))
            rows.append(f'<div class="tb-row{" tb-tot" if r.get("total") else ""}" id="{gid}r{k}" style="grid-template-columns:{widths}">{cells}'
                        f'<div class="tb-box"></div></div>')
        inner = (f'<div class="halo"></div><div class="tb"><div class="tb-title">{esc(s.get("title", ""))}</div>'
                 f'<div class="tb-head" style="grid-template-columns:{widths}">{head}</div>{"".join(rows)}'
                 f'<div class="tb-src">{esc(s.get("source", ""))}</div></div>')
        self.add(gid, t0, t1, inner, z=10, cls="page")
        self.rise(f"#{gid} .tb", t0, 0.5, 30)
        self.cue(t0, "whoosh")
        for k, r in enumerate(s["rows"]):
            ta = self.t(r["a"], t0, 0.05) if r.get("a") else t0 + 0.3 + 0.12 * k
            self.slide(f"#{gid}r{k}", ta, -30, 0.35)
            if r.get("a"):
                self.cue(ta, "pop")
            if r.get("hl_at") or r.get("hl"):
                th = self.t(r["hl_at"], t0, 0.05) if r.get("hl_at") else ta + 0.5
                self.tw(f'tl.fromTo("#{gid}r{k} .tb-box",{{opacity:0,scale:1.08}},{{opacity:1,scale:1,duration:0.35,ease:"power3.out"}},{th:.3f});')
                others = ",".join(f"#{gid}r{j}" for j in range(len(s["rows"])) if j != k)
                if others:
                    self.tw(f'tl.to("{others}",{{opacity:0.38,duration:0.35}},{th:.3f});')
                self.cue(th, "hit" if r.get("total") else "pop")
                if r.get("count"):
                    c = r["count"]
                    sel = f"#{gid}r{k} span:nth-child({len(cols)})"
                    self.counter(sel, th - 0.3, 0.9, 0, int(c["value"]), c.get("prefix", ""), c.get("suffix", ""))
        self.drift(f"#{gid} .tb", t0, t1, 1.0, 1.025, 0, 0)

    def chart(self, s, t0, t1):
        """League position season by season; the line climbs through the divisions."""
        gid = self.nid("ch")
        X0, X1, Y0, Y1 = 450, 1770, 190, 900
        pts, labs = s["pos"], s["seasons"]
        lo = max(b["to"] for b in s["bands"])
        n = len(pts)
        X = lambda i: X0 + (X1 - X0) * i / (n - 1)
        Y = lambda v: Y0 + (Y1 - Y0) * (v - 1) / (lo - 1)
        bands = ""
        for b in s["bands"]:
            ya, yb = Y(b["from"]) - 14, Y(b["to"]) + 14
            bands += (f'<line class="ch-sep" x1="{X0 - 40}" x2="{X1 + 30}" y1="{yb:.1f}" y2="{yb:.1f}"/>'
                      f'<text class="ch-band" x="{X0 - 70}" y="{(ya + yb) / 2 + 12:.1f}" text-anchor="end">{esc(b["t"])}</text>')
        xs = "".join(f'<text class="ch-x" x="{X(i):.1f}" y="{Y1 + 70}" text-anchor="middle">{esc(l)}</text>' for i, l in enumerate(labs))
        d = "M" + " L".join(f"{X(i):.1f} {Y(v):.1f}" for i, v in enumerate(pts))
        dots = "".join(f'<circle class="ch-dot" cx="{X(i):.1f}" cy="{Y(v):.1f}" r="9"/>' for i, v in enumerate(pts))
        end = f'<circle class="ch-end" cx="{X(n - 1):.1f}" cy="{Y(pts[-1]):.1f}" r="20"/>'
        svg = (f'<svg class="ch-svg" viewBox="0 0 1920 1080" width="1920" height="1080">{bands}{xs}'
               f'<path class="ch-line" d="{d}" pathLength="1000"/>{dots}{end}</svg>')
        title = f'<div class="ch-title">{_mark(s.get("title", ""), self.p["gold"])}</div>' if s.get("title") else ""
        self.add(gid, t0, t1, f'<div class="halo"></div>{svg}{title}', z=10, cls="page")
        self.tw(f'tl.fromTo("#{gid} .ch-sep,#{gid} .ch-band,#{gid} .ch-x",{{opacity:0}},{{opacity:1,duration:0.4,stagger:0.02}},{t0:.3f});')
        td = self.t(s["draw_at"], t0, 0.05) if s.get("draw_at") else t0 + 0.4
        dur = max(1.0, min(float(s.get("draw", 2.6)), t1 - td - 0.4))
        self.tw(f'tl.fromTo("#{gid} .ch-line",{{strokeDashoffset:1000}},{{strokeDashoffset:0,duration:{dur:.2f},ease:"none"}},{td:.3f});')
        self.tw(f'tl.fromTo("#{gid} .ch-dot",{{opacity:0,scale:0}},{{opacity:1,scale:1,duration:0.2,stagger:{dur / n:.3f},transformOrigin:"50% 50%"}},{td:.3f});')
        self.tw(f'tl.fromTo("#{gid} .ch-end",{{opacity:0,scale:0.2}},{{opacity:1,scale:1,duration:0.4,ease:"back.out(2)",transformOrigin:"50% 50%"}},{td + dur:.3f});')
        if title:
            self.rise(f"#{gid} .ch-title", t0 + 0.1, 0.45, 20)
        self.cue(td, "whoosh")
        self.cue(td + dur, "hit")

    # ---- like & subscribe, in channel style
    def subscribe(self, t0, t1):
        gid = self.nid("cta")
        inner = (f'<div class="cta"><div class="cta-btn cta-like">👍 like</div><div class="cta-btn cta-sub">subscribe</div></div>')
        self.add(gid, t0, t1, inner, z=40)
        self.rise(f"#{gid} .cta-like", t0, 0.45, 20)
        self.rise(f"#{gid} .cta-sub", t0, 0.45, 20, 0.15)
        self.tw(f'tl.to("#{gid} .cta-sub",{{backgroundColor:"{self.p["gold"]}",color:"{self.p["ink"]}",duration:0.3}},{t0 + 1.4:.3f});')
        self.cue(t0, "pop")
        self.cue(t0 + 1.4, "pop")

    def css(self) -> str:
        p = self.p
        faces = "".join(f'@font-face{{font-family:"{fam}";src:url(assets/fonts/{n});font-weight:{w};}}' for n, (fam, w) in FONTS.items())
        glow = "0 0 18px rgba(217,168,69,.55),0 0 46px rgba(217,168,69,.28),0 4px 24px rgba(0,0,0,.6)"
        return Pages2.css2(p, glow) + faces + f"""
*{{margin:0;padding:0;box-sizing:border-box}}
body{{background:#000;width:1920px;height:1080px;overflow:hidden;font-family:Sora,sans-serif;color:{p['cream']}}}
#root{{position:relative;width:1920px;height:1080px;overflow:hidden}}
#base{{position:absolute;inset:0;width:1920px;height:1080px;object-fit:cover;z-index:1}}
.gfx,.page{{position:absolute;inset:0}}
#root{{transform-origin:50% 50%}}
.dust{{position:absolute;inset:0;pointer-events:none}}
.dust i{{position:absolute;border-radius:50%;background:#FFE9B8}}
.leak{{position:absolute;inset:-10%;background:radial-gradient(ellipse at 20% 40%,rgba(255,170,70,.75),rgba(255,120,40,.35) 30%,transparent 60%),
  radial-gradient(ellipse at 80% 70%,rgba(255,214,140,.5),transparent 50%);mix-blend-mode:screen}}
.gx{{position:absolute;inset:0;mix-blend-mode:screen}}
.gx i{{position:absolute;left:0;right:0;transform:translateX(var(--x));background:linear-gradient(90deg,rgba(255,0,80,.5),rgba(0,220,255,.45),rgba(217,168,69,.5))}}
.num{{font-family:Sora;font-weight:800;letter-spacing:-0.03em;font-variant-numeric:tabular-nums}}
.halo{{position:absolute;left:50%;top:46%;width:1500px;height:1100px;margin:-550px 0 0 -750px;border-radius:50%;
  background:radial-gradient(ellipse at center,rgba(217,168,69,.10) 0%,rgba(217,168,69,.04) 38%,rgba(0,0,0,0) 68%)}}
.scrim{{position:absolute;inset:0;background:radial-gradient(ellipse at center,rgba(8,6,4,.6) 0%,rgba(8,6,4,.38) 60%,rgba(8,6,4,.25) 100%)}}
.kw{{font-family:Sora;font-weight:800;font-size:112px;line-height:1.02;letter-spacing:-0.035em;color:{p['cream']};text-shadow:{glow}}}
.kw-wrap{{position:absolute;left:0;right:0;text-align:center}}
.kw span{{color:{p['gold']}}}
.big-wrap{{position:absolute;inset:0;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center}}
.big{{font-size:230px;line-height:1;color:{p['gold']};text-shadow:0 0 40px rgba(217,168,69,.45),0 0 90px rgba(217,168,69,.18),0 8px 40px rgba(0,0,0,.6)}}
.big-sub{{font-weight:600;font-size:40px;letter-spacing:.02em;margin-top:24px;color:{p['cream']};opacity:.92}}
.tag{{position:absolute;left:110px;top:120px;padding:18px 34px 22px 32px;border-radius:12px;background:linear-gradient(90deg,rgba(13,11,9,.78),rgba(13,11,9,.5) 70%,rgba(13,11,9,0))}}
.tag-bar{{position:absolute;left:0;top:18px;bottom:18px;width:6px;border-radius:3px;background:{p['gold']};box-shadow:0 0 16px rgba(217,168,69,.7);transform-origin:top}}
.tag-t{{font-weight:800;font-size:62px;letter-spacing:-0.02em;text-shadow:0 3px 24px rgba(0,0,0,.6)}}
.tag-sub{{font-weight:600;font-size:34px;color:{p['gold']};margin-top:6px}}
.bx-vid,.tv-vid{{position:absolute;object-fit:cover;z-index:22}}
.bx-vid{{border-radius:16px;box-shadow:0 30px 90px rgba(0,0,0,.7),0 0 60px rgba(217,168,69,.16)}}
.bx-ph{{position:absolute;overflow:hidden;border-radius:16px;box-shadow:0 30px 90px rgba(0,0,0,.7),0 0 60px rgba(217,168,69,.16)}}
.bx-ph img{{width:100%;height:100%;object-fit:cover}}
.bx-svg{{position:absolute;overflow:visible}}
.bx-svg rect{{fill:none;stroke:{p['gold_hi']};stroke-width:3;filter:drop-shadow(0 0 8px rgba(217,168,69,.9)) drop-shadow(0 0 22px rgba(217,168,69,.45))}}
.bx-tag{{position:absolute;display:flex;align-items:center;gap:12px;font-weight:600;font-size:24px;letter-spacing:.04em;color:rgba(243,234,215,.86)}}
.bx-tag i{{width:10px;height:10px;border-radius:50%;background:{p['gold']};box-shadow:0 0 12px {p['gold']}}}
.side{{position:absolute;top:50%;transform:translateY(-50%);font-size:92px;max-width:520px}}
.co-wrap{{position:absolute;bottom:0;width:960px;height:1000px;display:flex;align-items:flex-end;justify-content:center}}
.co{{max-width:960px;max-height:1000px;object-fit:contain;transform-origin:50% 100%;filter:drop-shadow(0 0 1.5px rgba(242,203,114,.95)) drop-shadow(0 0 12px rgba(217,168,69,.7)) drop-shadow(0 0 40px rgba(217,168,69,.32)) drop-shadow(0 30px 40px rgba(0,0,0,.65))}}
.sticker{{filter:drop-shadow(3px 0 0 #F3EAD7) drop-shadow(-3px 0 0 #F3EAD7) drop-shadow(0 3px 0 #F3EAD7) drop-shadow(0 -3px 0 #F3EAD7) drop-shadow(0 24px 40px rgba(0,0,0,.75))}}
.ring{{position:absolute;left:50%;top:44%;width:720px;height:720px;margin:-360px 0 0 -360px;border-radius:50%;border:3px solid {p['gold_hi']};
  box-shadow:0 0 30px rgba(217,168,69,.6),inset 0 0 30px rgba(217,168,69,.35)}}
.back{{position:absolute;top:50%;transform:translateY(-50%);font-size:300px;line-height:1;color:transparent;-webkit-text-stroke:3px rgba(217,168,69,.85);
  text-shadow:0 0 40px rgba(217,168,69,.25)}}
.co-word{{position:absolute;top:44%;max-width:820px}}
.sp-world{{position:absolute;left:0;top:0;width:0;height:0;transform-origin:0 0}}
.sp-img{{position:absolute;max-width:none;filter:saturate(.82) contrast(1.08) brightness(.8)}}
.sp-grade{{position:absolute;inset:0;background:radial-gradient(ellipse at 50% 50%,rgba(0,0,0,0) 42%,rgba(8,6,4,.78) 100%),
  linear-gradient(180deg,rgba(217,168,69,.06),rgba(0,0,0,0) 40%,rgba(0,0,0,.25))}}
.sp-pin{{position:absolute;left:0;top:0;width:0;height:0}}
.sp-label{{left:52px;top:-122px;white-space:nowrap}}
.sp-pin .mp-ring{{opacity:0}}
.sp-geo{{position:absolute;left:0;top:0;overflow:visible}}
.sp-out{{fill:rgba(217,168,69,.14);stroke:{p['gold_hi']};stroke-dasharray:1;stroke-dashoffset:1;stroke-linejoin:round}}
.sp-route{{fill:none;stroke:{p['cream']};stroke-dasharray:1;stroke-dashoffset:1;stroke-linecap:round}}
.sp-credit{{position:absolute;left:64px;bottom:40px;font-weight:600;font-size:20px;letter-spacing:.02em;color:rgba(243,234,215,.55)}}
.mp-svg{{position:absolute;inset:0}}
.mp-zoom{{position:absolute;inset:0}}
.mp-f{{fill:#1A1612;stroke:{p['gold_hi']};stroke-width:2.2;stroke-dasharray:9000;filter:drop-shadow(0 0 10px rgba(217,168,69,.8))}}
.mp-o{{fill:#120F0C;stroke:rgba(243,234,215,.18);stroke-width:1.2}}
.mp-dot{{fill:{p['gold_hi']};filter:drop-shadow(0 0 10px {p['gold']})}}
.mp-ring{{fill:none;stroke:{p['gold_hi']};stroke-width:3}}
.mp-label{{position:absolute;font-size:84px}}
.pr-row{{position:absolute;inset:0;display:flex;align-items:flex-end;justify-content:center;gap:40px}}
.pr-col{{position:relative;width:700px;height:1000px;display:flex;flex-direction:column;align-items:center;justify-content:flex-end}}
.pr-img{{max-width:760px;max-height:690px;object-fit:contain;filter:drop-shadow(0 0 1.5px rgba(242,203,114,.95)) drop-shadow(0 0 12px rgba(217,168,69,.7)) drop-shadow(0 0 40px rgba(217,168,69,.32)) drop-shadow(0 30px 40px rgba(0,0,0,.65))}}
.pr-v{{position:absolute;top:112px;font-size:150px;color:{p['gold']};text-shadow:0 0 40px rgba(217,168,69,.5),0 6px 30px rgba(0,0,0,.7)}}
.pr-l{{position:absolute;top:62px;font-weight:600;font-size:36px}}
.pr-arrow{{align-self:center;margin-bottom:380px}}
.pr-arrow path{{fill:none;stroke:{p['gold_hi']};stroke-width:6;stroke-linecap:round;stroke-linejoin:round;stroke-dasharray:400;filter:drop-shadow(0 0 8px {p['gold']})}}
.lg-card{{position:absolute;left:50%;top:50%;width:1300px;margin-left:-650px;transform:translateY(-50%);padding:56px 70px;border-radius:22px;
  background:linear-gradient(180deg,rgba(243,234,215,.06),rgba(243,234,215,.02));border:1px solid rgba(217,168,69,.45);box-shadow:0 0 50px rgba(217,168,69,.14),0 40px 90px rgba(0,0,0,.6)}}
.lg-head{{font-weight:600;font-size:28px;letter-spacing:.24em;text-transform:uppercase;color:{p['gold']};margin-bottom:34px}}
.lg-row{{display:flex;align-items:baseline;gap:30px;padding:16px 0}}
.lg-t{{font-weight:700;font-size:56px;flex:0 0 300px}}
.lg-y{{font-weight:600;font-size:36px;color:{p['muted']};flex:1}}
.lg-v{{font-size:84px;color:{p['cream']}}}
.lg-rule{{height:2px;background:rgba(217,168,69,.7);margin:16px 0 6px;transform-origin:left}}
.lg-big{{font-size:112px;color:{p['green']}}}
.st-wrap{{position:absolute;left:50%;top:50%;transform:translate(-50%,-50%);text-align:center}}
.st-w{{font-size:190px}}
.st-line{{position:absolute;left:50%;top:50%;margin:-30px 0 0 -380px;overflow:visible}}
.st-line path{{fill:none;stroke:{p['red']};stroke-width:16;stroke-linecap:round;stroke-dasharray:900;filter:drop-shadow(0 0 10px rgba(224,83,61,.7))}}
.yr-wrap{{position:absolute;left:220px;right:220px;top:50%;transform:translateY(-50%)}}
.yr-label{{text-align:center;margin-bottom:90px;font-size:150px}}
.yr-track{{position:relative;height:14px;border-radius:7px;background:rgba(243,234,215,.12)}}
.yr-fill{{position:absolute;inset:0;border-radius:7px;background:linear-gradient(90deg,{p['gold']},{p['gold_hi']});box-shadow:0 0 22px rgba(217,168,69,.7);transform-origin:left}}
.yr-tick{{position:absolute;top:-10px;width:2px;height:34px;background:rgba(243,234,215,.5)}}
.yr-tick span{{position:absolute;top:50px;left:-40px;width:80px;text-align:center;font-weight:600;font-size:28px;color:{p['muted']}}}
.gd{{position:absolute;left:80px;right:80px;top:70px;bottom:70px;display:grid;grid-template-columns:repeat(8,1fr);align-items:center;justify-items:center;
  font-family:Sora;font-weight:600;font-size:52px;font-variant-numeric:tabular-nums;color:{p['muted']}}}
.gd-fade{{position:absolute;inset:0;background:radial-gradient(ellipse at center,rgba(13,11,9,0) 40%,rgba(13,11,9,.85) 100%)}}
.gd-word{{position:absolute;left:0;right:0;top:50%;transform:translateY(-50%);text-align:center;font-size:124px}}
.sg-line{{position:absolute;left:0;right:0;top:539px;height:2px;background:#fff;box-shadow:0 0 30px #fff}}
.sg-stage{{position:absolute;inset:0}}
.sg-badge{{position:absolute;left:50%;top:92px;width:740px;margin-left:-370px;transform-origin:50% 60%}}
.lg{{width:100%;height:auto;display:block;overflow:visible;filter:drop-shadow(0 0 46px rgba(217,168,69,.45)) drop-shadow(0 18px 40px rgba(0,0,0,.6))}}
.lg-line{{stroke-dasharray:1;stroke-dashoffset:1}}
.sg-mark{{position:absolute;left:0;right:0;top:812px;text-align:center;font-family:Sora;font-weight:800;font-size:92px;
  letter-spacing:0.16em;color:{p['gold']};text-shadow:0 0 34px rgba(217,168,69,.55),0 4px 0 rgba(0,0,0,.35);white-space:nowrap}}
.sg-mark span{{display:inline-block;background:linear-gradient(180deg,#FFE29A,#E0A532 55%,#B97E1C);-webkit-background-clip:text;color:transparent}}
.sg-rule{{position:absolute;left:50%;top:944px;width:520px;margin-left:-260px;height:3px;border-radius:2px;
  background:linear-gradient(90deg,transparent,{p['gold']},transparent);box-shadow:0 0 18px rgba(217,168,69,.8)}}
.sg-flash{{position:absolute;inset:0;background:radial-gradient(circle at 50% 45%,rgba(255,236,180,.9),rgba(217,168,69,.25) 45%,transparent 75%);opacity:0;pointer-events:none}}
.eo .sg-halo{{opacity:.6}}
.eo-box{{position:absolute;top:470px;width:700px;height:394px;border-radius:26px;border:2px solid rgba(217,168,69,.75);
  background:rgba(14,13,11,.7);box-shadow:0 0 30px rgba(217,168,69,.3),inset 0 0 40px rgba(217,168,69,.08)}}
.eo-box span{{position:absolute;left:28px;top:-58px;font-family:Sora;font-weight:700;font-size:34px;color:{p['gold']}}}
.eo-a{{left:150px}}.eo-b{{right:150px}}
.eo-sub{{position:absolute;left:50%;top:640px;width:170px;height:170px;margin-left:-85px;border-radius:50%;
  border:2px solid rgba(217,168,69,.75);box-shadow:0 0 30px rgba(217,168,69,.35)}}
.chp-bar{{position:absolute;top:-20%;bottom:-20%;left:-15%;width:130%;transform:skewX(-18deg)}}
.chp-gold{{background:linear-gradient(90deg,#B97E1C,{p['gold']} 40%,#FFE29A 50%,{p['gold']} 60%,#B97E1C)}}
.chp-ink{{left:-12%;width:112%;background:#0F0E0C;box-shadow:-30px 0 60px rgba(0,0,0,.6)}}
.chp-t{{position:absolute;left:160px;top:50%;transform:translateY(-50%);font-family:Sora}}
.chp-n{{font-weight:700;font-size:40px;color:{p['gold']};letter-spacing:.2em;margin-bottom:10px}}
.chp-title{{font-weight:800;font-size:110px;color:#F4EEDF;text-shadow:0 0 40px rgba(217,168,69,.45);max-width:1500px;line-height:1.02}}
.sg-halo{{background:radial-gradient(ellipse at center,rgba(217,168,69,.16) 0%,rgba(0,0,0,0) 60%)}}
.sl-img{{filter:brightness(0) drop-shadow(0 0 2px rgba(217,168,69,.95)) drop-shadow(0 0 18px rgba(217,168,69,.5))}}
.sl-q{{position:absolute;left:50%;top:22%;transform:translateX(-50%);font-family:Sora;font-weight:800;font-size:260px;color:{p['gold']};text-shadow:{glow}}}
.ic-row{{position:absolute;inset:0;display:flex;align-items:center;justify-content:center;gap:120px}}
.ic-tile{{position:relative;width:300px;display:flex;flex-direction:column;align-items:center;opacity:0}}
.ic-tile svg:first-child{{fill:none;stroke:{p['cream']};stroke-width:5;stroke-linecap:round;stroke-linejoin:round;filter:drop-shadow(0 0 10px rgba(217,168,69,.45))}}
.ic-x{{position:absolute;top:-10px}}
.ic-x circle,.ic-x path{{fill:none;stroke:{p['gold_hi']};stroke-width:5;stroke-linecap:round;stroke-dasharray:1;stroke-dashoffset:1;
  filter:drop-shadow(0 0 6px rgba(217,168,69,.75))}}
.ic-x path{{stroke:{p['cream']};stroke-width:6}}
.ic-t{{margin-top:34px;font-weight:700;font-size:40px}}
.ds-card{{position:absolute;left:50%;top:50%;width:1100px;margin:-260px 0 0 -550px;padding:56px 64px;background:#EFE5CF;color:{p['ink']};border-radius:6px;
  box-shadow:0 40px 90px rgba(0,0,0,.7)}}
.ds-head{{font-family:Slab;font-weight:800;font-size:40px;letter-spacing:.12em;text-transform:uppercase;border-bottom:3px solid {p['ink']};padding-bottom:20px;margin-bottom:34px}}
.ds-row{{display:flex;gap:40px;align-items:baseline;padding:14px 0;font-size:34px}}
.ds-row span{{flex:0 0 260px;font-weight:600;color:#6B5F4E;text-transform:uppercase;letter-spacing:.08em;font-size:28px}}
.ds-row b{{font-family:Slab;font-weight:800;font-size:58px}}
.ds-red{{position:relative}}
.ds-red i{{font-style:normal;color:transparent;background:{p['ink']};border-radius:4px;padding:0 10px}}
.sa-card{{position:absolute;left:50%;top:50%;width:760px;margin:-330px 0 0 -380px;height:660px;border-radius:24px;display:flex;flex-direction:column;align-items:center;justify-content:center;
  background:linear-gradient(180deg,rgba(243,234,215,.06),rgba(243,234,215,.015));border:1px solid rgba(217,168,69,.5);box-shadow:0 0 60px rgba(217,168,69,.18),0 40px 90px rgba(0,0,0,.6)}}
.sa-card svg path{{fill:none;stroke:{p['gold_hi']};stroke-width:4;stroke-linecap:round;stroke-linejoin:round;stroke-dasharray:700;filter:drop-shadow(0 0 8px {p['gold']})}}
.sa-rank{{font-size:200px;line-height:1;color:{p['gold']};text-shadow:0 0 40px rgba(217,168,69,.5)}}
.sa-t{{font-weight:800;font-size:64px;margin-top:10px}}
.sa-sub{{font-weight:600;font-size:30px;color:{p['muted']};margin-top:10px}}
.tv-set{{position:absolute;left:180px;top:150px;width:1080px;height:800px;border-radius:44px;background:linear-gradient(160deg,#2A2219,#120E0A 60%);
  border:6px solid #B98B3A;box-shadow:0 0 0 2px #3A2C18,0 40px 100px rgba(0,0,0,.8),0 0 50px rgba(217,168,69,.18)}}
.tv-ant{{position:absolute;left:50%;top:-4px;width:2px;height:2px}}
.tv-ant::before,.tv-ant::after{{content:"";position:absolute;bottom:0;width:6px;height:135px;background:linear-gradient(#E6BE6A,#8A6428);border-radius:3px;transform-origin:bottom}}
.tv-ant::before{{transform:rotate(-32deg)}}.tv-ant::after{{transform:rotate(32deg)}}
.tv-knobs{{position:absolute;right:34px;top:70px;width:90px;display:flex;flex-direction:column;align-items:center;gap:40px}}
.tv-knobs i{{width:70px;height:70px;border-radius:50%;background:radial-gradient(circle at 35% 30%,#F2CB72,#8A6428);box-shadow:0 4px 10px rgba(0,0,0,.6)}}
.tv-knobs b{{width:64px;height:220px;border-radius:10px;background:repeating-linear-gradient(0deg,#2B231A 0 6px,#18130E 6px 12px);border:2px solid #6A4E24}}
.tv-vid{{left:230px;top:200px;width:860px;height:645px;border-radius:40px;z-index:22}}
.tv-glass{{position:absolute;left:230px;top:200px;width:860px;height:645px;border-radius:40px;box-shadow:inset 0 0 80px rgba(0,0,0,.85);z-index:23}}
.tv-scan{{position:absolute;left:230px;top:200px;width:860px;height:645px;border-radius:40px;
  background:repeating-linear-gradient(0deg,rgba(0,0,0,.18) 0 2px,rgba(0,0,0,0) 2px 5px),radial-gradient(ellipse at 30% 20%,rgba(255,255,255,.10),rgba(255,255,255,0) 50%)}}
.tv-word{{position:absolute;left:1340px;top:50%;transform:translateY(-50%);font-size:110px;max-width:540px}}
.ls{{position:absolute;left:140px;top:50%;transform:translateY(-50%);display:flex;flex-direction:column;gap:40px}}
.ls-row{{display:flex;align-items:center;gap:34px;opacity:0}}
.ls-n{{width:96px;height:96px;border-radius:50%;display:flex;align-items:center;justify-content:center;font-size:52px;color:{p['ink']};background:{p['gold']};box-shadow:0 0 26px rgba(217,168,69,.7)}}
.ls-t{{font-weight:800;font-size:86px;letter-spacing:-0.03em;text-shadow:{glow}}}
.tr-row{{position:absolute;inset:0;display:flex;align-items:flex-end;justify-content:center;gap:10px}}
.tr-cell{{width:600px;height:860px;display:flex;align-items:flex-end;justify-content:center;position:relative}}
.tr-img{{max-width:600px;max-height:820px;object-fit:contain;filter:drop-shadow(0 0 1.5px rgba(242,203,114,.95)) drop-shadow(0 0 12px rgba(217,168,69,.7)) drop-shadow(0 0 40px rgba(217,168,69,.32)) drop-shadow(0 30px 40px rgba(0,0,0,.65))}}
.tr-l{{position:absolute;top:-20px;font-weight:700;font-size:44px;color:{p['gold']}}}
.tr-word{{position:absolute;left:0;right:0;top:120px;text-align:center}}
.cd-row{{position:absolute;inset:0;display:flex;align-items:center;justify-content:space-between;padding:0 120px}}
.hand{{width:560px;display:flex;flex-direction:column;align-items:center}}
.fan{{position:relative;height:340px;width:560px;display:flex;justify-content:center}}
.card{{width:190px;height:270px;margin:0 -46px;border-radius:16px;background:#F6F0E2;box-shadow:0 16px 40px rgba(0,0,0,.6);transform-origin:50% 120%;
  display:flex;flex-direction:column;align-items:center;justify-content:center;font-family:Slab;opacity:0}}
.card b{{font-size:96px;line-height:1;font-weight:800}}.card i{{font-style:normal;font-size:84px;line-height:1}}
.hand-t{{font-size:84px;margin-top:40px}}
.cd-mid{{width:640px;height:1000px;align-self:flex-end;display:flex;align-items:flex-end;justify-content:center}}
.cd-img{{max-width:640px;max-height:760px;object-fit:contain;filter:drop-shadow(0 0 1.5px rgba(242,203,114,.95)) drop-shadow(0 0 12px rgba(217,168,69,.7)) drop-shadow(0 0 40px rgba(217,168,69,.32)) drop-shadow(0 30px 40px rgba(0,0,0,.65))}}
.cd-or{{font-weight:800;font-size:80px;color:{p['muted']}}}
.cd-word{{position:absolute;left:0;right:0;top:90px;text-align:center}}
.fl{{position:absolute;inset:0;display:flex;align-items:center;justify-content:center;perspective:1400px}}
.fl-a,.fl-b{{position:absolute;font-size:300px;line-height:1;color:{p['gold']};text-shadow:0 0 50px rgba(217,168,69,.45),0 10px 40px rgba(0,0,0,.6)}}
.fl-sub{{position:absolute;left:0;right:0;top:730px;text-align:center;font-size:72px}}
.cta{{position:absolute;right:120px;bottom:120px;display:flex;gap:24px}}
.cta-btn{{padding:20px 40px;border-radius:999px;font-weight:700;font-size:38px;background:rgba(21,18,15,.85);color:{p['cream']};border:2px solid {p['gold']};box-shadow:0 0 24px rgba(217,168,69,.4)}}
.hr-person{{width:1000px;height:1060px}}
.hr-img{{max-width:1000px;max-height:1050px}}
.hr-txt{{position:absolute;top:0;bottom:0;width:860px;display:flex;flex-direction:column;justify-content:center}}
.hr-lab{{font-weight:700;font-size:46px;color:{p['gold']};letter-spacing:.01em;text-shadow:0 0 18px rgba(217,168,69,.5);margin-bottom:6px}}
.hr-v{{font-size:220px;line-height:.95;color:{p['gold']};text-shadow:0 0 40px rgba(217,168,69,.55),0 0 100px rgba(217,168,69,.2),0 8px 40px rgba(0,0,0,.6)}}
.hr-t{{font-weight:800;font-size:118px;line-height:1.0;letter-spacing:-0.035em;color:{p['cream']};text-shadow:{glow}}}
.hr-sub{{font-weight:600;font-size:40px;color:rgba(243,234,215,.86);margin-top:18px}}
.hl-person{{width:820px;height:1040px}}
.hl-img{{max-width:820px;max-height:980px}}
.hl{{position:absolute;top:50%;width:960px;transform:translateY(-50%)}}
.hl-mast{{height:96px;display:flex;align-items:flex-end}}
.hl-logo{{max-height:88px;max-width:520px;object-fit:contain;filter:drop-shadow(0 4px 20px rgba(0,0,0,.6))}}
.hl-name{{font-family:Slab;font-weight:800;font-size:96px;letter-spacing:-0.01em;color:#fff;line-height:1}}
.hl-rule{{height:4px;margin:26px 0 22px;background:linear-gradient(90deg,{p['gold_hi']},{p['gold']} 60%,rgba(217,168,69,0));box-shadow:0 0 18px rgba(217,168,69,.7);transform-origin:left}}
.hl-meta{{font-weight:600;font-size:26px;letter-spacing:.04em;color:rgba(243,234,215,.62);margin-bottom:26px}}
.hl-h{{font-weight:800;font-size:66px;line-height:1.16;letter-spacing:-0.02em;color:{p['cream']};text-shadow:0 4px 30px rgba(0,0,0,.7)}}
.hl-mark{{background-image:linear-gradient({p['gold']},{p['gold']});background-repeat:no-repeat;background-position:0 55%;background-size:0% 100%;
  padding:0 8px;margin:0 -2px;border-radius:6px;-webkit-box-decoration-break:clone;box-decoration-break:clone}}
.pf{{position:absolute;left:50%;top:50%;width:1460px;height:640px;margin:-320px 0 0 -730px;display:flex;border-radius:18px;overflow:hidden;background:#F6EFE0;
  box-shadow:0 0 0 2px rgba(242,203,114,.9),0 0 50px rgba(217,168,69,.45),0 40px 100px rgba(0,0,0,.7)}}
.pf-body{{flex:1;padding:54px 64px;color:{p['ink']};display:flex;flex-direction:column}}
.pf-lab{{display:flex;align-items:center;gap:12px;font-weight:700;font-size:24px;letter-spacing:.18em;text-transform:uppercase;color:#7A6A50}}
.pf-lab i{{width:12px;height:12px;border-radius:2px;background:{p['gold']}}}
.pf-name{{font-family:Slab;font-weight:800;font-size:92px;line-height:1.05;margin:18px 0 26px;letter-spacing:-0.01em}}
.pf-row{{display:flex;gap:30px;align-items:baseline;padding:11px 0;border-top:1px solid rgba(21,18,15,.12)}}
.pf-k{{flex:0 0 250px;font-weight:600;font-size:26px;color:#7A6A50}}
.pf-v{{font-weight:700;font-size:38px}}
.pf-mark{{background-image:linear-gradient(#B8862E,#B8862E);background-repeat:no-repeat;background-size:0% 100%;padding:0 10px;border-radius:6px}}
.pf-src{{margin-top:auto;font-weight:600;font-size:20px;color:#9A8A70}}
.pf-ph{{flex:0 0 520px;position:relative;overflow:hidden}}
.pf-ph img{{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}}
.tb{{position:absolute;left:50%;top:50%;width:1560px;margin-left:-780px;transform:translateY(-50%);padding:44px 56px 34px;border-radius:20px;
  background:linear-gradient(180deg,rgba(28,24,19,.92),rgba(18,15,12,.92));border:1px solid rgba(217,168,69,.35);box-shadow:0 40px 100px rgba(0,0,0,.65)}}
.tb-title{{font-weight:800;font-size:54px;margin-bottom:24px;letter-spacing:-0.01em}}
.tb-head{{display:grid;gap:24px;padding:0 24px 14px;font-weight:700;font-size:24px;letter-spacing:.14em;text-transform:uppercase;color:{p['muted']};
  border-bottom:1px solid rgba(243,234,215,.15)}}
.tb-row{{position:relative;display:grid;gap:24px;align-items:center;padding:24px 24px;font-weight:600;font-size:46px;border-bottom:1px solid rgba(243,234,215,.08)}}
.tb-row .num{{font-weight:800}}
.tb-row .green{{color:{p['green']};text-shadow:0 0 30px rgba(79,191,115,.55)}}
.tb-row .gold{{color:{p['gold']};text-shadow:0 0 30px rgba(217,168,69,.55)}}
.tb-tot{{font-size:58px}}
.tb-box{{position:absolute;inset:-4px -10px;border:4px solid {p['gold_hi']};border-radius:12px;opacity:0;
  box-shadow:0 0 22px rgba(217,168,69,.8),inset 0 0 18px rgba(217,168,69,.25);background:rgba(217,168,69,.06)}}
.tb-src{{margin-top:22px;font-weight:600;font-size:24px;color:{p['muted']}}}
.ch-svg{{position:absolute;inset:0}}
.ch-sep{{stroke:rgba(243,234,215,.22);stroke-width:2;stroke-dasharray:6 10}}
.ch-band{{font-family:Sora;font-weight:700;font-size:36px;fill:rgba(243,234,215,.8)}}
.ch-x{{font-family:Sora;font-weight:600;font-size:27px;fill:{p['muted']}}}
.ch-line{{fill:none;stroke:{p['gold_hi']};stroke-width:7;stroke-linecap:round;stroke-linejoin:round;stroke-dasharray:1000;filter:drop-shadow(0 0 10px rgba(217,168,69,.9))}}
.ch-dot{{fill:#15120F;stroke:{p['gold_hi']};stroke-width:4}}
.ch-end{{fill:{p['gold_hi']};filter:drop-shadow(0 0 16px {p['gold']})}}
.ch-title{{position:absolute;left:450px;top:60px;font-weight:800;font-size:64px;letter-spacing:-0.02em;text-shadow:{glow}}}
.ic-person{{right:60px}}
.sl-word{{position:absolute;left:150px;top:44%;max-width:820px}}
.ic-orbit{{display:block}}
.ic-orbit .ic-tile{{position:absolute;left:150px;width:900px;flex-direction:row;gap:44px}}
.ic-orbit .ic-tile:nth-child(1){{top:170px}}
.ic-orbit .ic-tile:nth-child(2){{top:430px}}
.ic-orbit .ic-tile:nth-child(3){{top:690px}}
.ic-orbit .ic-tile svg:first-child{{width:200px;height:200px;padding:36px;border-radius:50%;border:3px solid {p['gold_hi']};background:rgba(21,18,15,.85);
  box-shadow:0 0 30px rgba(217,168,69,.55),inset 0 0 24px rgba(217,168,69,.25)}}
.ic-orbit .ic-x{{left:-10px;top:-10px}}
.ic-orbit .ic-t{{margin-top:0;font-size:72px;font-weight:800;letter-spacing:-0.02em;text-shadow:{glow}}}
"""


TEXT_KINDS = ("glow", "big", "tag")


def build_overlay(P, edit, ch, words, shots, log=print):
    a, _, b = span(edit)
    end = b - a
    c = Telly(words, P / "build/hf", ch, a, P)
    c._end, c._end_of = end, {}
    for s in shots:
        if s.get("page"):
            if s["page"] not in PAGES:
                raise PipelineError(f"unknown page {s['page']}")
            c._end = s["t1"] - a                    # words placed on a page leave with it
            getattr(c, s["page"])(s, s["t0"] - a, s["t1"] - a)
    c._end = end
    for gid, t0, t1 in list(c.pages):
        c.motion(gid, t0, t1)
    for s in shots:
        if s.get("in") and s["t0"] - a > 0.1:
            c.transition(s["in"], s["t0"] - a)
    for x in edit.get("punch", []):
        c.punch(resolve(words, x["at"] if isinstance(x, dict) else x, 0.0, 0.02) - a, isinstance(x, dict) and x.get("big", False))
    if edit.get("dust", True):
        c.dust(end)
    for g in edit.get("text", []):
        if g["kind"] not in TEXT_KINDS:
            raise PipelineError(f"unknown text kind {g['kind']}")
        t0 = resolve(words, g["at"], 0.0, 0.05) - a
        t1 = (resolve(words, g["until"], t0 + a, 0.0) - a + 0.25) if "until" in g else t0 + g.get("dur", 2.5)
        nxt = [x["t0"] - a for x in shots if x["t0"] - a > t0 + 0.05]
        t1 = min(t1, end, nxt[0] if nxt else end)          # text leaves with the footage under it
        if t0 >= end or t1 <= max(t0, 0):
            continue
        getattr(c, g["kind"])(g, max(0.0, t0), t1)
    for x in edit.get("sfx", []):
        c.cue(resolve(words, x["at"], 0.0) - a, x["kind"])
    for x in edit.get("silence", []):                      # the music drops out for a beat (Athletic Interest's pause)
        t0 = resolve(words, x["at"], 0.0, 0.05) - a
        t1 = (resolve(words, x["until"], t0 + a, 0.0) - a) if "until" in x else t0 + x.get("dur", 2.0)
        c.silence.append((t0, t1))
    if ch.get("end_cta", True) and not edit.get("no_cta"):
        mention = [w for w in words.words if a <= w["s"] < b and "subscrib" in w["w"].lower()]
        if mention:
            ts = float(mention[-1]["s"]) - 1.2 - a
            c.subscribe(ts, min(end, ts + 5.0))
    # the renderer shows the base video 1-2 frames ahead of the overlay (measured at every cut in test renders,
    # 2026-12-09): start it that much later so cuts land with the pages
    lag = ch.get("base_lag_frames", 1) / ch["fps"]
    c.els.insert(0, f'<video id="base" class="clip" src="assets/base.mp4" muted data-start="{lag:.4f}" data-duration="{end - lag:.3f}"></video>')
    fonts = {n: FONT_SRC[n] for n in FONTS}
    path = c.write(c.css(), end, fonts=fonts)
    log(f"overlay: {sum(1 for s in shots if s.get('page'))} pages, {len(edit.get('text', []))} text, {len(c.sfx)} sfx, {len(c.js)} tweens")
    return path, c.dips, c.sfx, c.idents, c.silence


# ---------------------------------------------------------------- audio
def _ident_file(kind: str) -> Path:
    f = HERE / "media" / f"ident_{kind}.wav"
    if not f.exists():
        raise PipelineError(f"{f} missing: run python -m channels.football_telly.ident")
    return f


def build_audio(P, ep, edit, ch, dips, sfx, log=print, idents=(), silence=()) -> Path:
    a, b, bt = span(edit)
    end = bt - a
    au = ch["audio"]
    parts = P / "build/audio_parts"
    parts.mkdir(parents=True, exist_ok=True)
    vo = P / ep["voice"][0]["file"]
    voice = parts / "voice.wav"
    ffmpeg(["-i", vo, "-ac", "2", "-ar", "48000", "-af", f"loudnorm=I={au['voice_lufs']}:TP=-1.5:LRA=11", parts / "voice_full.wav"])
    ffmpeg(["-ss", f"{a:.3f}", "-t", f"{min(end, b - a + 0.2):.3f}", "-i", parts / "voice_full.wav", "-af", "apad", "-t", f"{end:.3f}", voice])
    out = P / "build/hf/assets/audio.wav"
    mj = P / "music.json"
    tracks = [t for t in json.loads(mj.read_text())["tracks"] if t["end"] > a and t["start"] < bt] if mj.exists() else []
    args, f, labs = [], [], []
    for i, t in enumerate(tracks):
        st, en = max(t["start"], a) - a, min(t["end"], bt) - a
        d = en - st
        off = float(t.get("offset", 0)) + (max(a, t["start"]) - t["start"])
        ms = int(st * 1000)
        args += ["-i", P / t["file"]]
        fi = float(t.get("fade_in", 0.8 if i == 0 else 2.5))
        fo = float(t.get("fade_out", 2.5))
        f.append(f"[{i}]atrim={off:.3f}:{off + d + fo:.3f},asetpts=PTS-STARTPTS,aresample=48000,aformat=channel_layouts=stereo,"
                 f"volume={t.get('gain_db', 0)}dB,loudnorm=I={au['music_lufs']}:TP=-6,afade=t=in:d={fi},afade=t=out:st={max(0, d):.3f}:d={fo},"
                 f"adelay={ms}|{ms}[m{i}]")
        labs.append(f"[m{i}]")
    n = len(tracks)
    vol = "1"
    for t in dips:
        g = 10 ** (au["dip_db"] / 20)
        vol = (f"if(between(t,{t - 0.7:.2f},{t + 0.5:.2f}),"
               f"{g:.3f}+(1-{g:.3f})*max(0,min(1,abs(t-{t - 0.1:.2f})/0.6)),{vol})")
    for s0, s1 in silence:                                 # cut dead (30 ms), back in over 0.6 s
        vol = (f"if(between(t,{s0 - 0.03:.3f},{s1 + 0.6:.3f}),"
               f"min(max(0,({s0:.3f}-t)/0.03),1)+max(0,min(1,(t-{s1:.3f})/0.6)),{vol})")
    from channels.football_telly import sfx as SFX
    files = SFX.files()
    used: dict[str, int] = {}
    sx = []
    k = n + 1
    seen = set()
    for t, kind in sorted(sfx):
        key = (round(t, 1), kind)
        if key in seen or t < 0 or t > end:
            continue
        seen.add(key)
        n_ = used.get(kind, 0)
        used[kind] = n_ + 1
        args += ["-i", files[kind][n_ % len(files[kind])]]       # rotate the variants so repeats never sound copied
        ms = int(t * 1000)
        db = au["sfx_db"] + SFX.GAIN_DB[kind]
        f.append(f"[{k}]volume={db}dB,adelay={ms}|{ms},apad[x{k}]")
        sx.append(f"[x{k}]")
        k += 1
    for t, kind in idents:
        if t < -0.25 or t > end:
            continue
        t = max(0.0, t)
        args += ["-i", _ident_file(kind)]
        ms = int(t * 1000)
        f.append(f"[{k}]aresample=48000,volume={au.get('ident_db', -3)}dB,adelay={ms}|{ms},apad[x{k}]")
        sx.append(f"[x{k}]")
        k += 1
    if labs:
        f.append(f"{''.join(labs)}amix=inputs={len(labs)}:duration=longest:normalize=0,apad,atrim=0:{end:.3f},volume='{vol}':eval=frame[bed]")
        f.append(f"[{n}]asplit=2[v][sc];[bed][sc]sidechaincompress=threshold=0.04:ratio={au['duck_ratio']}:attack=40:release=600[duck]")
        mixin = ["[v]", "[duck]"]
    else:
        f.append(f"[{n}]anull[v]")
        mixin = ["[v]"]
    f.append(f"{''.join(mixin + sx)}amix=inputs={len(mixin) + len(sx)}:duration=first:normalize=0,"
             f"loudnorm=I={au['master_lufs']}:TP=-1.5:LRA=11[o]")
    args = args[:2 * n] + ["-i", voice] + args[2 * n:]
    ffmpeg([*args, "-filter_complex", ";".join(f), "-map", "[o]", "-t", f"{end:.3f}", "-ar", "48000", out])
    log(f"audio: voice + {n} music section(s) + {len(sx)} sfx, {len(dips)} dip(s)")
    return out


# ---------------------------------------------------------------- checks
def check(P: Path, log=print, edit_name=None) -> int:
    ep, edit, ch, words = load(P, edit_name)
    shots = plan_shots(edit, words, ch["fps"])
    r = ch["retention"]
    warn, uses = 0, {}
    for s in shots:                                    # the same moment of the same clip; graphics (cut-outs, logos) are free
        if s.get("src") and not s["src"].startswith(("cut/", "logos/")):
            k = (s["src"], round(float(s.get("from", 0)) / 3))
            uses[k] = uses.get(k, 0) + 1
    for (src, f), n in uses.items():
        if n > r["max_uses"]:
            log(f"!! {src} around {f * 3}s used {n}x (max {r['max_uses']})")
            warn += 1
    for s in shots:
        d = s["t1"] - s["t0"]
        kind = s.get("page", "footage")
        log(f"   {s['t0']:6.2f}s {d:4.1f}s  {kind:10} {s.get('src', '')}")
        if not s.get("page") and d > r["max_shot"] and not s.get("hold"):
            log(f"!  {s['t0']:6.2f}s {d:4.1f}s footage longer than {r['max_shot']}s")
            warn += 1
        if d < r["min_shot"]:
            log(f"!  {s['t0']:6.2f}s {d:4.1f}s very short")
            warn += 1
    a, b, bt = span(edit)
    avg = (bt - a) / max(1, len(shots))
    if avg > r.get("target_avg", 2.4):                 # LEVEL_UP.md 11: about 2.2 s a shot
        log(f"!  average shot {avg:.2f}s is slower than the {r.get('target_avg', 2.4)}s target")
        warn += 1
    log(f"{len(shots)} shots over {bt - a:.1f}s (average {avg:.1f}s); {warn} warning(s)")
    return warn


def run(P: Path, do_render=True, log=print, edit_name=None) -> Path:
    P = Path(P)
    ep, edit, ch, words = load(P, edit_name)
    _, shots = build_base(P, edit, ch, words, log)
    _, dips, sfx, idents, silence = build_overlay(P, edit, ch, words, shots, log)
    build_audio(P, ep, edit, ch, dips, sfx, log, idents, silence)
    if not do_render:
        return P / "build/hf/index.html"
    a, b, _ = span(edit)
    out = P / "out" / f"{P.name}_{int(a)}-{int(b)}s.mp4"
    out.parent.mkdir(exist_ok=True)
    render(P / "build/hf", out, fps=ch["fps"], quality="high", log=log)
    log(f"rendered {out}")
    return out


if __name__ == "__main__":
    proj = Path(sys.argv[1])
    en = sys.argv[sys.argv.index("--edit") + 1] if "--edit" in sys.argv else None
    if "--check" in sys.argv:
        sys.exit(1 if check(proj, edit_name=en) else 0)
    run(proj, do_render="--no-render" not in sys.argv, edit_name=en)
