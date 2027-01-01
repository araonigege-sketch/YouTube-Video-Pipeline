"""Part 16: found in Ecuador, sold from Brighton, and still paying the club that taught him."""
from clubs import *


# "Brighton does something similar through scouting."
def scouting(c, sh, t0, t1):
    hills(sh, sheep=False)
    sh.add(rect(900, 820, 960, 12, WHITE, 0) + PL.goal(1560, 830, .6))
    a = char(c, sh, 470, 1020, 1.4, SCOUT, 1, "holdup", "smile", t0, t1, 2)
    hx, hy = hand_xy(470, 1020, 1.4, "holdup")
    c.item(sh, g(notebook(.9)), hx + 30, hy - 30, 1, None)
    c.item(sh, badge("brighton", 130), 960, 230, 1, t0 + .15, "drop")
    for k in range(2):
        q = player(c, sh, "blu", 1180 + k * 260, 960, .7, (1, -1)[k], "rest", "grin", (8, 9)[k], k, t0, t1, k + 3)
        q.jump(t0 + .5 + k * .5)
    i = c.item(sh, p.football(24), 1230, 944, 1, None)
    slide(c, i, t0 + .2, 1.2, 0, 0, 170, 0, ease="sine.inOut")


# "In 2021, it signed a teenage midfielder from Independiente del Valle in Ecuador for a reported £4.5 million."
def ecuador(c, sh, t0, t1):
    CITY["brighton2"] = (-0.14, 50.8)
    g_ = world_map(c, sh, {"Ecuador": MUSTARD, "United Kingdom": UK_FILL}, [("quito", "brighton2")], box=((-110, 60), (30, -25)))
    x, y = g_["points"]["quito"]
    x2, y2 = g_["points"]["brighton2"]
    printed(c, sh, W(c, "Independiente", t0) - .1, "INDEPENDIENTE DEL VALLE", x + 330, y + 120, 40, "card")
    pin(c, sh, g_, "quito", W(c, "Independiente", t0) - .2)
    c.item(sh, disc("brighton", 130), x2, y2, 1, None)
    fly(c, sh, g_, "quito-brighton2", W(c, "Ecuador", t0), 1.3, p.football(40), .8)
    printed(c, sh, W(c, "Ecuador", t0) - .1, "ECUADOR", x + 330, y + 30, 50, "tag")
    printed(c, sh, t0 + .1, "2021", 250, 160, 60, "pill")


def boot45(c, sh, t0, t1):
    andes(sh)
    a = player(c, sh, "blu", 620, 1010, 1.1, 1, "rest", "smile", 23, 1, t0, t1, 3)
    i = c.item(sh, p.football(34), 720, 980, 1, None)
    slide(c, i, t0 + .1, .6, 0, 0, 90, -50)
    b = char(c, sh, 1060, 1010, 1.3, SCOUT2, -1, "present", "smile", t0, t1, 4)
    c.item(sh, rect(-210, -100, 420, 200, CREAM, 6, 8) + T("£4.5m", 0, 42, 110), 1540, 420, 1, W(c, "£4.5", t0) - .15, "pop")


# "Two and a half years later, Chelsea agreed an initial fee of £100 million for Moisés Caicedo,"
def later(c, sh, t0, t1):
    bg(sh, "cork")
    for k, (m, n) in enumerate((("2021", "brighton"), ("2023", "chelsea"))):
        t = None if k == 0 else W(c, "Chelsea", t0) - .25
        c.item(sh, rect(-230, -270, 460, 540, WHITE, 6, 8) + rect(-230, -270, 460, 130, RED, 6, 8) + T(m, 0, -178, 92, WHITE) + g(disc(n, 220), 0, 70), 520 + k * 880, 520, 1, t, "drop", rot=(-3, 3)[k])
    arrow(c, sh, t0 + .4, 800, 520, 1110, 520, INK, 0, 14)


def caicedo(c, sh, t0, t1):
    bg(sh, "cork")
    if PH("caicedo"):
        pic(c, sh, t0, "caicedo", "Moisés Caicedo", 620, 520, 620, 700, -2)
    else:
        c.item(sh, name_card("MOISÉS CAICEDO", 500, 150), 560, 420, 1.75, None, rot=-2)
        c.item(sh, disc("brighton", 150), 460, 740, 1, None)
        c.item(sh, disc("chelsea", 150), 780, 740, 1, None)
        arrow(c, sh, t0 + .1, 555, 740, 685, 740, INK, 0, 10)
    c.item(sh, rect(-350, -180, 700, 360, CREAM, 6, 6), 1440, 430, 1, None, rot=2)
    pen(c, sh, W(c, "£100", t0) - .1, "£100m", 1440, 490, 200, INK, surface="cream", sfx="scribble")


# "And the money doesn’t always stop there."
def dontstop(c, sh, t0, t1):
    bg(sh, "wall")
    sh.add(line(0, 940, 1920, 940, INK, 6))
    i = c.item(sh, coin(150), 0, 0, 1, None)
    c.tween(i, t0, max(1.6, t1 - t0), "translate(0 788) rotate(0)", "translate(1500 788) rotate(420)", "none")


# "Clubs can negotiate sell-on clauses, entitling them to a share of a future transfer fee or profit if the player moves again."
def sellon(c, sh, t0, t1):
    bg(sh, "desk")
    c.item(sh, big_sheet(680, 840, 7, "CONTRACT"), 620, 540, 1, None, rot=-2)
    c.item(sh, rect(-270, -60, 540, 120, MUSTARD, 6, 8) + T("SELL-ON CLAUSE", 0, 22, 56), 630, 660, 1, W(c, "sell-on", t0) - .15, "pop", rot=-2)
    c.item(sh, circ(0, 0, 250, "#DCE3C8", 7), 1400, 520, 1, t0 + .8, "pop")
    c.item(sh, wedge(250, .2, MUSTARD), 1400, 520, 1, W(c, "share", t0) - .15, "fade")
    printed(c, sh, W(c, "share", t0) + .1, "A SHARE", 1400, 850, 52, "tag")


def string_(c, sh, t0, t1):
    bg(sh, "wall")
    cols = ("#7FB2D9", "#C86A3C", "#5C9A57")
    for k in range(3):
        c.item(sh, gshield(cols[k], 190), 330 + k * 630, 330, 1, None)
    a = player(c, sh, "blu", 620, 1000, 1.0, 1, "rest", "smile", 10, 1, t0, t1, 3)
    tm = W(c, "moves", t0)
    a.walk(t0 + .2, t0 + 1.2, 960)
    a.walk(tm - .2, tm + .9, 1590)
    for k in range(4):
        j = c.item(sh, coin(36), 1590, 330, 1, tm + .5 + k * .14, "fade", .05)
        slide(c, j, tm + .5 + k * .14, .8, 0, 0, -1260, 0, ease="sine.inOut")


# "And FIFA’s solidarity mechanism distributes up to 5% of eligible international transfer fees among the clubs that helped train the player."
def fifa5(c, sh, t0, t1):
    bg(sh)
    tp = W(c, "5%", t0)
    c.item(sh, badge("fifa", 130), 300, 210, 1, None)
    c.item(sh, rect(-800, -90, 1600, 180, "#DCE3C8", 7, 10) + T("TRANSFER FEE", 60, 26, 72), 960, 470, 1, t0 + .2, "pop")
    c.item(sh, rect(0, -90, 80, 180, MUSTARD, 7, 6), 160, 470, 1, tp - .2, "fade")
    pen(c, sh, tp - .05, "5%", 360, 820, 220, INK, sfx="scribble")
    arrow(c, sh, tp + .5, 230, 700, 205, 580, INK, 0, 10)
    printed(c, sh, tp + .7, "UP TO", 330, 900, 46, "tag") if False else None


def trainclubs(c, sh, t0, t1):
    hills(sh, sheep=False)
    for k in range(3):
        x = 380 + k * 580
        sh.add(g(small_stand(.52, GCOLS[k + 1], "", False), x, 850))
        c.item(sh, g(envelope(190, 120, "", CREAM) + T("£", 0, 46, 56, MONEY)), x, (560, 560, 470)[k], 1, None if k == 0 else t0 + .1 + k * .35, "drop")
        q = player(c, sh, "blu", x, 1010, (.55, .7, .9)[k], 0, "rest", "smile", 10, 1, t0, t1, k + 1)


# "So a small academy can still get paid years later,"
def oldcoach(c, sh, t0, t1):
    PL.base(sh, "#D8CDB2", "#B98B5A", 820)
    sh.add(rect(130, 130, 520, 380, "#CFE0DC", 7, 4) + rect(130, 380, 520, 130, "#8DB183", 5) + g(PL.goal(390, 400, .32)) + line(390, 130, 390, 510, CREAM, 14))
    sh.add(rect(1290, 190, 300, 240, WHITE, 7, 4) + rect(1315, 215, 250, 190, "#CFE0DC", 4) + "".join(g(shirt("#4F7FB8", "", .36), 1365 + k * 74, 330) + circ(1365 + k * 74, 288, 18, ("#FBF5E6", "#B98A62", "#8A5A3A")[k], 4) for k in range(3)))
    a = char(c, sh, 820, 1000, 1.35, {**COACH2, "hair_color": "#D9D3C4"}, 1, "rest", "flat", t0, t1, 3)
    b = char(c, sh, 1700, 1000, 1.25, {**fan_in(1, "#B8433B")}, -1, "rest", "smile", t0, t1, 4)
    b.walk(t0, t0 + 1.2, 1220)
    e = c.item(sh, envelope(230, 150, "", WHITE) + T("£", 0, 56, 66, MONEY), 1015, 730, 1, t0 + 1.3, "pop", rot=-4)
    b.pose(t0 + 1.2, "present")
    a.pose(t0 + 1.5, "present").feel(t0 + 1.7, "shocked")
    a.feel(t0 + 2.6, "happy")


# "when a player it developed moves between two giants."
def giants(c, sh, t0, t1):
    sky_scene(sh, 850)
    sh.add(g(stad(640, "#8C2F39"), 400, 852) + g(stad(640, NAVY), 1520, 852))
    a = player(c, sh, "blu", 560, 1030, 1.15, 1, "wave", "smile", 10, 1, t0, t1, 3)
    a.walk(t0 + .4, t1 - .2, 1330)


# "with up to £15 million more in add-ons."
def addons(c, sh, t0, t1):
    bg(sh, "wall")
    t15 = W(c, "£15", t0)
    sh.add(rect(420, 880, 1080, 30, DARKWOOD, 6, 8))
    c.item(sh, rect(-420, -320, 840, 320, NAVY, 7, 8) + T("£100m", 0, -116, 130, CREAM), 960, 880, 1, None)
    c.item(sh, rect(-420, -130, 840, 130, MUSTARD, 7, 8) + T("UP TO £15m", 0, -40, 78), 960, 560, 1, t15 - .2, "drop")
    for k in range(3):
        c.item(sh, (g(p.football(46)), g(cup(.5), 0, 40), star5(0, 0, 50, GOLD))[k], 760 + k * 200, 340, 1, t15 + .35 + k * .2, "drop")


# "And FIFA’s solidarity mechanism"
def fifaletter(c, sh, t0, t1):
    bg(sh, "desk")
    c.item(sh, rulebook("SOLIDARITY", None, NAVY, 480, 620), 960, 560, 1, None, rot=-2)
    c.item(sh, badge("fifa", 150), 950, 760, 1, t0 + .2, "pop", rot=-2)
