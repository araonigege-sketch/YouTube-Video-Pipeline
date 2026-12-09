"""Football Telly pages added in the level-up (LEVEL_UP.md 3-6): the Telly composer inherits these.

  - {at: ..., page: wop, src: cut/<key>.png, word: "Rescue?", word_at: "phrase", side: center|left|right}
        a 200 px glowing word across the person, the cut-out in front of part of it (depth)
  - {at: ..., page: lineup, items: [{src: cut/<key>.png, t: "Canal+", a: "phrase"}, ...], word: "...", word_at: "..."}
        2-5 cut-outs in depth (the middle one largest), sliding in one by one, each with a name pill
  - {at: ..., page: bars, title: "...", prefix: "€", suffix: "m", items: [{t: "beIN 2020", v: 332, a: "phrase",
       tone: gold|muted|green|red, note: "2 matches"}], band: {from: 350, to: 400, t: "Reserve price", a: "phrase"}}
        money bars that grow (3D caps), counters on top, optional dashed band for a target range
  - {at: ..., page: pie, value: 13, t: "CVC's slice", sub: "...", at_value: "phrase", forever: true}
        a donut, the slice sweeping in gold, a dashed ring turning; the number counts up in the middle
  - {at: ..., page: stack, value: 1500, prefix: "€", suffix: "m", t: "...", bricks: 12, land: "phrase"}
        a stack of gold money bricks dropping into a pile, the total counting up
  - {at: ..., page: brand, src: logos/<key>.png, label: "...", value: 814, prefix: "€", suffix: "m", land: "phrase", sub: "..."}
        one logo on a cream plate (readable whatever its colours), an optional counted number and line under it
  - {at: ..., page: brands, items: [{src: logos/<key>.png, t: "Mediapro", a: "phrase", x_at: "phrase"}], word: "...", word_at: "..."}
        2-5 logo plates in a row, each popping in; x_at closes a gold ring and a thin slash over it (gone / walked away)
  - {at: ..., page: eras, start: 1984, end: 2032, title: "...", items: [{from: 1984, to: 2020, src: logos/<key>.png,
       t: "Canal+", a: "phrase", tone: gold|muted|red}]}
        a timeline of who held the rights: each era grows along the axis with its logo above it
  - {at: ..., page: quote, src: cut/<key>.png, side: left|right, text: "...*marked*...", who: "Name, role", mark_at: "phrase", plain: true}
        a big quotation (plain: no quote mark, for a summary of what someone said) beside the speaker; the marked words light up gold on mark_at
Paper proof cards are a variant of the headline page (`paper: true`): a light card tilted in 3D, the *marked*
phrase gets a gold box drawn round it.
"""
from __future__ import annotations

import re

from channels.mr_davos.typo import esc


def _num(v: float) -> str:
    return f"{v:,.1f}".rstrip("0").rstrip(".") if v != int(v) else f"{int(v):,}"


class Pages2:
    # ---- word on person
    def wop(self, s, t0, t1):
        gid = self.nid("wp")
        side = s.get("side", "center")
        px = {"center": "left:50%;margin-left:-500px", "left": "left:80px", "right": "right:80px"}[side]
        word = self._markup(s["word"])
        self.add(gid, t0, t1, f'<div class="halo"></div><div class="wp-word">{word}</div>'
                              f'<div class="co-wrap wp-person" style="{px}">{self._cutimg(s["src"], "co wp-img")}</div>', z=10, cls="page")
        self.tw(f'tl.fromTo("#{gid} .wp-person",{{opacity:0,y:120,filter:"blur(8px)"}},{{opacity:1,y:0,filter:"blur(0px)",duration:0.45,'
                f'ease:"expo.out"}},{t0:.3f});')
        self.cue(t0, "whoosh")
        ta = self.t(s["word_at"], t0, 0.05) if s.get("word_at") else t0 + 0.35
        self.tw(f'tl.fromTo("#{gid} .wp-word",{{opacity:0,scale:1.35,letterSpacing:"0.08em",filter:"blur(14px)"}},'
                f'{{opacity:1,scale:1,letterSpacing:"-0.04em",filter:"blur(0px)",duration:0.5,ease:"expo.out"}},{ta:.3f});')
        self.tw(f'tl.fromTo("#{gid} .wp-word",{{x:-30}},{{x:30,duration:{max(0.5, t1 - ta):.3f},ease:"none",immediateRender:false}},{ta:.3f});')
        self.cue(ta, "hit")

    # ---- lineup
    def lineup(self, s, t0, t1):
        gid = self.nid("lu")
        items = s["items"]
        n = len(items)
        mid = (n - 1) / 2
        cells = []
        for k, it in enumerate(items):
            d = abs(k - mid)
            sc = 1 - 0.12 * d
            x = 960 + (k - mid) * (1500 / max(1, n - 1) if n > 1 else 0) * 0.9
            z = 10 - int(d * 2)
            dim = 1 - 0.18 * d
            pill = f'<div class="lu-pill">{esc(it.get("t", ""))}</div>' if it.get("t") else ""
            cells.append(f'<div class="lu-cell" id="{gid}c{k}" style="left:{x - 380:.0f}px;z-index:{z};--s:{sc:.2f};filter:brightness({dim:.2f})">'
                         f'{self._cutimg(it["src"], "co lu-img")}{pill}</div>')
        self.add(gid, t0, t1, f'<div class="halo"></div><div class="lu">{"".join(cells)}</div>', z=10, cls="page")
        for k, it in enumerate(items):
            ta = self.t(it["a"], t0, 0.05) if it.get("a") else t0 + 0.18 * k
            dx = (k - mid) * 140 or 0
            self.tw(f'tl.fromTo("#{gid}c{k}",{{opacity:0,x:{dx:.0f},y:160}},{{opacity:1,x:0,y:0,duration:0.5,ease:"expo.out"}},{ta:.3f});')
            self.cue(ta, "whoosh" if k == 0 else "swish")
            if it.get("t"):
                self.tw(f'tl.fromTo("#{gid}c{k} .lu-pill",{{opacity:0,scale:0.6}},{{opacity:1,scale:1,duration:0.35,ease:"back.out(2)"}},{ta + 0.2:.3f});')
        if s.get("word"):
            ta = self.t(s["word_at"], t0, 0.05) if s.get("word_at") else t0 + 1.0
            self.word(gid + "w", s["word"], ta, "kw lu-word")

    # ---- money bars
    def bars(self, s, t0, t1):
        gid = self.nid("ba")
        items = s["items"]
        pre, suf = s.get("prefix", ""), s.get("suffix", "")
        top = float(s.get("max") or max([float(i["v"]) for i in items] + [float(s["band"]["to"]) if s.get("band") else 0]) * 1.08)
        H, BASE, W = 600, 880, 1500
        n = len(items)
        bw = min(230, W / n * 0.55)
        tones = {"gold": "ba-gold", "muted": "ba-muted", "green": "ba-green", "red": "ba-red"}
        cols = []
        for k, it in enumerate(items):
            x = 210 + W * (k + 0.5) / n
            h = H * float(it["v"]) / top
            note = f'<div class="ba-note">{esc(it["note"])}</div>' if it.get("note") else ""
            cols.append(f'<div class="ba-col {tones[it.get("tone", "gold")]}" id="{gid}b{k}" style="left:{x - bw / 2:.0f}px;width:{bw:.0f}px">'
                        f'<div class="ba-bar" style="height:{h:.0f}px"><i class="ba-cap"></i><i class="ba-side"></i>'
                        f'<div class="ba-v num">{esc(pre)}0{esc(suf)}</div></div><div class="ba-t">{esc(it["t"])}</div>{note}</div>')
        band = ""
        if s.get("band"):
            b = s["band"]
            y0, y1 = BASE - H * float(b["to"]) / top, BASE - H * float(b["from"]) / top
            band = (f'<div class="ba-band" style="top:{y0:.0f}px;height:{max(4, y1 - y0):.0f}px"><span>{esc(b.get("t", ""))}</span></div>')
        title = f'<div class="ba-title">{self._markup(s["title"])}</div>' if s.get("title") else ""
        self.add(gid, t0, t1, f'<div class="halo"></div>{title}<div class="ba-floor"></div>{band}{"".join(cols)}', z=10, cls="page")
        if title:
            self.rise(f"#{gid} .ba-title", t0, 0.4, 20)
        self.tw(f'tl.fromTo("#{gid} .ba-floor",{{scaleX:0}},{{scaleX:1,duration:0.5,ease:"expo.out"}},{t0:.3f});')
        self.cue(t0, "whoosh")
        for k, it in enumerate(items):
            ta = self.t(it["a"], t0, 0.05) if it.get("a") else t0 + 0.25 + 0.35 * k
            d = 0.7
            self.tw(f'tl.fromTo("#{gid}b{k} .ba-bar",{{scaleY:0}},{{scaleY:1,duration:{d},ease:"expo.out"}},{ta:.3f});')
            self.tw(f'tl.fromTo("#{gid}b{k} .ba-t,#{gid}b{k} .ba-note",{{opacity:0,y:20}},{{opacity:1,y:0,duration:0.35}},{ta:.3f});')
            v = float(it["v"])
            dec = 1 if v != int(v) else 0
            self._count(f"#{gid}b{k} .ba-v", ta, d, v, pre, suf, dec)
            self.cue(ta, "sub" if it.get("tone") in ("red",) else "pop")
        if s.get("band"):
            b = s["band"]
            tb = self.t(b["a"], t0, 0.05) if b.get("a") else t0 + 0.2
            self.tw(f'tl.fromTo("#{gid} .ba-band",{{opacity:0,scaleX:0}},{{opacity:1,scaleX:1,duration:0.5,ease:"expo.out"}},{tb:.3f});')
            self.cue(tb, "ding")

    def _count(self, sel, t, d, v, pre="", suf="", dec=0):
        self.tw(f'(function(){{var o={{v:0}},el=document.querySelector("{sel}");tl.fromTo(o,{{v:0}},{{v:{v},duration:{d:.3f},ease:"expo.out",'
                f'onUpdate:function(){{el.textContent="{pre}"+o.v.toLocaleString("en-GB",{{minimumFractionDigits:{dec},maximumFractionDigits:{dec}}})+"{suf}";}}}},{t:.3f});}})();')

    # ---- donut
    def pie(self, s, t0, t1):
        gid = self.nid("pi")
        v = float(s["value"])
        R = 300
        svg = (f'<svg class="pi-svg" viewBox="-460 -460 920 920" width="920" height="920">'
               f'<circle class="pi-dash" r="{R + 90}"/><circle class="pi-base" r="{R}"/>'
               f'<circle class="pi-slice" r="{R}" pathLength="100" stroke-dasharray="0 100" transform="rotate(-90)"/></svg>')
        sub = f'<div class="pi-sub">{self._markup(s["sub"])}</div>' if s.get("sub") else ""
        inner = (f'<div class="halo"></div><div class="pi">{svg}<div class="pi-c"><div class="pi-v num">0%</div>'
                 f'<div class="pi-t">{esc(s.get("t", ""))}</div></div></div>{sub}')
        if s.get("forever"):
            inner += '<div class="pi-inf">∞</div>'
        self.add(gid, t0, t1, inner, z=10, cls="page")
        self.tw(f'tl.fromTo("#{gid} .pi-base",{{strokeDashoffset:1,opacity:0}},{{opacity:1,duration:0.4}},{t0:.3f});')
        self.tw(f'tl.fromTo("#{gid} .pi-dash",{{rotation:0,opacity:0,transformOrigin:"50% 50%"}},{{rotation:90,opacity:1,'
                f'duration:{t1 - t0:.3f},ease:"none"}},{t0:.3f});')
        ta = self.t(s["at_value"], t0, 0.05) if s.get("at_value") else t0 + 0.4
        self.tw(f'tl.fromTo("#{gid} .pi-slice",{{strokeDasharray:"0 100"}},{{strokeDasharray:"{v} {100 - v}",duration:0.9,ease:"expo.out"}},{ta:.3f});')
        self._count(f"#{gid} .pi-v", ta, 0.9, v, "", "%", 0 if v == int(v) else 1)
        self.rise(f"#{gid} .pi-t", ta + 0.2, 0.4, 14)
        self.cue(ta, "hit")
        if sub:
            self.rise(f"#{gid} .pi-sub", ta + 0.5, 0.4, 14)
        if s.get("forever"):
            tf = self.t(s["forever_at"], t0, 0.05) if s.get("forever_at") else ta + 1.0
            self.tw(f'tl.fromTo("#{gid} .pi-inf",{{opacity:0,scale:0.4,rotation:-30}},{{opacity:1,scale:1,rotation:0,duration:0.5,'
                    f'ease:"back.out(2)"}},{tf:.3f});')
            self.cue(tf, "ding")

    # ---- money stack
    def stack(self, s, t0, t1):
        gid = self.nid("sk")
        n = int(s.get("bricks", 12))
        pre, suf, v = s.get("prefix", ""), s.get("suffix", ""), float(s["value"])
        bricks = []
        cols = 3
        for k in range(n):
            row, col = divmod(k, cols)
            off = 24 if row % 2 else 0
            bricks.append(f'<i class="sk-b" style="left:{col * 210 + off}px;bottom:{row * 62}px"></i>')
        rows = (n + cols - 1) // cols
        lab = f'<div class="sk-t">{self._markup(s["t"])}</div>' if s.get("t") else ""
        self.add(gid, t0, t1, f'<div class="halo"></div><div class="sk-pile" style="height:{rows * 62 + 70}px">{"".join(bricks)}</div>'
                              f'<div class="sk-txt"><div class="sk-v num">{esc(pre)}0{esc(suf)}</div>{lab}</div>', z=10, cls="page")
        tl_ = self.t(s["land"], t0, 0.0) if s.get("land") else t0 + 1.2
        span = max(0.5, tl_ - t0 - 0.15)
        each = span / n
        self.tw(f'tl.fromTo("#{gid} .sk-b",{{opacity:0,y:-500,rotation:-6}},{{opacity:1,y:0,rotation:0,duration:0.35,ease:"bounce.out",'
                f'stagger:{each:.3f}}},{t0 + 0.1:.3f});')
        for k in range(min(n, 6)):
            self.cue(t0 + 0.1 + 0.3 + k * each * n / min(n, 6), "coin")
        self._count(f"#{gid} .sk-v", t0 + 0.1, span + 0.2, v, pre, suf, 0 if v == int(v) else 1)
        self.tw(f'tl.to("#{gid} .sk-v",{{keyframes:[{{scale:1.12,duration:0.001}},{{scale:1,duration:0.5,ease:"back.out(2)"}}]}},{tl_:.3f});')
        if lab:
            self.rise(f"#{gid} .sk-t", tl_, 0.4, 14)
        self.cue(tl_, "hit")

    # ---- logos
    def _plate(self, src, cls="bd-plate"):
        return f'<div class="{cls}"><img src="{self.cut(src)}"/></div>'

    def brand(self, s, t0, t1):
        gid = self.nid("bd")
        pre, suf = s.get("prefix", ""), s.get("suffix", "")
        lab = f'<div class="bd-lab">{self._markup(s["label"])}</div>' if s.get("label") else ""
        val = f'<div class="bd-v num">{esc(pre)}0{esc(suf)}</div>' if "value" in s else ""
        sub = f'<div class="bd-sub">{self._markup(s["sub"])}</div>' if s.get("sub") else ""
        self.add(gid, t0, t1, f'<div class="halo"></div><div class="bd">{lab}{self._plate(s["src"])}{val}{sub}</div>', z=10, cls="page")
        self.tw(f'tl.fromTo("#{gid} .bd-plate",{{opacity:0,scale:0.7,rotationX:35,transformPerspective:1200,filter:"blur(10px)"}},'
                f'{{opacity:1,scale:1,rotationX:0,filter:"blur(0px)",duration:0.5,ease:"back.out(1.6)"}},{t0:.3f});')
        self.tw(f'tl.fromTo("#{gid} .bd-plate",{{y:0}},{{y:-14,duration:{max(0.5, t1 - t0 - 0.5):.3f},ease:"sine.inOut",immediateRender:false}},{t0 + 0.5:.3f});')
        self.cue(t0, "whoosh")
        if lab:
            self.rise(f"#{gid} .bd-lab", t0 + 0.1, 0.4, 16)
        tv = self.t(s["land"], t0, 0.0) if s.get("land") else t0 + 0.9
        if val:
            v = float(s["value"])
            self._count(f"#{gid} .bd-v", t0 + 0.25, max(0.4, tv - t0 - 0.25), v, pre, suf, 0 if v == int(v) else 1)
            self.tw(f'tl.fromTo("#{gid} .bd-v",{{opacity:0}},{{opacity:1,duration:0.2}},{t0 + 0.25:.3f});')
            self.tw(f'tl.to("#{gid} .bd-v",{{keyframes:[{{scale:1.12,duration:0.001}},{{scale:1,duration:0.45,ease:"back.out(2)"}}]}},{tv:.3f});')
            self.cue(tv, "hit")
        if sub:
            self.rise(f"#{gid} .bd-sub", (tv if val else t0 + 0.35) + 0.1, 0.4, 14)

    def brands(self, s, t0, t1):
        gid = self.nid("bs")
        items = s["items"]
        tiles = "".join(f'<div class="bs-tile" id="{gid}i{k}">{self._plate(it["src"], "bs-plate")}'
                        f'<svg class="bs-x" viewBox="0 0 300 300" width="300" height="300"><circle cx="150" cy="150" r="138" pathLength="1"/>'
                        f'<path d="M248 52L52 248" pathLength="1"/></svg>'
                        f'<div class="bs-t">{esc(it.get("t", ""))}</div></div>' for k, it in enumerate(items))
        self.add(gid, t0, t1, f'<div class="halo"></div><div class="bs-row">{tiles}</div>', z=10, cls="page")
        for k, it in enumerate(items):
            ta = self.t(it["a"], t0, 0.05) if it.get("a") else t0 + 0.15 * k
            self.tw(f'tl.fromTo("#{gid}i{k}",{{opacity:0,y:90,scale:0.8}},{{opacity:1,y:0,scale:1,duration:0.42,ease:"back.out(1.7)"}},{ta:.3f});')
            self.cue(ta, "pop")
            if it.get("x_at"):
                tx = self.t(it["x_at"], t0, 0.05)
                self.tw(f'tl.fromTo("#{gid}i{k} .bs-x circle",{{strokeDashoffset:1}},{{strokeDashoffset:0,duration:0.38,ease:"power2.inOut",immediateRender:false}},{tx:.3f});')
                self.tw(f'tl.fromTo("#{gid}i{k} .bs-x path",{{strokeDashoffset:1}},{{strokeDashoffset:0,duration:0.26,ease:"power3.in",immediateRender:false}},{tx + 0.25:.3f});')
                self.tw(f'tl.to("#{gid}i{k} .bs-plate",{{opacity:0.35,filter:"grayscale(1)",duration:0.35}},{tx + 0.4:.3f});')
                self.tw(f'tl.to("#{gid}i{k} .bs-t",{{opacity:0.45,duration:0.35}},{tx + 0.4:.3f});')
                self.cue(tx + 0.25, "swish")
        if s.get("word"):
            ta = self.t(s["word_at"], t0, 0.05) if s.get("word_at") else t0 + 1.0
            self.word(gid + "w", s["word"], ta, "kw bs-word")

    def eras(self, s, t0, t1):
        gid = self.nid("er")
        a, b = float(s["start"]), float(s["end"])
        X0, X1 = 170, 1750
        X = lambda y: X0 + (X1 - X0) * (float(y) - a) / (b - a)
        ticks = sorted({a, b} | {float(it["from"]) for it in s["items"]} | {float(it["to"]) for it in s["items"]})
        tk = "".join(f'<div class="er-tick" style="left:{X(y):.0f}px"><span>{int(y)}</span></div>' for y in ticks)
        segs = []
        for k, it in enumerate(s["items"]):
            x0, x1 = X(it["from"]), X(it["to"])
            row = k % 2
            segs.append(f'<div class="er-seg er-{it.get("tone", "gold")}" id="{gid}s{k}" style="left:{x0:.0f}px;width:{max(8, x1 - x0):.0f}px"></div>'
                        f'<div class="er-lab" id="{gid}l{k}" style="left:{(x0 + x1) / 2:.0f}px;top:{250 + row * 200}px">'
                        f'{self._plate(it["src"], "er-plate") if it.get("src") else ""}<div class="er-t">{esc(it.get("t", ""))}</div>'
                        f'<i class="er-stem" style="height:{360 - row * 200}px"></i></div>')
        title = f'<div class="er-title">{self._markup(s["title"])}</div>' if s.get("title") else ""
        self.add(gid, t0, t1, f'<div class="halo"></div>{title}<div class="er-axis"></div>{tk}{"".join(segs)}', z=10, cls="page")
        if title:
            self.rise(f"#{gid} .er-title", t0, 0.4, 18)
        self.tw(f'tl.fromTo("#{gid} .er-axis",{{scaleX:0}},{{scaleX:1,duration:0.5,ease:"expo.out"}},{t0:.3f});')
        self.tw(f'tl.fromTo("#{gid} .er-tick",{{opacity:0}},{{opacity:1,duration:0.3,stagger:0.03}},{t0 + 0.2:.3f});')
        self.cue(t0, "whoosh")
        for k, it in enumerate(s["items"]):
            ta = self.t(it["a"], t0, 0.05) if it.get("a") else t0 + 0.3 + 0.4 * k
            self.tw(f'tl.fromTo("#{gid}s{k}",{{scaleX:0}},{{scaleX:1,duration:0.55,ease:"expo.out"}},{ta:.3f});')
            self.tw(f'tl.fromTo("#{gid}l{k}",{{opacity:0,y:30}},{{opacity:1,y:0,duration:0.4,ease:"back.out(1.6)"}},{ta + 0.1:.3f});')
            self.cue(ta, "sub" if it.get("tone") == "red" else "pop")

    def quote(self, s, t0, t1):
        gid = self.nid("qt")
        side = s.get("side", "left")
        person = ""
        if s.get("src"):
            person = f'<div class="co-wrap qt-person" style="{side}:40px">{self._cutimg(s["src"], "co qt-img")}</div>'
        tpos = ("right:120px" if side == "left" else "left:120px") if person else "left:50%;margin-left:-720px"
        qm = "" if s.get("plain") else '<div class="qt-q">“</div>'
        txt = re.sub(r"\*(.+?)\*", lambda m: f'<span class="qt-mark">{m.group(1)}</span>', esc(s["text"]))
        self.add(gid, t0, t1, f'<div class="halo"></div>{person}<div class="qt" style="{tpos}">{qm}'
                              f'<div class="qt-t">{txt}</div><div class="qt-who">{esc(s.get("who", ""))}</div></div>', z=10, cls="page")
        if person:
            self.tw(f'tl.fromTo("#{gid} .qt-person",{{opacity:0,x:{-90 if side == "left" else 90}}},{{opacity:1,x:0,duration:0.55,ease:"power3.out"}},{t0:.3f});')
            self.drift(f"#{gid} .qt-img", t0, t1, 1.0, 1.04, 0, -6)
        if not s.get("plain"):
            self.tw(f'tl.fromTo("#{gid} .qt-q",{{opacity:0,scale:0.4,rotation:-20}},{{opacity:1,scale:1,rotation:0,duration:0.45,ease:"back.out(2)"}},{t0 + 0.1:.3f});')
        self.rise(f"#{gid} .qt-t", t0 + 0.2, 0.42, 24)
        self.rise(f"#{gid} .qt-who", t0 + 0.45, 0.4, 14)
        self.cue(t0, "paper")
        if s.get("mark_at"):
            tm = self.t(s["mark_at"], t0, 0.05)
            self.tw(f'tl.fromTo("#{gid} .qt-mark",{{color:"{self.p["cream"]}",textShadow:"0 0 0 rgba(217,168,69,0)"}},'
                    f'{{color:"{self.p["gold"]}",textShadow:"0 0 26px rgba(217,168,69,.7)",duration:0.35,immediateRender:false}},{tm:.3f});')
            self.cue(tm, "ding")

    def _markup(self, text):
        import re
        return re.sub(r"\*(.+?)\*", lambda m: f'<span style="color:{self.p["gold"]}">{m.group(1)}</span>', esc(text))

    @staticmethod
    def css2(p, glow) -> str:
        return f"""
.wp-word{{position:absolute;left:0;right:0;top:66%;transform:translateY(-50%);text-align:center;font-family:Sora;font-weight:800;
  font-size:230px;line-height:.92;letter-spacing:-0.04em;color:{p['cream']};text-shadow:0 0 30px rgba(217,168,69,.6),0 0 90px rgba(217,168,69,.3)}}
.wp-person{{width:1000px;height:1080px}}
.wp-img{{max-width:1000px;max-height:1060px}}
.lu{{position:absolute;inset:0}}
.lu-cell{{position:absolute;bottom:0;width:760px;height:1000px;display:flex;align-items:flex-end;justify-content:center;transform-origin:50% 100%}}
.lu-cell .lu-img{{max-width:760px;max-height:960px;transform:scale(var(--s));transform-origin:50% 100%}}
.lu-pill{{position:absolute;bottom:70px;left:50%;transform:translateX(-50%);padding:12px 30px;border-radius:40px;white-space:nowrap;
  background:rgba(14,12,9,.88);border:2px solid {p['gold']};font-weight:800;font-size:40px;color:{p['cream']};box-shadow:0 0 24px rgba(217,168,69,.45)}}
.lu-word{{position:absolute;left:0;right:0;top:90px;text-align:center}}
.ba-title{{position:absolute;left:0;right:0;top:70px;text-align:center;font-weight:800;font-size:66px;letter-spacing:-0.02em;text-shadow:{glow}}}
.ba-floor{{position:absolute;left:150px;right:150px;top:880px;height:3px;background:linear-gradient(90deg,transparent,{p['gold']},transparent);
  box-shadow:0 0 16px rgba(217,168,69,.7)}}
.ba-col{{position:absolute;top:0;height:880px}}
.ba-bar{{position:absolute;left:0;right:0;bottom:0;transform-origin:50% 100%;border-radius:6px 6px 0 0}}
.ba-cap{{position:absolute;left:0;right:0;top:-18px;height:18px;transform:skewX(-45deg);transform-origin:0 100%;filter:brightness(1.35)}}
.ba-side{{position:absolute;top:0;bottom:0;right:-18px;width:18px;transform:skewY(-45deg);transform-origin:0 0;filter:brightness(.6)}}
.ba-gold .ba-bar,.ba-gold i{{background:linear-gradient(180deg,#FFE29A,{p['gold']} 40%,#9C6B18)}}
.ba-muted .ba-bar,.ba-muted i{{background:linear-gradient(180deg,#9A9184,#5E574E)}}
.ba-green .ba-bar,.ba-green i{{background:linear-gradient(180deg,#9BE7B2,{p['green']} 45%,#226B3B)}}
.ba-red .ba-bar,.ba-red i{{background:linear-gradient(180deg,#F39A8A,{p['red']} 45%,#7E2618)}}
.ba-gold .ba-bar{{box-shadow:0 0 40px rgba(217,168,69,.45)}}
.ba-v{{position:absolute;z-index:2;left:-80px;right:-80px;top:-104px;text-align:center;font-size:70px;color:{p['cream']};text-shadow:{glow};white-space:nowrap}}
.ba-t{{position:absolute;left:-90px;right:-90px;top:905px;text-align:center;font-weight:800;font-size:38px;line-height:1.1}}
.ba-note{{position:absolute;left:-90px;right:-90px;top:996px;text-align:center;font-weight:600;font-size:28px;color:rgba(243,234,215,.65)}}
.ba-band{{position:absolute;left:150px;right:150px;border-top:3px dashed {p['gold_hi']};border-bottom:3px dashed {p['gold_hi']};
  background:rgba(217,168,69,.10);transform-origin:0 50%}}
.ba-band span{{position:absolute;left:0;top:-52px;font-weight:800;font-size:34px;color:{p['gold_hi']};text-shadow:0 0 16px rgba(217,168,69,.6)}}
.pi{{position:absolute;left:50%;top:50%;width:920px;height:920px;margin:-480px 0 0 -460px}}
.pi-svg circle{{fill:none}}
.pi-dash{{stroke:rgba(217,168,69,.55);stroke-width:4;stroke-dasharray:6 18}}
.pi-base{{stroke:rgba(243,234,215,.14);stroke-width:110}}
.pi-slice{{stroke:{p['gold']};stroke-width:110;filter:drop-shadow(0 0 24px rgba(217,168,69,.8))}}
.pi-c{{position:absolute;inset:0;display:flex;flex-direction:column;align-items:center;justify-content:center}}
.pi-v{{font-size:200px;line-height:1;color:{p['gold']};text-shadow:0 0 40px rgba(217,168,69,.5)}}
.pi-t{{font-weight:800;font-size:44px;margin-top:10px}}
.pi-sub{{position:absolute;left:0;right:0;bottom:46px;text-align:center;font-weight:700;font-size:40px;color:rgba(243,234,215,.86)}}
.pi-inf{{position:absolute;left:50%;margin-left:420px;top:50%;margin-top:-150px;font-weight:800;font-size:240px;color:{p['gold_hi']};text-shadow:0 0 40px rgba(217,168,69,.7)}}
.sk-pile{{position:absolute;left:230px;bottom:170px;width:680px;transform:scale(1.35);transform-origin:0 100%}}
.sk-b{{position:absolute;width:196px;height:56px;border-radius:6px;background:linear-gradient(180deg,#FFE29A,{p['gold']} 45%,#A8711A);
  box-shadow:inset 0 0 0 3px rgba(255,240,200,.35),0 8px 18px rgba(0,0,0,.5)}}
.sk-b::after{{content:"";position:absolute;left:62px;top:12px;width:72px;height:32px;border-radius:50%;border:3px solid rgba(90,60,10,.45)}}
.sk-txt{{position:absolute;right:140px;top:0;bottom:0;width:860px;display:flex;flex-direction:column;justify-content:center;align-items:flex-end;text-align:right}}
.sk-v{{font-size:200px;line-height:1;color:{p['gold']};text-shadow:0 0 40px rgba(217,168,69,.55),0 8px 40px rgba(0,0,0,.6)}}
.sk-t{{font-weight:800;font-size:56px;margin-top:16px;text-shadow:{glow}}}
.hl-paper .hl{{background:#F4EEE2;border-radius:14px;padding:46px 56px 54px;box-shadow:0 30px 80px rgba(0,0,0,.7),0 0 0 1px rgba(0,0,0,.1);
  transform:translateY(-50%) perspective(1600px) rotateY(-7deg) rotateZ(-1.2deg)}}
.hl-paper .hl-h{{color:#16130F;text-shadow:none}}
.hl-paper .hl-meta{{color:rgba(22,19,15,.6)}}
.hl-paper .hl-name{{color:#16130F}}
.hl-paper .hl-logo{{filter:brightness(.12)}}
.hl-paper .hl-mark{{background:none;color:#16130F;position:relative}}
.hl-paper .hl-box{{position:absolute;left:-12px;right:-12px;top:-4px;bottom:-6px;border:5px solid {p['gold']};border-radius:10px;
  box-shadow:0 0 18px rgba(217,168,69,.6);clip-path:inset(0 100% 0 0)}}
.bd{{position:absolute;inset:0;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:34px}}
.bd-plate{{width:760px;height:380px;border-radius:34px;background:#F4EEE2;display:flex;align-items:center;justify-content:center;
  box-shadow:0 0 0 3px {p['gold']},0 0 60px rgba(217,168,69,.45),0 30px 80px rgba(0,0,0,.6)}}
.bd-plate img{{max-width:600px;max-height:250px;object-fit:contain}}
.bd-lab{{font-weight:800;font-size:52px;color:rgba(243,234,215,.9);text-shadow:{glow}}}
.bd-v{{font-size:170px;line-height:1;color:{p['gold']};text-shadow:0 0 40px rgba(217,168,69,.55)}}
.bd-sub{{font-weight:700;font-size:46px;color:rgba(243,234,215,.86)}}
.bs-row{{position:absolute;left:0;right:0;top:50%;transform:translateY(-50%);display:flex;justify-content:center;gap:60px}}
.bs-tile{{position:relative;width:300px;display:flex;flex-direction:column;align-items:center}}
.bs-plate{{width:300px;height:300px;border-radius:50%;background:#F4EEE2;display:flex;align-items:center;justify-content:center;
  box-shadow:0 0 0 3px {p['gold']},0 0 40px rgba(217,168,69,.4),0 20px 50px rgba(0,0,0,.55)}}
.bs-plate img{{max-width:210px;max-height:150px;object-fit:contain}}
.bs-x{{position:absolute;left:0;top:0;overflow:visible}}
.bs-x circle,.bs-x path{{fill:none;stroke:{p['gold_hi']};stroke-width:7;stroke-linecap:round;stroke-dasharray:1;stroke-dashoffset:1;
  filter:drop-shadow(0 0 10px rgba(217,168,69,.8))}}
.bs-x path{{stroke:{p['cream']};stroke-width:8}}
.bs-t{{margin-top:30px;font-weight:800;font-size:40px;white-space:nowrap}}
.bs-word{{position:absolute;left:0;right:0;top:110px;text-align:center}}
.er-title{{position:absolute;left:0;right:0;top:80px;text-align:center;font-weight:800;font-size:62px;text-shadow:{glow}}}
.er-axis{{position:absolute;left:150px;right:150px;top:820px;height:3px;background:rgba(243,234,215,.35);transform-origin:0 50%}}
.er-tick{{position:absolute;top:812px;width:3px;height:20px;background:rgba(243,234,215,.5)}}
.er-tick span{{position:absolute;top:34px;left:50%;transform:translateX(-50%);font-family:Sora;font-weight:700;font-size:30px;color:rgba(243,234,215,.75)}}
.er-seg{{position:absolute;top:782px;height:34px;border-radius:6px;transform-origin:0 50%}}
.er-gold{{background:linear-gradient(180deg,#FFE29A,{p['gold']} 50%,#9C6B18);box-shadow:0 0 26px rgba(217,168,69,.55)}}
.er-muted{{background:linear-gradient(180deg,#9A9184,#5E574E)}}
.er-red{{background:linear-gradient(180deg,#F39A8A,{p['red']} 50%,#7E2618);box-shadow:0 0 22px rgba(200,70,50,.45)}}
.er-lab{{position:absolute;width:260px;margin-left:-130px;display:flex;flex-direction:column;align-items:center}}
.er-plate{{width:190px;height:110px;border-radius:18px;background:#F4EEE2;display:flex;align-items:center;justify-content:center;
  box-shadow:0 0 0 2px {p['gold']},0 12px 30px rgba(0,0,0,.5)}}
.er-plate img{{max-width:160px;max-height:80px;object-fit:contain}}
.er-t{{margin-top:12px;font-weight:800;font-size:32px;white-space:nowrap}}
.er-stem{{display:block;width:2px;margin-top:8px;background:linear-gradient(180deg,rgba(217,168,69,.8),rgba(217,168,69,.1))}}
.qt-person{{position:absolute;bottom:0;width:860px;height:1040px;display:flex;align-items:flex-end;justify-content:center}}
.qt-img{{max-width:860px;max-height:1020px}}
.qt{{position:absolute;top:50%;transform:translateY(-50%);width:1000px}}
.qt-q{{font-family:Sora;font-weight:800;font-size:300px;line-height:.6;height:150px;color:{p['gold']};text-shadow:0 0 40px rgba(217,168,69,.6)}}
.qt-t{{font-weight:800;font-size:68px;line-height:1.14;letter-spacing:-0.01em;text-shadow:0 6px 30px rgba(0,0,0,.6)}}
.qt-who{{margin-top:34px;font-weight:700;font-size:36px;color:rgba(243,234,215,.7)}}
"""
