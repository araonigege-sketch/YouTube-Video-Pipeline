"""Part 6: Barcelona sells the rights to 475 seats that do not exist yet."""
from stadia import *


# "Barcelona discovered just how important stadium income could become at the end of 2024."
def barca24(c, sh, t0, t1):
    bg(sh, "sky", horizon=860)
    clouds(c, sh, t0, t1, (700, 150, .9), (1100, 260, .7))
    sh.add(tower_crane(700, 1.0, 1).replace("<g ", '<g data-k="a" ', 1).join(["", ""]) if False else g(tower_crane(700), 420, 880) + g(tower_crane(620, 1.0, -1), 1560, 880))
    c.item(sh, campnou(1.0, works=True), 960, 900, 1, None)
    printed(c, sh, W(c, "end of 2024", t0) - .1, "END OF 2024", 960, 990, 56, "pill")


# "With the club struggling to satisfy La Liga’s financial rules,"
def rules_(c, sh, t0, t1):
    bg(sh, "wall")
    a = char(c, sh, 1420, 1000, 1.4, LIGAO, -1, "cross", "flat", t0, t1, 3)
    c.item(sh, rulebook("FINANCIAL|RULES", "laliga", RED, 430, 560), 960, 470, 1, None)
    b = char(c, sh, 480, 1000, 1.4, BEX, 1, "think", "flat", t0, t1, 4)
    b.pose(W(c, "satisfy", t0), "facepalm")


# "it agreed to sell long-term rights to 475 VIP seats at the Camp Nou"
def seats475(c, sh, t0, t1):
    bg(sh, "wall")
    tv_ = W(c, "475", t0)
    for r_ in range(2):
        for k in range(5):
            x, y = 330 + k * 315, 640 + r_ * 300
            c.item(sh, vseat(GRANA, .98), x, y, 1, None)
            if (r_, k) in ((0, 1), (0, 3), (1, 0), (1, 2), (1, 4)):
                c.item(sh, sign("SOLD", 130, 54, MUSTARD, INK, 30), x, y - 175, 1, t0 + .3 + (k + r_) * .2, "pop")
    printed(c, sh, tv_ - .1, "475 VIP SEATS", 960, 190, 66, "card")


# "to two Middle Eastern investors, in deals valued at around €100 million."
def investors(c, sh, t0, t1):
    hl = {"Spain": "#E3B8A8", "United Arab Emirates": "#CFE0A8", "Qatar": "#CFE0A8", "Saudi Arabia": "#E6DFB8", "Oman": "#E6DFB8", "Kuwait": "#E6DFB8", "Iraq": "#E6DFB8", "Jordan": "#E6DFB8", "Bahrain": "#CFE0A8"}
    g_ = world_map(c, sh, hl, [("barcelona", "dubai")], box=((-12, 56), (66, 14)), rotate=-25)
    x, y = g_["points"]["barcelona"]
    c.item(sh, badge("barcelona", 130), x, y - 20, 1, None)
    route(c, sh, g_, "barcelona-dubai", t0 + .2, 1.3)
    fly(c, sh, g_, "barcelona-dubai", t0 + .2, 1.3, vseat(GRANA, 1.0), .6)
    X1, Y1 = g_["points"]["dubai"]
    for k, (x_, lk) in enumerate(((X1 + 190, INV3), (X1 + 380, INV2))):
        a = char(c, sh, x_, Y1 + 20, .85, lk, -1, "rest", "smile", t0, t1, 3 + k)
        a.enter(t0 + 1.0 + k * .2, "pop")


def hundred(c, sh, t0, t1):
    bg(sh, "desk")
    tv_ = W(c, "€100", t0)
    cheque(c, sh, None, "FC Barcelona", "100m", 960, 560, 1.3, write_t=tv_ - .5, cur="€", words="One hundred million euros")


# "The seats hadn’t even been built yet."
def not_built(c, sh, t0, t1):
    """A moment: a bare concrete tier, a builder, and dotted lines where the seats will be."""
    bg(sh, "sky", horizon=940)
    for k in range(4):
        sh.add(rect(0, 560 + k * 130, 1920, 140, ("#D5CFC0", "#C9C3B3", "#BDB7A7", "#B1AB9B")[k], 5))
    for k in range(3):
        for q in range(7):
            x, y = 190 + q * 260 + (k % 2) * 60, 560 + k * 130
            c.item(sh, f'<path d="M-44 -96 h88 v66 h-88 Z M-44 -24 h88" fill="none" stroke="{INK}" stroke-width="5" stroke-dasharray="12 10"/>', x, y, 1, t0 + .3 + (q + k) * .05, "fade", .25)
    sh.add(g(tower_crane(400), 1560, 560))
    a = char(c, sh, 620, 1040, 1.35, builder("short", "#DDB592"), 1, "hips", "flat", t0, t1, 3)
    c.item(sh, hardhat(1.35), 626, 1040 - 1.35 * 412, 1, None)


# "Barcelona presented the transaction as crucial to restoring its financial compliance."
def crucial(c, sh, t0, t1):
    bg(sh, "sky", horizon=960)
    tc = W(c, "crucial", t0)
    sh.add(rect(0, 960, 1920, 120, "#8FB3C4", 0))
    sh.add(rect(-10, 620, 640, 470, "#B98A6A", 6) + rect(1290, 620, 640, 470, "#B98A6A", 6) + "".join(line(-10, y, 630, y, INK, 3, .25) + line(1290, y, 1930, y, INK, 3, .25) for y in range(680, 1080, 60)))
    a = char(c, sh, 360, 622, 1.05, BEX, 1, "rest", "flat", t0, t1, 3)
    sh.add(g(sign("COMPLIANCE", 380, 90, INK2, post=150), 1600, 480))
    c.item(sh, rect(-340, 0, 680, 70, MUSTARD, 6, 6) + T("475 SEATS", 0, 52, 48), 960, 606, 1, tc - .3, "drop")
    a.walk(tc + .6, t1, 980)


# "La Liga subsequently disputed how the income had been recognised," / "and the registration of two players became the subject of a separate appeal."
def disputed(c, sh, t0, t1):
    bg(sh, "wall")
    td = W(c, "disputed", t0)
    a = char(c, sh, 400, 1000, 1.4, LIGAO, 1, "point", "flat", t0, t1, 3)
    b = char(c, sh, 1540, 1000, 1.4, BEX, -1, "rest", "flat", t0, t1, 4)
    c.item(sh, rect(-250, -310, 500, 620, WHITE, 6, 6) + T("INCOME", 0, -220, 54) + "".join(rect(-180, y, w, 12, INK2, 0, 6, .25) for y, w in ((-160, 360), (-120, 320), (190, 360), (230, 260))) + T("€100m", 0, 30, 90), 970, 440, 1, None)
    ring(c, sh, td + .1, 970, 440, 190, 80, BRICK, 10)
    b.pose(td + .7, "shrug")


def two_players(c, sh, t0, t1):
    bg(sh, "wall")
    tw, ta = W(c, "two players", t0), W(c, "appeal", t0)
    for k, x in enumerate((420, 840)):
        c.item(sh, rect(-170, -250, 340, 500, WHITE, 6, 10) + rect(-170, -250, 340, 74, INK2, 6, 10) + T("REGISTRATION", 0, -200, 32, WHITE) + g(barca_shirt(), 0, 20, 1.15) + rect(-110, 186, 220, 12, INK2, 0, 6, .25), x, 520, 1, None if k == 0 else tw + .1, "pop", rot=(-3, 3)[k])
    c.item(sh, court(1.15, "APPEAL"), 1450, 880, 1, ta - .3, "up")


def barca_shirt():
    o = "".join(rect(-52 + k * 26, -88, 26, 186, GRANA if k % 2 else BLAU, 0) for k in range(4))
    return shirt(BLAU, f'<g>{"".join(rect(-50 + k * 25, -84 if 0 < k < 3 else -70, 25, 182 if 0 < k < 3 else 168, GRANA if k % 2 == 0 else BLAU, 0) for k in range(4))}</g>' + path("M-50 -90 L-24 -102 Q0 -84 24 -102 L50 -90 L96 -44 L62 -14 L52 -26 L52 100 L-52 100 L-52 -26 L-62 -14 L-96 -44 Z"), 1.0, GOLD)


# "But consider what Barcelona was attempting."
def consider(c, sh, t0, t1):
    bg(sh, "sky", horizon=860)
    c.item(sh, campnou(.8, works=True), 1290, 900, 1, None)
    a = char(c, sh, 420, 1020, 1.45, BEX, 1, "think", "flat", t0, t1, 3)
    a.look_at(t0 + .3, 1, -.2)


# "It was using the commercial value of future stadium seats to solve a football problem in the present."
def time_bridge(c, sh, t0, t1):
    bg(sh)
    tf, tp = W(c, "future", t0), W(c, "football problem", t0)
    printed(c, sh, t0 + .1, "TODAY", 420, 200, 56, "tag")
    printed(c, sh, tf - .1, "FUTURE", 1500, 200, 56, "pill")
    for k in range(3):
        c.item(sh, f'<g opacity=".95">{vseat(GRANA, .8)}</g>', 1290 + k * 210, 760, 1, tf - .1 + k * .12, "pop")
    sh.add(rect(170, 340, 500, 24, DARKWOOD, 5, 4))
    sh.add(g(barca_shirt(), 290, 480, 1.1) + f'<g transform="translate(550 480) scale(1.1)"><path d="M-50 -90 L-24 -102 Q0 -84 24 -102 L50 -90 L96 -44 L62 -14 L52 -26 L52 100 L-52 100 L-52 -26 L-62 -14 L-96 -44 Z" fill="none" stroke="{INK}" stroke-width="6" stroke-dasharray="14 11"/></g>')
    for k in range(5):
        j = c.item(sh, coin(40, "€"), 1300, 560, 1, tp - .5 + k * .18, "pop")
        slide(c, j, tp - .4 + k * .18, .9, 0, 0, -980 + k * 92, 160)
    s_ = c.item(sh, g(barca_shirt(), 0, 0, 1.1), 550, 480, 1, W(c, "present", t0) - .2, "pop")


# "And that was only the beginning."
def beginning(c, sh, t0, t1):
    sh.surface = "sky"
    sh.add(rect(0, 0, 1920, 1080, "#CFE0DC", 0) + path("M-10 430 Q700 520 1200 820 T1930 1010 V1090 H-10 Z", WHITE, 6))
    i = c.item(sh, f'<circle r="100" fill="{WHITE}" {p.S}/>' + path("M-60 -30 Q-20 -70 30 -56 M-40 40 Q10 66 56 26", sw=5) + T("€", 0, 34, 96, MONEY), 0, 0, .4, None)
    c.tween(i, t0, max(1.2, t1 - t0 - .3), "translate(190 400) scale(.35)", "translate(1180 640) scale(1.7)", "sine.in")
