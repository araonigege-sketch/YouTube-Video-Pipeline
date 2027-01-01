"""Part 11: partners by the layer, and how big the commercial income got."""
from clubs import *


# "And clubs have learnt to sell it in layers."
def layers(c, sh, t0, t1):
    bg(sh)
    for k, (w, col, n) in enumerate(((1100, "#9CC4C0", "REGIONAL PARTNERS"), (860, "#CDBDE0", "OFFICIAL PARTNERS"), (620, MUSTARD, "MAIN SPONSOR"))):
        y = 850 - k * 190
        c.item(sh, path(f"M{-w / 2} 0 L{-w / 2 + 110} -170 H{w / 2 - 110} L{w / 2} 0 Z", col, 7) + T(n, 0, -64, 54), 960, y, 1, None if k == 0 else t0 + .1 + k * .45, "down")


# "An official airline, an official bank, an official tyre partner."
def officials(c, sh, t0, t1):
    bg(sh, "wall")
    c.item(sh, g(airliner(.82, "", INK2)), 400, 560, 1, None)
    c.item(sh, g(bankcard(.95, NAVY)), 980, 560, 1, W(c, "official bank", t0) - .15, "pop", rot=-6)
    c.item(sh, g(tyre(1.0)), 1540, 560, 1, W(c, "official tyre", t0) - .15, "left")
    for k, (n, x, w_) in enumerate((("AIRLINE", 400, None), ("BANK", 980, "official bank"), ("TYRES", 1540, "official tyre"))):
        printed(c, sh, t0 + .1 if w_ is None else W(c, w_, t0), "OFFICIAL " + n, x, 850, 46, "tag")


# "Global deals, and regional ones for individual countries,"
def regional(c, sh, t0, t1):
    hl = {"Nigeria": "#9CC4C0", "India": "#E9B7A4", "Brazil": "#B9CF9E", "Turkey": MUSTARD, "Mexico": "#CDBDE0", "Indonesia": "#E3C7A0"}
    ct = ("lagos", "mumbai", "sao", "istanbul", "singapore")
    g_ = world_map(c, sh, hl, [("london", a) for a in ct])
    tr = W(c, "regional", t0)
    c.item(sh, disc("manutd", 96), *g_["points"]["london"], 1, None) if False else c.item(sh, g(gshield(RED, 84)), *g_["points"]["london"], 1, None)
    for k, a in enumerate(ct):
        route(c, sh, g_, f"london-{a}", t0 + .05 + k * .08, .9, BRICK, 7)
        x, y = g_["points"][a]
        c.item(sh, (phone("", .42), minitv(96), tyre(.3), g(airliner(.24, "", INK2)), g(bankcard(.34, NAVY)))[k], x, y - 30, 1, tr - .1 + k * .2, "drop")


# "each with its own mix of advertising, player appearances and permission to use the club’s name."
def shoot(c, sh, t0, t1):
    bg(sh, "wall")
    sh.add(rect(430, 110, 900, 800, "#BFD6DA", 6, 4) + path("M430 910 Q880 1010 1330 910 L1400 1040 H360 Z", "#BFD6DA", 6))
    a = player(c, sh, "blu", 700, 980, 1.2, 1, "present", "grin", 10, 1, t0, t1, 2)
    b = player(c, sh, "blu", 1120, 980, 1.2, -1, "present", "grin", 7, 2, t0, t1, 3)
    c.item(sh, g(tyre(.85)), 910, 850, 1, None)
    sh.add(g(film_cam(1.25), 200, 1010))
    for k, t in enumerate((t0 + .7, W(c, "player appearances", t0) + .3, t0 + 3.6)):
        i = c.item(sh, rect(0, 0, 1920, 1080, WHITE, 0, 0, .45), 0, 0, 1, t, "fade", .04)
        c.tw(f'tl.to("#{i}",{{opacity:0,duration:.3}},{t + .08:.3f});')
    c.item(sh, rect(-250, -50, 500, 100, MUSTARD, 6, 10) + T("USE OF NAME", 0, 24, 64), 880, 190, 1, W(c, "permission", t0) - .1, "drop")


# "Among the world’s 20 highest-revenue clubs, commercial revenue reached €5.3 billion in the 2024 to 25 season,"
def b53(c, sh, t0, t1):
    bg(sh)
    tp = W(c, "€5.3", t0)
    c.item(sh, bigshirt_(), 470, 560, .9, None)
    for k in range(4):
        c.item(sh, rect(-130, -32, 260, 64, (WHITE, MUSTARD, "#BFD6DA", "#E9B7A4")[k], 4, 8) + T(("AIRLINE", "BANK", "TYRES", "PHONES")[k], 0, 15, 42), 470, 470 + k * 84, .92, t0 + .3 + k * .45, "pop", .25)
    printed(c, sh, t0 + .15, "COMMERCIAL REVENUE", 1370, 300, 54, "tag")
    pen(c, sh, tp - .1, "€5.3bn", 1370, 560, 230, INK, sfx="scribble")


def bigshirt_(s=.8, front=""):
    from a10 import bigshirt
    return bigshirt(s, "#7A2A45", front)


# "accounting for 43% of their combined revenue."
def _bar(c, sh, t=None, pct=True):
    c.item(sh, rect(-800, -120, 1600, 240, CREAM, 7, 12), 960, 560, 1, None)
    c.item(sh, rect(0, -120, 304, 240, MUSTARD, 7, 0) + T("19%", 152, 26, 70), 160, 560, 1, None)
    c.item(sh, rect(0, -120, 608, 240, "#7FA6C4", 7, 0) + T("38%", 304, 30, 84), 464, 560, 1, None)
    c.item(sh, rect(0, -120, 688, 240, "#C98A9E", 7, 0) + T("43%", 344, 34, 100), 1072, 560, 1, t, "fade")


def b43(c, sh, t0, t1):
    bg(sh, "desk")
    _bar(c, sh, W(c, "43%", t0) - .25)
    for n, x, t in (("MATCHDAY", 312, None), ("BROADCASTING", 768, None), ("COMMERCIAL", 1416, W(c, "43%", t0))):
        printed(c, sh, t0 + .05 if t is None else t, n, x, 370, 42, "card")


# "That makes it the largest of the three principal sources of ordinary football revenue, ahead of broadcasting and matchdays."
def podium(c, sh, t0, t1):
    bg(sh, "wall")
    tb, tm = W(c, "ahead", t0), W(c, "matchdays", t0)
    for k, (x, h, n) in enumerate(((960, 400, "1"), (580, 270, "2"), (1340, 170, "3"))):
        sh.add(rect(x - 190, 960 - h, 380, h, (MUSTARD, CREAM, CREAM)[k], 7, 6) + T(n, x, 960 - h / 2 + 30, 110))
    c.item(sh, bigshirt_(.44, rect(-232, -6, 464, 122, WHITE, 5, 10) + T("COMPANY", 0, 82, 78)), 960, 372, 1, t0 + .1, "drop")
    c.item(sh, tv(260, 156, pitch_tv(260, 156)), 580, 570, 1, tb - .1, "drop")
    c.item(sh, ticket("", 250, 140, MUSTARD), 1340, 710, 1, tm - .3, "drop")


# "Real Madrid alone earned €594 million commercially,"
def rm594(c, sh, t0, t1):
    bg(sh, "cork")
    pic(c, sh, t0, "bernabeu", "The Bernabéu", 620, 520, 900, 620, -2)
    c.item(sh, rect(-320, -190, 640, 380, CREAM, 6, 6) + circ(0, -166, 14, RED), 1490, 560, 1, None, rot=2)
    c.item(sh, badge("realmadrid", 120), 1490, 230, 1, t0 + .25, "drop")
    pen(c, sh, W(c, "€594", t0) - .1, "€594m", 1490, 620, 180, INK, sfx="scribble")


# "enough on its own to rank among the ten highest-revenue clubs in the world."
def rank10(c, sh, t0, t1):
    bg(sh)
    for k in range(10):
        x = 250 + k * 158
        h = 720 - k * 52
        sh.add(rect(x - 60, 930 - h, 120, h, "#DCD3BB" if k != 9 else "#DCD3BB", 5, 4) + T(str(k + 1), x, 990, 46))
    for k in range(9):
        j = c.item(sh, circ(0, 0, 17, GOLD, 4), 250 + k * 158, 930 - (720 - k * 52) - 40, 1, t0 + .9 + (8 - k) * .28, "pop", .2)
    i = c.item(sh, rect(-60, -262, 120, 262, "#C98A9E", 6, 4) + g(disc("realmadrid", 100), 0, -330) + rect(-50, -230, 100, 80, WHITE, 4, 8) + g(shirt("#7A2A45", "", .36), 0, -190), 1672, 930, 1, t0 + .3, "down") if False else c.item(sh, rect(-60, -262, 120, 262, "#C98A9E", 6, 4) + g(disc("realmadrid", 110), 0, -340) + g(shirt("#7A2A45", "", .44), 0, -130), 1672, 930, 1, t0 + .25, "down")


# "Much of that comes from people who will never set foot inside the Bernabéu."
def kidposter(c, sh, t0, t1):
    PL.base(sh, "#C9D6CF", "#B98B5A", 830)
    sh.add(rect(1290, 700, 560, 180, "#7FA6C4", 6, 20) + rect(1290, 640, 60, 370, DARKWOOD, 6, 6) + rect(1380, 660, 180, 80, WHITE, 5, 24) + rect(1330, 860, 520, 60, DARKWOOD, 5) + rect(1800, 790, 50, 220, DARKWOOD, 5, 6))
    c.item(sh, g(rect(-330, -230, 660, 460, WHITE, 6, 4) + X.logo(PH("bernabeu"), 0, 0, 408, 610)), 900, 380, 1, None)
    a = char(c, sh, 420, 1010, 1.15, {**KIDB, **C.casual(WHITE, "#22385E")}, 1, "rest", "smile", t0, t1, 2)
    a.look_at(t0 + .3, .5, -1)
    sh.add(rect(980, 860, 200, 160, "#C9A46A", 5, 8))
    i = c.item(sh, p.football(44), 900, 976, 1, None)
    slide(c, i, t0 + 1.0, 1.6, 0, 0, -250, 0, ease="power1.out")
    a.look_at(t0 + 2.2, -.1, 1)
    a.look_at(t0 + 3.2, .5, -1)


# "And because TV money is shared but a club’s name isn’t, commercial money is where some of the biggest gaps open up."
def sharednot(c, sh, t0, t1):
    bg(sh, "wall")
    tb = W(c, "but a club", t0)
    c.item(sh, pie_plate(), 520, 520, 1, None)
    c.item(sh, tv(180, 108, pitch_tv(180, 108)), 520, 500, 1, None)
    c.item(sh, rect(-270, -270, 540, 560, CREAM, 7, 14) + rect(-170, -30, 340, 190, "#CDBDE0", 6, 10) + T("NAME", 0, 100, 84), 1400, 520, 1, tb - .1, "pop")
    c.item(sh, padlock(1.3), 1400, 350, 1, tb + .35, "drop")
    printed(c, sh, t0 + .1, "SHARED", 520, 910, 56, "tag")
    printed(c, sh, tb + .2, "NOT SHARED", 1400, 910, 56, "red")


def pie_plate():
    return circ(0, 0, 330, WHITE, 7) + circ(0, 0, 290, "#BFD6DA", 6) + "".join(line(0, 0, 289 * math.cos(math.radians(k * 36)), 289 * math.sin(math.radians(k * 36)), INK, 5) for k in range(10))


def gaps(c, sh, t0, t1):
    bg(sh)
    sh.add(rect(0, 880, 760, 220, "#B9CF9E", 6) + rect(1160, 880, 760, 220, "#B9CF9E", 6))
    for k in range(4):
        i = c.item(sh, bundle(4, 190), 1560, 876 - k * 88, 1, None if k == 0 else t0 + .1 + k * .2, "down", .35)
    c.item(sh, bundle(1, 190), 300, 876, 1, None)
    a = char(c, sh, 560, 880, 1.05, SMALL, 1, "rest", "flat", t0, t1, 3)
    b = char(c, sh, 1300, 880, 1.05, BANKER, -1, "hips", "smile", t0, t1, 4)
    a.look_at(t0 + .5, 1, .8)
    a.feel(t0 + 1.2, "worried")
    stroke(c, sh, t0 + .6, "M780 950 H1140 M820 920 L780 950 L820 980 M1100 920 L1140 950 L1100 980", .6, BRICK, 10, 700)


# "In the Premier League, the traditional big six earned 73% of all commercial revenue that season."
def six73(c, sh, t0, t1):
    bg(sh)
    tp = W(c, "73%", t0)
    for k, n in enumerate(("arsenal", "chelsea", "liverpool", "mancity", "manutd", "spurs")):
        c.item(sh, disc(n, 130), 330 + k * 190, 240, 1, None if k == 0 else t0 + .1 + k * .2, "pop")
    c.item(sh, pl_badge(100), 1690, 200, 1, None)
    sh.add(rect(240, 420, 1100, 200, CREAM, 7, 10))
    c.item(sh, rect(0, 0, 1100 * .73, 200, "#C98A9E", 7, 10), 240, 420, 1, tp - .6, "left")
    pen(c, sh, tp - .1, "73%", 640, 850, 210, INK, sfx="scribble")
    sh.add("")
    printed(c, sh, tp + .9, "OTHER 14 CLUBS", 1260, 700, 46, "card")


# "Among the world’s 20 highest-revenue clubs,"
def rail(c, sh, t0, t1):
    bg(sh, "wall")
    for r_ in range(2):
        y = 200 + r_ * 420
        sh.add(line(140, y, 1780, y, STEEL2, 16))
        for k in range(10):
            n = r_ * 10 + k
            c.item(sh, path("M0 -62 q20 -16 8 -30 q-18 -10 -18 10 M0 -62 L-46 -30 M0 -62 L46 -30", sw=6) + g(shirt((WHITE, "#7A2A45", RED, NAVY, "#B8202B", "#7FB2D9", WHITE, RED, WHITE, "#2456A8", "#1F3F86", "#F0C22C", RED, "#7A2A45", RED, WHITE, BLACK, WHITE, RED, "#7A2A45")[n], "", .95), 0, 62), 226 + k * 163, y + 82, 1, None if n < 2 else t0 + n * .07, "drop", .3)


# "That makes it the largest of the three principal sources of ordinary football revenue,"
def threepiles(c, sh, t0, t1):
    bg(sh)
    sh.add(rect(300, 900, 1320, 14, INK, 0, 7))
    tl = W(c, "largest", t0)
    for k, (x, n) in enumerate(((520, 4), (960, 8), (1400, 9))):
        for q in range(n):
            c.item(sh, bundle(3, 250, "€"), x, 898 - q * 70, 1, None if q == 0 else t0 + .1 + q * .12 + k * .1, "down", .3)
    ring(c, sh, tl + .9, 1400, 620, 220, 360, BRICK, 10)


# "In the Premier League, the traditional big six"
def sixcrests(c, sh, t0, t1):
    bg(sh, "cork")
    c.item(sh, pl_badge(130), 960, 190, 1, None)
    for k, n in enumerate(("arsenal", "chelsea", "liverpool", "mancity", "manutd", "spurs")):
        c.item(sh, badge(n, 210), 480 + (k % 3) * 480, 480 + (k // 3) * 320, 1, t0 + .25 + k * .22, "drop", .3, rot=(-2, 2, -1)[k % 3])


# "in the 2024 to 25 season,"
def b53season(c, sh, t0, t1):
    bg(sh, "wall")
    sh.add(rect(160, 860, 1600, 30, DARKWOOD, 6, 8))
    for k in range(5):
        c.item(sh, rect(-120, -260, 240, 260, ("#B8333B", NAVY, INK2, MUSTARD, "#7A2A45")[k], 6, 6) + rect(-92, -210, 184, 60, CREAM, 4, 4) + T(("AIRLINE", "BANK", "TYRES", "PHONES", "WATCHES")[k], 0, -168, 30), 440 + k * 260, 860, 1, None if k == 0 else t0 + .1 + k * .2, "drop", .3)
    printed(c, sh, t0 + .9, "2024–25", 960, 380, 62, "pill")
