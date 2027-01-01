"""Ep. 12 kit, "How Football Clubs Make Money": the viewer and the club owner we follow, the stall, new sets and props."""
from stadia import *
import places as PL

WXR, CEL, BRE, BEN, BHA, IPS, FLA = "#C8242E", "#2C8A57", "#D1343B", "#D0202E", "#2A62B4", "#3765B0", "#B81E2A"
for _k, _v in {
    "wrx": dict(shirt=WXR, pattern=None, pattern_color=None, shorts=WHITE, socks=WXR, name="WREXHAM", crest="wrexham"),
    "cel": dict(shirt=WHITE, pattern="hoops", pattern_color=CEL, shorts=WHITE, socks=WHITE, name="CELTIC", crest="celtic"),
    "bre": dict(shirt=WHITE, pattern="stripes", pattern_color=BRE, shorts=BLACK, socks=BLACK, name="BRENTFORD", crest="brentford"),
    "ben": dict(shirt=BEN, pattern=None, pattern_color=None, shorts=WHITE, socks=BEN, name="BENFICA", crest="benfica"),
    "bha": dict(shirt=WHITE, pattern="stripes", pattern_color=BHA, shorts=BHA, socks=WHITE, name="BRIGHTON", crest="brighton"),
    "fla": dict(shirt=FLA, pattern="hoops", pattern_color=BLACK, shorts=WHITE, socks=FLA, name="FLAMENGO", crest="flamengo"),
    "mun": dict(shirt="#C02A30", pattern=None, pattern_color=None, shorts=WHITE, socks=BLACK, name="MAN UTD", crest="manutd"),
    "blu": dict(shirt="#4F7FB8", pattern=None, pattern_color=None, shorts=WHITE, socks="#4F7FB8", name="CLUB", crest=None),
}.items():
    _f = C.LOGOS / f"{_v['crest']}.png"
    C.KITS[_k] = {**_v, "crest": _f if _v["crest"] and _f.exists() else None}

CITY.update({"wrexham": (-3.0, 53.05), "rio": (-43.2, -22.9), "quito": (-78.45, -0.35), "chicago": (-87.6, 41.9), "perth": (115.9, -31.9), "glasgow": (-4.25, 55.86), "delhi": (77.2, 28.6), "lima": (-77.0, -12.0)})

# the cast of this film
_VIEW = dict(hair="long", hair_color="#3A2A1E", skin="#C99A74")
VIEW0 = {**_VIEW, **C.casual("#7FA6A0", "#3B4650")}                      # the viewer who finds Wrexham on television
VIEW1 = {**_VIEW, **C.casual(WXR, "#3B4650", collar=WHITE, crest=(C.LOGOS / "wrexham.png") if (C.LOGOS / "wrexham.png").exists() else None)}      # … and buys the shirt
YOU = dict(hair="quiff", hair_color="#5A4632", glasses=True, **C.executive("camel", tie=INK, pocket=WHITE, pin=MUSTARD))         # "imagine you own a club"
WXD = dict(hair="side", hair_color="#8A6A3A", **C.executive("charcoal", tie=WXR, pocket=WHITE, pin=WXR))                          # Wrexham's office
PHONEX = dict(hair="bun", hair_color="#22282C", skin="#B98A62", **C.executive("ink", tie=None, pocket=MUSTARD, pin=MUSTARD))      # "imagine you sell mobile phones"
ADIX = dict(hair="bald", hair_color="#22282C", beard=True, skin="#8A5A3A", **C.executive("black", tie=None, pocket=WHITE))        # Adidas
SCOUT = dict(hair="side", hair_color="#8E8A82", mustache=True, **C.casual("#8A7A52", "#3B4650", collar=WHITE))
SCOUT2 = dict(hair="bun", hair_color="#5A4632", glasses=True, **C.casual("#5F7F8E", "#3B4650", collar=WHITE))
COACH2 = dict(hair="bald", hair_color="#8A7A66", mustache=True, skin="#C99A74", **C.casual("#39516B", "#22282C", collar=WHITE))
ACCT = dict(hair="bun", hair_color="#8E8A82", glasses=True, **C.executive("grey", tie=None, pocket=INK2))
GRAN = dict(hair="side", hair_color="#D9D3C4", mustache=True, glasses=True, **C.casual("#7A8B6E", "#4A4A52", scarf=WXR))
SHOPK = dict(hair="bun", hair_color="#8A4B2A", **C.casual("#D9894A", "#3B4650", collar=WHITE))
CLIENT = dict(hair="bald", hair_color="#22282C", skin="#8A5A3A", glasses=True, **C.executive("navy", tie=MUSTARD, pocket=WHITE))
CLIENT2 = dict(hair="long", hair_color="#22282C", skin="#DDB592", **C.executive("grey", tie=None, pocket=BRICK))
RMEX = REX
KIDB = dict(hair="curly", hair_color="#22282C", skin="#C99A74")


def circ(x, y, r, fill, sw=5):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}"' + (f' {p.S} stroke-width="{sw}"/>' if sw else "/>")


# ---------------------------------------------------------------- sets
def den(sh, night=False, wall="#CBDAD3", win=(150, 130)):
    """A front room somewhere a long way from Wales: a plain wall, one window, a rug."""
    PL.base(sh, wall, "#C7A37A", 820, "wall")
    x, y = win
    sh.add(rect(x, y, 380, 330, WHITE, 5, 6) + rect(x + 18, y + 18, 344, 294, NIGHT if night else "#DCEBEE", 4)
           + (circ(x + 280, y + 90, 30, "#F6E7B0", 0) if night else "") + rect(x + 18, y + 230, 344, 82, "#2C4358" if night else "#9CBF9A", 0)
           + "".join(path(f"M{x + 50 + k * 110} {y + 250} V{y + 200} L{x + 90 + k * 110} {y + 168} L{x + 130 + k * 110} {y + 200} V{y + 250} Z", "#41586B" if night else "#E3C9A4", 4) for k in range(3))
           + rect(x + 182, y + 18, 16, 294, WHITE, 3) + f'<ellipse cx="960" cy="985" rx="900" ry="78" fill="#B9846A" opacity=".45"/>')


def sofa(x, y=1090, w=640, col="#5B8A90"):
    return PL.sofa(x, y, w, col)


def hills(sh, ground_=True, sheep=True):
    """Green Welsh hills and a little football ground."""
    sh.surface = "sky"
    sh.add(rect(0, 0, 1920, 1080, "#D3E4E4", 0) + path("M-20 640 Q260 430 560 600 Q860 380 1200 580 Q1500 430 1940 620 V1080 H-20 Z", "#A9C6A4", 5)
           + path("M-20 780 Q420 640 900 760 Q1400 650 1940 790 V1080 H-20 Z", "#8DB183", 5))
    if sheep:
        sh.add("".join(g(f'<ellipse rx="26" ry="17" fill="{WHITE}" {p.S} stroke-width="4"/>' + circ(26, -8, 9, BLACK, 0) + line(-10, 16, -10, 28, INK, 4) + line(10, 16, 10, 28, INK, 4), x, y, s_) for x, y, s_ in ((260, 690, .8), (370, 720, 1), (1560, 700, .8), (1690, 740, 1))))
    return ""


def small_stand(s=1.0, col=WXR, name="", lights=True, lit=False):
    """A modest ground: one low stand, a roof, two pylons (origin = the grass)."""
    o = ""
    if lights:
        for x in (-470, 470):
            o += line(x, 0, x, -430, INK, 9) + rect(x - 56, -480, 112, 58, "#F6E7B0" if lit else "#D6D9CC", 5, 6)
            if lit:
                o += f'<path d="M{x - 56} -422 L{x - 200} 0 H{x + 200} L{x + 56} -422 Z" fill="#F6E7B0" opacity=".22"/>'
    o += rect(-400, -190, 800, 190, CREAM, 5) + "".join(circ(-376 + k * 34 + (r_ % 2) * 16, -152 + r_ * 42, 10, (col, WHITE, "#5A6B78", "#E9A99A")[(k * 3 + r_) % 4], 0) for r_ in range(4) for k in range(23))
    o += path("M-440 -250 L440 -250 L412 -186 H-412 Z", col, 6) + (T(name, 0, -206, 40, WHITE) if name else "")
    return g(o, s=s)


def andes(sh):
    """A training pitch under the Andes."""
    sh.surface = "sky"
    sh.add(rect(0, 0, 1920, 1080, "#CFE3E8", 0) + circ(1640, 170, 74, "#F2C765", 0)
           + path("M-20 640 L240 330 L420 520 L700 210 L980 540 L1240 320 L1500 560 L1760 380 L1940 560 V760 H-20 Z", "#9DB3B9", 5)
           + path("M590 332 L700 210 L806 334 L750 318 L704 352 L650 314 Z", WHITE, 4) + path("M1168 378 L1240 320 L1306 380 L1262 366 L1226 386 Z", WHITE, 4)
           + path("M-20 700 Q480 620 960 690 T1940 680 V1080 H-20 Z", "#8DB183", 5) + path("M200 1000 L470 800 H1450 L1720 1000", stroke=WHITE, sw=8) + path("M960 800 V1000", stroke=WHITE, sw=6))


def evening(sh, col="#2B3E55"):
    """Night sky over a dark town line."""
    sh.surface = "night"
    sh.add(rect(0, 0, 1920, 1080, NIGHT, 0) + "".join(circ((k * 397) % 1900 + 10, (k * 211) % 420 + 20, 3 + k % 2, "#F6E7B0", 0) for k in range(34)) + rect(0, 860, 1920, 220, col, 0))


def shopset(sh, name=None, wall="#EFE3CB"):
    """Inside a club shop: a rail, a shelf, a plain floor."""
    PL.base(sh, wall, "#C9B994", 820, "wall")
    sh.add(rect(1180, 190, 560, 14, INK, 0, 7) + line(1200, 190, 1200, 120, INK, 7) + line(1720, 190, 1720, 120, INK, 7))


# ---------------------------------------------------------------- the stall: what a club sells
GOODS = ("ball", "ticket", "tv", "shirt", "player")


def goods(k, s=1.0):
    return g({"ball": lambda: g(p.football(74), 0, -74), "ticket": lambda: g(ticket("", 190, 100, MUSTARD, T("SEAT 7", -20, 12, 30)), 0, -58, 1, -6),
              "tv": lambda: g(tv(190, 120, pitch_tv(190, 120)), 0, -100), "shirt": lambda: g(shirt(WXR, T("9", 0, 40, 70, WHITE), 1.0), 0, -104),
              "player": lambda: g(boots_(1.15), 0, 0)}[GOODS[k] if isinstance(k, int) else k](), s=s)


def boots_(s=1.0, col=BLACK):
    """A pair of football boots."""
    b = path("M-70 -60 Q-66 -84 -40 -80 L-22 -50 Q20 -46 62 -30 Q84 -20 78 0 H-70 Z", col) + path("M-70 -8 H78", stroke=WHITE, sw=5) + "".join(rect(x, 0, 12, 12, INK, 0, 3) for x in (-60, -36, 30, 56)) + path("M-20 -46 l14 -14 M0 -42 l12 -14", stroke=WHITE, sw=5)
    return g(g(b, 24, -34, .94) + g(b, -22, -12), s=s)


def stall(sh, w=1500, col=WXR, name=""):
    """A market stall: striped awning and a long counter. Goods stand at y = 760."""
    x0 = 960 - w / 2
    sh.add("".join(rect(x, 250, 22, 530, DARKWOOD, 5) for x in (x0 + 20, x0 + w - 42)))
    n = 10
    sh.add("".join(path(f"M{x0 - 30 + k * (w + 60) / n:.0f} 190 H{x0 - 30 + (k + 1) * (w + 60) / n:.0f} V290 Q{x0 - 30 + (k + .5) * (w + 60) / n:.0f} 340 {x0 - 30 + k * (w + 60) / n:.0f} 290 Z", col if k % 2 == 0 else WHITE, 5) for k in range(n)))
    sh.add(rect(x0 - 10, 760, w + 20, 40, DARKWOOD, 5, 6) + rect(x0 + 20, 800, w - 40, 290, "#B98B5A", 5) + "".join(line(x0 + 20 + k * (w - 40) / 6, 804, x0 + 20 + k * (w - 40) / 6, 1080, INK, 4, .35) for k in range(1, 6)))
    if name:
        sh.add(g(sign(name, None, 92, CREAM, INK, 46), 960, 900))


def dome(s=1.0):
    """A serving dome standing on (0, 0)."""
    return g(path("M-120 0 A120 150 0 0 1 120 0 Z", STEEL) + circ(0, -160, 14, STEEL2) + rect(-134, -10, 268, 16, STEEL2, 5, 8) + path("M-70 -60 Q-56 -110 -16 -126", stroke=WHITE, sw=8, op=.8), s=s)


# ---------------------------------------------------------------- props (origin = bottom centre unless noted)
def popcorn(s=1.0):
    return g(path("M-46 -120 H46 L34 0 H-34 Z", WHITE) + "".join(path(f"M{-46 + k * 31} -120 h15 l{-3 + k} 120 h-11 Z", RED, 0) for k in range(3)) + path("M-46 -120 H46 L34 0 H-34 Z", "none") + "".join(circ(x, y, 17, "#FBE9B0", 4) for x, y in ((-32, -128), (0, -138), (32, -128), (-14, -152), (18, -154))), s=s)


def till(s=1.0, open_=0):
    """A shop till; open_ = how far the drawer is out."""
    return g(path("M-150 -130 L-110 -270 H110 L150 -130 Z", "#5E8F93") + rect(-90, -330, 180, 72, "#DCE8D8", 5, 8) + "".join(circ(-76 + k * 50, -222 + r_ * 42, 14, CREAM, 4) for r_ in range(2) for k in range(4))
             + rect(-170, -130, 340, 130, INK2, 6, 10) + rect(-150 - 0, -96 + 0, 300, 74, CREAM, 5, 6) + rect(-30, -66, 60, 14, BRASS, 4, 6), s=s)


def drawer(s=1.0):
    return g(rect(-150, -40, 300, 84, CREAM, 5, 6) + "".join(rect(-134 + k * 92, -66, 78, 34, EURO, 4, 4) for k in range(3)) + rect(-30, -4, 60, 14, BRASS, 4, 6), s=s)


def tyre(s=1.0):
    return g(circ(0, 0, 120, BLACK, 6) + "".join(f'<rect x="-9" y="-122" width="18" height="20" rx="3" fill="#4B565C" transform="rotate({k * 20})"/>' for k in range(18)) + circ(0, 0, 70, STEEL) + circ(0, 0, 22, STEEL2) + "".join(f'<circle cx="{44 * math.cos(k * 1.2566):.0f}" cy="{44 * math.sin(k * 1.2566):.0f}" r="8" fill="{INK}"/>' for k in range(5)), s=s)


def airliner(s=1.0, badge_="", tail=WXR):
    """An airliner flying to the right (origin = centre)."""
    return g(path("M-330 -18 L-392 -130 H-330 L-256 -40 Z", tail) + path("M-340 -18 Q-300 -56 -200 -56 H210 Q330 -50 350 0 Q330 40 230 44 H-240 Q-320 40 -340 -18 Z", WHITE, 6)
             + path("M240 -50 Q306 -44 328 -10 H262 Z", GLASS, 4) + "".join(circ(-180 + k * 44, -18, 10, GLASS, 3) for k in range(9)) + path("M-40 18 L-150 150 H-84 L96 18 Z", STEEL) + path("M-280 2 L-340 50 H-300 L-220 2 Z", STEEL, 4) + (logo(badge_, 20, 20, 0) if False else ""), s=s)


def bankcard(s=1.0, col=INK2, badge_=""):
    return g(rect(-190, -118, 380, 236, col, 6, 24) + rect(-150, -30, 66, 50, GOLD, 4, 8) + "".join(rect(-150 + k * 78, 46, 62, 14, CREAM, 0, 7, .8) for k in range(4)) + (circ(120, -54, 46, WHITE) + logo(badge_, 120, -54, 64) if badge_ else ""), s=s)


def van(s=1.0, col="#E8E1CF", inner=""):
    return g(rect(-240, -210, 300, 170, col, 6, 10) + path("M60 -176 H138 L196 -106 V-40 H60 Z", "#5E8F93") + path("M76 -160 H130 L172 -108 H76 Z", GLASS, 4) + "".join(circ(x, -36, 36, BLACK) + circ(x, -36, 14, STEEL, 0) for x in (-160, 120)) + g(inner, -90, -126), s=s)


def parcel(s=1.0, col="#CFA36B"):
    return g(rect(-70, -100, 140, 100, col, 5, 4) + rect(-12, -100, 24, 100, "#E8D3A8", 0) + rect(-70, -100, 140, 100, "none", 5, 4), s=s)


def gamepad(s=1.0, col=INK2):
    return g(path("M-150 -60 Q-210 -50 -220 50 Q-222 110 -176 104 Q-140 96 -110 40 H110 Q140 96 176 104 Q222 110 220 50 Q210 -50 150 -60 Z", col, 6) + rect(-142, -12, 64, 18, CREAM, 4, 4) + rect(-119, -35, 18, 64, CREAM, 4, 4)
             + "".join(circ(x, y, 13, c_, 4) for x, y, c_ in ((110, -30, MUSTARD), (138, -4, RED), (82, -4, SKY), (110, 22, MONEY))) + circ(-46, 28, 22, STEEL2) + circ(46, 28, 22, STEEL2), s=s)


def socket(s=1.0):
    return g(rect(-190, -190, 380, 380, WHITE, 7, 34) + rect(-24, -110, 48, 84, BLACK, 4, 8) + rect(-116, 14, 80, 40, BLACK, 4, 8) + rect(36, 14, 80, 40, BLACK, 4, 8) + circ(-160, 0, 9, STEEL2, 3) + circ(160, 0, 9, STEEL2, 3), s=s)


def plug(s=1.0, col=INK2):
    """A three-pin plug seen from the side, pins pointing right (origin = its front face)."""
    return g(rect(-150, -78, 150, 156, col, 6, 24) + rect(0, -58, 62, 20, GOLD, 4, 3) + rect(0, 32, 46, 18, GOLD, 4, 3) + rect(-186, -22, 40, 44, col, 5, 10), s=s)


def switchplate(on=False, s=1.0):
    return g(rect(-100, -150, 200, 300, WHITE, 6, 20) + rect(-46, -84, 92, 168, CREAM, 5, 12) + rect(-46, -84 if on else 0, 92, 84, MUSTARD if on else STEEL2, 5, 12), s=s)


def lightbulb(on=True, s=1.0):
    """A hanging bulb (origin = centre of the glass)."""
    return g((circ(0, 0, 96, "#F6E7B0", 0).replace("/>", ' opacity=".55"/>') if on else "") + circ(0, 0, 58, MUSTARD if on else "#D6DAD6") + rect(-24, -88, 48, 36, STEEL2, 5, 6) + path("M-18 10 L-8 -14 L8 -14 L18 10", stroke=INK, sw=4), s=s)


def iceberg(s=1.0):
    return (path("M-150 0 L-96 -120 L-20 -176 L70 -110 L140 0 Z", WHITE, 6), path("M-150 0 H140 L330 120 L260 360 L40 450 L-220 400 L-340 170 Z", "#CFE3EA", 6) + path("M-150 0 L-60 190 L-340 170 M-60 190 L-220 400 M-60 190 L140 0 M-60 190 L180 210 L330 120 M180 210 L40 450 M180 210 L260 360", stroke=INK2, sw=4, op=.45))


def ball_ramp():
    return ""


def layer(w, h, col, txt="", ink=INK, size=40):
    return rect(-w / 2, -h, w, h, col, 6, 16) + path(f"M{-w / 2 + 4} {-h + 24} " + " ".join(f"q{w / 16 - .5:.1f} 26 {w / 8 - 1:.1f} 0" for _ in range(8)), stroke=WHITE, sw=14) + (T(txt, 0, -h / 2 + 30, size, ink) if txt else "")


def fixtures(n=25, cols=5, size=92, gap=14, draw=None):
    return [(-(cols - 1) * (size + gap) / 2 + (k % cols) * (size + gap), (k // cols) * (size + gap)) for k in range(n)]


def velvet(x0, x1, y=1000, h=230, col=RED):
    """Two brass posts and a velvet rope."""
    return "".join(rect(x - 9, y - h, 18, h, BRASS, 5, 4) + circ(x, y - h - 12, 17, GOLD) + f'<ellipse cx="{x}" cy="{y}" rx="46" ry="12" fill="{BRASS}" {p.S} stroke-width="5"/>' for x in (x0, x1)) + path(f"M{x0} {y - h + 14} Q{(x0 + x1) / 2} {y - h + 130} {x1} {y - h + 14}", stroke=INK, sw=24) + path(f"M{x0} {y - h + 14} Q{(x0 + x1) / 2} {y - h + 130} {x1} {y - h + 14}", stroke=col, sw=15)


def clapper(s=1.0, txt="DOCUMENTARY"):
    return g(rect(-170, -90, 340, 220, BLACK, 6, 8) + T(txt, 0, 30, 38, WHITE) + line(-140, 62, 140, 62, WHITE, 4) + line(-140, 96, 60, 96, WHITE, 4)
             + f'<g transform="rotate(-9 -170 -96)">' + rect(-170, -140, 340, 46, WHITE, 6, 4) + "".join(path(f"M{-150 + k * 76} -138 h34 l-20 42 h-34 Z", BLACK, 0) for k in range(4)) + "</g>", s=s)


def ticketbooth(x=1240, name="TICKETS", col=INK2, shut=False):
    """A ticket window in a wall; (x, 560) is the middle of the glass."""
    o = rect(x - 300, 190, 600, 640, col, 6, 12) + rect(x - 300, 190, 600, 120, CREAM, 6, 12) + T(name, x, 272, 62) + rect(x - 220, 360, 440, 320, GLASS if not shut else "#AEB9BC", 6, 6)
    if shut:
        o += "".join(line(x - 218, 360 + k * 32, x + 218, 360 + k * 32, INK, 3, .5) for k in range(1, 10))
    return o + rect(x - 250, 680, 500, 34, DARKWOOD, 5, 6)


def suitcase(s=1.0, col="#B5683F"):
    return g(path("M-34 -170 V-200 H34 V-170", stroke=INK, sw=12) + rect(-110, -172, 220, 150, col, 6, 16) + line(-60, -170, -60, -24, INK, 5, .5) + line(60, -170, 60, -24, INK, 5, .5) + circ(-74, -12, 11, BLACK) + circ(74, -12, 11, BLACK), s=s)


def backpack(s=1.0, col=BHA):
    return g(rect(-60, -140, 120, 140, col, 5, 30) + rect(-42, -62, 84, 54, WHITE, 4, 10) + path("M-18 -140 Q0 -170 18 -140", sw=8), s=s)


def notebook(s=1.0):
    return g(rect(-70, -96, 140, 192, CREAM, 5, 8) + "".join(circ(-70, -76 + k * 38, 6, INK, 0) for k in range(5)) + "".join(line(-44, -60 + k * 34, 46 - 20 * (k % 2), -60 + k * 34, INK2, 5, .5) for k in range(5)), s=s)


def tripod(s=1.0):
    """A turnstile's three arms (origin = the hub), to spin."""
    return g("".join(f'<g transform="rotate({k * 120})">' + rect(0, -9, 130, 18, STEEL, 5, 9) + "</g>" for k in range(3)) + circ(0, 0, 24, INK2), s=s)


def seats_row(n, dx, col=BLAU, s=1.0):
    return "".join(g(fold(col, s), (k - (n - 1) / 2) * dx) for k in range(n))


def banner(txt, w=900, h=120, col=WXR, ink=WHITE, size=None):
    return rect(-w / 2, -h / 2, w, h, col, 5, 8) + T(txt, 0, 20, size or min(64, (w - 60) / (.68 * len(txt))), ink)


def sky_scene(sh, horizon=860, ground="#BDB08E"):
    bg(sh, "sky", horizon=horizon, ground=ground)


def wardrobe(k):
    """Five passers-by, each a different sort of person."""
    return (dict(hair="long", hair_color="#5A4632"), dict(hair="short", hair_color="#22282C", skin="#8A5A3A"), dict(hair="bun", hair_color="#B9B4A8", glasses=True), dict(hair="curly", hair_color="#22282C", skin="#C99A74"), dict(hair="bald", hair_color="#8A7A66", beard=True))[k % 5]


def fan_in(k, top, **kw):
    return {**wardrobe(k), **C.casual(top, ("#3B4650", "#4A5A6A", "#22385E")[k % 3], **kw)}


def busts(x0, y, n, dx, s=1.0, cols=(WXR, "#5A6B78", WHITE, INK2), seed=1):
    """A row of onlookers seen from the chest up."""
    r = random.Random(seed)
    return "".join(person_bg(x0 + k * dx, y, s, cols[(k * 7 + seed) % len(cols)], (None, "#B98A62", "#8A5A3A", "#DDB592")[r.randint(0, 3)], ("#22282C", "#5A4632", "#8A6A3A", "#B9B4A8")[r.randint(0, 3)]) for k in range(n))


def person_back(x, y, s, shirt=INK2, hair="#5A4632", skin="#FBF5E6"):
    """Someone seen from behind, waist up."""
    return g(path("M-74 0 Q-78 -130 -30 -142 H30 Q78 -130 74 0 Z", shirt) + rect(-16, -166, 32, 30, skin, 4) + circ(0, -214, 58, hair), x, y, s)


def topn(c, sh, names, x0, y0, cols, dx, dy, h=90, t=None, gap=.03):
    return grid(c, sh, names, x0, y0, cols, dx, dy, t, gap, draw=lambda n: disc(n, h))


TOP20 = ("realmadrid", "barcelona", "bayern", "psg", "liverpool", "mancity", "arsenal", "manutd", "spurs", "chelsea", "inter", "dortmund", "atletico", "astonvilla", "milan", "juventus", "newcastle", "stuttgart", "benfica", "westham")


def bust(c, sh, look, x, hip_y, s, t0, t1, seed=1, face=0, pose="rest", mouth="smile", **kw):
    """A character cut off at the waist (behind a card's edge, a counter)."""
    a = char(c, sh, x, hip_y + 178 * s, s, look, face, pose, mouth, t0, t1, seed, **kw)
    for q in ("legL", "legR"):
        c.tw(f'tl.set("{a.sel(q)}",{{opacity:0}},0);')
    return a


def seated(c, sh, look, x, hip_y, s, t0, t1, floor, seed=1, face=0, pose="rest", mouth="smile", cushion=None, **kw):
    """A character sitting, seen from the front: knees over the seat's edge, feet on the floor."""
    a = bust(c, sh, look, x, hip_y, s, t0, t1, seed, face, pose, mouth, **kw)
    col, k = look.get("legwear_color", INK), s
    o = (rect(x - 92 * k, hip_y - 2 * k, 184 * k, 46 * k, cushion, 5, 14 * k) if cushion else "")
    for sd in (-1, 1):
        lx = x + sd * 30 * k
        o += rect(lx - 19 * k, hip_y + 10 * k, 38 * k, max(30, floor - hip_y - 12 * k), col, 4, 14 * k) + rect(lx - 24 * k, hip_y - 12 * k, 48 * k, 62 * k, col, 5, 22 * k)
        o += path(f"M{lx - 22 * k:.0f} {floor} Q{lx - 24 * k:.0f} {floor - 28 * k:.0f} {lx:.0f} {floor - 28 * k:.0f} Q{lx + 24 * k:.0f} {floor - 28 * k:.0f} {lx + 22 * k:.0f} {floor} Z", "#22282C", 4)
    sh.add(o)
    return a


def minitv(w=110, inner=None):
    """A flat television small enough for a map (origin = the middle of the screen)."""
    h = w * .6
    return rect(-w * .05, h * .5, w * .1, h * .16, INK, 0) + rect(-w * .2, h * .62, w * .4, h * .09, INK, 0, 4) + rect(-w / 2, -h / 2, w, h, BLACK, 4, 6) + (inner or (rect(-w * .44, -h * .42, w * .88, h * .84, "#7FB07A", 0, 2) + line(0, -h * .42, 0, h * .42, WHITE, 3) + circ(0, 0, h * .17, "none", 3).replace(INK, WHITE)))
