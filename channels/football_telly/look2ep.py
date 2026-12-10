"""Football Telly look v2: the full episode (owner, 2026-12-10: "go ahead and render the full video").

The hook is the approved test (`look2.Hook.build`, untouched); the body is data: `projects/<p>/edit2.yaml`, one entry
per shot, `at:` = the narration words where it starts (cut one frame before the word), `p:` = the page type.
Everything is one HyperFrames page on one GSAP timeline; sound is mixed here.

Page types (fields after the colon; `a`/`*_at` are narration anchors inside the shot, `*text*` = gold highlight):
  footage   src, from, crop[l,t,r,b], move, tag, dim, box (framed over a blurred copy: depth, low-res sources),
            over{text, at, strike_at}
  photo     src, tag, pos (object-position), dim, move
  card      value, head, logo, sub, hl_at, sub_at, behind{photo|src,from}        white paper card, gold box wipe
  badges    items[{logo, t, a, x_at}], word, word_at, title                       neon wordmarks / glowing crests
  headline  outlet, date, headline, mark_at, hero{cut|photo|logo, colour}         editorial page + hero picture
  profile   cut, name, role, sub, mark_at, side, colour                           rim-lit cut-out + profile card
  lineup    people[{cut, name, a, colour, h}], title, title_at                       overlapping rim-lit cut-outs
  bars      items[{t, v, a, tone, note}], title, prefix, suffix, band{v|from,to, t, a}
  tiles     items[str|{t, sub, hot}], label, fill_at                              season tiles light up
  span      start, end, label, fill_at                                            long timeline bar fills
  ring      value, logo, text, stamp, stamp_at
  word      text, at, strike_at, sub, behind
  wop       cut, word, word_at, side, dark, colour                                person + big word
  quote     text, who, mark_at, cut, side, behind
  slips     items[{t, a}], title, behind                                          paper slips drop in
  chapter   n, title                                                              the five decision cards
  table     title, cols[{t, w, align}], rows[{c, tone, hl_at, a}], source
  flip      from, to, to_at                                                       a year rolls over
  eras      start, end, title, items[{from, to, logo, t, a, tone}]               broadcaster timeline

    python -m channels.football_telly.look2ep projects/ft-ligue1-nightmare [--until SEC] [--render]
"""
from __future__ import annotations

import html
import json
import math
import re
import subprocess
import sys
from pathlib import Path

import yaml
from PIL import Image, ImageEnhance, ImageFilter

from . import look2_assets as A
from .look2 import CH, FPS, GOLD, H, W, Hook, run

NEON = {"bein": (150, 90, 230), "bundesliga": (230, 60, 60), "canal": (235, 235, 255), "cvc": (90, 150, 255),
        "dazn": (240, 225, 120), "disney_plus": (90, 130, 255), "fifa": (70, 140, 240), "laliga": (255, 95, 70),
        "lfp": (110, 150, 255), "lfp_media": (110, 150, 255), "ligue1": (110, 150, 255), "ligue1plus": (110, 150, 255),
        "mediapro": (235, 60, 60), "premier_league": (190, 140, 255), "prime_video": (60, 170, 255),
        "serie_a": (70, 130, 240), "telefoot": (235, 60, 60)}
GLOW = {"psg": (60, 100, 230), "lens": (255, 200, 40), "brest": (230, 40, 40), "nantes": (255, 215, 0),
        "marseille": (90, 180, 240)}
RIM = {"tebas": A.ICE, "perez": (235, 235, 255), "laporta": (90, 140, 255), "roures": (235, 80, 70),
       "saada": (235, 235, 255), "tavernost": (110, 150, 255), "neymar": (90, 120, 255), "mbappe": (90, 120, 255),
       "mbappe18": (90, 120, 255)}
WH = ["whoosh_a", "whoosh_b", "whoosh_c"]


def esc(t):
    return html.escape(str(t))


def num(v):
    if isinstance(v, (int, float)) and float(v).is_integer() and abs(v) >= 1000:
        return f"{int(v):,}"
    return f"{v:g}" if isinstance(v, float) else str(v)


def probe_dur(p: Path) -> float:
    r = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(p)],
                       capture_output=True, text=True)
    return float(r.stdout.strip())


def lufs(p: Path) -> float:
    r = subprocess.run(["ffmpeg", "-nostats", "-i", str(p), "-af", "ebur128", "-f", "null", "-"], capture_output=True, text=True)
    line = [x for x in r.stderr.splitlines() if x.strip().startswith("I:")][-1]
    return float(line.split()[1])


class Episode(Hook):
    def __init__(self, proj, edit="edit2.yaml", until=None, out="build3"):
        super().__init__(proj, out=out)
        self.spec = yaml.safe_load((self.proj / edit).read_text())
        self.pcred = json.loads((self.media / "photos/credits.json").read_text())
        self.bcred = json.loads((self.media / "broll/credits.json").read_text())
        self.until = until
        self.k = 0
        self.durs = {}
        self.fxn = 0

    # ---------- helpers ----------
    def at(self, x, t0, t1, default=None):
        if x is None:
            return default if default is not None else t0 + .2
        t = self.w.at(x, t0)
        return min(max(t, t0 + .03), t1 - .15)

    def mark(self, text, k, cls="hl2"):
        out = ""
        # punctuation right after a highlight goes inside it (the highlight's padding would push it off the word)
        text = re.sub(r"\*([,.;:!?…]+)", r"\1*", str(text))
        for i, p in enumerate(str(text).split("*")):
            if p.strip():
                ws = self.split(p.strip())
                piece = f'<span id="{k}h" class="{cls}">{ws}</span>' if i % 2 else ws
                # keep the text's own spacing: no space before ", . ; :" after a highlight
                gap = " " if out and (p[:1].isspace() or (i % 2 and str(text).split("*")[i - 1][-1:].isspace())) else ""
                out += gap + piece
        return out

    def wipe(self, k, t, dark=True):
        self.tw(f'tl.fromTo("#{k}h",{{backgroundSize:"0% 100%"}},{{backgroundSize:"100% 100%",duration:.45,ease:"power3.out"}},{t:.3f});')
        if dark:
            self.tw(f'tl.to("#{k}h .w",{{color:"#141414",duration:.2}},{t + .15:.3f});')

    def whoosh(self, t, db=-13):
        self.fxn += 1
        self.fx(t, WH[self.fxn % 3], db)

    def drift(self, cid, t0, t1):
        s0, s1, x0, x1, y0, y1 = [(1.0, 1.05, 0, -24, 0, 0), (1.02, 1.07, 0, 0, 10, -10), (1.0, 1.05, -20, 20, 0, 0),
                                  (1.06, 1.01, 0, 0, 0, 0)][self.k % 4]
        self.cam(cid, t0, t1, s0, s1, x0, x1, y0, y1)

    def credit(self, t0, t1, text):
        self.els.append(f'<div class="clip credit" data-start="{t0:.3f}" data-duration="{t1 - t0:.3f}" '
                        f'style="z-index:{self.z}">{esc(text)}</div>')
        self.z += 1

    def srcdur(self, src):
        if src not in self.durs:
            self.durs[src] = probe_dur(self.media / src)
        return self.durs[src]

    def safe_from(self, src, frm, dur):
        d = self.srcdur(src)
        if frm + dur + .5 > d:
            print(f"  ! {src} from {frm} + {dur:.1f}s runs past its end ({d:.0f}s): moved back")
            frm = max(0.0, d - dur - .6)
        if "jNIIHKKumPE" in src and frm < 23.5 and frm + dur + .4 > 17.5:
            raise SystemExit(f"{src} {frm:.1f}-{frm + dur:.1f}s touches the AI-modified scene (18-23 s): never use it")
        return frm

    def tagfor(self, src):
        if src.startswith("broll/"):
            c = self.bcred[Path(src).stem]["credit"].replace(" (Pexels)", "")
            return f"{c} · Pexels"
        return None

    def cutv(self, src, frm, dur, crop=(0, 0, 0, 0), size=(W, H), blur=0, dark=0.0):
        vid = self.id("v")
        l, t, r, b = crop
        w, h = size
        vf = (f"crop=iw*{1 - l - r:.4f}:ih*{1 - t - b:.4f}:iw*{l:.4f}:ih*{t:.4f},scale={w}:{h}:force_original_aspect_ratio=increase,"
              f"crop={w}:{h},fps={FPS},setsar=1")
        if blur:
            vf += f",gblur=sigma={blur},eq=brightness={-dark:.2f}"
        run(["ffmpeg", "-v", "error", "-y", "-ss", f"{frm:.3f}", "-i", self.media / src, "-t", f"{dur + 0.4:.3f}", "-an",
             "-vf", vf, "-c:v", "libx264", "-crf", "16" if blur else "14", "-preset", "fast", "-pix_fmt", "yuv420p",
             self.out / f"assets/v/{vid}.mp4"])
        return f"assets/v/{vid}.mp4"

    def vlayer(self, path, t0, t1, cls=""):
        cid, vid = self.id("c"), self.id("v")
        self.els.append(f'<div class="vwrap" style="z-index:{self.z}"><div id="{cid}" class="cam"><video id="{vid}" '
                        f'class="clip {cls}" muted src="{path}" data-start="{t0:.3f}" data-duration="{t1 - t0:.3f}"></video></div></div>')
        self.z += 1
        return cid

    def photo(self, src, blur=0, dark=0.0):
        name = Path(src).stem + (f"_b{blur}" if blur else "") + ".jpg"
        dst = self.out / "assets/img" / name
        if not dst.exists():
            im = Image.open(self.media / src).convert("RGB")
            k = 2304 / im.width if im.width > 2304 else 1.0
            if blur:
                k = 960 / im.width
            im = im.resize((round(im.width * k), round(im.height * k)), Image.LANCZOS)
            if blur:
                im = im.filter(ImageFilter.GaussianBlur(blur))
                im = ImageEnhance.Brightness(im).enhance(1 - dark)
            im.save(dst, quality=90)
        return f"assets/img/{name}"

    def pcredit(self, src, tag=None):
        c = self.pcred.get(Path(src).stem, {}).get("credit", "")
        c = c.replace(" (Wikimedia Commons)", "").replace(" (Flickr)", "")
        return " · ".join(x for x in (tag, c) if x)

    def logo(self, name, box):
        """Neon wordmark or glowing crest sized to fit box (w, h). Returns (src, display width, pad)."""
        src = self.media / f"logos/{name}.png"
        im = Image.open(src)
        w = int(min(box[0], box[1] * im.width / im.height))
        pad = max(170, int(w * .2))    # the glow fades out within ~150 px: a smaller pad clips it into a visible box
        out = self.out / "assets/img" / f"lg_{name}_{w}.png"
        if not out.exists():
            if name in GLOW:
                A.glowlogo(src, out, colour=GLOW[name], width=w, pad=pad)
            else:
                A.neon(src, out, colour=NEON.get(name, (235, 235, 255)), width=w, pad=pad)
        return f"assets/img/{out.name}", w, pad

    def rimg(self, cut, colour=None):
        name = Path(cut).stem
        out = self.out / "assets/img" / f"{name}_rim.png"
        if not out.exists():
            A.rim(self.media / cut, out, colour=tuple(colour) if colour else RIM.get(name, A.GOLD))
        im = Image.open(out)
        return f"assets/img/{out.name}", im.width / im.height

    def canvas(self, t0, t1, s, inner):
        """A graphic page; with `behind`, it floats over a blurred photo or clip (depth) that drifts at its own pace."""
        b = s.get("behind")
        if b:
            if "photo" in b:
                pid, cid = self.page(t0, t1, f'<img class="full" src="{self.photo(b["photo"], 12, b.get("dark", .5))}">', ground=False)
            else:
                frm = self.safe_from(b["src"], float(b.get("from", 0)), t1 - t0)
                cid = self.vlayer(self.cutv(b["src"], frm, t1 - t0, tuple(b.get("crop", (0, 0, 0, 0))), (960, 540), 10,
                                            b.get("dark", .3)), t0, t1, "full")
            self.cam(cid, t0, t1, 1.12, 1.2, 30, -30)
            pid, cid = self.page(t0, t1, inner, ground=False, cls="glass")
        else:
            pid, cid = self.page(t0, t1, inner)
        self.drift(cid, t0, t1)
        return cid

    # ---------- page types ----------
    def p_footage(self, t0, t1, s):
        src = s["src"]
        tag = s.get("tag") or self.tagfor(src)
        frm = self.safe_from(src, float(s.get("from", 0)), t1 - t0)
        crop = tuple(s.get("crop", (0, 0, 0, 0)))
        if s.get("box"):
            cid = self.vlayer(self.cutv(src, frm, t1 - t0, crop, (960, 540), 14, .25), t0, t1, "full")
            self.cam(cid, t0, t1, 1.12, 1.2)
            cid = self.vlayer(self.cutv(src, frm, t1 - t0, crop, (1408, 792)), t0, t1, "vbox")
            self.cam(cid, t0, t1, 1.0, 1.045, 0, 0, 6, -6)
            if tag:
                self.credit(t0, t1, f"© {tag}")
        else:
            move = s.get("move") or ["push", "right", "push", "left"][self.k % 4]
            self.footage(t0, t1, src, frm, crop, move, tag, s.get("dim", 0))
        if s.get("over"):
            self.overword(t0, t1, s["over"])

    def overword(self, t0, t1, o):
        k = self.id("o")
        t = self.at(o.get("at"), t0, t1, t0 + .1)
        strike = f'<i id="{k}s" class="strike2"></i>' if o.get("strike_at") else ""
        inner = f'<div class="ow"><span id="{k}" class="ow-t">{self.mark(o["text"], k)}{strike}</span></div>'
        self.els.append(f'<div class="clip page glass" data-start="{t - .05:.3f}" data-duration="{t1 - t + .05:.3f}" '
                        f'style="z-index:{self.z}">{inner}</div>')
        self.z += 1
        self.words_in(f"#{k}", t - .05, step=.06)
        if "*" in o["text"]:
            self.wipe(k, t + .3)
        if o.get("strike_at"):
            ts = self.at(o["strike_at"], t0, t1)
            self.tw(f'tl.fromTo("#{k}s",{{scaleX:0}},{{scaleX:1,duration:.22,ease:"power3.out"}},{ts:.3f});')
            self.fx(ts, "marker_a", -3)
        self.fx(t - .05, "impact_b", -14)

    def p_photo(self, t0, t1, s):
        inner = (f'<img class="full" src="{self.photo(s["src"])}" style="object-position:{s.get("pos", "50% 50%")}">'
                 f'<div class="shade" style="opacity:{s.get("dim", .12)}"></div>')
        pid, cid = self.page(t0, t1, inner, ground=False)
        mv = s.get("move") or ["push", "left", "pull", "right"][self.k % 4]
        s0, s1, x0, x1 = {"push": (1.04, 1.13, 0, 0), "pull": (1.14, 1.05, 0, 0), "left": (1.1, 1.1, 40, -40),
                          "right": (1.1, 1.1, -40, 40)}[mv]
        self.cam(cid, t0, t1, s0, s1, x0, x1)
        self.credit(t0, t1, self.pcredit(s["src"], s.get("tag")))

    def p_card(self, t0, t1, s):
        k = self.id("k")
        value = str(s["value"])
        big = 150 if len(value) <= 11 else 120 if len(value) <= 15 else 96
        head = ""
        if s.get("logo"):
            head += f'<img src="{self.img(self.media / f"logos/{s["logo"]}.png")}">'
        if s.get("head"):
            head += f'<span>{esc(s["head"])}</span>'
        sub = s.get("sub")
        inner = (f'<div class="cwrap"><div id="{k}" class="card mcard2">'
                 + (f'<div class="mc-head">{head}</div>' if head else "")
                 + f'<div class="mc-big" style="font-size:{big}px;margin-top:{40 if head else 0}px"><span class="hl"><i id="{k}x"></i><b>{esc(value)}</b></span></div>'
                 + (f'<div id="{k}s" class="mc-sub">{self.mark(sub, k + "s")}</div>' if sub else "") + "</div></div>")
        self.canvas(t0, t1, s, inner)
        ry = -22 if self.k % 2 else 22
        self.tw(f'tl.fromTo("#{k}",{{opacity:0,y:90,rotationY:{ry},rotationX:8}},{{opacity:1,y:0,rotationY:{ry / 3:.1f},rotationX:3,duration:.7,ease:"expo.out"}},{t0 + .02:.3f});')
        self.tw(f'tl.to("#{k}",{{rotationY:{ry / 8:.1f},rotationX:1,duration:{max(.2, t1 - t0 - .75):.3f},ease:"none"}},{t0 + .72:.3f});')
        th = self.at(s.get("hl_at"), t0, t1, t0 + .3)
        self.tw(f'tl.fromTo("#{k}x",{{scaleX:0}},{{scaleX:1,duration:.4,ease:"power3.out"}},{th:.3f});')
        if sub:
            ts = self.at(s.get("sub_at"), t0, t1, min(t0 + .55, t1 - .3))
            self.tw(f'tl.fromTo("#{k}s",{{opacity:0,filter:"blur(8px)"}},{{opacity:1,filter:"blur(0px)",duration:.2}},{ts:.3f});')
            if "*" in sub:
                self.wipe(k + "s", ts + .2, dark=False)
        self.fx(t0, "paper_a" if self.k % 2 else "paper_b", -6)

    def p_badges(self, t0, t1, s):
        items, word = s["items"], s.get("word")
        n = len(items)
        bw, bh = {1: (820, 420), 2: (600, 340), 3: (440, 300), 4: (340, 260), 5: (280, 230)}[n]
        k = self.id("b")
        row = []
        for i, it in enumerate(items):
            src, w, pad = self.logo(it["logo"], (bw, bh))
            lab = f'<span id="{k}{i}l">{esc(it["t"])}</span>' if it.get("t") else ""
            row.append(f'<div id="{k}{i}" class="bdg"><div class="bdg-i" style="height:{bh}px;align-items:center"><img id="{k}{i}g" src="{src}" style="width:{w + 2 * pad}px;'
                       f'margin:-{pad}px"><i id="{k}{i}x" class="slash"></i></div>{lab}</div>')
        title = f'<div id="{k}t" class="btitle">{self.mark(s["title"], k + "t")}</div>' if s.get("title") else ""
        inner = (title + f'<div class="brow" style="padding-bottom:{170 if word else 0}px;padding-top:{120 if title else 0}px">'
                 + "".join(row) + "</div>" + (f'<div id="{k}w" class="bword">{self.mark(word, k + "w")}</div>' if word else ""))
        self.canvas(t0, t1, s, inner)
        if title:
            self.words_in(f"#{k}t", t0 + .05, step=.05)
        for i, it in enumerate(items):
            ta = self.at(it.get("a"), t0, t1, t0 + .05 + i * .14)
            self.flicker(f"#{k}{i}", ta)
            if i < 3:
                self.fx(ta, "pop_a", -4)
            if it.get("x_at"):
                tx = self.at(it["x_at"], t0, t1)
                self.tw(f'tl.to("#{k}{i}g",{{filter:"grayscale(1) brightness(.45)",duration:.25}},{tx:.3f});')
                self.tw(f'tl.fromTo("#{k}{i}x",{{scaleX:0,rotation:-14}},{{scaleX:1,rotation:-14,duration:.25,ease:"power3.out"}},{tx:.3f});')
                self.fx(tx, "marker_a", -5)
        if word:
            tw_ = self.at(s.get("word_at"), t0, t1, t0 + .5)
            self.words_in(f"#{k}w", tw_ - .1, step=.06)
            if "*" in word:
                self.wipe(k + "w", tw_ + .25)

    def hero(self, hero, k):
        if not hero:
            return ""
        if "cut" in hero:
            src, asp = self.rimg(hero["cut"], hero.get("colour"))
            h = hero.get("h", 1100)
            return f'<img id="{k}p" class="abs" src="{src}" style="right:{hero.get("right", -330)}px;bottom:-40px;height:{h}px">'
        if "photo" in hero:
            return (f'<div id="{k}p" class="print"><img src="{self.photo(hero["photo"])}" style="object-position:{hero.get("pos", "50% 50%")}"></div>')
        src, w, pad = self.logo(hero["logo"], (560, 360))
        return f'<img id="{k}p" class="abs" src="{src}" style="right:{150 - pad}px;top:{360 - pad}px;width:{w + 2 * pad}px">'

    def p_headline(self, t0, t1, s):
        k = self.id("h")
        hl = s["headline"]
        n = len(hl.replace("*", ""))
        hero = s.get("hero")
        fs = (92 if n <= 34 else 80 if n <= 56 else 68 if n <= 80 else 58) - (6 if hero else 0)
        inner = (f'<div id="{k}" class="hdl" style="width:{1020 if hero else 1540}px;left:{130 if hero else 190}px">'
                 f'<div class="hd-out">{esc(s["outlet"].upper())}</div><div id="{k}r" class="hd-rule" style="width:{820 if hero else 1100}px"></div>'
                 f'<div class="hd-date">{esc(s.get("date", ""))}</div><div class="hd-t" style="font-size:{fs}px">{self.mark(hl, k)}</div></div>'
                 + self.hero(hero, k))
        self.canvas(t0, t1, s, inner)
        self.tw(f'tl.fromTo("#{k} .hd-out",{{opacity:0,y:20}},{{opacity:1,y:0,duration:.4,ease:"expo.out"}},{t0 + .03:.3f});')
        self.tw(f'tl.fromTo("#{k}r",{{scaleX:0}},{{scaleX:1,duration:.5,ease:"power3.out"}},{t0 + .15:.3f});')
        self.tw(f'tl.fromTo("#{k} .hd-date",{{opacity:0}},{{opacity:1,duration:.3}},{t0 + .3:.3f});')
        self.words_in(f"#{k} .hd-t", t0 + .25, step=min(.06, 1.2 / max(1, len(hl.split()))))
        if hero:
            if "cut" in hero:
                self.tw(f'tl.fromTo("#{k}p",{{x:240,opacity:0,filter:"brightness(.2)"}},{{x:0,opacity:1,filter:"brightness(1)",duration:.9,ease:"expo.out"}},{t0 + .05:.3f});')
            elif "photo" in hero:
                self.tw(f'tl.fromTo("#{k}p",{{opacity:0,y:120,rotation:9}},{{opacity:1,y:0,rotation:3,duration:.7,ease:"expo.out"}},{t0 + .1:.3f});')
            else:
                self.flicker(f"#{k}p", t0 + .1)
        tm = self.at(s.get("mark_at"), t0, t1, t0 + .9)
        self.wipe(k, tm)
        self.fx(t0, "paper_b", -6)
        self.fx(tm, "marker_a", -4)

    def p_profile(self, t0, t1, s):
        k = self.id("f")
        src, asp = self.rimg(s["cut"], s.get("colour"))
        right = s.get("side", "right") == "right"
        pos = "right:-300px" if right else "left:-300px"
        cpos = "left:130px" if right else "left:auto;right:130px"
        inner = (f'<img id="{k}p" class="abs" src="{src}" style="{pos};bottom:-20px;height:1180px">'
                 f'<div class="persp"><div id="{k}" class="card pcard" style="{cpos}">'
                 f'<div class="pf-lab"><i></i>{esc(s.get("label", "PROFILE"))}</div>'
                 f'<div class="pf-name">{self.mark(s["name"], k)}</div>'
                 f'<div class="pf-l">{esc(s.get("role", ""))}</div><div class="pf-l2">{esc(s.get("sub", ""))}</div></div></div>')
        self.canvas(t0, t1, s, inner)
        self.tw(f'tl.fromTo("#{k}p",{{x:{260 if right else -260},opacity:0}},{{x:0,opacity:1,duration:.9,ease:"expo.out"}},{t0 + .02:.3f});')
        self.tw(f'tl.fromTo("#{k}",{{opacity:0,y:80,rotationY:{-20 if right else 20}}},{{opacity:1,y:0,rotationY:{-6 if right else 6},duration:.7,ease:"expo.out"}},{t0 + .2:.3f});')
        self.wipe(k, self.at(s.get("mark_at"), t0, t1, t0 + .6), dark=False)
        self.fx(t0, "impact_b", -14)
        self.fx(t0 + .2, "paper_b", -8)

    def p_lineup(self, t0, t1, s):
        ppl = s["people"]
        n = len(ppl)
        k = self.id("l")
        heights = [1020, 1100, 1050, 1120, 1060][:n]
        span = min(1500, 380 * (n - 1)) if n > 1 else 0
        out = []
        for i, p in enumerate(ppl):
            src, asp = self.rimg(p["cut"], p.get("colour"))
            h = p.get("h", heights[i])     # a close-cropped cut-out needs a smaller height to match the others
            cx = 960 - span / 2 + (span / (n - 1) * i if n > 1 else 0)
            w = h * asp
            out.append(f'<img id="{k}{i}" class="abs" src="{src}" style="left:{cx - w / 2:.0f}px;bottom:-90px;height:{h}px;z-index:{10 - abs(i - n // 2)}">')
            if p.get("name"):
                out.append(f'<div id="{k}{i}n" class="ltag" style="left:{cx - 170:.0f}px">{esc(p["name"])}</div>')
        title = f'<div id="{k}t" class="ltitle">{self.mark(s["title"], k + "t")}</div>' if s.get("title") else ""
        self.canvas(t0, t1, s, "".join(out) + title)
        for i, p in enumerate(ppl):
            ta = self.at(p.get("a"), t0, t1, t0 + .03 + i * .16)
            self.tw(f'tl.fromTo("#{k}{i}",{{y:140,opacity:0,filter:"brightness(.15)"}},{{y:0,opacity:1,filter:"brightness(1)",duration:.75,ease:"expo.out"}},{ta:.3f});')
            if p.get("name"):
                self.tw(f'tl.fromTo("#{k}{i}n",{{opacity:0,y:20}},{{opacity:1,y:0,duration:.3,ease:"expo.out"}},{ta + .3:.3f});')
            if i < 3:
                self.whoosh(ta, -15)
        if title:
            tt = self.at(s.get("title_at"), t0, t1, t0 + .15)
            self.words_in(f"#{k}t", tt, step=.05)
            if "*" in s["title"]:
                self.wipe(k + "t", tt + .35)

    def p_bars(self, t0, t1, s):
        k = self.id("r")
        items = s["items"]
        n = len(items)
        band = s.get("band")
        vmax = max([float(i["v"]) for i in items] + ([float(band.get("v", band.get("to", 0)))] if band else []))
        sc = 470 / vmax
        cw, gap = 340, (180 if n == 2 else 110)
        x0 = 960 - (n * cw + (n - 1) * gap) / 2
        pre, suf = s.get("prefix", ""), s.get("suffix", "")
        cols = []
        for i, it in enumerate(items):
            h = max(6, float(it["v"]) * sc)
            tone = "grey" if it.get("tone") == "muted" else "gold"
            note = f'<div class="bar-n">{esc(it["note"])}</div>' if it.get("note") else ""
            cols.append(f'<div class="bar-col" style="left:{x0 + i * (cw + gap):.0f}px;width:{cw}px"><div id="{k}{i}v" class="bar-v">{esc(pre)}{num(it["v"])}{esc(suf)}</div>'
                        f'<div class="bar-track"><div id="{k}{i}" class="bar {tone}" style="height:{h:.0f}px"></div></div>'
                        f'<div id="{k}{i}l" class="bar-y">{esc(it["t"])}</div>{note}</div>')
        bandh = ""
        if band:
            lo = float(band.get("from", band.get("v")))
            hi = float(band.get("to", band.get("v")))
            y1 = 220 + 90 + 500 - hi * sc
            hh = max(4, (hi - lo) * sc)
            bandh = (f'<div id="{k}b" class="band" style="top:{y1:.0f}px;height:{hh:.0f}px;left:{x0 - 60:.0f}px;width:{n * cw + (n - 1) * gap + 120:.0f}px">'
                     f'<span>{esc(band["t"])}</span></div>')
        inner = f'<div class="dots"></div><div id="{k}t" class="ch-t">{self.mark(s["title"], k + "t")}</div>' + "".join(cols) + bandh
        self.canvas(t0, t1, s, inner)
        self.words_in(f"#{k}t", t0 + .03, step=.04)
        for i, it in enumerate(items):
            ta = self.at(it.get("a"), t0, t1, t0 + .25 + i * .45)
            self.tw(f'tl.fromTo("#{k}{i}",{{scaleY:0}},{{scaleY:1,duration:.7,ease:"expo.out"}},{ta:.3f});')
            self.tw(f'tl.fromTo("#{k}{i}v,#{k}{i}l",{{opacity:0}},{{opacity:1,duration:.25}},{ta + .3:.3f});')
            if i < 2:
                self.fx(ta, "tick_a", -12)
        if band:
            tb = self.at(band.get("a"), t0, t1, t0 + .4)
            self.tw(f'tl.fromTo("#{k}b",{{opacity:0,scaleX:0}},{{opacity:1,scaleX:1,duration:.45,ease:"power3.out"}},{tb:.3f});')
        if "*" in s["title"]:
            self.wipe(k + "t", t0 + .5)
        self.whoosh(t0, -13)

    def p_tiles(self, t0, t1, s):
        k = self.id("t")
        items = [i if isinstance(i, dict) else {"t": i} for i in s["items"]]
        tw_ = int(min(250, (1720 - (len(items) - 1) * 28) / len(items)))
        tiles = "".join(f'<div class="tile {k}T" id="{k}{i}" style="width:{tw_}px;flex-direction:column">{esc(it["t"])}'
                        + (f'<small>{esc(it["sub"])}</small>' if it.get("sub") else "") + "</div>" for i, it in enumerate(items))
        inner = f'<div class="seasons"><div id="{k}l" class="ss-t">{self.mark(s["label"], k + "l")}</div><div class="tiles">{tiles}</div></div>'
        self.canvas(t0, t1, s, inner)
        self.tw(f'tl.fromTo(".{k}T",{{opacity:0,y:40}},{{opacity:1,y:0,duration:.35,stagger:.05,ease:"expo.out"}},{t0 + .02:.3f});')
        tf = self.at(s.get("fill_at"), t0, t1, t0 + .5)
        for i, it in enumerate(items):
            if it.get("hot", True):
                self.tw(f'tl.to("#{k}{i}",{{backgroundColor:"{GOLD}",color:"#141414",borderColor:"{GOLD}",boxShadow:"0 0 40px rgba(217,168,69,.55)",duration:.15}},{tf + i * .12:.3f});')
        self.words_in(f"#{k}l", tf - .1)
        self.fx(tf, "tick_a", -10)

    def p_span(self, t0, t1, s):
        k = self.id("s")
        inner = (f'<div id="{k}l" class="sp-l">{self.mark(s["label"], k + "l")}</div>'
                 f'<div class="sp-track"><div id="{k}f" class="sp-fill"></div></div>'
                 f'<div class="sp-y" style="left:260px">{esc(s["start"])}</div><div class="sp-y" style="right:260px">{esc(s["end"])}</div>')
        self.canvas(t0, t1, s, inner)
        tf = self.at(s.get("fill_at"), t0, t1, t0 + .3)
        self.tw(f'tl.fromTo(".sp-track",{{opacity:0}},{{opacity:1,duration:.3}},{t0 + .02:.3f});')
        self.tw(f'tl.fromTo("#{k}f",{{scaleX:0}},{{scaleX:1,duration:{min(1.6, t1 - tf - .1):.2f},ease:"power2.inOut"}},{tf:.3f});')
        self.words_in(f"#{k}l", tf, step=.06)
        if "*" in s["label"]:
            self.wipe(k + "l", tf + .5)
        self.whoosh(t0, -14)

    def p_ring(self, t0, t1, s):
        k = self.id("g")
        R, C = 220, 2 * math.pi * 220
        side = ""
        if s.get("logo"):
            src, w, pad = self.logo(s["logo"], (420, 200))
            side += f'<img src="{src}" style="width:{w + 2 * pad}px;margin:-{pad}px">'
        side += f'<div class="rs-t rs-t2">{self.mark(s.get("text", ""), k + "x")}</div>'
        stamp = f'<div id="{k}st" class="stamp">{esc(s["stamp"])}</div>' if s.get("stamp") else ""
        inner = (f'<svg class="abs" width="1920" height="1080"><circle cx="760" cy="540" r="{R}" class="ring-t"/>'
                 f'<circle id="{k}r" cx="760" cy="540" r="{R}" class="ring" transform="rotate(-90 760 540)" '
                 f'style="stroke-dasharray:{C:.1f};stroke-dashoffset:{C:.1f}"/></svg>'
                 f'<div class="ring-n"><span id="{k}n">0</span>%</div><div id="{k}s" class="ring-side" style="top:{390 if s.get("logo") else 440}px">{side}</div>{stamp}')
        self.canvas(t0, t1, s, inner)
        v = float(s["value"])
        tc = self.at(s.get("count_at"), t0, t1, t0 + .1)
        self.tw(f'tl.to("#{k}r",{{strokeDashoffset:{C * (1 - v / 100):.1f},duration:1.1,ease:"power2.out"}},{tc:.3f});')
        self.tw(f'tl.fromTo("#{k}n",{{innerText:0}},{{innerText:{v:g},snap:{{innerText:1}},duration:1.1,ease:"power2.out"}},{tc:.3f});')
        self.tw(f'tl.fromTo("#{k}s",{{opacity:0,x:40}},{{opacity:1,x:0,duration:.5,ease:"expo.out"}},{t0 + .1:.3f});')
        self.fx(tc, "tick_a", -12)
        if "*" in s.get("text", ""):
            self.wipe(k + "x", self.at(s.get("text_at"), t0, t1, tc + .9))
        if stamp:
            ts = self.at(s.get("stamp_at"), t0, t1, t0 + 1.2)
            self.tw(f'tl.fromTo("#{k}st",{{opacity:0,scale:1.9,rotation:-14}},{{opacity:1,scale:1,rotation:-8,duration:.22,ease:"power4.out"}},{ts:.3f});')
            self.fx(ts, "impact_a", -12)

    def p_word(self, t0, t1, s):
        k = self.id("w")
        text = s["text"]
        fs = 220 if len(text) <= 9 else 160 if len(text) <= 16 else 112
        strike = f'<i id="{k}s" class="strike2"></i>' if s.get("strike_at") else ""
        sub = f'<div id="{k}u" class="ww-s">{self.mark(s["sub"], k + "u")}</div>' if s.get("sub") else ""
        inner = f'<div class="ww"><span id="{k}" class="ww-t" style="font-size:{fs}px">{self.mark(text, k)}{strike}</span>{sub}</div>'
        self.canvas(t0, t1, s, inner)
        t = self.at(s.get("at"), t0, t1, t0 + .05)
        self.words_in(f"#{k}", t, step=.07)
        if "*" in text:
            self.wipe(k, t + .3)
        if sub:
            self.tw(f'tl.fromTo("#{k}u",{{opacity:0}},{{opacity:1,duration:.3}},{t + .4:.3f});')
        if s.get("strike_at"):
            ts = self.at(s["strike_at"], t0, t1)
            self.tw(f'tl.fromTo("#{k}s",{{scaleX:0}},{{scaleX:1,duration:.22,ease:"power3.out"}},{ts:.3f});')
            self.tw(f'tl.to("#{k} .w",{{opacity:.55,duration:.3}},{ts + .1:.3f});')
            self.fx(ts, "marker_a", -3)
        self.fx(t, "impact_b", -13)

    def p_wop(self, t0, t1, s):
        k = self.id("p")
        src, asp = self.rimg(s["cut"], s.get("colour"))
        right = s.get("side", "right") == "right"
        word = s["word"]
        fs = 170 if len(word) <= 10 else 120 if len(word) <= 18 else 96
        inner = (f'<img id="{k}p" class="abs" src="{src}" style="{"right" if right else "left"}:-280px;bottom:-30px;height:1160px">'
                 f'<div class="wp" style="{"left:150px" if right else "right:150px;text-align:right"}"><span id="{k}" style="font-size:{fs}px">{self.mark(word, k)}</span></div>')
        self.canvas(t0, t1, s, inner)
        b0 = .12 if s.get("dark") else .3
        self.tw(f'tl.fromTo("#{k}p",{{x:{200 if right else -200},opacity:0,filter:"brightness({b0})"}},{{x:0,opacity:1,filter:"brightness({.35 if s.get("dark") else 1})",duration:.9,ease:"expo.out"}},{t0 + .02:.3f});')
        tw_ = self.at(s.get("word_at"), t0, t1, t0 + .3)
        self.words_in(f"#{k}", tw_ - .1, step=.06)
        if "*" in word:
            self.wipe(k, tw_ + .2)
        self.whoosh(t0, -14)

    def p_quote(self, t0, t1, s):
        k = self.id("q")
        hero = ""
        if s.get("cut"):
            src, asp = self.rimg(s["cut"], s.get("colour"))
            hero = f'<img id="{k}p" class="abs" src="{src}" style="{s.get("side", "right")}:-320px;bottom:-30px;height:1120px">'
        left = s.get("side", "right") == "left"
        qpos = "right:120px" if (hero and left) else ("left:120px" if hero else "left:260px")
        inner = (hero + f'<div class="persp"><div id="{k}" class="card qcard" style="{qpos}"><div class="q-m">“</div>'
                 f'<div class="q-t">{self.mark(s["text"], k)}</div><div class="q-w">{esc(s.get("who", ""))}</div></div></div>')
        self.canvas(t0, t1, s, inner)
        if hero:
            self.tw(f'tl.fromTo("#{k}p",{{opacity:0,y:80,filter:"brightness(.2)"}},{{opacity:1,y:0,filter:"brightness(1)",duration:.8,ease:"expo.out"}},{t0 + .02:.3f});')
        self.tw(f'tl.fromTo("#{k}",{{opacity:0,y:90,rotationX:12}},{{opacity:1,y:0,rotationX:2,duration:.7,ease:"expo.out"}},{t0 + .1:.3f});')
        self.wipe(k, self.at(s.get("mark_at"), t0, t1, t0 + .8), dark=False)
        self.fx(t0 + .1, "paper_a", -7)

    def p_slips(self, t0, t1, s):
        k = self.id("y")
        items = s["items"]
        title = f'<div id="{k}t" class="btitle">{self.mark(s["title"], k + "t")}</div>' if s.get("title") else ""
        sl = "".join(f'<div id="{k}{i}" class="card slip" style="transform:rotate({(-1.5, 1.2, -0.8, 1.6, -1.1)[i % 5]}deg)">'
                     f'{self.mark(it["t"], f"{k}{i}")}</div>' for i, it in enumerate(items))
        fs = 72 if len(items) <= 3 else 54
        inner = title + f'<div class="slips" style="font-size:{fs}px;padding-top:{100 if title else 0}px">{sl}</div>'
        self.canvas(t0, t1, s, inner)
        if title:
            self.words_in(f"#{k}t", t0 + .03, step=.05)
        for i, it in enumerate(items):
            ta = self.at(it.get("a"), t0, t1, t0 + .1 + i * .35)
            self.tw(f'tl.fromTo("#{k}{i}",{{opacity:0,y:-60,scale:1.06}},{{opacity:1,y:0,scale:1,duration:.4,ease:"expo.out"}},{ta:.3f});')
            if "*" in it["t"]:
                self.wipe(f"{k}{i}", ta + .25, dark=False)
            self.fx(ta, "paper_a" if i % 2 else "paper_b", -9)

    def p_chapter(self, t0, t1, s):
        k = self.id("d")
        n = int(s["n"])
        cards = "".join(f'<div class="dcard" id="{k}{i}"><b>0{i + 1}</b><span>Decision</span></div>' for i in range(5))
        inner = f'<div class="dcards">{cards}</div><div id="{k}t" class="d-title" style="font-size:{76 if len(s["title"]) <= 46 else 64}px">{self.mark(s["title"], k + "t")}</div>'
        self.canvas(t0, t1, s, inner)
        self.tw(f'tl.fromTo("#{k}0,#{k}1,#{k}2,#{k}3,#{k}4",{{opacity:0,y:120}},{{opacity:1,y:0,duration:.4,stagger:.05,ease:"expo.out"}},{t0 + .02:.3f});')
        others = ",".join(f"#{k}{i}" for i in range(5) if i != n - 1)
        done = [f"#{k}{i}" for i in range(n - 1)]
        self.tw(f'tl.to("{others}",{{opacity:.28,duration:.3}},{t0 + .45:.3f});')
        if done:
            self.tw(f'tl.to("{",".join(done)}",{{borderColor:"rgba(217,168,69,.5)",duration:.3}},{t0 + .45:.3f});')
        self.tw(f'tl.to("#{k}{n - 1}",{{y:-70,scale:1.22,borderColor:"{GOLD}",boxShadow:"0 0 60px rgba(217,168,69,.5)",duration:.6,ease:"expo.out"}},{t0 + .45:.3f});')
        tt = t0 + .75
        self.words_in(f"#{k}t", tt, step=.05)
        self.wipe(k + "t", tt + .5)
        self.whoosh(t0, -9)
        self.fx(t0 + .45, "impact_b", -12)

    def p_table(self, t0, t1, s):
        k = self.id("tb")
        cols = s["cols"]
        tmpl = " ".join(c.get("w", "1fr") for c in cols)
        head = "".join(f'<div style="text-align:{c.get("align", "left")}">{esc(c["t"])}</div>' for c in cols)
        rows = ""
        for i, r in enumerate(s["rows"]):
            cls = "trow" + (" tgold" if r.get("tone") == "gold" else "") + (" ttot" if r.get("total") else "")
            rows += (f'<div id="{k}{i}" class="{cls}" style="grid-template-columns:{tmpl}"><i id="{k}{i}h" class="trh"></i>'
                     + "".join(f'<div style="text-align:{cols[j].get("align", "left")}">{esc(c)}</div>' for j, c in enumerate(r["c"])) + "</div>")
        src = f'<div class="tsrc">{esc(s["source"])}</div>' if s.get("source") else ""
        inner = (f'<div class="cwrap"><div id="{k}" class="card tcard"><div class="t-t">{esc(s["title"])}</div>'
                 f'<div class="trow thead" style="grid-template-columns:{tmpl}">{head}</div>{rows}{src}</div></div>')
        self.canvas(t0, t1, s, inner)
        self.tw(f'tl.fromTo("#{k}",{{opacity:0,y:80,rotationX:10}},{{opacity:1,y:0,rotationX:2,duration:.7,ease:"expo.out"}},{t0 + .02:.3f});')
        for i, r in enumerate(s["rows"]):
            ta = self.at(r.get("a"), t0, t1, t0 + .35 + i * .3)
            self.tw(f'tl.fromTo("#{k}{i}",{{opacity:0,x:-30}},{{opacity:1,x:0,duration:.35,ease:"expo.out"}},{ta:.3f});')
            if r.get("hl_at"):
                th = self.at(r["hl_at"], t0, t1)
                self.tw(f'tl.fromTo("#{k}{i}h",{{scaleX:0}},{{scaleX:1,duration:.4,ease:"power3.out"}},{th:.3f});')
                self.fx(th, "marker_a", -7)
        self.fx(t0, "paper_a", -6)

    def p_flip(self, t0, t1, s):
        k = self.id("fl")
        inner = (f'<div class="flip"><span id="{k}a">{esc(s["from"])}</span><span id="{k}b">{esc(s["to"])}</span></div>'
                 + (f'<div class="flip-s">{esc(s["sub"])}</div>' if s.get("sub") else ""))
        self.canvas(t0, t1, s, inner)
        tt = self.at(s.get("to_at"), t0, t1, t0 + .4)
        self.tw(f'tl.fromTo("#{k}a",{{opacity:0,y:60}},{{opacity:1,y:0,duration:.3,ease:"expo.out"}},{t0 + .02:.3f});')
        self.tw(f'tl.to("#{k}a",{{opacity:0,y:-160,filter:"blur(10px)",duration:.35,ease:"power3.in"}},{tt - .15:.3f});')
        self.tw(f'tl.fromTo("#{k}b",{{opacity:0,y:200,filter:"blur(10px)"}},{{opacity:1,y:0,filter:"blur(0px)",duration:.45,ease:"expo.out"}},{tt + .1:.3f});')
        self.tw(f'tl.fromTo("#{k}b",{{color:"#f4f1ea"}},{{color:"{GOLD}",duration:.3}},{tt + .4:.3f});')
        self.whoosh(tt - .15, -10)

    def p_eras(self, t0, t1, s):
        k = self.id("e")
        y0, y1 = float(s["start"]), float(s["end"])
        L, Wd = 200, 1520
        x = lambda y: L + (float(y) - y0) / (y1 - y0) * Wd   # noqa: E731
        segs, ticks = [], {y0, y1}
        for i, it in enumerate(s["items"]):
            a, b = x(it["from"]), x(it["to"])
            ticks |= {float(it["from"]), float(it["to"])}
            tone = {"muted": "#8d8a84", "red": GOLD, "gold": GOLD}.get(it.get("tone", "gold"), GOLD)
            lg = ""
            if it.get("logo"):
                src, w, pad = self.logo(it["logo"], (min(300, max(170, b - a - 20)), 140))
                lg = f'<img src="{src}" style="width:{w + 2 * pad}px;margin:-{pad}px">'
            segs.append(f'<div id="{k}{i}" class="era" style="left:{a:.0f}px;width:{b - a - 6:.0f}px;background:{tone}"></div>'
                        f'<div id="{k}{i}g" class="era-g" style="left:{a:.0f}px;width:{b - a:.0f}px">{lg}<span>{esc(it.get("t", ""))}</span></div>')
        kept = []
        for y in sorted(ticks):              # labels closer than 110 px would print over each other
            if kept and x(y) - x(kept[-1]) < 110:
                continue
            kept.append(y)
        tk = "".join(f'<div class="era-y" style="left:{x(y) - 60:.0f}px">{int(y)}</div>' for y in kept)
        inner = f'<div id="{k}t" class="ch-t">{self.mark(s["title"], k + "t")}</div><div class="era-track"></div>' + "".join(segs) + tk
        self.canvas(t0, t1, s, inner)
        self.words_in(f"#{k}t", t0 + .03, step=.04)
        if "*" in s["title"]:
            self.wipe(k + "t", t0 + .45)
        for i, it in enumerate(s["items"]):
            ta = self.at(it.get("a"), t0, t1, t0 + .3 + i * .4)
            self.tw(f'tl.fromTo("#{k}{i}",{{scaleX:0}},{{scaleX:1,duration:.5,ease:"power3.out"}},{ta:.3f});')
            self.tw(f'tl.fromTo("#{k}{i}g",{{opacity:0,y:20}},{{opacity:1,y:0,duration:.35,ease:"expo.out"}},{ta + .15:.3f});')
            if i < 3:
                self.fx(ta, "tick_a", -12)

    # ---------- outro ----------
    def outro(self, t0, dur=9.0):
        self.t_out = t0
        extra = ('<div class="subrow"><div id="olk" class="subbtn">LIKE</div><div id="osb" class="subbtn sb">SUBSCRIBE</div></div>')
        self.ident(t0, dur, extra)
        self.tw(f'tl.fromTo("#olk,#osb",{{opacity:0,y:50}},{{opacity:1,y:0,duration:.45,stagger:.15,ease:"expo.out"}},{t0 + 2.5:.3f});')
        self.tw(f'tl.fromTo("#osb",{{scale:1}},{{keyframes:[{{scale:.9,duration:.08}},{{scale:1.06,duration:.12}},{{scale:1,duration:.15}}]}},{t0 + 3.6:.3f});')
        self.tw(f'tl.to("#osb",{{backgroundColor:"#f4f1ea",color:"#141414",duration:.15}},{t0 + 3.68:.3f});')
        self.fx(t0 + 2.5, "pop_a", -2)
        self.fx(t0 + 3.6, "tick_a", -6)

    # ---------- episode ----------
    def build(self):
        Hook.build(self)
        shots = self.spec["shots"]
        t, starts, prev = self.end, [], self.end
        for i, s in enumerate(shots):
            ts = t if i == 0 else self.w.at(s["at"], prev) - .04
            if starts and ts <= starts[-1] + .3:
                raise SystemExit(f"shot {i} ({s['at']!r}) starts {ts:.2f}s, too close to the one before ({starts[-1]:.2f}s)")
            starts.append(ts)
            prev = ts + .04
        last = self.w.words[-1]["e"]
        t_out = round(last + self.spec.get("tail", .9), 3)
        ends = starts[1:] + [t_out]
        for i, (s, a, b) in enumerate(zip(shots, starts, ends)):
            if self.until and a > self.until:
                self.end = a
                return self
            self.k = i
            p = s.get("p", "footage")
            getattr(self, f"p_{p}")(a, b, s)
        self.outro(t_out)
        return self

    def mix(self):
        """Voice; hook bed then one bed per act (side-chain ducked under the voice); effects; theme twice."""
        end, tid = self.end, self.t_ident
        tout = getattr(self, "t_out", None)
        sfx_dir = CH / "media/sfx2"
        ref = lufs(self.proj / "music/bed_a.mp3")
        ins = ["-i", self.proj / "vo/vo.wav", "-i", self.proj / "music/bed_a.mp3", "-i", CH / "media/theme/theme_short.mp3"]
        fl = [f"[0:a]atrim=0:{end:.3f},aresample=48000,pan=stereo|c0=c0|c1=c0,apad=whole_dur={end:.3f},asplit=2[vo][key]",
              f"[1:a]aresample=48000,volume=-17dB,afade=t=in:d=0.4,afade=t=out:st={tid - .5:.3f}:d=0.5,atrim=0:{tid:.3f}[b0]",
              f"[2:a]aresample=48000,volume=-6dB,adelay={int(tid * 1000)}|{int(tid * 1000)}[th1]"]
        beds, n = ["[b0]"], 3
        acts = self.spec.get("beds", [])
        for j, b in enumerate(acts):
            s0 = self.w.at(b["at"], 0) - .6 if isinstance(b["at"], str) else float(b["at"])
            s1 = (self.w.at(acts[j + 1]["at"], 0) - .6) if j + 1 < len(acts) else (tout or end)
            if s0 >= end:
                break
            s1 = min(s1, end)
            f = self.proj / "music" / b["file"]
            gain = ref - lufs(f) - 17 + b.get("db", 0)
            ln = s1 - s0 + 1.0
            ins += ["-i", f]
            fl.append(f"[{n}:a]aresample=48000,volume={gain:.1f}dB,atrim=0:{ln:.3f},afade=t=in:d=0.8,"
                      f"afade=t=out:st={ln - 1.4:.3f}:d=1.4,adelay={int(s0 * 1000)}|{int(s0 * 1000)}[b{n}]")
            beds.append(f"[b{n}]")
            n += 1
        labels = ["[vo]", "[bed]", "[th1]"]
        if tout and tout < end:
            ins += ["-i", CH / "media/theme/theme_short.mp3"]
            fl.append(f"[{n}:a]aresample=48000,volume=-6dB,adelay={int(tout * 1000)}|{int(tout * 1000)}[th2]")
            labels.append("[th2]")
            n += 1
            ins += ["-i", self.proj / "music/bed_a.mp3"]
            tb = tout + 3.4
            fl.append(f"[{n}:a]aresample=48000,volume=-20dB,atrim=0:{end - tb:.3f},afade=t=in:d=1.0,adelay={int(tb * 1000)}|{int(tb * 1000)}[b{n}]")
            beds.append(f"[b{n}]")
            n += 1
        fl.append(f"{''.join(beds)}amix=inputs={len(beds)}:normalize=0:duration=longest[bedr]")
        fl.append("[bedr][key]sidechaincompress=threshold=0.03:ratio=4:attack=40:release=450:makeup=1[bed]")
        for i, (t, name, db) in enumerate(self.sfx_list()):
            ins += ["-i", sfx_dir / f"{name}.mp3"]
            norm = "loudnorm=I=-20:TP=-2," if name == "pop_a" else ""
            fl.append(f"[{n}:a]aresample=48000,{norm}volume={db - 6:.1f}dB,adelay={int(max(0, t) * 1000)}|{int(max(0, t) * 1000)}[s{i}]")
            labels.append(f"[s{i}]")
            n += 1
        fl.append(f"{''.join(labels)}amix=inputs={len(labels)}:normalize=0:duration=longest,apad,atrim=0:{end:.3f},"
                  f"afade=t=out:st={end - .6:.3f}:d=0.6[pre]")
        fl.append("[pre]loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000[out]")
        out = self.out / "assets/a/mix.wav"
        script = self.out / "mix_filter.txt"
        script.write_text(";\n".join(fl))
        run(["ffmpeg", "-v", "error", "-y", *ins, "-filter_complex_script", script, "-map", "[out]", "-ac", "2", out])
        return out

    def sfx_list(self):
        """Effects in time order, at most one every 0.25 s (a dense run of pages would stack them into noise)."""
        out, last = [], -9
        for t, name, db in sorted(self.sfx):
            if t - last >= .25:
                out.append((t, name, db))
                last = t
        return out

    CSS2 = f"""
.page.glass{{background:none}}
video.full{{object-fit:cover}}
video.vbox{{inset:auto;left:256px;top:144px;width:1408px;height:792px;border-radius:16px;box-shadow:0 40px 90px rgba(0,0,0,.65),0 0 0 2px rgba(217,168,69,.55)}}
.cwrap{{position:absolute;inset:0;display:flex;align-items:center;justify-content:center;perspective:1800px}}
.mcard2{{position:relative;min-width:1080px;padding:56px 76px 60px}}
.rs-t2{{margin-top:26px}}
.ow{{position:absolute;left:0;right:0;top:0;bottom:0;display:flex;align-items:center;justify-content:center}}
.ow-t{{position:relative;font:900 170px/1.05 "Inter Display";letter-spacing:-.035em;color:#f4f1ea;text-shadow:0 10px 60px rgba(0,0,0,.7);text-align:center;max-width:1600px}}
.ow-t .w,.ww-t .w,.wp .w,.bword .w,.btitle .w,.ltitle .w,.d-title .w,.sp-l .w,.ch-t .w,.rs-t .w,.ss-t .w{{display:inline-block}}
.strike2{{position:absolute;left:-3%;right:-3%;top:46%;height:24px;background:{GOLD};border-radius:12px;transform:rotate(-4deg);transform-origin:0 50%;box-shadow:0 0 30px rgba(217,168,69,.7)}}
.ww{{position:absolute;inset:0;display:flex;flex-direction:column;align-items:center;justify-content:center}}
.ww-t{{position:relative;font-family:"Inter Display";font-weight:900;line-height:1.05;letter-spacing:-.035em;text-align:center;max-width:1700px;text-shadow:0 10px 50px rgba(0,0,0,.5)}}
.ww-s{{margin-top:40px;font:700 46px "Inter";color:rgba(244,241,234,.85)}}
.brow{{position:absolute;inset:0;display:flex;align-items:center;justify-content:center;gap:90px}}
.bdg{{position:relative;display:flex;flex-direction:column;align-items:center}}
.bdg-i{{position:relative;display:flex}}
.bdg span{{margin-top:18px;font:800 38px "Inter";color:#f4f1ea;text-shadow:0 2px 10px rgba(0,0,0,.6)}}
.slash{{position:absolute;left:-8%;right:-8%;top:50%;height:14px;margin-top:-7px;background:{GOLD};border-radius:7px;transform:rotate(-14deg) scaleX(0);transform-origin:0 50%;box-shadow:0 0 24px rgba(217,168,69,.8)}}
.bword{{position:absolute;left:0;right:0;bottom:120px;text-align:center;font:900 92px "Inter Display";letter-spacing:-.02em}}
.btitle{{position:absolute;left:0;right:0;top:110px;text-align:center;font:800 70px "Inter Display";letter-spacing:-.01em}}
.hdl .hd-t{{line-height:1.16}}
.print{{position:absolute;right:120px;top:210px;width:600px;height:640px;background:#f3efe6;padding:18px 18px 70px;border-radius:6px;box-shadow:0 40px 80px rgba(0,0,0,.6)}}
.print img{{width:100%;height:100%;object-fit:cover;border-radius:2px}}
.ltag{{position:absolute;bottom:70px;width:340px;text-align:center;z-index:20;font:800 34px "Inter";color:#141414;background:#f3efe6;border-radius:8px;padding:10px 0;box-shadow:0 12px 30px rgba(0,0,0,.5)}}
.ltitle{{position:absolute;left:0;right:0;top:70px;z-index:30;text-align:center;font:900 84px "Inter Display";letter-spacing:-.02em;text-shadow:0 6px 30px rgba(0,0,0,.6)}}
.bar-n{{margin-top:6px;font:600 28px "Inter";color:rgba(244,241,234,.65)}}
.band{{position:absolute;border-top:4px dashed rgba(244,241,234,.8);background:rgba(217,168,69,.12);transform-origin:0 50%}}
.band span{{position:absolute;right:0;top:-52px;font:800 34px "Inter";color:#f4f1ea}}
.tile small{{display:block;margin-top:6px;font:700 30px "Inter";opacity:.85}}
.sp-l{{position:absolute;left:0;right:0;top:290px;text-align:center;font:900 130px "Inter Display";letter-spacing:-.03em}}
.sp-track{{position:absolute;left:260px;right:260px;top:560px;height:40px;border-radius:20px;background:rgba(255,255,255,.12);overflow:hidden}}
.sp-fill{{position:absolute;inset:0;background:{GOLD};transform-origin:0 50%;box-shadow:0 0 40px rgba(217,168,69,.6)}}
.sp-y{{position:absolute;top:630px;font:800 52px "Inter Display";color:rgba(244,241,234,.85)}}
.wp{{position:absolute;top:0;bottom:0;width:1000px;display:flex;align-items:center}}
.wp span{{font-family:"Inter Display";font-weight:900;line-height:1.05;letter-spacing:-.03em;text-shadow:0 8px 40px rgba(0,0,0,.55)}}
.qcard{{position:absolute;top:250px;width:1180px;padding:60px 76px 56px}}
.q-m{{position:absolute;left:40px;top:-40px;font:700 220px/1 "Caladea";color:{GOLD}}}
.q-t{{font:700 64px/1.28 "Caladea";color:#141414}}
.q-w{{margin-top:34px;font:700 32px "Inter";color:#5b5850}}
.slips{{position:absolute;inset:0;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:34px}}
.slip{{position:relative;padding:22px 56px;font-family:"Inter Display";font-weight:800;color:#141414;letter-spacing:-.01em}}
.d-title{{position:absolute;left:120px;right:120px;top:800px;text-align:center;font:900 76px/1.15 "Inter Display";letter-spacing:-.02em}}
.tcard{{position:relative;width:1500px;padding:56px 70px}}
.t-t{{font:800 52px "Inter Display";color:#141414;margin-bottom:30px}}
.trow{{position:relative;display:grid;gap:30px;padding:22px 20px;font:700 42px "Inter";color:#262420;border-top:2px solid rgba(0,0,0,.12)}}
.trow>div{{position:relative}}
.thead{{font:800 28px "Inter";letter-spacing:.08em;color:#6b675e;text-transform:uppercase;border-top:none}}
.ttot{{font-weight:900;font-size:50px}}
.trh{{position:absolute;inset:4px 0;background:{GOLD};border-radius:6px;transform-origin:0 50%;transform:scaleX(0)}}
.tsrc{{margin-top:26px;font:600 24px "Inter";color:#7b776d}}
.flip{{position:absolute;inset:0;display:flex;align-items:center;justify-content:center}}
.flip span{{position:absolute;font:900 330px/1 "Inter Display";letter-spacing:-.04em;font-variant-numeric:tabular-nums;text-shadow:0 10px 60px rgba(0,0,0,.5)}}
.flip-s{{position:absolute;left:0;right:0;top:800px;text-align:center;font:700 48px "Inter";color:rgba(244,241,234,.85)}}
.era-track{{position:absolute;left:200px;width:1520px;top:600px;height:46px;border-radius:8px;background:rgba(255,255,255,.1)}}
.era{{position:absolute;top:600px;height:46px;border-radius:8px;transform-origin:0 50%;box-shadow:0 0 30px rgba(217,168,69,.35)}}
.era-g{{position:absolute;top:380px;height:210px;display:flex;flex-direction:column;align-items:center;justify-content:flex-end}}
.era-g span{{font:800 32px "Inter";color:#f4f1ea;margin-top:10px;white-space:nowrap}}
.era-y{{position:absolute;top:670px;width:120px;text-align:center;font:700 32px "Inter";color:rgba(244,241,234,.75)}}
.subrow{{position:absolute;left:0;right:0;top:880px;display:flex;justify-content:center;gap:40px}}
.subbtn{{padding:22px 60px;border-radius:44px;font:900 44px "Inter Display";letter-spacing:.06em;color:#141414;background:#f4f1ea;box-shadow:0 14px 40px rgba(0,0,0,.45)}}
.subbtn.sb{{background:{GOLD};color:#141414;box-shadow:0 0 40px rgba(217,168,69,.6)}}
"""

    def write(self):
        self.CSS = Hook.CSS + self.CSS2
        super().write()


def main(argv):
    proj = Path(argv[0])
    until = float(argv[argv.index("--until") + 1]) if "--until" in argv else None
    e = Episode(proj, until=until).build()
    e.mix()
    e.write()
    print(f"build3 written: {e.end:.2f}s, {len(e.els)} elements, {len(e.sfx_list())} sfx")
    if "--render" in argv:
        from pipeline.hf import render
        render(e.out, proj / "out/ep1_v2_raw.mp4", fps=FPS, quality="high")


if __name__ == "__main__":
    main(sys.argv[1:])
