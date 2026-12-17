"""Shared cast, helpers and recurring sets for the Bundesliga episode (Football Telly ep. 3)."""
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
    for f in (CHLOGOS / f"{name}.png", MEDIA / f"{name}.png", MEDIA / f"{name}.svg"):
        if _valid(f):
            return f
    return None


def PH(name):
    f = MEDIA / f"{name}.jpg"
    return f if _valid(f) else None


# recurring cast (roles dress the part: owner rule)
HOST = C.host()
DFL_EXEC = dict(hair="side", glasses=True, **C.executive("charcoal", tie="#C8202F", pin=WHITE))      # league executives
DFL_EXEC2 = dict(hair="short", hair_color="#8A6A3A", **C.executive("navy", tie="#22282C", pin=WHITE))
CLUB_PRES = dict(hair="bald", hair_color="#B9B4A8", mustache=True, **C.executive("grey", tie="#C8202F", pin="#C8202F"))
INVESTOR = C.investor()
PE_INVESTOR = dict(hair="slick", hair_color="#22282C", sunglasses=True, **C.executive("black", tie=MUSTARD, pin=MUSTARD))
BANKER = dict(hair="side", glasses=True, **C.executive("grey", tie=MONEY, pocket=WHITE))
AUDITOR = dict(hair="long", hair_color="#5A4632", glasses=True, **C.executive("navy", tie=None, pocket=WHITE))
MEMBER = dict(hair="short", **C.casual("#C8202F", "#4A5A6A"), scarf="#C8202F")
MEMBER2 = dict(hair="long", hair_color="#8A6A3A", **C.casual("#7FA6A0", "#3B4650"), scarf=WHITE)
MEMBER3 = dict(hair="curly", hair_color="#3A2A1E", **C.casual(MUSTARD, "#4A5A6A"))
BVB_FAN = dict(hair="short", **C.casual("#F2C511", "#22282C"), scarf="#22282C")
BVB_FAN2 = dict(hair="long", hair_color="#5A4632", **C.casual("#22282C", "#4A5A6A"), scarf="#F2C511")
CHILD = dict(hair="curly", hair_color="#8A6A3A", **C.casual("#C8202F", "#4A5A6A"))
FR_EXEC = dict(hair="slick", hair_color="#5A4632", **C.executive("navy", tie="#2F5D9E", pin=WHITE))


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
    "munich": (11.58, 48.14), "dortmund": (7.47, 51.51), "leverkusen": (6.98, 51.03), "hamburg": (9.99, 53.55),
    "gelsenkirchen": (7.10, 51.52), "hannover": (9.73, 52.37), "sinsheim": (8.88, 49.25), "leipzig": (12.37, 51.34),
    "wolfsburg": (10.79, 52.42), "berlin": (13.40, 52.52), "frankfurt": (8.68, 50.11), "bonn": (7.10, 50.73),
    "stuttgart": (9.18, 48.78), "cologne": (6.96, 50.94), "bremen": (8.80, 53.08), "liverpool": (-2.98, 53.41),
    "madrid": (-3.70, 40.42), "birmingham": (-1.90, 52.49), "paris": (2.35, 48.86), "london": (-0.13, 51.51),
}


def de_map(c, sh, t=None, how="fade", fill="#E4D8B8", de_fill="#D9E6E3", pad=70, dx=0, dy=0, neighbours=True):
    """Germany (and its neighbours, pale) in Mercator. Returns projected points for CITIES."""
    nb = ["France", "Netherlands", "Belgium", "Poland", "Czechia", "Austria", "Switzerland", "Denmark", "Luxembourg"] if neighbours else []
    g = project({"projection": "mercator", "fit": {"countries": ["Germany"], "pad": pad, "dx": dx, "dy": dy},
                 "countries": ["Germany", *nb], "points": {k: list(v) for k, v in CITIES.items()}})
    sh.surface = "map"
    sh.add('<rect x="0" y="0" width="1920" height="1080" fill="#CFE0DC"/>')
    land = "".join(f'<path d="{g["paths"][n]}" fill="{fill}" stroke="{INK2}" stroke-width="2.5"/>' for n in nb if n in g["paths"])
    land += f'<path d="{g["paths"]["Germany"]}" fill="{de_fill}" {p.S} stroke-width="5"/>'
    if t is None:
        sh.add(land)
    else:
        c.item(sh, land, 0, 0, 1, t, how, d=0.35)
    return g["points"]


def europe_map(c, sh, keys=(), pad=60, fit=None):
    box = fit or [[-10.5, 36.0], [24.0, 58.5]]          # lon/lat corners (overseas territories would wreck a country fit)
    g = project({"projection": "mercator", "fit": {"points": box, "pad": pad},
                 "countries": ["Germany", "France", "United Kingdom", "Spain", "Portugal", "Italy", "Netherlands", "Belgium", "Ireland",
                               "Switzerland", "Austria", "Poland", "Czechia", "Denmark", "Luxembourg"],
                 "points": {k: list(v) for k, v in CITIES.items()}})
    sh.surface = "map"
    sh.add('<rect x="0" y="0" width="1920" height="1080" fill="#CFE0DC"/>')
    for n, d in g["paths"].items():
        col = "#D9E6E3" if n in keys else "#E4D8B8"
        sh.add(f'<path d="{d}" fill="{col}" stroke="{INK2}" stroke-width="{4 if n in keys else 2.5}"/>')
    return g["points"]


def cal(c, sh, t, top, big, x, y, s=1.0, tab=BRICK, how="drop", sfx=None):
    return c.item(sh, p.calendar(top, big, 300, 280, tab), x, y, s, t, how, sfx=sfx)


def cheque_eur(c, sh, t, payee, amount, x=960, y=520, memo="", header="", s=1.0, write_t=None, w=1100):
    """A euro cheque; the pencil writes the amount into its box."""
    c.item(sh, X.cheque(payee, w, 440, memo, header, cur="€"), x, y, s, t, "up")
    box = (x + (w / 2 - 330) * s, y + (-220 + 100) * s, x + (w / 2 - 40) * s, y + (-220 + 180) * s)
    bx0, by0, bx1, by1 = box
    c.handwrite(sh, write_t or (t + 0.5), amount, bx0 + 46 * s, by0 + 60 * s, 58 * s, INK, d=0.8,
                box=(bx0 + 40 * s, by0, bx1, by1), surface="cream")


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
    w = w or (len(txt) * 30 + 90)
    return (f'<path d="M{-w / 2} -50 L{w / 2 - 30} -50 L{w / 2 + 20} 0 L{w / 2 - 30} 50 L{-w / 2} 50 Z" fill="{col}" {p.S}/>'
            f'<circle cx="{w / 2 - 22}" cy="0" r="9" fill="{CREAM}" {p.S} stroke-width="4"/>' + p._t(txt, -14, 16, 46, ink))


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
        c.item(sh, f'<path d="{d}" fill="{col}" {p.S} stroke-width="5"/>', x, y, 1, None if t is None else t + k * dt, "grow")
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
