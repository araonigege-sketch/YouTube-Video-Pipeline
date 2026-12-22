"""Shared cast, helpers and recurring sets for the Ligue 1 TV-rights episode (Football Telly ep. 6).
Built on ep. 5's helpers; the episode's own cast, broadcasters and props are at the end."""
import math
import random
from pathlib import Path

from channels.paper_explainer import cast as C
from channels.paper_explainer import kit as K
from channels.paper_explainer import props as p
from channels.paper_explainer import sets as X
from channels.paper_explainer import story as Y
from channels.paper_explainer.geo import project
from channels.paper_explainer.rig import Char

INK, INK2, CREAM, MUSTARD, MONEY, BRICK, SKY, WOOD = p.INK, p.INK2, p.CREAM, p.MUSTARD, p.MONEY, p.BRICK, p.SKY, p.WOOD
WHITE = X.WHITE
NAVY = "#22385E"
HERE = Path(__file__).resolve().parent
MEDIA = HERE / "media" / "wiki"
CHLOGOS = C.LOGOS


def _valid(f: Path) -> bool:
    """A real image file (downloads that hit a rate limit leave HTML error pages behind)."""
    if not f.exists() or f.stat().st_size < 200:
        return False
    head = f.read_bytes()[:400].lstrip()
    if f.suffix == ".svg":
        return (head.startswith(b"<svg") or head.startswith(b"<?xml")) and b"<html" not in head.lower()
    return head[:3] == b"\xff\xd8\xff" or head[:8] == b"\x89PNG\r\n\x1a\n"


def L(name):
    """A logo file: the channel's crest library first, then this episode's downloads."""
    for f in (CHLOGOS / f"{name}.png", MEDIA / f"{name}.png", MEDIA / f"{name}.svg", MEDIA / f"{name}.jpg"):
        if _valid(f):
            return f
    return None


def PH(name):
    f = MEDIA / f"{name}.jpg"
    return f if _valid(f) else None


# recurring cast (roles dress the part: owner rule)
HOST = C.host()
FUND = dict(hair="slick", hair_color="#22282C", glasses=True, **C.executive("navy", tie=MONEY, pin=MONEY))         # PE fund manager
FUND2 = dict(hair="side", hair_color="#5A4632", **C.executive("charcoal", tie="#2F5D9E", pin=MUSTARD))             # another fund
LENDER = dict(hair="bald", hair_color="#B9B4A8", glasses=True, **C.executive("grey", tie=BRICK, pocket=WHITE))     # credit fund
PENSION = dict(hair="long", hair_color="#B9B4A8", glasses=True, **C.casual("#9AA3A8", "#4A5A6A"))                # pension trustee
BILLIONAIRE = dict(hair="slick", hair_color="#22282C", sunglasses=True, **C.executive("charcoal", tie=MUSTARD, pin=MUSTARD))
LEAGUE = dict(hair="short", hair_color="#5A4632", glasses=True, **C.executive("charcoal", tie="#E0533D", pin="#E0533D"))
OWNER_CN = dict(hair="short", hair_color="#22282C", glasses=True, **C.executive("black", tie="#C8202F", pin="#C8202F"))
AUDITOR = dict(hair="long", hair_color="#5A4632", glasses=True, **C.executive("navy", tie=None, pocket=WHITE))
MILAN_FAN = dict(hair="short", **C.casual("#C8202F", "#22282C"), scarf="#22282C")
INTER_FAN = dict(hair="curly", hair_color="#3A2A1E", **C.casual("#1F4FA0", "#22282C"), scarf="#22282C")
ATLETI_FAN = dict(hair="long", hair_color="#8A6A3A", **C.casual("#C8202F", "#22385E"), scarf=WHITE)
CHELSEA_FAN = dict(hair="short", hair_color="#5A4632", **C.casual("#1F4FA0", "#4A5A6A"), scarf=WHITE)
LFC_FAN = dict(hair="side", hair_color="#8A6A3A", **C.casual("#C8202F", "#4A5A6A"), scarf="#C8202F")
GER_FAN = dict(hair="short", **C.casual("#22282C", "#4A5A6A"), scarf="#F2C511")
NAVY_ = NAVY
MAD, MADG, MADP = "#F7F3E8", "#C9A227", "#4B3F8F"
BAR_R, BAR_B = "#A50044", "#1F4E9A"
MILAN_R, INTER_B, ATL_R, CHE_B = "#C8202F", "#1F4FA0", "#C8202F", "#1F4FA0"


def W(c, phrase, t0, end=False):
    return c.T(phrase, after=max(0, t0 - 0.05), end=end)


def label(c, sh, t, txt, x, y, style="tag", size=54, **kw):
    return c.text(sh, t, txt, x, y, size, style=style, **kw)


def char(c, sh, x, y, s, look, face=0, pose="rest", mouth="smile", t0=0, t1=0, seed=0, **kw):
    ch = Char(c, x, y, s, face=face, pose=pose, mouth=mouth, **look, **kw)
    sh.add(ch.svg())
    ch.alive(t0, t1, seed)
    return ch


def player(c, sh, kit, x, y, s=1.0, face=0, pose="rest", mouth="smile", number=None, hair="short", t0=0, t1=0, seed=0, **kw):
    return char(c, sh, x, y, s, C.player(kit, number, **kw), face, pose, mouth, t0, t1, seed, hair=hair)


def logo(name, x=0, y=0, h=100):
    f = L(name)
    return X.logo(f, x, y, h) if f else ""


def crest(name, h=160, fallback=None, color=NAVY):
    """The club's crest; a plain shield with its initials when the crest isn't available."""
    lg = logo(name, 0, 0, h)
    if lg:
        return lg
    w = h * 0.82
    return (f'<path d="M{-w / 2} {-h / 2} L{w / 2} {-h / 2} L{w / 2} 0 Q{w / 2} {h * .38} 0 {h / 2} Q{-w / 2} {h * .38} {-w / 2} 0 Z" '
            f'fill="{color}" {p.S} stroke-width="5"/>' + p._t(fallback or name[:3].upper(), 0, h * 0.08, h * 0.26, WHITE))


def bg(sh, kind="sky", **kw):
    # what the pencil writes on in this shot (its ink is chosen to read on it)
    sh.surface = {"sky": "sky", "paper": "paper", "wall": "wall", "desk": "wood", "cork": "cork", "night": "night",
                  "brick": "brick", "dark": "dark"}.get(kind, "paper")
    if kind == "sky":
        sh.add(Y.sky_ground(**kw))
    elif kind == "paper":
        pass
    elif kind == "wall":
        sh.add(f'<rect x="0" y="0" width="1920" height="1080" fill="{X.WALL}"/><rect x="0" y="800" width="1920" height="280" fill="{X.FLOOR}"/>'
               f'<line x1="0" y1="800" x2="1920" y2="800" {p.S} stroke-width="5"/>')
    elif kind == "desk":
        sh.add(Y.desk_top())
    elif kind == "cork":
        sh.add(Y.cork_board())
    elif kind == "night":
        sh.add(Y.night_sky())
    elif kind == "brick":
        sh.add(X.brick_wall())
    elif kind == "dark":
        sh.add('<rect x="0" y="0" width="1920" height="1080" fill="#2A3B44"/>')


# ---------------------------------------------------------------- maps
CITIES = {  # lon, lat
    "madrid": (-3.70, 40.42), "barcelona": (2.17, 41.39), "milan": (9.19, 45.46), "london": (-0.13, 51.51),
    "paris": (2.35, 48.86), "strasbourg": (7.75, 48.58), "munich": (11.58, 48.14), "liverpool": (-2.98, 53.41),
    "boston": (-71.06, 42.36), "new_york": (-74.0, 40.71), "bilbao": (-2.93, 43.26), "pamplona": (-1.64, 42.81),
}


def es_map(c, sh, t=None, how="fade", box=None, pad=60, keys=("Spain",)):
    """Spain (and its neighbours, pale) in Mercator, fitted on a lon/lat box (keeps the Canaries out). Returns points."""
    box = box or [[-9.6, 35.8], [4.4, 43.9]]
    nb = ["Portugal", "France", "Andorra", "Morocco", "Algeria", "Italy", "Switzerland", "United Kingdom"]
    g = project({"projection": "mercator", "fit": {"points": box, "pad": pad},
                 "countries": ["Spain", *nb], "points": {k: list(v) for k, v in CITIES.items()}})
    sh.surface = "map"
    sh.add('<rect x="0" y="0" width="1920" height="1080" fill="#CFE0DC"/>')
    land = "".join(f'<path d="{g["paths"][n]}" fill="#E4D8B8" stroke="{INK2}" stroke-width="2.5"/>' for n in nb if n in g["paths"])
    land += "".join(f'<path d="{g["paths"][n]}" fill="#D9E6E3" {p.S} stroke-width="5"/>' for n in keys if n in g["paths"])
    if t is None:
        sh.add(land)
    else:
        c.item(sh, land, 0, 0, 1, t, how, d=0.35)
    return g["points"]


def europe_map(c, sh, keys=(), box=None, pad=60):
    box = box or [[-10.5, 36.0], [16.0, 56.0]]
    g = project({"projection": "mercator", "fit": {"points": box, "pad": pad},
                 "countries": ["Germany", "France", "United Kingdom", "Spain", "Portugal", "Italy", "Netherlands", "Belgium", "Ireland",
                               "Switzerland", "Austria", "Denmark", "Luxembourg", "Morocco", "Algeria", "Andorra", "Czechia", "Poland",
                               "Slovenia", "Croatia", "Tunisia"],
                 "points": {k: list(v) for k, v in CITIES.items()}})
    sh.surface = "map"
    sh.add('<rect x="0" y="0" width="1920" height="1080" fill="#CFE0DC"/>')
    for n, d in g["paths"].items():
        col = "#D9E6E3" if n in keys else "#E4D8B8"
        sh.add(f'<path d="{d}" fill="{col}" stroke="{INK2}" stroke-width="{4 if n in keys else 2.5}"/>')
    return g["points"]


def pin(col=BRICK, r=26):
    return (f'<path d="M0 0 C-30 -40 -{r} -{r * 2.6} 0 -{r * 2.8} C{r} -{r * 2.6} 30 -40 0 0 Z" fill="{col}" {p.S} stroke-width="5"/>'
            f'<circle cx="0" cy="-{r * 1.9}" r="{r * 0.45}" fill="{WHITE}" {p.S} stroke-width="4"/>')


def cal(c, sh, t, top, big, x, y, s=1.0, tab=BRICK, how="drop", sfx=None):
    return c.item(sh, p.calendar(top, big, 300, 280, tab), x, y, s, t, how, sfx=sfx)


def cheque_eur(c, sh, t, payee, amount, x=960, y=520, memo="", header="", s=1.0, write_t=None, w=1100):
    """A euro cheque; the pencil writes the amount into its box."""
    c.item(sh, X.cheque(payee, w, 440, memo, header, cur=""), x, y, s, t, "up")   # the pencil writes the € itself
    box = (x + (w / 2 - 330) * s, y + (-220 + 100) * s, x + (w / 2 - 40) * s, y + (-220 + 180) * s)
    bx0, by0, bx1, by1 = box
    c.handwrite(sh, write_t or (t + 0.5), amount, bx0 + 46 * s, by0 + 60 * s, 58 * s, INK, d=0.8,
                box=(bx0 + 40 * s, by0, bx1, by1), surface="cream")


def mad_crest(h=150):
    return crest("realmadrid", h, "RMA", MADP)


def bar_crest(h=150):
    return crest("barcelona", h, "FCB", BAR_R)


def hq(club, w=520, h=440, sign=True):
    """A club's head office as a shop-front building: Madrid white & gold, Barça garnet & blue."""
    wall, trim, door_c = ((MAD, MADG, MADP) if club == "mad" else ("#E9D9C9", BAR_R, BAR_B) if club == "bar" else ("#E4D8B8", INK2, INK2))
    out = (f'<rect x="{-w / 2}" y="{-h}" width="{w}" height="{h}" fill="{wall}" {p.S}/>'
           f'<rect x="{-w / 2 - 20}" y="{-h - 40}" width="{w + 40}" height="56" fill="{trim}" {p.S}/>'
           + "".join(f'<rect x="{-w / 2 + 40 + k * (w - 80) / 3 + 10}" y="{-h + 110}" width="{(w - 80) / 3 - 20}" height="110" fill="#BFD8E0" {p.S} stroke-width="5"/>' for k in range(3))
           + f'<rect x="-60" y="-170" width="120" height="170" fill="{door_c}" {p.S}/>'
           + (f'<path d="M{-w / 2 + 30} -150 L{-80} -150 L{-80} -60 L{-w / 2 + 30} -60 Z" fill="#BFD8E0" {p.S} stroke-width="5"/>'
              f'<path d="M80 -150 L{w / 2 - 30} -150 L{w / 2 - 30} -60 L80 -60 Z" fill="#BFD8E0" {p.S} stroke-width="5"/>'))
    if sign:
        out += f'<rect x="-110" y="{-h - 150}" width="220" height="130" rx="18" fill="{WHITE}" {p.S} stroke-width="5"/>'
    return out


def hq_crest(club, h=100):
    return f'<g transform="translate(0 {-440 - 85})">' + (mad_crest(h) if club == "mad" else bar_crest(h)) + '</g>'


def money_pile(n=7, w=300):
    return "".join(f'<g transform="translate({(k % 4 - 1.5) * 70} {-(k // 4) * 48 - (k % 2) * 10})">{p.cash_stack(4, 200)}</g>' for k in range(n))


def tv_screen(w, h, inner=""):
    return (f'<rect x="{-w / 2 - 22}" y="{-h / 2 - 22}" width="{w + 44}" height="{h + 44}" rx="22" fill="#22282C" {p.S}/>'
            f'<rect x="{-w / 2}" y="{-h / 2}" width="{w}" height="{h}" rx="10" fill="{CREAM}"/>{inner}'
            f'<rect x="-60" y="{h / 2 + 22}" width="120" height="40" fill="#22282C" {p.S} stroke-width="4"/>'
            f'<rect x="-160" y="{h / 2 + 58}" width="320" height="22" rx="8" fill="#22282C" {p.S} stroke-width="4"/>')


def door(w=300, h=520, color=NAVY, sign=""):
    return (f'<rect x="{-w / 2 - 24}" y="{-h - 24}" width="{w + 48}" height="{h + 24}" fill="#D9CBAA" {p.S}/>'
            f'<rect x="{-w / 2}" y="{-h}" width="{w}" height="{h}" fill="{color}" {p.S}/>'
            f'<circle cx="{w / 2 - 40}" cy="{-h / 2}" r="14" fill="{MUSTARD}" {p.S} stroke-width="4"/>'
            + (f'<rect x="{-w / 2 + 30}" y="{-h + 40}" width="{w - 60}" height="80" rx="10" fill="{WHITE}" {p.S} stroke-width="4"/>'
               + p._t(sign, 0, -h + 94, min(40, (w - 90) / (0.66 * max(1, len(sign)))), INK) if sign else ""))


def shield(col, w=130):
    return (f'<path d="M{-w / 2} {-w / 2} L{w / 2} {-w / 2} L{w / 2} 0 Q{w / 2} {w * .45} 0 {w * .6} Q{-w / 2} {w * .45} {-w / 2} 0 Z" '
            f'fill="{col}" {p.S} stroke-width="5"/>')


# ---------------------------------------------------------------- generic props (from earlier episodes)
def badge(name, h=110, text=None):
    """A crest/logo on a white card; plain text when the logo isn't available."""
    f = L(name)
    if f and X._aspect(f) * h > h * 1.45 - 40:      # wide wordmarks: smaller and a wider card
        hh = min(h, (h * 2.6) / X._aspect(f))
        lg = X.logo(f, 0, 0, hh)
        w = X._aspect(f) * hh + 50
    else:
        lg = logo(name, 0, 0, h)
        w = h * 1.45
    return (f'<rect x="{-w / 2}" y="{-h / 2 - 14}" width="{w}" height="{h + 28}" rx="16" fill="{WHITE}" {p.S} stroke-width="5"/>'
            + (lg or p._t(text or name.upper(), 0, h * 0.14, min(h * 0.4, w * 0.9 / (0.66 * max(1, len(text or name)))), INK)))


def price_tag(txt, w=None, col=MUSTARD, ink=INK):
    size = 46
    tw = len(txt) * size * 0.66                         # text width (bold caps): the tag is sized around it
    w = max(w or 0, tw + 110)
    return (f'<path d="M{-w / 2} -50 L{w / 2 - 30} -50 L{w / 2 + 20} 0 L{w / 2 - 30} 50 L{-w / 2} 50 Z" fill="{col}" {p.S}/>'
            f'<circle cx="{w / 2 - 22}" cy="0" r="9" fill="{CREAM}" {p.S} stroke-width="4"/>' + p._t(txt, -24, 16, size, ink))


def ticket(top, big, w=520, h=240, col=MUSTARD, stub=True):
    return (f'<rect x="{-w / 2}" y="{-h / 2}" width="{w}" height="{h}" rx="18" fill="{col}" {p.S}/>'
            + (f'<line x1="{w / 2 - 120}" y1="{-h / 2}" x2="{w / 2 - 120}" y2="{h / 2}" stroke="{INK}" stroke-width="5" stroke-dasharray="14 12"/>' if stub else "")
            + p._t(top, -60 if stub else 0, -h / 2 + 60, 34, INK) + (p._t(big, -60 if stub else 0, 40, 64, INK) if big else ""))


def pie_slices(c, sh, x, y, r, fracs, cols, t, dt=0.12, labels=None):
    """Pie built from fractions (sum 1), each slice grows in turn."""
    a = -math.pi / 2
    for k, (f, col) in enumerate(zip(fracs, cols)):
        b = a + f * 2 * math.pi
        large = 1 if f > 0.5 else 0
        d = f"M0 0 L{r * math.cos(a):.1f} {r * math.sin(a):.1f} A{r} {r} 0 {large} 1 {r * math.cos(b):.1f} {r * math.sin(b):.1f} Z"
        shape = f'<circle r="{r}" fill="{col}" {p.S} stroke-width="5"/>' if f > 0.999 else f'<path d="{d}" fill="{col}" {p.S} stroke-width="5"/>'   # a whole pie is a circle (a 360° arc draws nothing)
        c.item(sh, shape, x, y, 1, None if t is None else t + k * dt, "grow")
        a = b


def couch(w=620):
    return (f'<rect x="{-w / 2}" y="-230" width="{w}" height="150" rx="40" fill="{BRICK}" {p.S}/>'
            f'<rect x="{-w / 2 - 40}" y="-140" width="{w + 80}" height="110" rx="30" fill="{BRICK}" {p.S}/>'
            f'<rect x="{-w / 2 - 20}" y="-30" width="30" height="40" fill="{INK}"/><rect x="{w / 2 - 10}" y="-30" width="30" height="40" fill="{INK}"/>')


def terrace(rows=5, w=1920, y0=0, cols=("#F2C511", "#22282C"), seed=1, dense=True):
    """A standing terrace: stepped rows packed with supporters' heads and scarves in club colours."""
    r = random.Random(seed)
    out = []
    for k in range(rows):
        y = y0 + k * 70
        out.append(f'<rect x="0" y="{y + 40}" width="{w}" height="36" fill="#B8AE98" {p.S} stroke-width="3"/>')
        for x in range(10 + (k % 2) * 24, w, 48 if dense else 70):
            col = cols[r.randrange(len(cols))]
            out.append(f'<circle cx="{x}" cy="{y + 14}" r="17" fill="{FACE}" {p.S} stroke-width="3"/><rect x="{x - 20}" y="{y + 30}" width="40" height="14" rx="5" fill="{col}"/>')
    return "".join(out)


FACE = "#F3D7BE"


def ph(c, sh, t, key, caption, x, y, w=520, h=None, rot=-3, how="drop", person=True, force=False, **kw):
    """A taped polaroid of a real person/place when the photo is in the media library (None otherwise).
    People get a near-square window so their heads fit with headroom (owner 2026-12-18)."""
    f = PH(key)
    if not f:
        return None
    h_ = h or (int(w * 0.95) if person else int(w * 0.72))
    if "focus" not in kw and not force:        # owner 2026-12-18: a head that can't get its headroom → drawn character instead
        box, got = K.frame(f, w / h_, head=kw.get("head"), pick=kw.get("pick"), frac=kw.get("frac"))
        if (got is not None and got < K.HEADROOM * 0.6) or (box[2] - box[0]) < 0.6 * w:
            return None
    return K.photo(c, sh, t, f, caption, x, y, w, h or (int(w * 0.95) if person else None), rot=rot, how=how, credit=key, **kw)


def ledger_card(title, rows, w=520, col=MUSTARD):
    """A small accounts card: title band + ruled lines (values are written on by the pencil)."""
    h = 120 + 70 * rows
    return (f'<rect x="{-w / 2}" y="{-h / 2}" width="{w}" height="{h}" rx="18" fill="{CREAM}" {p.S}/>'
            f'<rect x="{-w / 2}" y="{-h / 2}" width="{w}" height="90" rx="18" fill="{col}" {p.S}/>' + p._t(title, 0, -h / 2 + 62, 40, INK)
            + f'<line x1="{-w / 2 + 30}" y1="{h / 2 - 34}" x2="{w / 2 - 30}" y2="{h / 2 - 34}" stroke="{INK2}" stroke-width="4" opacity=".35"/>')   # no ruled lines through the figures


def timeline(c, sh, t, years, x0=260, x1=1660, y=760, marks=(), col=INK):
    """A horizontal year line; marks = [(year, text, colour, time)] pop up as flags above the line."""
    lo, hi = years
    sh.add(f'<line x1="{x0}" y1="{y}" x2="{x1}" y2="{y}" {p.S} stroke-width="8"/>')
    X_ = lambda yr: x0 + (yr - lo) / (hi - lo) * (x1 - x0)
    ppy = (x1 - x0) / (hi - lo)                         # pixels per year
    step = next(s_ for s_ in (1, 5, 10, 25, 50, 100) if s_ * ppy >= 120)   # labels never run into each other
    tick = 1 if ppy >= 7 else 5 if 5 * ppy >= 7 else step
    for yr in range(lo, hi + 1):
        big = yr % step == 0
        if not big and yr % tick:
            continue
        sh.add(f'<line x1="{X_(yr):.0f}" y1="{y - (16 if big else 8)}" x2="{X_(yr):.0f}" y2="{y + (16 if big else 8)}" {p.S} stroke-width="{5 if big else 3}"/>')
        if big:
            sh.add(p._t(str(yr), X_(yr), y + 62, 34, INK2))
    for k, (yr, txt, cl, tm) in enumerate(marks):
        flag = (f'<line x1="0" y1="0" x2="0" y2="-150" {p.S} stroke-width="6"/>'
                f'<rect x="0" y="-150" width="{len(txt) * 24 + 40}" height="64" rx="10" fill="{cl}" {p.S} stroke-width="5"/>'
                + p._t(txt, (len(txt) * 24 + 40) / 2, -106, 34, WHITE if cl not in (MUSTARD, WHITE, MAD, CREAM) else INK))
        c.item(sh, flag, X_(yr), y - 10, 1, tm, "pop")
    return X_


def big_number(c, sh, t, txt, x, y, size=120, color=INK, d=None, surface=None):
    """The pencil writes a figure centred on (x, y)."""
    return c.handwrite(sh, t, txt, x, y, size, color, d=d, anchor="middle", surface=surface)


def month_card(m, col=MONEY, w=170, h=150):
    """A small month card with a euro mark (money coming in that month)."""
    return (f'<rect x="{-w / 2}" y="{-h / 2}" width="{w}" height="{h}" rx="16" fill="{CREAM}" {p.S}/>'
            f'<rect x="{-w / 2}" y="{-h / 2}" width="{w}" height="54" rx="16" fill="{col}" {p.S}/>' + p._t(m, 0, -h / 2 + 40, 32, WHITE)
            + p._t("€", 0, h / 2 - 22, 54, INK))


def year_card(n, w=190, h=150, col=INK2):
    return (f'<rect x="{-w / 2}" y="{-h / 2}" width="{w}" height="{h}" rx="16" fill="{CREAM}" {p.S}/>'
            f'<rect x="{-w / 2}" y="{-h / 2}" width="{w}" height="50" rx="16" fill="{col}" {p.S}/>' + p._t("YEAR", 0, -h / 2 + 37, 28, WHITE)
            + p._t(str(n), 0, h / 2 - 20, 64, INK))


def stand_in(c, sh, kit, name, x, feet=900, s=1.1, face=0, number="", t0=0, t1=0, seed=0, t=None):
    """A drawn player in club kit with a name tag above the head: used when no photo with proper headroom exists."""
    pl = player(c, sh, kit, x, feet, s, face=face, number=number, t0=t0, t1=t1, seed=seed)
    label(c, sh, t if t is not None else sh.t0, name.upper(), x, feet - 520 * s, "tag", 32)
    return pl


FIVE = ("premierleague", "laliga", "seriea", "bundesliga", "ligue1")


def five_leagues(c, sh, t, x=960, y=520, h=70, gap=230, dt=0.1):
    """The big five leagues' logos on cards in a row."""
    for k, n in enumerate(FIVE):
        c.item(sh, badge(n, h, n.upper()), x + (k - 2) * gap, y, 1, None if t is None else t + k * dt, "pop")


def firm_card(name, w=None, col="#22282C", sub=None):
    """A fund's nameplate (we draw firm names as plates; logos when the library has them)."""
    f = L(name.lower().replace(" ", ""))
    if f:
        return badge(name.lower().replace(" ", ""), 80, name)
    w = w or max(300, 40 * len(name) + 80)
    out = (f'<rect x="{-w / 2}" y="-60" width="{w}" height="120" rx="14" fill="{col}" {p.S}/>' + p._t(name.upper(), 0, 16, 46, WHITE))
    if sub:
        out += p._t(sub, 0, 92, 28, INK2)
    return out


def tower(name, w=360, h=620, col="#2E3E48"):
    """An investment firm's glass tower with its nameplate."""
    return (f'<rect x="{-w / 2}" y="{-h}" width="{w}" height="{h}" fill="{col}" {p.S}/>'
            + "".join(f'<rect x="{-w / 2 + 30 + (k % 4) * (w - 60) / 4 + 8}" y="{-h + 40 + (k // 4) * 80}" width="{(w - 60) / 4 - 16}" height="50" fill="{MUSTARD}" opacity=".7"/>'
                      for k in range(int((h - 120) / 80) * 4))
            + f'<rect x="{-w / 2 + 10}" y="{-h - 80}" width="{w - 20}" height="80" rx="12" fill="{WHITE}" {p.S} stroke-width="5"/>'
            + p._t(name.upper(), 0, -h - 26, min(44, (w - 60) / (0.68 * max(1, len(name)))), INK))


# ================================================================ ep. 6: French football's TV rights
C.KITS.setdefault("montpellier", dict(shirt="#1F3A7A", pattern=None, pattern_color=None, shorts="#1F3A7A", socks="#E8712B",
                                      crest=None, name="MONTPELLIER"))
C.KITS.setdefault("southampton", dict(shirt="#FFFDF7", pattern="stripes", pattern_color="#D71920", shorts="#22282C", socks="#22282C",
                                      crest=None, name="SOUTHAMPTON"))
C.KITS.setdefault("monaco", dict(shirt="#D71920", pattern=None, pattern_color=None, shorts="#FFFDF7", socks="#D71920", crest=None, name="MONACO"))
C.KITS.setdefault("lille", dict(shirt="#C8202F", pattern=None, pattern_color=None, shorts="#22385E", socks="#C8202F", crest=None, name="LILLE"))
C.KITS.setdefault("marseille", dict(shirt="#FFFDF7", pattern=None, pattern_color=None, shorts="#FFFDF7", socks="#FFFDF7", crest=None, name="MARSEILLE"))
C.KITS.setdefault("lyon", dict(shirt="#FFFDF7", pattern=None, pattern_color=None, shorts="#FFFDF7", socks="#FFFDF7", crest=None, name="LYON"))

# brand colours (used for name plates when a logo isn't in the library)
CANAL, BEIN_P, MEDIAPRO_R, PRIME_B, DAZN_Y, L1_N, DISNEY_N, CVC_G, LFP_B = (
    "#111417", "#5B2A86", "#D6262E", "#1A98FF", "#F2E600", "#0B1F4B", "#0E2A55", "#3B4650", "#1D3F8F")
BROAD = {   # key: (logo file or None, plate colour, text colour, plate text)
    "canal": ("canalplus", CANAL, WHITE, "CANAL+"),
    "bein": ("bein", BEIN_P, WHITE, "beIN SPORTS"),
    "mediapro": ("mediapro", MEDIAPRO_R, WHITE, "MEDIAPRO"),
    "telefoot": (None, MEDIAPRO_R, WHITE, "TÉLÉFOOT"),
    "amazon": ("primevideo_card", "#0F171E", PRIME_B, "PRIME VIDEO"),
    "dazn": ("dazn", "#0C0C0C", DAZN_Y, "DAZN"),
    "l1plus": (None, L1_N, WHITE, "LIGUE 1+"),
    "disney": ("disneyplus_card", DISNEY_N, WHITE, "DISNEY+"),
    "cvc": ("cvc", CVC_G, WHITE, "CVC"),
    "lfp": ("lfp", LFP_B, WHITE, "LFP"),
    "lfpmedia": (None, LFP_B, WHITE, "LFP MEDIA"),
}

# recurring cast (roles dress the part)
LEAGUE_PRES = dict(hair="short", hair_color="#4A4A48", **C.executive("navy", tie=LFP_B, pin=WHITE))          # the league's president (drawn)
LEAGUE_EXEC = dict(hair="side", hair_color="#5A4632", glasses=True, **C.executive("charcoal", tie=LFP_B, pin=WHITE))
CANAL_EXEC = dict(hair="short", hair_color="#B9B4A8", glasses=True, **C.executive("black", tie="#22282C", pocket=WHITE))
BEIN_EXEC = dict(hair="slick", hair_color="#22282C", **C.executive("navy", tie=BEIN_P, pin=BEIN_P))
MEDIAPRO_EXEC = dict(hair="side", hair_color="#22282C", **C.executive("charcoal", tie=MEDIAPRO_R, pin=MEDIAPRO_R))
AMAZON_EXEC = dict(hair="short", hair_color="#5A4632", **C.casual(PRIME_B, "#22282C"))
DAZN_EXEC = dict(hair="bald", hair_color="#22282C", **C.executive("black", tie=DAZN_Y, pin=DAZN_Y))
CVC_EXEC = dict(hair="slick", hair_color="#B9B4A8", glasses=True, **C.executive("grey", tie=MONEY, pin=MONEY))
DISNEY_EXEC = dict(hair="long", hair_color="#5A4632", **C.executive("navy", tie=SKY, pocket=WHITE))
TAVERNOST = dict(hair="short", hair_color="#E8E4DA", glasses=True, **C.executive("navy", tie=BRICK, pocket=WHITE))     # drawn when no photo
CLUB_PRES = dict(hair="bald", hair_color="#B9B4A8", **C.executive("charcoal", tie=MUSTARD, pin=MUSTARD))
CLUB_PRES2 = dict(hair="side", hair_color="#5A4632", glasses=True, **C.executive("navy", tie=BRICK, pin=WHITE))
SENATOR = dict(hair="short", hair_color="#B9B4A8", glasses=True, **C.executive("charcoal", tie="#22385E", pocket=WHITE))
PSG_FAN = dict(hair="short", hair_color="#3A2A1E", **C.casual("#1E2F5C", "#4A5A6A"), scarf="#C8202F")
FR_FAN = dict(hair="curly", hair_color="#3A2A1E", **C.casual("#22385E", "#4A5A6A"), scarf=WHITE)
FR_FAN2 = dict(hair="long", hair_color="#8A6A3A", **C.casual("#C8202F", "#22385E"), scarf="#22385E")
FR_FAN3 = dict(hair="side", hair_color="#5A4632", glasses=True, **C.casual("#7FA6A0", "#4A5A6A"))
OM_FAN = dict(hair="short", hair_color="#5A4632", **C.casual("#7FB3D5", "#4A5A6A"), scarf="#7FB3D5")
LANDLORD = dict(hair="bald", hair_color="#B9B4A8", **C.executive("grey", tie=MUSTARD, pocket=WHITE))
TENANT = dict(hair="short", hair_color="#3A2A1E", **C.casual("#C8202F", "#4A5A6A"))
STRANGER = dict(hair="slick", hair_color="#22282C", sunglasses=True, **C.casual("#22282C", "#22282C"))
FANS6 = [PSG_FAN, FR_FAN, OM_FAN, FR_FAN2, FR_FAN3]


def plate(key, h=90):
    """A broadcaster / company: its logo on a white card when the library has it, else a name plate in its colours."""
    lg, col, ink, txt = BROAD[key]
    f = L(lg) if lg else None
    if f:
        if f.suffix == ".jpg":                     # a logo shown on its own background (cropped from the brand's image)
            w = X._aspect(f) * h * 1.25
            return (f'<rect x="{-w / 2 - 10}" y="{-h * .625 - 10}" width="{w + 20}" height="{h * 1.25 + 20}" rx="16" fill="{WHITE}" {p.S} stroke-width="5"/>'
                    + X.logo(f, 0, 0, h * 1.25))
        return badge(lg, h, txt)
    w = max(260, len(txt) * h * 0.5 + 80)
    return (f'<rect x="{-w / 2}" y="{-h * .62}" width="{w}" height="{h * 1.24}" rx="16" fill="{col}" {p.S} stroke-width="5"/>'
            + p._t(txt, 0, h * 0.2, h * 0.56, ink))


def tag_over(c, sh, t, txt, x, y, col=INK, ink=WHITE, size=34):
    """A small name tag (who a drawn character is)."""
    return label(c, sh, t, txt, x, y, "tag", size)


def tvset(inner="", w=520, h=320, stand=True):
    """A living-room TV (dark frame, cream screen) with whatever is on it."""
    out = (f'<rect x="{-w / 2 - 20}" y="{-h / 2 - 20}" width="{w + 40}" height="{h + 40}" rx="18" fill="#22282C" {p.S}/>'
           f'<rect x="{-w / 2}" y="{-h / 2}" width="{w}" height="{h}" rx="8" fill="#DDE7E4"/>' + inner)
    if stand:
        out += (f'<rect x="-40" y="{h / 2 + 20}" width="80" height="40" fill="#22282C" {p.S} stroke-width="4"/>'
                f'<rect x="-150" y="{h / 2 + 56}" width="300" height="20" rx="8" fill="#22282C" {p.S} stroke-width="4"/>')
    return out


def pitch_tv(w=520, h=320):
    """A match on a TV screen: a green pitch with a centre circle and two dot-players."""
    return (f'<rect x="{-w / 2}" y="{-h / 2}" width="{w}" height="{h}" rx="8" fill="#6FA36A"/>'
            f'<line x1="0" y1="{-h / 2}" x2="0" y2="{h / 2}" stroke="{WHITE}" stroke-width="5"/>'
            f'<circle r="{h * 0.2}" fill="none" stroke="{WHITE}" stroke-width="5"/>'
            f'<circle cx="{-w * 0.2}" cy="{h * 0.1}" r="12" fill="#1E2F5C" stroke="{WHITE}" stroke-width="3"/>'
            f'<circle cx="{w * 0.15}" cy="{-h * 0.15}" r="12" fill="{BRICK}" stroke="{WHITE}" stroke-width="3"/>'
            f'<circle cx="{w * 0.05}" cy="{h * 0.05}" r="8" fill="{WHITE}" {p.S} stroke-width="3"/>')


def ligue1_logo(h=80):
    f = L("ligue1")
    return X.logo(f, 0, 0, h) if f else p._t("LIGUE 1", 0, h * 0.2, h * 0.6, INK)


def bar_grow(c, sh, x, base, w, h, col, t, d=0.8, i=None):
    """One bar growing up from a baseline (flat until t)."""
    i = i or c.uid("bar")
    sh.add(f'<g transform="translate({x} {base})"><g id="{i}" transform="translate(0 0) scale(1 0.001)">'
           f'<rect x="{-w / 2}" y="{-h}" width="{w}" height="{h}" fill="{col}" {p.S}/></g></g>')
    c.tween(i, t, d, "translate(0 0) scale(1 0.001)", "translate(0 0) scale(1 1)", "power2.out")
    return i


def arrow(x0, y0, x1, y1, col=INK, w=12):
    ang = math.atan2(y1 - y0, x1 - x0)
    a1, a2 = ang + 2.6, ang - 2.6
    return (f'<path d="M{x0} {y0} L{x1} {y1}" stroke="{col}" stroke-width="{w}" stroke-linecap="round" fill="none"/>'
            f'<path d="M{x1} {y1} L{x1 + 34 * math.cos(a1):.0f} {y1 + 34 * math.sin(a1):.0f} L{x1 + 34 * math.cos(a2):.0f} {y1 + 34 * math.sin(a2):.0f} Z" fill="{col}"/>')


def senate_hall(w=1920):
    """The French Senate's semicircle: tiers of red seats under a dome lantern."""
    rows = []
    for k in range(4):
        r = 300 + k * 110
        for a in range(-70, 71, 10 + k * 0):
            x = 960 + r * math.sin(math.radians(a))
            y = 980 - r * math.cos(math.radians(a)) * 0.45
            rows.append(f'<rect x="{x - 26:.0f}" y="{y - 20:.0f}" width="52" height="34" rx="8" fill="#A9433A" {p.S} stroke-width="3"/>')
    return (f'<rect x="0" y="0" width="{w}" height="1080" fill="#E4D8B8"/>'
            f'<path d="M260 760 Q960 300 1660 760" fill="none" stroke="{INK2}" stroke-width="5" opacity=".35"/>' + "".join(rows)
            + f'<rect x="760" y="820" width="400" height="140" rx="10" fill="{WOOD}" {p.S}/>')


def flat_window(w=360, h=420, big=False):
    """A flat's front: a studio (one window) or a penthouse (wide glass, terrace plants)."""
    if big:
        return (f'<rect x="{-w / 2}" y="{-h}" width="{w}" height="{h}" fill="#E9DFC4" {p.S}/>'
                f'<rect x="{-w / 2 + 30}" y="{-h + 40}" width="{w - 60}" height="{h * 0.55}" fill="#BFD8E0" {p.S} stroke-width="5"/>'
                + "".join(f'<line x1="{-w / 2 + 30 + k * (w - 60) / 4:.0f}" y1="{-h + 40}" x2="{-w / 2 + 30 + k * (w - 60) / 4:.0f}" y2="{-h + 40 + h * .55:.0f}" {p.S} stroke-width="4"/>' for k in range(1, 4))
                + f'<rect x="{-w / 2 - 20}" y="{-h * 0.36}" width="{w + 40}" height="24" fill="{INK2}" {p.S} stroke-width="4"/>'
                + "".join(f'<circle cx="{-w / 2 + 40 + k * 70}" cy="{-h * 0.36 - 22}" r="26" fill="{MONEY}" {p.S} stroke-width="4"/>' for k in range(int(w / 70))))
    return (f'<rect x="{-w / 2}" y="{-h}" width="{w}" height="{h}" fill="#D9CBAA" {p.S}/>'
            f'<rect x="-70" y="{-h + 60}" width="140" height="140" fill="#BFD8E0" {p.S} stroke-width="5"/>'
            f'<line x1="0" y1="{-h + 60}" x2="0" y2="{-h + 200}" {p.S} stroke-width="4"/>'
            f'<rect x="-50" y="-150" width="100" height="150" fill="{BRICK}" {p.S}/>')


def dossier(label_="", color=MUSTARD, w=420, h=300):
    """A big card folder with a white label: reports, decisions."""
    size = min(40, (w - 80) / (0.66 * max(1, len(label_))))
    return (f'<path d="M{-w / 2} {-h / 2} L{-w / 2 + 120} {-h / 2} L{-w / 2 + 150} {-h / 2 + 30} L{w / 2} {-h / 2 + 30} L{w / 2} {h / 2} L{-w / 2} {h / 2} Z" fill="{color}" {p.S}/>'
            f'<rect x="{-w / 2 + 30}" y="{-h / 2 + 70}" width="{w - 60}" height="{h * 0.4}" rx="6" fill="{WHITE}" {p.S} stroke-width="4"/>'
            + (p._t(label_, 0, -h / 2 + 70 + h * 0.2 + size * 0.35, size, INK) if label_ else ""))
