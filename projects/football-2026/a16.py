"""Part 16: Thun: a small Swiss club wins the title, and finds out what winning costs."""
from bench import *
import places as PL

TH = "#C8202F"


def thun_player(c, sh, x, y, s, pose, mouth, n, k, t0, t1, seed=1, face=0):
    return player(c, sh, "plain", x, y, s, face, pose, mouth, n, k, t0, t1, seed, shirt=TH, legwear_color=WHITE, socks=TH)


# "Now travel to a very different football world."
def travel(c, sh, t0, t1):
    g = world_map(c, sh, {"Brazil": "#A8CBA0", "Switzerland": "#D9A79C"}, [("rio", "thun")], ((-70, 56), (40, -34)), 30, 20)
    pin(c, sh, g, "rio", None)
    route(c, sh, g, "rio-thun", t0 + .3, 1.9)
    pin(c, sh, g, "thun", t0 + 2.1)


# "Thun is a lakeside town of around 45,000 people in the Bernese Oberland."
def lakeside(c, sh, t0, t1):
    lake(sh)
    printed(c, sh, t0 + .1, "THUN", 420, 200, 78, "card")
    printed(c, sh, W(c, "45,000", t0) - .1, "45,000 PEOPLE", 420, 330, 54, "pill")


# "In 2025, its club returned to the Swiss Super League after five years away," / "and almost nobody expected what happened next."
def back_up(c, sh, t0, t1):
    bg(sh, "wall")
    tr = W(c, "returned", t0)
    sh.add(rect(240, 800, 620, 300, CREAM, 6) + rect(860, 560, 800, 540, "#D9A79C", 6))
    printed(c, sh, t0, "SUPER LEAGUE", 1260, 680, 60)
    k = c.item(sh, badge("thun", 200), 550, 690, 1, None)
    slide(c, k, tr - .1, .5, 0, 0, 0, -260)
    slide(c, k, tr + .4, .5, 0, -260, 710, -260)
    printed(c, sh, W(c, "five years", t0) - .1, "AFTER 5 YEARS", 1260, 800, 50, "pill")


def nobody_expected(c, sh, t0, t1):
    bg(sh, "wall")
    for k, q in enumerate((FAN_GR, FAN_GO, FAN_BL)):
        a = char(c, sh, 480 + k * 480, 1000, 1.35, q, 0, "rest", "flat", t0, t1, 4 + k)
        a.pose(t0 + .25 + k * .3, "shrug")


# "Thun won ten league matches in a row," / "and in May, became champions of Switzerland for the first time in its 128-year history."
def ten_row(c, sh, t0, t1):
    bg(sh)
    c.item(sh, badge("thun", 190), 960, 330, 1, None)
    for k in range(10):
        c.item(sh, f'<circle r="62" fill="{MONEY}" {p.S}/>' + T("W", 0, 22, 62, WHITE), 285 + k * 150, 680, 1, None if k == 0 else t0 + .15 + k * .17, "pop")


def champions(c, sh, t0, t1):
    PL.pitch(sh, False, "", INK2, 1, seed=61)
    tf = W(c, "first", t0)
    a = thun_player(c, sh, 560, 1000, 1.25, "rest", "smile", 9, 1, t0, t1, 3, 1)
    b = thun_player(c, sh, 1360, 1000, 1.25, "rest", "smile", 10, 2, t0, t1, 5, -1)
    c.item(sh, cup(1.6), 960, 960, 1, t0 + .4, "drop")
    a.pose(t0 + .7, "celebrate").feel(t0 + .7, "happy")
    b.pose(t0 + .9, "celebrate").feel(t0 + .9, "happy")
    pen(c, sh, tf - .15, "first in 128 years", 960, 226, 138, INK, sfx="scribble")


# "It was the first time a newly promoted side had won the Swiss title since 1952."
def since1952(c, sh, t0, t1):
    bg(sh, "wall")
    tp, t5 = W(c, "newly", t0), W(c, "since", t0)
    sh.add(rect(330, 780, 1260, 14, INK, 0, 7))
    c.item(sh, badge("thun", 190), 1360, 320, 1, None)
    c.item(sh, up(MONEY, 1.3), 1570, 320, 1, tp, "up")
    c.item(sh, cup(1.0), 1360, 740, 1, W(c, "won", t0) - .1, "drop")
    printed(c, sh, t0 + .1, "2026", 1360, 870, 58)
    c.item(sh, cup(1.0), 560, 740, 1, t5 - .1, "drop")
    printed(c, sh, t5 + .15, "1952", 560, 870, 58)


# "For a small club in a small town, it was the kind of season people tell their grandchildren about."
def grandchildren(c, sh, t0, t1):
    bg(sh, "wall")
    tk = W(c, "grandchildren", t0)
    sh.add(framed_cup())
    back, front = PL.sofa(960, 1080, 900)
    sh.add(back)
    a = char(c, sh, 790, 1060, 1.25, dict(FAN_TH, hair="side", hair_color="#D8D4CA", glasses=True), 1, "rest", "smile", t0, t1, 3)
    b = char(c, sh, 1150, 1060, .92, KID, -1, "rest", "smile", t0, t1, 5)
    sh.add(front)
    a.pose(W(c, "kind", t0), "present")
    b.pose(tk, "celebrate").feel(tk, "happy")


def framed_cup():
    return PL.framed(960, 250, 340, 300, f'<g transform="translate(0 92)">{cup(.78)}</g>')


# "But the title race had a cost."
def had_cost(c, sh, t0, t1):
    bg(sh, "wall")
    c.item(sh, cup(2.2), 960, 900, 1, None)
    c.item(sh, tagprice("CHF"), 1270, 600, 1, W(c, "cost.", t0) - .3, "drop", rot=8)


def tagprice(txt, s=1.3, col=MUSTARD):
    return f'<g transform="scale({s})"><path d="M-130 -58 H80 L140 0 L80 58 H-130 Z" fill="{col}" {p.S}/><circle cx="92" r="13" fill="{WHITE}" {p.S}/>' + T(txt, -30, 20, 58) + "</g>"


# "In March, with Thun top of the table," / "the club needed a bridging loan of 4 million Swiss francs from its stadium cooperative."
def top_table(c, sh, t0, t1):
    bg(sh, "wall")
    rows = [(1, logo("thun", 0, 0, 66), "")] + [(k, gshield(GCOLS[k], 50), "") for k in (2, 3, 4)]
    c.item(sh, table_rows(rows, 1100, 126, 1, "#CFE3C4"), 1060, 350, 1, None)
    c.item(sh, calendar("", "MAR", 1.0), 270, 300, 1, t0 + .1, "drop")


def bridging(c, sh, t0, t1):
    bg(sh, "sky")
    tb, t4, ts = W(c, "bridging", t0), W(c, "4 million", t0), W(c, "stadium", t0)
    c.item(sh, badge("thun", 180), 330, 640, 1, None)
    c.item(sh, stad(520, TH), 1540, 890, 1, ts - .4, "up")
    c.item(sh, bridge(.95), 890, 770, 1, tb, "up")
    k = c.item(sh, sack("CHF", .95), 1190, 700, 1, t4 - .1, "pop")
    slide(c, k, t4 + .3, 1.3, 0, 0, -300, -70)
    slide(c, k, t4 + 1.6, .9, -300, -70, -640, 10)
    pen(c, sh, t4 - .1, "CHF 4 million", 960, 250, 170, INK, sfx="scribble")


# "In October, the club published accounts showing a loss of 6.7 million Swiss francs over an extended 18-month period ending in June 2026."
def loss67(c, sh, t0, t1):
    bg(sh, "desk")
    s_, ys = big_sheet(560, 820, 8, " ")
    c.item(sh, s_ + f'<g transform="translate(0 -330)">{logo("thun", 0, 0, 110)}</g>', 520, 540, 1, None, rot=-3)
    pen(c, sh, W(c, "6.7", t0) - .15, "–CHF 6.7m", 1320, 580, 200, CREAM, sfx="scribble")


def months18(c, sh, t0, t1):
    bg(sh, "wall")
    printed(c, sh, t0 + .1, "18 MONTHS", 960, 200, 60, "card")
    for k in range(18):
        x, y = 400 + (k % 6) * 224, 400 + k // 6 * 200
        nm = "JFMAMJJASOND"[k % 12]
        c.item(sh, rect(-88, -76, 176, 152, CREAM, 5, 10) + rect(-88, -76, 176, 44, RED if k < 12 else "#7A8F96", 5, 8) + T(nm, 0, 48, 78), x, y, 1, None if k == 0 else t0 + .1 + k * .13, "pop")


# "Its auditor warned that the club was overindebted under Swiss law," / "and bankruptcy was avoided only because creditors agreed to subordinate their claims,"
def overindebted(c, sh, t0, t1):
    bg(sh, "wall")
    to = W(c, "overindebted", t0)
    a = char(c, sh, 560, 1000, 1.4, dict(AUDITOR, tie=RED), 1, "rest", "flat", t0, t1, 3)
    hx, hy = hand_xy(560, 1000, 1.4, "holdup")
    a.pose(t0 + .3, "holdup")
    c.item(sh, rect(-60, -90, 120, 160, RED, 6, 8), hx, hy - 60, 1, t0 + .5, "pop")
    c.item(sh, badge("thun", 260), 1350, 420, 1, None)
    printed(c, sh, to - .1, "OVERINDEBTED", 1350, 720, 64, "red")


def creditors(c, sh, t0, t1):
    bg(sh, "wall")
    ta = W(c, "agreed", t0)
    c.item(sh, badge("thun", 170), 960, 220, 1, None)
    for k, q in enumerate((BANKER, INV2, SHOPA)):
        a = char(c, sh, 480 + k * 480, 1000, 1.3, q, 0, "rest", "flat", t0, t1, 4 + k)
        a.pose(ta + k * .3, "hold")
        x, y = 480 + k * 480, 1000 - 250
        c.item(sh, bill("CLAIM", 210, 120, CREAM), x, y, 1, t0 + .3 + k * .25, "pop")
        c.item(sh, p.tick(56), x + 100, y - 66, 1, ta + .2 + k * .3, "pop")


# "effectively agreeing to stand at the back of the queue."
def back_queue(c, sh, t0, t1):
    bg(sh, "wall")
    tb = W(c, "back", t0)
    sh.add(rect(1500, 560, 460, 540, DARKWOOD, 6, 8) + rect(1470, 530, 520, 44, "#8E6A48", 6, 8))
    sh.add(f'<g transform="translate(1730 700)">{sign("PAY DESK", 340, 90, INK, WHITE, 46)}</g>')
    for k, q in enumerate((FAN_GR, FAN_GO, FAN_BL)):
        char(c, sh, 1330 - k * 240, 1000, 1.15, q, 1, "rest", "smile", t0, t1, 4 + k)
    a = char(c, sh, -120, 1000, 1.15, BANKER, 1, "rest", "flat", t0, t1, 9)
    a.walk(t0 + .02, tb + .1, 480)
    b = char(c, sh, -420, 1000, 1.15, INV2, 1, "rest", "flat", t0, t1, 11)
    b.walk(t0 + .3, tb + .7, 240)


# "President Andres Gerber was candid." / "“Success comes at a price,” he said,"
def gerber(c, sh, t0, t1):
    bg(sh, "wall")
    if PH("gerber"):
        pic(c, sh, t0, "gerber", "Andres Gerber", 560, 500, 560, 620, -3)
    else:
        c.item(sh, badge("thun", 330), 560, 460, 1, None)
        printed(c, sh, t0 + .2, "ANDRES GERBER", 560, 760, 56)
    pen(c, sh, W(c, "Success", t0) - .1, "“Success comes", 1340, 440, 130, INK, sfx="scribble")
    pen(c, sh, W(c, "at a price", t0) - .05, "at a price”", 1340, 600, 130, INK)


# "pointing to promotion and title bonuses," / "and a structural deficit of around 2 million francs a year before transfer income."
def bonuses(c, sh, t0, t1):
    bg(sh, "wall")
    c.item(sh, up(MONEY, 1.6), 560, 380, 1, None)
    c.item(sh, cup(1.3), 1360, 520, 1, W(c, "title", t0) - .1, "pop")
    for k, (x, tx, w) in enumerate(((560, "PROMOTION", "promotion"), (1360, "TITLE", "title"))):
        t = W(c, w, t0)
        c.item(sh, sack("CHF", 1.1), x, 860, 1, t + .1, "drop")
        printed(c, sh, t, tx, x, 940, 50)


def structural(c, sh, t0, t1):
    bg(sh)
    t2 = W(c, "2 million", t0)
    sh.add(rect(420, 900, 1080, 14, INK, 0, 7))
    solid(c, sh, 720, 900, 300, 380, MONEY, t0 + .1)
    solid(c, sh, 1200, 900, 300, 520, RED, t0 + .35)
    printed(c, sh, t0 + .3, "INCOME", 720, 975, 48, "plain")
    printed(c, sh, t0 + .5, "COSTS", 1200, 975, 48, "plain")
    sh.add(f'<path d="M880 520 H1050" stroke="{INK}" stroke-width="5" stroke-dasharray="14 12"/>')
    printed(c, sh, t2 - .1, "CHF 2 MILLION A YEAR", 960, 250, 60, "red")


# "Reports estimate the club made around 7 million francs in transfer profits that summer," / "which isn’t in those accounts, and Gerber says the outlook is much brighter."
def profits7(c, sh, t0, t1):
    bg(sh)
    t7 = W(c, "7 million", t0)
    c.item(sh, badge("thun", 170), 380, 500, 1, None)
    k = c.item(sh, shirt(TH, "", 1.5), 800, 500, 1, None)
    slide(c, k, t0 + .6, 1.3, -200, 0, 640, 0)
    c.item(sh, sack("CHF", 1.6), 960, 900, 1, t7 + .1, "drop")
    printed(c, sh, t7 - .1, "+CHF 7 MILLION", 960, 220, 64, "card")


def brighter(c, sh, t0, t1):
    tb = W(c, "outlook", t0)
    lake(sh)
    k = c.item(sh, sun(120), 560, 520, 1, None)
    slide(c, k, t0 + .1, max(2.2, tb - t0 + .8), 0, 160, 0, -300)


# "Whether he’s right is a story for 2027."
def for2027(c, sh, t0, t1):
    bg(sh, "wall")
    c.item(sh, calendar("", "2027", 2.0, "#5C9A57"), 960, 500, 1, None)
    c.item(sh, badge("thun", 130), 1330, 760, 1, t0 + .7, "pop")


# "None of this takes anything away from what Thun achieved."
def achieved(c, sh, t0, t1):
    bg(sh, "wall")
    sh.add(rect(660, 780, 600, 320, CREAM, 6))
    c.item(sh, cup(1.9), 960, 770, 1, None)
    c.item(sh, badge("thun", 150), 960, 920, 1, t0 + .4, "pop")


# "But it shows how unexpected success works in football. The extra costs often arrive before the extra income does."
def costs_first(c, sh, t0, t1):
    bg(sh, "wall")
    c.item(sh, cup(1.7), 960, 905, 1, None)
    tc, ti = W(c, "costs", t0), W(c, "income", t0)
    sh.add(rect(240, 920, 1440, 14, INK, 0, 7))
    for k in range(3):
        c.item(sh, bill("BILL", 330, 92, "#F3D9D2"), 480 + (-1) ** k * 8, 868 - k * 96, 1, tc - .15 + k * .14, "drop")
    printed(c, sh, tc, "COSTS", 480, 1000, 50, "red")
    printed(c, sh, ti, "INCOME", 1440, 1000, 50, "pill")
    c.item(sh, sack("CHF", 1.1), 1440, 905, 1, ti - .1, "fade")


# "In Brazil, one club discovered how quickly the glory of winning could disappear."
def glory_gone(c, sh, t0, t1):
    split_floor(sh)
    td = W(c, "disappear", t0)
    c.item(sh, badge("botafogo", 150), 480, 210, 1, None)
    sh.add(f'<g transform="translate(480 860)" opacity=".16">{cup(1.7)}</g>')
    k = c.item(sh, cup(1.7), 480, 860, 1, None)
    c.item(sh, badge("thun", 150), 1440, 210, 1, None)
    c.hide(k, td - .2, .6)
    c.item(sh, cup(1.7), 1440, 860, 1, None)


# "In Switzerland, another discovered how much winning could actually cost."
def winning_cost(c, sh, t0, t1):
    split_floor(sh)
    tc = W(c, "cost.", t0)
    sh.add(f'<g transform="translate(480 860)" opacity=".16">{cup(1.7)}</g>')
    c.item(sh, badge("botafogo", 150), 480, 210, 1, None)
    c.item(sh, badge("thun", 150), 1440, 210, 1, None)
    c.item(sh, cup(1.7), 1440, 860, 1, None)
    c.item(sh, tagprice("CHF", 1.2), 1650, 640, 1, tc - .25, "drop", rot=8)


# "And perhaps that’s one of football’s strangest financial characteristics."
def strangest_trait(c, sh, t0, t1):
    bg(sh, "wall")
    c.item(sh, glass_case(520, 600, f'<g transform="translate(0 -200)">{p.football(150)}</g>'), 1220, 820, 1, None)
    a = char(c, sh, 480, 1000, 1.4, HOST, 1, "rest", "flat", t0, t1, 3)
    a.pose(t0 + .5, "think")


# "In most businesses, success is supposed to make you more secure."
def most_business(c, sh, t0, t1):
    split_floor(sh)
    c.item(sh, shop(1.15, "SHOP", MONEY), 480, 920, 1, None)
    c.item(sh, padlock(1.4), 480, 250, 1, W(c, "secure.", t0) - .2, "drop")


# "In football, success can sometimes create an entirely new set of financial problems."
def new_problems(c, sh, t0, t1):
    split_floor(sh)
    tp = W(c, "entirely", t0)
    c.item(sh, shop(1.15, "SHOP", MONEY), 480, 920, 1, None)
    c.item(sh, padlock(1.4), 480, 250, 1, None)
    c.item(sh, cup(1.8), 1440, 900, 1, t0 + .1, "up")
    for k in range(4):
        c.item(sh, bill("BILL", 230, 110, "#F3D9D2"), 1160 + (k % 2) * 560, 330 + (k // 2) * 250, 1, tp + k * .35, "drop", rot=(-1) ** k * 6)
