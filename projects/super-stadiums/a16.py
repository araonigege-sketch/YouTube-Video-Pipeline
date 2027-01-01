"""Part 16: a stadium that works, a club that still loses money, and who gets the good seats."""
from stadia import *
from a2 import person_back
from a11 import site_photo


# "Even a stadium that works can’t guarantee a profitable football club."
def no_guarantee(c, sh, t0, t1):
    bg(sh, "wall")
    tp = W(c, "profitable", t0)
    sh.add(rect(0, 860, 1920, 220, "#B98B5A", 5))
    c.item(sh, bucket(1.9), 960, 980, 1, None)
    for k in range(7):
        j = c.item(sh, coin(38), 900 + (k % 3) * 60, 60, 1, t0 + .1 + k * .45, "fade", .1)
        slide(c, j, t0 + .15 + k * .45, .5, 0, 0, 0, 480, ease="power2.in")
        c.hide(j, t0 + .6 + k * .45, .06)
    for k in range(5):
        sd = (-1, 1)[k % 2]
        j = c.item(sh, coin(30), 960 + sd * 150, 850, 1, tp - .6 + k * .3, "pop", .15)
        slide(c, j, tp - .5 + k * .3, .6, 0, 0, sd * (230 + k * 46), 130, ease="power1.in")


def bucket(s=1.0):
    """A bucket with two holes in it."""
    return g(path("M-120 -210 L-88 0 H88 L120 -210 Z", STEEL) + f'<ellipse cy="-210" rx="120" ry="26" fill="{STEEL2}" {p.S}/>' + path("M-120 -210 Q0 -350 120 -210", sw=8) + "".join(f'<circle cx="{x}" cy="-72" r="19" fill="{DARK}" {p.S} stroke-width="5"/>' for x in (-66, 66)) + line(-110, -150, 110, -150, INK, 4, .4), s=s)


# "In the same season that its match receipts reached £126.5 million," / "Tottenham reported an overall loss after tax of £94.7 million."
def loss(c, sh, t0, t1):
    bg(sh)
    t9 = W(c, "£94.7", t0)
    sh.add(rect(330, 560, 1260, 12, INK, 0, 6))
    c.item(sh, badge("spurs", 150), 220, 200, 1, None)
    solid(c, sh, 660, 560, 300, 126.5 * 3, MONEY, t0 + .3)
    printed(c, sh, W(c, "£126", t0) - .1, "£126.5m", 660, 370, 58, "card")
    printed(c, sh, t0 + .4, "MATCH RECEIPTS", 660, 640, 42, "tag")
    c.item(sh, rect(-150, 0, 300, 94.7 * 3, BRICK, 6, 4), 1240, 572, 1, t9 - .4, "grow")
    pen(c, sh, t9 - .1, "−£94.7m", 1240, 420, 180, BRICK, sfx="scribble")
    printed(c, sh, t9 + .9, "LOSS AFTER TAX", 1240, 930, 42, "red")


# "A super-stadium can give a football club more ways to earn money." / "It can also give that club considerably more obligations to meet before it earns a single pound of profit."
def ways(c, sh, t0, t1):
    bg(sh, "wall")
    c.item(sh, spurs(.62), 960, 620, 1, None)
    for k, (x, svg) in enumerate(((220, g(p.football(54), 0, 0)), (560, g(guitar(.5), 0, 74)), (960, g(helmet(.5), 0, 0)), (1360, g(burger(.9), 0, 44)), (1700, g(mic(.6, 150), 0, 80)))):
        c.item(sh, svg, x, 850, 1, None if k == 0 else t0 + .2 + k * .3, "pop")


def obligations(c, sh, t0, t1):
    bg(sh, "wall")
    a = char(c, sh, 960, 1000, 1.45, SPEX, 0, "hold", "flat", t0, t1, 3)
    labs = ("LOANS", "INTEREST", "STAFF", "REPAIRS", "INSURANCE", "ENERGY")
    hx = 960
    for k, l_ in enumerate(labs):
        c.item(sh, rect(-190, -32, 380, 64, (WHITE, CREAM)[k % 2], 5, 6) + T(l_, 0, 14, 38), 1500 if False else 960 + (-7, 8, -4, 10, -9, 5)[k] + 480, 950 - k * 68, 1, t0 + .2 + k * .32, "down")
    a.look_at(t0 + .5, 1, -.2)
    a.pose(t0 + 2.2, "facepalm")


# "None of these risks has ended football’s appetite for new stadiums."
def appetite(c, sh, t0, t1):
    bg(sh, "wall")
    for k, (x, lk) in enumerate(((430, MUEX), (1490, OWNER))):
        a = char(c, sh, x, 1000, 1.4, lk, (1, -1)[k], "rest", "smile", t0, t1, 3 + k)
        a.pose(t0 + 1.9 + k * .8, "holdup")
    sh.add(rect(0, 820, 1920, 260, WHITE, 5) + "".join(line(x, 830, x - 24, 1080, INK, 3, .12) for x in range(120, 1920, 240)))
    sh.add(f'<ellipse cx="960" cy="850" rx="330" ry="46" fill="{WHITE}" {p.S}/><ellipse cx="960" cy="846" rx="250" ry="30" fill="#E6ECEC"/>')
    c.item(sh, spurs(.0) if False else stad(430, "#B8333B"), 960, 850 if False else 750, 1, t0 + .3, "down")
    sh.add(g(fork(), 560, 850, 1.0, 0) + g(knife(), 1360, 850, 1.0, 0))


def fork():
    return rect(-7, -30, 14, 150, STEEL2, 4, 6) + path("M-28 -130 V-60 Q-28 -30 0 -30 Q28 -30 28 -60 V-130 M0 -130 V-40", sw=9)


def knife():
    return rect(-7, -10, 14, 130, STEEL2, 4, 6) + path("M-9 -10 V-140 Q24 -120 22 -10 Z", STEEL, 5)


# "Manchester United has announced plans for a new 100,000-seat stadium next to Old Trafford," / "at the heart of a much wider regeneration project."
def ot_photo(c, sh, t0, t1):
    bg(sh, "cork")
    pic(c, sh, t0, "ot_air", "Old Trafford today", 680, 520, 980, 735, -2)
    c.item(sh, rect(-260, -170, 520, 340, CREAM, 6, 6) + f'<circle cy="-140" r="15" fill="{RED}" {p.S}/>', 1560, 480, 1, None, rot=2)
    pen(c, sh, W(c, "100,000", t0) - .15, "100,000", 1560, 520, 130, INK, surface="cream", sfx="scribble")


def _plan(c, sh, old=True):
    bg(sh, "desk")
    c.item(sh, p.blueprint(1500, 820), 960, 540, 1, None)
    if old:
        sh.add(g(rect(-150, -110, 300, 220, "#C9CFD2", 5, 26) + rect(-86, -56, 172, 112, TURF, 5) + T("OLD", 0, 16, 40, WHITE), 500, 620))


def regen(c, sh, t0, t1):
    _plan(c, sh)
    c.item(sh, f'<ellipse rx="270" ry="200" fill="{WHITE}" fill-opacity=".14" stroke="{WHITE}" stroke-width="8" stroke-dasharray="26 18"/>' + rect(-110, -70, 220, 140, "none", 0) + T("NEW", 0, 22, 64, WHITE), 960, 520, 1, None)
    for k, (x, y) in enumerate(((1380, 300), (1510, 300), (1380, 470), (1510, 470), (1380, 720), (1510, 720), (420, 300), (560, 300))):
        c.item(sh, rect(-50, -46, 100, 92, MUSTARD if k % 2 else CREAM, 4, 4) + path("M-54 -46 L0 -84 L54 -46 Z", BRICK, 4), x, y, 1, t0 + .1 + k * .12, "pop")


# "By 2026, it had secured most of the land it needed."
def land(c, sh, t0, t1):
    _plan(c, sh, False)
    q = [(330 + i * 214, 186 + j * 180) for j in range(4) for i in range(6)]
    own = (0, 1, 2, 3, 4, 6, 8, 9, 10, 12, 13, 14, 15, 16, 17, 19, 20, 21)
    sh.add("".join(rect(x, y, 200, 168, "none", 4) for x, y in q))
    for k, n in enumerate(own):
        x, y = q[n]
        c.item(sh, rect(-100, -84, 200, 168, "#B8333B", 4, 0, .85), x + 100, y + 84, 1, None if k < 2 else t0 + .15 + k * .09, "pop")
    c.item(sh, badge("manutd", 190), 960, 540, 1, None)


# "But it had yet to establish exactly how the stadium would be paid for."
def mu_pay(c, sh, t0, t1):
    bg(sh, "wall")
    a = char(c, sh, 520, 1000, 1.45, MUEX, 1, "think", "flat", t0, t1, 3)
    c.item(sh, rect(-300, -350, 600, 700, WHITE, 6, 6) + T("STADIUM", 0, -230, 66) + rect(-230, -196, 460, 8, INK, 0) + T("PAID BY", 0, -100, 50) + f'<path d="M-180 60 H180 M-180 150 H180 M-180 240 H180" stroke="{INK}" stroke-width="5" stroke-dasharray="14 12"/>', 1270, 470, 1, None, rot=2)
    c.item(sh, T("?", 0, 0, 260, BRICK), 1266, 660, 1, W(c, "how", t0) - .1, "pop", rot=2)


# "And for supporters, there’s an obvious question." / "If the most valuable customer in the building is the one in the hospitality seat, where does that leave everybody else?"
def question(c, sh, t0, t1):
    bg(sh, "wall")
    for k, x in enumerate((600, 960, 1320)):
        a = char(c, sh, x, 1000, 1.4, (dict(FAN_LI), FAN_GR, KIDF)[k], 0, "rest", "flat", t0, t1, 3 + k)
        a.look_at(t0 + .4, 0, -1)


KIDF = dict(hair="curly", hair_color="#5A4632", **C.casual(MUSTARD, "#22385E", scarf=RED))


def outside(c, sh, t0, t1):
    """A moment: warm light in the suite, and a father and son looking up from the cold."""
    sh.surface = "night"
    te = W(c, "everybody", t0)
    sh.add(rect(0, 0, 1920, 1080, "#2A3B50", 0) + rect(0, 120, 1920, 470, "#4B5B69", 6) + rect(0, 590, 1920, 60, "#3A4854", 5) + rect(0, 940, 1920, 140, "#7C8890", 0) + line(0, 940, 1920, 940, INK, 5))
    sh.add(rect(330, 170, 1260, 360, "#F6E2AE", 7, 8) + "".join(rect(330 + k * 420 - 8, 170, 16, 360, DARKWOOD, 0) for k in (1, 2)))
    for k, (x, lk, f) in enumerate(((520, VIP, 1), (760, VIPK, -1), (1170, INV2, 1), (1400, INV, -1))):
        a = char(c, sh, x, 700, .8, lk, f, "rest", "smile", t0, t1, 3 + k)
        if k % 2 == 0:
            a.pose(t0 + .5 + k * .2, "holdup")
    sh.add(rect(0, 530, 1920, 60, "#4B5B69", 0) + rect(330, 520, 1260, 16, DARKWOOD, 4) + rect(0, 590, 1920, 350, "#64737D", 5) + "".join(line(0, y, 1920, y, "#56646E", 4) for y in (660, 730, 800, 870)))
    a = char(c, sh, 860, 1050, 1.0, FAN_GR, 1, "rest", "flat", t0, t1, 7)
    b = char(c, sh, 1070, 1050, .7, KIDF, -1, "rest", "flat", t0, t1, 8)
    for q in (a, b):
        q.look_at(t0 + .3, 0, -1)
    snow(c, sh, t0, t1, 26, 5, (0, 0, 1920, 1060), 4)


# "In Milan, the new stadium being planned by AC Milan and Inter" / "is expected to accommodate around 4,000 fewer spectators than San Siro."
def milan(c, sh, t0, t1):
    bg(sh, "cork")
    ta, ti = W(c, "AC Milan", t0), W(c, "Inter", t0)
    pic(c, sh, t0, "sansiro", "San Siro, Milan", 720, 520, 1040, 690, -2)
    for y, n, t in ((340, "milan", ta), (700, "inter", ti)):
        c.item(sh, badge(n, 190), 1580, y, 1, t - .1, "pop")


def fewer(c, sh, t0, t1):
    bg(sh, "wall")
    tf = W(c, "4,000", t0)
    for r_ in range(3):
        for k in range(9):
            i = c.item(sh, fold(BLAU, .95), 240 + k * 180, 660 + r_ * 160, 1, None)
            if (r_, k) in ((0, 7), (0, 8), (1, 8), (1, 7), (2, 8)):
                c.hide(i, tf - .1 + r_ * .15, .25)
    pen(c, sh, tf - .1, "−4,000 seats", 960, 300, 180, BRICK, sfx="scribble")


# "Yet published design details suggest it will have more than twice as many private boxes."
def boxes2(c, sh, t0, t1):
    bg(sh, "desk")
    tt = W(c, "twice", t0)
    c.item(sh, p.blueprint(1560, 820), 960, 540, 1, None)
    for r_ in range(2):
        for k in range(6):
            first = r_ == 0 and k < 5 if False else r_ == 0
            c.item(sh, rect(-92, -110, 184, 220, "#F3E2B8", 5, 6) + "".join(g(person_back((GRANA, INK2)[(k + j) % 2], ("#5A4632", "#22282C")[j]), -36 + j * 72, 104, .34) for j in range(2)), 400 + k * 224, 370 + r_ * 300, 1, None if first else tt - .1 + k * .1, "pop")


# "Fewer seats. More premium experiences."
def swap(c, sh, t0, t1):
    bg(sh, "wall")
    tm = W(c, "More premium", t0)
    for k in range(3):
        i = c.item(sh, fold(BLAU, 2.1), 620 + k * 340, 900, 1, None)
        c.hide(i, tm - .15, .2)
    c.item(sh, vseat(GRANA, 2.5), 960, 960, 1, tm - .05, "pop")
