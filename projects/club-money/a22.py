"""Part 22: what is really for sale."""
from clubs import *


# "And perhaps that’s the real answer to how football clubs make money."
def answer(c, sh, t0, t1):
    bg(sh, "wall")
    stall(sh)
    for k in range(5):
        c.item(sh, dome(1.05), 340 + k * 310, 760, 1, None if k == 0 else t0 + .08 * k, "drop", .3)
    b = char(c, sh, 960, 1060, 1.05, YOU, 0, "rest", "smile", t0, t1, 2)
    b.pose(t0 + 1.6, "present")


# "They can sell you a seat."
def sellseat(c, sh, t0, t1):
    bg(sh, "wall")
    sh.add(rect(0, 640, 1920, 440, "#AEB9BC", 6) + rect(0, 860, 1920, 220, "#BFC9CB", 6))
    for r_ in range(2):
        for k in range(6 - r_):
            sh.add(g(fold(WXR, 1.7), 260 + k * 280 + r_ * 140, 850 + r_ * 205))
    c.item(sh, ticket("", 300, 170, MUSTARD, T("SEAT 7", -34, 22, 56)), 960, 330, 1, t0 + .15, "drop", rot=-5)


# "They can sell a broadcaster the right to show you the match."
def sellmatch(c, sh, t0, t1):
    from a5 import tvcam
    sh.surface = "paper"
    hills(sh, sheep=False)
    sh.add(rect(200, 860, 1700, 12, WHITE, 0) + PL.goal(1500, 870, .9))
    a = char(c, sh, 240, 1010, 1.2, TVEXEC, 1, "rest", "smile", t0, t1, 3)
    c.item(sh, tvcam(1.35), 690, 1010, 1, None)
    q = player(c, sh, "wrx", 1080, 1000, .9, 1, "rest", "grin", 9, 1, t0, t1, 2)
    i = c.item(sh, p.football(30), 1150, 975, 1, None)
    slide(c, i, t0 + .7, .7, 0, 0, 340, -170, ease="power2.out")


# "They can sell a company the chance to reach you,"
def sellcompany(c, sh, t0, t1):
    bg(sh, "wall")
    a = char(c, sh, 420, 1010, 1.35, PHONEX, 1, "present", "smile", t0, t1, 2)
    b = char(c, sh, 1480, 1010, 1.35, VIEW1, -1, "rest", "smile", t0, t1, 3)
    i = c.item(sh, phone(rect(-50, -96, 100, 188, WHITE, 0, 6), 1.1), 660, 700, 1, None)
    slide(c, i, W(c, "reach", t0) - .5, .9, 0, 0, 560, -20)
    b.look_at(W(c, "reach", t0), -1, .2)
    b.feel(W(c, "reach", t0) + .3, "happy")


# "and sell another club the player you’ve grown to love."
def sellplayer(c, sh, t0, t1):
    sky_scene(sh, 850)
    sh.add(g(small_stand(.8, WXR), 430, 852))
    q = player(c, sh, "wrx", 1080, 1010, 1.15, 1, "rest", "smile", 9, 1, t0, t1, 2)
    q.walk(t0 + .4, t1, 1620)
    c.item(sh, suitcase(.9), 1250, 1010, .0001, None) if False else None
    k_ = char(c, sh, 560, 1030, .85, {**KID, **C.casual(WXR, "#22385E")}, 1, "wave", "frown", t0, t1, 4)
    g1 = char(c, sh, 380, 1030, 1.15, GRAN, 1, "rest", "flat", t0, t1, 5)
    k_.feel(t0 + .8, "sad")


# "But behind every one of those transactions is something remarkably simple."
def behind(c, sh, t0, t1):
    bg(sh, "desk")
    ts = W(c, "something", t0)
    heart = "M0 120 C-180 -20 -140 -180 -40 -160 C-12 -156 0 -128 0 -112 C0 -128 12 -156 40 -160 C140 -180 180 -20 0 120 Z"
    h_ = c.item(sh, path(heart, WXR, 8), 960, 590, 2.0, ts - .3, "fade", .05)
    for k in range(3):
        i = c.item(sh, receiptlet(k), 560 + k * 400, 560, 1, None if k == 0 else t0 + .1 + k * .3, "drop", rot=(-5, 2, 6)[k])
        slide(c, i, ts - .25, .6, 0, 0, (-130, 0, 130)[k], (0, -900, 0)[k], ease="power2.in")


def receiptlet(k):
    return rect(-150, -260, 300, 520, WHITE, 6, 4) + T(("SEAT", "TV", "SHIRT")[k], 0, -170, 72) + "".join(rect(-100, -110 + q * 60, 200 - 50 * (q % 2), 18, INK2, 0, 8, .35) for q in range(4)) + T("PAID", 0, 210, 60, MONEY)


# "People care what happens to a football team."
def peoplecare(c, sh, t0, t1):
    PL.pitch(sh, True, "", WXR)
    for k in range(7):
        lk = (fan_in(0, WXR), GRAN, fan_in(1, WXR), {**KID, **C.casual(WXR, "#22385E")}, fan_in(3, "#5A6B78", scarf=WXR), fan_in(2, WXR), fan_in(4, "#5A6B78", scarf=WXR))[k]
        a = bust(c, sh, lk, 210 + k * 250, 1095, 1.3 if k != 3 else 1.05, t0, t1, k, 0, "rest", "flat")
        a.feel(t0 + .2, "worried")
        a.pose(t0 + .2, ("cross", "rest", "think")[k % 3])
        a.pose(t0 + 1.35 + (k % 3) * .06, "celebrate").feel(t0 + 1.35, "happy")
        a.jump(t0 + 1.5 + (k % 3) * .08)


# "And the more people care, the more commercially valuable that team can become."
def morecare(c, sh, t0, t1):
    bg(sh)
    sh.add(rect(200, 900, 1520, 14, INK, 0, 7))
    tm = W(c, "the more commercially", t0)
    heart = "M0 60 C-90 -10 -70 -90 -20 -80 C-6 -78 0 -64 0 -56 C0 -64 6 -78 20 -80 C70 -90 90 -10 0 60 Z"
    for k in range(5):
        h = 110 + k * 120
        for q in range(k + 1):
            c.item(sh, path(heart, WXR, 6), 330 + k * 150, 830 - q * 128, .8, None if k == 0 else t0 + .1 + k * .32 + q * .03, "pop", .25)
    for q in range(6):
        c.item(sh, bundle(4, 300), 1460, 898 - q * 110, 1, tm - .1 + q * .28, "down", .35)


# "Everything else is just a way of turning that feeling into a business."
def last_(c, sh, t0, t1):
    c_ = evening(sh) if False else None
    PL.pitch(sh, True, "", WXR)
    fans = (fan_in(1, WXR), GRAN, None, {**KID, **C.casual(WXR, "#22385E")}, fan_in(4, "#5A6B78", scarf=WXR))
    for k, lk in enumerate(fans):
        x = 260 + k * 350
        a = bust(c, sh, VIEW1 if lk is None else lk, x, 1095, (1.55 if lk is None else 1.35) if k != 3 else 1.1, t0, t1, k + 2, 0, "rest", "smile")
        if lk is None:
            a.look_at(t0 + .5, 0, -.5)
            a.pose(t0 + 1.9, "celebrate").feel(t0 + 1.9, "happy")
            a.jump(t0 + 2.2)
        else:
            a.pose(t0 + .1 + k * .1, "celebrate").feel(t0 + .2, "happy")
            a.jump(t0 + .6 + k * .12)
            a.jump(t0 + 2.4 + k * .1)
    c.item(sh, banner("WREXHAM", 760, 140, WXR, WHITE), 960, 470, 1, None)
