"""Shared cast, helpers and recurring sets for the Serie A episode."""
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
HERE = Path(__file__).resolve().parent
MEDIA = HERE / "media" / "wiki"
CHLOGOS = C.LOGOS


def _valid(f: Path) -> bool:
    """A real image file (downloads that hit a rate limit leave HTML error pages behind)."""
    if not f.exists() or f.stat().st_size < 200:
        return False
    head = f.read_bytes()[:400].lstrip()
    if f.suffix == ".svg":
        return head.startswith(b"<svg") or head.startswith(b"<?xml")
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


# recurring cast
PRESIDENT = dict(hair="bald", hair_color=INK2, glasses=True, mustache=True, **C.executive("charcoal", tie=MONEY, pin="#3D6C9A"))
BOARD_A = dict(hair="side", **C.executive("navy", tie=BRICK))
BOARD_B = dict(hair="long", hair_color="#5A4632", **C.executive("grey", tie=None, pocket=None))
HOST = C.host()
ENGLISH_EXEC = dict(hair="slick", hair_color="#8A6A3A", **C.executive("navy", tie="#C8102E", pin="#C8102E"))
MILAN_EXEC = dict(hair="side", **C.executive("black", tie="#C0453C", pin="#C0453C"))
INTER_EXEC = dict(hair="slick", **C.executive("navy", tie="#2F5D9E", pin="#2F5D9E"))
JUVE_EXEC = dict(hair="short", **C.executive("black", tie=WHITE, pin="#22282C"))
INVESTOR = C.investor()


def W(c, phrase, t0, end=False):
    return c.T(phrase, after=max(0, t0 - 0.05), end=end)


def label(c, sh, t, txt, x, y, style="tag", size=54, **kw):
    return c.text(sh, t, txt, x, y, size, style=style, **kw)


def char(c, sh, x, y, s, look, face=0, pose="rest", mouth="smile", t0=0, t1=0, seed=0, **kw):
    ch = Char(c, x, y, s, face=face, pose=pose, mouth=mouth, **look, **kw)
    sh.add(ch.svg())
    ch.alive(t0, t1, seed)
    return ch


def seated(c, sh, x, look, face=0, s=1.12, y=990, pose="rest", mouth="smile", t0=0, t1=0, seed=0):
    sh.add(X.chair_back(x, y - 470 * s, "#5B4636"))
    return char(c, sh, x, y, s, look, face, pose, mouth, t0, t1, seed)


def board_room(c, sh, t0, t1, screen="", seats=True, president_seated=True):
    back, front = X.boardroom(screen)
    sh.add(back)
    cast = {}
    if seats:
        cast["a"] = seated(c, sh, 560, BOARD_A, face=1, t0=t0, t1=t1, seed=1)
        cast["b"] = seated(c, sh, 1360, BOARD_B, face=-1, t0=t0, t1=t1, seed=2)
    if president_seated:
        cast["p"] = seated(c, sh, 960, PRESIDENT, face=0, s=1.2, t0=t0, t1=t1, seed=3)
    return cast, front


def logo(name, x=0, y=0, h=100):
    f = L(name)
    return X.logo(f, x, y, h) if f else ""


def bg(sh, kind="sky", **kw):
    # what the pencil writes on in this shot (its ink is chosen to read on it)
    sh.surface = {"sky": "sky", "paper": "paper", "wall": "wall", "desk": "wood", "cork": "cork", "night": "night"}.get(kind, "paper")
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


def italy_map(c, sh, t, dx=330, fill=None, pad=60, how="fade", points=None, extra=()):
    g = project({"projection": "mercator", "fit": {"countries": ["Italy"], "pad": pad, "dx": dx},
                 "countries": ["Italy", *extra], "points": points or {}})
    c.item(sh, f'<path d="{g["paths"]["Italy"]}" fill="{fill or MONEY}" {p.S} stroke-width="5"/>', 0, 0, 1, t, how, d=0.3)
    return g


def pins(c, sh, pts, t, dt=0.05, color=BRICK, s=0.45, sfx_first=None):
    for k, (x, y) in enumerate(pts):
        c.item(sh, p.pin(color, s), x, y, 1, t + k * dt, "pop", sfx=sfx_first if k == 0 else None)


def rand_points_in(path_ok, n, box, seed=1):
    r = random.Random(seed)
    out = []
    while len(out) < n:
        x, y = r.uniform(box[0], box[2]), r.uniform(box[1], box[3])
        if path_ok(x, y):
            out.append((x, y))
    return out
