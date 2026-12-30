"""Second pictures for the longest lines, so that no composition stays on screen too long."""
from bench import *
import places as PL


# "Money paid to an existing owner for their shares"
def owner_paid(c, sh, t0, t1):
    bg(sh, "wall")
    a = char(c, sh, 420, 1000, 1.4, INV, 1, "rest", "smile", t0, t1, 3)
    b = char(c, sh, 1500, 1000, 1.4, OWNER, -1, "rest", "smile", t0, t1, 5)
    a.pose(t0 + .1, "present")
    s = c.item(sh, sack("£", 1.0), 700, 1000, 1, None)
    move(c, s, t0 + .5, .9, 0, 0, 540, 0)
    k = c.item(sh, cert("SHARES", 320, 220), 1190, 420, 1, None)
    move(c, k, W(c, "shares", t0) - .4, .8, 0, 0, -460, 0)
    b.feel(t0 + 1.4, "happy")


# "By the start of the twenty twenty-five to twenty-six season,"
def five_leagues(c, sh, t0, t1):
    bg(sh, "wall")
    c.item(sh, calendar("SEASON", "2025–26", 1.35), 960, 330, 1, None)
    for k, n in enumerate(("premierleague", "laliga", "bundesliga", "seriea", "ligue1")):
        c.item(sh, badge(n, 150), (330, 720, 1050, 1340, 1610)[k], 800, 1, t0 + .35 + k * .28, "pop")


# "Nor is the money only chasing giants."
def not_giants(c, sh, t0, t1):
    bg(sh)
    sh.add(rect(300, 900, 1320, 14, INK, 0, 7))
    c.item(sh, gshield(GCOLS[0], 420), 640, 640, 1, None)
    c.item(sh, gshield(GCOLS[1], 110), 1340, 830, 1, None)
    m = c.item(sh, magnifier(1.5), 700, 560, 1, None)
    move(c, m, t0 + 1.0, .9, 0, 0, 640, 240)


# "For the twenty twenty-six to twenty-seven season,"
def season27(c, sh, t0, t1):
    bg(sh)
    c.item(sh, badge("uefa", 150), 620, 470, 1, None)
    c.item(sh, calendar("SEASON", "2026–27", 1.5), 1280, 500, 1, t0 + .15, "drop")


# "And according to The Wall Street Journal,"
def wsj_says(c, sh, t0, t1):
    bg(sh, "desk")
    masthead = f'<g transform="translate(0 -290)">{logo("wsj", 0, 0, 600 / X._aspect(L("wsj")))}</g>' if L("wsj") else T("THE WALL STREET JOURNAL", 0, -280, 44, INK)
    lines = "".join(rect(-300 + (k % 2) * 310, -20 + k // 2 * 56, 290, 10, "#C9CFC6", 0, 5) for k in range(12))
    c.item(sh, rect(-350, -390, 700, 780, WHITE, 5, 4) + masthead + rect(-300, -215, 600, 8, INK, 0) + rect(-300, -180, 600, 130, "#DDE2DA", 0, 4) + lines, 960, 560, 1, None, rot=-2)
    c.item(sh, badge("mls", 110), 960, 465, 1, t0 + .9, "pop")


# "instead of a separate Season Pass,"
def no_pass(c, sh, t0, t1):
    bg(sh, "wall")
    c.item(sh, badge("mls", 130), 960, 210, 1, None)
    k = c.item(sh, ticket("SEASON PASS", 680, 330, "#8FB3D9", f'<g transform="translate(-60 56)">{p.football(60)}</g>'), 960, 610, 1, None)
    c.item(sh, cross(120), 1240, 470, 1, t0 + .7, "pop")


# "arguing that their league was badly undervalued."
def undervalued(c, sh, t0, t1):
    bg(sh)
    tu = W(c, "undervalued.", t0)
    c.item(sh, shirt("#F2D13C", "", 2.4, "#2F9A5A"), 900, 560, 1, None)
    c.item(sh, Y.price_tag("R$"), 1230, 640, 2.0, t0 + .25, "drop", rot=12)
    c.item(sh, down(RED, 1.3), 1500, 560, 1, tu - .1, "down")


# "and a decision is expected in January 2027."
def decision27(c, sh, t0, t1):
    bg(sh, "wall")
    c.item(sh, court(1.0), 620, 900, 1, None)
    c.item(sh, badge("mancity", 140), 620, 200, 1, None)
    c.item(sh, calendar("JANUARY", "2027", 1.6), 1380, 520, 1, W(c, "January", t0) - .35, "drop")


# "gambling on success becomes extraordinarily tempting."
def gamble(c, sh, t0, t1):
    bg(sh, "felt" if False else "paper")
    te = W(c, "extraordinarily", t0)
    c.item(sh, die(6, 1.5), 700, 660, 1, t0 + .02, "drop", rot=-10)
    c.item(sh, die(5, 1.5), 1160, 700, 1, t0 + .3, "drop", rot=9)
    a = char(c, sh, 1610, 1000, 1.35, SMALL, -1, "rest", "smile", t0, t1, 5)
    a.pose(te - .1, "present")


# "But it shows how unexpected success works in football."
def unexpected(c, sh, t0, t1):
    bg(sh, "wall")
    a = char(c, sh, 640, 1000, 1.45, SWISS, 1, "rest", "smile", t0, t1, 3)
    c.item(sh, cup(1.7), 1240, 960, 1, t0 + .5, "drop")
    a.feel(t0 + .9, "shocked")
    a.pose(t0 + .9, "shrug")


# "in a deal agreed in 2024"
def deal2024(c, sh, t0, t1):
    bg(sh, "desk")
    c.item(sh, big_sheet(560, 740, 7, "CONTRACT"), 640, 550, 1, None, rot=-3)
    c.item(sh, badge("nike", 130), 1330, 360, 1, None)
    c.item(sh, calendar("", "2024", 1.3), 1330, 720, 1, t0 + .3, "pop")


# "And FIFA increased its financial distribution"
def fifa_up(c, sh, t0, t1):
    bg(sh)
    sh.add(rect(480, 900, 960, 14, INK, 0, 7))
    c.item(sh, badge("fifa", 120), 960, 200, 1, None)
    c.item(sh, bundle(6, 300, "$"), 720, 897, 1, None)
    c.item(sh, bundle(12, 300, "$"), 1200, 897, 1, t0 + .4, "up")


# "in qualification and preparation funding."
def camp(c, sh, t0, t1):
    PL.pitch(sh, False, "", INK2, 1, seed=77)
    a = char(c, sh, 520, 1000, 1.3, COACH, 1, "rest", "smile", t0, t1, 3)
    a.pose(t0 + .3, "point")
    for k in range(3):
        q = player(c, sh, "plain", 960 + k * 270, 1000, 1.15, -1, "rest", "smile", 7 + k, k, t0, t1, 5 + k, shirt="#4F86C6", legwear_color=WHITE, socks="#4F86C6")
        q.enter(t0 + .1 + k * .15, "right", .5)


# "For countries without billion-dollar broadcast deals,"
def no_deals(c, sh, t0, t1):
    bg(sh, "wall")
    c.item(sh, tv(620, 380, "", "#C9D2CF"), 960, 520, 1, None)
    c.item(sh, note(300, 150, "", None, "$"), 960, 500, 1, t0 + .4, "pop")
    c.item(sh, cross(130), 1200, 330, 1, W(c, "broadcast", t0), "pop")


# "and the first year of FIFA’s new development cycle."
def new_cycle(c, sh, t0, t1):
    bg(sh, "wall")
    c.item(sh, badge("fifa", 130), 960, 220, 1, None)
    for k in range(4):
        c.item(sh, calendar("", str(2027 + k), 1.0, MONEY if k == 0 else "#B9C2B4"), 420 + k * 360, 620, 1, t0 + .1 + k * .22, "drop")
    c.item(sh, sapling(.9), 420, 960, 1, W(c, "development", t0) - .2, "up")
