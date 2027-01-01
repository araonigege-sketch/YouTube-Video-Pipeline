"""Part 5: selling a match to someone who isn't there."""
from clubs import *


def oldtv(inner=""):
    """A wooden television set on legs (origin = floor)."""
    return path("M-120 -60 L-150 0 M120 -60 L150 0", stroke=DARKWOOD, sw=14) + rect(-230, -400, 460, 346, "#8A5F3C", 7, 22) + rect(-200, -372, 330, 286, "#CFE0DC", 6, 40) + inner + "".join(circ(178, y, 19, BRASS, 4) for y in (-330, -270)) + "".join(line(154, -210 + k * 22, 202, -210 + k * 22, INK, 4) for k in range(5)) + path("M0 -400 L-90 -520 M0 -400 L90 -520", sw=8) + circ(-90, -520, 9, INK, 0) + circ(90, -520, 9, INK, 0)


# "Which brings us to perhaps the greatest commercial invention in football history."
def invention(c, sh, t0, t1):
    bg(sh, "wall")
    sh.add(rect(680, 800, 560, 290, CREAM, 6, 8) + rect(650, 776, 620, 40, DARKWOOD, 6, 8))
    c.item(sh, oldtv(), 960, 778, 1, None)
    i = c.item(sh, g(p.football(52)), 925, 548, 1, t0 + .4, "pop")
    for x in (420, 1500):
        sh.add(velvet(x - 150 if x < 900 else x - 60, x + 60 if x < 900 else x + 150, 1010, 230))
    for k in range(3):
        c.item(sh, line(0, 0, 0, -60, MUSTARD, 12), 960 + (k - 1) * 260, 200 + abs(k - 1) * 46, 1, W(c, "greatest", t0) + k * .1, "pop", rot=(k - 1) * 34)


# "Selling a match to someone who isn’t there."
def notthere(c, sh, t0, t1):
    split_floor(sh, "#B7D0A8", "#33465A", 960) if False else None
    sh.surface = "paper"
    sh.add(rect(0, 0, 960, 1080, "#CFE0DC", 0) + rect(0, 760, 960, 320, "#8DB183", 5) + rect(960, 0, 960, 1080, "#33465A", 0) + rect(960, 820, 960, 260, "#263749", 5) + rect(952, 0, 16, 1080, CREAM, 0))
    c.item(sh, tvcam(1.5), 360, 980, 1, None)
    i = c.item(sh, p.football(40), 720, 900, 1, None)
    slide(c, i, t0 + .1, 1.6, 0, 0, 120, -120, ease="sine.inOut")
    sh.add(rect(1290, 520, 20, 0, INK, 0))
    a = seated(c, sh, {**FAN_AR, "scarf": None, "shirt": "#7FA6A0"}, 1190, 800, 1.25, t0, t1, 1020, 3, 1, "hold", "smile", "#8A5F3C")
    c.item(sh, rect(-150, -100, 300, 200, BLACK, 6, 12) + rect(-132, -82, 264, 164, "#F6E7B0", 0, 4) + g(pitch_tv(264, 164)), 1660, 600, 1, W(c, "someone", t0) - .1, "fade")
    sh.add(rect(1540, 704, 240, 120, DARKWOOD, 5, 6))
    a.feel(W(c, "isn’t", t0), "happy")


def tvcam(s=1.0):
    """A broadcast camera on its tripod (lens to the right)."""
    return g(path("M0 -240 L-110 0 M0 -240 L110 0 M0 -240 V-10", sw=16) + rect(-130, -400, 230, 150, INK2, 6, 12) + rect(100, -360, 80, 72, BLACK, 5, 6) + rect(180, -374, 24, 100, BLACK, 5, 4) + rect(-196, -384, 66, 50, BLACK, 5, 6) + rect(-90, -438, 130, 38, STEEL2, 5, 6) + circ(70, -376, 10, RED, 3), s=s)


# "Without television, once your 40,000 seats are full, you’ve hit your limit."
def full40(c, sh, t0, t1):
    bg(sh)
    tl = W(c, "limit", t0)
    sh.add(rect(660, 250, 600, 650, WHITE, 7, 10))
    level(c, sh, 960, 896, 586, 60, 640, t0 + .1, 2.2, MUSTARD)
    sh.add(rect(660, 250, 600, 650, "none", 7, 10))
    c.item(sh, line(-420, 0, 420, 0, RED, 12), 960, 250, 1, tl - .2, "grow")
    for k in range(4):
        sh.add(line(1262, 900 - k * 162, 1300, 900 - k * 162, INK, 6) + T(("0", "10,000", "20,000", "30,000")[k], 1320, 914 - k * 162, 36, anchor="start"))
    printed(c, sh, tl - .1, "40,000", 1480, 250, 64, "red")
    c.item(sh, g(fold(INK2, 1.4)), 440, 900, 1, None)
    c.item(sh, g(tv(250, 150, pitch_tv(250, 150))), 440, 500, 1, None)
    c.item(sh, cross(84), 440, 500, 1, t0 + .3, "pop")
    printed(c, sh, W(c, "seats are", t0) - .1, "FULL", 440, 740, 50, "pill")


def _tvs(c, sh, nx, ny, w, h, gx, gy, t, y0=0, step=.02, lab=""):
    x0 = 960 - (nx - 1) * gx / 2
    yy = 480 + y0 - (ny - 1) * gy / 2
    k = 0
    for r_ in range(ny):
        for q in range(nx):
            c.item(sh, rect(-w / 2 - 6, -h / 2 - 6, w + 12, h + 12, BLACK, 0, 5) + rect(-w / 2, -h / 2, w, h, "#7FB07A", 0, 2) + line(0, -h / 2, 0, h / 2, WHITE, 2), x0 + q * gx, yy + r_ * gy, 1, None if k == 0 else t + k * step, "pop", .2)
            k += 1


# "With television, another million people can watch."
def million(c, sh, t0, t1):
    bg(sh, "wall")
    c.item(sh, tv(820, 470, pitch_tv(820, 470)), 960, 430, 1, None)
    i = c.item(sh, p.football(34), 960, 430, 1, None)
    slide(c, i, t0, 2.6, -280, 80, 300, -90, ease="sine.inOut")
    sh.add(busts(300, 1100, 7, 220, 1.5, seed=5))
    printed(c, sh, W(c, "million", t0) - .1, "1 MILLION", 960, 800, 60, "card") if False else printed(c, sh, W(c, "million", t0) - .1, "1 MILLION", 1660, 190, 56, "card")


# "Then ten million."
def ten_m(c, sh, t0, t1):
    bg(sh)
    _tvs(c, sh, 5, 2, 260, 156, 330, 240, t0 - .1, 0, .05)
    printed(c, sh, W(c, "ten", t0) - .05, "10 MILLION", 960, 900, 70, "card")


# "Then a hundred million. And nobody has to build another seat."
def hundred_m(c, sh, t0, t1):
    bg(sh)
    _tvs(c, sh, 20, 5, 62, 40, 88, 120 if False else 76, t0 - .2, -60, .008) if False else _tvs(c, sh, 20, 5, 70, 44, 88, 128, t0 - .15, -50, .01)
    printed(c, sh, W(c, "hundred", t0) - .05, "100 MILLION", 960, 920, 84, "card")


# "And nobody has to build another seat."
def noseat(c, sh, t0, t1):
    bg(sh, "wall")
    a = char(c, sh, 620, 1010, 1.4, builder("bald", "#B98A62"), 1, "cross", "smile", t0, t1, 3)
    sh.add(g(hardhat(1.35), 620, 1010 - 428 * 1.4))
    c.item(sh, g(fold(INK2, 2.6)), 1240, 1000, 1, None)
    c.item(sh, g(hammer(), 0, 0), 980, 990, 1, t0 + .5, "pop")
    a.look_at(t0 + .4, 1, .2)
    a.nod(t0 + 1.4)


def hammer():
    return rect(-14, -150, 28, 150, DARKWOOD, 5, 8) + rect(-60, -196, 120, 50, STEEL2, 5, 8)


# "Clubs don’t usually collect that money from viewers directly."
def notdirect(c, sh, t0, t1):
    bg(sh)
    a = char(c, sh, 380, 980, 1.3, VIEWER, 1, "present", "smile", t0, t1, 3)
    b = char(c, sh, 1540, 980, 1.3, YOU, -1, "present", "smile", t0, t1, 2)
    stroke(c, sh, t0 + .3, "M640 700 H1280", .7, INK2, 10)
    c.item(sh, cross(70), 960, 700, 1, W(c, "directly", t0) - .3, "pop")
    c.item(sh, coin(44), 620, 640, 1, t0 + .1, "pop")


# "Broadcasters buy the rights, hoping to earn it back through subscriptions and advertising."
def rights(c, sh, t0, t1):
    bg(sh, "wall")
    b = char(c, sh, 460, 1010, 1.4, TVEXEC, 1, "holdup", "smile", t0, t1, 2)
    hx, hy = hand_xy(460, 1010, 1.4, "holdup")
    c.item(sh, folder("RIGHTS", MUSTARD, 260, 190), hx + 90, hy - 60, 1, None)
    c.item(sh, phone(rect(-50, -96, 100, 188, WHITE, 0, 6) + T("£", 0, -10, 90, MONEY) + rect(-34, 30, 68, 30, MONEY, 3, 8), 1.9), 1130, 560, 1, W(c, "subscriptions", t0) - .15, "up")
    c.item(sh, rect(-210, -130, 420, 260, CREAM, 6, 8) + tyre(.62) if False else rect(-210, -130, 420, 260, CREAM, 6, 8) + T("YOUR AD", 0, -10, 62) + T("HERE", 0, 66, 62), 1560, 560, 1, W(c, "advertising", t0) - .15, "up")
    printed(c, sh, W(c, "subscriptions", t0) - .05, "SUBSCRIPTIONS", 1110, 850, 40, "tag")
    printed(c, sh, W(c, "advertising", t0) - .05, "ADVERTISING", 1560, 850, 40, "tag")


# "The league then shares the money among its clubs."
def shares(c, sh, t0, t1):
    bg(sh)
    a = char(c, sh, 960, 800, 1.15, PLM, 0, "shrug", "smile", t0, t1, 2)
    sh.add(rect(620, 620, 680, 30, DARKWOOD, 5, 6) + rect(650, 650, 620, 170, "#B98B5A", 5))
    for k in range(6):
        x = 290 + k * 268
        c.item(sh, gshield(GCOLS[k], 120), x, 960, 1, None)
        i = c.item(sh, bundle(2, 190), x, 880, 1, t0 + .3 + k * .2, "fade", .05)
        slide(c, i, t0 + .3 + k * .2, .45, 960 - x, -270, 0, 0)


# "And broadcasters pay extraordinary sums"
def sums_(c, sh, t0, t1):
    bg(sh, "wall")
    a = char(c, sh, 500, 1010, 1.4, TVEXEC, 1, "rest", "smile", t0, t1, 2)
    sh.add(g(barrow(1.7), 1160, 1010))
    for k in range(11):
        c.item(sh, bundle(1, 230), 1150 + ((k % 3) - 1) * 150 + (k // 3) * 20, 720 - (k // 3) * 32, 1, None if k < 2 else t0 + k * .12, "down", .35)


def barrow(s=1.0):
    return g(path("M-180 -170 H190 L130 -60 H-120 Z", MONEY, 6) + path("M-120 -60 L-90 0 M-180 -150 H-330", sw=13) + circ(150, -32, 34, BLACK), s=s)


# "because football does something very useful for a subscription business."
def useful(c, sh, t0, t1):
    bg(sh)
    c.item(sh, rect(-430, -270, 860, 540, WHITE, 7, 28) + T("MY SUBSCRIPTION", 0, -160, 58) + rect(-280, -20, 560, 150, "#D7DAD6", 6, 30) + T("CANCEL", 0, 82, 76, GREY), 960, 540, 1, None)
    c.item(sh, g(p.football(150)), 960, 590, 1, W(c, "useful", t0) - .3, "drop")


# "It gives people a reason to keep paying."
def reason(c, sh, t0, t1):
    bg(sh, "wall")
    a = char(c, sh, 560, 1010, 1.4, VIEWER, 1, "hold", "flat", t0, t1, 3)
    hx, hy = hand_xy(560, 1010, 1.4, "hold")
    c.item(sh, phone(rect(-50, -96, 100, 188, WHITE, 0, 6), 1.0), 560, hy - 40, 1, None)
    a.look_at(t0 + .1, 0, 1)
    c.item(sh, tv(620, 360, pitch_tv(620, 360)), 1360, 480, 1, None)
    i = c.item(sh, p.football(30), 1360, 480, 1, None)
    slide(c, i, t0, 1.3, -230, 60, 220, -40, ease="sine.inOut")
    sh.add(rect(1000, 710, 720, 90, DARKWOOD, 5, 8))
    a.look_at(W(c, "reason", t0), 1, -.2)
    a.feel(W(c, "reason", t0) + .1, "happy")


# "You might finish a television series in a weekend."
def weekend(c, sh, t0, t1):
    den(sh, True, "#B9CBC9")
    b, f = sofa(480, 1110, 620)
    sh.add(b)
    a = char(c, sh, 430, 1110, 1.25, VIEWER, 1, "rest", "flat", t0, t1, 3)
    sh.add(f)
    sh.add(rect(1010, 800, 760, 130, DARKWOOD, 5, 8))
    c.item(sh, tv(700, 410, rect(-350, -205, 700, 410, "#22282C", 0) + T("THE END", 0, 24, 92, WHITE)), 1390, 530, 1, None)
    a.pose(t0 + 1.5, "shrug")


# "Your football club gives you a reason to watch next Saturday,"
def saturday(c, sh, t0, t1):
    den(sh, False)
    b, f = sofa(480, 1110, 620)
    sh.add(b)
    a = char(c, sh, 430, 1110, 1.25, VIEWER, 1, "rest", "smile", t0, t1, 3)
    sh.add(f)
    sh.add(rect(1010, 800, 760, 130, DARKWOOD, 5, 8))
    c.item(sh, tv(700, 410, pitch_tv(700, 410)), 1390, 530, 1, None)
    i = c.item(sh, p.football(32), 1390, 530, 1, None)
    slide(c, i, t0, 2.8, -270, 70, 250, -60, ease="sine.inOut")
    a.pose(W(c, "Saturday", t0) - .1, "celebrate").feel(W(c, "Saturday", t0) - .1, "happy")


# "and the Saturday after that, for most of the year."
def allyear(c, sh, t0, t1):
    bg(sh, "cork")
    mo = ("AUG", "SEP", "OCT", "NOV", "DEC", "JAN", "FEB", "MAR", "APR", "MAY")
    for k, m in enumerate(mo):
        x, y = 270 + (k % 5) * 345, 310 + (k // 5) * 440
        c.item(sh, rect(-140, -180, 280, 360, WHITE, 5, 8) + rect(-140, -180, 280, 80, RED, 5, 8) + T(m, 0, -122, 50, WHITE) + "".join(g(p.football(33), (-54, 54)[q % 2], -36 + (q // 2) * 110) for q in range(4)), x, y, 1, None if k < 2 else t0 + .05 + k * .2, "pop", .3)


# "Broadcasting accounted for around 38% of the combined revenue of those 20 highest-revenue clubs."
def b38(c, sh, t0, t1):
    bg(sh)
    tp = W(c, "38%", t0)
    for k in range(100):
        x, y = 210 + (k % 10) * 92, 190 + (k // 10) * 76
        sh.add(g(rect(-34, -24, 68, 48, "#D9D9CE", 4, 4), x, y))
        if k >= 62:
            pass
        if k < 38:
            c.item(sh, rect(-34, -24, 68, 48, MUSTARD, 4, 4) + line(0, -24, 0, 24, WHITE, 3), x, y, 1, t0 + .2 + k * .045, "fade", .1)
    pen(c, sh, tp - .1, "38%", 1480, 580, 240, INK, sfx="scribble")
    printed(c, sh, t0 + .1, "BROADCASTING", 1480, 350, 52, "tag")


def b38b(c, sh, t0, t1):
    bg(sh, "desk")
    c.item(sh, rect(-800, -110, 1600, 220, CREAM, 7, 12), 960, 560, 1, None)
    c.item(sh, rect(0, -110, 1600 * .19, 220, MUSTARD, 7, 12) + T("19%", 1600 * .095, 26, 70), 160, 560, 1, None)
    c.item(sh, rect(0, -110, 1600 * .38, 220, "#7FA6C4", 7, 0) + T("38%", 1600 * .19, 26, 84), 160 + 1600 * .19, 560, 1, t0 + .05, "fade")
    c.item(sh, T("?", 0, 0, 130), 160 + 1600 * .785, 600, 1, t0 + 1.2, "pop")
    printed(c, sh, t0 + 2.3, "20 HIGHEST-REVENUE CLUBS", 960, 780, 44, "tag")
    printed(c, sh, t0 + .3, "MATCHDAY", 160 + 1600 * .095, 380, 40, "card")
    printed(c, sh, t0 + .6, "BROADCASTING", 160 + 1600 * .38, 380, 40, "card")
