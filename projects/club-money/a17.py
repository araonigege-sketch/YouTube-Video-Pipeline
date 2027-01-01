"""Part 17: the catch, and the odd accounting."""
from clubs import *


# "But trading talent has an obvious catch."
def catch(c, sh, t0, t1):
    bg(sh, "wall")
    sh.add(rect(700, 700, 520, 330, CREAM, 7, 6) + rect(660, 660, 600, 50, DARKWOOD, 6, 6))
    c.item(sh, g(boots_(2.2)), 960, 656, 1, None)
    i = c.item(sh, rect(-260, -60, 520, 120, RED, 6, 10) + T("FOR SALE", 0, 30, 84, WHITE), 960, 830, 1, t0 + .3, "pop", rot=-3)
    for k, lk in enumerate((INV, SMALL2)):
        a = char(c, sh, (330, 1590)[k], 1010, 1.25, lk, (1, -1)[k], "think", "flat", t0, t1, k + 2)


# "Sell your best player and you no longer have your best player."
def hole(c, sh, t0, t1):
    PL.pitch(sh, False, "", INK2, sky=None) if False else PL.pitch(sh, True, "", INK2)
    for k in range(7):
        x = 300 + k * 220
        q = player(c, sh, "blu", x, (1040 if k % 2 == 0 else 1010), 1.05, 0, "rest", "smile", (4, 6, 8, 10, 7, 11, 2)[k], k, t0, t1, k)
        if k == 3:
            tn = W(c, "no longer", t0)
            c.tw(f'tl.to("{q.sel("pos")}",{{opacity:0,duration:.3}},{tn:.3f});')
            sh_ = c.item(sh, path("M-50 -60 V-210 Q-64 -260 -40 -292 A64 64 0 1 1 40 -292 Q64 -260 50 -210 V-60 Z", "none", 6).replace("/>", ' stroke-dasharray="18 14"/>').replace(INK, WHITE), x, 1030, 1.05, tn + .2, "fade")
        else:
            q.feel(W(c, "no longer", t0) + .5, "worried")


# "It also takes much more than luck."
def luck(c, sh, t0, t1):
    bg(sh, "desk")
    leaf = "".join(f'<g transform="rotate({a})">' + path("M0 0 C-90 -50 -80 -170 0 -120 C80 -170 90 -50 0 0 Z", "#6FA36A", 7) + "</g>" for a in (45, 135, 225, 315))
    c.item(sh, path("M0 0 Q40 160 130 230", sw=16, stroke="#4F7F4E") + leaf, 960, 480, 1.5, None)
    c.item(sh, T("LUCK", 0, 0, 120, CREAM), 960, 980, 1, t0 + .1, "fade")
    c.item(sh, line(-180, 0, 180, 0, RED, 16), 960, 942, 1, W(c, "more than", t0), "grow")


# "It needs scouts who find players before everyone else,"
def scouts(c, sh, t0, t1):
    hills(sh, sheep=True)
    a = char(c, sh, 420, 1010, 1.3, SCOUT, 1, "rest", "smile", t0, t1, 2)
    c.item(sh, g(telescope(1.0)), 690, 905, 1, None)
    q = player(c, sh, "blu", 1500, 850, .5, -1, "rest", "grin", 9, 2, t0, t1, 4)
    q.jump(t0 + .7)
    q.jump(t0 + 1.7)
    ring(c, sh, W(c, "find", t0) - .1, 1500, 745, 110, 150, BRICK, 10)


# "coaches who improve them,"
def coaches(c, sh, t0, t1):
    PL.pitch(sh, False, "", INK2) if False else hills(sh, sheep=False)
    sh.add("".join(path(f"M{860 + k * 210 - 34} 980 L{860 + k * 210} 890 L{860 + k * 210 + 34} 980 Z", "#E07B39", 5) for k in range(4)))
    a = char(c, sh, 420, 1000, 1.3, COACH, 1, "point", "smile", t0, t1, 2)
    q = player(c, sh, "blu", 760, 1030, .9, 1, "rest", "grin", 9, 2, t0, t1, 4)
    q.walk(t0, t1, 1610)


# "and a first team willing to play them."
def debut(c, sh, t0, t1):
    PL.pitch(sh, True, "", INK2)
    a = char(c, sh, 560, 1030, 1.25, COACH2, 1, "holdup", "smile", t0, t1, 2)
    hx, hy = hand_xy(560, 1030, 1.25, "holdup")
    c.item(sh, rect(-120, -80, 240, 160, BLACK, 6, 12) + T("19", 0, 44, 120, MONEY), hx + 80, hy - 60, 1, None)
    q = player(c, sh, "blu", 900, 1040, 1.05, 1, "rest", "smile", 19, 2, t0, t1, 4)
    q.walk(t0 + .3, t1, 1400)


# "Again and again."
def again(c, sh, t0, t1):
    bg(sh)
    c.item(sh, path("M-250 90 A265 265 0 1 1 50 262", stroke=INK2, sw=30) + path("M96 200 L36 262 L100 320", stroke=INK2, sw=30), 960, 530, 1, None)
    i = c.item(sh, p.football(90), 960, 530, 1, None)
    c.tween(i, t0, 1.3, "rotate(0)", "rotate(360)", "power1.inOut")


# "One more thing. Transfer proceeds are generally excluded from standard football revenue rankings."
def excluded(c, sh, t0, t1):
    bg(sh, "wall")
    sh.add(rect(190, 130, 820, 800, WHITE, 7, 8) + T("REVENUE RANKING", 600, 226, 62) + "".join(rect(250, 280 + k * 124, 700, 96, CREAM, 4, 6) + T(str(k + 1), 300, 346 + k * 124, 52) + rect(360, 320 + k * 124, 500 - k * 70, 18, INK2, 0, 8, .4) for k in range(5)))
    te = W(c, "excluded", t0)
    i = c.item(sh, folder("TRANSFERS", "#E9B7A4", 420, 300), 1480, 560, 1, t0 + .9, "right")
    slide(c, i, te - .6, .5, 0, 0, -250, 0, ease="power2.in")
    c.tween(i, te, .6, "translate(-250 0) scale(1)", "translate(40 40) scale(1)", "power2.out")
    c.item(sh, cross(64), 1120, 560, 1, te + .05, "pop") if False else None
    c.item(sh, rect(-16, -360, 32, 720, RED, 5, 8), 1070, 540, 1, te - .25, "grow")


# "And the fee a club receives for a player isn’t the same as the profit it makes on him."
def feeprofit(c, sh, t0, t1):
    bg(sh)
    tn = W(c, "isn’t", t0)
    sh.add(rect(260, 900, 1400, 12, INK, 0, 6))
    solid(c, sh, 560, 900, 380, 590, MONEY, None)
    sh.add(T("FEE", 560, 620, 100, CREAM))
    solid(c, sh, 1360, 900, 380, 260, MUSTARD, tn + .6)
    c.item(sh, T("PROFIT", 0, 0, 84), 1360, 796, 1, tn + .8, "fade")
    c.item(sh, nequal(1.5), 960, 600, 1, tn - .1, "pop")


# "That difference is one of the strangest ideas in football finance, and a story for another time."
def closebook(c, sh, t0, t1):
    bg(sh, "wall")
    a = char(c, sh, 960, 900, 1.35, ACCT, 0, "hold", "smile", t0, t1, 2)
    sh.add(rect(420, 700, 1080, 38, DARKWOOD, 6, 8) + rect(460, 738, 1000, 350, "#B98B5A", 6))
    tc = W(c, "and a story", t0)
    i = c.item(sh, path("M0 0 Q-130 -40 -290 -12 V-60 Q-130 -96 0 -50 Q130 -96 290 -60 V-12 Q130 -40 0 0 Z", WHITE, 6), 960, 700, 1, None)
    c.hide(i, tc + .2)
    c.item(sh, rect(-210, -64, 420, 64, "#7A2A45", 7, 8) + rect(-196, -52, 404, 20, CREAM, 3), 960, 700, 1, tc + .2, "fade", .08)
    a.pose(t0 + .4, "shrug")
    a.pose(tc + .1, "present")
    c.item(sh, sign("ANOTHER TIME", 460, 100, MUSTARD, INK, 54), 1560, 420, 1, tc + .6, "drop") if False else None


# "One more thing."
def onemore(c, sh, t0, t1):
    bg(sh, "wall")
    a = char(c, sh, 960, 1010, 1.4, ACCT, 0, "rest", "smile", t0, t1, 2)
    a.pose(t0 + .1, "holdup")
    hx, hy = hand_xy(960, 1010, 1.4, "holdup")
    c.item(sh, folder("TRANSFERS", "#E9B7A4", 300, 215), hx + 130, hy - 60, 1, t0 + .2, "pop")
