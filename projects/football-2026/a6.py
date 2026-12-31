"""Part 6: the Super League ends, and what £2 billion really bought at Liverpool."""
from bench import *
import places as PL


# "It wasn’t the only plan to reshape football that died in 2026."
def only_plan(c, sh, t0, t1):
    bg(sh, "wall")
    i = c.item(sh, sheet(230, 300, "PLAN", 5), 960, 560, 1, None, rot=8)
    c.tween(i, t0 + .1, .8, "translate(0 -420) rotate(-14)", "translate(-40 -20) rotate(-6)", "bounce.out")
    k = c.item(sh, sheet(230, 300, "PLAN", 5), 1330, 500, 1, W(c, "only plan", t0), "pop", rot=5)
    slide(c, k, W(c, "died", t0) - .3, .7, 0, 0, -290, 40, 1, .9)
    c.item(sh, bin_(2.1), 960, 960, 1, None)


# "In February, Barcelona walked away from the European Super League,"
def barca_walks(c, sh, t0, t1):
    bg(sh, "sky")
    tw = W(c, "walked", t0)
    c.item(sh, tower_block(T("SUPER LEAGUE", 0, 18, 36, INK), 1.05, "#E9DFC4"), 560, 890, 1, None)
    b = c.item(sh, badge("barcelona", 190), 800, 760, 1, W(c, "Barcelona", t0) - .15, "pop")
    slide(c, b, tw, 1.6, 0, 0, 760, 0)
    c.item(sh, calendar("", "FEB", .9), 1650, 210, 1, None)


# "and days later Real Madrid, its last major backer," / "reached an agreement of principles with UEFA."
def madrid(c, sh, t0, t1):
    bg(sh)
    tr = W(c, "reached", t0 - 5)
    a = c.item(sh, badge("realmadrid", 230), 440 if sh.t0 > tr - .5 else 960, 500, 1, None if sh.t0 > tr - .5 else t0 + .05, "pop")
    if sh.t0 > tr - .5:
        c.item(sh, badge("uefa", 150), 1480, 500, 1, tr, "pop")
        c.item(sh, shake_hands(1.2), 940, 500, 1, W(c, "agreement", t0) - .1, "pop")
    else:
        printed(c, sh, W(c, "last major", t0) - .05, "LAST MAJOR BACKER", 960, 800, 52, "pill")


# "Five years after its launch, the original breakaway project had effectively lost its last major hope."
def lights_out(c, sh, t0, t1):
    bg(sh, "sky")
    tl = W(c, "effectively", t0)
    c.item(sh, tower_block(T("SUPER LEAGUE", 0, 18, 36, INK), 1.05, "#E9DFC4"), 960, 890, 1, None)
    printed(c, sh, t0 + .1, "2021 – 2026", 1540, 330, 56, "card")
    c.item(sh, sign("CLOSED", 330, 110, RED, WHITE, 70), 960, 800, 1, tl - .1, "drop", rot=-5)


# "But both episodes raised a question that runs through the whole of 2026."
def question(c, sh, t0, t1):
    bg(sh, "cork")
    tq = W(c, "question", t0)
    c.item(sh, poster(330, 400, logo("fifa", 0, 20, 110)), 440, 480, 1, None, rot=-3)
    c.item(sh, poster(330, 400, T("SUPER", 0, 0, 62) + T("LEAGUE", 0, 66, 62)), 1480, 480, 1, None, rot=3)
    pen(c, sh, tq - .1, "?", 960, 640, 380, CREAM, sfx="scribble")


# "What exactly are investors buying when they buy into football?"
def what_buying(c, sh, t0, t1):
    bg(sh, "wall")
    tb = W(c, "buying", t0)
    a = char(c, sh, 560, 1000, 1.5, INV, 1, "rest", "flat", t0, t1, 1)
    a.pose(t0 + .4, "think")
    k = c.item(sh, rect(-190, -300, 380, 300, "#C9A46A", 6, 6) + rect(-206, -330, 412, 60, "#B98F56", 6, 6) + rect(-30, -330, 60, 330, RED, 5) + rect(-206, -330, 412, 60, "none", 6, 6) + f'<path d="M0 -330 Q-110 -430 -120 -360 Q-110 -320 0 -330 Q110 -430 120 -360 Q110 -320 0 -330 Z" fill="{RED}" {p.S}/>', 1300, 1000, 1, None)
    c.tween(k, tb - .1, .28, "translate(0 0) rotate(0)", "translate(0 0) rotate(2)", "sine.inOut", repeat=5, yoyo=True)
    c.item(sh, p.football(62), 1300, 560, 1, W(c, "football?", t0) - .15, "pop")


# "In August, Fenway Sports Group agreed to sell around 38% of Liverpool to a consortium" / "led by Amit Bhatia"
def sell38(c, sh, t0, t1):
    bg(sh)
    ts = W(c, "38%", t0)
    c.item(sh, wedge(330, .62, "#B8333B", 47), 960, 540, 1, None)
    w = c.item(sh, wedge(330, .38, "#D98A8F", -90), 960, 540, 1, None)
    slide(c, w, ts - .1, .8, 0, 0, 120, -50)
    c.item(sh, f'<circle r="104" fill="{WHITE}" {p.S} stroke-width="5"/>' + logo("liverpool", 0, 0, 160), 960, 540, 1, W(c, "Fenway", t0) - .3, "pop")
    printed(c, sh, ts - .05, "38%", 1560, 300, 70, "card")
    printed(c, sh, W(c, "Fenway", t0) - .05, "FENWAY SPORTS GROUP", 960, 960, 46)


def consortium(c, sh, t0, t1):
    bg(sh, "cork")
    ta, tb, ts = W(c, "led by", t0), W(c, "Jeff Bezos", t0), W(c, "and the Facebook", t0)
    for k, (key, nm, t) in enumerate((("bhatia", "Amit Bhatia", t0), ("bezos", "Jeff Bezos", tb - .15), ("saverin", "Eduardo Saverin", ts + .2))):
        if key == "bhatia" and not PH("bhatia"):
            c.item(sh, person_card(INV3), 420, 490, 1, t0, "pop", rot=-3)
            printed(c, sh, ta, "AMIT BHATIA", 424, 724, 36, "plain")
        else:
            pic(c, sh, t, key, nm, 420 + k * 540, 490, 440, 560, (-3, 2, -2)[k])


# "On 7 December, the Independent Football Regulator and the Premier League approved it."
def approved(c, sh, t0, t1):
    bg(sh, "desk")
    ti, tp = W(c, "Independent", t0), W(c, "Premier League", t0)
    c.item(sh, calendar("DECEMBER", "7", .95), 280, 250, 1, None, rot=-3)
    s_, ys = big_sheet(620, 860, 8, "SALE OF SHARES")
    c.item(sh, s_, 960, 540, 1, None)
    c.item(sh, stamp("APPROVED", MONEY, 56), 960, 560, 1, ti + 1.2, "stamp", rot=-7)
    c.item(sh, stamp("APPROVED", MONEY, 56), 960, 760, 1, W(c, "approved it.", t0) - .1, "stamp", rot=4)
    printed(c, sh, ti - .05, "REGULATOR", 1580, 560, 44)
    c.item(sh, pl_badge(130), 1580, 770, 1, tp - .1, "pop")


# "Fenway keeps control for now," / "although the consortium reportedly has an option to take over within the next 12 months."
def control(c, sh, t0, t1):
    bg(sh, "wall")
    ta = W(c, "although", t0 - 3)
    a = char(c, sh, 520, 1000, 1.45, OWNER, 1, "rest", "smile", t0, t1, 2)
    b = char(c, sh, 1430, 1000, 1.45, INV, -1, "rest", "flat", t0, t1, 3)
    hx, hy = hand_xy(520, 1000, 1.45, "holdup")
    c.item(sh, keys(1.0), hx + 6, hy + 26, 1, None)
    a.pose(t0 - 1, "holdup")
    if sh.t0 > ta - .5:
        c.item(sh, hourglass(1.15), 1100, 470, 1, W(c, "option", t0) - .1, "pop")
        printed(c, sh, W(c, "12 months.", t0) - .1, "12 MONTHS", 1100, 760, 52, "pill")
        b.pose(ta + .4, "think").feel(W(c, "take over", t0), "pleased")


# "The price was widely reported at around £2 billion."
def cheque2bn(c, sh, t0, t1):
    bg(sh, "desk")
    cheque(c, sh, t0, "FENWAY SPORTS GROUP", "2 billion", 960, 520, 1.5, "38% OF LIVERPOOL", "THE CONSORTIUM", W(c, "£2", t0) - .3, "up", words="Two billion pounds")


# "Fenway bought the entire club for £300 million in 2010."
def bought2010(c, sh, t0, t1):
    bg(sh, "sky")
    pic(c, sh, t0, "anfield", "Anfield", 690, 500, 900, 620, -2)
    printed(c, sh, W(c, "£300", t0) - .1, "£300 MILLION", 1500, 430, 60, "card")
    printed(c, sh, W(c, "2010.", t0) - .1, "2010", 1500, 580, 52, "pill")


# "If £2 billion buys 38%," / "the whole club is implicitly worth around £5.3 billion."
def implied(c, sh, t0, t1):
    bg(sh)
    tw = W(c, "the whole", t0 - 3)
    sh.add(rect(360, 910, 1200, 14, INK, 0, 7))
    solid(c, sh, 640, 910, 300, 228, "#D98A8F", t0)
    printed(c, sh, W(c, "38%,", t0 - 3) - .2, "38%", 640, 800, 60, "plain")
    printed(c, sh, t0 + .1, "£2 BILLION", 640, 620, 54, "card")
    if sh.t0 > tw - .5:
        solid(c, sh, 1240, 910, 300, 600, "#B8333B", tw)
        printed(c, sh, tw + .4, "100%", 1240, 620, 60, "plain", CREAM)
        printed(c, sh, W(c, "£5.3", t0) - .1, "£5.3 BILLION", 1240, 240, 58, "card")


# "That isn’t an official valuation, or Fenway’s profit," / "because it ignores everything Fenway has put in since."
def not_official(c, sh, t0, t1):
    bg(sh, "desk")
    tb = W(c, "because", t0 - 3)
    if sh.t0 < tb - .5:
        for k, (tx, w) in enumerate((("OFFICIAL VALUATION", "official"), ("FENWAY’S PROFIT", "Fenway’s profit,"))):
            y = 370 + k * 320
            c.item(sh, rect(-520, -100, 1040, 200, CREAM, 6, 12) + T(tx, -70, 22, 62), 960, y, 1, None if k == 0 else W(c, "or Fenway’s", t0) - .1, "pop")
            c.item(sh, cross(84), 1385, y, 1, W(c, w, t0) + .5, "pop")
        return
    c.item(sh, stad(760, "#B8333B"), 960, 880, 1, None)
    for k in range(6):
        c.item(sh, bundle(5, 130), 470 + k * 196, 990, 1, sh.t0 + .15 + k * .25, "up")


# "But it shows how far the price of owning an elite club has risen."
def risen(c, sh, t0, t1):
    bg(sh)
    sh.add(rect(380, 940, 1180, 14, INK, 0, 7) + rect(380, 200, 14, 754, INK, 0, 7))
    c.item(sh, badge("liverpool", 190), 620, 380, 1, None)
    c.item(sh, Y.price_tag("£"), 1560, 190, 1.7, W(c, "risen.", t0) - .1, "pop", rot=-8)
    q = [(380, 880), (640, 800), (840, 820), (1040, 620), (1190, 580), (1400, 260)]
    stroke(c, sh, W(c, "how far", t0) - .3, "M" + " L".join(f"{x + 80} {y}" for x, y in q), 1.6, RED, 14, 1500)


# "And notice where the money went." / "Money paid to an existing owner for their shares doesn’t automatically become money for transfers or a new training ground."
def where_went(c, sh, t0, t1):
    bg(sh, "wall")
    a = char(c, sh, 420, 1000, 1.4, INV, 1, "present", "smile", t0, t1, 3)
    b = char(c, sh, 1500, 1000, 1.4, OWNER, -1, "rest", "smile", t0, t1, 4)
    c.item(sh, badge("liverpool", 230), 960, 400, 1, None)
    k = c.item(sh, sack("£", 1.2), 660, 1000, 1, None)
    slide(c, k, t0 + .35, 1.3, 0, 0, 610, 0)
    b.pose(t0 + 1.5, "celebrate").feel(t0 + 1.5, "happy")


def not_transfers(c, sh, t0, t1):
    bg(sh)
    tt, tg = W(c, "transfers", t0), W(c, "training", t0)
    b = char(c, sh, 380, 1000, 1.35, OWNER, 1, "hips", "smile", t0, t1, 4)
    c.item(sh, sack("£", 1.05), 640, 1000, 1, None)
    c.item(sh, shirt("#B8333B", "", 1.6), 1060, 500, 1, None)
    c.item(sh, rect(-170, -110, 340, 220, "#7FB07A", 6, 6) + f'<rect x="-150" y="-90" width="300" height="180" fill="none" stroke="{WHITE}" stroke-width="6"/><line x1="0" y1="-90" x2="0" y2="90" stroke="{WHITE}" stroke-width="6"/><circle r="38" fill="none" stroke="{WHITE}" stroke-width="6"/>', 1550, 500, 1, tg - .5, "pop")
    printed(c, sh, tt - .1, "TRANSFERS", 1060, 740, 46)
    printed(c, sh, tg - .1, "TRAINING GROUND", 1550, 740, 46)
    c.item(sh, cross(90), 1180, 380, 1, tt + .5, "pop")
    c.item(sh, cross(90), 1720, 380, 1, tg + .5, "pop")


# "Buying into a club and investing in a club are two very different things."
def two_things(c, sh, t0, t1):
    split_floor(sh)
    ti = W(c, "investing", t0)
    c.item(sh, cert("SHARES", 520, 340), 480, 480, 1, None, rot=-3)
    c.item(sh, stad(620, "#4F86C6"), 1440, 640, 1, ti - .2, "up")
    printed(c, sh, t0 + .2, "BUYING INTO", 480, 830, 54, "pill")
    printed(c, sh, ti, "INVESTING IN", 1440, 830, 54, "pill")


madrid2, control2, implied2, not_official2 = madrid, control, implied, not_official
