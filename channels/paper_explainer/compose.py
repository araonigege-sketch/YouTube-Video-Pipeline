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
import re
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
         "nunito-800.woff2": FONT / "nunito-latin-800-normal.woff2",
         # Turkish letters (ş ğ ı İ) and the lira sign, ep. 8
         "nunito-ext-900.woff2": FONT / "nunito-latin-ext-900-normal.woff2",
         "nunito-ext-800.woff2": FONT / "nunito-latin-ext-800-normal.woff2",
         "caveat-ext-700.woff2": ROOT / "node_modules/@fontsource/caveat/files/caveat-latin-ext-700-normal.woff2",
         "caveat-700.woff2": ROOT / "node_modules/@fontsource/caveat/files/caveat-latin-700-normal.woff2",
         "caveat-600.woff2": ROOT / "node_modules/@fontsource/caveat/files/caveat-latin-600-normal.woff2"}


# surfaces the pencil writes on (owner 2026-12-16: the ink must read on its background)
SURFACES = {"paper": "#F2EAD3", "cream": "#FBF5E6", "wall": "#E9DFC4", "sky": "#CFE0DC", "cork": "#C9A47A",
            "wood": "#B5845A", "desk": "#B5845A", "night": "#2C4A5A", "dark": "#2A3B44", "grass": "#6FA36A", "brick": "#B9785F"}
INKS = ("#165A5C", "#C75D4D", "#A9433A", "#FBF5E6", "#E3B14B", "#22282C")


def _lum_hex(h):
    h = h.lstrip("#")
    c = [int(h[k:k + 2], 16) / 255 for k in (0, 2, 4)]
    c = [v / 12.92 if v <= 0.03928 else ((v + 0.055) / 1.055) ** 2.4 for v in c]
    return 0.2126 * c[0] + 0.7152 * c[1] + 0.0722 * c[2]


def contrast(a, b):
    la, lb = _lum_hex(a), _lum_hex(b)
    return (max(la, lb) + 0.05) / (min(la, lb) + 0.05)


def readable_ink(color, surface_hex, need=3.0):
    """Keep the requested ink if it reads on the surface (≥ 3:1), else the closest-meaning ink that does:
    red stays red where a darker red reads, otherwise teal ink or cream, whichever stands out more."""
    if not color.startswith("#") or contrast(color, surface_hex) >= need:
        return color
    for alt in (("#A9433A",) if color.upper() in ("#C75D4D", "#C0453C") else ()) + ("#165A5C", "#FBF5E6", "#22282C"):
        if contrast(alt, surface_hex) >= need:
            return alt
    return max(INKS, key=lambda c: contrast(c, surface_hex))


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
             how: str = "pop", d: float = 0.45, rot: float = 0, sfx: str | None = None, id_: str | None = None,
             bleed: bool = False) -> str:
        """Place `svg` (drawn around its own origin) at (x, y). Animate its entrance at t (None = present from the start)."""
        i = id_ or self.uid()
        bl = ' data-bleed="1"' if bleed else ""      # meant to run off the frame (a rope from the top, the ground)
        sh.add(f'<g transform="translate({_f(x)} {_f(y)}) rotate({_f(rot)})"><g id="{i}"{bl} transform="translate(0 0) scale({_f(s)})">{svg}</g></g>')
        if t is not None and t <= sh.t0 + 0.02:
            t = None            # entrance belongs to an earlier shot of the same scene: already there
        if t is None:
            return i
        snd = sfx      # owner, 2026-12-16: sound only on sequence changes and key highlights, chosen per scene
        if how == "pop":
            frm, to, ease = f"translate(0 0) scale(0.001)", f"translate(0 0) scale({_f(s)})", "back.out(1.3)"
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
        if how not in ("pop", "grow"):
            # 2026-12-21: a stamp's start state (2.4× size) and a slide's start position can be inside the
            # frame, so the item showed, oversized or misplaced, from the start of the shot until its
            # entrance (ep2–4). Hidden until its moment.
            self.tw(f'tl.set("#{i}",{{opacity:0}},{sh.t0:.3f});tl.set("#{i}",{{opacity:1}},{t:.3f});')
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
             style: str = "plain", how: str = "pop", rot: float = 0, sfx: str | None = None, out: float | None = None,
             weight: int = 900, spacing: float = 0.01) -> str:
        """A keyword pop: bold rounded caps centred on (x, y). style: plain | pill (mustard) | tag (ink) | card (paper)."""
        self.printed = [*getattr(self, "printed", []), t]        # check(): both lettering systems must be there
        i = self.uid("t")
        est = len(html.unescape(re.sub(r"<[^>]+>", "", txt))) * size * 0.68 + {"plain": 0}.get(style, 80)
        x = min(max(x, 50 + est / 2), 1870 - est / 2) if est < 1820 else 960
        y = min(max(y, 40 + size * 0.6), 1040 - size * 0.6)
        bg = {"plain": "", "pill": f"background:{PAL['mustard']};border:6px solid {INK};padding:8px 34px 14px;border-radius:999px;",
              "tag": f"background:{INK};color:{PAPER};padding:8px 30px 14px;border-radius:22px;",
              "card": f"background:#FBF5E6;border:6px solid {INK};padding:10px 36px 16px;border-radius:26px;box-shadow:8px 9px 0 rgba(22,90,92,.22);",
              "red": f"background:{PAL['brick']};color:#FBF5E6;padding:8px 30px 14px;border-radius:22px;border:6px solid {INK};"}[style]
        col = PAPER if style in ("tag",) else ("#FBF5E6" if style == "red" else color)
        sh.top.append(f'<div class="tx" style="left:{x}px;top:{y}px;transform:translate(-50%,-50%) rotate({rot}deg);">'
                      f'<div id="{i}" class="txi" style="font-size:{size}px;color:{col};font-weight:{weight};letter-spacing:{spacing}em;{bg}">{txt}</div></div>')
        if t <= sh.t0 + 0.02:
            if out is not None and out > sh.t0:
                self.tw(f'tl.to("#{i}",{{scale:0,opacity:0,duration:0.22,ease:"back.in(2)"}},{out:.3f});')
            return i
        if how == "pop":
            self.tw(f'tl.fromTo("#{i}",{{scale:0,opacity:0}},{{scale:1,opacity:1,duration:0.45,ease:"back.out(1.5)",immediateRender:false}},{t:.3f});'
                    f'tl.set("#{i}",{{scale:0,opacity:0}},{sh.t0:.3f});')
        elif how == "drop":
            self.tw(f'tl.fromTo("#{i}",{{y:-700,opacity:1}},{{y:0,duration:0.7,ease:"bounce.out",immediateRender:false}},{t:.3f});'
                    f'tl.set("#{i}",{{y:-700}},{sh.t0:.3f});')
        elif how == "type":
            n = len(txt)
            self.tw(f'tl.fromTo("#{i}",{{clipPath:"inset(0 100% 0 0)"}},{{clipPath:"inset(0 0% 0 0)",duration:{0.04 * n:.2f},ease:"steps({n})",immediateRender:false}},{t:.3f});'
                    f'tl.set("#{i}",{{clipPath:"inset(0 100% 0 0)"}},{sh.t0:.3f});')
        snd = sfx
        if snd:
            self.sfx_at(t + (0.45 if how == "drop" else 0), snd)
        else:
            self.mark(t)
        if out is not None:
            self.tw(f'tl.to("#{i}",{{scale:0,opacity:0,duration:0.22,ease:"back.in(2)"}},{out:.3f});')
        return i

    def strike(self, sh: Shot, t: float, x: float, y: float, w: float, rot: float = -4, color=None, width=9):
        """A red marker strike through (x, y) – w wide."""
        i = self.uid("k")
        col = color or PAL["brick"]
        L = w + 40
        sh.top.append(f'<svg class="stage" viewBox="0 0 1920 1080"><path id="{i}" d="M{x - w / 2} {y + 6} q {w / 2} {-14} {w} -6" transform="rotate({rot} {x} {y})" fill="none" '
                      f'stroke="{col}" stroke-width="{width}" stroke-linecap="round" stroke-dasharray="{L}" stroke-dashoffset="{L}"/></svg>')
        self.draw_on(f"#{i}", t, 0.3, L)
        return i

    def handwrite(self, sh: Shot, t: float, txt: str, x: float, y: float, size: int = 96, color: str = INK,
                  d: float | None = None, pencil: bool = True, rot: float = 0, anchor: str = "start",
                  width_em: float = 0.42, weight: int = 700, sfx: str | None = "scribble", box=None,
                  surface: str | None = None, note: bool = False) -> str:
        """Handwriting written on by the red–blue pencil (CineCode dataviz grammar): Caveat, revealed left to right
        while the pencil tip rides the writing edge, then the pencil lifts away. (x, y) = baseline start
        (anchor=start) or centre (anchor=middle). Returns the text id."""
        from channels.paper_explainer import sets
        i = self.uid("hw")
        W = max(size * 0.6, width_em * size * len(txt))
        x0 = x - W / 2 if anchor == "middle" else x
        # owner 2026-12-16: the pencil must write where it belongs. `box` = (x0, y0, x1, y1) it has to stay inside
        # (a cheque's amount field, a sticky note); the frame is always a box (50 px margin).
        bx0, by0, bx1, by1 = box if box else (50, 30, 1870, 1050)
        pad = 12 if box else 0
        if W > (bx1 - bx0) - 2 * pad:                   # too long for its box: write smaller
            k = ((bx1 - bx0) - 2 * pad) / W
            W, size = W * k, size * k
        x0 = min(max(x0, bx0 + pad), bx1 - pad - W)
        y = min(max(y, by0 + size * 0.85), by1 - size * 0.3)
        # owner 2026-12-16: the ink must read on what it is written on. Busy surfaces (crowds, maps) get a note.
        surface = surface or getattr(sh, "surface", "paper")
        if surface in ("busy", "crowd", "pitch", "map"):
            note = True
        if not note:
            color = readable_ink(color, SURFACES.get(surface, surface))
        d = d or min(1.6, max(0.5, 0.075 * len(txt)))
        pid = self.uid("pc")
        done = t + d <= sh.t0 + 0.02          # written in an earlier shot of the same scene
        # owner 2026-12-21 (Joe's faster read): a writing must be complete long enough before its scene cuts away
        # to be read (READ_TIME: ~0.6 s for "10", 1 s for a phrase). Write faster (down to 0.35 s), then start
        # earlier (never before the shot) when needed.
        se = getattr(self, "scene_end", None)
        need = read_time(txt)
        if se and not done and sh.t0 <= t < se and t + d > se - need:
            d = max(0.35, min(d, se - need - t))
            if t + d > se - need:
                t = max(sh.t0 + 0.1, se - need - d)
        if not done and t >= sh.t0:
            self.writings = [*getattr(self, "writings", []), t]      # check(): is the pencil present enough?
        if done or t < sh.t0:
            pencil = False
        # owner 2026-12-16: one pencil at a time. It is on screen from t − 0.42 to t + d + 0.6; a writing that would
        # overlap another pencil in this scene is revealed on time without its own pencil.
        busy = getattr(self, "pencil_busy", None)
        if pencil and busy is not None:
            a_, b_ = max(sh.t0, t - 0.42), t + d + 0.6
            if any(a_ < y and x < b_ for x, y in busy):
                pencil = False
            else:
                busy.append((a_, b_))
        note_svg = ""
        if note:
            nx, ny, nw, nh = x0 - size * 0.35, y - size * 0.95, W + size * 0.7, size * 1.35
            note_svg = (f'<g id="{i}n"><rect x="{nx + 8:.0f}" y="{ny + 9:.0f}" width="{nw:.0f}" height="{nh:.0f}" rx="6" fill="#165A5C" opacity=".18"/>'
                        f'<rect x="{nx:.0f}" y="{ny:.0f}" width="{nw:.0f}" height="{nh:.0f}" rx="6" fill="#FBF5E6" stroke="#165A5C" stroke-width="4"/>'
                        f'<rect x="{nx + nw / 2 - 50:.0f}" y="{ny - 14:.0f}" width="100" height="26" fill="rgba(214,190,140,.85)" transform="rotate(-3 {nx + nw / 2:.0f} {ny:.0f})"/></g>')
            color = readable_ink(color, "#FBF5E6")
        sh.top.append(
            f'<svg class="stage" viewBox="0 0 1920 1080"><g transform="rotate({rot} {x0} {y})">{note_svg}'
            f'<clipPath id="{i}c"><rect id="{i}r" x="{x0 - 10}" y="{y - size * 1.2}" width="0" height="{size * 1.7}"/></clipPath>'
            f'<text id="{i}" x="{x0}" y="{y}" font-family="Caveat" font-weight="{weight}" font-size="{size}" fill="{color}" '
            f'textLength="{W:.0f}" lengthAdjust="spacingAndGlyphs" clip-path="url(#{i}c)">{html.escape(txt)}</text>'
            + (f'<g id="{pid}" transform="translate(2300 1300)"><g id="{pid}b" transform="translate(0 0)">{sets.pencil()}</g></g>' if pencil else "")
            + '</g></svg>')
        if note and not done and t > sh.t0 + 0.02:
            self.tw(f'tl.set("#{i}n",{{opacity:0}},{sh.t0:.3f});tl.to("#{i}n",{{opacity:1,duration:0.2}},{t - 0.25:.3f});')
        if done:
            self.tw(f'tl.set("#{i}r",{{attr:{{width:{W + 14 + size * 0.3:.0f}}}}},{sh.t0:.3f});')
            return i
        self.tw(f'tl.fromTo("#{i}r",{{attr:{{width:0}}}},{{attr:{{width:{W + 14 + size * 0.3:.0f}}},duration:{d:.3f},ease:"none",immediateRender:false}},{t:.3f});'
                + (f'tl.set("#{i}r",{{attr:{{width:0}}}},{sh.t0:.3f});' if t >= sh.t0 else ""))
        if pencil:
            ty = y - size * 0.25
            self.tw(f'tl.set("#{pid}",{{attr:{{transform:"translate(2300 1300)"}}}},{sh.t0:.3f});'
                    f'tl.fromTo("#{pid}",{{attr:{{transform:"translate(2300 1300)"}}}},{{attr:{{transform:"translate({x0:.0f} {ty:.0f})"}},duration:0.42,ease:"power2.out",immediateRender:false}},{max(sh.t0, t - 0.42):.3f});'
                    f'tl.fromTo("#{pid}",{{attr:{{transform:"translate({x0:.0f} {ty:.0f})"}}}},{{attr:{{transform:"translate({x0 + W:.0f} {ty:.0f})"}},duration:{d:.3f},ease:"none",immediateRender:false}},{t:.3f});'
                    f'tl.fromTo("#{pid}b",{{attr:{{transform:"translate(0 0)"}}}},{{attr:{{transform:"translate(0 {-size * 0.35:.0f})"}},duration:0.09,ease:"sine.inOut",repeat:{max(1, int(d / 0.09)) | 1},yoyo:true,immediateRender:false}},{t:.3f});'
                    f'tl.fromTo("#{pid}",{{attr:{{transform:"translate({x0 + W:.0f} {ty:.0f})"}}}},{{attr:{{transform:"translate(2300 1300)"}},duration:0.45,ease:"power2.in",immediateRender:false}},{t + d + 0.15:.3f});')
        if sfx:
            self.sfx_at(t, sfx)
        else:
            self.mark(t)
        self.mark(t + d)
        return i

    # ---------------------------------------------------------------- shots
    def shot(self, t0: float, t1: float, cam: str = "push") -> Shot:
        sh = Shot(self, len(self.shots), t0, t1, cam)
        self.shots.append(sh)
        return sh

    @staticmethod
    def framing(f, push=1.0, dx=0.0):
        """CSS transform that frames the stage on focus (x, y) at zoom z: the focus lands at the frame's centre, and
        the window never shows past the stage's edges. The .cam origin is (960, 594)."""
        x, y, z = (list(f) + [1.0])[:3] if f else (960, 540, 1.0)
        z = max(1.0, float(z)) * push
        x = min(max(x, 960 / z), 1920 - 960 / z) + dx / z
        y = min(max(y, 540 / z), 1080 - 540 / z)
        tx, ty = -z * (x - 960), (540 - 594) - z * (y - 594)
        return f"translate({tx:.1f}px,{ty:.1f}px) scale({z:.4f})"

    def finish_shots(self):
        for sh in self.shots:
            d = sh.t1 - sh.t0
            fr, to = getattr(sh, "frame", None), getattr(sh, "to", None)
            if fr or to:     # 2026-12-22 (owner: "diverse camera angles"): wide / medium / close framings of a staged set,
                F = self.framing  # and camera moves from one framing to another (`frame:` and `to:` in edit.yaml)
                cam = {"push": (F(fr), F(to or fr, 1.045)), "pull": (F(fr, 1.05), F(to or fr)),
                       "left": (F(fr, 1.03, 20), F(to or fr, 1.03, -20)), "right": (F(fr, 1.03, -20), F(to or fr, 1.03, 20)),
                       "none": (F(fr), F(to or fr))}[sh.cam]
                if cam[0] == cam[1]:
                    self.tw(f'tl.set("#{sh.id}-cam",{{transform:"{cam[0]}"}},{sh.t0:.3f});')
                    cam = None
            else:
                cam = {"push": ("scale(1)", "scale(1.045)"), "pull": ("scale(1.05)", "scale(1)"),
                       "left": ("translateX(20px) scale(1.03)", "translateX(-20px) scale(1.03)"),
                       "right": ("translateX(-20px) scale(1.03)", "translateX(20px) scale(1.03)"),
                       "none": None}[sh.cam]
            inner = (f'<div class="cam" id="{sh.id}-cam"><svg class="stage" viewBox="0 0 1920 1080" xmlns="http://www.w3.org/2000/svg">'
                     f'<defs>{"".join(sh.defs)}</defs>{"".join(sh.svg)}</svg>{"".join(sh.top)}</div>')
            self.els.append(self.clip_div(sh.id, sh.t0, sh.t1, inner, cls="shot"))
            if cam:
                ease = "power1.inOut" if to else "none"          # a move between framings eases like a dolly
                self.tw(f'tl.fromTo("#{sh.id}-cam",{{transform:"{cam[0]}"}},{{transform:"{cam[1]}",duration:{d:.3f},ease:"{ease}",immediateRender:false}},{sh.t0:.3f});')


# -------------------------------------------------------------------- build
CSS = f"""
@font-face {{ font-family: Nunito; font-weight: 900; src: url(assets/fonts/nunito-900.woff2) format('woff2'); }}
@font-face {{ font-family: Nunito; font-weight: 800; src: url(assets/fonts/nunito-800.woff2) format('woff2'); }}
@font-face {{ font-family: Caveat; font-weight: 700; src: url(assets/fonts/caveat-700.woff2) format('woff2'); }}
@font-face {{ font-family: Caveat; font-weight: 600; src: url(assets/fonts/caveat-600.woff2) format('woff2'); }}
@font-face {{ font-family: Nunito; font-weight: 900; src: url(assets/fonts/nunito-ext-900.woff2) format('woff2'); unicode-range: U+0100-0130, U+0132-0151, U+0154-02BA, U+1E00-1E9F, U+20A0-20AB, U+20AD-20C0; }}
@font-face {{ font-family: Nunito; font-weight: 800; src: url(assets/fonts/nunito-ext-800.woff2) format('woff2'); unicode-range: U+0100-0130, U+0132-0151, U+0154-02BA, U+1E00-1E9F, U+20A0-20AB, U+20AD-20C0; }}
@font-face {{ font-family: Caveat; font-weight: 700; src: url(assets/fonts/caveat-ext-700.woff2) format('woff2'); unicode-range: U+0100-0130, U+0132-0151, U+0154-02BA, U+1E00-1E9F, U+20A0-20AB, U+20AD-20C0; }}
video.brand {{ position:absolute; inset:0; width:1920px; height:1080px; object-fit:cover; z-index:50; background:#000; }}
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
    sys.path.insert(0, str(P))          # scenes.py may import sibling modules (one per part of a long episode)
    spec.loader.exec_module(mod)
    return mod


def _brand(name: str) -> Path:
    f = HERE / "brand" / name
    if not f.exists():
        raise PipelineError(f"missing brand clip {f}")
    return f


def read_time(txt: str) -> float:
    """Seconds a finished pencil writing must stay on screen before its scene cuts away."""
    return min(1.0, 0.45 + 0.06 * len(txt))


class Plan:
    """The edit resolved onto the video timeline.

    Narration time n maps to video time v: brand inserts (the channel intro after the hook) push everything
    after them later by the clip's length. Words are shifted once here, so every anchor in the scenes is
    already in video time."""

    def __init__(self, P: Path):
        from pipeline.util import duration
        self.P = P = Path(P)
        self.ep = yaml.safe_load((P / "episode.yaml").read_text())
        self.edit = yaml.safe_load((P / self.ep.get("edit", "edit.yaml")).read_text())
        raw = json.loads((P / "words.json").read_text())
        rw = Words(raw)
        # owner 2026-12-21 (voice change Matt → Joe): times that depend on the read are anchored to words, so a new
        # take retimes itself. range end "end" = 0.22 s after the last word; an insert's `after: "phrase"` = 0.28 s
        # after that phrase ends (a number in `at` still works).
        self.a, self.b_n = self.edit["range"]
        if self.b_n == "end":
            self.b_n = round(raw[-1]["e"] + 0.22, 3)
        self.inserts = []                       # [(narration_t, video_t, dur, file)]
        shift = 0.0
        def _after(ph, gap):                    # ElevenLabs folds the pause into the full stop's end time: never
            i = rw.find(ph) + len([x for x in ph.split() if x.strip()]) - 1     # land after the next word starts
            nxt = raw[i + 1]["s"] - 0.1 if i + 1 < len(raw) else 1e9
            return round(min(raw[i]["e"] + gap, nxt), 3)
        ins_n = [(_after(z["after"], float(z.get("gap", 0.28))) if "after" in z else float(z["at"]), z)
                 for z in self.edit.get("inserts", [])]
        for n, ins in sorted(ins_n, key=lambda z: z[0]):
            f = _brand(ins["file"])
            dur = duration(f)
            self.inserts.append((n, n + shift, dur, f))
            shift += dur
        words = []
        for w in raw:
            sh = sum(d for (n, _, d, _) in self.inserts if w["s"] >= n)
            words.append({**w, "s": round(w["s"] + sh, 3), "e": round(w["e"] + sh, 3)})
        self.words = Words(words)
        self.b = self.v(self.b_n)
        self.cta = float(self.edit.get("end_cta", 3.6))
        self.outro = _brand(self.edit["outro"]) if self.edit.get("outro") else None
        self.outro_d = duration(self.outro) if self.outro else 0.0
        self.end = self.b + self.cta + self.outro_d
        shots, prev = [], self.a
        for s_ in self.edit["shots"]:
            at = s_["at"]
            t = self.v(float(at)) if isinstance(at, (int, float)) else self.words.T(at, after=max(0, prev - 1.0)) - 0.08
            t = max(self.a, t)
            for (_, v, d, _) in self.inserts:      # the scene is up the moment a brand clip ends (2026-12-23: ep. 7 showed
                if prev < v and 0 < t - (v + d) < 1.0:   # 0.4 s of blank paper between the intro's wipe and the first word)
                    t = v + d
            shots.append({**s_, "_t": t})
            prev = t
        for k in range(len(shots)):
            nxt = shots[k + 1]["_t"] if k + 1 < len(shots) else self.b
            # a shot never runs under a brand insert
            for (_, v, d, _) in self.inserts:
                if shots[k]["_t"] < v < nxt:
                    nxt = v
            shots[k]["_t1"] = nxt
            if nxt <= shots[k]["_t"]:
                raise PipelineError(f"shot {k} ({shots[k]['at']!r}) has no length")
        self.shots = shots

    def v(self, n: float) -> float:
        return n + sum(d for (m, _, d, _) in self.inserts if n >= m)

    def music(self, tracks: list) -> list:
        """Music sections in video time. A track's `from: "phrase"` starts it 0.35 s before that phrase (never under
        a brand clip); without `end` it runs to the next track, the next brand clip or the film's end, whichever
        is first (`overlap: s` lets it run that long past the next track's start, a crossfade). `start`/`end` in
        seconds still work (fixed video time)."""
        out = []
        for t in tracks:
            if "from" in t:
                if t["from"] in (0, "0", "start"):
                    a = 0.0
                else:
                    T = self.words.T(t["from"])
                    a = T - 0.35
                    for (_, v, d, _) in self.inserts:
                        if v <= T and v + d > a:
                            a = v + d
            else:
                a = float(t["start"])
            out.append([a, float(t["end"]) if "end" in t else None, t])
        for k, x in enumerate(out):
            if x[1] is None:
                nxt = out[k + 1][0] + float(x[2].get("overlap", 0)) if k + 1 < len(out) else self.end
                for (_, v, _, _) in self.inserts:
                    if x[0] < v < nxt:
                        nxt = v
                x[1] = nxt
        return [(a, b, t) for a, b, t in out]


def plan(P: Path):
    return Plan(P)


def build(P: Path, log=print) -> tuple[PE, Plan]:
    P = Path(P)
    pl = Plan(P)
    if pl.a != 0:
        raise PipelineError("range must start at 0 for now")
    c = PE(pl.words, P / "build")
    (P / "build/assets/video").mkdir(parents=True, exist_ok=True)
    scenes = load_scenes(P)
    from channels.paper_explainer import paper
    tex = paper.texture(HERE / "cache")
    c.els.append(f'<img class="paper" src="{c.asset(tex)}"/>')
    # consecutive shots of the same scene are one scene window cut into clips: each clip is drawn with the
    # window's start and end, so anchors before the cut resolve and earlier beats arrive already in place
    groups = []
    for s in pl.shots:
        if groups and groups[-1][0]["scene"] == s["scene"] and abs(groups[-1][-1]["_t1"] - s["_t"]) < 1e-6:
            groups[-1].append(s)
        else:
            groups.append([s])
    for g in groups:
        g0, g1 = g[0]["_t"], g[-1]["_t1"]
        c.scene_end = g1                         # handwrite keeps its writings readable before this cut
        c.pencil_busy = []                       # and lets one pencil on screen at a time in the scene
        for s in g:
            fn = getattr(scenes, s["scene"])
            fields = {kk: v for kk, v in s.items() if kk not in ("at", "scene", "cam", "_t", "_t1", "sfx", "frame", "to")}
            sh = c.shot(s["_t"], s["_t1"], s.get("cam", "push"))
            if s.get("frame") or s.get("to"):      # owner 2026-12-22: "The zooms messed everything up. Massively." —
                raise ValueError(                  # zoomed framings blur the drawings and crop the scenes; never again
                    f"shot at {s['at']!r}: frame:/to: zooms are banned (owner 2026-12-22); stage the scene in a full wide shot")
            sh.frame, sh.to = None, None
            if s.get("sfx"):                       # a sound on the cut into a new sequence
                c.sfx_at(s["_t"], s["sfx"])
            fn(c, sh, g0, g1, **fields)
    c.scene_end = None
    c.pencil_busy = None
    if pl.cta > 0:
        from channels.paper_explainer import endcard
        sh = c.shot(pl.b, pl.b + pl.cta, "none")
        sh.cta = True
        endcard.like_subscribe(c, sh, pl.b, pl.b + pl.cta)
    c.finish_shots()
    from channels.paper_explainer import sets as _sets
    import shutil as _sh
    for rel, src in _sets.USED.items():
        _sh.copy(src, P / "build" / rel)
    for k, (_, v, d, f) in enumerate(pl.inserts):
        c.els.append(f'<video id="ins{k}" class="clip brand" src="{c.asset(f, "video")}" muted playsinline '
                     f'data-start="{v:.3f}" data-duration="{d:.3f}"></video>')
    if pl.outro:
        v = pl.b + pl.cta
        c.els.append(f'<video id="outro" class="clip brand" src="{c.asset(pl.outro, "video")}" muted playsinline '
                     f'data-start="{v:.3f}" data-duration="{pl.outro_d:.3f}"></video>')
    c.end = pl.end
    return c, pl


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
    from channels.paper_explainer import kit       # owner 2026-12-18: heads in photos whole, with headroom
    for k, f in kit.FRAMING.items():
        if f["headroom"] is not None and f["headroom"] < kit.HEADROOM * 0.6:
            warns.append(f"photo {k}: only {f['headroom']:.0%} headroom above the head (want {kit.HEADROOM:.0%}) — use the uncropped original or a wider shot")
    # owner 2026-12-24: the pencil and the maps are the channel's identity (ep. 7 had 7 writings and no map; viewers noticed)
    from channels.paper_explainer import geo
    wr = sorted({round(t, 1) for t in getattr(c, "writings", [])})
    pr = sorted({round(t, 1) for t in getattr(c, "printed", [])})
    total = body[-1].t1 if body else 1.0
    every = total / max(1, len(wr))
    if total > 240:
        if every > r["pencil_every"]:
            warns.append(f"pencil: {len(wr)} writings, one every {every:.0f}s (want one every {r['pencil_every']}s or more often)")
        if every < r["pencil_rarest"]:
            warns.append(f"pencil: {len(wr)} writings, one every {every:.0f}s: too many (owner 2026-12-24: it loses its magic; want at least {r['pencil_rarest']}s between them on average)")
        for a_, b_, c_ in zip(wr, wr[1:], wr[2:]):
            if c_ - a_ < r["pencil_three"]:
                warns.append(f"pencil: three writings within {c_ - a_:.0f}s ({a_:.0f}–{c_:.0f}s); keep the one that matters")
        if len(pr) < len(wr):
            warns.append(f"printed text: {len(pr)} cards for {len(wr)} pencil writings; names, places, headings and terms are PRINTED")
        pts = [0.0, *wr, total]
        for a_, b_ in zip(pts, pts[1:]):
            if b_ - a_ > r["pencil_gap"]:
                warns.append(f"pencil: nothing written {a_:.0f}–{b_:.0f}s")
        if len(geo.DRAWN) < r["maps_min"]:
            warns.append(f"maps: {len(geo.DRAWN)} drawn (want at least {r['maps_min']})")
    log(f"pencil: {len(wr)} writings, one every {every:.0f}s; printed texts: {len(pr)}; maps drawn: {len(geo.DRAWN)}")
    lens = [sh.t1 - sh.t0 for sh in body]
    log(f"{len(body)} shots, average {sum(lens) / len(lens):.2f}s, longest {max(lens):.2f}s; {len(c.sfx)} SFX cues")
    for w in warns:
        log("  WARN " + w)
    return warns


def _filter_delay(af: str, tmp: Path) -> int:
    """Samples of latency an audio filter chain adds: run a click in noise through it and find where it comes out."""
    import numpy as np
    import subprocess
    sr = 44100
    r = np.random.default_rng(0)
    x = (r.normal(0, 0.01, sr * 2)).astype(np.float32)
    x[sr] += 0.9                                       # the click, 1 s in
    src = tmp / "_delay_probe.f32"
    src.write_bytes(x.tobytes())
    out = subprocess.run(["ffmpeg", "-v", "error", "-f", "f32le", "-ar", str(sr), "-ac", "1", "-i", str(src), "-af", af,
                          "-f", "f32le", "-"], capture_output=True).stdout
    y = np.frombuffer(out, np.float32)
    return int(np.argmax(np.abs(y)) - sr)


def mix_audio(P: Path, c: PE, pl: Plan, log=print) -> Path:
    """Voice (split around brand inserts, cut at the end of the range) + music bed (dipped under the brand
    clips, which carry their own music) + synthesised SFX + the brand clips' own audio → build/assets/audio.wav."""
    from channels.paper_explainer import sfx as S
    au = CH["audio"]
    tmp = P / "work/mix"            # outside build/: the renderer packages all of build/ (2 GB cap)
    tmp.mkdir(parents=True, exist_ok=True)
    end = pl.end
    parts = [P / v for v in pl.ep["voice"]]
    # owner 2026-12-21: clean each part on its own (see channel.yaml audio.voice_cleanup) before anything else
    vc = au.get("voice_cleanup")
    if vc:
        lag = _filter_delay(vc, tmp)                 # FFT noise reduction delays its output (25 ms): trim it back exactly
        cleaned = []
        for k, f in enumerate(parts):
            o = tmp / f"clean_part{k + 1}.wav"
            ffmpeg(["-i", f, "-af", f"aresample=44100,{vc},atrim=start_sample={lag},asetpts=PTS-STARTPTS,apad=pad_len={lag}",
                    "-ac", "1", "-c:a", "pcm_f32le", o])
            cleaned.append(o)
        parts = cleaned
        log(f"voice cleanup: {vc} (delay {lag} samples compensated)")
    if len(parts) == 1:
        v0 = parts[0]
    else:
        # owner 2026-12-21: place every part at the start its word timings were computed for (vo/join.json). Butting the
        # parts together drifted ~45 ms per part (join.json counted the MP3 padding the decoder drops), so by the last
        # part the voice ran ~0.35 s ahead of the pictures. Exact sample placement, float throughout.
        import numpy as np
        import subprocess
        jf = P / "vo/join.json"
        starts = [p_["start"] for p_ in json.loads(jf.read_text())["parts"]] if jf.exists() else None
        gap = float(pl.ep.get("part_gap", 0.7))
        sr = 44100
        pieces, cursor = [], 0
        for k, f in enumerate(parts):
            x = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", str(f), "-ac", "1", "-ar", str(sr), "-f", "f32le", "-"],
                                             capture_output=True).stdout, np.float32)
            want = int(round(starts[k] * sr)) if starts else cursor + (int(gap * sr) if k else 0)
            if want > cursor:
                pieces.append(np.zeros(want - cursor, np.float32))
            elif want < cursor:                      # overlap would cut words: keep the voice whole, report it
                log(f"  WARN part {k + 1} starts {(cursor - want) / sr:.3f}s later than its word timings")
            pieces.append(x)
            cursor = max(cursor, want) + len(x)
        raw = tmp / "narration.f32"
        raw.write_bytes(np.concatenate(pieces).astype(np.float32).tobytes())
        v0 = tmp / "narration.wav"
        ffmpeg(["-f", "f32le", "-ar", str(sr), "-ac", "1", "-i", raw, "-c:a", "pcm_f32le", v0])
        raw.unlink()
    # voice segments in narration time, separated by silences for each insert
    cuts = [n for (n, _, _, _) in pl.inserts]
    edges = [0.0] + cuts + [pl.b_n]
    args, chain, k = [], "", 0
    for j in range(len(edges) - 1):
        a, b = edges[j], edges[j + 1]
        fade_out = f",afade=t=out:st={b - a - 0.06:.3f}:d=0.06" if j < len(edges) - 2 else f",afade=t=out:st={b - a - 0.12:.3f}:d=0.12"
        args += ["-i", v0]
        chain += f"[{k}]atrim={a:.3f}:{b:.3f},asetpts=PTS-STARTPTS,aresample=44100,aformat=sample_fmts=flt:channel_layouts=mono{fade_out}[s{k}];"
        k += 1
        if j < len(pl.inserts):
            args += ["-f", "lavfi", "-t", f"{pl.inserts[j][2]:.3f}", "-i", "anullsrc=r=44100:cl=mono"]
            chain += f"[{k}]aformat=sample_fmts=flt:channel_layouts=mono[s{k}];"
            k += 1
    # owner 2026-12-21 (viewers heard static under the narration): no adaptive loudness processing on the voice. The
    # old one-pass loudnorm rode the gain up and down through every sentence, lifting the TTS fizz with it. Now: a
    # 70 Hz low-cut, then ONE fixed gain measured over the whole narration (two-pass loudnorm in linear mode).
    chain += "".join(f"[s{q}]" for q in range(k)) + f"concat=n={k}:v=0:a=1,aresample=44100[o]"
    vraw = tmp / "voice_raw.wav"
    ffmpeg([*args, "-filter_complex", chain, "-map", "[o]", "-c:a", "pcm_f32le", vraw])
    import subprocess
    meas = subprocess.run(["ffmpeg", "-nostats", "-i", str(vraw), "-af",
                           f"loudnorm=I={au['voice_lufs']}:TP=-1.5:LRA=20:print_format=json", "-f", "null", "-"],
                          capture_output=True, text=True).stderr
    mj_ = json.loads(meas[meas.rindex("{"):meas.rindex("}") + 1])
    gain = float(au["voice_lufs"]) - float(mj_["input_i"])          # one static gain for the whole narration
    voice = tmp / "voice.wav"
    ffmpeg(["-i", vraw, "-af", f"volume={gain:.2f}dB,alimiter=limit=0.84:attack=5:release=60:level=false,"
            f"aresample=44100,apad=whole_dur={end:.3f}", "-t", f"{end:.3f}", "-c:a", "pcm_f32le", voice])
    log(f"voice: fixed gain {gain:+.2f} dB (measured {mj_['input_i']} LUFS → {au['voice_lufs']})")
    fx = S.render_track(c.sfx, end, tmp / "sfx.wav", au["sfx_db"])
    # brand clips' own audio on their own track
    brand = tmp / "brand.wav"
    clips = [(v, f) for (_, v, _, f) in pl.inserts] + ([(pl.b + pl.cta, pl.outro)] if pl.outro else [])
    if clips:
        args, f = [], []
        for q, (v, fpath) in enumerate(clips):
            ms = int(v * 1000)
            args += ["-i", fpath]
            f.append(f"[{q}:a]aresample=44100,aformat=channel_layouts=stereo,volume=-2dB,adelay={ms}|{ms}[b{q}]")
        f.append("".join(f"[b{q}]" for q in range(len(clips))) + f"amix=inputs={len(clips)}:normalize=0,apad,atrim=0:{end:.3f}[bo]")
        ffmpeg([*args, "-filter_complex", ";".join(f), "-map", "[bo]", "-c:a", "pcm_f32le", brand])
    mj = P / "music.json"
    tracks = json.loads(mj.read_text())["tracks"] if mj.exists() else []
    out = P / "build/assets/audio.wav"
    inputs = ["-i", voice, "-i", fx] + (["-i", brand] if clips else [])
    if tracks:
        mus = tmp / "music.wav"
        # sectioned bed: each track trimmed to its section (video time), normalised, faded, laid at its start;
        # then silent under each brand clip (ramps 0.4 s out, 0.8 s back in)
        from pipeline.util import duration
        env = "1"
        for (v, fpath) in clips:
            d = duration(fpath)
            env = f"({env})*min(1,max(0,({v:.3f}-t)/0.4)+max(0,min(1,(t-{v + d:.3f})/0.8)))"
        margs, mf, lab = [], [], []
        for q, (a_, b_, t) in enumerate(pl.music(tracks)):
            b_ = min(b_, end)
            if a_ >= end:
                continue
            o = float(t.get("offset", 0))
            dd = b_ - a_
            fi = 0.6 if q == 0 else 2.0
            ms = int(a_ * 1000)
            margs += ["-i", P / t["file"]]
            mf.append(f"[{len(lab)}]atrim={o}:{o + dd:.3f},asetpts=PTS-STARTPTS,aresample=44100,aformat=channel_layouts=stereo,"
                      f"loudnorm=I={au['music_lufs']}:TP=-2,aresample=44100,afade=t=in:d={fi},afade=t=out:st={max(0, dd - 2.5):.3f}:d=2.5,"
                      f"adelay={ms}|{ms}[m{len(lab)}]")
            lab.append(f"[m{len(lab)}]")
        mf.append(f"{''.join(lab)}amix=inputs={len(lab)}:duration=longest:normalize=0,apad,atrim=0:{end:.3f},volume='{env}':eval=frame[mo]")
        ffmpeg([*margs, "-filter_complex", ";".join(mf), "-map", "[mo]", "-c:a", "pcm_f32le", mus])
        inputs += ["-i", mus]
        mi = 3 if clips else 2
        ffmpeg([*inputs, "-filter_complex",
                f"[0]aformat=channel_layouts=stereo,asplit=2[v1][v2];"
                f"[{mi}]anull[mu];[mu][v2]sidechaincompress=threshold=0.03:ratio=4:attack=30:release=500[duck];"
                f"[1]aformat=channel_layouts=stereo[fx];"
                + (f"[2]anull[br];[v1][duck][fx][br]amix=inputs=4" if clips else "[v1][duck][fx]amix=inputs=3")
                + f":duration=first:normalize=0,alimiter=limit=0.89,aresample=44100[o]",
                "-map", "[o]", "-ar", "44100", "-t", f"{end:.3f}", "-c:a", "pcm_f32le", out])
    else:
        ffmpeg([*inputs, "-filter_complex",
                "[0]aformat=channel_layouts=stereo[v];[1]aformat=channel_layouts=stereo[f];"
                + ("[2]anull[br];[v][f][br]amix=inputs=3" if clips else "[v][f]amix=inputs=2")
                + ":normalize=0,aresample=44100[o]", "-map", "[o]", "-t", f"{end:.3f}", out])
    # master: measured gain to about -14.5 LUFS, true peak kept under -1 dBTP
    import re
    import subprocess
    meas = subprocess.run(["ffmpeg", "-nostats", "-i", str(out), "-af", "ebur128", "-f", "null", "-"], capture_output=True, text=True).stderr
    m = re.findall(r"I:\s+(-?[\d.]+) LUFS", meas)
    if m:
        g = float(au.get("master_lufs", -14)) - 0.5 - float(m[-1])
        tmpm = tmp / "master.wav"
        # owner 2026-12-21: float all the way through; one 16-bit conversion at the very end, with dither
        ffmpeg(["-i", out, "-af", f"volume={g:.2f}dB,alimiter=limit=0.89:level=false,aresample=44100:osf=s16:dither_method=triangular_hp",
                "-c:a", "pcm_s16le", tmpm])
        tmpm.replace(out)
    log(f"audio → {out}")
    from channels.paper_explainer.audio_check import gate          # owner 2026-12-21: never ship static again
    gate(out, log)
    return out


def compose(P: Path, check_only=False, no_render=False, preview: str | None = None, log=print):
    P = Path(P)
    c, pl = build(P, log)
    check(c, log)
    if check_only:
        return
    from channels.paper_explainer import kit
    page = c.write(CSS + kit.CSS, pl.end, fonts=FONTS)
    from channels.paper_explainer.typo import curly_html          # owner 2026-12-18: curly quotes in all on-screen text
    page = Path(page) if page else P / "build/index.html"
    page.write_text(curly_html(page.read_text()))
    if preview:
        from pipeline.hfpreview import sheet, shots
        ts = [float(x) for x in preview.split(",")]
        out = P / "build/preview.jpg"
        sheet(shots(P / "build", ts, 0.5), ts, out, cols=3)
        log(f"preview → {out}")
        return
    from .name_check import check as names_wait
    if names_wait(P):                                       # owner, 2027-01-02: no build before every name is approved by ear
        sys.exit(1)
    mix_audio(P, c, pl, log)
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
