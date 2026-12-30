"""Part 13: why revenue has to be real: two clubs and one rule, and the Squad Cost Ratio."""
from bench import *
import places as PL

A, B = GCOLS[0], GCOLS[1]


# "So why does an accounting dispute matter so much?"
def why_matter(c, sh, t0, t1):
    bg(sh, "wall")
    a = char(c, sh, 960, 1130, 1.5, AUDITOR, 0, "rest", "flat", t0, t1, 1)
    sh.add(desk(960, 850, 1100))
    for k, x in enumerate((560, 1360)):
        c.item(sh, notes_paper(6 + 2 * k), x, 850, 1, None)
    a.pose(t0 + .4, "shrug")


# "Because of how modern football’s spending rules work."
def rules_work(c, sh, t0, t1):
    bg(sh, "desk")
    c.item(sh, book("SPENDING RULES", 640, 780, "#22385E", f'<g transform="translate(16 -110)">{shirt(WHITE, "", 1.5, SKY)}</g>'), 960, 540, 1, t0, "up", rot=-2)


# "Imagine two clubs," / "and a rule that lets each spend up to 85% of its revenue on its squad."
def imagine(c, sh, t0, t1):
    split_floor(sh)
    c.item(sh, gshield(A, 330), 480, 500, 1, None)
    c.item(sh, gshield(B, 330), 1440, 500, 1, t0 + .4, "pop")
    printed(c, sh, t0 + .15, "CLUB A", 480, 830, 60, "pill")
    printed(c, sh, t0 + .6, "CLUB B", 1440, 830, 60, "pill")


def rule85(c, sh, t0, t1):
    bg(sh)
    tn, ts = W(c, "85%", t0), W(c, "squad.", t0)
    c.item(sh, wedge(330, .85, MONEY, -90), 760, 560, 1, tn - .3, "pop")
    c.item(sh, wedge(330, .15, "#D9D2C0", 216), 760, 560, 1, None)
    printed(c, sh, tn - .05, "85%", 790, 620, 74, "plain", CREAM)
    c.item(sh, shirt(A, "", 1.7), 1400, 520, 1, ts - .25, "pop")
    printed(c, sh, ts, "SQUAD", 1400, 780, 54, "pill")


def _ab(sh):
    split_floor(sh)
    sh.add(rect(170, 930, 620, 14, INK, 0, 7) + rect(1130, 930, 620, 14, INK, 0, 7))


# "Club A earns £100 million, so it can spend £85 million." / "Club B earns £150 million, so it can spend £127.5 million."
def club_a(c, sh, t0, t1):
    _ab(sh)
    c.item(sh, gshield(A, 120), 480, 160, 1, None)
    c.item(sh, gshield(B, 120), 1440, 160, 1, None)
    ta = W(c, "£100", t0)
    solid(c, sh, 340, 930, 210, 340, MONEY, t0 + .1)
    printed(c, sh, ta - .1, "£100 MILLION", 340, 540, 46, "card")
    solid(c, sh, 640, 930, 210, 289, A, W(c, "£85", t0) - .5)
    printed(c, sh, W(c, "£85", t0) - .1, "£85 MILLION", 640, 995, 46, "card")


def club_b(c, sh, t0, t1):
    _ab(sh)
    c.item(sh, gshield(A, 120), 480, 160, 1, None)
    c.item(sh, gshield(B, 120), 1440, 160, 1, None)
    solid(c, sh, 340, 930, 210, 340, MONEY, None)
    printed(c, sh, t0 - 1, "£100 MILLION", 340, 540, 46, "card")
    solid(c, sh, 640, 930, 210, 289, A, None)
    printed(c, sh, t0 - 1, "£85 MILLION", 640, 995, 46, "card")
    solid(c, sh, 1300, 930, 210, 510, MONEY, t0 + .1)
    printed(c, sh, W(c, "£150", t0) - .1, "£150 MILLION", 1300, 370, 46, "card")
    solid(c, sh, 1600, 930, 210, 433, B, W(c, "£127.5", t0) - .5)
    printed(c, sh, W(c, "£127.5", t0) - .1, "£127.5 MILLION", 1590, 995, 46, "card")


# "That’s £42.5 million more for players, every season."
def more42(c, sh, t0, t1):
    bg(sh)
    te = W(c, "every season.", t0)
    c.item(sh, gshield(B, 170), 960, 210, 1, None)
    pen(c, sh, W(c, "£42.5", t0) - .15, "+£42.5 million", 960, 520, 200, INK, sfx="scribble")
    for k in range(5):
        c.item(sh, shirt(B, "", 1.1), 520 + k * 220, 830, 1, te - .6 + k * .16, "pop")


# "Now imagine that Club B’s extra £50 million didn’t really come from sponsors at all, but from its owner," / "presented as commercial income."
def extra50(c, sh, t0, t1):
    bg(sh, "wall")
    ts, to = W(c, "sponsors", t0), W(c, "but from", t0)
    c.item(sh, gshield(B, 190), 1500, 480, 1, None)
    c.item(sh, bundle(7, 210, "£"), 1500, 850, 1, None)
    printed(c, sh, W(c, "£50", t0) - .1, "£50 MILLION", 1500, 920, 54, "card")
    k = c.item(sh, tower_block(T("SPONSOR", 0, 20, 46), .8), 520, 960, 1, None)
    c.item(sh, cross(100), 700, 430, 1, W(c, "didn’t", t0) + .5, "pop")
    a = char(c, sh, 960, 1000, 1.35, OWNER, 1, "rest", "smile", t0, t1, 3)
    a.pose(to, "present")
    printed(c, sh, to, "OWNER", 960, 330, 50)


def presented(c, sh, t0, t1):
    bg(sh, "desk")
    c.item(sh, sack("£", 1.7), 960, 760, 1, None)
    i = c.item(sh, rect(-380, -110, 760, 220, WHITE, 6, 12) + T("COMMERCIAL INCOME", 0, 20, 58), 960, 700, 1, W(c, "commercial", t0) - .25, "drop", rot=-3)


# "Then that extra spending power isn’t the reward for running a bigger business."
def not_reward(c, sh, t0, t1):
    bg(sh, "wall")
    sh.add(rect(660, 760, 600, 340, CREAM, 6))
    c.item(sh, gshield(B, 230), 960, 610, 1, None)
    c.item(sh, medal(1.3), 1420, 420, 1, t0 + .5, "pop")
    c.item(sh, cross(90), 1560, 300, 1, W(c, "isn’t", t0) + .3, "pop")


# "It’s an advantage gained around the rules."
def around_rules(c, sh, t0, t1):
    bg(sh)
    ta = W(c, "around", t0)
    c.item(sh, book("THE RULES", 400, 520, "#22385E"), 960, 560, 1, None)
    k = c.item(sh, gshield(B, 150), 330, 640, 1, None)
    stroke(c, sh, t0 + .3, "M420 640 C480 60 1400 60 1490 640", 1.3, RED, 14, 1900)
    c.tween(k, t0 + .5, .6, "translate(0 0)", "translate(630 -435)", "power1.in")
    c.tween(k, t0 + 1.1, .6, "translate(630 -435)", "translate(1240 0)", "power1.out")


# "That’s a hypothetical, not a reconstruction of City’s accounts, and City’s case concerned older rules."
def hypothetical(c, sh, t0, t1):
    bg(sh, "desk")
    tn, to = W(c, "not a", t0), W(c, "older", t0)
    printed(c, sh, t0 + .1, "HYPOTHETICAL", 960, 250, 66, "card")
    c.item(sh, folder("", "#8FC0E6", 460, 330, f'<g transform="translate(0 30)">{logo("mancity", 0, 0, 170)}</g>'), 640, 640, 1, tn, "pop", rot=-3)
    c.item(sh, cross(90), 850, 480, 1, tn + .6, "pop")
    c.item(sh, book("OLDER RULES", 360, 440, "#7A5434"), 1320, 660, 1, to - .4, "pop", rot=3)


# "But it shows why the question of what counts as genuine revenue sits at the heart of the whole system."
def genuine(c, sh, t0, t1):
    bg(sh, "desk")
    tg, th = W(c, "genuine", t0), W(c, "heart", t0)
    c.item(sh, bundle(5, 460, "£"), 960, 660, 1, None)
    k = c.item(sh, magnifier(1.5), 1180, 480, 1, t0 + .5, "pop")
    slide(c, k, tg - .6, 1.2, 0, 0, -330, 40)
    printed(c, sh, tg, "GENUINE REVENUE?", 960, 850, 60, "card")


# "And from the ... season, those rules changed anyway."
def rules_changed(c, sh, t0, t1):
    bg(sh, "desk")
    a = c.item(sh, book("", 460, 600, "#7A5434", T("PSR", 16, 40, 110, CREAM)), 640, 540, 1, None, rot=-3)
    printed(c, sh, W(c, "twenty twenty-six", t0) - .1, "FROM 2026–27", 1340, 540, 62, "pill")


# "The Premier League replaced its old Profitability and Sustainability Rules with a Squad Cost Ratio,"
def replaced(c, sh, t0, t1):
    bg(sh, "desk")
    tw = W(c, "with a Squad", t0)
    a = c.item(sh, book("", 460, 600, "#7A5434", T("PSR", 16, 40, 110, CREAM)), 640, 540, 1, None, rot=-3)
    slide(c, a, tw - .3, .7, 0, 0, -1100, 0)
    b = c.item(sh, book("SQUAD COST RATIO", 560, 720, "#38003C", f'<g transform="translate(16 -200)">{rect(-150, -66, 300, 132, WHITE, 0, 10)}{pl_badge(100, False)}</g>'), 960, 540, 1, tw, "up", rot=2)


# "which measures what clubs spend on wages, transfers and agents against their football income and player-trading profits,"
def scales(c, sh, t0, t1):
    bg(sh)
    ta = W(c, "against", t0)
    sh.add(rect(948, 300, 24, 620, DARKWOOD, 6) + rect(780, 910, 360, 34, DARKWOOD, 6, 8))
    beam = c.item(sh, rect(-560, -11, 1120, 22, DARKWOOD, 6, 8) + f'<circle r="26" fill="{MUSTARD}" {p.S}/>', 960, 310, 1, None)
    for x in (430, 1490):
        c.item(sh, f'<path d="M0 0 L-190 300 H190 Z" fill="none" {p.S} stroke-width="5"/>' + rect(-220, 300, 440, 28, MUSTARD, 6, 12), x, 320, 1, None)
    for k, (tx, w) in enumerate((("WAGES", "wages,"), ("TRANSFERS", "transfers"), ("AGENTS", "agents"))):
        c.item(sh, rect(-150, -34, 300, 68, (A, BRICK, "#D98A7C")[k], 5, 8) + T(tx, 0, 16, 44, WHITE), 430, 582 - k * 72, 1, W(c, w, t0) - .2, "drop")
    for k, (tx, w) in enumerate((("INCOME", "football income"), ("TRADING", "player-trading"))):
        c.item(sh, rect(-150, -34, 300, 68, MONEY, 5, 8) + T(tx, 0, 16, 44, WHITE), 1490, 582 - k * 72, 1, W(c, w, t0) - .1, "drop")


# "with a principal threshold of 85%." / "It isn’t an absolute cap, and it was approved in November 2025, long before the City verdict."
def threshold85(c, sh, t0, t1):
    bg(sh, "wall")
    c.item(sh, gauge(.85), 960, 740, 1, t0, "pop")
    pen(c, sh, W(c, "85%.", t0) - .15, "85%", 960, 950, 200, INK, sfx="scribble")


def before_verdict(c, sh, t0, t1):
    bg(sh, "wall")
    tn, tl = W(c, "November", t0), W(c, "long before", t0)
    sh.add(rect(330, 690, 1260, 14, INK, 0, 7))
    c.item(sh, calendar("NOVEMBER", "2025", 1.25), 560, 420, 1, tn - .3 if tn - .3 > t0 + .1 else t0, "drop")
    c.item(sh, calendar("SEPTEMBER", "2026", 1.25), 1360, 420, 1, tl, "drop")
    for x, t in ((560, tn), (1360, tl + .1)):
        c.item(sh, f'<circle r="24" fill="{RED}" {p.S}/>', x, 697, 1, t, "pop")
    c.item(sh, stamp("APPROVED", MONEY, 60), 560, 840, 1, tn + .4, "stamp", rot=-4)
    c.item(sh, badge("mancity", 120), 1360, 850, 1, tl + .3, "pop")
