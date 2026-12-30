"""Part 14: the loophole closes, the new regulator, and clubs that live on their owner's money."""
from bench import *
import places as PL

A_, B_ = GCOLS[0], GCOLS[1]


# "The new system also closed a loophole."
def loophole(c, sh, t0, t1):
    bg(sh, "wall")
    tc = W(c, "closed", t0)
    c.item(sh, fence(1300), 960, 960, 1, None)
    c.item(sh, fence_gap(), 960, 960, 1, None)
    k = c.item(sh, planks(), 960, 800, 1, tc - .1, "drop")


# "Under the old rules, a club could sell assets such as hotels, or even its women’s team," / "to a company with the same owner, and count the profit."
def assets(c, sh, t0, t1):
    bg(sh, "sky")
    th, tw = W(c, "hotels,", t0), W(c, "women’s", t0)
    c.item(sh, gshield(B_, 230), 400, 640, 1, None)
    c.item(sh, hotel(1.15), 960, 890, 1, th - .3, "up")
    c.item(sh, team_card(), 1540, 660, 1, tw - .15, "pop")


def same_owner(c, sh, t0, t1):
    bg(sh, "wall")
    tp = W(c, "count", t0)
    a = char(c, sh, 960, 1000, 1.4, OWNER, 0, "rest", "smile", t0, t1, 3)
    c.item(sh, gshield(B_, 220), 400, 480, 1, None)
    c.item(sh, tower_block(T("COMPANY", 0, 20, 46), .72), 1520, 960, 1, None)
    k = c.item(sh, hotel(.5), 560, 760, 1, None)
    slide(c, k, t0 + .1, 1.2, 0, 0, 640, 60)
    a.pose(tp - .3, "celebrate").feel(tp - .3, "happy")
    c.item(sh, bundle(8, 230, "£"), 400, 900, 1, tp - .1, "up")


# "Chelsea did both, selling two hotels for around £76 million" / "and its women’s team for nearly £200 million."
def chelsea_hotels(c, sh, t0, t1):
    bg(sh, "sky")
    t7 = W(c, "£76", t0)
    c.item(sh, badge("chelsea", 210), 420, 520, 1, None)
    c.item(sh, hotel(1.0, "#D9B98C"), 980, 890, 1, W(c, "selling", t0) - .2, "up")
    c.item(sh, hotel(1.0, "#C9CFC6"), 1440, 890, 1, W(c, "two hotels", t0), "up")
    printed(c, sh, t7 - .1, "£76 MILLION", 1210, 190, 62, "card")


def chelsea_women(c, sh, t0, t1):
    bg(sh, "wall")
    c.item(sh, badge("chelsea", 210), 420, 440, 1, None)
    for k in range(3):
        player(c, sh, "plain", 960 + k * 300, 1000, 1.25, 0, "rest", "smile", (9, 10, 4)[k], (0, 1, 2)[k], t0, t1, 4 + k, shirt="#1E4FA3", legwear_color="#1E4FA3", socks="#1E4FA3", hair=("bun", "long", "curly")[k])
    printed(c, sh, W(c, "£200", t0) - .1, "NEARLY £200 MILLION", 1260, 260, 60, "card")


# "Profits from those kinds of asset sales no longer increase a club’s spending allowance under the new Squad Cost Ratio calculation."
def no_longer(c, sh, t0, t1):
    bg(sh, "desk")
    tn = W(c, "no longer", t0)
    c.item(sh, calculator(1.25), 1330, 560, 1, None)
    c.item(sh, bundle(5, 260, "£"), 560, 640, 1, None)
    c.item(sh, hotel(.42), 560, 540, 1, None)
    k = arrow(c, sh, t0 + .5, 760, 560, 1040, 560, CREAM, 0, 14)
    c.item(sh, cross(100), 900, 560, 1, tn, "pop")


def allowance(c, sh, t0, t1):
    bg(sh, "wall")
    c.item(sh, gauge(.85), 960, 760, 1, None)
    c.item(sh, hotel(.36), 260, 900, 1, None)
    c.item(sh, team_card(.62), 1660, 800, 1, t0 + .4, "pop")
    c.item(sh, cross(76), 330, 660, 1, t0 + .3, "pop")
    c.item(sh, cross(76), 1780, 640, 1, t0 + .8, "pop")


# "UEFA, whose own squad cost threshold is 70%, also excluded those internal asset sales from its relevant financial calculations."
def uefa70(c, sh, t0, t1):
    bg(sh, "wall")
    c.item(sh, gauge(.70), 960, 800, 1, None)
    c.item(sh, badge("uefa", 110), 960, 170, 1, t0 + .05, "pop")
    pen(c, sh, W(c, "70%,", t0) - .45, "70%", 960, 990, 190, INK, sfx="scribble")


def uefa_excluded(c, sh, t0, t1):
    bg(sh, "desk")
    s_, ys = big_sheet(640, 820, 8, " ")
    c.item(sh, s_ + f'<g transform="translate(0 -330)">{logo("uefa", 0, 0, 90)}</g>', 760, 540, 1, None, rot=-2)
    te = W(c, "excluded", t0)
    for k, j in enumerate((2, 3)):
        stroke(c, sh, te + k * .35, f"M500 {540 + ys[j]:.0f} Q760 {530 + ys[j]:.0f} 1010 {536 + ys[j]:.0f}", .35, RED, 14, 700)
    c.item(sh, hotel(.6), 1420, 760, 1, te - .2, "pop")
    c.item(sh, cross(90), 1560, 420, 1, te + .7, "pop")


# "Alongside the new rules came a new watchdog."
def watchdog(c, sh, t0, t1):
    bg(sh, "sky")
    c.item(sh, dog(1.75), 960, 940, 1, t0 + .1, "up")


# "The Independent Football Regulator, which signed off the Liverpool deal,"
def regulator(c, sh, t0, t1):
    bg(sh, "wall")
    tl = W(c, "Liverpool", t0)
    a = char(c, sh, 700, 1130, 1.5, REGUL, 1, "rest", "flat", t0, t1, 7)
    sh.add(desk(700, 850, 960))
    if L("ifr"):
        c.item(sh, badge("ifr", 90), 700, 965, 1, None)
    else:
        sh.add(f'<g transform="translate(700 965)">{sign("INDEPENDENT FOOTBALL REGULATOR", 780, 80, INK, WHITE, 40)}</g>')
    c.item(sh, sheet(250, 330, "", 5), 1480, 480, 1, None, rot=3)
    c.item(sh, badge("liverpool", 110), 1480, 410, 1, tl - .2, "pop")
    c.item(sh, stamp("APPROVED", MONEY, 44), 1480, 590, 1, tl + .3, "stamp", rot=-8)


# "will license clubs in England’s top five divisions from the ... season."
def licences(c, sh, t0, t1):
    bg(sh, "wall")
    tf = W(c, "five", t0)
    for k in range(5):
        y = 210 + k * 150
        c.item(sh, rect(-560, -56, 1120, 112, (PURPLE, "#4F86C6", "#8FB3D9", "#C9D6E6", CREAM)[k], 6, 10) + "".join(f'<g transform="translate({-430 + q * 120} 0)">{gshield(GCOLS[(q + k) % 5], 56)}</g>' for q in range(6)) + T(str(k + 1), -515, 20, 56, WHITE if k < 2 else INK), 860, y, 1, None if k == 0 else tf - .4 + k * .12, "up")
        c.item(sh, cert(" ", 120, 84, CREAM, RED), 1310, y, 1, tf + .5 + k * .16, "pop")
    printed(c, sh, W(c, "twenty twenty-seven", t0) - .1, "FROM 2027–28", 960, 980, 54, "pill")


# "And in October, its draft State of the Game report showed why it exists."
def report(c, sh, t0, t1):
    bg(sh, "desk")
    c.item(sh, book("STATE OF THE GAME", 600, 780, "#2F5B4A", f'<g transform="translate(16 -120)">{p.football(110)}</g>'), 960, 540, 1, t0, "up", rot=-2)
    c.item(sh, stamp("DRAFT", "#F4C95D", 62), 976, 640, 1, W(c, "draft", t0) - .05, "stamp", rot=8)


# "English football generated more than £9 billion in revenue, yet 94% of clubs in those five divisions lost money."
def nine_bn(c, sh, t0, t1):
    bg(sh)
    c.item(sh, bundle(17, 460, "£"), 960, 930, 1, t0 + .05, "up")
    printed(c, sh, W(c, "£9", t0) - .1, "MORE THAN £9 BILLION", 960, 330, 64, "card")


def lost94(c, sh, t0, t1):
    bg(sh)
    tn = W(c, "94%", t0)
    lose = 94
    for k in range(100):
        c.item(sh, gshield(MONEY, 46), 330 + (k % 20) * 66, 540 + k // 20 * 96, 1, None)
    for r_ in range(5):
        c.item(sh, "".join(f'<g transform="translate({(q % 20) * 66} 0)">{gshield(RED, 46)}</g>' for q in range(20) if r_ * 20 + q < lose), 330, 540 + r_ * 96, 1, tn - .3 + r_ * .14, "fade")
    pen(c, sh, tn - .1, "94% lost money", 960, 300, 180, RED, sfx="scribble")


# "Nearly two-thirds of clubs in the EFL and National League were technically insolvent," / "with liabilities bigger than the book value of their assets."
def insolvent(c, sh, t0, t1):
    bg(sh)
    tn = W(c, "two-thirds", t0)
    c.item(sh, badge("efl", 190), 660, 220, 1, W(c, "EFL", t0) - .15, "pop")
    c.item(sh, badge("nationalleague", 190), 1240, 220, 1, W(c, "National League", t0) - .1, "pop")
    for k in range(3):
        x = 480 + k * 480
        c.item(sh, gshield("#C9CFC6", 260), x, 620, 1, None)
        if k < 2:
            c.item(sh, gshield(RED, 260), x, 620, 1, tn - .3 + k * .25, "pop")
    printed(c, sh, W(c, "technically", t0) - .1, "TECHNICALLY INSOLVENT", 720, 900, 54, "red")


def liabilities(c, sh, t0, t1):
    bg(sh)
    ta = W(c, "bigger", t0)
    sh.add(rect(420, 900, 1080, 14, INK, 0, 7))
    solid(c, sh, 700, 900, 320, 620, RED, t0 + .1)
    solid(c, sh, 1220, 900, 320, 400, MONEY, ta + .2)
    printed(c, sh, t0 + .3, "LIABILITIES", 700, 965, 48, "plain")
    printed(c, sh, W(c, "assets.", t0) - .2, "ASSETS", 1220, 965, 48, "plain")


# "That doesn’t mean they were about to go bust, because owners usually cover the gap." / "But that is precisely the risk."
def cover_gap(c, sh, t0, t1):
    bg(sh, "wall")
    tb = W(c, "because", t0)
    sh.add(rect(-20, 840, 900, 260, "#BDB08E", 6) + rect(1160, 840, 800, 260, "#BDB08E", 6))
    c.item(sh, gshield(A_, 230), 420, 690, 1, None)
    a = char(c, sh, 1500, 840, 1.25, OWNER, -1, "rest", "smile", t0, t1, 3)
    a.pose(tb + .2, "present")
    c.item(sh, bundle(5, 350, "£"), 1020, 915, 1, tb + .1, "drop")


def the_risk(c, sh, t0, t1):
    bg(sh, "wall")
    sh.add(rect(-20, 840, 900, 260, "#BDB08E", 6) + rect(1160, 840, 800, 260, "#BDB08E", 6))
    c.item(sh, gshield(A_, 230), 420, 690, 1, None)
    a = char(c, sh, 1500, 840, 1.25, OWNER, -1, "rest", "flat", t0, t1, 3)
    a.walk(t0 + .1, t0 + 1.4, 1780)
    i = c.item(sh, bundle(5, 350, "£"), 1020, 915, 1, None)
    fall(c, i, W(c, "risk.", t0) - .1, .6, 500)


# "More than a quarter of clubs said they couldn’t survive a month without their owner’s money,"
def one_month(c, sh, t0, t1):
    bg(sh, "wall")
    tm = W(c, "a month", t0)
    for k in range(4):
        c.item(sh, gshield("#C9CFC6", 190), 380 + k * 300, 330, 1, None)
    c.item(sh, gshield(RED, 190), 380, 330, 1, W(c, "quarter", t0) - .1, "pop")
    c.item(sh, hourglass(1.1), 1600, 330, 1, W(c, "couldn’t", t0) - .1, "pop")
    printed(c, sh, W(c, "quarter", t0) + .1, "MORE THAN A QUARTER", 830, 620, 56, "red")
    printed(c, sh, tm - .1, "ONE MONTH", 1600, 620, 56, "pill")


# "and 17 would have lost money even if their players had played for free."
def for_free(c, sh, t0, t1):
    PL.pitch(sh, False, "", INK2, .8, seed=8)
    tf = W(c, "for free.", t0)
    for k in range(3):
        a = player(c, sh, ("plain", "must", "brick")[k], 540 + k * 420, 1000, 1.25, 0, "rest", "flat", (9, 10, 4)[k], k, t0, t1, 5 + k)
        a.pose(tf - .3 + k * .1, "shrug")
    printed(c, sh, W(c, "17", t0) - .1, "17 CLUBS", 960, 170, 64, "card")


# "And there’s a reason clubs keep taking these risks."
def reason(c, sh, t0, t1):
    bg(sh, "desk")
    c.item(sh, die(5), 760, 560, 1, t0 + .05, "drop", rot=-12)
    c.item(sh, die(6), 1160, 600, 1, t0 + .35, "drop", rot=16)


# "The average Premier League club earns more than eight times as much as the average Championship club."
def eight_times(c, sh, t0, t1):
    bg(sh)
    te, tc = W(c, "eight times", t0), W(c, "average Championship", t0)
    sh.add(rect(420, 930, 1080, 14, INK, 0, 7))
    solid(c, sh, 700, 930, 300, 680, PURPLE, t0 + .1)
    c.item(sh, pl_badge(92), 700, 560, 1, W(c, "Premier", t0) - .1, "pop")
    solid(c, sh, 1220, 930, 300, 84, "#8FB3D9", te - .1)
    pen(c, sh, te - .1, "over 8×", 1220, 740, 180, INK, sfx="scribble")
    printed(c, sh, tc, "CHAMPIONSHIP", 1220, 1000, 46)


# "When promotion promises that kind of financial transformation, gambling on success becomes extraordinarily tempting."
def tempting(c, sh, t0, t1):
    bg(sh, "wall")
    sh.add(rect(960, 500, 980, 600, CREAM, 6) + rect(480, 800, 480, 300, CREAM, 6))
    c.item(sh, pl_badge(150), 1440, 790, 1, None)
    a = char(c, sh, 720, 800, 1.1, SMALL, 1, "rest", "smile", t0, t1, 5)
    c.item(sh, sack("£", 1.4), 1300, 500, 1, None)
    a.pose(t0 + .8, "present")
    a.feel(t0 + 1.4, "happy")


uefa70b = uefa70
