"""Reusable story devices for Football Telly scenes (all take the composition `c` and the shot `sh`):

  photo()     a taped polaroid cut-out of a real person, place or event (owner's treatment), with a caption strip
  news()      a boxed news card for lines that report or quote an outlet (Reuters, Il Foglio, Deloitte, FIGC…)
  bars()      a pencil-drawn bar chart: bars grow, the pencil writes each value (CineCode dataviz grammar)
  badge()     a logo on a small paper card
  cue()       a sound on a key highlight (use sparingly)

Photos: Creative Commons / licensed only, credited per episode (projects/<slug>/media/credits.json).
"""
from __future__ import annotations

import html as _html
from pathlib import Path

from channels.paper_explainer import props as p
from channels.paper_explainer import sets as X

INK, INK2, CREAM, MUSTARD, MONEY, BRICK, SKY = p.INK, p.INK2, p.CREAM, p.MUSTARD, p.MONEY, p.BRICK, p.SKY
CREDITS: dict = {}     # photo key -> source record, collected for the description


def _photo_asset(c, path: Path, w: int) -> str:
    """Resize a photo once (long side ~2× display width), copy into the build, return its relative path."""
    from PIL import Image
    path = Path(path)
    cache = path.parent / "_sized"
    cache.mkdir(exist_ok=True)
    out = cache / f"{path.stem}_{w}.jpg"
    if not out.exists() or out.stat().st_mtime < path.stat().st_mtime:      # re-size when the source photo changes
        im = Image.open(path).convert("RGB")
        im.thumbnail((w * 2, w * 2), Image.LANCZOS)
        im.save(out, quality=88)
    return c.asset(out)


def photo(c, sh, t, path, caption, x, y, w=520, h=None, rot=-3, how="drop", focus="50% 40%", credit=None, out=None):
    """A polaroid: white frame, photo cropped to the window (object-position = focus), caption in caps, a strip of tape.
    (x, y) is the centre. how: drop (falls in and settles) | pop | fade | None (already there)."""
    i = c.uid("ph")
    if t <= sh.t0 + 0.02:
        how = None
    h = h or int(w * 0.72)
    src = _photo_asset(c, path, w)
    sh.top.append(
        f'<div class="tx" style="left:{x}px;top:{y}px;transform:translate(-50%,-50%) rotate({rot}deg);">'
        f'<div id="{i}" class="polaroid" style="width:{w}px;">'
        f'<div class="tape"></div>'
        f'<div class="pwin" style="height:{h}px;"><img src="{src}" style="object-position:{focus};"/></div>'
        f'<div class="pcap">{_html.escape(caption)}</div></div></div>')
    if how == "drop":
        c.tw(f'tl.set("#{i}",{{y:-900,rotation:-8}},{sh.t0:.3f});'
             f'tl.fromTo("#{i}",{{y:-900,rotation:-8}},{{y:0,rotation:0,duration:0.55,ease:"back.out(1.2)",immediateRender:false}},{t:.3f});')
    elif how == "pop":
        c.tw(f'tl.set("#{i}",{{scale:0,opacity:0}},{sh.t0:.3f});'
             f'tl.fromTo("#{i}",{{scale:0.6,opacity:0}},{{scale:1,opacity:1,duration:0.4,ease:"back.out(1.4)",immediateRender:false}},{t:.3f});')
    elif how == "fade":
        c.tw(f'tl.set("#{i}",{{opacity:0}},{sh.t0:.3f});tl.to("#{i}",{{opacity:1,duration:0.35}},{t:.3f});')
    if out is not None:
        c.tw(f'tl.to("#{i}",{{y:900,rotation:10,duration:0.45,ease:"power2.in"}},{out:.3f});')
    c.mark(t)
    if credit:
        CREDITS[Path(path).stem] = credit
    return i


def news(c, sh, t, outlet, headline, x=960, y=540, w=1000, date=None, logo=None, rot=-1.5, how="pop"):
    """A boxed news card: outlet masthead (logo or set type), date, headline in a serif-free bold, a rule."""
    i = c.uid("nw")
    mast = (f'<img class="nlogo" src="{logo}"/>' if logo else f'<span class="nout">{_html.escape(outlet)}</span>')
    sh.top.append(
        f'<div class="tx" style="left:{x}px;top:{y}px;transform:translate(-50%,-50%) rotate({rot}deg);">'
        f'<div id="{i}" class="newscard" style="width:{w}px;">'
        f'<div class="nhead">{mast}<span class="ndate">{_html.escape(date or "")}</span></div>'
        f'<div class="nline"></div><div class="ntext">{_html.escape(headline)}</div></div></div>')
    if t > sh.t0 + 0.02:
        c.tw(f'tl.set("#{i}",{{opacity:0,y:40}},{sh.t0:.3f});'
             f'tl.fromTo("#{i}",{{opacity:0,y:40}},{{opacity:1,y:0,duration:0.4,ease:"power2.out",immediateRender:false}},{t:.3f});')
        c.mark(t)
    return i


def badge(c, sh, t, path, x, y, h=120, card=True, how="pop", pad=22):
    from channels.paper_explainer.sets import _aspect
    w = h * _aspect(path)
    body = (f'<rect x="{-w / 2 - pad}" y="{-h / 2 - pad}" width="{w + 2 * pad}" height="{h + 2 * pad}" rx="18" fill="{X.WHITE}" {p.S} stroke-width="5"/>'
            if card else "") + X.logo(path, 0, 0, h)
    return c.item(sh, body, x, y, 1, t, how)


def bars(c, sh, t, items, x0=360, base=880, bw=220, gap=120, hmax=560, vmax=None, unit="", write=True, labels_y=None,
         dur=0.6, stagger=0.5):
    """Pencil bar chart. items = [(label, value, colour, logo_path_or_None, at_time_or_None, text_or_None)].
    Bars grow from the baseline at their time; the pencil writes the value above each."""
    vmax = vmax or max(v for _, v, *_ in items)
    sh.add(f'<line x1="{x0 - 60}" y1="{base}" x2="{x0 + len(items) * (bw + gap)}" y2="{base}" {p.S} stroke-width="6"/>')
    ids = []
    for k, it in enumerate(items):
        label, v, col = it[0], it[1], it[2]
        lg = it[3] if len(it) > 3 else None
        tk = it[4] if len(it) > 4 and it[4] is not None else t + k * stagger
        txt = it[5] if len(it) > 5 and it[5] else f"{v:g}{unit}"
        x = x0 + k * (bw + gap)
        hgt = max(6, hmax * v / vmax)
        i = c.uid("bar")
        sh.add(f'<g transform="translate({x + bw / 2} {base})"><g id="{i}" transform="scale(1 0.001)">'
               f'<rect x="{-bw / 2}" y="{-hgt}" width="{bw}" height="{hgt}" rx="6" fill="{col}" {p.S}/></g></g>')
        if tk > sh.t0 + 0.02:
            c.tw(f'tl.set("#{i}",{{attr:{{transform:"scale(1 0.001)"}}}},{sh.t0:.3f});'
                 f'tl.fromTo("#{i}",{{attr:{{transform:"scale(1 0.001)"}}}},{{attr:{{transform:"scale(1 1)"}},duration:{dur},ease:"power2.out",immediateRender:false}},{tk:.3f});')
            c.mark(tk)
        else:
            c.tw(f'tl.set("#{i}",{{attr:{{transform:"scale(1 1)"}}}},{sh.t0:.3f});')
        if lg:
            c.item(sh, X.logo(lg, 0, 0, 78), x + bw / 2, base + 70, 1, tk, "pop")
        else:
            c.text(sh, tk, label, x + bw / 2, (labels_y or base + 52), 38, style="plain")
        if write:
            c.handwrite(sh, tk + dur * 0.6, txt, x + bw / 2, base - hgt - 26, 72, INK, anchor="middle", d=0.5, sfx=None)
        ids.append(i)
    return ids


def cue(c, t, name="pop"):
    c.sfx_at(t, name)


CSS = """
.polaroid { background:#FFFDF7; padding:16px 16px 0; box-shadow: 10px 12px 0 rgba(22,90,92,.18), 0 2px 0 rgba(0,0,0,.08);
  border:3px solid #165A5C; border-radius:4px; position:relative; }
.polaroid .pwin { overflow:hidden; border:3px solid #165A5C; background:#ddd; }
.polaroid .pwin img { width:100%; height:100%; object-fit:cover; filter:saturate(.92) sepia(.08) contrast(1.02); display:block; }
.polaroid .pcap { font-family:Nunito; font-weight:900; text-transform:uppercase; letter-spacing:.06em; color:#165A5C;
  text-align:center; font-size:30px; padding:14px 8px 16px; }
.polaroid .tape { position:absolute; left:50%; top:-22px; width:150px; height:42px; transform:translateX(-50%) rotate(-3deg);
  background:rgba(214,190,140,.85); border:2px solid rgba(22,90,92,.25); }
.newscard { white-space:normal; background:#FFFDF7; border:5px solid #165A5C; border-radius:14px; padding:26px 34px 30px;
  box-shadow: 10px 12px 0 rgba(22,90,92,.18); font-family:Nunito; color:#165A5C; }
.newscard .nhead { display:flex; justify-content:space-between; align-items:center; }
.newscard .nout { font-weight:900; font-size:40px; letter-spacing:.04em; }
.newscard .nlogo { height:54px; }
.newscard .ndate { font-weight:800; font-size:26px; color:#3E7F80; text-transform:uppercase; letter-spacing:.08em; }
.newscard .nline { height:5px; background:#165A5C; margin:16px 0 18px; border-radius:3px; }
.newscard .ntext { font-weight:900; font-size:46px; line-height:1.15; }
"""
