"""Part 3: what each crowd needs, the council's thirty events, the accounts, and who really gets the ticket money."""
from stadia import *
from a2 import till, person_back, old_ground, fox


# "Each of those customers needs something slightly different from the building."
def needs(c, sh, t0, t1):
    bg(sh, "wall")
    L_ = ((340, 640, p.football(110)), (760, 640, helmet(1.0)), (1170, 800, mic(1.3)), (1580, 740, dinner(0, 0, 1.45)))
    for k, (x, y, svg) in enumerate(L_):
        c.item(sh, rect(-150, 0, 300, 180, (INK2, MUSTARD, BRICK, MONEY)[k], 5, 4), x, 800, 1, None)
        c.item(sh, svg, x if k != 3 else x - 30, y if k > 1 else y + 40, 1, None if k == 0 else t0 + .1 + k * .55, "drop")


# "The retractable pitch allowed Tottenham to accommodate more events" / "while protecting its football playing surface."
def protect(c, sh, t0, t1):
    """The building cut open from the side: the grass rolls under the stand, and the show goes on above."""
    bg(sh, "sky", horizon=700)
    tw = W(c, "while protecting", t0)
    sh.add(rect(0, 700, 1920, 380, "#B79A74", 0) + line(0, 700, 1920, 700, INK, 6) + rect(70, 745, 1780, 150, "#6F5A48", 6, 6))
    i = c.item(sh, rect(-400, -18, 800, 58, STEEL, 5) + rect(-400, -50, 800, 34, TURF, 5) + "".join(f'<circle cx="{x}" cy="58" r="16" fill="{STEEL2}" {p.S}/>' for x in range(-360, 361, 120)), 1330, 818, 1, None)
    slide(c, i, t0 + .3, 2.0, 0, 0, -830, 0)
    sh.add(path("M70 700 V250 L700 660 V700 Z", "#C9CFD2", 6) + "".join(rect(98 + k * 62, 268 + k * 40, 34, 34, SPN, 4, 6) for k in range(9)))
    sh.add("".join(f'<circle cx="{x}" cy="765" r="13" fill="#F6E7B0" {p.S} stroke-width="4"/>' for x in range(160, 861, 140)))
    c.item(sh, rect(-330, -60, 660, 60, "#8A5A86", 5) + path("M-300 -60 V-410 H300 V-60", sw=18) + g(speaker(110, 220), -240, -60) + g(speaker(110, 220), 240, -60) + g(guitar(.62), 0, -120), 1330, 700, 1, t0 + 1.9, "down")
    c.item(sh, p.tick(90), 500, 960, 1, tw + .6, "pop")


# "And the local council has since given the club permission to stage up to 30 major non-football events a year."
def council(c, sh, t0, t1):
    bg(sh, "wall")
    t3 = W(c, "up to 30", t0)
    sh.add(rect(0, 800, 1920, 280, DARKWOOD, 5))
    a = char(c, sh, 420, 1020, 1.35, CLERK, 1, "rest", "smile", t0, t1, 2)
    sh.add(rect(120, 800, 620, 290, "#8E6A48", 6))
    c.item(sh, rect(-400, -310, 800, 620, WHITE, 6, 6) + gov_mini(-0, -200) + T("PERMISSION", 0, -70, 56) + "".join(rect(-310, y, w, 12, INK2, 0, 6, .25) for y, w in ((-24, 620), (10, 420))), 1270, 440, 1, t0 + .15, "drop")
    pen(c, sh, t3 - .15, "up to 30", 1270, 640, 150, INK, surface="cream", sfx="scribble")


def gov_mini(x, y):
    return g(path("M-90 -20 L0 -70 L90 -20 Z", INK2, 5) + "".join(rect(q - 9, -16, 18, 62, INK2, 0) for q in (-64, -22, 22, 64)) + rect(-94, 46, 188, 14, INK2, 0), x, y)


# "That’s a limit, not a promise that 30 will happen every year."
def limit(c, sh, t0, t1):
    spurs_walk(sh)
    c.item(sh, spurs(.82), 1240, 826, 1, None)
    c.item(sh, speed30(1.0), 430, 560, 1, None)
    b = c.item(sh, g(guitar(.0) if False else van(1.0)), 1650, 980, 1, None, bleed=True)
    slide(c, b, t0 + .2, 2.4, 600, 0, -620, 0)


def van(s=1.0):
    """A tour van."""
    return g(rect(-230, -190, 380, 160, PURPLE, 6, 18) + path("M150 -170 H206 L250 -100 V-30 H150 Z", PURPLE, 6) + path("M166 -152 H200 L228 -104 H166 Z", "#CFE0E4", 5) + g(guitar(.34, GOLD), -60, -80, 1, 70) + "".join(f'<circle cx="{x}" cy="-30" r="36" fill="{BLACK}" {p.S}/><circle cx="{x}" cy="-30" r="14" fill="{STEEL}"/>' for x in (-130, 150)), s=s * 1.0) if False else f'<g transform="scale({-s} {s})">' + rect(-230, -190, 380, 160, "#6C5A93", 6, 18) + path("M150 -170 H206 L250 -100 V-30 H150 Z", "#6C5A93", 6) + path("M166 -152 H200 L228 -104 H166 Z", "#CFE0E4", 5) + g(guitar(.34, GOLD), -60, -84, 1, 70) + "".join(f'<circle cx="{x}" cy="-30" r="36" fill="{BLACK}" {p.S}/><circle cx="{x}" cy="-30" r="14" fill="{STEEL}"/>' for x in (-130, 150)) + "</g>"


# "But it shows how far the idea has travelled."
def travelled(c, sh, t0, t1):
    bg(sh, "desk")
    pic(c, sh, t0, "th_ext", "Tottenham, north London", 960, 500, 1300, 650, 1.5)


# "You can see the scale of the club’s commercial operations in its accounts."
def accounts(c, sh, t0, t1):
    bg(sh, "desk")
    c.item(sh, rulebook("ACCOUNTS", "spurs", SPN, 470, 620), 800, 540, 1, None, rot=-4)
    c.item(sh, calculator(1.0), 1380, 560, 1, t0 + .9, "pop", rot=6)
    printed(c, sh, W(c, "twenty twenty-four", t0) - .1, "2024–25", 300, 190, 54, "pill")


# "In the 2024–25 season, Tottenham’s match receipts were £126.5 million." / "Its commercial revenues and other income," / "which include stadium events, visitor attractions and conferences," / "reached £277.1 million."
def receipts(c, sh, t0, t1, both=False):
    bg(sh)
    printed(c, sh, t0, "2024–25", 250, 140, 48, "pill")
    sh.add(rect(330, 900, 1260, 14, INK, 0, 7))
    tm, ta = (None, t0) if both else (W(c, "match receipts", t0), W(c, "£126", t0))
    solid(c, sh, 620, 900, 300, 285, SPN, tm and tm - .2)
    c.item(sh, ticket("MATCH", 250, 150, CREAM, g(p.football(30), -30, 30)), 620, 510, 1, tm and tm + .1, "pop")
    printed(c, sh, ta - .1, "£126.5m", 620, 760, 54, "card")


def receipts2(c, sh, t0, t1):
    receipts(c, sh, t0, t1, True)
    tr = W(c, "£277", t0)
    solid(c, sh, 1240, 900, 300, 624, BRICK, t0 + .1)
    pen(c, sh, tr - .1, "£277.1m", 1240, 190, 150, INK, sfx="scribble")


def others(c, sh, t0, t1):
    bg(sh, "wall")
    te, tv_, tc = W(c, "stadium events", t0), W(c, "visitor", t0), W(c, "conferences", t0)
    c.item(sh, g(speaker(190, 360), -190, 0) + guitar(1.15, BRICK), 480, 900, 1, te - .15 if te > t0 + .4 else None, "up")
    c.item(sh, g(cockerel(1.5), 0, 0) + path("M-170 20 Q0 -40 170 20 V120 H-170 Z", STEEL, 6), 980, 830, 1, tv_ - .15, "up")
    c.item(sh, rect(-120, -260, 240, 30, DARKWOOD, 5, 4) + path("M-96 -230 H96 L70 0 H-70 Z", "#A9794B", 6) + g(mic(.62, 130), 0, -256), 1480, 900, 1, tc - .15, "up")


# "It’s worth being careful with concert money, though."
def careful(c, sh, t0, t1):
    bg(sh, "wall")
    c.item(sh, caution(1.5), 720, 980, 1, None)
    c.item(sh, ticket("LIVE TONIGHT", 560, 260, "#E9A99A", g(guitar(.5), -60, 62, 1, 50)), 1290, 560, 1, t0 + .7, "pop", rot=6)


# "When a global star sells out a stadium," / "the club doesn’t necessarily receive all that ticket revenue."
def sells_out(c, sh, t0, t1):
    f = concert(sh)
    a = char(c, sh, 960, 850, .95, STAR, 1, "hold", "open", t0, t1, 5)
    sh.add(g(mic(1.0, 210), 990, 850))
    sh.add(f)
    printed(c, sh, W(c, "sells out", t0) - .1, "SOLD OUT", 960, 60, 54, "red")


def not_all(c, sh, t0, t1):
    bg(sh, "wall")
    tn = W(c, "doesn’t", t0)
    for k, (x, svg, lab) in enumerate(((420, None, ""), (960, None, ""), (1500, None, ""))):
        pass
    c.item(sh, badge("spurs", 230), 1500, 620, 1, None)
    a = char(c, sh, 380, 1000, 1.25, STAR, 1, "rest", "smile", t0, t1, 2)
    b = char(c, sh, 720, 1000, 1.25, PROMO, 1, "rest", "smile", t0, t1, 3)
    for k in range(9):
        i = c.item(sh, coin(40), 1110 + (k % 3) * 88 - 88, 380 + (k // 3) * 88 - 88, 1, None)
        g_ = 0 if k < 4 else 1 if k < 7 else 2
        hx, hy = 1110 + (k % 3) * 88 - 88, 380 + (k // 3) * 88 - 88
        gx, gy = ((300 + (k % 4) * 60, 1000), (650 + (k - 4) * 60, 1000), (1470 + (k - 7) * 62, 850))[g_]
        slide(c, i, tn + k * .16, .8, 0, 0, gx - hx, gy - hy)


# "Promoters and performers have their own commercial arrangements."
def arrangements(c, sh, t0, t1):
    bg(sh, "wall")
    a = char(c, sh, 560, 1000, 1.35, PROMO, 1, "point", "smile", t0, t1, 3)
    b = char(c, sh, 1360, 1000, 1.35, STAR, -1, "rest", "smile", t0, t1, 2)
    sh.add(rect(660, 780, 600, 30, DARKWOOD, 5, 4) + rect(700, 810, 30, 250, DARKWOOD, 5) + rect(1190, 810, 30, 250, DARKWOOD, 5))
    c.item(sh, sheet(150, 190, "", 5, seal=RED), 960, 680, 1, t0 + .4, "drop", rot=-4)
    b.pose(t0 + 1.6, "shake~")


# "Depending on the agreement, the club might earn a fee for hiring out the venue," / "alongside income from food, drink and hospitality."
def fee(c, sh, t0, t1):
    spurs_walk(sh)
    c.item(sh, spurs(.8), 960, 826, 1, None)
    a = char(c, sh, 420, 1040, 1.25, SPEX, 1, "present", "smile", t0, t1, 2)
    b = char(c, sh, 1540, 1040, 1.25, PROMO, -1, "rest", "smile", t0, t1, 4)
    tf = W(c, "fee", t0)
    hx, hy = hand_xy(420, 1040, 1.25, "present")
    i = c.item(sh, key(.95), hx + 10, hy - 10, 1, None)
    slide(c, i, tf - .5, 1.1, 0, 0, 690, 30)
    b.pose(tf + .2, "present")
    for k in range(3):
        j = c.item(sh, coin(40), 1400, 690, 1, tf + .7 + k * .15, "pop")
        slide(c, j, tf + .9 + k * .15, .9, 0, 0, -760 - k * 60, 20 + k * 14)


def food_drink(c, sh, t0, t1):
    bg(sh, "wall")
    sh.add(rect(0, 800, 1920, 280, "#B98B5A", 5))
    tf, td, th = W(c, "food,", t0), W(c, "drink", t0), W(c, "hospitality", t0)
    c.item(sh, burger(2.3), 420, 860, 1, None if tf < t0 + .5 else tf - .15, "pop")
    c.item(sh, pint(2.3), 920, 860, 1, td - .15, "pop")
    c.item(sh, dinner(0, 0, 2.3), 1400, 860, 1, th - .15, "pop")
