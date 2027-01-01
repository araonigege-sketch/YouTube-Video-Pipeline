"""Part 9: Celtic, with and without one door being open."""
from clubs import *


# "Celtic shows this beautifully."
def celtic1(c, sh, t0, t1):
    g_ = eu_map(c, sh, {"United Kingdom": UK_FILL}, [("glasgow", "london")], box=((-9.5, 50), (4, 59)))
    pin(c, sh, g_, "glasgow", t0 + .05)
    x, y = g_["points"]["glasgow"]
    c.item(sh, badge("celtic", 190), x + 560, y - 20, 1, t0 + .15, "pop")
    printed(c, sh, t0 + .5, "GLASGOW", x + 560, y + 160, 50, "tag")


# "In the 2024 to 25 season, a strong Champions League campaign and more home matches"
def eunight(c, sh, t0, t1):
    PL.pitch(sh, True, "", CEL)
    tm = W(c, "more home", t0)
    for k, x in enumerate((420, 760, 1120)):
        a = player(c, sh, "cel", x, 1030, 1.15, (1, 1, -1)[k], ("celebrate", "fistup", "celebrate")[k], "grin", (9, 8, 11)[k], k, t0, t1, k + 2)
        a.jump(t0 + .5 + k * .5)
        a.jump(t0 + 2.4 + k * .4)
    c.item(sh, circ(0, 0, 110, WHITE, 6) + logo("ucl", 0, 0, 150, 150), 1600, 430, 1, t0 + .3, "pop")
    i = c.item(sh, p.football(30), 180, 1000, 1, None)
    slide(c, i, t0 + .6, 1.6, 0, 0, 560, -20, ease="sine.inOut")
    slide(c, i, t0 + 2.4, 1.2, 560, -20, 1060, -10, ease="sine.inOut")
    for k in range(2):
        c.item(sh, ticket("CHAMPIONS LEAGUE", 330, 160, (MUSTARD, "#BFD6DA")[k], T("HOME", -44, 44, 46)), 1560 + k * 40, 690 + k * 190, 1, tm - .1 + k * .3, "right", rot=(-5, 4)[k])


# "helped lift its revenue from £124.6 million to £143.6 million."
def _cel(c, sh):
    bg(sh)
    sh.add(rect(260, 900, 1400, 12, INK, 0, 6))
    c.item(sh, badge("celtic", 110), 1750, 190, 1, None)


def up143(c, sh, t0, t1):
    _cel(c, sh)
    k = 4.1
    solid(c, sh, 500, 900, 290, 124.6 * k, "#9CC4A8", None)
    solid(c, sh, 950, 900, 290, 143.6 * k, CEL, W(c, "£143.6", t0) - .7)
    printed(c, sh, W(c, "£124.6", t0) - .1, "£124.6m", 500, 330, 62, "card")
    pen(c, sh, W(c, "£143.6", t0) - .1, "£143.6m", 950, 270, 138, INK, sfx="scribble")
    sh.add(T("2023–24", 500, 966, 40) + T("2024–25", 950, 966, 40))


# "The following season, without that Champions League run, revenue fell to £111 million."
def down111(c, sh, t0, t1):
    _cel(c, sh)
    k = 4.1
    for x, v, col in ((500, 124.6, "#9CC4A8"), (950, 143.6, CEL)):
        solid(c, sh, x, 900, 290, v * k, col, None)
        sh.add(T(f"£{v}m", x, 870 - v * k, 62))
    solid(c, sh, 1400, 900, 290, 111 * k, BRICK, W(c, "fell", t0) - .15)
    sh.add(T("2023–24", 500, 966, 40) + T("2024–25", 950, 966, 40))
    c.item(sh, T("2025–26", 0, 0, 40), 1400, 966, 1, t0 + .1, "fade")
    pen(c, sh, W(c, "£111", t0) - .1, "£111m", 1400, 400, 160, BRICK, sfx="scribble")
    c.item(sh, circ(0, 0, 84, WHITE, 5) + logo("ucl", 0, 0, 112, 112), 1400, 190, 1, None)
    c.item(sh, cross(64), 1400, 190, 1, t0 + .05, "pop")


# "The club hadn’t fundamentally changed."
def nochange(c, sh, t0, t1):
    bg(sh, "cork")
    for k, x in enumerate((520, 1400)):
        q = c.item(sh, rect(-340, -330, 680, 690, WHITE, 6, 6) + rect(-300, -290, 600, 500, "#CFE0DC", 4, 4) + rect(-300, 110, 600, 100, "#8DB183", 4)
                   + g(small_stand(.62, CEL, "", True), 0, 130) + g(disc("celtic", 150), 0, -190) + T(("2024–25", "2025–26")[k], 0, 306, 56), x, 520, 1, None if k == 0 else t0 + .25, "drop", rot=(-2, 2)[k])


# "Its access to one particular opportunity had."
def doorshut(c, sh, t0, t1):
    bg(sh, "wall")
    sh.add(rect(790, 150, 340, 730, "#F6E7B0", 7, 4))
    th = W(c, "had.", t0)
    c.item(sh, rect(-110, -620, 220, 620, "none", 0) + g(Y.trophy("big"), 0, -20, .7), 960, 880, 1, None)
    i = c.item(sh, rect(0, -730, 340, 730, NAVY, 7, 4) + circ(290, -350, 15, GOLD) + circ(170, -520, 92, WHITE, 5) + logo("ucl", 170, -520, 122, 122), 790, 880, 1, None)
    c.tween(i, sh.t0, .01, "scale(.18 1)", "scale(.18 1)", "none")
    c.tween(i, th - .9, .8, "scale(.18 1)", "scale(1 1)", "power2.in")
    c.sfx_at(th - .12, "thud")
    a = player(c, sh, "cel", 480, 1010, 1.3, 1, "rest", "smile", 9, 1, t0, t1, 2)
    a.feel(th, "sad")


# "That’s also why competition money is so unpredictable."
def dice(c, sh, t0, t1):
    bg(sh)
    face = lambda n: rect(-150, -150, 300, 300, WHITE, 7, 46) + "".join(circ(x * 78, y * 78, 27, INK, 0) for x, y in {1: [(0, 0)], 2: [(-1, -1), (1, 1)], 3: [(-1, -1), (0, 0), (1, 1)], 5: [(-1, -1), (1, -1), (0, 0), (-1, 1), (1, 1)], 6: [(-1, -1), (-1, 0), (-1, 1), (1, -1), (1, 0), (1, 1)]}[n])
    for k, (n, x0, x1) in enumerate(((6, -900, 700), (1, -1100, 1230))):
        i = c.item(sh, face(n), 0, 0, 1, None)
        c.tween(i, t0 - .1, 1.25 + k * .3, f"translate({x0} 420) rotate(-700)", f"translate({x1} 560) rotate({(-8, 10)[k]})", "power2.out")
    c.item(sh, circ(0, 0, 84, WHITE, 5) + logo("ucl", 0, 0, 112, 112), 960, 230, 1, t0 + 1.9, "pop")


# "A club can build its budget around qualifying for Europe,"
def budget(c, sh, t0, t1):
    bg(sh, "wall")
    a = char(c, sh, 430, 1010, 1.35, YOU, 1, "present", "smile", t0, t1, 2)
    sh.add(rect(720, 130, 1000, 720, WHITE, 7, 10) + T("NEXT SEASON", 1220, 236, 62) + line(790, 276, 1650, 276, INK, 5))
    for k, (n, col) in enumerate((("TICKETS", MUSTARD), ("TELEVISION", "#9CC4C0"), ("EUROPE", NAVY))):
        y = 350 + k * 165
        c.item(sh, rect(0, 0, 860 * (.35, .5, .92)[k], 120, col, 5, 10) + T(n, 34, 78, 50, WHITE if k == 2 else INK, anchor="start"), 790, y, 1, t0 + .15 + k * .5, "grow") if False else c.item(sh, rect(0, 0, 860 * (.5, .6, 1)[k], 120, col, 5, 10) + T(n, 34, 78, 50, WHITE if k == 2 else INK, anchor="start"), 790, y, 1, None if k == 0 else t0 + .1 + k * .55, "left")


# "only to discover that several rivals had exactly the same plan."
def sameplan(c, sh, t0, t1):
    bg(sh, "wall")
    ts = W(c, "same plan", t0) - .5
    for k, lk in enumerate((INV, YOU, OWNER, SMALL2, INV3)):
        x = 260 + k * 350
        a = char(c, sh, x, 1010, 1.2, lk, 0, "hold", "smile", t0, t1, k)
        if k != 1:
            a.enter(t0 + .15 + k * .22, "up") if False else None
        c.item(sh, folder("EUROPE", NAVY, 230, 170).replace(f'fill="{INK}"', f'fill="{WHITE}"'), x, 800, 1, None if k == 1 else t0 + .25 + k * .22, "up")
        a.look_at(ts, (1, 1, 0, -1, -1)[k], 0)
        a.feel(ts + .15, "worried")


# "helped lift its revenue"
def jack(c, sh, t0, t1):
    bg(sh, "wall")
    sh.add(rect(620, 930, 680, 40, INK, 0, 8) + "".join(circ(x, 984, 24, BLACK) for x in (680, 1240)))
    X_ = lambda h: path(f"M700 930 L1220 {930 - h} M1220 930 L700 {930 - h}", sw=20, stroke=STEEL2) + circ(960, 930 - h / 2, 16, INK)
    sh.add(line(960, 930, 960, 560, STEEL2, 60))
    i = c.item(sh, rect(620, 870, 680, 36, MUSTARD, 6, 8) + "".join(g(bundle(4, 190), x, 870) for x in (740, 960, 1180)) + g(bundle(4, 190), 850, 782) + g(bundle(4, 190), 1070, 782) + g(disc("celtic", 130), 960, 620), 0, 0, 1, None)
    slide(c, i, t0 + .15, 1.3, 0, 0, 0, -300)
    a = player(c, sh, "cel", 330, 1010, 1.25, 1, "holdup", "smile", 9, 1, t0, t1, 2)


# "The following season, without that Champions League run,"
def norun(c, sh, t0, t1):
    bg(sh, "wall")
    tw_ = W(c, "without", t0)
    c.item(sh, rect(-330, -270, 660, 540, WHITE, 7, 8) + rect(-330, -270, 660, 120, CEL, 7, 8) + T("2025–26", 0, -186, 84, WHITE), 620, 540, 1, None, rot=-2)
    for k in range(8):
        sh_ = c.item(sh, rect(-60, -52, 120, 104, "#E4EBDD", 4, 6), 410 + (k % 4) * 142, 500 + (k // 4) * 140, 1, None)
    for k in range(4):
        j = c.item(sh, logo("ucl", 0, 0, 84, 84), 410 + k * 142, 500, 1, None)
        c.hide(j, tw_ + .15 + k * .22)
        c.item(sh, line(-34, 0, 34, 0, RED, 12), 410 + k * 142, 500, 1, tw_ + .15 + k * .22, "pop", .2)
    a = player(c, sh, "cel", 1400, 1010, 1.35, -1, "rest", "flat", 9, 1, t0, t1, 3)
    a.feel(tw_ + .4, "sad")

