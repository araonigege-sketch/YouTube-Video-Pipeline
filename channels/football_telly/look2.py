"""Football Telly look v2: the hook test (owner, 2026-12-10).

Athletic Interest's grammar (measured from their Como episode: shot lengths, rim-lit cut-outs, white paper cards with a
highlight box, editorial headline pages, neon badges, dotted-grid charts, constant camera drift, hard cuts, one theme
after the hook) on Football Telly's own ground (ash-grey grit instead of their black) and accent (brass gold #D9A845
instead of their red). Everything is one HyperFrames page: footage plays inside it as pre-cut <video> clips, so every
shot, page and move is on one GSAP timeline. Sound is mixed here (voice, bed, effects, theme) into one track.

    python -m channels.football_telly.look2 projects/ft-ligue1-nightmare [--render]
"""
from __future__ import annotations

import html
import json
import shutil
import subprocess
import sys
from pathlib import Path

from pipeline.config import ROOT
from pipeline.words import Words
from . import look2_assets as A

GOLD = "#D9A845"
CH = Path(__file__).resolve().parent
W, H, FPS = 1920, 1080, 30


def run(cmd):
    p = subprocess.run([str(c) for c in cmd], capture_output=True, text=True)
    if p.returncode:
        raise RuntimeError(p.stderr[:600] + " ... " + p.stderr[-300:])
    return p


class Hook:
    def __init__(self, proj: Path, out: str = "build2"):
        self.proj = Path(proj)
        self.media = self.proj / "media"
        self.out = self.proj / out
        if self.out.exists():
            shutil.rmtree(self.out)
        for d in ("assets/img", "assets/v", "assets/js", "assets/a", "assets/fonts"):
            (self.out / d).mkdir(parents=True)
        self.w = Words.load(self.proj / "words.json")
        self.els: list[str] = []
        self.js: list[str] = []
        self.sfx: list[tuple[float, str, float]] = []    # (time, file, gain dB)
        self.z = 1
        self.n = 0

    # ---------- helpers ----------
    def T(self, phrase, after=0.0, end=False):
        return self.w.T(phrase, after, end)

    def id(self, p="e"):
        self.n += 1
        return f"{p}{self.n}"

    def img(self, src: Path, name: str | None = None) -> str:
        name = name or Path(src).name
        dst = self.out / "assets/img" / name
        if not dst.exists():
            shutil.copy(src, dst)
        return f"assets/img/{name}"

    def tw(self, s):
        self.js.append(s)

    def fx(self, t, name, db=0.0):
        self.sfx.append((t, name, db))

    def cam(self, cid, t0, t1, s0=1.0, s1=1.06, x0=0, x1=0, y0=0, y1=0, ease="none"):
        self.tw(f'tl.fromTo("#{cid}",{{scale:{s0},x:{x0},y:{y0}}},{{scale:{s1},x:{x1},y:{y1},duration:{t1 - t0:.3f},ease:"{ease}"}},{t0:.3f});')

    def words_in(self, sel, t, step=0.07, d=0.18):
        self.tw(f'tl.fromTo("{sel} .w",{{opacity:0,filter:"blur(8px)"}},{{opacity:1,filter:"blur(0px)",duration:{d},stagger:{step},ease:"power2.out"}},{t:.3f});')

    @staticmethod
    def split(text):
        return " ".join(f'<span class="w">{html.escape(x)}</span>' for x in text.split())

    def page(self, t0, t1, inner, ground=True, cls=""):
        """A graphic page: ash ground + content inside a drifting camera wrapper."""
        pid, cid = self.id("p"), self.id("c")
        gr = f'<img class="gr" src="assets/img/ground.jpg">' if ground else ""
        self.els.append(f'<div id="{pid}" class="clip page {cls}" data-start="{t0:.3f}" data-duration="{t1 - t0:.3f}" '
                        f'style="z-index:{self.z}"><div id="{cid}" class="cam">{gr}{inner}</div></div>')
        self.z += 1
        return pid, cid

    def footage(self, t0, t1, src, frm, crop=(0, 0, 0, 0), move="push", tag=None, dim=0.0):
        """Pre-cut the shot (crop, 1080p30) and play it in the page; the camera move is a GSAP tween on its wrapper."""
        vid = self.id("v")
        l, t, r, b = crop
        f = self.out / f"assets/v/{vid}.mp4"
        vf = (f"crop=iw*{1 - l - r:.4f}:ih*{1 - t - b:.4f}:iw*{l:.4f}:ih*{t:.4f},scale={W}:{H}:force_original_aspect_ratio=increase,"
              f"crop={W}:{H},fps={FPS},setsar=1")
        run(["ffmpeg", "-v", "error", "-y", "-ss", f"{frm:.3f}", "-i", self.media / src, "-t", f"{t1 - t0 + 0.4:.3f}", "-an",
             "-vf", vf, "-c:v", "libx264", "-crf", "14", "-preset", "fast", "-pix_fmt", "yuv420p", f])
        cid = self.id("c")
        shade = f'<div class="shade" style="opacity:{dim}"></div>' if dim else ""
        self.els.append(f'<div class="vwrap" style="z-index:{self.z}"><div id="{cid}" class="cam">'
                        f'<video id="{vid}" class="clip" muted src="assets/v/{vid}.mp4" data-start="{t0:.3f}" '
                        f'data-duration="{t1 - t0:.3f}"></video></div></div>')
        self.z += 1
        if shade:
            self.els.append(f'<div class="clip page" data-start="{t0:.3f}" data-duration="{t1 - t0:.3f}" style="z-index:{self.z};background:none">{shade}</div>')
            self.z += 1
        moves = {"push": (1.0, 1.07, 0, 0), "pull": (1.08, 1.0, 0, 0), "left": (1.06, 1.06, 40, -40), "right": (1.06, 1.06, -40, 40)}
        s0, s1, x0, x1 = moves[move]
        self.cam(cid, t0, t1, s0, s1, x0, x1)
        if tag:
            self.els.append(f'<div class="clip credit" data-start="{t0:.3f}" data-duration="{t1 - t0:.3f}" '
                            f'style="z-index:{self.z}">© {html.escape(tag)}</div>')
            self.z += 1
        return vid

    # ---------- page types ----------
    def neon(self, logo, colour, name, width=900):
        p = self.out / "assets/img" / name
        if not p.exists():
            A.neon(self.media / logo, p, colour=colour, width=width)
        return f"assets/img/{name}"

    def flicker(self, sel, t):
        self.tw(f'tl.fromTo("{sel}",{{opacity:0}},{{keyframes:[{{opacity:1,duration:.04}},{{opacity:.25,duration:.05}},'
                f'{{opacity:1,duration:.04}},{{opacity:.6,duration:.04}},{{opacity:1,duration:.05}}]}},{t:.3f});')

    def money_card(self, t0, t1, value, head, sub, hl_t, sub_t, enter="left"):
        k = self.id("k")
        logo = self.img(self.media / "logos/bein.png")
        inner = (f'<div class="persp"><div id="{k}" class="card mcard">'
                 f'<div class="mc-head"><img src="{logo}"><span>{html.escape(head)}</span></div>'
                 f'<div class="mc-big"><span class="hl"><i id="{k}h"></i><b>{html.escape(value)}</b></span></div>'
                 f'<div id="{k}s" class="mc-sub">{html.escape(sub)}</div></div></div>')
        pid, cid = self.page(t0, t1, inner)
        self.cam(cid, t0, t1, 1.0, 1.05)
        ry = -24 if enter == "left" else 24
        self.tw(f'tl.fromTo("#{k}",{{opacity:0,y:90,rotationY:{ry},rotationX:8}},{{opacity:1,y:0,rotationY:{ry / 3:.1f},rotationX:3,duration:.75,ease:"expo.out"}},{t0 + 0.02:.3f});')
        self.tw(f'tl.to("#{k}",{{rotationY:{ry / 8:.1f},rotationX:1,duration:{t1 - t0 - .8:.3f},ease:"none"}},{t0 + 0.77:.3f});')
        self.tw(f'tl.fromTo("#{k}h",{{scaleX:0}},{{scaleX:1,duration:.4,ease:"power3.out"}},{hl_t:.3f});')
        self.tw(f'tl.fromTo("#{k}s",{{opacity:0,filter:"blur(8px)"}},{{opacity:1,filter:"blur(0px)",duration:.2}},{sub_t:.3f});')

    # ---------- the hook ----------
    def build(self):
        T = self.T
        A.ground(self.out / "assets/img/ground.jpg")
        cut = lambda t: t - 0.04   # noqa: E731  cut a frame before the word lands

        # 1  When this decade began,
        t_bein = cut(T("beIN Sports"))
        self.footage(0, t_bein, "yt/yt_3QxaPgdPfuI.mp4", 9.0, tag="Paris Saint-Germain")

        # 2  beIN Sports was paying French football  → neon beIN, money flows to Ligue 1
        t_332 = cut(T("€332 million"))
        b = self.neon("logos/bein.png", (150, 90, 230), "bein_neon.png", 900)
        l1 = self.neon("logos/ligue1.png", (110, 150, 255), "ligue1_neon.png", 700)
        inner = (f'<img id="nb1" class="abs" src="{b}" style="left:120px;top:300px;width:760px">'
                 f'<svg class="abs" width="1920" height="1080"><path id="ar1" d="M 880 470 C 980 390, 1080 390, 1170 470" '
                 f'class="gold-path" marker-end="url(#ah)"/><defs><marker id="ah" markerWidth="10" markerHeight="10" refX="6" refY="5" '
                 f'orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="{GOLD}"/></marker></defs></svg>'
                 f'<img id="nl1" class="abs" src="{l1}" style="left:1130px;top:330px;width:660px">')
        pid, cid = self.page(t_bein, t_332, inner)
        self.cam(cid, t_bein, t_332, 1.0, 1.06, 0, -30)
        self.flicker("#nb1", t_bein + 0.03)
        t_pay = T("paying French")
        self.tw(f'tl.fromTo("#ar1",{{strokeDashoffset:600}},{{strokeDashoffset:0,duration:.45,ease:"power2.inOut"}},{t_pay:.3f});')
        self.flicker("#nl1", T("French football") + 0.05)
        self.fx(t_bein, "whoosh_b", -8)

        # 3  €332 million a year.  → white paper card
        t_for2 = cut(T("For two matches"))
        self.money_card(t_332, t_for2, "€332 million", "2020 – 2024  ·  two matches a week", "a year", t_332 + 0.25,
                        T("a year", after=6))
        self.fx(t_332, "paper_a", -4)

        # 4  For two matches a week.
        t_dec = cut(T("In December 2026"))
        self.footage(t_for2, t_dec, "yt/yt_-o2-zvD3cJc.mp4", 126.0, move="right", tag="Stade Rennais F.C.")

        # 5  In December 2026, the same company bought the lot.  → editorial headline page
        t_every = cut(T("Every match"))
        k = "hd1"
        inner = (f'<div id="{k}" class="hdl"><div class="hd-out">ADVANCED TELEVISION</div><div id="{k}r" class="hd-rule"></div>'
                 f'<div class="hd-date">8 December 2026</div>'
                 f'<div class="hd-t">{self.split("France:")} <span id="{k}h" class="hl2">{self.split("beIN Sports wins Ligue 1 2027-32 rights")}</span></div></div>')
        pid, cid = self.page(t_dec, t_every, inner)
        self.cam(cid, t_dec, t_every, 1.0, 1.05, 0, 0, 10, -10)
        self.tw(f'tl.fromTo("#{k} .hd-out",{{opacity:0,y:20}},{{opacity:1,y:0,duration:.4,ease:"expo.out"}},{t_dec + .03:.3f});')
        self.tw(f'tl.fromTo("#{k}r",{{scaleX:0}},{{scaleX:1,duration:.5,ease:"power3.out"}},{t_dec + .15:.3f});')
        self.tw(f'tl.fromTo("#{k} .hd-date",{{opacity:0}},{{opacity:1,duration:.3}},{T("December 2026"):.3f});')
        self.words_in(f"#{k} .hd-t", T("the same company") - .1, step=.06)
        self.tw(f'tl.fromTo("#{k}h",{{backgroundSize:"0% 100%"}},{{backgroundSize:"100% 100%",duration:.45,ease:"power3.out"}},{T("bought the lot"):.3f});')
        self.tw(f'tl.to("#{k} .hl2 .w",{{color:"#141414",duration:.2}},{T("bought the lot") + .15:.3f});')
        self.fx(t_dec, "paper_b", -5)
        self.fx(T("bought the lot"), "marker_a", -2)

        # 6-8  Every match, every derby, every weekend,  → three fast footage cuts
        t_derby, t_wknd, t_five = cut(T("every derby")), cut(T("every weekend")), cut(T("for five full"))
        self.footage(t_every, t_derby, "yt/yt_HKTGZkYpux8.mp4", 84.0, tag="Stade Brestois 29")
        self.footage(t_derby, t_wknd, "yt/yt_1o_EsS0CCY4.mp4", 43.6, tag="Ligue 1")
        self.footage(t_wknd, t_five, "yt/yt_7c6SnYEOzsk.mp4", 127.0, tag="Paris Saint-Germain")

        # 9  for five full seasons.  → five season tiles light up
        t_300 = cut(T("For about"))
        tiles = "".join(f'<div class="tile" id="ti{i}">{y}/{(y + 1) % 100:02d}</div>' for i, y in enumerate(range(2027, 2032)))
        inner = f'<div class="seasons"><div id="ss5" class="ss-t">{self.split("5 seasons")}</div><div class="tiles">{tiles}</div></div>'
        pid, cid = self.page(t_five, t_300, inner)
        self.cam(cid, t_five, t_300, 1.02, 1.08)
        self.tw(f'tl.fromTo(".tile",{{opacity:0,y:40}},{{opacity:1,y:0,duration:.35,stagger:.05,ease:"expo.out"}},{t_five + .02:.3f});')
        tf = T("five full")
        for i in range(5):
            self.tw(f'tl.to("#ti{i}",{{backgroundColor:"{GOLD}",color:"#141414",borderColor:"{GOLD}",boxShadow:"0 0 40px rgba(217,168,69,.55)",duration:.15}},{tf + i * .14:.3f});')
        self.words_in("#ss5", tf)
        self.fx(tf, "tick_a", -10)

        # 10  For about €300 million a year.  → second card, enters from the other side
        t_less = cut(T("Less for the whole"))
        self.money_card(t_300, t_less, "€300 million", "2027 – 2032  ·  every match", "a year", T("€300") + .05,
                        T("a year", after=19.5), enter="right")
        self.fx(t_300, "paper_a", -6)

        # 11  Less for the whole league than it used to pay for a fifth of it.  → two bars on a dotted grid
        t_str = cut(T("And it gets stranger"))
        k = 2.0   # px per €m... scaled below
        def bar(id_, x, v, label, years, lit, tone):
            h = round(v * 1.45)
            segs = "".join(f'<i class="seg" id="{id_}g{j}"></i>' for j in range(5))
            return (f'<div class="bar-col" style="left:{x}px"><div id="{id_}v" class="bar-v">€{v}m</div>'
                    f'<div class="bar-track"><div id="{id_}" class="bar {tone}" style="height:{h}px"></div></div>'
                    f'<div class="bar-y">{years}</div><div class="segs">{segs}</div><div id="{id_}l" class="bar-l">{label}</div></div>')
        inner = (f'<div class="dots"></div><div class="ch-t">What beIN Sports pays Ligue 1 a year</div>'
                 + bar("bA", 560, 332, "a fifth of the matches", "2020 – 24", 1, "grey")
                 + bar("bB", 1060, 300, "every match", "2027 – 32", 5, "gold"))
        pid, cid = self.page(t_less, t_str, inner)
        self.cam(cid, t_less, t_str, 1.0, 1.05, 0, -20)
        self.tw(f'tl.fromTo(".ch-t",{{opacity:0,y:16}},{{opacity:1,y:0,duration:.35,ease:"expo.out"}},{t_less + .02:.3f});')
        tw_, tu, tf5 = T("whole league"), T("used to pay"), T("fifth of it")
        self.tw(f'tl.fromTo("#bB",{{scaleY:0}},{{scaleY:1,duration:.7,ease:"expo.out"}},{tw_:.3f});')
        self.tw(f'tl.fromTo("#bBv,#bBl",{{opacity:0}},{{opacity:1,duration:.25}},{tw_ + .35:.3f});')
        self.tw(f'tl.fromTo("#bB .seg, .bar-col:nth-of-type(3) .seg",{{opacity:.15}},{{opacity:1,duration:.1}},{tw_:.3f});')
        for j in range(5):
            self.tw(f'tl.fromTo("#bBg{j}",{{backgroundColor:"rgba(255,255,255,.12)"}},{{backgroundColor:"{GOLD}",duration:.1}},{tw_ + .1 + j * .08:.3f});')
        self.tw(f'tl.fromTo("#bA",{{scaleY:0}},{{scaleY:1,duration:.7,ease:"expo.out"}},{tu:.3f});')
        self.tw(f'tl.fromTo("#bAv",{{opacity:0}},{{opacity:1,duration:.25}},{tu + .35:.3f});')
        self.tw(f'tl.fromTo("#bAg0",{{backgroundColor:"rgba(255,255,255,.12)"}},{{backgroundColor:"#f2f0ea",duration:.1}},{tf5:.3f});')
        self.tw(f'tl.fromTo("#bAl",{{opacity:0}},{{opacity:1,duration:.25}},{tf5 + .05:.3f});')
        self.fx(t_less, "whoosh_c", -10)

        # 12  And it gets stranger.  → Parc des Princes at night, slow push
        t_man = cut(T("The man who runs"))
        inner = f'<img class="full" src="{self.img(self.media / "photos/parc_1.jpg")}"><div class="shade" style="opacity:.2"></div>'
        pid, cid = self.page(t_str, t_man, inner, ground=False)
        self.cam(cid, t_str, t_man, 1.04, 1.12)
        self.els.append(f'<div class="clip credit" data-start="{t_str:.3f}" data-duration="{t_man - t_str:.3f}" style="z-index:{self.z}">Parc des Princes · Валерий Дед, CC BY 3.0</div>')
        self.z += 1

        # 13  The man who runs beIN is Nasser al-Khelaïfi.  → rim-lit cut-out + profile card
        t_he = cut(T("He’s also the president"))
        kr = self.out / "assets/img/khelaifi_rim.png"
        A.rim(self.media / "cut/khelaifi.png", kr)
        inner = (f'<img id="kh1" class="abs" src="assets/img/khelaifi_rim.png" style="right:-300px;bottom:0;height:1180px">'
                 f'<div class="persp"><div id="pf1" class="card pcard"><div class="pf-lab"><i></i>PROFILE</div>'
                 f'<div class="pf-name"><span class="hl"><i id="pf1h"></i><b>Nasser al-Khelaïfi</b></span></div>'
                 f'<div class="pf-l">Chairman, beIN Media Group</div><div class="pf-l2">Doha, Qatar</div></div></div>')
        pid, cid = self.page(t_man, t_he, inner)
        self.cam(cid, t_man, t_he, 1.0, 1.05, 0, -20)
        self.tw(f'tl.fromTo("#kh1",{{x:260,opacity:0}},{{x:0,opacity:1,duration:.9,ease:"expo.out"}},{t_man + .02:.3f});')
        tn = T("Nasser")
        self.tw(f'tl.fromTo("#pf1",{{opacity:0,y:80,rotationY:-20}},{{opacity:1,y:0,rotationY:-6,duration:.7,ease:"expo.out"}},{T("beIN is") - .05:.3f});')
        self.tw(f'tl.fromTo("#pf1h",{{scaleX:0}},{{scaleX:1,duration:.4,ease:"power3.out"}},{tn:.3f});')
        self.fx(t_man, "impact_b", -12)
        self.fx(T("beIN is") - .05, "paper_b", -7)

        # 14  He's also the president of Paris Saint-Germain.  → him, at a PSG press conference
        t_and = cut(T("And he sits"))
        self.footage(t_he, t_and, "yt/yt_ok-6b4l2ucg.mp4", 180.0, crop=(0.08, 0.02, 0.08, 0.14), tag="Paris Saint-Germain")

        # 15  And he sits on the board of the league that has just sold him the rights.  → three hats, one man
        t_fr = cut(T("French club presidents"))
        psg = self.img(self.media / "logos/psg.png")
        lfp = self.neon("logos/lfp.png", (235, 235, 255), "lfp_neon.png", 620)
        inner = (f'<svg class="abs" width="1920" height="1080"><defs><marker id="ah2" markerWidth="10" markerHeight="10" refX="6" refY="5" orient="auto">'
                 f'<path d="M0,0 L10,5 L0,10 z" fill="{GOLD}"/></marker></defs>'
                 f'<path id="ln1" class="gold-path thin" d="M 900 480 L 520 360"/><path id="ln2" class="gold-path thin" d="M 960 430 L 960 390"/>'
                 f'<path id="ln3" class="gold-path thin" d="M 1020 480 L 1400 360"/>'
                 f'<path id="arc" class="gold-path" d="M 1440 230 C 1300 -10, 620 -10, 480 230"/><path id="arch" d="M 468 192 L 482 236 L 512 202 z" fill="{GOLD}" style="opacity:0"/></svg>'
                 f'<img id="nk" class="abs" src="assets/img/khelaifi_rim.png" style="left:560px;bottom:-40px;height:760px">'
                 f'<div id="bd1" class="badge" style="left:180px;top:220px"><img src="{b}" style="width:560px"><span>Runs beIN Sports</span></div>'
                 f'<div id="bd2" class="badge" style="left:835px;top:170px"><img src="{psg}" class="crest"><span>President, PSG</span></div>'
                 f'<div id="bd3" class="badge" style="left:1220px;top:200px"><img src="{lfp}" style="width:480px"><span>Board, LFP</span></div>'
                 f'<div id="arcl" class="arc-l">Ligue 1 rights, 2027 – 32</div>')
        pid, cid = self.page(t_and, t_fr, inner)
        self.cam(cid, t_and, t_fr, 1.0, 1.04)
        self.tw(f'tl.fromTo("#nk",{{y:60,opacity:0}},{{y:0,opacity:1,duration:.7,ease:"expo.out"}},{t_and + .02:.3f});')
        self.tw(f'tl.fromTo("#bd1,#bd2",{{opacity:0,scale:.85}},{{opacity:1,scale:1,duration:.5,stagger:.12,ease:"expo.out"}},{t_and + .1:.3f});')
        self.tw(f'tl.fromTo("#ln1,#ln2",{{strokeDashoffset:600}},{{strokeDashoffset:0,duration:.4,stagger:.12}},{t_and + .2:.3f});')
        tb = T("board of the league")
        self.flicker("#bd3", tb)
        self.tw(f'tl.fromTo("#ln3",{{strokeDashoffset:600}},{{strokeDashoffset:0,duration:.4}},{tb + .1:.3f});')
        ts = T("sold him the rights")
        self.tw(f'tl.fromTo("#arc",{{strokeDashoffset:1600}},{{strokeDashoffset:0,duration:.6,ease:"power2.inOut"}},{ts - .1:.3f});')
        self.tw(f'tl.fromTo("#arch",{{opacity:0}},{{opacity:1,duration:.08}},{ts + .48:.3f});')
        self.tw(f'tl.fromTo("#arcl",{{opacity:0,y:10}},{{opacity:1,y:0,duration:.3}},{ts + .3:.3f});')
        self.fx(t_and + .1, "pop_a", 2)
        self.fx(tb, "pop_a", 0)
        self.fx(ts - .1, "whoosh_c", -12)

        # 16-17  French club presidents are calling this a rescue. It isn't.
        t_bill = cut(T("It’s the final bill"))
        self.footage(t_fr, t_bill, "yt/yt_HKTGZkYpux8.mp4", 56.0, crop=(0.1, 0.1, 0, 0), tag="Stade Brestois 29", dim=0.62)
        tr, ti = T("rescue"), T("isn’t")
        inner = f'<div class="big-word"><span id="rw">“Rescue”</span><i id="rs" class="strike"></i></div>'
        self.els.append(f'<div class="clip page" data-start="{tr - .05:.3f}" data-duration="{t_bill - tr + .05:.3f}" style="z-index:{self.z};background:none">{inner}</div>')
        self.z += 1
        self.tw(f'tl.fromTo("#rw",{{opacity:0,scale:1.08,filter:"blur(10px)"}},{{opacity:1,scale:1,filter:"blur(0px)",duration:.25,ease:"power2.out"}},{tr - .05:.3f});')
        self.tw(f'tl.fromTo("#rs",{{scaleX:0}},{{scaleX:1,duration:.22,ease:"power3.out"}},{ti:.3f});')
        self.tw(f'tl.to("#rw",{{opacity:.7,duration:.3}},{ti + .1:.3f});')
        self.fx(tr - .05, "impact_b", -10)
        self.fx(ti, "marker_a", 0)

        # 18  It's the final bill …
        t_5 = cut(T("five decisions"))
        self.footage(t_bill, t_5, "yt/yt_BBErj605IGM.mp4", 1100.0, crop=(0.18, 0, 0.14, 0.32), tag="Sénat")   # Vincent Labrune, LFP president

        # 19-20  five decisions the league made all by itself. One of them handed a private equity fund
        t_cut = cut(T("a cut of French"))
        cards = "".join(f'<div class="dcard" id="dc{i}"><b>0{i + 1}</b><span>Decision</span></div>' for i in range(5))
        cvc = self.neon("logos/cvc.png", (90, 150, 255), "cvc_neon.png", 560)
        inner = (f'<div id="dh" class="dh">{self.split("Decisions made by the league itself")}</div><div class="dcards">{cards}</div>'
                 f'<div id="cvcb" class="badge" style="left:1080px;top:330px"><img src="{cvc}" style="width:600px"><span>Private equity</span></div>')
        pid, cid = self.page(t_5, t_cut, inner)
        self.cam(cid, t_5, t_cut, 1.0, 1.04)
        self.tw(f'tl.fromTo(".dcard",{{opacity:0,y:160,rotation:-6}},{{opacity:1,y:0,rotation:0,duration:.45,ease:"expo.out",'
                f'stagger:{{each:.12,ease:"power2.in"}}}},{t_5 + .02:.3f});')
        self.words_in("#dh", T("made all by itself") - .1, step=.05)
        t1 = T("One of them")
        self.tw(f'tl.to("#dc1,#dc2,#dc3,#dc4",{{opacity:0,y:60,duration:.45,stagger:.04,ease:"power3.in"}},{t1:.3f});')
        self.tw(f'tl.to("#dh",{{opacity:0,duration:.3}},{t1:.3f});')
        self.tw(f'tl.to("#dc0",{{x:300,y:-10,scale:1.55,duration:.8,ease:"expo.inOut"}},{t1 + .05:.3f});')
        self.tw(f'tl.to("#dc0",{{borderColor:"{GOLD}",boxShadow:"0 0 60px rgba(217,168,69,.5)",duration:.3}},{t1 + .5:.3f});')
        self.flicker("#cvcb", T("private equity") - .05)
        for i in range(5):
            self.fx(t_5 + .02 + i * .12 * (1 - i * .08), "paper_b" if i % 2 else "paper_a", -14)
        self.fx(t1 + .05, "whoosh_a", -12)

        # 21  a cut of French football's media money that never expires.  → 13% ring + stamp
        t_if = cut(T("And if you think"))
        R, C = 220, 2 * 3.14159 * 220
        inner = (f'<svg class="abs" width="1920" height="1080"><circle cx="760" cy="540" r="{R}" class="ring-t"/>'
                 f'<circle id="rg" cx="760" cy="540" r="{R}" class="ring" transform="rotate(-90 760 540)" '
                 f'style="stroke-dasharray:{C:.1f};stroke-dashoffset:{C:.1f}"/></svg>'
                 f'<div class="ring-n"><span id="rn">0</span>%</div>'
                 f'<div class="ring-side"><img src="{cvc}" style="width:420px"><div class="rs-t">CVC’s share of LFP Media,<br>the league’s media company</div></div>'
                 f'<div id="stp" class="stamp">NO END DATE</div>')
        pid, cid = self.page(t_cut, t_if, inner)
        self.cam(cid, t_cut, t_if, 1.0, 1.05, 0, 0)
        tm = T("media money")
        self.tw(f'tl.to("#rg",{{strokeDashoffset:{C * .87:.1f},duration:1.2,ease:"power2.out"}},{tm - .4:.3f});')
        self.tw(f'tl.fromTo("#rn",{{innerText:0}},{{innerText:13,snap:{{innerText:1}},duration:1.2,ease:"power2.out"}},{tm - .4:.3f});')
        self.tw(f'tl.fromTo(".ring-side",{{opacity:0,x:40}},{{opacity:1,x:0,duration:.5,ease:"expo.out"}},{t_cut + .05:.3f});')
        tn = T("never expires")
        self.tw(f'tl.fromTo("#stp",{{opacity:0,scale:1.9,rotation:-14}},{{opacity:1,scale:1,rotation:-8,duration:.22,ease:"power4.out"}},{tn:.3f});')
        self.fx(tm - .4, "tick_a", -12)
        self.fx(tn, "impact_a", -12)

        # 22  And if you think the Premier League or La Liga is immune
        t_what = cut(T("to what just happened"))
        pl = self.neon("logos/premier_league.png", (190, 140, 255), "pl_neon.png", 420)
        ll = self.neon("logos/laliga.png", (255, 95, 70), "laliga_neon.png", 760)
        inner = (f'<img id="npl" class="abs" src="{pl}" style="left:260px;top:170px;height:640px">'
                 f'<img id="nll" class="abs" src="{ll}" style="left:960px;top:360px;width:820px">'
                 f'<div id="imm" class="imm">{self.split("Immune?")}</div>')
        pid, cid = self.page(t_if, t_what, inner)
        self.cam(cid, t_if, t_what, 1.0, 1.06)
        self.flicker("#npl", T("Premier League"))
        self.flicker("#nll", T("La Liga"))
        self.words_in("#imm", T("immune"))
        self.fx(T("Premier League"), "pop_a", -2)
        self.fx(T("La Liga"), "pop_a", -2)

        # 23  to what just happened in France,
        t_wait = cut(T("wait until you see"))
        self.footage(t_what, t_wait, "yt/yt_au8ysufNVEk.mp4", 91.0, tag="Ligue 1")

        # 24  wait until you see who else signed a very similar deal.  → Tebas out of the dark, La Liga + CVC
        self.t_ident = t_id = round(T("very similar deal", end=True) + 0.15, 3)
        kt = self.out / "assets/img/tebas_rim.png"
        A.rim(self.media / "cut/tebas.png", kt, colour=A.ICE)
        inner = (f'<img id="tb" class="abs" src="assets/img/tebas_rim.png" style="right:-160px;bottom:0;height:1160px">'
                 f'<div id="tbl" class="badge" style="left:170px;top:250px"><img src="{ll}" style="width:560px"></div>'
                 f'<div id="tbp" class="plus">+</div>'
                 f'<div id="tbc" class="badge" style="left:230px;top:600px"><img src="{cvc}" style="width:440px"></div>')
        pid, cid = self.page(t_wait, t_id, inner)
        self.cam(cid, t_wait, t_id, 1.0, 1.1, 0, -40)
        self.tw(f'tl.fromTo("#tb",{{filter:"brightness(0.08)"}},{{filter:"brightness(1)",duration:1.3,ease:"power2.inOut"}},{T("who else") - .2:.3f});')
        self.flicker("#tbl", T("signed a"))
        self.tw(f'tl.fromTo("#tbp",{{opacity:0,scale:.5}},{{opacity:1,scale:1,duration:.3,ease:"expo.out"}},{T("very similar"):.3f});')
        self.flicker("#tbc", T("similar deal"))
        self.fx(t_wait, "whoosh_c", -10)
        self.fx(t_id - 2.45, "riser_a", -9)

        # 25  theme: Football Telly ident on an ash radial card
        self.ident(t_id)
        return self

    def ident(self, t0, dur=3.65, extra=""):
        q = self.id("i")   # unique ids: the ident plays twice (after the hook, at the outro)
        # theme_short.mp3 (owner, 2026-12-10: the theme lasts no more than 3-4 s): hits at 0.03/0.53/1.04/1.54, final hit 2.02
        tv = self.img(CH / "brand_src/tv_cutout.png", "tv.png")
        letters = "".join(f'<span class="L L{q}">{c}</span>' for c in "FOOTBALL")
        letters2 = "".join(f'<span class="L2 L2{q}">{c}</span>' for c in "TELLY")
        inner = (f'<div class="id-card"></div><img class="gr" src="assets/img/ground.jpg" style="opacity:.35;mix-blend-mode:multiply">'
                 f'<div id="idglow{q}" class="id-glow"></div><img id="idtv{q}" class="abs" src="{tv}" style="left:{960 - 230}px;top:170px;width:460px">'
                 f'<div id="idscr{q}" class="id-scr"></div>'
                 f'<div class="id-word"><span class="w1">{letters}</span> <span class="w2">{letters2}</span></div>'
                 f'<div id="idline{q}" class="id-line"></div>{extra}')
        pid, cid = self.page(t0, t0 + dur, inner, ground=False)
        self.cam(cid, t0, t0 + dur, 1.0, 1.035)
        b = [t0 + x for x in (0.03, 0.53, 1.04, 1.54, 2.02)]
        self.tw(f'tl.fromTo("#idtv{q}",{{scale:.72,opacity:0,y:30}},{{scale:1,opacity:1,y:0,duration:.7,ease:"expo.out"}},{b[0]:.3f});')
        self.tw(f'tl.fromTo("#idglow{q}",{{opacity:0,scale:.6}},{{opacity:1,scale:1,duration:.9,ease:"power2.out"}},{b[0]:.3f});')
        self.tw(f'tl.fromTo("#idscr{q}",{{opacity:0}},{{keyframes:[{{opacity:.9,duration:.05}},{{opacity:0,duration:.5,ease:"power2.out"}}]}},{b[1]:.3f});')
        self.tw(f'tl.fromTo(".L{q}",{{opacity:0,y:24,filter:"blur(8px)"}},{{opacity:1,y:0,filter:"blur(0px)",duration:.3,stagger:.045,ease:"expo.out"}},{b[2]:.3f});')
        self.tw(f'tl.fromTo(".L2{q}",{{opacity:0,y:24,filter:"blur(8px)"}},{{opacity:1,y:0,filter:"blur(0px)",duration:.3,stagger:.06,ease:"expo.out"}},{b[3]:.3f});')
        self.tw(f'tl.fromTo("#idline{q}",{{scaleX:0}},{{scaleX:1,duration:.5,ease:"power3.out"}},{b[4]:.3f});')
        self.els.append(f'<div class="clip page" data-start="{t0 + dur - .4:.3f}" data-duration=".4" style="z-index:{self.z};background:#000" id="idout{q}"></div>')
        self.tw(f'tl.fromTo("#idout{q}",{{opacity:0}},{{opacity:1,duration:.4,ease:"power1.in"}},{t0 + dur - .4:.3f});')
        self.end = t0 + dur

    # ---------- output ----------
    CSS = f"""
*{{margin:0;padding:0;box-sizing:border-box}}
body{{background:#000;width:{W}px;height:{H}px;overflow:hidden;font-family:"Inter Display","Inter",sans-serif;color:#f4f1ea}}
#root{{position:relative;width:{W}px;height:{H}px;overflow:hidden;background:#2a2a2d}}
.page,.vwrap{{position:absolute;inset:0;overflow:hidden}}
.page{{background:#2a2a2d}}
.cam{{position:absolute;inset:0;transform-origin:50% 50%}}
.gr{{position:absolute;left:-192px;top:-108px;width:2304px;height:1296px}}
video{{position:absolute;inset:0;width:{W}px;height:{H}px;object-fit:cover}}
.full{{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}}
.shade{{position:absolute;inset:0;background:#000}}
.abs{{position:absolute}}
.credit{{position:absolute;left:44px;bottom:30px;font:600 22px "Inter";letter-spacing:.01em;color:rgba(255,255,255,.78);text-shadow:0 1px 6px rgba(0,0,0,.7)}}
.gold-path{{fill:none;stroke:{GOLD};stroke-width:7;stroke-linecap:round;stroke-dasharray:1600;filter:drop-shadow(0 0 8px rgba(217,168,69,.8))}}
.gold-path.thin{{stroke-width:4;stroke-dasharray:600;opacity:.9}}
.persp{{position:absolute;inset:0;perspective:1800px}}
.card{{position:absolute;background:#f3efe6;color:#141414;border-radius:10px;box-shadow:0 40px 80px rgba(0,0,0,.55),0 6px 18px rgba(0,0,0,.35)}}
.mcard{{left:300px;top:310px;width:1320px;height:440px;padding:56px 70px}}
.mc-head{{display:flex;align-items:center;gap:26px;font:700 30px "Inter";color:#5b5850;letter-spacing:.02em}}
.mc-head img{{height:44px}}
.mc-big{{margin-top:56px;font:900 150px/1 "Inter Display";letter-spacing:-.035em;font-variant-numeric:tabular-nums;white-space:nowrap}}
.hl{{position:relative;display:inline-block;padding:0 18px}}
.hl i{{position:absolute;left:0;right:0;top:8%;bottom:4%;background:{GOLD};transform-origin:0 50%;border-radius:4px}}
.hl b{{position:relative;font-weight:inherit}}
.mc-sub{{margin-top:34px;margin-left:20px;font:600 46px "Inter";color:#47443d}}
.hdl{{position:absolute;left:190px;top:250px;width:1540px}}
.hd-out{{font:900 52px "Inter Display";letter-spacing:.01em;color:#f4f1ea}}
.hd-rule{{margin-top:26px;width:1100px;height:6px;background:{GOLD};transform-origin:0 50%;box-shadow:0 0 18px rgba(217,168,69,.6)}}
.hd-date{{margin-top:26px;font:600 28px "Inter";color:rgba(244,241,234,.6)}}
.hd-t{{margin-top:40px;font:800 96px/1.16 "Inter Display";letter-spacing:-.02em;color:#f4f1ea}}
.hd-t .w{{display:inline-block}}
.hl2{{display:inline;padding:0 10px;margin:0 -4px;background-image:linear-gradient({GOLD},{GOLD});background-repeat:no-repeat;background-size:0% 100%;-webkit-box-decoration-break:clone;box-decoration-break:clone;border-radius:4px}}
.seasons{{position:absolute;left:0;right:0;top:300px;text-align:center}}
.ss-t{{font:900 96px "Inter Display";letter-spacing:-.02em}}
.ss-t .w{{display:inline-block}}
.tiles{{margin-top:60px;display:flex;justify-content:center;gap:28px}}
.tile{{width:250px;height:150px;border:3px solid rgba(255,255,255,.22);background:rgba(18,18,20,.55);border-radius:10px;
display:flex;align-items:center;justify-content:center;font:800 50px "Inter Display";color:#f4f1ea;font-variant-numeric:tabular-nums}}
.dots{{position:absolute;inset:0;background-image:radial-gradient(rgba(255,255,255,.22) 1.6px,transparent 1.8px);background-size:44px 44px;background-position:22px 22px}}
.ch-t{{position:absolute;left:190px;top:110px;font:800 54px "Inter Display";letter-spacing:-.01em}}
.bar-col{{position:absolute;top:220px;width:320px;text-align:center}}
.bar-v{{font:900 70px "Inter Display";height:90px;font-variant-numeric:tabular-nums}}
.bar-track{{height:500px;display:flex;align-items:flex-end;justify-content:center}}
.bar{{width:220px;transform-origin:50% 100%;border-radius:6px 6px 0 0}}
.bar.grey{{background:#bdbab3}}
.bar.gold{{background:{GOLD};box-shadow:0 0 50px rgba(217,168,69,.55)}}
.bar-y{{margin-top:18px;font:700 34px "Inter";color:rgba(244,241,234,.8)}}
.segs{{margin:18px auto 0;width:260px;display:flex;gap:8px}}
.seg{{flex:1;height:18px;border-radius:3px;background:rgba(255,255,255,.12)}}
.bar-l{{margin-top:14px;font:700 30px "Inter";color:#f4f1ea}}
.pcard{{left:130px;top:300px;width:1020px;height:450px;padding:50px 60px}}
.pf-lab{{display:flex;align-items:center;gap:14px;font:800 26px "Inter";letter-spacing:.14em;color:#5b5850}}
.pf-lab i{{width:22px;height:22px;background:{GOLD};border-radius:3px}}
.pf-name{{margin-top:36px;font:700 88px "Caladea";letter-spacing:-.01em}}
.pf-l{{margin-top:34px;font:700 40px "Inter";color:#2b2a26}}
.pf-l2{{margin-top:10px;font:600 32px "Inter";color:#6b675e}}
.badge{{position:absolute;display:flex;flex-direction:column;align-items:center}}
.badge span{{margin-top:-30px;font:700 32px "Inter";color:#f4f1ea;text-shadow:0 2px 10px rgba(0,0,0,.7)}}
.badge .crest{{width:180px;margin:0 0 44px;border-radius:50%;box-shadow:0 0 0 6px rgba(217,168,69,.9),0 0 50px rgba(217,168,69,.6)}}
.arc-l{{position:absolute;left:0;right:0;top:92px;text-align:center;font:800 36px "Inter";color:{GOLD};text-shadow:0 0 18px rgba(217,168,69,.5)}}
.big-word{{position:absolute;left:0;right:0;top:350px;text-align:center}}
.big-word span{{display:inline-block;font:900 260px/1 "Inter Display";letter-spacing:-.04em;color:#f4f1ea;text-shadow:0 10px 60px rgba(0,0,0,.6)}}
.strike{{position:absolute;left:470px;right:470px;top:140px;height:26px;background:{GOLD};border-radius:13px;transform:rotate(-4deg);transform-origin:0 50%;box-shadow:0 0 30px rgba(217,168,69,.7)}}
.dh{{position:absolute;left:0;right:0;top:150px;text-align:center;font:800 64px "Inter Display";letter-spacing:-.01em}}
.dh .w{{display:inline-block}}
.dcards{{position:absolute;left:0;right:0;top:340px;display:flex;justify-content:center;gap:34px}}
.dcard{{width:250px;height:340px;border-radius:14px;background:rgba(18,18,20,.72);border:3px solid rgba(255,255,255,.2);
display:flex;flex-direction:column;align-items:center;justify-content:center;gap:16px}}
.dcard b{{font:900 120px/1 "Inter Display";color:{GOLD}}}
.dcard span{{font:700 30px "Inter";color:rgba(244,241,234,.75);letter-spacing:.08em;text-transform:uppercase}}
.ring-t{{fill:none;stroke:rgba(255,255,255,.12);stroke-width:56}}
.ring{{fill:none;stroke:{GOLD};stroke-width:56;filter:drop-shadow(0 0 14px rgba(217,168,69,.8))}}
.ring-n{{position:absolute;left:560px;width:400px;top:455px;text-align:center;font:900 150px/1 "Inter Display";letter-spacing:-.03em;font-variant-numeric:tabular-nums}}
.ring-side{{position:absolute;left:1120px;top:330px;width:700px}}
.rs-t{{margin-top:-10px;font:700 40px/1.3 "Inter";color:#f4f1ea}}
.stamp{{position:absolute;left:470px;top:830px;padding:18px 34px;border:8px solid {GOLD};border-radius:10px;font:900 74px "Inter Display";
letter-spacing:.04em;color:{GOLD};text-shadow:0 0 20px rgba(217,168,69,.5);box-shadow:0 0 30px rgba(217,168,69,.35)}}
.imm{{position:absolute;left:0;right:0;bottom:90px;text-align:center;font:900 110px "Inter Display";letter-spacing:-.02em}}
.imm .w{{display:inline-block}}
.plus{{position:absolute;left:400px;top:470px;font:900 120px "Inter Display";color:{GOLD};text-shadow:0 0 24px rgba(217,168,69,.6)}}
.id-card{{position:absolute;inset:0;background:radial-gradient(ellipse 60% 70% at 50% 45%,#8c8b90 0%,#5c5c60 45%,#2e2e31 100%)}}
.id-glow{{position:absolute;left:560px;top:120px;width:800px;height:640px;background:radial-gradient(closest-side,rgba(217,168,69,.55),rgba(217,168,69,0))}}
.id-scr{{position:absolute;left:{960 - 230 + 33}px;top:{170 + 124}px;width:{int(460 * 0.66)}px;height:{int(460 * 0.52)}px;background:#fff;border-radius:18px}}
.id-word{{position:absolute;left:0;right:0;top:640px;text-align:center;font:900 124px "Inter Display";letter-spacing:.06em;color:#f4f1ea;text-shadow:0 6px 30px rgba(0,0,0,.45)}}
.id-word .L,.id-word .L2{{display:inline-block}}
.id-word .w2{{color:{GOLD};text-shadow:0 0 30px rgba(217,168,69,.45)}}
.id-line{{position:absolute;left:560px;width:800px;top:800px;height:6px;background:{GOLD};transform-origin:50% 50%;box-shadow:0 0 20px rgba(217,168,69,.7)}}
.id-sweep{{position:absolute;left:760px;top:0;width:260px;height:1080px;background:linear-gradient(100deg,rgba(255,255,255,0),rgba(255,255,255,.22),rgba(255,255,255,0));mix-blend-mode:screen}}
"""

    FONTS = {"InterDisplay-Black.otf": ("Inter Display", 900), "InterDisplay-ExtraBold.otf": ("Inter Display", 800),
             "InterDisplay-Bold.otf": ("Inter Display", 700), "Inter-ExtraBold.otf": ("Inter", 800),
             "Inter-Bold.otf": ("Inter", 700), "Inter-SemiBold.otf": ("Inter", 600), "Caladea-Bold.ttf": ("Caladea", 700)}

    def write(self):
        faces = ""
        for f, (fam, wt) in self.FONTS.items():
            src = next(Path("/usr/share/fonts").rglob(f))
            shutil.copy(src, self.out / "assets/fonts" / f)
            faces += f'@font-face{{font-family:"{fam}";src:url(assets/fonts/{f});font-weight:{wt};}}\n'
        shutil.copy(ROOT / "node_modules/gsap/dist/gsap.min.js", self.out / "assets/js/gsap.min.js")
        for f in ("hyperframes.json", "meta.json"):
            shutil.copy(ROOT / "pipeline/hf_template" / f, self.out / f)
        end = self.end
        page = f'''<!doctype html>
<html lang="en"><head><meta charset="UTF-8" /><meta name="viewport" content="width={W}, height={H}" />
<script src="assets/js/gsap.min.js"></script><style>{faces}{self.CSS}</style></head><body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{end:.3f}" data-width="{W}" data-height="{H}">
{chr(10).join(self.els)}
<audio id="mix" class="clip" src="assets/a/mix.wav" data-start="0" data-duration="{end:.3f}"></audio>
</div>
<script>
const tl = gsap.timeline({{ paused: true }});
{chr(10).join(self.js)}
tl.to({{}},{{duration:{end:.3f}}},0);
window.__timelines["main"] = tl;
tl.seek(0);
</script></body></html>'''
        (self.out / "index.html").write_text(page, encoding="utf-8")

    def mix(self):
        """Voice + bed (side-chain ducked under the voice) + effects + theme, loudness-normalised."""
        end, tid = self.end, self.t_ident
        sfx_dir = CH / "media/sfx2"
        ins = ["-i", self.proj / "vo/vo.wav", "-i", self.proj / "music/bed_a.mp3", "-i", CH / "media/theme/theme_short.mp3"]
        fl = [f"[0:a]atrim=0:{tid:.3f},afade=t=out:st={tid - .08:.3f}:d=0.08,aresample=48000,pan=stereo|c0=c0|c1=c0,asplit=2[vo][key]",
              f"[1:a]aresample=48000,volume=-17dB,afade=t=in:d=0.4,afade=t=out:st={tid - .5:.3f}:d=0.5,atrim=0:{tid:.3f}[bedr]",
              "[bedr][key]sidechaincompress=threshold=0.03:ratio=4:attack=40:release=450:makeup=1[bed]",
              f"[2:a]aresample=48000,volume=-6dB,adelay={int(tid * 1000)}|{int(tid * 1000)}[th]"]
        labels = ["[vo]", "[bed]", "[th]"]
        for i, (t, name, db) in enumerate(self.sfx):
            ins += ["-i", sfx_dir / f"{name}.mp3"]
            n = 3 + i
            norm = "loudnorm=I=-20:TP=-2," if name == "pop_a" else ""
            fl.append(f"[{n}:a]aresample=48000,{norm}volume={db - 6:.1f}dB,adelay={int(max(0, t) * 1000)}|{int(max(0, t) * 1000)}[s{i}]")
            labels.append(f"[s{i}]")
        fl.append(f"{''.join(labels)}amix=inputs={len(labels)}:normalize=0:duration=longest,atrim=0:{end:.3f},"
                  f"afade=t=out:st={end - .4:.3f}:d=0.4[pre]")
        fl.append("[pre]loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000[out]")
        out = self.out / "assets/a/mix.wav"
        run(["ffmpeg", "-v", "error", "-y", *ins, "-filter_complex", ";".join(fl), "-map", "[out]", "-ac", "2", out])
        return out


def main(argv):
    proj = Path(argv[0])
    h = Hook(proj).build()
    h.mix()
    h.write()
    print(f"build2 written: {h.end:.2f}s, {len(h.els)} elements, {len(h.sfx)} sfx")
    if "--render" in argv:
        from pipeline.hf import render
        render(h.out, proj / "out/hook_v2_raw.mp4", fps=FPS, quality="high")


if __name__ == "__main__":
    main(sys.argv[1:])
