"""Part 20: how certain each kind of money is, and why revenue is not profit."""
from clubs import *


# "Different markets create different opportunities."
def gardens(c, sh, t0, t1):
    bg(sh)
    for k, (plant_, col) in enumerate((("shirt", "#E9B7A4"), ("tv", "#BFD6DA"), ("boots", "#CDBDE0"))):
        x = 390 + k * 570
        sh.add(path(f"M{x - 150} 760 H{x + 150} L{x + 110} 980 H{x - 110} Z", "#C9804F", 7) + rect(x - 170, 720, 340, 56, "#D9905F", 7, 6))
        st = c.item(sh, path("M0 0 C-10 -110 12 -200 0 -300 M0 -120 C-70 -150 -90 -190 -96 -220 C-40 -220 -10 -180 0 -120 M0 -180 C60 -210 86 -240 92 -276 C40 -276 8 -240 0 -180", sw=12, stroke="#4F7F4E"), x, 718, 1, None if k == 0 else t0 + .15 + k * .25, "up")
        c.item(sh, (shirt(WXR, "", 1.1), g(minitv(210)), g(boots_(.95), 0, 50))[k], x, 380, 1, t0 + .3 + k * .35, "pop")


# "Each model also comes with different levels of certainty."
def certainty(c, sh, t0, t1):
    bg(sh, "wall")
    sh.add(rect(150, 860, 1620, 26, DARKWOOD, 6, 8))
    for r_ in range(5):
        for k in range(4):
            sh.add(rect(260 + k * 150 + (r_ % 2) * 40, 780 - r_ * 82, 142, 78, ("#C07F68", "#B97560")[(k + r_) % 2], 5, 3))
    cards = []
    for k, (x, y, r) in enumerate(((1180, 800, 18), (1260, 800, -18), (1380, 800, 18), (1460, 800, -18), (1320, 738, 90), (1280, 660, 18), (1360, 660, -18))):
        cards.append(c.item(sh, rect(-9, -66, 18, 132, WHITE, 5, 4), x, y - (0 if r != 90 else 0), 1, None, rot=r))
    td = W(c, "certainty", t0)
    for k, i in enumerate(cards):
        c.tween(i, td - .1 + k * .03, .45, "translate(0 0) rotate(0)", f"translate({(k - 3) * 26} {(20, 20, 20, 20, 90, 170, 170)[k]}) rotate({(70, -60, 64, -66, 4, 60, -72)[k]})", "power2.in")


# "A multi-year sponsorship is generally far more predictable than a cup run."
def multiyear(c, sh, t0, t1):
    bg(sh, "cork")
    for k in range(4):
        c.item(sh, rect(-95, -115, 190, 230, WHITE, 5, 6) + rect(-95, -115, 190, 60, RED, 5, 6) + T(f"YEAR {k + 1}", 0, -72, 38, WHITE) + g(bundle(3, 130), 0, 70), 260 + k * 215, 480, 1, None if k == 0 else t0 + .1 + k * .3, "pop")
    printed(c, sh, t0 + .4, "SPONSORSHIP", 585, 760, 52, "tag")
    tc = W(c, "a cup run", t0)
    c.item(sh, rect(-260, -250, 520, 500, WHITE, 6, 6) + g(cup(1.0), -50, 110) + T("?", 165, 60, 210, BRICK), 1480, 500, 1, tc - .25, "drop", rot=3)
    printed(c, sh, tc, "CUP RUN", 1480, 840, 52, "red")


# "Season-ticket income is easier to forecast"
def forecast(c, sh, t0, t1):
    bg(sh, "wall")
    c.item(sh, rect(-420, -260, 840, 520, INK2, 8, 34) + T("SEASON TICKET", 0, -90, 92, CREAM) + rect(-340, 20, 680, 130, MUSTARD, 6, 12) + T("PAID", 0, 118, 92), 960, 540, 1, None, rot=-3)
    c.item(sh, path("M-60 0 L-16 46 L70 -60", stroke=MONEY, sw=26), 1480, 540, 1, W(c, "easier", t0) - .1, "pop")


# "than what another club might one day offer for your midfielder."
def maycall(c, sh, t0, t1):
    bg(sh, "wall")
    sh.add(rect(1180, 800, 460, 280, DARKWOOD, 6, 6))
    a = char(c, sh, 640, 1010, 1.4, SMALL, 1, "think", "flat", t0, t1, 3)
    c.item(sh, telephone(), 1410, 800, 1.7, None)
    c.item(sh, T("?", 0, 0, 220, BRICK), 1410, 480, 1, W(c, "offer", t0) - .1, "pop")
    a.look_at(t0 + .3, 1, .3)
    a.feel(t0 + 1.4, "worried")


def telephone(s=1.0):
    return g(path("M-90 0 L-70 -80 H70 L90 0 Z", "#B8333B", 6) + circ(0, -36, 28, CREAM, 5) + circ(0, -36, 9, INK, 0) + path("M-110 -96 Q0 -150 110 -96 L96 -66 Q70 -84 52 -92 H-52 Q-70 -84 -96 -66 Z", "#9E2A31", 6), s=s)


# "And money from an owner, or from a bank, isn’t earned revenue at all."
def ownerbank(c, sh, t0, t1):
    bg(sh, "wall")
    a = char(c, sh, 360, 1010, 1.25, OWNER, 1, "present", "smile", t0, t1, 3)
    c.item(sh, g(sack("£", 1.15)), 600, 880, 1, t0 + .2, "pop")
    tb = W(c, "or from a bank", t0)
    c.item(sh, g(bank_front(.72, "BANK")), 1010, 1010, 1, tb - .1, "up")
    ti = W(c, "isn’t", t0)
    c.item(sh, rect(-250, -330, 500, 660, WHITE, 7, 8) + T("REVENUE", 0, -240, 72) + "".join(rect(-190, -170 + k * 90, 380 - 60 * (k % 2), 20, INK2, 0, 8, .35) for k in range(5)), 1560, 500, 1, None)
    printed(c, sh, ti - .05, "NOT REVENUE", 740, 260, 64, "red")


# "Earning money is also only half the job."
def halfjob(c, sh, t0, t1):
    bg(sh)
    c.item(sh, circ(0, 0, 300, "#E4DFD0", 7), 960, 540, 1, None)
    c.item(sh, path("M0 -300 A300 300 0 0 0 0 300 Z", MONEY, 7), 960, 540, 1, W(c, "half", t0) - .2, "fade")
    c.item(sh, T("EARN", 0, 0, 72, CREAM), 815, 566, 1, W(c, "half", t0) - .1, "pop")
    c.item(sh, T("SPEND", 0, 0, 62), 1108, 564, 1, W(c, "half", t0) + .5, "pop")


# "Premier League clubs brought in a record £6.8 billion"
def pl68(c, sh, t0, t1):
    bg(sh)
    c.item(sh, pl_badge(140), 480, 190, 1, None)
    for r_ in range(5):
        for k in range(5 - (r_ > 2)):
            c.item(sh, bundle(3, 176), 250 + k * 150 + (r_ % 2) * 30, 950 - r_ * 84, 1, None if r_ == 0 else t0 + .1 + (r_ * 5 + k) * .07, "down", .3)
    pen(c, sh, W(c, "£6.8", t0) - .1, "£6.8bn", 1400, 520, 230, INK, sfx="scribble")
    printed(c, sh, W(c, "record", t0) - .1, "A RECORD", 1400, 680, 50, "tag")


# "in the 2024 to 25 season,"
def season68(c, sh, t0, t1):
    bg(sh, "cork")
    c.item(sh, pl_badge(170), 960, 210, 1, None)
    for k, n in enumerate(("arsenal", "liverpool", "manutd", "chelsea", "brentford", "ipswich", "brighton", "newcastle")):
        c.item(sh, disc(n, 170), 480 + (k % 4) * 320, 500 + (k // 4) * 240, 1, t0 + .05 + k * .09, "pop", .25)
    printed(c, sh, t0 + .9, "2024–25", 960, 960, 56, "pill")


# "and still lost £948 million between them before tax."
def loss948(c, sh, t0, t1):
    bg(sh, "wall")
    sh.add(path("M360 380 H960 L900 880 H420 Z", STEEL, 8) + path("M420 380 C430 180 890 180 900 380", sw=14) + rect(340, 356, 640, 44, STEEL2, 7, 10))
    c.item(sh, circ(0, 0, 26, BLACK, 5), 900, 800, 1, None)
    for k in range(7):
        t = t0 + .1 + k * .42
        j = c.item(sh, coin(40), 905, 800, 1, t, "fade", .05)
        slide(c, j, t, .55, 0, 0, 200 + (k % 3) * 60, 190 - (k // 3) * 52, ease="power1.in")
    pen(c, sh, W(c, "£948", t0) - .1, "–£948m", 1480, 460, 200, BRICK, sfx="scribble")
    printed(c, sh, W(c, "before tax", t0) - .1, "BEFORE TAX", 1480, 610, 50, "tag")


# "A huge revenue figure doesn’t mean a huge profit."
def huge(c, sh, t0, t1):
    bg(sh)
    sh.add(rect(240, 920, 1440, 14, INK, 0, 7))
    c.item(sh, rect(-330, -640, 660, 640, MONEY, 8, 6) + T("REVENUE", 0, -290, 120, CREAM), 640, 920, 1, None)
    c.item(sh, rect(-130, -100, 260, 100, MUSTARD, 7, 6) + T("PROFIT", 0, -32, 54), 1400, 920, 1, W(c, "a huge profit", t0) - .15, "up")
