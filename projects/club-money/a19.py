"""Part 19: no single way to run a football business."""
from clubs import *


# "For now, what matters is this."
def matters(c, sh, t0, t1):
    bg(sh, "desk")
    c.item(sh, g(rect(-260, -170, 520, 340, CREAM, 6, 6) + "".join(line(-220, -100 + k * 66, 220, -100 + k * 66, INK2, 4, .3) for k in range(5))), 960, 540, 1, None, rot=-2)
    c.item(sh, g(p.football(90)), 960, 540, 1, t0 + .3, "pop")


# "A club without the biggest stadium, the richest TV deal or a global fanbase"
def without(c, sh, t0, t1):
    bg(sh, "wall")
    it = (("the biggest", g(stad(430, NAVY)), 390, 560, 620), ("the richest", tv(330, 196, pitch_tv(330, 196) + g(bundle(3, 150), 0, 60)), 960, 480, 620), ("or a global", globe(150), 1530, 480, 620))
    for k, (w_, s_, x, y, yy) in enumerate(it):
        t = W(c, w_, t0) - .15
        c.item(sh, s_, x, y, 1, None if k == 0 else t, "pop")
        c.item(sh, cross(70), x, 720, 1, t + .45, "pop")


# "can still build an advantage of its own."
def ownadv(c, sh, t0, t1):
    sky_scene(sh, 880, "#8DB183")
    sh.add(g(small_stand(1.0, MUSTARD), 620, 882))
    for k in range(4):
        c.item(sh, rect(-150, -70, 300, 140, ("#B98B5A", "#C99C6B")[k % 2], 6, 4), 1400 + (k % 2) * 24 - 12, 808 - k * 142, 1, None if k == 0 else t0 + .1 + k * .3, "drop", .3)
    c.item(sh, star5(0, 0, 64, GOLD), 1400, 258, 1, t0 + 1.5, "pop")
    a = char(c, sh, 1060, 1020, 1.15, SMALL, 1, "present", "smile", t0, t1, 3)


# "Talent."
def talent(c, sh, t0, t1):
    hills(sh, sheep=False)
    sh.add("".join(path(f"M760 1000 L780 620 L800 1000 Z", DARKWOOD, 0) for _ in range(0)))
    a = player(c, sh, "blu", 960, 1020, 1.35, 1, "rest", "grin", 10, 1, t0, t1, 2)
    pen(c, sh, t0 + .1, "Talent", 1480, 420, 210, INK, sfx="scribble")
    i = c.item(sh, p.football(44), 1090, 970, 1, None)
    c.tween(i, t0, .55, "translate(0 0)", "translate(-40 -270)", "power2.out")
    c.tween(i, t0 + .55, .5, "translate(-40 -270)", "translate(0 0)", "power2.in")
    c.tween(i, t0 + 1.05, .5, "translate(0 0)", "translate(-40 -230)", "power2.out")


# "And once you see all of this, you realise there’s no single way to run a football business."
def signpost(c, sh, t0, t1):
    hills(sh, sheep=True)
    sh.add(rect(945, 230, 34, 720, DARKWOOD, 6, 6))
    for k, (n, col) in enumerate((("SPONSORS", "#E9B7A4"), ("TELEVISION", "#BFD6DA"), ("TICKETS", MUSTARD), ("TRANSFERS", "#CDBDE0"))):
        f = 1 if k % 2 == 0 else -1
        c.item(sh, path(f"M{-60 * f} -56 H{380 * f} L{450 * f} 0 L{380 * f} 56 H{-60 * f} Z", col, 6) + T(n, 165 * f, 20, 56), 962, 320 + k * 130, 1, None if k == 0 else t0 + .3 + k * .6, "pop", rot=(-3, 3)[k % 2])
    a = char(c, sh, 480, 1020, 1.2, YOU, 1, "think", "flat", t0, t1, 3)
    a.look_at(t0 + 1.0, 1, -1)
    a.feel(t0 + 3.2, "happy")


# "Real Madrid builds enormous commercial deals on a global reputation."
def way_rm(c, sh, t0, t1):
    g_ = world_map(c, sh, {"Spain": GOLD}, [("madrid", a) for a in ("new_york", "sao", "lagos", "mumbai", "tokyo", "singapore")])
    for k, a in enumerate(("new_york", "sao", "lagos", "mumbai", "tokyo", "singapore")):
        route(c, sh, g_, f"madrid-{a}", t0 + .05 + k * .1, 1.0, BRICK, 8)
        x, y = g_["points"][a]
        c.item(sh, (shirt(WHITE, T("AD", 0, 20, 44), .62), g(bundle(3, 110), 0, 0))[k % 2], min(x, 1840), y, 1, t0 + .8 + k * .25, "drop")
    c.item(sh, disc("realmadrid", 150), *g_["points"]["madrid"], 1, None)


# "Brentford benefits from belonging to an extraordinarily valuable league."
def way_bre(c, sh, t0, t1):
    bg(sh, "wall")
    c.item(sh, rect(-470, -330, 940, 560, PURPLE, 8, 30) + rect(-380, -290, 760, 250, WHITE, 5, 16) + X.logo(L("premierleague"), 0, -165, 190), 960, 470, 1, None)
    sh.add("")
    for k, n in enumerate(("arsenal", "liverpool", "brentford", "manutd", "chelsea")):
        c.item(sh, disc(n, 150 if n == "brentford" else 120), 620 + k * 170, 590, 1, t0 + .15 if n == "brentford" else t0 + .5 + k * .15, "pop")
    ring(c, sh, W(c, "extraordinarily", t0) - .1, 960, 590, 104, 104, MUSTARD, 12)


# "Benfica and Brighton develop and sell talent to clubs with deeper pockets."
def way_ben(c, sh, t0, t1):
    bg(sh)
    c.item(sh, badge("benfica", 170), 300, 330, 1, None)
    c.item(sh, badge("brighton", 170), 300, 720, 1, t0 + .4, "pop")
    sh.add(rect(1320, 300, 460, 620, NAVY, 8, 20) + rect(1390, 400, 320, 380, "#1B2A4E", 6, 24) + line(1390, 470, 1710, 470, CREAM, 5, .6))
    tp = W(c, "pockets", t0)
    for k in range(3):
        c.item(sh, bundle(2, 210), 1550, 400 - k * 44, 1, W(c, "deeper", t0) - .1 + k * .15, "up")
    for k in range(2):
        a = player(c, sh, ("ben", "bha")[k], 560, (500, 960)[k], .9, 1, "rest", "smile", (10, 8)[k], k + 1, t0, t1, k + 2)
        a.walk(t0 + .9, t0 + 3.2, 1160)


# "And in South America, clubs like Flamengo can build powerful commercial businesses"
def flamengo(c, sh, t0, t1):
    g_ = world_map(c, sh, {"Brazil": "#B9CF9E"}, [("rio", "sao")], box=((-95, 14), (-15, -42)))
    x, y = g_["points"]["rio"]
    c.item(sh, badge("flamengo", 250), 1560, 420, 1, W(c, "Flamengo", t0) - .25, "drop")
    pin(c, sh, g_, "rio", t0 + .25)
    printed(c, sh, W(c, "Flamengo", t0) + .1, "RIO DE JANEIRO", 1560, 620, 48, "tag")


# "around enormous domestic supporter bases,"
def maracana(c, sh, t0, t1):
    PL.pitch(sh, False, "", FLA) if False else PL.pitch(sh, True, "", FLA)
    c.item(sh, banner("MENGO", 620, 130, FLA, WHITE), 960, 480, 1, t0 + .2, "drop") if False else None
    for k in range(7):
        lk = fan_in(k, (FLA, BLACK)[k % 2])
        a = bust(c, sh, lk, 210 + k * 250, 1095, 1.3, t0, t1, k, 0, ("celebrate", "fistup", "celebrate")[k % 3], "grin")
        a.jump(t0 + .15 + (k % 3) * .2)
        a.jump(t0 + 1.2 + (k % 4) * .15)


# "without relying on the same international television markets as Europe’s giants."
def notsame(c, sh, t0, t1):
    bg(sh, "wall")
    for k, (n, x) in enumerate((("flamengo", 480), ("realmadrid", 1440))):
        c.item(sh, badge(n, 190), x, 250, 1, None if k == 0 else W(c, "Europe’s", t0) - .8, "pop")
    for k in range(12):
        c.item(sh, busts(0, 0, 1, 1, 1.0, (FLA, BLACK), k + 3), 250 + (k % 4) * 155, 620 + (k // 4) * 165, 1, None if k < 4 else t0 + .1 + k * .06, "pop", .25)
    for k in range(9):
        c.item(sh, minitv(170), 1230 + (k % 3) * 210, 500 + (k // 3) * 160, 1, W(c, "international", t0) + k * .1, "pop", .25)
