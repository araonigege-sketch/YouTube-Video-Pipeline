"""Part 6: how big the league's cake is, and how it is cut."""
from clubs import *


def cake(w, h, s=1.0, col="#F3C7B4"):
    """A plain round cake on a stand (origin = the plate)."""
    return g(rect(-w * .6, 0, w * 1.2, 18, STEEL2, 5, 9) + rect(-w / 2, -h, w, h, col, 6, 18) + path(f"M{-w / 2 + 3} {-h + 34} " + " ".join(f"q{w / 16 - .4:.1f} 40 {w / 8 - .8:.1f} 0" for _ in range(8)) + f" V{-h + 14} Q{w / 2 - 4} {-h + 2} {w / 2 - 20} {-h + 2} H{-w / 2 + 20} Q{-w / 2 + 4} {-h + 2} {-w / 2 + 3} {-h + 14} Z", WHITE, 5), s=s)


def knife_(s=1.0):
    return g(path("M0 0 H300 Q330 -2 322 -40 L0 -46 Z", STEEL) + rect(-150, -50, 156, 54, DARKWOOD, 5, 14), s=s)


# "But how much an individual club receives depends on two things."
def twothings(c, sh, t0, t1):
    bg(sh, "wall")
    a = char(c, sh, 960, 1010, 1.4, YOU, 0, "think", "flat", t0, t1, 2)
    tt = W(c, "two things", t0)
    for k, x in enumerate((400, 1520)):
        c.item(sh, envelope(460, 300, "", (MUSTARD, "#BFD6DA")[k]) + circ(0, 46, 50, CREAM) + T(str(k + 1), 0, 68, 62), x, 520, 1, None if k == 0 else tt - .6, "pop", rot=(-4, 4)[k])
    a.look_at(t0 + .6, -1, -.1)
    a.look_at(tt - .1, 1, -.1)


# "How valuable its league is,"
def valuable(c, sh, t0, t1):
    bg(sh)
    sh.add(rect(150, 850, 1620, 16, INK, 0, 8))
    c.item(sh, cake(780, 440), 640, 832, 1, None)
    c.item(sh, pl_badge(140), 640, 660, 1, None)
    c.item(sh, cake(300, 150, 1.0, "#DCE3C8"), 1420, 832, 1, t0 + .25, "down")


# "and how that league shares the money."
def slices(c, sh, t0, t1):
    bg(sh, "desk")
    sh.add(circ(960, 540, 420, WHITE, 7) + circ(960, 540, 360, "#F3C7B4", 6) + circ(960, 540, 318, WHITE, 4))
    for k in range(8):
        a = math.radians(k * 45)
        stroke(c, sh, t0 + .1 + k * .16, f"M960 540 L{960 + 358 * math.cos(a):.0f} {540 + 358 * math.sin(a):.0f}", .2, INK, 8, 400)
    i = c.item(sh, knife_(1.1), 1330, 880, 1, None, rot=222)
    slide(c, i, t0 + .1, 1.4, 180, 120, 0, -60)


# "In the Premier League, half of the UK broadcast money is split equally,"
def _pl_pie(c, sh, x, y, r, t=(None, None, None)):
    return pie(c, sh, x, y, r, (.5, .25, .25), ("#CDBDE0", MUSTARD, "#9CC4C0"), t)


def half(c, sh, t0, t1):
    bg(sh)
    sh.add(circ(640, 540, 350, "#E4DFD0", 6))
    th = W(c, "half", t0)
    d = lambda a0, a1: f"M0 0 L{350 * math.sin(a0):.1f} {-350 * math.cos(a0):.1f} A350 350 0 0 1 {350 * math.sin(a1):.1f} {-350 * math.cos(a1):.1f} Z"
    c.item(sh, f'<path d="{d(0, math.pi)}" fill="#CDBDE0" {p.S} stroke-width="6"/>', 640, 540, 1, th - .1, "grow")
    c.item(sh, pl_badge(130), 1420, 260, 1, None)
    printed(c, sh, W(c, "split", t0) - .1, "HALF: EQUAL SHARES", 1420, 520, 56, "card")
    for k in range(10):
        c.item(sh, gshield(GCOLS[k % 8], 66), 1150 + (k % 5) * 135, 690 + (k // 5) * 140, 1, W(c, "split", t0) + k * .05, "pop", .25)


# "a quarter depends on league position,"
def quarter1(c, sh, t0, t1):
    bg(sh)
    _pl_pie(c, sh, 560, 540, 300, (None, None, None))
    c.item(sh, T("1/4", 0, 0, 84), 430, 668, 1, None)
    for k in range(8):
        w = 620
        c.item(sh, rect(-w / 2, -38, w, 76, WHITE if k else MUSTARD, 4, 6) + T(str(k + 1), -w / 2 + 50, 15, 42) + g(gshield(GCOLS[k], 46), -w / 2 + 130, -2) + rect(-w / 2 + 190, -8, 330 - k * 26, 16, INK2, 0, 8, .4), 1400, 200 + k * 92, 1, None if k < 2 else t0 + .05 + k * .07, "pop", .25)


# "and a quarter on how often a club appears live on UK television."
def quarter2(c, sh, t0, t1):
    bg(sh)
    _pl_pie(c, sh, 560, 540, 300, (None, None, None))
    c.item(sh, T("1/4", 0, 0, 84), 430, 458, 1, None)
    c.item(sh, tv(680, 390, pitch_tv(680, 390)), 1390, 480, 1, None)
    i = c.item(sh, p.football(32), 1390, 490, 1, None)
    slide(c, i, t0 + .1, 3.4, -240, 70, 230, -70, ease="sine.inOut")
    c.item(sh, rect(-76, -34, 152, 68, RED, 5, 10) + T("LIVE", 0, 17, 46, WHITE), 1140, 340, 1, W(c, "live", t0) - .15, "pop")


# "International rights and central sponsorship deals are added on top,"
def ontop(c, sh, t0, t1):
    bg(sh, "wall")
    sh.add(rect(500, 860, 920, 20, STEEL2, 5, 10) + rect(900, 880, 120, 200, STEEL2, 5))
    c.item(sh, g(layer(820, 210, "#CDBDE0", "UK BROADCAST")), 960, 858, 1, None)
    c.item(sh, g(layer(680, 190, "#9CC4C0", "INTERNATIONAL RIGHTS", INK, 40)), 960, 648, 1, t0 + .25, "down")
    c.item(sh, g(layer(540, 170, MUSTARD, "SPONSORS")), 960, 458, 1, W(c, "sponsorship", t0) - .25, "down")
    c.item(sh, pl_badge(96, False), 960, 226, 1, W(c, "on top", t0) - .2, "drop")


# "with part of the growth in international broadcast income also linked to league position."
def growth(c, sh, t0, t1):
    to = ("new_york", "sao", "lagos", "mumbai", "singapore", "tokyo", "sydney")
    g_ = world_map(c, sh, {"United Kingdom": UK_FILL}, [("london", a) for a in to])
    for k, a in enumerate(to):
        route(c, sh, g_, f"london-{a}", t0 + .05 + k * .1, 1.0, "#6B4A94", 7)
        x, y = g_["points"][a]
        c.item(sh, minitv(100), min(x, 1850), y, 1, None if k == 0 else t0 + .5 + k * .15, "pop")
    c.item(sh, pl_badge(84), *g_["points"]["london"], .8, None)
    printed(c, sh, t0 + .3, "INTERNATIONAL RIGHTS", 960, 1010, 44, "tag")
    printed(c, sh, W(c, "league position", t0) - .15, "BY POSITION", 960, 900, 44, "pill")


# "In the 2024 to 25 season, every club received around £97 million"
def every97(c, sh, t0, t1):
    bg(sh)
    printed(c, sh, t0 + .1, "2024–25", 280, 130, 50, "pill")
    for k, n in enumerate(PL2425):
        c.item(sh, disc(n, 104), 220 + (k % 5) * 190, 300 + (k // 5) * 190, 1, None if k < 3 else t0 + .05 + k * .07, "pop", .3)
    tp = W(c, "£97", t0)
    pen(c, sh, tp - .15, "£97m", 1500, 540, 230, INK, sfx="scribble")
    printed(c, sh, tp + .7, "EACH", 1500, 720, 52, "tag")


# "from equal shares of broadcasting and central commercial income alone."
def pigeon(c, sh, t0, t1):
    bg(sh, "wall")
    sh.add(rect(330, 130, 1260, 780, DARKWOOD, 7, 8))
    for k in range(20):
        x, y = 470 + (k % 5) * 245, 230 + (k // 5) * 186
        sh.add(rect(x - 108, y - 78, 216, 156, "#5A3C24", 4, 4))
        c.item(sh, g(envelope(176, 100, "", CREAM)) , x, y + 18, 1, None if k < 2 else t0 + .05 + k * .11, "down", .3)
        sh.add(g(disc(PL2425[k], 52), x - 78, y - 50, .62))


# "Each place in the table was worth roughly £2.7 million more."
def place27(c, sh, t0, t1):
    bg(sh)
    for k in range(7):
        h = 90 + k * 92
        c.item(sh, rect(-95, -h, 190, h, ("#E3D6B4", "#DCCB9E")[k % 2], 6), 330 + k * 190, 960, 1, None if k < 2 else t0 + .04 * k, "up", .35)
    a = player(c, sh, "blu", 520, 960 - 182, .74, 1, "rest", "smile", 10, 1, t0, t1, 2)
    tp = W(c, "£2.7", t0)
    for k in range(3):
        a.move(t0 + .7 + k * .75, .4, x=710 + k * 190, y=960 - 274 - k * 92)
    pen(c, sh, tp - .1, "+£2.7m", 470, 300, 190, INK, sfx="scribble")
    printed(c, sh, tp + .7, "PER PLACE", 470, 440, 48, "tag")


# "And champions Liverpool, shown live 30 times on UK television,"
def liv30(c, sh, t0, t1):
    bg(sh)
    c.item(sh, badge("liverpool", 260), 330, 520, 1, None)
    for k in range(30):
        c.item(sh, rect(-74, -48, 148, 96, BLACK, 0, 8) + rect(-66, -40, 132, 80, "#7FB07A", 0, 3) + circ(0, 0, 18, "none", 3).replace(INK, WHITE), 700 + (k % 6) * 190, 220 + (k // 6) * 140, 1, None if k < 2 else t0 + .2 + k * .1, "pop", .2)
    printed(c, sh, W(c, "30 times", t0) - .1, "30 LIVE MATCHES", 1175, 930, 50, "card")


# "earned £24.9 million in facility fees," / "against £8.9 million for Ipswich, shown just 10 times."
def _fees(c, sh, t1_=None, t2=None, t10=None):
    bg(sh)
    sh.add(rect(330, 880, 1260, 12, INK, 0, 6))
    c.item(sh, badge("liverpool", 104), 640, 980, 1, None)
    solid(c, sh, 640, 880, 300, 24.9 * 22, "#B8202B", t1_)


def liv_fee(c, sh, t0, t1):
    _fees(c, sh, t0 + .05)
    printed(c, sh, W(c, "£24.9", t0) - .1, "£24.9m", 640, 260, 70, "card")
    printed(c, sh, W(c, "facility", t0) - .1, "FACILITY FEES", 1280, 260, 50, "tag")


def ips_fee(c, sh, t0, t1):
    _fees(c, sh)
    c.item(sh, T("£24.9m", 0, 0, 70), 640, 300, 1, None)
    c.item(sh, badge("ipswich", 104), 1280, 980, 1, None)
    solid(c, sh, 1280, 880, 300, 8.9 * 22, IPS, t0 + .05)
    pen(c, sh, t0 + .2, "£8.9m", 1280, 570, 170, INK, sfx="scribble")
    for k in range(10):
        c.item(sh, rect(-44, -28, 88, 56, BLACK, 0, 6) + rect(-38, -22, 76, 44, "#7FB07A", 0, 2), 1070 + (k % 5) * 104, 320 + (k // 5) * 72, 1, W(c, "10 times", t0) - .6 + k * .07, "pop", .2)


# "The result is that a relatively small club can plug into an enormously valuable product"
def plugin(c, sh, t0, t1):
    bg(sh, "wall")
    c.item(sh, socket(1.25), 1400, 440, 1, None)
    c.item(sh, pl_badge(110), 1400, 800, 1, None)
    tp = W(c, "plug", t0)
    i = c.item(sh, g(plug(1.3)) + path("M-240 0 Q-420 20 -470 230", stroke=INK, sw=16) + path("M-240 0 Q-420 20 -470 230", stroke=INK2, sw=9), 800, 440, 1, None)
    slide(c, i, tp - .2, 1.0, 0, 0, 330, 0)
    a = char(c, sh, 330, 1010, 1.15, SMALL, 1, "rest", "smile", t0, t1, 3)
    a.pose(tp - .4, "present")


# "simply by being in the league."
def lights_on(c, sh, t0, t1):
    evening(sh)
    c.item(sh, g(small_stand(1.35, BRE, "", True, False)), 960, 900, 1, None)
    c.item(sh, g(small_stand(1.35, BRE, "", True, True)), 960, 900, 1, t0 + .45, "fade", .15)
    c.sfx_at(t0 + .45, "click")
