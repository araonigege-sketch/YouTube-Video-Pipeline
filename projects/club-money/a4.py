"""Part 4: matchday grows fastest, and is still the smallest slice; except further down."""
from clubs import *


# "Across the world’s 20 highest-revenue clubs,"
def top20(c, sh, t0, t1):
    bg(sh)
    topn(c, sh, TOP20, 260, 290, 7, 233, 250, 130, t0 - .3, .09) if False else None
    for k, n in enumerate(TOP20):
        x, y = 330 + (k % 5) * 315, 190 + (k // 5) * 234
        c.item(sh, disc(n, 128), x, y, 1, None if k < 3 else t0 + .05 + k * .08, "pop", .3)


# "matchday revenue grew 16% in the 2024 to 25 season,"
def up16(c, sh, t0, t1):
    bg(sh, "wall")
    tp = W(c, "16%", t0)
    sh.add(g(turnstile_gate(1.75, INK2), 560, 960))
    i = c.item(sh, tripod(1.25), 560, 700, 1, None)
    c.tween(i, t0 + .1, 3.6, "rotate(0)", "rotate(-360)", "none")
    a = char(c, sh, 130, 1010, 1.25, FAN_BL, 1, "rest", "smile", t0, t1, 3)
    a.walk(t0, t0 + 1.5, 330)
    pen(c, sh, tp - .15, "+16%", 1330, 560, 200, MONEY, sfx="scribble")
    printed(c, sh, t0 + .15, "MATCHDAY REVENUE", 1330, 300, 52, "tag")
    printed(c, sh, tp + .8, "2024–25", 1330, 800, 46, "pill")


# "faster than any other major income stream."
def faster(c, sh, t0, t1):
    bg(sh)
    for k in range(3):
        y = 250 + k * 270
        sh.add(rect(120, y - 100, 1680, 200, ("#E3EBDD", "#E4E9EA", "#F0E2D8")[k], 5, 12) + line(1640, y - 96, 1640, y + 96, INK, 8, .6))
    for k, (svg, d) in enumerate(((ticket("", 210, 118, MUSTARD), 1300), (tv(190, 118, pitch_tv(190, 118)), 860), (shirt(WXR, "", .86), 640))):
        i = c.item(sh, svg, 270, 250 + k * 270, 1, None)
        slide(c, i, t0 + .05, 2.4, 0, 0, d, 0, ease="power1.inOut")


# "And yet it accounted for only 19%"
def only19(c, sh, t0, t1):
    bg(sh)
    tp = W(c, "19%", t0)
    c.item(sh, circ(0, 0, 330, "#DCE3E3", 7), 620, 540, 1, None)
    c.item(sh, wedge(330, .19, MUSTARD), 620, 540, 1, tp - .35, "grow")
    c.item(sh, g(ticket("", 130, 74, CREAM), 0, 0), 740, 360, 1, tp, "pop", rot=-8)
    pen(c, sh, tp - .1, "19%", 1340, 560, 240, INK, sfx="scribble")
    printed(c, sh, tp + .6, "MATCHDAY", 1340, 330, 50, "tag")


# "of the €12.4 billion those clubs earned between them."
def sum124(c, sh, t0, t1):
    bg(sh, "wall")
    sh.add(rect(0, 860, 1920, 220, "#B98B5A", 5))
    n = 0
    for r_ in range(6):
        for k in range(8 - r_):
            x = 960 + (k - (7 - r_) / 2) * 190
            c.item(sh, bundle(3, 176, "€"), x, 1000 - r_ * 80, 1, None if r_ == 0 else t0 + .08 * r_ + k * .03, "down", .35)
            n += 1
    printed(c, sh, t0 + .25, "€12.4bn", 960, 250, 92, "card")
    printed(c, sh, W(c, "those clubs", t0) - .1, "20 CLUBS, ONE SEASON", 960, 380, 42, "tag")


# "Further down the football pyramid, without enormous television deals or international sponsors,"
def further(c, sh, t0, t1):
    hills(sh, sheep=True)
    sh.add(g(small_stand(.95, "#3765B0"), 960, 880) + rect(300, 880, 1320, 14, WHITE, 0))
    a = char(c, sh, 360, 1030, 1.0, GRAN, 1, "rest", "smile", t0, t1, 3)
    a.walk(t0, t1 - .2, 760)
    b = char(c, sh, 190, 1040, .68, KID, 1, "rest", "smile", t0, t1, 4)
    b.walk(t0, t1 - .2, 600)


# "the supporters walking through the turnstiles can still be the financial lifeblood of a club."
def lifeblood(c, sh, t0, t1):
    X.brick_wall
    PL.base(sh, "#C98A72", "#A79C86", 840, "brick")
    sh.add("".join(rect(k * 120 + (r_ % 2) * 60 - 60, r_ * 60, 116, 56, "#C07F68", 0, 2, .5) for r_ in range(14) for k in range(18)))
    sh.add(rect(840, 240, 420, 600, "#33454C", 6, 4) + rect(840, 170, 420, 76, CREAM, 5, 6) + T("TURNSTILE", 1050, 224, 46))
    i = c.item(sh, tripod(1.3), 1050, 680, 1, None)
    c.tween(i, t0, 5.4, "rotate(0)", "rotate(-480)", "none")
    look = (GRAN, KID, FAN_CL)
    for k, lk in enumerate(look):
        a = char(c, sh, 620 - k * 260, 1010, 1.25 if k != 1 else .85, lk, 1, "rest", "smile", t0, t1, k)
        a.walk(t0 + .1, t0 + 2.2, 760 - k * 250)
    sh.add(g(glassbox(), 1540, 930))
    for k in range(6):
        j = c.item(sh, coin(34), 1540 + (-46, 30, -10, 52, -50, 8)[k], 872 - (k // 3) * 54, 1, t0 + .6 + k * .62, "down", .4)


def glassbox():
    """A glass collecting box."""
    return rect(-130, -260, 260, 260, "#DCEBEE", 6, 8, .55) + rect(-130, -260, 260, 260, "none", 6, 8) + rect(-146, -292, 292, 38, DARKWOOD, 5, 6) + rect(-40, -284, 80, 10, BLACK, 0, 5) + rect(-146, -6, 292, 30, DARKWOOD, 5, 6)


# "But at the top of the game,"
def topgame(c, sh, t0, t1):
    PL.pitch(sh, True, "", INK2)
    sh.add(g(Y.trophy("big"), 960, 980, 1.25))


# "much of the money comes from people who aren’t in the stadium at all."
def notin(c, sh, t0, t1):
    evening(sh)
    c.item(sh, p.stadium(420, roof=INK2), 1640, 872, 1, None)
    r = random.Random(4)
    wins = []
    for k, (x, w, h) in enumerate(((60, 250, 470), (340, 220, 620), (590, 260, 400), (880, 230, 560), (1140, 220, 360))):
        sh.add(rect(x, 870 - h, w, h, ("#3C4F63", "#46586B", "#394B5E")[k % 3], 5))
        for r_ in range(int(h // 110)):
            for q in range(2):
                wins.append((x + 34 + q * (w - 120), 900 - h + r_ * 104))
    for k, (x, y) in enumerate(wins):
        sh.add(rect(x, y, 56, 62, "#22344A", 4, 3))
    for k, n in enumerate(r.sample(range(len(wins)), len(wins) - 5)):
        x, y = wins[n]
        c.item(sh, rect(0, 0, 56, 62, "#F6E7B0", 4, 3) + rect(10, 20, 36, 24, "#6FA36A", 3, 2), x, y, 1, None if k < 3 else t0 + .1 + k * .1, "fade", .2)


# "without enormous television deals or international sponsors,"
def bareground(c, sh, t0, t1):
    bg(sh)
    ts = W(c, "sponsors", t0)
    for k, (s_, x, t) in enumerate(((tv(430, 250, pitch_tv(430, 250)), 610, None), (rect(-250, -130, 500, 260, NAVY, 7, 10) + T("SPONSOR", 0, 30, 96, CREAM), 1330, W(c, "international", t0) - .2))):
        c.item(sh, s_, x, 520, 1, t, "pop")
        c.item(sh, cross(110), x, 520, 1, (W(c, "deals", t0), ts)[k], "pop")
