"""Part 10: the timing problem at the heart of every new stadium."""
from stadia import *


# "Now, the really interesting thing about selling something 30 years into the future, though," / "is what it allows a football club to do with the money today."
def future(c, sh, t0, t1):
    bg(sh, "sky", horizon=820)
    tw = W(c, "with the money", t0)
    i = c.item(sh, '<circle r="120" fill="#F6E3A6"/>', 1500, 640, 1, None)
    slide(c, i, t0 - .05, t1 - t0 + .1, 0, 0, 0, -330, ease="sine.out")
    c.item(sh, campnou(.38, works=False, roof=True), 1500, 830, 1, None)
    sh.add(path("M820 1080 Q1180 900 1460 832 L1540 832 Q1240 930 1180 1080 Z", "#D9CDB0", 5))
    c.item(sh, telescope(1.35), 640, 1010, 1, None)
    a = char(c, sh, 300, 1020, 1.35, BEX, 1, "rest", "smile", t0, t1, 3)
    for k in range(6):
        j = c.item(sh, coin(36, "€"), 1440, 760, 1, tw - .5 + k * .16, "pop")
        slide(c, j, tw - .3 + k * .16, .9, 0, 0, -530 + (k % 3) * 74, 190 + (k // 3) * 62)


# "Because there’s a timing problem at the heart of every new stadium."
def timing(c, sh, t0, t1):
    bg(sh, "wall")
    c.item(sh, hourglass(2.1, .85), 960, 560, 1, None)
    i = c.item(sh, line(0, -6, 0, 190, MUSTARD, 9), 960, 566, 1, t0 + .1, "fade")
    c.item(sh, path("M-120 0 Q0 -96 120 0 Z", MUSTARD, 0), 960, 880, 1, t0 + .7, "grow")


# "A club has to pay for the building before it can earn most of the money the building was designed to make."
def pay_first(c, sh, t0, t1):
    PL.building_site(sh)
    te = W(c, "before", t0)
    sh.add(g(tower_crane(620), 1330, 900))
    for k in range(5):
        c.item(sh, beam(300, 1.0), 1330, 870 - k * 86, 1, None if k == 0 else t0 + .2 + k * .3, "down")
    a = char(c, sh, 420, 1010, 1.35, SPEX, 1, "present", "flat", t0, t1, 3)
    hx, hy = hand_xy(420, 1010, 1.35, "present")
    for k in range(6):
        j = c.item(sh, coin(40), hx, hy - 20, 1, t0 + .1 + k * .55, "pop")
        slide(c, j, t0 + .25 + k * .55, .6, 0, 0, 620, 130 - k * 40)
        c.hide(j, t0 + .85 + k * .55, .12)


# "Hundreds of millions, sometimes billions, go out of the door" / "years before the first concert or the first hospitality lunch."
def out_door(c, sh, t0, t1):
    bg(sh, "wall")
    tg = W(c, "go out", t0)
    sh.add(rect(1180, 250, 340, 580, WHITE, 6, 6) + rect(1206, 276, 288, 554, "#CFE0DC", 5) + path("M1206 276 L1060 330 V880 L1206 830 Z", DARKWOOD, 6) + f'<circle cx="1086" cy="610" r="11" fill="{BRASS}" {p.S}/>')
    for k in range(3):
        i = c.item(sh, bundle(4, 190, "£"), 330 + k * 230, 920, 1, None)
        st = tg - .5 + (2 - k) * .75
        slide(c, i, st, 1.0, 0, 0, 1020 - k * 230, -150, 1, .6)
        if k:
            c.hide(i, st + .9, .1)


def years_before(c, sh, t0, t1):
    """A moment: lunch break on the girder where the stage will one day stand."""
    bg(sh, "sky", horizon=960)
    sh.add(g(everton(.0) if False else "", 0, 0) + "".join(rect(x, 960 - h, w, h, "#B5C8C5", 0) for x, w, h in ((60, 120, 180), (220, 90, 260), (1560, 130, 220), (1730, 110, 160))))
    sh.add(line(960, -10, 620, 560, INK, 6) + line(960, -10, 1300, 560, INK, 6) + g(beam(1100, 1.25), 960, 610))
    tl = W(c, "lunch", t0)
    for k, (x, lk, hc) in enumerate(((680, builder("short", "#DDB592"), MUSTARD), (960, builder("curly", "#8A5A3A", BRICK), WHITE), (1240, builder("bun", None), MUSTARD))):
        a = char(c, sh, x, 690, 1.05, lk, (1, 0, -1)[k], "hold", "smile", t0, t1, 3 + k)
        c.item(sh, hardhat(1.05, hc), x + (5, 0, -5)[k], 690 - 1.05 * 434, 1, None)
        c.item(sh, path("M-34 14 L0 -30 L34 14 Z", "#E9CF9A", 5) + line(-24, 4, 24, 4, MONEY, 6), x, 690 - 1.05 * 210, 1, None)
    sh.add(g(beam(1100, 1.25), 960, 724)) if False else None
    for k, (x, y) in enumerate(((120, 220), (330, 160))):
        q = c.item(sh, gull(1.0 - k * .2), x, y, 1, None)
        slide(c, q, t0 - .05, t1 - t0 + .2, 0, 0, 420, 60 - k * 90, ease="none")


# "Which means that, for most clubs, a new stadium is really a very large mortgage."
def mortgage_(c, sh, t0, t1):
    bg(sh, "desk")
    tm = W(c, "mortgage.", t0)
    o = rect(-380, -460, 760, 920, WHITE, 6, 6) + "".join(rect(-290, y, w, 13, INK2, 0, 6, .25) for y, w in ((-250, 580), (-206, 520), (-162, 560), (-118, 400), (330, 300), (374, 220)))
    c.item(sh, o + g(spurs(.52, crest_=False), 0, 250), 960, 560, 1, None, rot=-1.5)
    c.item(sh, T("MORTGAGE", 0, 0, 84), 952, 232, 1, tm - .25, "pop", rot=-1.5)
    c.item(sh, key(1.5), 1580, 560, 1, W(c, "most clubs", t0), "pop", rot=-35)
