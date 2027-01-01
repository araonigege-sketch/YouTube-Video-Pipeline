"""Part 15: Barcelona's trouble is time."""
from stadia import *
from a6 import barca_shirt


# "Barcelona’s problem has been different. Not noise, but time."
def not_noise(c, sh, t0, t1):
    bg(sh, "sky", horizon=860)
    tn, tt = W(c, "Not noise", t0), W(c, "but time", t0)
    c.item(sh, campnou(.86, works=True), 1240, 900, 1, None)
    i = c.item(sh, speaker(230, 420), 380, 960, 1, None)
    c.hide(i, tt - .15, .2)
    c.item(sh, hourglass(1.35, .4), 380, 730, 1, tt, "pop")
    waves(c, sh, t0 + .2, 500, 760, tt - .2, 3, BRICK, 1, 60, 60, .9, 10)


def strut(h=590):
    """A steel prop between two floors."""
    return path(f"M-26 {-h * .36} L-118 {-h + 50} M26 {-h * .36} L118 {-h + 50} M-26 {-h * .64} L-118 -50 M26 {-h * .64} L118 -50".replace("-36", "-36"), sw=14) + rect(-28, -h + 20, 56, h - 40, MUSTARD, 6) + "".join(rect(-150, y, 300, 40, INK2, 6, 6) for y in (-h, -40))


# "When work began, the club expected around 800 structural reinforcements to the old second tier."
def _tier(sh):
    sh.add(rect(0, 0, 1920, 1080, "#E4DCC8", 0) + rect(-10, 180, 1940, 90, "#C3BBA9", 6) + rect(-10, 860, 1940, 230, "#B1A996", 6) + "".join(path(f"M{x} 180 v-70 h90 v70", "#C3BBA9", 5) for x in range(40, 1900, 180)))


def braces(c, sh, t0, t1):
    _tier(sh)
    sh.surface = "wall"
    t8 = W(c, "800", t0)
    for k in range(3):
        c.item(sh, strut(), 380 + k * 580, 862, 1, None if k == 0 else t0 + .5 + k * .35, "up")
    printed(c, sh, t8 - .1, "EXPECTED: 800", 960, 980, 62, "card")


# "By September 2026, it had carried out more than 3,000."
def braces3(c, sh, t0, t1):
    _tier(sh)
    sh.surface = "wall"
    t3 = W(c, "3,000", t0)
    for k in range(11):
        c.item(sh, strut(), 130 + k * 166, 862, 1, None if k in (1, 5, 9) else t0 + .1 + k * .12, "up")
    pen(c, sh, t3 - .15, "3,000+", 960, 1010, 170, INK, sfx="scribble")


# "That same month, club members approved another €510 million in financing."
def vote510(c, sh, t0, t1):
    bg(sh, "wall")
    ta = W(c, "approved", t0)
    for k in range(6):
        x = 260 + k * 280
        a = char(c, sh, x, 1120, 1.15, (FANB, SHOPA, VIPK, CLERK, FAN_ES, VIP)[k], 0, "rest", "smile", t0, t1, 3 + k)
        a.pose(ta - .3 + k * .07, "holdup")
        hx, hy = hand_xy(x, 1120, 1.15, "holdup")
        c.item(sh, rect(-48, -66, 96, 120, MONEY, 5, 8) + g(p.tick(60), 0, -6).replace("stroke=\"" + MONEY, "stroke=\"" + WHITE), hx, hy - 30, 1, ta - .05 + k * .07, "pop")
    pen(c, sh, W(c, "€510", t0) - .15, "€510m", 960, 300, 200, INK, sfx="scribble")


# "€300 million is to finish the stadium." / "The other €210 million comes from notes backed by Barcelona’s future television money from La Liga and UEFA."
def finish300(c, sh, t0, t1):
    bg(sh, "sky", horizon=860)
    i = c.item(sh, campnou(.95, works=True), 960, 900, 1, None)
    c.item(sh, campnou(.95, works=False, roof=True), 960, 900, 1, t0 + 1.1, "fade")
    printed(c, sh, t0 + .1, "€300 MILLION", 960, 210, 76, "card")


def notes210(c, sh, t0, t1):
    bg(sh, "wall")
    tb, tl, tu = W(c, "backed", t0), W(c, "La Liga", t0), W(c, "UEFA", t0)
    c.item(sh, big_note(), 500, 480, 1, None, rot=-2)
    c.item(sh, telly(560, 330), 1360, 480, 1, tb, "pop")
    stroke(c, sh, tb + .3, "M1070 480 Q930 620 790 500", .6, INK, 9, 700)
    for x, n, t in ((1230, "laliga", tl), (1500, "uefa", tu)):
        c.item(sh, badge(n, 110), x, 850, 1, t - .1, "pop")


def big_note():
    return rect(-270, -320, 560, 640, INK, 0, 8, .14) + rect(-280, -330, 560, 640, WHITE, 6, 8) + T("NOTES", 0, -220, 70) + logo("barcelona", 0, -90, 170) + T("€210m", 0, 110, 110) + "".join(rect(-200, y, w, 12, INK2, 0, 6, .25) for y, w in ((170, 400), (210, 330), (250, 380)))


# "Think about that for a moment. To finish a building designed to make it less dependent on broadcasting money," / "Barcelona borrowed against its broadcasting money."
def loop_(c, sh, t0, t1):
    bg(sh)
    tf, tl, tb = W(c, "finish a building", t0), W(c, "broadcasting", t0), W(c, "Barcelona borrowed", t0)
    R = ((960, 250), (1390, 760), (530, 760))
    c.item(sh, telly(300, 180), 960, 230, 1, None)
    c.item(sh, campnou(.34, works=True), 1420, 840, 1, tf - .1, "pop")
    c.item(sh, rect(-120, -140, 240, 280, WHITE, 6, 6) + T("LOAN", 0, -50, 60) + "".join(rect(-76, y, w, 10, INK2, 0, 5, .3) for y, w in ((0, 152), (36, 120))), 500, 760, 1, tb - .1, "pop")
    arrow(c, sh, tl - .3, 1390, 590, 1200, 330, INK, 60)
    arrow(c, sh, tb + .4, 740, 330, 540, 570, BRICK, 60)
    arrow(c, sh, tb + 1.0, 660, 850, 1130, 850, BRICK, 70)


# "And the delays have their own price."
def delays(c, sh, t0, t1):
    bg(sh, "wall")
    c.item(sh, p.clock(230), 660, 480, 1, None)
    for k in range(5):
        c.item(sh, coin(52, "€"), 1180, 760 - k * 62, 1, t0 + .15 + k * .25, "down")


# "The club’s two seasons at the Olympic Stadium on Montjuïc" / "involved nearly €17 million in operating expenses and €24 million in investments."
def climb(c, sh, t0, t1):
    """A moment: supporters climbing the hill to a ground that isn't theirs, at sunset."""
    sh.surface = "sky"
    sh.add(rect(0, 0, 1920, 1080, "#F0D3B0", 0) + f'<circle cx="420" cy="420" r="120" fill="#F8E6B4"/>' + "".join(rect(x, 760 - h, w, h, "#D9B394", 0) for x, w, h in ((40, 90, 120), (160, 60, 200), (250, 120, 90), (420, 70, 160), (540, 110, 100))) + rect(0, 760, 1920, 320, "#CDA886", 0))
    sh.add(path("M-10 1090 V1000 Q700 980 1180 620 Q1400 470 1930 450 V1090 Z", "#8FA278", 6))
    sh.add(g(montjuic(), 1560, 462))
    for k, (x0, lk) in enumerate(((180, FANB), (420, VIPK), (650, dict(KID, **C.casual(GRANA, "#22385E", scarf=BLAU))), (860, FAN_ES))):
        hill = lambda x: 1000 - 380 * max(0, (x - 250) / 930) ** 1.55 + 14
        s = .8 if k != 2 else .58
        a = char(c, sh, x0, hill(x0), s, lk, 1, "rest", "smile", t0, t1, 3 + k)
        a.walk(t0, t1, x0 + 1) if False else None
        i = a.sel("pos")
        d = t1 - t0
        n = 6
        for q in range(n):
            xa, xb = x0 + 170 * q / n, x0 + 170 * (q + 1) / n
            c.tw(f'tl.fromTo("{i}",{{attr:{{transform:"translate({xa:.1f} {hill(xa):.1f}) scale({s})"}}}},{{attr:{{transform:"translate({xb:.1f} {hill(xb):.1f}) scale({s})"}},duration:{d / n:.3f},ease:"none",immediateRender:false}},{t0 + q * d / n:.3f});')
        for side, sg in (("L", 1), ("R", -1)):
            m = max(2, int(d / .3) // 2 * 2)
            c.tw(f'tl.fromTo("{a.sel("leg" + side)}",{{attr:{{transform:"rotate({-16 * sg})"}}}},{{attr:{{transform:"rotate({16 * sg})"}},duration:.3,ease:"sine.inOut",repeat:{m - 1},yoyo:true,immediateRender:false}},{t0:.3f});')
    printed(c, sh, W(c, "Montjuïc", t0) - .1, "MONTJUÏC", 960, 130, 56, "tag")


def montjuic():
    """The Olympic Stadium: a long stone wall, arches, two towers."""
    return rect(-300, -150, 600, 150, "#E8CDA4", 6) + "".join(path(f"M{x} 0 V-60 A22 22 0 0 1 {x + 44} -60 V0 Z", "#B98F6A", 4) for x in range(-270, 250, 74)) + rect(-90, -230, 180, 80, "#E8CDA4", 5) + "".join(rect(x - 26, -300, 52, 150, "#DDBE92", 5) + path(f"M{x - 32} -300 L{x} -340 L{x + 32} -300 Z", BRICK, 5) for x in (-110, 110))


def hill_costs(c, sh, t0, t1):
    bg(sh, "cork")
    t7, t4 = W(c, "€17", t0), W(c, "€24", t0)
    pic(c, sh, t0, "montjuic", "Olympic Stadium, Montjuïc", 620, 520, 900, 600, -2)
    for y, t, a, b in ((330, t7, "NEARLY €17m", "RUNNING COSTS"), (700, t4, "€24m", "INVESTMENTS")):
        c.item(sh, rect(-280, -130, 560, 260, CREAM, 6, 6) + f'<circle cy="-102" r="14" fill="{RED}" {p.S}/>' + T(a, 0, 18, 66) + T(b, 0, 88, 38), 1500, y, 1, t - .1, "pop", rot=(2, -2)[y > 500])


# "Under the plans announced in 2026, Barcelona is expected to return there" / "for the first half of the 2027–28 season while the Camp Nou’s roof is finished."
def return_(c, sh, t0, t1):
    """A small map of Barcelona: the coast, the hill, the two grounds."""
    sh.surface = "paper"
    sh.add(rect(0, 0, 1920, 1080, "#EFE6CC", 0) + path("M-10 1090 L-10 930 Q420 1000 760 900 Q1200 740 1420 520 Q1660 300 1930 210 V1090 Z", "#B5D0D6", 5) + "".join(line(200 + k * 130, -20, 560 + k * 130, 860 - k * 74, "#DDD1B0", 9) for k in range(10)) + "".join(line(-20, 300 + k * 130, 1500 - k * 160, -140 + k * 130, "#DDD1B0", 9) for k in range(6)))
    sh.add(f'<ellipse cx="700" cy="800" rx="230" ry="110" fill="#A9BE92" stroke="{INK}" stroke-width="4"/>')
    sh.add(g(campnou(.3, works=True, crest_=False), 620, 380))
    sh.add(g(montjuic(), 700, 810, .62))
    tr, ts = W(c, "return", t0), W(c, "first half", t0)
    printed(c, sh, t0 + .1, "CAMP NOU", 1010, 330, 46, "tag")
    printed(c, sh, t0 + .3, "MONTJUÏC", 1060, 780, 46, "tag")
    stroke(c, sh, tr - .3, "M470 430 Q300 620 470 760", .8, BRICK, 12, 600)
    stroke(c, sh, tr + .4, "M422 738 L474 764 L470 704", .15, BRICK, 12, 160)
    printed(c, sh, ts, "2027–28", 1560, 180, 56, "pill")


def roof_wait(c, sh, t0, t1):
    bg(sh, "sky", horizon=860)
    sh.add(g(tower_crane(740), 330, 880))
    c.item(sh, campnou(1.0, works=False), 1060, 900, 1, None)
    i = c.item(sh, path("M-690 -262 Q0 -470 690 -262 Q600 -350 380 -400 Q0 -470 -380 -400 Q-600 -350 -690 -262 Z", WHITE, 6), 1060, 900, 1, None)
    slide(c, i, t0, max(1.0, t1 - t0 - .2), 0, -330, 0, -150, ease="sine.inOut")


# "That’s the double penalty of a delayed stadium." / "The building costs more," / "and the money it was meant to earn arrives later."
def penalty(c, sh, t0, t1):
    bg(sh, "wall")
    tb, tm = W(c, "building costs", t0), W(c, "the money", t0)
    for k, x in enumerate((560, 1360)):
        sh.add(rect(x - 330, 150, 660, 580, CREAM, 6, 14))
    c.item(sh, g(campnou(.34, works=True, crest_=False), 0, 0), 500, 640, 1, None)
    c.item(sh, up(BRICK, 1.5), 790, 440, 1, tb + .3, "up")
    c.item(sh, coin(90, "€"), 1230, 450, 1, None)
    c.item(sh, hourglass(1.0, .8), 1510, 450, 1, tm + .5, "pop")
    printed(c, sh, tb + .1, "COSTS MORE", 560, 850, 52, "red")
    printed(c, sh, tm + .6, "EARNS LATER", 1360, 850, 52, "red")
