"""Shared cast and helpers for ep. 7, "The Brutal Business of a Manchester United Relegation".
Owner (2026-12-23): Serie A's storytelling, improved in staging, scene setting and acting; no zooms, nothing garbled,
the viewer must not miss a detail. Every scene happens in a dressed place (places.py) and people act the beat."""
import math
import random
from pathlib import Path

from channels.paper_explainer import cast as C
from channels.paper_explainer import kit as K
from channels.paper_explainer import props as p
from channels.paper_explainer import sets as X
from channels.paper_explainer import story as Y
from channels.paper_explainer.rig import Char, POSES, SHOULDER_X, SHOULDER_Y, UPPER, FORE

INK, INK2, CREAM, MUSTARD, MONEY, BRICK, SKY, WOOD = p.INK, p.INK2, p.CREAM, p.MUSTARD, p.MONEY, p.BRICK, p.SKY, p.WOOD
WHITE = X.WHITE
RED, NAVY, BLACK, GREY, DARK = "#C22A2E", "#22385E", "#22282C", "#8E999C", "#2A3B44"
DARKWOOD, BRASS, NIGHT = "#7A5434", "#C99A3C", "#22344A"
HERE = Path(__file__).resolve().parent
MEDIA = HERE / "media" / "wiki"
T = p._t

for _k, _v in {
    "united": dict(shirt=RED, pattern=None, pattern_color=None, shorts=WHITE, socks=BLACK, name="MANCHESTER UNITED", crest="manutd"),
    "united74": dict(shirt=RED, pattern=None, pattern_color=None, shorts=WHITE, socks=BLACK, name="MANCHESTER UNITED", crest=None),
    "city74": dict(shirt="#8FBBD9", pattern=None, pattern_color=None, shorts=WHITE, socks="#8FBBD9", name="MANCHESTER CITY", crest=None),
    "arsenal": dict(shirt="#D8372F", pattern=None, pattern_color=None, shorts=WHITE, socks="#D8372F", name="ARSENAL", crest="arsenal"),
    "leeds": dict(shirt=WHITE, pattern=None, pattern_color=None, shorts=WHITE, socks=WHITE, name="LEEDS UNITED", crest="leeds"),
    "southampton": dict(shirt="#D8372F", pattern="stripes", pattern_color=WHITE, shorts=BLACK, socks=WHITE, name="SOUTHAMPTON", crest="southampton"),
}.items():
    C.KITS[_k] = {**_v, "crest": (C.LOGOS / f"{_v['crest']}.png") if _v["crest"] else None}


def L(name):
    for f in (C.LOGOS / f"{name}.png", MEDIA / f"{name}.png", MEDIA / f"{name}.svg"):
        if f.exists() and f.stat().st_size > 200:
            return f
    return None


def PH(name):
    f = MEDIA / f"{name}.jpg"
    return f if f.exists() and f.read_bytes()[:3] == b"\xff\xd8\xff" else None


def logo(name, x=0, y=0, h=100, w=None):
    f = L(name)
    return X.logo(f, x, y, h, w) if f else ""


# ---------------------------------------------------------------- the cast (one look per role, kept through the film)
HOST = C.host()
CHIEF = dict(hair="side", hair_color="#5A4632", **C.executive("charcoal", tie=RED, pin=RED))                 # United's chief executive
CFO = dict(hair="bun", hair_color="#3A2A1E", glasses=True, **C.executive("navy", tie=None, pocket=RED))       # United's finance chief
LAWYER = dict(hair="bald", hair_color="#8A7A66", glasses=True, **C.executive("black", tie=GREY, pocket=WHITE))
ADI = dict(hair="slick", hair_color="#22282C", **C.executive("black", tie=WHITE, pocket=None, pin=WHITE))     # the Adidas executive
ADI2 = dict(hair="long", hair_color="#8A6A3A", **C.executive("black", tie=None, pocket=None, pin=WHITE))
BANKER = dict(hair="slick", hair_color="#B9B4A8", glasses=True, mustache=True, **C.executive("grey", tie=NAVY, pocket=WHITE))
BANKER2 = dict(hair="short", hair_color="#22282C", skin="#B98A62", **C.executive("navy", tie=MUSTARD, pocket=WHITE))
OFFICIAL = dict(hair="short", hair_color="#5A4632", glasses=True, **C.executive("navy", tie="#6A3F8F", pin="#6A3F8F"))   # league officials
OFFICIAL2 = dict(hair="long", hair_color="#22282C", skin="#C99A74", **C.executive("charcoal", tie=None, pocket="#6A3F8F"))
RIVAL = dict(hair="quiff", hair_color="#8A6A3A", **C.executive("navy", tie=SKY, pin=SKY))                      # another club's director
RIVAL2 = dict(hair="bald", hair_color="#5A4632", beard=True, **C.executive("grey", tie=MONEY, pin=MONEY))
RIVAL3 = dict(hair="curly", hair_color="#22282C", skin="#8E5E3E", **C.executive("camel", tie=NAVY, pocket=None))
TVEXEC = dict(hair="quiff", hair_color="#22282C", glasses=True, **C.executive("ink", tie=MUSTARD, pin=MUSTARD))
DAD = dict(hair="short", hair_color="#5A4632", **C.casual(RED, "#4A5A6A"))
MUM = dict(hair="long", hair_color="#8A4A2E", **C.casual("#5C9A57", "#4A5A6A"))
KID = dict(hair="curly", hair_color="#5A4632", **C.casual(RED, "#22385E"))
GRANDAD = dict(hair="bald", hair_color="#B9B4A8", glasses=True, mustache=True, **C.casual("#8A7A66", "#4A5A6A", scarf=RED))
FAN_A = dict(hair="short", hair_color="#22282C", skin="#B98A62", **C.casual(RED, "#22282C", scarf=WHITE))
FAN_B = dict(hair="long", hair_color="#5A4632", **C.casual("#4A5A6A", "#22385E", scarf=RED))
FAN_C = dict(hair="side", hair_color="#8A6A3A", **C.casual(RED, "#4A5A6A", scarf=RED))
FAN_D = dict(hair="bald", hair_color="#5A4632", beard=True, **C.casual("#7FA6A0", "#22282C", scarf=RED))
LAGOS_FAN = dict(hair="short", hair_color="#22282C", skin="#8A5A3A", **C.player("united", None, legwear="trousers", legwear_color="#3B4650", socks=None, shoes="shoes"))
CLERK = dict(hair="long", hair_color="#A5542E", glasses=False, **C.casual("#7FA6A0", "#3B4650", collar=WHITE))
DOCTOR = dict(hair="side", hair_color="#B9B4A8", glasses=True, **C.executive("#F3F0E4", tie=INK2, pocket=None))
WORKER = C.worker()
BUILDER = dict(C.worker(), hair="short", skin="#C99A74")
KITMAN = dict(hair="bald", hair_color="#8A7A66", mustache=True, **C.casual("#3B4650", "#22282C"))
MANAGER = dict(hair="short", hair_color="#5A4632", beard=True, **C.casual("#22282C", "#22282C", scarf=None))
SKINS = [None, "#B98A62", None, "#8A5A3A", "#DDB592"]
HAIRS = ["short", "curly", "side", "quiff", "short", "bald", "slick"]


def W(c, phrase, t0, end=False):
    return c.T(phrase, after=max(0, t0 - 0.05), end=end)


def label(c, sh, t, txt, x, y, style="tag", size=48, **kw):
    return c.text(sh, t, txt, x, y, size, style=style, **kw)


def char(c, sh, x, y, s, look, face=0, pose="rest", mouth="smile", t0=0, t1=0, seed=0, **kw):
    ch = Char(c, x, y, s, face=face, pose=pose, mouth=mouth, **{**look, **kw})
    sh.add(ch.svg())
    ch.alive(t0, t1, seed)
    return ch


def player(c, sh, kit, x, y, s=1.0, face=0, pose="rest", mouth="smile", number=None, k=0, t0=0, t1=0, seed=0, **kw):
    return char(c, sh, x, y, s, C.player(kit, number), face, pose, mouth, t0, t1, seed,
                **{"hair": HAIRS[k % len(HAIRS)], "skin": SKINS[k % len(SKINS)], "hair_color": ["#22282C", "#5A4632", "#8A6A3A"][k % 3], **kw})


def hand_xy(x, y, s, pose="rest", side="R"):
    """Where a character's hand is on the stage in a pose (for props that change hands)."""
    sh, el = POSES[pose]["arm" + side]
    sx = -SHOULDER_X if side == "L" else SHOULDER_X
    sg = 1 if side == "L" else -1
    a1, a2 = math.radians(sg * sh), math.radians(sg * (sh + el))
    ex, ey = sx - UPPER * math.sin(a1), SHOULDER_Y + UPPER * math.cos(a1)
    hx, hy = ex - (FORE + 7) * math.sin(a2), ey + (FORE + 7) * math.cos(a2)
    return x + hx * s, y + hy * s


# ---------------------------------------------------------------- props (origin = centre bottom unless noted)
def sheet(w=150, h=200, title="", lines=5, col=WHITE, seal=None, title_col=INK, big=""):
    """A paper document, centred on (0, 0)."""
    o = f'<rect x="{-w / 2}" y="{-h / 2}" width="{w}" height="{h}" rx="5" fill="{col}" {p.S} stroke-width="4"/>'
    if title:
        o += T(title, 0, -h / 2 + h * .17, min(h * .11, w * .8 / (.68 * len(title))), title_col)
    if big:
        o += T(big, 0, h * .1, min(h * .3, w * .86 / (.6 * len(big))), title_col)
    else:
        o += "".join(f'<line x1="{-w * .36}" y1="{-h * .22 + k * h * .5 / max(1, lines - 1)}" x2="{w * (.36 if k % 3 < 2 else .1)}" y2="{-h * .22 + k * h * .5 / max(1, lines - 1)}" stroke="{INK2}" stroke-width="4" opacity=".4"/>' for k in range(lines))
    if seal:
        o += f'<circle cx="{w * .27}" cy="{h * .36}" r="{w * .1}" fill="{seal}" {p.S} stroke-width="3"/>'
    return o


def notes_stack(n=5, w=150, col=MONEY):
    """A stack of banknote bundles standing on (0, 0)."""
    return "".join(f'<g transform="translate({(k % 2) * 5 - 2} {-k * 25})"><rect x="{-w / 2}" y="-26" width="{w}" height="25" rx="4" fill="{col}" {p.S} stroke-width="3.5"/>'
                   f'<rect x="-16" y="-26" width="32" height="25" fill="{CREAM}" {p.S} stroke-width="2.5"/></g>' for k in range(n))


def coin(r=30, sym="£"):
    return (f'<circle r="{r}" fill="{MUSTARD}" {p.S} stroke-width="{max(3, r * .13):.1f}"/><circle r="{r * .74}" fill="none" stroke="{BRASS}" stroke-width="{max(2, r * .08):.1f}"/>'
            + T(sym, 0, r * .36, r * 1.05, INK))


def sack(txt="£", s=1.0, col="#C9A46A"):
    return (f'<g transform="scale({s})"><path d="M-64 0 Q-92 -84 -30 -124 L-42 -154 L42 -154 L30 -124 Q92 -84 64 0 Z" fill="{col}" {p.S} stroke-width="5"/>'
            f'<line x1="-34" y1="-128" x2="34" y2="-128" {p.S} stroke-width="6"/>' + T(txt, 0, -38, 64 if len(txt) < 3 else 30, INK) + '</g>')


def chip(txt, col=BRICK, size=34, ink=WHITE):
    """A small tag, centred on (0, 0) (owner: small marks only)."""
    w = len(txt) * size * (.66 if txt.isupper() else .56) + size * 1.3
    return (f'<rect x="{-w / 2:.0f}" y="{-size * .86:.0f}" width="{w:.0f}" height="{size * 1.72:.0f}" rx="{size * .5:.0f}" fill="{col}" {p.S} stroke-width="4"/>' + T(txt, 0, size * .36, size, ink))


def sign(txt, w=None, h=80, col=INK, ink=WHITE, size=None, post=0):
    """A painted sign centred on (0, 0); `post` = length of the legs below it."""
    size = size or h * .5
    w = w or len(txt) * size * .68 + 60
    size = min(size, (w - 40) / (.68 * max(1, len(txt))))      # the words always keep a margin inside the board
    o = ""
    if post:
        o = "".join(f'<rect x="{x - 7}" y="{h / 2 - 4}" width="14" height="{post}" fill="{DARKWOOD}" {p.S} stroke-width="4"/>' for x in (-w * .32, w * .32))
    return o + f'<rect x="{-w / 2:.0f}" y="{-h / 2}" width="{w:.0f}" height="{h}" rx="8" fill="{col}" {p.S} stroke-width="5"/>' + T(txt, 0, size * .36, size, ink)


def crest(name="manutd", h=120, card=False):
    lg = logo(name, 0, 0, h)
    return (f'<circle r="{h * (1.12 if name == "adidas" else .72):.0f}" fill="{WHITE}" {p.S} stroke-width="5"/>' if card else "") + lg


def calendar(top, big, s=1.0, tab=RED):
    return f'<g transform="scale({s})">{p.calendar(top, big, 260, 250, tab)}</g>'


def case(col=DARKWOOD):
    """A briefcase to carry (origin = the handle)."""
    return (f'<path d="M-16 4 Q0 -10 16 4" fill="none" {p.S} stroke-width="6"/><rect x="-46" y="4" width="92" height="62" rx="8" fill="{col}" {p.S} stroke-width="5"/>'
            f'<line x1="-46" y1="30" x2="46" y2="30" {p.S} stroke-width="3"/><rect x="-7" y="24" width="14" height="13" fill="{MUSTARD}" {p.S} stroke-width="3"/>')


def desk(x, top=760, w=760, col=DARKWOOD, panel="#8E6A48", bottom=1080):
    """A desk or counter seen from the front: its top edge at `top`, the panel down to `bottom`."""
    return (f'<rect x="{x - w / 2 + 24}" y="{top + 30}" width="{w - 48}" height="{bottom - top - 30}" fill="{panel}" {p.S} stroke-width="5"/>'
            + "".join(f'<rect x="{x - w / 2 + 50 + k * (w - 100) / 3:.0f}" y="{top + 60}" width="{(w - 100) / 3 - 24:.0f}" height="{max(20, bottom - top - 100)}" rx="6" fill="none" stroke="{col}" stroke-width="5"/>' for k in range(3))
            + f'<rect x="{x - w / 2}" y="{top}" width="{w}" height="34" rx="8" fill="{col}" {p.S} stroke-width="5"/>')


def person_bg(x, y, s, shirt=INK2, skin=None, hair="#5A4632"):
    """A simple background person, waist-up (spectators, a queue behind glass)."""
    sk = skin or "#FBF5E6"
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-40 0 Q-40 -72 0 -72 Q40 -72 40 0 Z" fill="{shirt}" {p.S} stroke-width="4"/>'
            f'<circle cy="-104" r="33" fill="{sk}" {p.S} stroke-width="4"/><path d="M-33 -108 Q-30 -142 0 -142 Q30 -142 33 -108 Q0 -128 -33 -108 Z" fill="{hair}"/>'
            f'<circle cx="-11" cy="-102" r="3.6" fill="{INK}"/><circle cx="11" cy="-102" r="3.6" fill="{INK}"/></g>')


def slide(c, i, t, d, x0, y0, x1, y1, s0=1.0, s1=None, ease="power2.inOut"):
    """Move an item (placed with c.item at its home) by offsets."""
    s1 = s0 if s1 is None else s1
    c.tween(i, t, d, f"translate({x0:.0f} {y0:.0f}) scale({s0})", f"translate({x1:.0f} {y1:.0f}) scale({s1})", ease)


def fall(c, i, t, d=0.6, dist=900):
    slide(c, i, t, d, 0, 0, 0, dist, ease="power2.in")


def rain(c, sh, t0, t1, n=46, seed=3, col="#8FB0B8"):
    r = random.Random(seed)
    for k in range(n):
        x, y = r.randint(20, 1960), r.randint(-240, 860)
        i = c.uid("rn")
        sh.add(f'<g transform="translate({x} {y})"><g id="{i}" data-bleed="1"><line x1="0" y1="0" x2="-13" y2="42" stroke="{col}" stroke-width="4.5" stroke-linecap="round" opacity=".8"/></g></g>')
        d = .7 + r.random() * .5
        c.tw(f'tl.fromTo("#{i}",{{attr:{{transform:"translate(0 0)"}}}},{{attr:{{transform:"translate(-80 260)"}},duration:{d:.2f},ease:"none",repeat:{int((t1 - t0) / d) + 1},immediateRender:false}},{t0:.3f});')


def snow(c, sh, t0, t1, n=40, seed=5, box=(0, 0, 1920, 900), r0=4):
    r = random.Random(seed)
    for k in range(n):
        x, y = r.randint(box[0], box[2]), r.randint(box[1], box[3])
        i = c.uid("sn")
        sh.add(f'<g transform="translate({x} {y})"><g id="{i}" data-bleed="1"><circle r="{r0 + r.random() * 4:.1f}" fill="{WHITE}" opacity=".9"/></g></g>')
        d = 3 + r.random() * 2
        c.tw(f'tl.fromTo("#{i}",{{attr:{{transform:"translate(0 -40)"}}}},{{attr:{{transform:"translate(-24 120)"}},duration:{d:.2f},ease:"none",repeat:{int((t1 - t0) / d) + 1},immediateRender:false}},{t0:.3f});')


def coins_fly(c, sh, t, x0, y0, x1, y1, n=6, gap=.12, d=.55, r=22, arc=-120):
    """Coins travelling from one place to another, one after the other."""
    for k in range(n):
        i = c.uid("cf")
        sh.add(f'<g id="{i}" opacity="0" transform="translate({x0} {y0})">{coin(r)}</g>')
        a = t + k * gap
        mx, my = (x0 + x1) / 2, min(y0, y1) + arc
        c.tw(f'tl.set("#{i}",{{opacity:0}},{sh.t0:.3f});tl.set("#{i}",{{opacity:1}},{a:.3f});'
             f'tl.fromTo("#{i}",{{attr:{{transform:"translate({x0:.0f} {y0:.0f})"}}}},{{attr:{{transform:"translate({mx:.0f} {my:.0f})"}},duration:{d / 2:.3f},ease:"power1.out",immediateRender:false}},{a:.3f});'
             f'tl.fromTo("#{i}",{{attr:{{transform:"translate({mx:.0f} {my:.0f})"}}}},{{attr:{{transform:"translate({x1:.0f} {y1:.0f})"}},duration:{d / 2:.3f},ease:"power1.in",immediateRender:false}},{a + d / 2:.3f});'
             f'tl.set("#{i}",{{opacity:0}},{a + d:.3f});')
        c.mark(a)


def level(c, sh, x, base, w, h0, h1, t, d, col, wave=True):
    """A filled column whose height changes from h0 to h1 at t (jars, tanks). Drawn from `base` upwards."""
    if t + d <= sh.t0:                         # already changed before this cut
        h0, t = h1, None
    i = c.uid("lv")
    top = max(h0, h1, 1)
    sh.add(f'<g transform="translate({x} {base})"><g id="{i}" data-rest="1" transform="scale(1 {max(.001, h0 / top):.4f})"><rect x="{-w / 2}" y="{-top}" width="{w}" height="{top}" fill="{col}"/></g></g>')
    if t is None:
        return i
    c.tw(f'tl.set("#{i}",{{attr:{{transform:"scale(1 {max(.001, h0 / top):.4f})"}}}},{min(sh.t0, t - .01):.3f});'
         f'tl.fromTo("#{i}",{{attr:{{transform:"scale(1 {max(.001, h0 / top):.4f})"}}}},{{attr:{{transform:"scale(1 {max(.001, h1 / top):.4f})"}},duration:{d},ease:"power2.inOut",immediateRender:false}},{t:.3f});')
    c.mark(t)
    return i


def rect_(w, h):
    return f'<rect x="{-w / 2}" y="{-h / 2}" width="{w}" height="{h}" fill="{CREAM}" {p.S}/>'


def pic(c, sh, t, key, caption, x, y, w=460, h=None, rot=-3, fallback=None, **kw):
    """A real photo as a taped polaroid."""
    f = PH(key)
    if f is None:
        import os
        if not os.environ.get("DRAFT"):            # a render never goes out with a missing photo
            raise FileNotFoundError(f"photo {key}")
        return c.item(sh, rect_(w, (h or w * .72) + 90) + T(caption, 0, 0, 24), x, y, 1, t, "drop")
    return K.photo(c, sh, t, f, caption, x, y, w, h, rot, **kw)
