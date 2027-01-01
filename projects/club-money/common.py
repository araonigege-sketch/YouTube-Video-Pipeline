"""Shared cast and helpers for ep. 11, "The Rather Interesting Business Behind Football’s New Super-Stadiums" (from ep. 10's kit)."""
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
GOLD, CLARET, PURPLE = "#F2B32C", "#7A2A45", "#4B2A68"
EURO = "#86B07F"                            # banknotes: green, all film long
LIRA = EURO
PL2425 = ("arsenal", "astonvilla", "bournemouth", "brentford", "brighton", "chelsea", "palace", "everton", "fulham", "ipswich",
          "leicester", "liverpool", "mancity", "manutd", "newcastle", "forest", "southampton", "spurs", "westham", "wolves")   # 2024/25
HERE = Path(__file__).resolve().parent
MEDIA = HERE / "media" / "wiki"
T = p._t

for _k, _v in {
    "ars": dict(shirt=RED, pattern=None, pattern_color=None, shorts=WHITE, socks=RED, name="ARSENAL", crest="arsenal"),
    "mci": dict(shirt="#8CBFE0", pattern=None, pattern_color=None, shorts=WHITE, socks="#8CBFE0", name="MAN CITY", crest="mancity"),
    "liv": dict(shirt="#B8202B", pattern=None, pattern_color=None, shorts="#B8202B", socks="#B8202B", name="LIVERPOOL", crest="liverpool"),
    "ref": dict(shirt="#D6E04A", pattern=None, pattern_color=None, shorts=BLACK, socks=BLACK, name="REFEREE", crest=None),
    "esp": dict(shirt="#C0202E", pattern=None, pattern_color=None, shorts=NAVY, socks="#C0202E", name="SPAIN", crest=None),
    "bot": dict(shirt=WHITE, pattern="stripes", pattern_color=BLACK, shorts=BLACK, socks=BLACK, name="BOTAFOGO", crest="botafogo"),
    "san": dict(shirt=WHITE, pattern=None, pattern_color=None, shorts=WHITE, socks=WHITE, name="SANTOS", crest="santos"),
    "thn": dict(shirt="#C8202F", pattern=None, pattern_color=None, shorts=WHITE, socks="#C8202F", name="THUN", crest="thun"),
    "hil": dict(shirt="#2456A8", pattern=None, pattern_color=None, shorts="#2456A8", socks="#2456A8", name="AL HILAL", crest="alhilal"),
    "nga": dict(shirt="#2F9A5A", pattern=None, pattern_color=None, shorts=WHITE, socks="#2F9A5A", name="NIGERIA", crest=None),
    "jpn": dict(shirt="#24408E", pattern=None, pattern_color=None, shorts=WHITE, socks="#24408E", name="JAPAN", crest=None),
    "plain": dict(shirt=SKY, pattern=None, pattern_color=None, shorts=WHITE, socks=SKY, name="CLUB", crest=None),
    "teal": dict(shirt="#6FA7A0", pattern=None, pattern_color=None, shorts=WHITE, socks="#6FA7A0", name="CLUB", crest=None),
    "must": dict(shirt=MUSTARD, pattern=None, pattern_color=None, shorts=INK, socks=MUSTARD, name="CLUB", crest=None),
    "brick": dict(shirt=BRICK, pattern=None, pattern_color=None, shorts=WHITE, socks=BRICK, name="CLUB", crest=None),
}.items():
    _f = C.LOGOS / f"{_v['crest']}.png"
    C.KITS[_k] = {**_v, "crest": _f if _v["crest"] and _f.exists() else None}


def L(name):
    for f in (C.LOGOS / f"{name}.png", MEDIA / f"{name}.png", MEDIA / f"{name}.svg", C.LOGOS / f"{name}.svg"):
        if f.exists() and f.stat().st_size > 200:
            return f
    return None


def PH(name):
    f = MEDIA / f"{name}.jpg"
    return f if f.exists() and f.read_bytes()[:3] == b"\xff\xd8\xff" else None


def logo(name, x=0, y=0, h=100, w=None):
    f = L(name)
    if f is None:
        import os
        if not os.environ.get("DRAFT"):            # a render never goes out with a missing logo
            raise FileNotFoundError(f"logo {name}")
        return f'<g transform="translate({x} {y})">' + sign("?" + name, 220, 80, GREY) + "</g>"
    return X.logo(f, x, y, h, w)


# ---------------------------------------------------------------- the cast (one look per role, kept through the film)
HOST = C.host()
FIFAM = dict(hair="side", hair_color="#5E5A55", **C.executive("navy", tie="#4F86C6", pocket=WHITE, pin="#4F86C6"))              # FIFA's official
UEFAM = dict(hair="bun", hair_color="#5A4632", glasses=True, **C.executive("charcoal", tie=None, pocket=RED, pin=RED))           # UEFA's official
INV = dict(hair="slick", hair_color="#B9B4A8", glasses=True, **C.executive("black", tie=MUSTARD, pocket=MUSTARD, pin=MUSTARD))   # the investor we follow
INV2 = dict(hair="long", hair_color="#22282C", skin="#C99A74", **C.executive("ink", tie=None, pocket=WHITE))                     # a second investor
INV3 = dict(hair="bald", hair_color="#5A4632", beard=True, skin="#B98A62", **C.executive("grey", tie=NAVY, pocket=WHITE))        # a third
OWNER = dict(hair="quiff", hair_color="#8E8A82", **C.executive("charcoal", tie=RED, pocket=WHITE, pin=RED))                      # a club's owner
SMALL = dict(hair="curly", hair_color="#3A2A1E", skin="#DDB592", **C.executive("camel", tie=INK, pocket=WHITE))                  # a small club's director
SMALL2 = dict(hair="bun", hair_color="#22282C", skin="#C99A74", **C.executive("ink", tie=None, pocket=MUSTARD))
PLM = dict(hair="quiff", hair_color="#8E8A82", **C.executive("navy", tie=PURPLE, pocket=WHITE, pin=PURPLE))                      # the Premier League
LIGUE = dict(hair="long", hair_color="#5A4632", **C.executive("navy", tie=None, pocket="#C9D64A", pin="#C9D64A"))               # the French league
BRAZ = dict(hair="short", hair_color="#22282C", skin="#B98A62", mustache=True, **C.executive("camel", tie="#2F9A5A", pocket=WHITE))  # a Brazilian director
SWISS = dict(hair="bald", hair_color="#8A7A66", glasses=True, **C.executive("grey", tie=RED, pocket=WHITE, pin=RED))             # a Swiss club official
SAUDI = dict(hair="short", hair_color="#22282C", skin="#C99A74", beard=True, **C.executive("ink", tie="#2456A8", pocket=WHITE))
BANKER = dict(hair="slick", hair_color="#B9B4A8", glasses=True, mustache=True, **C.executive("grey", tie=NAVY, pocket=WHITE))
AUDITOR = dict(hair="side", hair_color="#22282C", glasses=True, **C.executive("grey", tie=INK, pocket=None))
REGUL = dict(hair="bun", hair_color="#5A4632", glasses=True, skin="#8A5A3A", **C.executive("charcoal", tie=None, pocket=SKY))   # the regulator
LAWYER = dict(hair="side", hair_color="#5A4632", **C.executive("black", tie=WHITE, pocket=None))
TVEXEC = dict(hair="quiff", hair_color="#22282C", glasses=True, **C.executive("ink", tie=MUSTARD, pin=MUSTARD))
TVEXEC2 = dict(hair="long", hair_color="#22282C", skin="#C99A74", **C.executive("navy", tie=None, pocket=MUSTARD))
AGENT = dict(hair="slick", hair_color="#22282C", sunglasses=True, **C.executive("camel", tie=None, pocket=BRICK))
COACH = dict(hair="bun", hair_color="#22282C", skin="#8A5A3A", **C.casual("#2F9A5A", "#3B4650", collar=WHITE))
GIRL = dict(hair="curly", hair_color="#22282C", skin="#8A5A3A", **C.casual("#2F9A5A", "#3B4650"))
SHOPA = dict(hair="bald", hair_color="#8A7A66", mustache=True, **C.casual("#7FA6A0", "#3B4650", collar=WHITE))
SHOPB = dict(hair="curly", hair_color="#5A4632", **C.casual(BRICK, "#4A5A6A", collar=WHITE))
FAN_AR = dict(hair="short", hair_color="#22282C", skin="#DDB592", **C.casual(RED, "#3B4650", scarf=WHITE))
FAN_LI = dict(hair="long", hair_color="#5A4632", **C.casual("#B8333B", "#22385E", scarf=MUSTARD))
FAN_BL = dict(hair="curly", hair_color="#22282C", skin="#8A5A3A", **C.casual("#2F5D9E", "#3B4650", scarf=WHITE))
FAN_GO = dict(hair="bun", hair_color="#3A2A1E", skin="#DDB592", **C.casual(GOLD, "#22282C", scarf=BLACK))
FAN_CL = dict(hair="bald", hair_color="#22282C", beard=True, **C.casual(CLARET, "#4A5A6A", scarf="#9CC4E4"))
FAN_GR = dict(hair="side", hair_color="#5A4632", mustache=True, **C.casual("#6E9C74", "#3B4650", scarf=WHITE))
FAN_ES = dict(hair="short", hair_color="#22282C", skin="#DDB592", **C.casual("#C0202E", "#22385E", scarf=GOLD))
FAN_BO = dict(hair="curly", hair_color="#22282C", skin="#8A5A3A", **C.casual(BLACK, "#4A5A6A", scarf=WHITE))
FAN_TH = dict(hair="bun", hair_color="#5A4632", **C.casual("#C8202F", "#3B4650", scarf=WHITE))
FANS = (FAN_AR, FAN_BL, FAN_GO, FAN_CL, FAN_LI, FAN_GR)
VIEWER = FAN_BL            # the subscriber we follow
KID = dict(hair="curly", hair_color="#5A4632", **C.casual(MUSTARD, "#22385E"))
SKINS = [None, "#B98A62", None, "#8A5A3A", "#DDB592"]
HAIRS = ["short", "curly", "side", "quiff", "short", "bald", "slick"]


def W(c, phrase, t0, end=False):
    """When the narrator says `phrase` in this shot (t0 on). A scene cut in two asks for words of its first half too:
    those come back as a time before t0, so their item is simply already there."""
    try:
        t = c.T(phrase, after=max(0, t0 - 0.05), end=end)
        if t < t0 + 20:
            return t
    except KeyError:
        t = None
    try:
        u = c.T(phrase, after=max(0, t0 - 9), end=end)
    except KeyError:
        u = None
    if u is None or u >= t0:
        raise KeyError(f"{phrase!r} is not said near {t0:.1f}s")
    return u


def label(c, sh, t, txt, x, y, style="tag", size=48, **kw):
    return c.text(sh, t, txt, x, y, size, style=style, **kw)


for _n in ("present", "holdup", "shake", "point", "wave", "fistup"):      # one-armed gestures, made with the other arm
    _q = POSES[_n]
    POSES.setdefault(_n + "~", dict(armL=_q["armR"], armR=_q["armL"], legL=_q["legR"], legR=_q["legL"], lean=-_q["lean"], head=-_q["head"]))


def char(c, sh, x, y, s, look, face=0, pose="rest", mouth="smile", t0=0, t1=0, seed=0, **kw):
    """A character who looks left also gestures to the left."""
    mir = lambda n: n + "~" if n and face < 0 and n + "~" in POSES else n
    ch = Char(c, x, y, s, face=face, pose=mir(pose), mouth=mouth, **{**look, **kw})
    _pose = ch.pose
    ch.pose = lambda t, name=None, *a, **k: _pose(t, mir(name), *a, **k)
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


def crest(name="arsenal", h=120, card=False):
    lg = logo(name, 0, 0, h)
    return (f'<circle r="{h * (1.12 if name in () else .72):.0f}" fill="{WHITE}" {p.S} stroke-width="5"/>' if card else "") + lg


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


def coins_fly(c, sh, t, x0, y0, x1, y1, n=6, gap=.12, d=.55, r=22, arc=-120, sym="£"):
    """Coins travelling from one place to another, one after the other."""
    for k in range(n):
        i = c.uid("cf")
        sh.add(f'<g id="{i}" opacity="0" transform="translate({x0} {y0})">{coin(r, sym)}</g>')
        a = t + k * gap
        mx, my = (x0 + x1) / 2, min(y0, y1) + arc
        c.tw(f'tl.set("#{i}",{{opacity:0}},{sh.t0:.3f});tl.set("#{i}",{{opacity:1}},{a:.3f});'
             f'tl.fromTo("#{i}",{{attr:{{transform:"translate({x0:.0f} {y0:.0f})"}}}},{{attr:{{transform:"translate({mx:.0f} {my:.0f})"}},duration:{d / 2:.3f},ease:"power1.out",immediateRender:false}},{a:.3f});'
             f'tl.fromTo("#{i}",{{attr:{{transform:"translate({mx:.0f} {my:.0f})"}}}},{{attr:{{transform:"translate({x1:.0f} {y1:.0f})"}},duration:{d / 2:.3f},ease:"power1.in",immediateRender:false}},{a + d / 2:.3f});'
             f'tl.set("#{i}",{{opacity:0}},{a + d:.3f});')
        c.mark(a)


def level(c, sh, x, base, w, h0, h1, t, d, col, wave=True):
    """A filled column whose height changes from h0 to h1 at t (jars, tanks). Drawn from `base` upwards."""
    if t is not None and t + d <= sh.t0:       # already changed before this cut
        h0, t = h1, None
    if t is None:
        h0 = h1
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
