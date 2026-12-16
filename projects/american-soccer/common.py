"""Shared cast, helpers and recurring sets for the American soccer episode (Football Telly ep. 2)."""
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
COMMISH = dict(hair="bald", hair_color="#B9B4A8", beard=True, **C.executive("charcoal", tie=None, pocket=None, pin=WHITE))   # the MLS commissioner (Don Garber: bald, grey beard)
MLS_EXEC = dict(hair="side", **C.executive("charcoal", tie="#2F5D9E", pin=WHITE))
MLS_EXEC2 = dict(hair="long", hair_color="#5A4632", **C.executive("grey", tie=None, pocket=None, pin=WHITE))
BILLIONAIRE = dict(hair="slick", hair_color="#B9B4A8", **C.executive("black", tie=MUSTARD, pin=MUSTARD))
INVESTOR = C.investor()
OWNER_A = dict(hair="short", **C.executive("navy", tie=BRICK))
OWNER_B = dict(hair="curly", hair_color="#3A2A1E", **C.executive("camel", tie=INK))
BANKER = dict(hair="side", glasses=True, **C.executive("grey", tie=MONEY, pocket=WHITE))
EURO_FAN = dict(hair="short", **C.casual("#2F5D9E", "#4A5A6A"), scarf=BRICK)
US_FAN = dict(hair="short", cap=BRICK, **C.casual(NAVY, "#7D8A90"))
USL_EXEC = dict(hair="short", hair_color="#5A4632", **C.executive("navy", tie=MONEY, pin=MONEY))
SCHOLES = dict(hair="bald", hair_color="#B9B4A8", glasses=True, **C.executive("charcoal", tie="#5B3A8C", pin=WHITE))
COSMOS_EXEC = dict(hair="long", hair_color="#5A4632", mustache=True, **C.executive("camel", tie=BRICK, pocket=WHITE))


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
    "sac": (-121.49, 38.58), "sj": (-121.89, 37.34), "la": (-118.24, 34.05), "kc": (-94.58, 39.10), "sd": (-117.16, 32.72),
    "mia": (-80.19, 25.76), "ny": (-74.0, 40.71), "tor": (-79.38, 43.65), "mtl": (-73.57, 45.50), "min": (-93.27, 44.98),
    "tampa": (-82.46, 27.95), "ftl": (-80.14, 26.12), "sea": (-122.33, 47.61), "chi": (-87.63, 41.88), "dal": (-96.80, 32.78),
    "atl": (-84.39, 33.75), "bos": (-71.06, 42.36), "dc": (-77.04, 38.91), "den": (-104.99, 39.74), "por": (-122.68, 45.52),
    "slc": (-111.89, 40.76), "hou": (-95.37, 29.76), "aus": (-97.74, 30.27), "phi": (-75.17, 39.95), "cin": (-84.51, 39.10),
    "clb": (-82.99, 39.96), "nsh": (-86.78, 36.16), "orl": (-81.38, 28.54), "clt": (-80.84, 35.23), "stl": (-90.20, 38.63),
    "van": (-123.12, 49.28), "nj": (-74.15, 40.74),
}
MLS30 = ["atl", "aus", "clt", "chi", "cin", "clb", "dc", "dal", "den", "hou", "mia", "la", "la", "min", "mtl", "nsh", "ny", "nj",
         "orl", "phi", "por", "slc", "sd", "sj", "sea", "kc", "stl", "tor", "van", "bos"]


def us_map(c, sh, t=None, keys=(), how="fade", canada=True, fill="#E4D8B8", us_fill="#D9E6E3", pad=70, dx=0, dy=0,
           fit=None, extra_points=None):
    """Lower 48 (+ southern Canada) in an Albers projection. Returns the projected points for `keys`."""
    pts = {k: list(CITIES[k]) for k in set(keys) | set(CITIES)}
    pts.update(extra_points or {})
    g = project({"projection": "albers", "rotate": [96, 0],
                 "fit": {"points": fit or [[-124.5, 48.5], [-67, 45], [-117.5, 32.3], [-80, 25]], "pad": pad, "dx": dx, "dy": dy},
                 "countries": ["United States of America", "Canada", "Mexico"] if canada else ["United States of America", "Mexico"],
                 "points": pts})
    sh.surface = "map"
    sea = '<rect x="0" y="0" width="1920" height="1080" fill="#CFE0DC"/>'
    land = (f'<path d="{g["paths"]["Mexico"]}" fill="{fill}" stroke="{INK2}" stroke-width="2.5"/>'
            + (f'<path d="{g["paths"]["Canada"]}" fill="{fill}" stroke="{INK2}" stroke-width="2.5"/>' if canada else "")
            + f'<path d="{g["paths"]["United States of America"]}" fill="{us_fill}" {p.S} stroke-width="4"/>')
    sh.add(sea)
    if t is None:
        sh.add(land)
    else:
        c.item(sh, land, 0, 0, 1, t, how, d=0.35)
    return g["points"]


def cal(c, sh, t, top, big, x, y, s=1.0, tab=BRICK, how="drop", sfx=None):
    return c.item(sh, p.calendar(top, big, 300, 280, tab), x, y, s, t, how, sfx=sfx)


def cheque_usd(c, sh, t, payee, amount, x=960, y=520, memo="", header="", s=1.0, write_t=None, w=1100):
    """A dollar cheque; the pencil writes the amount into its box."""
    c.item(sh, X.cheque(payee, w, 440, memo, header, cur="$"), x, y, s, t, "up")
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
