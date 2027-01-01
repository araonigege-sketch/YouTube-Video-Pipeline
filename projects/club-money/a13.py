"""Part 13: the kit deal is a guarantee, not a fee per shirt."""
import math

from clubs import *


# "For many of the biggest clubs, the real money is in the kit deal."
def kitdeal(c, sh, t0, t1):
    PL.dressing_room(sh, 6)
    c.item(sh, kitbag(1.3), 960, 1000, 1, None)
    for k in range(4):
        c.item(sh, bundle(4, 190), 870 + (k % 2) * 190, 752 - (k // 2) * 84, 1, W(c, "real money", t0) - .2 + k * .2, "up")
    sh.add(g(kitbag(1.3, True), 960, 1000))


def kitbag(s=1.0, front=False):
    f = rect(-240, -190, 480, 196, INK2, 7, 26) + rect(-240, -130, 480, 20, WHITE, 4) + T("KIT", 0, -30, 72, CREAM)
    b = path("M-150 -190 C-140 -330 140 -330 150 -190", sw=16) + rect(-240, -214, 480, 90, "#1D4A4E", 7, 20)
    return g(f if front else b + f, s=s)


# "When Manchester United extended its partnership with Adidas in 2023,"
def adidas(c, sh, t0, t1):
    bg(sh, "wall")
    a = char(c, sh, 700, 1010, 1.4, {**OWNER, "pin": RED}, 1, "present", "smile", t0, t1, 2)
    b = char(c, sh, 1220, 1010, 1.4, ADIX, -1, "present", "smile", t0, t1, 3)
    c.item(sh, badge("manutd", 190), 330, 420, 1, None)
    c.item(sh, name_card("ADIDAS", 420, 150), 1590, 420, 1, W(c, "Adidas", t0) - .2, "pop")
    printed(c, sh, W(c, "2023", t0) - .1, "2023", 960, 220, 60, "pill")


# "the club announced a minimum guarantee of £900 million over ten years."
def g900(c, sh, t0, t1):
    bg(sh, "desk")
    cheque(c, sh, t0, "MANCHESTER UNITED", "900,000,000", 960, 540, 1.15, "MINIMUM GUARANTEE", "", W(c, "£900", t0) - .15, None, words="Nine hundred million pounds")
    c.item(sh, badge("manutd", 110), 360, 190, 1, None)
    printed(c, sh, W(c, "ten years", t0) - .1, "OVER 10 YEARS", 1500, 190, 52, "pill")


# "The heart of the deal isn’t a fee per shirt."
def notper(c, sh, t0, t1):
    bg(sh)
    c.item(sh, shirt(RED, "", 2.0), 700, 540, 1, None)
    c.item(sh, price_tag("FEE PER SHIRT", 1.0, MUSTARD, 560), 1290, 540, 1, t0 + .1, "pop", rot=-4)
    c.item(sh, line(-250, 30, 250, -30, RED, 16), 1290, 560, 1, W(c, "isn’t", t0), "pop")


# "It’s a guarantee, with the potential for additional royalties."
def guarantee(c, sh, t0, t1):
    bg(sh)
    sh.add(rect(520, 860, 880, 14, INK, 0, 7))
    c.item(sh, rect(-330, -360, 660, 360, INK2, 7, 8) + T("GUARANTEE", 0, -150, 92, CREAM), 960, 860, 1, None)
    c.item(sh, rect(-330, -120, 660, 120, MUSTARD, 7, 8) + T("ROYALTIES", 0, -36, 72), 960, 500, 1, W(c, "additional", t0) - .1, "drop")
    for k in range(3):
        c.item(sh, coin(40), 820 + k * 140, 330, 1, W(c, "royalties", t0) + .2 + k * .15, "drop")


# "Adidas is paying for commercial rights associated with one of the most recognisable names in sport."
def utdname(c, sh, t0, t1):
    bg(sh, "cork")
    pic(c, sh, t0, "ot_air", "Old Trafford", 660, 520, 960, 660, -2)
    c.item(sh, badge("manutd", 300), 1520, 470, 1, t0 + .5, "drop")
    printed(c, sh, W(c, "commercial rights", t0) - .1, "COMMERCIAL RIGHTS", 1500, 740, 48, "tag")


# "And even here, winning matters."
def winning(c, sh, t0, t1):
    PL.pitch(sh, True, "", RED)
    sh.add(rect(840, 800, 240, 260, CREAM, 6, 6))
    c.item(sh, g(Y.trophy("big"), 0, 0, .95), 960, 804, 1, t0 + .05, "down")
    for k, x in enumerate((520, 1400)):
        a = player(c, sh, "mun", x, 1030, 1.15, (1, -1)[k], "celebrate", "grin", (8, 10)[k], k + 1, t0, t1, k)
        a.jump(t0 + .5 + k * .25)


# "Under the extension, £10 million is deducted from the annual guarantee"
def minus10(c, sh, t0, t1):
    bg(sh, "desk")
    c.item(sh, big_sheet(620, 800, 6, "KIT DEAL"), 620, 540, 1, None, rot=-2)
    td = W(c, "deducted", t0)
    sh.add(rect(1060, 860, 620, 24, DARKWOOD, 5, 8))
    b = [c.item(sh, bundle(4, 300), 1370, 858 - k * 110, 1, None) for k in range(5)]
    slide(c, b[4], td - .1, .7, 0, 0, 760, -60, ease="power2.in")
    sh.add(rect(1060, 90, 620, 260, CREAM, 6, 6))
    pen(c, sh, W(c, "£10", t0) - .1, "–£10m", 1370, 280, 180, BRICK, surface="cream", sfx="scribble")


# "for every season United fail to play in the Champions League."
def failucl(c, sh, t0, t1):
    den(sh, True)
    b, f = sofa(480, 1110, 620)
    sh.add(b)
    lk = {**FAN_AR, "scarf": None}
    a = char(c, sh, 360, 1110, 1.2, FAN_AR, 1, "rest", "frown", t0, t1, 3)
    d = char(c, sh, 620, 1110, 1.2, {**FAN_LI, **C.casual(RED, "#22385E")}, 1, "cross", "frown", t0, t1, 4)
    sh.add(f)
    sh.add(rect(1010, 800, 760, 130, DARKWOOD, 5, 8))
    c.item(sh, tv(700, 410, rect(-350, -205, 700, 410, NAVY, 0) + circ(0, 0, 150, WHITE, 6) + logo("ucl", 0, 0, 200, 200)), 1390, 530, 1, None)
    a.shake_head(t0 + 1.2)
    d.look_at(t0 + 1.8, -1, 0)
    a.pose(t0 + 2.3, "facepalm")


# "associated with one of the most recognisable names in sport."
def utdglobe(c, sh, t0, t1):
    bg(sh)
    c.item(sh, globe(300), 960, 560, 1, None)
    for k in range(6):
        a_ = k * math.pi / 3
        c.item(sh, busts(0, 0, 1, 1, 1.0, ("#C02A30",), k + 2), 960 + 470 * math.cos(a_) * 1.25, 590 + 380 * math.sin(a_), 1, t0 + .15 + k * .2, "pop", .25)
    c.item(sh, disc("manutd", 250), 960, 560, 1, t0 + .1, "pop")
