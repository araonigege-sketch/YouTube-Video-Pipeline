"""Part 10: selling a company the use of somebody else's love."""
from clubs import *


def bigshirt(s=1.0, col="#2F6F8E", front="", sleeve="", chest=""):
    """A large shirt front, centred; the sponsor spots are drawn on it."""
    d = "M-170 -400 Q0 -320 170 -400 L420 -290 L560 -40 L390 50 L330 -70 V430 H-330 V-70 L-390 50 L-560 -40 L-420 -290 Z"
    return g(path(d, col, 8) + path("M-170 -400 Q0 -320 170 -400 Q120 -250 0 -240 Q-120 -250 -170 -400 Z", WHITE, 7) + front + sleeve + chest, s=s)


# "Which is why the biggest clubs have worked so hard on income"
def workhard(c, sh, t0, t1):
    bg(sh, "wall")
    for k, lk in enumerate((YOU, TVEXEC2, BANKER)):
        x = 480 + k * 480
        a = char(c, sh, x, 920, 1.25, lk, 0, "rest", "smile", t0, t1, k)
        a.look_at(t0 + .2 + k * .2, 0, 1)
        a.nod(t0 + 1.4 + k * .5)
    sh.add(rect(150, 700, 1620, 40, DARKWOOD, 6, 8) + rect(190, 740, 1540, 350, "#B98B5A", 6))
    for k in range(3):
        c.item(sh, big_sheet(210, 250, 4), 480 + k * 480, 660, .9, None) if False else None
        c.item(sh, rect(-150, -14, 300, 14, INK, 0, 6) + rect(-120, -150, 240, 140, "#4E5D62", 5, 10) + circ(0, -80, 16, WHITE, 0), 480 + k * 480, 700, 1, None if k == 0 else t0 + .15 + k * .2, "up")
    for k in range(5):
        c.item(sh, bundle(2, 130), 250 + k * 355, 700, 1, t0 + .9 + k * .35, "down", .35)


# "that doesn’t depend entirely on the league table."
def notable(c, sh, t0, t1):
    bg(sh)
    b = []
    for k in range(6):
        b.append(c.item(sh, rect(-330, -50, 660, 100, WHITE, 5, 8) + T(str(k + 1), -270, 20, 54) + g(gshield(GCOLS[k], 62), -170, -2) + rect(-90, -9, 320 - k * 30, 18, INK2, 0, 9, .4), 560, 210 + k * 130, 1, None))
    slide(c, b[1], t0 + .3, .7, 0, 0, 0, 390)
    for q in (2, 3, 4):
        slide(c, b[q], t0 + .3, .7, 0, 0, 0, -130)
    sh.add(rect(1180, 850, 460, 20, INK, 0, 8))
    c.item(sh, bundle(5, 240), 1410, 850, 1, None)
    c.item(sh, bundle(5, 240), 1410, 740, 1, None)
    i = c.item(sh, umbrella_(), 1410, 560, 1, t0 + .6, "drop")


def umbrella_():
    seg = "".join(path(f"M{-270 + k * 135} 0 Q{-202 + k * 135} -46 {-135 + k * 135} 0 L0 -210 Z", (MUSTARD, CREAM)[k % 2], 5) for k in range(4))
    return path("M0 -210 V300", sw=12) + path("M-270 0 A270 210 0 0 1 270 0 Z", MUSTARD, 6) + seg + circ(0, -214, 9, INK, 0)


# "Look closely at a football shirt. There’s a company across the front, another on the sleeve, and a kit manufacturer’s logo on the chest."
def lookshirt(c, sh, t0, t1):
    bg(sh, "wall")
    c.item(sh, bigshirt(1.08), 960, 560, 1, None)
    ta = W(c, "across", t0)
    c.item(sh, rect(-250, -66, 500, 132, WHITE, 5, 10) + T("COMPANY", 0, 30, 84), 960, 620, 1, ta - .2, "pop")
    c.item(sh, circ(0, 0, 40, MUSTARD, 6) + line(28, 28, 78, 78, DARKWOOD, 18), 1560, 860, 1.5, t0 + .2, "up") if False else None


def lookshirt2(c, sh, t0, t1):
    bg(sh, "wall")
    c.item(sh, bigshirt(1.08, front=rect(-232, -6, 464, 122, WHITE, 5, 10) + T("COMPANY", 0, 82, 78)), 960, 560, 1, None)
    c.item(sh, rect(-80, -50, 160, 100, MUSTARD, 5, 10) + T("BANK", 0, 18, 50), 1462, 424, 1, t0 + .1, "pop", rot=28)
    c.item(sh, circ(0, 0, 48, WHITE, 5) + path("M-26 12 L0 -24 L26 12 Z", INK, 3), 812, 372, 1, W(c, "chest", t0) - .8, "pop")
    arrow(c, sh, t0 + .25, 1740, 250, 1570, 350, INK, 0, 10)
    ring(c, sh, W(c, "chest", t0) - .3, 812, 372, 84, 84, BRICK, 9)


# "The stadium might carry a company’s name. So might the training ground."
def namestad(c, sh, t0, t1):
    sky_scene(sh, 880)
    sh.add(g(stad(1050, INK2), 960, 882))
    c.item(sh, g(sign("COMPANY STADIUM", 860, 120, MUSTARD, INK, 74)), 960, 420, 1, W(c, "carry", t0) - .25, "drop")


def nametrain(c, sh, t0, t1):
    sky_scene(sh, 620, "#8DB183")
    sh.add(path("M140 1040 L460 680 H1460 L1780 1040 Z", stroke=WHITE, sw=9) + line(960, 680, 960, 1040, WHITE, 9))
    sh.add(rect(1180, 400, 560, 225, "#DDE3E5", 6) + rect(1160, 372, 600, 40, STEEL2, 6) + "".join(rect(1220 + k * 130, 470, 84, 90, GLASS, 5, 4) for k in range(4)))
    c.item(sh, rect(-330, -130, 660, 190, MUSTARD, 7, 10) + T("COMPANY", 0, -50, 66) + T("TRAINING GROUND", 0, 24, 56) + rect(-240, 60, 24, 190, DARKWOOD, 5) + rect(216, 60, 24, 190, DARKWOOD, 5), 520, 560, 1, t0 + .05, "up")
    a = player(c, sh, "blu", 1120, 980, .85, 1, "rest", "smile", 7, 1, t0, t1, 3)
    a.walk(t0, t1, 1480)


# "Every one of those represents a commercial opportunity."
def everyone(c, sh, t0, t1):
    bg(sh, "desk")
    for k, n in enumerate(("FRONT", "SLEEVE", "CHEST", "STADIUM", "TRAINING GROUND")):
        x, y = (420, 960, 1500, 690, 1230)[k], (360, 360, 360, 740, 740)[k]
        w = 470 if k != 4 else 500
        c.item(sh, price_tag(n if k != 4 else "TRAINING", 1.0, (MUSTARD, "#BFD6DA", CREAM, "#E9B7A4", "#CDBDE0")[k], 440), x, y, 1, None if k == 0 else t0 + .1 + k * .2, "pop", rot=(-4, 3, -3, 4, -4)[k])


# "And what those companies are buying is access to an audience."
def audience(c, sh, t0, t1):
    bg(sh, "wall")
    a = char(c, sh, 420, 1010, 1.35, PHONEX, 1, "holdup", "smile", t0, t1, 2)
    sh.add(rect(780, 200, 1000, 700, "#DCE3E3", 7, 10))
    r = random.Random(8)
    for r_ in range(4):
        for k in range(8):
            c.item(sh, busts(0, 0, 1, 1, .72, (WXR, "#5A6B78", WHITE, INK2, MUSTARD), r_ * 9 + k), 850 + k * 122, 366 + r_ * 172, 1, None if r_ == 0 and k < 3 else t0 + .1 + (r_ * 8 + k) * .05, "pop", .2)
    pen(c, sh, W(c, "audience", t0) - .1, "audience", 1280, 165, 150, INK, sfx="scribble")
    hx, hy = hand_xy(420, 1010, 1.35, "holdup")
    c.item(sh, key(1.2), hx + 130, hy - 20, 1, W(c, "access", t0) - .1, "pop")


# "Imagine you sell mobile phones."
def phones(c, sh, t0, t1):
    bg(sh, "wall")
    b = char(c, sh, 960, 900, 1.3, PHONEX, 0, "present", "smile", t0, t1, 2)
    sh.add(rect(230, 690, 1460, 34, DARKWOOD, 6, 8) + rect(270, 724, 1380, 370, INK2, 6))
    for k in range(6):
        x = (350, 540, 730, 1190, 1380, 1570)[k]
        c.item(sh, phone(rect(-50, -96, 100, 188, ("#BFD6DA", MUSTARD, "#E9B7A4", "#CDBDE0", "#9CC4C0", CREAM)[k], 0, 6), .95), x, 592, 1, None if k == 0 else t0 + .05 + k * .13, "up", .3)


# "You could buy advertising in dozens of countries, trying to persuade millions of strangers to notice your brand."
def dozens(c, sh, t0, t1):
    ct = ("london", "new_york", "sao", "lagos", "mumbai", "singapore", "tokyo", "sydney", "istanbul")
    g_ = world_map(c, sh, {}, [("london", a) for a in ct[1:]])
    for k, a in enumerate(ct):
        x, y = g_["points"][a]
        c.item(sh, rect(-5, -10, 10, 50, INK, 0) + rect(-66, -92, 132, 88, MUSTARD, 5, 5) + rect(-14, -84, 28, 54, BLACK, 0, 5) + rect(-10, -78, 20, 42, WHITE, 0, 2) + rect(-44, -22, 88, 8, INK, 0, 3), min(x, 1840), y - 30, 1, None if k < 2 else t0 + .1 + k * .2, "drop", .3)


def strangers(c, sh, t0, t1):
    sky_scene(sh, 850)
    sh.add(rect(600, 110, 720, 430, CREAM, 8, 8) + rect(640, 540, 26, 320, INK, 0) + rect(1254, 540, 26, 320, INK, 0) + g(phone(rect(-50, -96, 100, 188, "#BFD6DA", 0, 6), 1.55), 790, 325) + T("OUR PHONE", 1100, 300, 62) + T("BUY NOW", 1100, 380, 50, BRICK))
    for k in range(5):
        x = 20 + k * 390
        f = 1
        a = char(c, sh, x, 1040, 1.0, fan_in(k, ("#7FA6A0", "#8A7A52", "#5F7F8E", "#B98A62", "#7A8B6E")[k]), f, "rest", "flat", t0, t1, k)
        a.walk(t0, t1, x + f * 260)
        if k == 2:
            a.look_at(t0 + 2.2, 0, -1)
            a.feel(t0 + 2.4, "happy")
            c.item(sh, T("?", 0, 0, 110, INK), 960, 700, 1, t0 + 2.3, "pop") if False else None


# "Or you could put your name on the shirt of a team millions of people already choose to watch,"
def teamshirt(c, sh, t0, t1):
    bg(sh, "wall")
    c.item(sh, bigshirt(.86), 520, 560, 1, None)
    i = c.item(sh, rect(-232, -60, 464, 124, WHITE, 5, 10) + T("OUR PHONE", 0, 25, 68), 520, 610, .86, t0 + .55, "drop")
    for k in range(9):
        c.item(sh, minitv(200), 1230 + (k % 3) * 250, 300 + (k // 3) * 210, 1, W(c, "millions", t0) - .2 + k * .12, "pop", .25)


# "week after week, with real emotion."
def emotion(c, sh, t0, t1):
    PL.pitch(sh, True, "", INK2)
    look = dict(FAN_BL)
    for k, (x, lk) in enumerate(((430, FAN_BL), (800, GRAN), (1150, FAN_AR), (1500, KID))):
        s = 1.25 if k != 3 else .9
        a = bust(c, sh, lk, x, 1090, 1.45 if k != 3 else 1.2, t0, t1, k, 0, "celebrate" if k != 1 else "fistup", "grin")
        if k != 1:
            a.jump(t0 + .4 + k * .2)
            a.jump(t0 + 1.4 + k * .15)


# "That’s something ordinary advertising struggles to manufacture."
def machine(c, sh, t0, t1):
    bg(sh, "wall")
    sh.add(rect(460, 380, 640, 500, INK2, 8, 20) + rect(520, 440, 300, 150, CREAM, 6, 8) + T("AD", 670, 540, 84) + "".join(circ(890 + k * 70, 480, 22, (RED, MUSTARD, MONEY)[k], 5) for k in range(3)) + rect(880, 560, 160, 30, BLACK, 4, 6)
           + path("M560 380 L500 250 H760 L700 380 Z", STEEL2, 7) + rect(1090, 800, 660, 44, BLACK, 6, 22) + "".join(circ(1130 + k * 145, 822, 15, STEEL, 4) for k in range(5)) + rect(430, 880, 90, 130, INK, 0) + rect(1010, 880, 90, 130, INK, 0))
    heart = "M0 60 C-90 -10 -70 -90 -20 -80 C-6 -78 0 -64 0 -56 C0 -64 6 -78 20 -80 C70 -90 90 -10 0 60 Z"
    i = c.item(sh, path(heart, "#C9B7AE", 6) + path("M0 -56 L-14 -24 L12 -6 L-4 24", sw=6), 1130, 738, 1, t0 + .5, "fade", .1)
    c.tween(i, t0 + .6, 1.4, "translate(0 0) rotate(0)", "translate(420 0) rotate(0)", "none")
    c.tween(i, t0 + 2.1, .5, "translate(420 0) rotate(0)", "translate(430 26) rotate(70)", "power2.in")
    for k in range(3):
        j = c.item(sh, circ(0, 0, 26 + k * 8, "#DDE3E5", 4), 630, 220 - k * 10, 1, t0 + .2 + k * .55, "fade", .15)
        c.tween(j, t0 + .2 + k * .55, .9, "translate(0 0)", f"translate({-30 + k * 30} -130)", "power1.out")
        c.hide(j, t0 + 1.15 + k * .55)
