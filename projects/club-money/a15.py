"""Part 15: the last thing on the stall: the player you love."""
from clubs import *


# "And the next one may be the most emotional of all."
def emptyroom(c, sh, t0, t1):
    PL.base(sh, "#D8CDB2", "#8E9EA0", 830)
    for k in range(5):
        x = 200 + k * 380
        sh.add(rect(x - 150, 120, 300, 660, "#E3D3B0", 6, 4) + line(x - 100, 200, x + 100, 200, INK, 6))
        if k != 2:
            sh.add(g(shirt("#4F7FB8", "", 1.0), x, 290))
    sh.add(rect(40, 780, 1840, 50, DARKWOOD, 6, 6))
    c.item(sh, path("M700 0 L1220 0 L1330 830 L590 830 Z", "#F6E7B0", 0, .35), 0, 0, 1, t0 + .3, "fade", .6)
    c.item(sh, g(boots_(1.5)), 960, 776, 1, None)


# "Because there’s one more thing a club can sell. The players you pay to watch."
def lastdome(c, sh, t0, t1):
    bg(sh, "wall")
    stall(sh)
    for k in range(4):
        c.item(sh, g(goods(k), 0, 0), 340 + k * 250, 760, 1, None)
    tp = W(c, "The players", t0)
    c.item(sh, g(boots_(1.3)), 1420, 758, 1, tp - .3, "fade", .05)
    i = c.item(sh, dome(1.15), 1420, 760, 1, None)
    slide(c, i, tp - .25, .7, 0, 0, 0, -330)
    c.hide(i, tp + .6)
    for k in range(3):
        c.item(sh, line(0, 0, 0, -50, MUSTARD, 12), 1420 + (k - 1) * 130, 560 + abs(k - 1) * 30, 1, tp + .45 + k * .08, "pop", rot=(k - 1) * 34)


# "Imagine two clubs."
def _two(c, sh):
    sky_scene(sh, 860, "#B9CF9E")
    sh.add(g(stad(660, NAVY), 520, 862) + g(small_stand(.62, MUSTARD), 1450, 862))


def twoclubs(c, sh, t0, t1):
    _two(c, sh)
    c.item(sh, gshield(NAVY, 150), 520, 380, 1, None)
    c.item(sh, gshield(MUSTARD, 150), 1450, 480, 1, t0 + .4, "drop")


# "One can afford the world’s best footballers."
def canafford(c, sh, t0, t1):
    sky_scene(sh, 860, "#B9CF9E")
    sh.add(g(stad(1000, NAVY), 960, 862))
    for k in range(5):
        a = player(c, sh, "blu", 400 + k * 280, 1040, 1.1, 0, ("hips", "rest", "cross", "rest", "hips")[k], "smile", (9, 7, 10, 8, 11)[k], k, t0, t1, k + 1)
        c.item(sh, star5(0, 0, 34, GOLD), 400 + k * 280, 490, 1, t0 + .3 + k * .2, "pop")


# "The other can’t."
def cannot(c, sh, t0, t1):
    bg(sh, "wall")
    a = char(c, sh, 760, 1010, 1.4, SMALL, 1, "shrug", "frown", t0, t1, 3)
    w = c.item(sh, rect(-150, -100, 300, 200, "#8A5F3C", 7, 14) + line(-150, -40, 150, -40, INK, 5) + rect(90, -20, 90, 60, "#A97A50", 5, 10), 1240, 760, 1, None, rot=8)
    c.item(sh, coin(34), 1240, 950, 1, t0 + .3, "fade", .1)


# "The second club could spend years complaining about the inequality."
def complain(c, sh, t0, t1):
    bg(sh, "wall")
    a = char(c, sh, 560, 860, 1.25, SMALL, 1, "hold", "frown", t0, t1, 3)
    sh.add(rect(160, 660, 1000, 36, DARKWOOD, 6, 8) + rect(190, 696, 940, 390, "#B98B5A", 6))
    c.item(sh, rect(-120, -80, 240, 80, WHITE, 5, 4) + "".join(line(-90, -60 + k * 18, 90 - 40 * (k % 2), -60 + k * 18, INK2, 5, .5) for k in range(3)), 640, 660, 1, None)
    for k in range(9):
        c.item(sh, envelope(250, 150, "", (WHITE, CREAM)[k % 2]) + T("UNFAIR", 0, 60, 34, BRICK), 1490 + (k % 2) * 30 - 15, 1000 - k * 62, 1, t0 + .15 + k * .36, "drop", .3, rot=((-3, 4, -2)[k % 3]))


# "Or it could build a business around supplying the first."
def supply(c, sh, t0, t1):
    sky_scene(sh, 860, "#B9CF9E")
    sh.add(g(small_stand(.62, MUSTARD), 330, 862) + g(stad(620, NAVY), 1560, 862))
    sh.add(rect(60, 1000, 1800, 40, INK, 6, 20) + "".join(circ(110 + k * 155, 1020, 13, STEEL, 4) for k in range(12)))
    for k in range(4):
        q = player(c, sh, "blu", 560 - k * 260, 1000, .72, 1, "rest", "smile", (7, 10, 9, 8)[k], k, t0, t1, k + 1)
        q.move(t0, max(1.0, t1 - t0), x=1260 - k * 260)
    for k in range(3):
        c.item(sh, coin(40), 1120 - k * 90, 640 - k * 20, 1, t0 + 1.6 + k * .8, "pop")


# "That’s essentially what Benfica has done."
def benfica(c, sh, t0, t1):
    bg(sh, "cork")
    if PH("luz"):
        pic(c, sh, t0, "luz", "Estádio da Luz", 680, 520, 960, 660, -2)
        c.item(sh, badge("benfica", 300), 1540, 500, 1, t0 + .2, "drop")
    else:
        for k in range(4):
            c.item(sh, rect(-150, -260, 300, 520, WHITE, 6, 6) + rect(-126, -236, 252, 400, "#F0D9C8", 4, 4), 1000 + k * 0, 0, .0001, None)
        c.item(sh, badge("benfica", 420), 960, 520, 1, None)


# "Portugal’s TV market can’t give its clubs anything like English broadcast money."
def ptmap(c, sh, t0, t1):
    CITY.update({"ptv": (-8.2, 39.7), "etv": (-1.6, 52.8)})
    g_ = eu_map(c, sh, {"Portugal": "#E0A79C", "United Kingdom": UK_FILL}, [("ptv", "etv")], box=((-14, 37), (16, 58)))
    x, y = g_["points"]["ptv"]
    c.item(sh, minitv(104), x, y, 1, None)
    x2, y2 = g_["points"]["etv"]
    c.item(sh, minitv(300), x2 + 30, y2, 1, W(c, "English", t0) - .5, "pop")
    printed(c, sh, t0 + .15, "PORTUGAL", x - 260, y + 10, 46, "tag")
    printed(c, sh, W(c, "English", t0) - .1, "ENGLAND", x2 + 390, y2, 46, "tag")


# "So Benfica recruits young players, develops them,"
def grow(c, sh, t0, t1):
    bg(sh)
    sh.add(rect(160, 900, 1600, 14, INK, 0, 7))
    c.item(sh, badge("benfica", 110), 200, 180, 1, None)
    for k in range(4):
        s = (.62, .82, 1.05, 1.3)[k]
        a = player(c, sh, "ben", 380 + k * 400, 900, s, 0, ("rest", "rest", "hips", "fistup")[k], "smile", 7, 1, t0, t1, k + 1)
        if k:
            a.enter(t0 + .2 + k * .55, "pop")


# "showcases them in Europe and sells them to richer clubs."
def showcase(c, sh, t0, t1):
    bg(sh, "wall")
    sh.add(rect(600, 160, 720, 720, "#EAF1F1", 8, 8) + rect(560, 110, 800, 70, NAVY, 7, 8) + rect(560, 880, 800, 90, NAVY, 7, 6) + circ(960, 145, 46, WHITE, 4) + logo("ucl", 960, 145, 62, 62))
    a = player(c, sh, "ben", 960, 872, 1.45, 0, "hips", "smile", 10, 1, t0, t1, 2)
    b = char(c, sh, 290, 1010, 1.25, BANKER, 1, "rest", "smile", t0, t1, 3)
    d = char(c, sh, 1640, 1010, 1.25, INV3, -1, "rest", "smile", t0, t1, 4)
    ts = W(c, "sells", t0)
    b.pose(ts - .1, "holdup")
    d.pose(ts + .25, "holdup")
    for k, x in enumerate((290, 1640)):
        hx, hy = hand_xy(x, 1010, 1.25, "holdup")
        hx = hx if k == 0 else 2 * x - hx
        c.item(sh, paddle("€", (MUSTARD, "#BFD6DA")[k], 150), hx, hy, 1, ts - .1 + k * .35, "pop")
    sh.add(path("M640 840 L900 200 M700 860 L960 220", stroke=WHITE, sw=14, op=.45))


# "João Neves joined Benfica’s academy as a child."
def neves(c, sh, t0, t1):
    bg(sh, "cork")
    c.item(sh, name_card("JOÃO NEVES", 480, 150), 660, 470, 1.9, None, rot=-2)
    c.item(sh, badge("benfica", 260), 1450, 400, 1, t0 + .15, "drop")
    printed(c, sh, W(c, "academy", t0) - .1, "ACADEMY", 1450, 640, 56, "tag")


# "In 2024, at 19, he was sold to Paris Saint-Germain for around €60 million, with up to €10 million more in add-ons."
def toparis(c, sh, t0, t1):
    g_ = eu_map(c, sh, {"Portugal": "#E0A79C", "France": "#BFCBE0"}, [("lisbon", "paris")], box=((-14, 36.5), (12, 52)))
    x, y = g_["points"]["lisbon"]
    x2, y2 = g_["points"]["paris"]
    c.item(sh, disc("benfica", 120), x, y, 1, None)
    fly(c, sh, g_, "lisbon-paris", t0 + .6, 1.7, name_card("NEVES", 330, 110), .9)
    c.item(sh, disc("psg", 130), x2, y2 + 150, 1, W(c, "Paris", t0) - .1, "pop")
    printed(c, sh, t0 + .1, "2024", 250, 160, 60, "pill")


def neves60(c, sh, t0, t1):
    bg(sh, "desk")
    pic(c, sh, t0, "neves", "João Neves", 600, 520, 640, 720, -2)
    c.item(sh, rect(-360, -180, 720, 360, CREAM, 6, 6), 1380, 430, 1, None, rot=2)
    pen(c, sh, W(c, "€60", t0) - .1, "€60m", 1380, 490, 200, INK, surface="cream", sfx="scribble")
    printed(c, sh, W(c, "€10", t0) - .1, "+ UP TO €10m", 1380, 740, 60, "pill")
