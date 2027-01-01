"""Part 12: the myth that a signing pays for himself in shirts."""
from clubs import *


# "Of course, there’s another way to make money from all those people. Sell them something."
def another(c, sh, t0, t1):
    shopset(sh, "CLUB SHOP")
    ts = W(c, "Sell them", t0)
    sh.add("".join(g(shirt((WXR, WHITE, INK2)[k], "", .8), 1290 + k * 165, 285) for k in range(3)))
    sh.add(rect(900, 760, 900, 30, DARKWOOD, 6, 6) + rect(930, 790, 840, 300, "#B98B5A", 6))
    a = char(c, sh, 1560, 900, 1.15, SHOPK, -1, "rest", "smile", t0, t1, 2)
    sh.add(rect(1420, 760, 380, 30, DARKWOOD, 6, 6) + rect(1420, 790, 350, 300, "#B98B5A", 6, 0))
    c.item(sh, till(1.0), 1120, 760, 1, None)
    b = char(c, sh, 250, 1010, 1.25, VIEW0, 1, "rest", "smile", t0, t1, 3)
    b.walk(t0, t0 + 3.2, 640)
    a.nod(t0 + 1.9)
    a.pose(t0 + 2.3, "wave")
    a.pose(t0 + 3.4, "rest")
    i = c.item(sh, shirt(WXR, "", 1.0), 1330, 690, 1, ts - .1, "pop")
    b.pose(ts + .1, "present")
    a.feel(ts, "happy")


# "But first, one of football’s favourite myths."
def myth(c, sh, t0, t1):
    bg(sh, "desk")
    i = c.item(sh, rect(-330, -420, 660, 840, "#7A2A45", 8, 14) + rect(-330, -420, 60, 840, "#5E1F35", 6, 10) + rect(-210, -350, 480, 700, "none", 5, 8).replace(INK, GOLD) + T("FOOTBALL’S", 30, -210, 66, CREAM) + T("FAVOURITE", 30, -130, 66, CREAM) + T("MYTHS", 30, -20, 120, GOLD) + g(p.football(70), 30, 190), 960, 540, 1, None, rot=-3)
    c.item(sh, T("?", 0, 0, 260, INK), 1500, 620, 1, W(c, "myths", t0) - .1, "pop", rot=10)


# "Sign an expensive player, and he’ll pay for himself in shirt sales."
def signing(c, sh, t0, t1):
    PL.press_room(sh, ("arsenal",), 0) if False else bg(sh, "wall")
    sh.add(rect(480, 120, 960, 560, "#DCE3E3", 6, 6) + "".join(g(gshield(INK2, 60), 580 + (k % 7) * 128, 190 + (k // 7) * 130, .9) for k in range(28)))
    a = player(c, sh, "blu", 820, 1010, 1.3, 0, "holdup", "grin", 10, 1, t0, t1, 2)
    b = char(c, sh, 1230, 1010, 1.3, YOU, 0, "rest", "smile", t0, t1, 3)
    tp = W(c, "pay for", t0)
    hx, hy = hand_xy(820, 1010, 1.3, "holdup")
    c.item(sh, g(shirt("#4F7FB8", T("10", 0, 20, 70, WHITE), 1.0)), hx + 30, hy - 30, 1, t0 + .2, "pop")
    for k in range(3):
        for sd in (0, 1):
            c.item(sh, shirt("#4F7FB8", "", .9), (240, 1680)[sd], 940 - k * 110, 1, tp + k * .25 + sd * .1, "drop", .3)
    b.feel(tp, "happy")


# "Say an adult shirt costs £100 in the UK. £16.67 of that is VAT."
def _slices(c, sh, t=(None,) * 5, base=True):
    """The shirt on the left, cut into bands of cost."""
    c.item(sh, g(__import__("a10").bigshirt(.95, WXR)), 620, 560, 1, None)


def cost100(c, sh, t0, t1):
    bg(sh)
    _slices(c, sh)
    c.item(sh, price_tag("£100", 1.0, MUSTARD, 330), 1380, 420, 1.45, W(c, "£100", t0) - .2, "pop", rot=-5)
    c.item(sh, flag_gb(220, 146), 1340, 660, 1, W(c, "UK", t0) - .15, "pop")


def vat(c, sh, t0, t1):
    bg(sh)
    sh.add(f'<clipPath id="shv{sh.k if hasattr(sh, "k") else 1}"><path d="M-170 -400 Q0 -320 170 -400 L420 -290 L560 -40 L390 50 L330 -70 V430 H-330 V-70 L-390 50 L-560 -40 L-420 -290 Z"/></clipPath>')
    _slices(c, sh)
    i = c.item(sh, f'<g transform="translate(620 560) scale(.95)">' + rect(-330, 262, 660, 168, MUSTARD, 8) + T("VAT", 0, 372, 96) + "</g>", 0, 0, 1, t0 + .1, "fade")
    pen(c, sh, t0 + .1, "£16.67", 1400, 800, 190, INK, sfx="scribble")
    slide(c, i, W(c, "VAT", t0) - .1, .5, 0, 0, 0, 60)


# "The rest has to cover making it, shipping it, the retailer’s margin and the kit supplier’s profit."
def restcover(c, sh, t0, t1):
    bg(sh, "wall")
    sh.add(rect(120, 740, 1680, 34, DARKWOOD, 6, 8))
    it = (("MAKING", sewing(), 560, None), ("SHIPPING", g(van(.95, CREAM, T("KITS", 0, 0, 56))), 1340, "shipping"))
    for n, s_, x, w_ in it:
        t = None if w_ is None else W(c, w_, t0) - .2
        c.item(sh, s_, x, 740, 1, t, "drop")
        printed(c, sh, t0 + .1 if t is None else t + .15, n, x, 850, 46, "tag")


def sewing(s=1.0):
    return g(rect(-150, -40, 300, 40, INK2, 6, 6) + rect(70, -220, 70, 184, INK2, 6, 10) + rect(-140, -240, 280, 70, INK2, 6, 16) + rect(-130, -174, 24, 90, STEEL, 5) + line(-118, -84, -118, -46, INK, 7) + circ(150, -200, 30, MUSTARD) + path("M-240 -42 Q-170 -80 -100 -46 L-60 -42 V-30 H-240 Z", WXR, 5), s=s)


# "The club’s share depends on its particular agreement."
def depends(c, sh, t0, t1):
    bg(sh, "desk")
    c.item(sh, big_sheet(560, 740, 7, "AGREEMENT"), 800, 540, 1, None, rot=-2)
    c.item(sh, rect(-130, -50, 260, 100, CREAM, 6, 8) + T("?  %", 0, 26, 76), 800, 700, 1, t0 + .4, "pop")
    c.item(sh, g(rect(-10, -210, 20, 250, INK, 0, 8) + path("M-10 40 L0 84 L10 40 Z", GOLD, 4)), 1180, 560, 1, t0 + .15, "right", rot=30)


# "But let’s imagine it earns £10 from every extra shirt."
def tenner(c, sh, t0, t1):
    bg(sh, "wall")
    c.item(sh, shirt(WXR, "", 2.3), 560, 540, 1, None)
    arrow(c, sh, W(c, "earns", t0) - .2, 820, 540, 1030, 540, INK, 0, 14)
    c.item(sh, note(560, 260, circ(0, 0, 92, CREAM, 5) + T("£10", 0, 27, 76)), 1390, 540, 1, W(c, "£10", t0) - .25, "right", rot=-3)


# "To recover a £100 million transfer fee,"
def fee100(c, sh, t0, t1):
    bg(sh, "desk")
    cheque(c, sh, t0, "SELLING CLUB", "100,000,000", 960, 540, 1.1, "TRANSFER FEE", "", W(c, "£100", t0) - .15, None, words="One hundred million pounds")


# "it would need to sell ten million extra shirts."
def tenmillion(c, sh, t0, t1):
    bg(sh)
    r = random.Random(3)
    n = 0
    cols = (WXR, "#B8202B", "#D4484F")
    for r_ in range(7):
        for k in range(13 - r_ * 2 + (r_ > 4)):
            m = 13 - r_ * 2 + (r_ > 4)
            x = 960 + (k - (m - 1) / 2) * 128
            c.item(sh, shirt(cols[(k + r_) % 3], "", .82), x + r.uniform(-8, 8), 960 - r_ * 92, 1, None if r_ == 0 and k < 4 else t0 + .05 + n * .03, "drop", .3, rot=r.uniform(-9, 9))
            n += 1
    printed(c, sh, W(c, "ten million", t0) - .1, "10 MILLION", 1560, 240, 84, "card")


# "And that’s before paying his wages."
def wages(c, sh, t0, t1):
    bg(sh, "wall")
    a = player(c, sh, "blu", 620, 1010, 1.35, 1, "present", "smile", 10, 1, t0, t1, 2)
    b = char(c, sh, 1300, 1010, 1.35, YOU, -1, "facepalm", "frown", t0, t1, 3)
    c.item(sh, envelope(300, 190, "", CREAM) + T("WAGES", 0, 66, 52), 870, 720, 1, t0 + .2, "pop", rot=-5)
    b.shake_head(t0 + .8)


# "the retailer’s margin and the kit supplier’s profit."
def restcover2(c, sh, t0, t1):
    bg(sh, "wall")
    sh.add(rect(120, 740, 1680, 34, DARKWOOD, 6, 8))
    ts = W(c, "supplier", t0)
    c.item(sh, g(till(1.1)), 560, 740, 1, None)
    c.item(sh, g(parcel(1.7)), 1340, 740, 1, ts - .25, "drop")
    printed(c, sh, t0 + .1, "RETAILER", 560, 850, 50, "tag")
    printed(c, sh, ts - .05, "KIT SUPPLIER", 1340, 850, 50, "tag")
    for k in range(3):
        c.item(sh, coin(38), 820 + k * 30, 700 - k * 10, 1, t0 + .35 + k * .12, "drop", .25)
        c.item(sh, coin(38), 1620 + k * 30, 700 - k * 10, 1, ts + .3 + k * .12, "drop", .25)
