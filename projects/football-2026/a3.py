"""Part 3: the transfer window, the agents' bill, and rules being rewritten in court."""
from bench import *
import places as PL


# "Then the money followed the players."
def followed(c, sh, t0, t1):
    PL.pitch(sh, False, "", INK2, .8, seed=3)
    a = player(c, sh, "plain", 760, 1010, 1.35, 1, "rest", "smile", 10, 1, t0, t1, 1)
    a.walk(t0 + .02, t1 - .1, 1500)
    for k in range(5):
        i = c.item(sh, coin(40, "$"), 1180 - k * 190, 960, 1, None)
        c.tween(i, t0 + .02, t1 - t0, "translate(-740 0) rotate(-540)", "translate(0 0) rotate(0)", "none")


# "Between June and early September," / "clubs spent more than $9.89 billion"
def summer(c, sh, t0, t1):
    bg(sh)
    ts = W(c, "clubs spent", t0 - 3)
    c.item(sh, calendar("", "JUNE", 1.15), 330, 300, 1, None, rot=-3)
    c.item(sh, calendar("", "SEPT", 1.15), 330, 700, 1, W(c, "September,", t0 - 3) - .15, "drop", rot=2)
    for k in range(4):
        c.item(sh, bundle(6, 230, "$"), 760 + k * 260, 940, 1, ts - .1 + k * .14, "up")
    pen(c, sh, W(c, "$9.89", t0 - 3) - .1, "$9.89 billion", 1150, 460, 170, INK, sfx="scribble")


# "on international transfer fees in men’s football,"
def transfers(c, sh, t0, t1):
    CITY["rio"] = (-43.2, -22.9)
    prs = [("sao", "lisbon"), ("lagos", "paris"), ("tokyo", "munich"), ("london", "new_york")]
    g = world_map(c, sh, None, prs)
    for k, (a, b) in enumerate(prs):
        route(c, sh, g, f"{a}-{b}", t0 + .05 + k * .22, .9)
        fly(c, sh, g, f"{a}-{b}", t0 + .05 + k * .22, 1.0, shirt((GOLD, "#2F9A5A", "#24408E", RED)[k], "", .62))


# "a record for a mid-year window."
def record(c, sh, t0, t1):
    bg(sh, "wall")
    tr = W(c, "record", t0)
    w = 860
    c.item(sh, rect(-w / 2, -330, w, 660, "#CFE0DC", 14, 6) + f'<line x1="0" y1="-330" x2="0" y2="330" {p.S} stroke-width="12"/>', 960, 470, 1, None)
    c.item(sh, f'<circle r="80" fill="{MUSTARD}" {p.S}/>', 745, 320, 1, None)
    c.item(sh, bundle(12, 320, "$"), 1175, 794, 1, t0 + .1, "up")
    c.item(sh, stamp("RECORD", RED, 90), 960, 930, 1, tr - .1, "stamp", rot=-4)


# "And 267 players who had appeared at the World Cup changed clubs," / "in deals worth more than $3.3 billion."
def changed(c, sh, t0, t1):
    bg(sh)
    tc = W(c, "changed", t0)
    c.item(sh, wcup(1.0), 960, 420, 1, None)
    for k in range(4):
        x = 330 + k * 420
        a = c.item(sh, shirt(("#C0202E", "#24408E", "#2F9A5A", GOLD)[k], "", 1.5, WHITE), x, 720, 1, t0 + .1 + k * .1, "pop")
        c.hide(a, tc + k * .2, .12)
        c.item(sh, shirt((SKY, MUSTARD, BRICK, "#6FA7A0")[k], "", 1.5, WHITE), x, 720, 1, tc + .1 + k * .2, "pop")
    printed(c, sh, W(c, "267", t0) - .05, "267 PLAYERS", 960, 960, 60, "pill")


def deals33(c, sh, t0, t1):
    bg(sh, "desk")
    for k in range(3):
        s_, _ = big_sheet(430, 560, 8)
        c.item(sh, s_, 520 + k * 440, 480, 1, None if k == 0 else t0 + .1 + k * .2, "drop", rot=(-4, 2, -2)[k])
    printed(c, sh, W(c, "$3.3", t0) - .1, "$3.3 BILLION", 960, 900, 66, "card")


# "But transfer fees largely represent money moving around football," / "rather than new revenue entering the game."
def around(c, sh, t0, t1):
    bg(sh)
    tn = W(c, "rather", t0)
    n = 6
    P_ = [(960 + 520 * math.cos(math.radians(-90 + 60 * k)), 520 + 350 * math.sin(math.radians(-90 + 60 * k))) for k in range(n)]
    for k, (x, y) in enumerate(P_):
        c.item(sh, gshield(GCOLS[k], 140), x, y, 1, None)
    for r_ in range(4):
        for k in range(n):
            (x0, y0), (x1, y1) = P_[k], P_[(k + 1) % n]
            t = t0 + .1 + r_ * 1.05 + k * .05
            if t < t1 - .8:
                coins_fly(c, sh, t, x0, y0, x1, y1, 1, .1, .85, 30, 0, "$")
    printed(c, sh, tn - .05, "NOT NEW MONEY", 960, 525, 54, "red")


# "What one club spends, another club earns."
def spends_earns(c, sh, t0, t1):
    bg(sh, "wall")
    a = char(c, sh, 480, 1000, 1.4, OWNER, 1, "present", "smile", t0, t1, 3)
    b = char(c, sh, 1440, 1000, 1.4, SMALL, -1, "rest", "smile", t0, t1, 4)
    c.item(sh, gshield(GCOLS[0], 130), 480, 230, 1, None)
    c.item(sh, gshield(GCOLS[1], 130), 1440, 230, 1, None)
    k = c.item(sh, sack("$", 1.25), 1230, 1000, 1, None)
    slide(c, k, t0 + .35, 1.2, -520, 0, 0, 0)
    b.pose(W(c, "earns.", t0) - .2, "celebrate").feel(W(c, "earns.", t0) - .2, "happy")
    a.feel(t0 + 1.0, "sad")


# "The World Cup didn’t create that money."
def not_create(c, sh, t0, t1):
    bg(sh, "desk")
    c.item(sh, wcup(2.4), 620, 940, 1, None)
    c.item(sh, bundle(8, 330, "$"), 1330, 900, 1, None)
    c.item(sh, nequal(1.3, RED), 960, 640, 1, W(c, "didn’t", t0) - .05, "pop")


# "But it gave the transfer market an extraordinary shop window."
def shop_window(c, sh, t0, t1):
    bg(sh, "sky")
    ts = W(c, "shop window.", t0)
    c.item(sh, rect(-620, -800, 1240, 800, "#8A6A4A", 6, 6) + rect(-560, -640, 1120, 560, SOFT_BLUE, 7, 6) + rect(-560, -780, 1120, 110, WHITE, 6, 8) + T("TRANSFER MARKET", 0, -702, 70), 960, 980, 1, None)
    for k in range(4):
        x = 540 + k * 280
        a = player(c, sh, ("plain", "must", "teal", "brick")[k], x, 895, .95, 0, "rest", "smile", (9, 7, 10, 4)[k], k, t0, t1, 5 + k)
        a.pose(t0 + .4 + k * .35, ("hips", "celebrate", "wave", "fistup")[k])


# "And the clubs had another substantial bill to pay."
def another_bill(c, sh, t0, t1):
    bg(sh, "wall")
    tb = W(c, "bill", t0)
    a = char(c, sh, 620, 1000, 1.45, OWNER, 1, "rest", "flat", t0, t1, 5)
    a.pose(t0 + .3, "hold").feel(tb, "worried").brow(tb, "up")
    c.item(sh, receipt(1.75, 10, "", 230), 1290, 130, 1, tb - .6, "down")


# "Between 1 January and 2 December 2026,"
def year_pages(c, sh, t0, t1):
    bg(sh, "wall")
    c.item(sh, calendar("JANUARY 2026", "1", 1.7), 600, 520, 1, None, rot=-3)
    c.item(sh, calendar("DECEMBER 2026", "2", 1.7), 1320, 520, 1, W(c, "2 December", t0) - .1, "drop", rot=2)


# "on international transfers in men’s football,"
def agent_bows(c, sh, t0, t1):
    bg(sh, "wall")
    a = char(c, sh, 960, 1000, 1.5, AGENT, 0, "rest", "grin", t0, t1, 8)
    a.pose(t0 + .15, "celebrate")
    for k in range(4):
        c.item(sh, shirt((GOLD, "#2F9A5A", "#24408E", RED)[k], "", 1.1), (300, 560, 1360, 1620)[k], (420, 700, 700, 420)[k], 1, t0 + .05 + k * .16, "pop")


# "they paid $1.33 billion to agents" / "on international transfers in men’s football,"
def agents_cheque(c, sh, t0, t1):
    bg(sh, "desk")
    cheque(c, sh, t0, "AGENTS", "1.33 billion", 960, 520, 1.5, "INTERNATIONAL TRANSFERS", "FOOTBALL CLUBS", W(c, "$1.33", t0) - .3, "up", cur="$", words="One billion, three hundred and thirty million dollars")


# "the second-highest annual total FIFA has recorded since 2017."
def second_highest(c, sh, t0, t1):
    bg(sh, "wall")
    ts = W(c, "second-highest", t0)
    sh.add(rect(500, 700, 320, 380, CREAM, 6) + rect(820, 560, 320, 520, CREAM, 6) + rect(1140, 800, 320, 280, CREAM, 6)
           + T("2", 660, 850, 120, INK) + T("1", 980, 710, 120, INK2) + T("3", 1300, 930, 100, INK2))
    a = char(c, sh, 660, 700, 1.15, AGENT, 1, "rest", "smile", t0, t1, 6)
    a.pose(ts + .3, "celebrate")
    printed(c, sh, W(c, "since", t0) - .1, "SINCE 2017", 1300, 300, 54, "pill")


# "Meanwhile, the rules themselves were being rewritten."
def rewritten(c, sh, t0, t1):
    bg(sh, "desk")
    tr = W(c, "rewritten.", t0)
    s_, ys = big_sheet(760, 900, 10, "TRANSFER RULES")
    c.item(sh, s_, 960, 540, 1, None, rot=0)
    for k, j in enumerate((2, 4, 6)):
        stroke(c, sh, t0 + .7 + k * .45, f"M660 {540 + ys[j]:.0f} Q960 {528 + ys[j]:.0f} 1230 {542 + ys[j]:.0f}", .3, RED, 14, 640)


# "In June, FIFA settled with the former France midfielder Lassana Diarra,"
def diarra(c, sh, t0, t1):
    bg(sh, "wall")
    pic(c, sh, t0, "diarra", "Lassana Diarra", 600, 510, 600, 640, -3)
    c.item(sh, badge("fifa", 120), 1390, 330, 1, None)
    c.item(sh, stamp("SETTLED", MONEY, 84), 1390, 660, 1, W(c, "settled", t0) - .05, "stamp", rot=-6)


# "whose case had led Europe’s top court to rule parts of the old transfer system" / "incompatible with EU law,"
def top_court(c, sh, t0, t1):
    bg(sh, "sky")
    c.item(sh, court(1.75, "COURT OF JUSTICE"), 960, 940, 1, None)
    c.item(sh, flag_eu(230, 152), 330, 330, 1, None)
    sh.add(rect(208, 250, 12, 640, DARKWOOD, 4))
    c.item(sh, gavel(1.1), 1560, 420, 1, W(c, "rule", t0) - .2, "pop")


def incompatible(c, sh, t0, t1):
    bg(sh, "desk")
    s_, ys = big_sheet(640, 860, 10, "TRANSFER SYSTEM")
    c.item(sh, s_, 720, 540, 1, None, rot=-2)
    c.item(sh, flag_eu(330, 218), 1420, 420, 1, None)
    c.item(sh, cross(100), 1420, 640, 1, W(c, "incompatible", t0) + .1, "pop")


# "and approved new transfer rules taking effect on 1 January 2027."
def new_rules(c, sh, t0, t1):
    bg(sh, "desk")
    s_, ys = big_sheet(560, 740, 8, "NEW RULES")
    c.item(sh, s_, 640, 540, 1, None, rot=-3)
    c.item(sh, stamp("APPROVED", MONEY, 62), 640, 720, 1, t0 + .45, "stamp", rot=-8)
    c.item(sh, calendar("JANUARY 2027", "1", 1.9), 1360, 540, 1, W(c, "taking", t0) - .1, "drop", rot=2)


# "FIFA’s attempt to cap agent commissions remained tied up in a separate legal dispute."
def cap(c, sh, t0, t1):
    bg(sh, "wall")
    tt = W(c, "tied", t0)
    sh.add(rect(560, 860, 800, 40, DARKWOOD, 6, 8) + rect(620, 900, 40, 180, DARKWOOD, 5) + rect(1260, 900, 40, 180, DARKWOOD, 5))
    level(c, sh, 960, 850, 330, 330, 330, None, .1, MUSTARD)
    sh.add(f'<g transform="translate(960 860)">{jar(360, 420)}</g>')
    printed(c, sh, t0 + .8, "AGENTS’ FEES", 1440, 330, 52, "card")
    i = c.item(sh, lid(360), 960, 424, 1, None)
    slide(c, i, t0 + .1, 1.1, 0, -330, 0, 0)
    c.item(sh, chain(740, 300, 1190, 760, 13), 0, 0, 1, tt - .1, "fade")
    c.item(sh, chain(1180, 300, 730, 760, 13), 0, 0, 1, tt + .1, "fade")
    c.item(sh, padlock(1.35), 960, 540, 1, tt + .35, "drop")


# "In July, Europe’s top court clarified the conditions under which such restrictions could be justified,"
def clarified(c, sh, t0, t1):
    bg(sh, "desk")
    tc = W(c, "conditions", t0)
    c.item(sh, folder("", INK2, 1180, 860), 960, 540, 1, None)
    s_, ys = big_sheet(700, 780, 6, "CONDITIONS")
    c.item(sh, s_, 900, 540, 1, None, rot=0)
    c.item(sh, flag_eu(200, 132), 1400, 300, 1, None)
    for k in range(3):
        c.item(sh, p.tick(64), 1150, 540 + ys[k * 2], 1, tc + k * .5, "pop")


# "but the disputed fee caps remained suspended."
def suspended(c, sh, t0, t1):
    bg(sh, "wall")
    sh.add(rect(560, 860, 800, 40, DARKWOOD, 6, 8) + rect(620, 900, 40, 180, DARKWOOD, 5) + rect(1260, 900, 40, 180, DARKWOOD, 5))
    level(c, sh, 960, 850, 330, 330, 330, None, .1, MUSTARD)
    sh.add(f'<g transform="translate(960 860)">{jar(360, 420)}</g>')
    i = c.item(sh, f'<line x1="0" y1="-900" x2="0" y2="-46" {p.S} stroke-width="7"/>' + lid(360), 960, 260, 1, None, bleed=True)
    c.tween(i, t0 + .1, 1.0, "translate(0 0) rotate(-4)", "translate(0 0) rotate(4)", "sine.inOut", repeat=3, yoyo=True)
    printed(c, sh, W(c, "suspended.", t0) - .1, "SUSPENDED", 1440, 330, 52, "red")


summer2 = summer
