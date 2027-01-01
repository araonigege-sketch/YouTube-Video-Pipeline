"""Part 8: two thousand VIP seat licences, and the sums behind them."""
from stadia import *


# "Working with Legends Global, an American company that specialises in premium experiences,"
def legends(c, sh, t0, t1):
    g_ = world_map(c, sh, {"Spain": "#E3B8A8", "United States of America": "#8FB3D9"}, [("new_york", "barcelona")], box=((-120, 58), (30, 16)), rotate=0)
    x, y = g_["points"]["barcelona"]
    c.item(sh, badge("barcelona", 130), x, y, 1, None)
    X0, Y0 = g_["points"]["new_york"]
    c.item(sh, name_card("LEGENDS GLOBAL", 420), X0 - 190, Y0 - 190, 1, W(c, "Legends", t0) - .15, "drop", rot=-3)
    route(c, sh, g_, "new_york-barcelona", t0 + .9, 1.3)
    c.item(sh, dinner(0, 0, 1.3), 860, 700, 1, W(c, "premium", t0) - .2, "pop")


def name_card(txt, w=420, h=130):
    """A name on a card held by a paper clip."""
    return rect(-w / 2 + 8, -h / 2 + 10, w, h, INK, 0, 10, .14) + rect(-w / 2, -h / 2, w, h, WHITE, 6, 8) + T(txt, 0, 20, min(52, (w - 60) / (.64 * len(txt)))) + path(f"M{-w / 2 + 56} {-h / 2 + 46} v-58 q0 -18 16 -18 q16 0 16 18 v48 q0 10 -9 10 q-9 0 -9 -10 v-36", stroke=STEEL2, sw=8)


# "Barcelona launched 2,000 VIP seat licences."
def licence(c, sh, t0, t1):
    bg(sh, "desk")
    c.item(sh, lic_card(), 960, 540, 1.5, None, rot=-2)
    stroke(c, sh, t0 + 1.5, "M620 806 Q650 750 680 798 T744 790 T808 798 T872 782 L930 794", .9, INK, 7, 600)


def lic_card(name=""):
    return rect(-340, -210, 690, 440, INK, 0, 20, .15) + rect(-350, -220, 700, 440, CREAM, 6, 20) + rect(-350, -220, 700, 84, BLAU, 6, 20) + T("VIP SEAT LICENCE", 0, -164, 42, WHITE) + logo("barcelona", -210, 20, 200) + g(vseat(GRANA, .95), 150, 140)


# "Each one gives the holder exclusive rights to a particular seat for either 15 or 30 years."
def your_seat(c, sh, t0, t1):
    bg(sh, "wall")
    tp, t15 = W(c, "particular", t0), W(c, "15 or 30", t0)
    for k, x in enumerate((800, 1160, 1520)):
        c.item(sh, vseat(GRANA, 1.25), x, 900, 1, None)
    a = char(c, sh, 360, 1000, 1.4, VIP, 1, "point", "smile", t0, t1, 3)
    c.item(sh, rect(-62, -24, 124, 48, GOLD, 5, 8) + "".join(rect(-40, y, w, 6, INK, 0, 3) for y, w in ((-8, 80), (6, 54))), 1160, 728, 1, tp, "pop")
    pen(c, sh, t15 - .15, "15 or 30 years", 1160, 330, 160, INK, sfx="scribble")


# "Under pricing published by Barcelona earlier in 2026, the licence itself could cost between €20,000 and €80,000," / "depending on the seat and the length of the contract."
# "On top of that, annual fees ranged from €6,000 to €12,000."
def _slider(c, sh, lab, head, a, b, ta, tb, col, t0):
    printed(c, sh, t0 + .15, lab, 340, 270, 50, "tag")
    sh.add(rect(800, 524, 840, 32, CREAM, 6, 16))
    c.item(sh, head, 340, 540, 1, None)
    c.item(sh, rect(0, -16, 840, 32, col, 6, 16), 800, 540, 1, tb - .2, "fade")
    for x, q, t in ((800, a, ta), (1640, b, tb)):
        c.item(sh, f'<circle r="36" fill="{col}" {p.S}/>', x, 540, 1, t - .15, "pop")
        printed(c, sh, t - .1, q, x, 420, 58, "card")


def pricing(c, sh, t0, t1):
    bg(sh, "wall")
    _slider(c, sh, "LICENCE", g(lic_card(), 0, 0, .62), "€20,000", "€80,000", W(c, "€20,000", t0), W(c, "€80,000", t0), MONEY, t0)


def depending(c, sh, t0, t1):
    bg(sh, "wall")
    tl = W(c, "length", t0)
    c.item(sh, g(iso(grass(760, 380)), 0, 0), 620, 380, 1, None)
    for k, (x, y) in enumerate(((330, 640), (560, 640), (790, 640))):
        c.item(sh, vseat(GRANA, .62), x, y, 1, None if k == 0 else t0 + k * .15, "pop")
    for k in range(2):
        w = (270, 540)[k]
        c.item(sh, rect(0, -46, w, 92, (MUSTARD, INK2)[k], 6, 12) + T(("15 YEARS", "30 YEARS")[k], w / 2, 16, 44, (INK, WHITE)[k]), 1180, 430 + k * 150, 1, tl - .2 + k * .2, "pop")


def annual(c, sh, t0, t1):
    bg(sh, "wall")
    _slider(c, sh, "ANNUAL FEE", g(receipt(1.1, 5), 0, -150), "€6,000", "€12,000", W(c, "€6,000", t0), W(c, "€12,000", t0), BRICK, t0)


# "So a 15-year licence near the middle of those ranges might cost €40,000 upfront, plus €8,000 a year." / "That’s €160,000 over the life of the contract."
K_ = 3.6          # pixels per thousand euros


def sum15(c, sh, t0, t1):
    bg(sh)
    t4, t8, t16 = W(c, "€40,000", t0), W(c, "€8,000", t0), W(c, "€160,000", t0)
    sh.add(rect(260, 860, 1400, 14, INK, 0, 7))
    printed(c, sh, t0 + .1, "15 YEARS", 360, 150, 52, "pill")
    sh.add(f'<path d="M330 860 v-200 h180 v200 {" ".join(f"M{564 + k * 68} 860 v-40 h52 v40" for k in range(15))}" fill="none" stroke="{INK}" stroke-width="5" stroke-dasharray="11 10" opacity=".55"/>')
    solid(c, sh, 420, 860, 180, 40 * 5, MONEY, t4 - .3)
    printed(c, sh, t4 - .1, "€40,000", 420, 590, 48, "card")
    for k in range(15):
        solid(c, sh, 590 + k * 68, 860, 52, 8 * 5, BRICK, t8 - .2 + k * .07)
    printed(c, sh, t8 - .1, "€8,000 A YEAR", 1070, 740, 48, "card")
    pen(c, sh, t16 - .15, "€160,000", 1070, 390, 180, INK, sfx="scribble")


# "A 30-year licence at the top of both ranges would come to well over €400,000."
def sum30(c, sh, t0, t1):
    bg(sh)
    tw = W(c, "well over", t0)
    sh.add(rect(160, 860, 1600, 14, INK, 0, 7))
    printed(c, sh, t0 + .1, "30 YEARS", 360, 150, 52, "pill")
    solid(c, sh, 270, 860, 170, 80 * 5, MONEY, None)
    for k in range(30):
        solid(c, sh, 392 + k * 46, 860, 36, 12 * 5, BRICK, t0 + .3 + k * .06)
    printed(c, sh, tw - .1, "WELL OVER €400,000", 1080, 560, 66, "red")


# "Barcelona expects the 2,000 licences to generate around €700 million over the course of the contracts."
def forecast(c, sh, t0, t1):
    bg(sh, "sky", horizon=860)
    t7 = W(c, "€700", t0)
    c.item(sh, campnou(.78, works=False, roof=True), 620, 900, 1, None)
    for k in range(6):
        c.item(sh, g(lic_card(), 0, 0, .44), 1400 + k * 9, 760 - k * 16, 1, t0 + .3 + k * .12, "drop")
    printed(c, sh, t7 - .1, "€700 MILLION", 1420, 380, 72, "card")


# "If that forecast is realised, it works out to an average of €350,000 per seat."
def per_seat(c, sh, t0, t1):
    bg(sh, "wall")
    t3 = W(c, "€350,000", t0)
    c.item(sh, vseat(GRANA, 2.3), 560, 940, 1, None)
    c.item(sh, price_tag("", 1.0, MUSTARD, 860).replace("-60", "-120").replace(" 60", " 120"), 1300, 640, 1, t3 - .4, "fade") if False else None
    pen(c, sh, t3 - .15, "€350,000", 1320, 480, 200, INK, sfx="scribble")
    printed(c, sh, W(c, "per seat", t0) - .1, "PER SEAT", 1320, 660, 54, "tag")


# "The holder doesn’t own the seat, of course."
def not_own(c, sh, t0, t1):
    bg(sh, "wall")
    c.item(sh, vseat(GRANA, 1.5) + "".join(f'<circle cx="{x}" cy="-8" r="11" fill="{STEEL2}" {p.S}/>' for x in (-30, 30)), 1080, 920, 1, None)
    a = char(c, sh, 720, 1000, 1.45, VIP, 1, "rest", "flat", t0, t1, 3)
    a.pose(t0 + .2, "present").pose(t0 + 1.2, "shrug")


# "But the arrangements provide some flexibility, including the ability to resell the licence" / "or make the seat available for resale."
def resell(c, sh, t0, t1):
    bg(sh, "wall")
    ts = W(c, "resell", t0)
    a = char(c, sh, 440, 1000, 1.4, VIP, 1, "present", "smile", t0, t1, 3)
    b = char(c, sh, 1460, 1000, 1.4, VIPK, -1, "rest", "smile", t0, t1, 4)
    hx, hy = hand_xy(440, 1000, 1.4, "present")
    i = c.item(sh, g(lic_card(), 0, 0, .42), hx + 60, hy - 60, 1, None)
    slide(c, i, ts - .1, 1.0, 0, 0, 400, 0)
    b.pose(ts + .6, "present")


def resale(c, sh, t0, t1):
    bg(sh, "desk")
    c.item(sh, rect(-230, -430, 460, 860, BLACK, 6, 54) + rect(-200, -380, 400, 760, CREAM, 0, 24) + logo("barcelona", 0, -290, 110) + g(vseat(GRANA, 1.15), 0, 110), 960, 540, 1, None, rot=3)
    c.item(sh, sign("RESALE", 300, 96, MONEY, WHITE, 52), 952, 790, 1, t0 + .4, "pop", rot=3)
