"""Part 21: back to Wrexham, with the answer."""
from clubs import *


# "Which brings us back to Wrexham."
def backwrx(c, sh, t0, t1):
    bg(sh, "cork")
    pic(c, sh, t0, "racecourse", "The Racecourse Ground", 760, 520, 1060, 690, -2)
    c.item(sh, badge("wrexham", 230), 1600, 480, 1, t0 + .3, "drop")


# "In that same season, a third-tier club"
def thirdtier(c, sh, t0, t1):
    bg(sh)
    tt = W(c, "third-tier", t0)
    for k in range(3):
        sh.add(rect(960 - 250 - k * 150, 250 + k * 230, 500 + k * 300, 190, ("#CDBDE0", "#BFD6DA", "#E9B7A4")[k], 7, 10) + T(str(k + 1), 960 - 190 - k * 150, 250 + k * 230 + 125, 90))
    c.item(sh, disc("wrexham", 170), 960, 805, 1, tt - .15, "drop")


# "earned £17.3 million from sponsorship alone."
def spons173(c, sh, t0, t1):
    from a10 import bigshirt
    bg(sh, "wall")
    c.item(sh, bigshirt(.74, WXR), 560, 560, 1, None)
    c.item(sh, rect(-200, -54, 400, 108, WHITE, 5, 10) + T("SPONSOR", 0, 25, 70), 560, 600, 1, t0 + .1, "pop")
    pen(c, sh, W(c, "£17.3", t0) - .1, "£17.3m", 1420, 480, 210, INK, sfx="scribble")
    printed(c, sh, W(c, "sponsorship", t0) - .05, "SPONSORSHIP", 1420, 640, 52, "tag")


# "More than half its entire turnover."
def morehalf(c, sh, t0, t1):
    bg(sh)
    sh.add(rect(260, 420, 1400, 240, CREAM, 8, 12))
    c.item(sh, rect(0, 0, 728, 240, WXR, 8, 12) + T("SPONSORSHIP", 364, 142, 72, WHITE), 260, 420, 1, t0 + .05, "left")
    sh.add(line(960, 380, 960, 700, INK, 7) + T("HALF", 960, 350, 52))
    c.item(sh, badge("wrexham", 120), 340, 220, 1, None)


# "It didn’t make the club profitable."
def notprofit(c, sh, t0, t1):
    bg(sh, "desk")
    c.item(sh, big_sheet(700, 800, 3, "WREXHAM"), 960, 560, 1, None, rot=-2)
    c.item(sh, badge("wrexham", 130), 960, 420, 1, None)
    c.item(sh, rect(-250, -64, 500, 128, WHITE, 0) + T("PROFIT", 0, 36, 110), 960, 700, 1, None, rot=-2)
    c.item(sh, line(-250, 0, 250, 0, RED, 18), 960, 700, 1, W(c, "didn’t", t0) + .2, "grow", rot=-5)


# "Wrexham spent heavily to win promotion and still made a loss."
def stillloss(c, sh, t0, t1):
    bg(sh, "wall")
    a = char(c, sh, 420, 1010, 1.35, WXD, 1, "rest", "flat", t0, t1, 3)
    tl = W(c, "and still", t0)
    sh.add(rect(840, 860, 940, 20, INK, 0, 8))
    solid(c, sh, 1080, 860, 300, 420, MONEY, None)
    sh.add(T("IN", 1080, 670, 84, CREAM))
    solid(c, sh, 1530, 860, 300, 600, BRICK, W(c, "spent", t0) - .2)
    c.item(sh, T("OUT", 0, 0, 84, CREAM), 1530, 580, 1, W(c, "spent", t0) + .2, "fade")
    a.look_at(W(c, "spent", t0), 1, -.4)
    a.pose(tl, "shrug").feel(tl, "worried")


# "But the documentary had helped give it something most clubs spend decades trying to build."
def gift(c, sh, t0, t1):
    bg(sh, "desk")
    c.item(sh, clapper(1.35), 560, 560, 1, None, rot=-4)
    c.item(sh, giftbox(), 1340, 700, 1.25, W(c, "something", t0) - .3, "pop")
    for k in range(3):
        c.item(sh, line(0, 0, 0, -56, MUSTARD, 12), 1340 + (k - 1) * 190, 330 + abs(k - 1) * 40, 1, W(c, "something", t0) + .1 + k * .08, "pop", rot=(k - 1) * 34)


def giftbox():
    return rect(-170, -180, 340, 240, WXR, 7, 6) + rect(-190, -220, 380, 60, "#A51C26", 7, 6) + rect(-26, -220, 52, 280, CREAM, 5) + path("M0 -222 C-120 -330 -150 -210 0 -222 C120 -330 150 -210 0 -222 Z", CREAM, 6)


# "An audience far beyond the town where it plays."
def beyondtown(c, sh, t0, t1):
    ct = ("new_york", "chicago", "sao", "lagos", "mumbai", "tokyo", "sydney", "perth", "delhi")
    g_ = world_map(c, sh, {}, [("wrexham", a) for a in ct])
    for k, a in enumerate(ct):
        x, y = g_["points"][a]
        route(c, sh, g_, f"wrexham-{a}", t0 + .05 + k * .06, .9, WXR, 7)
        c.item(sh, busts(0, 0, 1, 1, .62, (WXR,), k + 2), min(x, 1850), y, 1, t0 + .6 + k * .13, "pop", .25)
    c.item(sh, disc("wrexham", 120), *g_["points"]["wrexham"], 1, None)


# "That audience bought shirts, attracted sponsors"
def bought(c, sh, t0, t1):
    bg(sh, "wall")
    ts = W(c, "attracted", t0)
    a = char(c, sh, 420, 1010, 1.3, VIEW1, 1, "present", "grin", t0, t1, 2)
    c.item(sh, parcelopen(), 740, 850, 1, t0 + .1, "pop")
    for k in range(3):
        b = char(c, sh, 1130 + k * 290, 1010, 1.2, (PHONEX, BANKER, TVEXEC2)[k], -1, "holdup", "smile", t0, t1, k + 3)
        b.enter(ts - .2 + k * .18, "right")


def parcelopen():
    return rect(-120, -20, 240, 170, "#CFA36B", 6, 4) + path("M-120 -20 L-190 -70 H-60 L0 -20 M120 -20 L190 -70 H60 L0 -20", "#BF9058", 6) + g(shirt(WXR, "", .8), 0, -80)


# "and opened doors that would normally stay firmly shut to a club in the third tier."
def doors(c, sh, t0, t1):
    bg(sh, "wall")
    to = W(c, "opened", t0)
    for k in range(3):
        x = 700 + k * 440
        sh.add(rect(x - 150, 250, 300, 640, "#F6E7B0", 7, 4) + g(bundle(4, 170), x, 886) + g(bundle(4, 170), x, 800))
        i = c.item(sh, rect(0, -640, 300, 640, (INK2, NAVY, DARKWOOD)[k], 7, 4) + circ(256, -310, 15, GOLD), x - 150, 890, 1, None)
        c.tween(i, to - .1 + k * .45, .7, "scale(1 1)", "scale(.16 1)", "power2.inOut")
    a = player(c, sh, "wrx", 320, 1010, 1.25, 1, "rest", "smile", 9, 1, t0, t1, 3)
    a.feel(to + .7, "shocked")
    a.feel(to + 2.0, "happy")
    a.walk(to + 2.6, t1, 420)


# "Wrexham had found that there’s a business in getting people to care about a football club,"
def care(c, sh, t0, t1):
    den(sh, False)
    b, f = sofa(420, 1110, 640)
    sh.add(b)
    a = char(c, sh, 420, 1110, 1.25, VIEW1, 1, "rest", "smile", t0, t1, 3)
    sh.add(f)
    sh.add(rect(1010, 800, 760, 130, DARKWOOD, 5, 8))
    c.item(sh, tv(700, 410, pitch_tv(700, 410)), 1390, 530, 1, None)
    for k, lk in enumerate(("wrx", "wrx")):
        pass
    i = c.item(sh, p.football(30), 1390, 530, 1, None)
    slide(c, i, t0, 1.6, -250, 80, 260, -40, ease="sine.inOut")
    tc = W(c, "care", t0)
    a.pose(tc - 1.4, "facepalm").feel(tc - 1.4, "worried")
    a.pose(tc, "celebrate").feel(tc, "happy")


# "even before they’ve ever seen it play."
def packing(c, sh, t0, t1):
    bg(sh, "wall")
    a = char(c, sh, 760, 1010, 1.35, VIEW1, 1, "present", "grin", t0, t1, 3)
    c.item(sh, g(suitcase(1.5)), 1180, 1000, 1, None)
    i = c.item(sh, ticket("WREXHAM", 400, 190, MUSTARD, T("MATCH", -50, 50, 52)), 1180, 520, 1, t0 + .5, "drop", rot=-5)
