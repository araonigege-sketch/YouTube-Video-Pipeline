"""Part 7: two seats, one pitch; and what the finished Camp Nou is meant to hold."""
from stadia import *
from a2 import person_back


# "The financial value of a stadium isn’t just about how many people it holds."
def how_many(c, sh, t0, t1):
    PL.pitch(sh, False, "", INK2, 1.0, seed=5)
    a = char(c, sh, 960, 1020, 1.25, SPEX, 0, "rest", "flat", t0, t1, 3)
    a.pose(t0 + .8, "think")
    b = c.item(sh, p.football(34), 250, 1000, 1, None)
    slide(c, b, t0 + .6, min(3.4, t1 - t0 - .8), 0, 0, 560, 0, ease="sine.out")


# "Two seats overlooking the same pitch can produce dramatically different amounts of money."
def two_seats(c, sh, t0, t1):
    bg(sh, "wall")
    td = W(c, "dramatically", t0)
    sh.add(iso(grass(820, 420), 1040, 330) if False else "")
    c.item(sh, fold(BLAU, 1.9), 560, 860, 1, None)
    c.item(sh, vseat(GRANA, 1.55), 1320, 860, 1, None)
    c.item(sh, iso(grass(900, 360)), 980, 240, 1, None)
    for k in range(2):
        c.item(sh, coin(40, "€"), 770, 820 - k * 26, 1, td + k * .1, "down")
    for k in range(18):
        c.item(sh, coin(40, "€"), 1640, 820 - k * 26, 1, td + .2 + k * .06, "down")


# "One gets you into the match."
def one_gets(c, sh, t0, t1):
    """A moment: an ordinary seat on a wet night, and a happy supporter in it."""
    PL.pitch(sh, True, "", BLAU, 1.0, seed=6)
    sh.add(rect(0, 900, 1920, 180, "#B9B3A4", 6))
    for k in range(5):
        sh.add(g(fold(BLAU, 1.5), 240 + k * 360, 1010))
    a = char(c, sh, 960, 1060, 1.35, FANB, 0, "rest", "smile", t0, t1, 3)
    a.pose(t0 + .5, "celebrate")
    rain(c, sh, t0, t1, 40, 3, "#BFD3DC")


# "The other might come with a private entrance," / "a restaurant," / "a parking space" / "and a room full of people worth doing business with."
def private(c, sh, t0, t1):
    bg(sh, "wall")
    tp, tk = W(c, "private", t0), W(c, "parking", t0)
    sh.add(rect(880, 940, 220, 140, GRANA, 5) + path("M860 1080 L900 830 H1080 L1120 1080 Z", GRANA, 5))
    sh.add(g(door_(260, 520, DARKWOOD, g(sign("PRIVATE", 250, 70, MUSTARD, INK, 40), 0, -600)), 990, 820))
    a = char(c, sh, 1330, 1000, 1.3, WAITER, -1, "present", "smile", t0, t1, 4)
    b = char(c, sh, 420, 1030, 1.35, VIP, 1, "rest", "smile", t0, t1, 3)
    b.walk(t0 + .1, t1, 760)


def restaurant(c, sh, t0, t1):
    lounge(sh)
    b = char(c, sh, 700, 940, 1.2, VIP, 1, "rest", "smile", t0, t1, 3)
    d = char(c, sh, 1220, 940, 1.2, VIPK, -1, "rest", "smile", t0, t1, 4)
    sh.add(round_table(960, 800, 620))
    c.item(sh, dinner(0, 0, 1.0), 760, 806, 1, None)
    c.item(sh, dinner(0, 0, 1.0), 1060, 806, 1, None)


def parking_(c, sh, t0, t1):
    bg(sh, "sky", horizon=700)
    sh.add(rect(0, 700, 1920, 380, "#8C959A", 0) + line(0, 700, 1920, 700, INK, 5) + "".join(path(f"M{x} 720 L{x - 90} 1080", stroke=WHITE, sw=14) for x in (500, 980, 1460)))
    c.item(sh, parking(1.6), 300, 820, 1, None)
    i = c.item(sh, car(1.5), 1120, 960, 1, None, bleed=True)
    slide(c, i, t0 - .1, 1.2, 1200, 0, 0, 0, ease="power3.out")


def car(s=1.0, col=BLAU):
    return g(path("M-210 -40 Q-214 -96 -140 -104 L-70 -168 H70 L140 -104 Q210 -98 210 -40 Z", col, 6) + path("M-112 -106 L-58 -150 H-6 V-106 Z M14 -106 V-150 H62 L108 -106 Z", "#CFE0E4", 5) + "".join(f'<circle cx="{x}" cy="-36" r="38" fill="{BLACK}" {p.S}/><circle cx="{x}" cy="-36" r="15" fill="{STEEL}"/>' for x in (-122, 122)), s=s)


def business(c, sh, t0, t1):
    lounge(sh)
    for k, (x, lk, f, pz) in enumerate(((330, INV2, 1, "rest"), (620, VIP, 1, "shake"), (990, INV3, -1, "shake~"), (1330, VIPK, 1, "rest"), (1620, OWNER, -1, "present~"))):
        a = char(c, sh, x, 1010, 1.25, lk, f, pz, "smile", t0, t1, 5 + k)
        if k > 2:
            a.enter(t0 + .3 + (k - 3) * .3, "right", .5)


# "When the Camp Nou is finished, it’s expected to have around 9,400 VIP and hospitality places," / "more than three times as many as the old stadium."
def nine4(c, sh, t0, t1):
    bg(sh, "sky", horizon=860)
    t9 = W(c, "9,400", t0)
    c.item(sh, campnou(1.0, works=False, roof=True), 960, 900, 1, None)
    pen(c, sh, t9 - .15, "9,400", 960, 230, 190, INK, sfx="scribble")
    printed(c, sh, W(c, "VIP", t0) - .1, "VIP PLACES", 960, 985, 54, "tag")


def three_times(c, sh, t0, t1):
    bg(sh, "wall")
    tm = W(c, "three times", t0)
    for k, (x, lab, n) in enumerate(((560, "OLD STADIUM", 1), (1300, "NEW STADIUM", 3))):
        printed(c, sh, t0 + .1 if k == 0 else tm - .2, lab, x, 980, 46, "card")
        for q in range(n):
            c.item(sh, rect(-190, -200, 380, 190, "#F3E2B8", 6, 8) + "".join(g(person_back((GRANA, BLAU, INK2)[(q + j) % 3], ("#5A4632", "#22282C", "#B9B4A8")[j]), -110 + j * 110, -14, .52) for j in range(3)), x, 900 - q * 200, 1, None if k == 0 else tm - .2 + q * .25, "drop")


# "By September 2026, Barcelona had already sold nearly 5,000 of them," / "with more than €380 million committed across contracts of different lengths."
def sold5(c, sh, t0, t1):
    bg(sh)
    t5, t3 = W(c, "5,000", t0), W(c, "€380", t0)
    printed(c, sh, t0 + .2, "SEPTEMBER 2026", 330, 130, 46, "pill")
    n, done = 94, 49
    q = []
    for r_ in range(4):
        rx, ry = 380 + r_ * 92, 205 + r_ * 66
        m = (18, 22, 26, 28)[r_]
        q += [(960 + rx * math.cos(2 * math.pi * k / m + r_ * .1), 590 + ry * math.sin(2 * math.pi * k / m + r_ * .1)) for k in range(m)]
    sh.add(g(grass(520, 250), 960, 590))
    sh.add("".join(rect(round(x - 17), round(y - 17), 34, 34, WHITE, 4, 8) for x, y in q))
    o = sorted(q, key=lambda v: (v[0] - 960))[:done]
    for k in range(7):
        c.item(sh, "".join(rect(round(x - 17), round(y - 17), 34, 34, GRANA, 4, 8) for x, y in o[k * 7:k * 7 + 7]), 0, 0, 1, t5 - .7 + k * .13, "fade", .15)
    printed(c, sh, t5 - .1, "NEARLY 5,000 SOLD", 1480, 130, 50, "tag")
    printed(c, sh, t3 - .1, "€380 MILLION", 960, 590, 58, "card")
    printed(c, sh, W(c, "contracts of", t0), "15 YEARS", 230, 980, 46, "card")
    printed(c, sh, W(c, "different", t0), "30 YEARS", 1690, 980, 46, "card")


# "Every suite and box had been sold."
def boxes(c, sh, t0, t1):
    bg(sh, "wall")
    sh.add(rect(90, 220, 1740, 560, "#C9CFD2", 6, 10) + rect(90, 780, 1740, 60, INK2, 5))
    for k in range(5):
        x = 270 + k * 345
        sh.add(rect(x - 145, 280, 290, 400, "#F3E2B8", 6, 6) + rect(x - 145, 610, 290, 70, "#8E6A48", 5) + PL.lamp(x, 280, 60, glow=False) + "".join(g(fold(GRANA, .7), x + d, 700) for d in (-80, 0, 80)))
        c.item(sh, sign("SOLD", 200, 76, BRICK, WHITE, 44), x, 470, 1, t0 + .2 + k * .25, "pop", rot=-4)


# "Then the club tried something new."
def unveil(c, sh, t0, t1):
    bg(sh, "wall")
    a = char(c, sh, 500, 1000, 1.4, BEX, 1, "point", "smile", t0, t1, 3)
    c.item(sh, rect(-230, 0, 460, 70, CREAM, 6, 6) + g(vseat(GRANA, 1.7), 0, 0), 1180, 900, 1, None)
    i = c.item(sh, path("M-250 76 Q-240 -300 -130 -410 Q0 -450 130 -410 Q240 -300 250 76 Q200 40 150 76 Q90 40 40 76 Q-20 40 -80 76 Q-150 40 -250 76 Z", BLAU, 6) + "".join(path(f"M{x} -370 Q{x * 1.3:.0f} -140 {x * 1.5:.0f} 50", sw=4) for x in (-90, 0, 90)), 1180, 900, 1, None, bleed=True)
    slide(c, i, t0 + .9, .8, 0, 0, 60, -1100, ease="power2.in")
