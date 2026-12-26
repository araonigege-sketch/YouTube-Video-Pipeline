"""Part 3: what the 108 billion lira is made of."""
from bench import *


def _pile(n=3, h=9, w=250):
    return "".join(f'<g transform="translate({(k - (n - 1) / 2) * (w + 14):.0f} 0)">{bundle(h + (k % 2) * 2, w, "₺")}</g>' for k in range(n))


# "So what is that 108 billion lira actually made of?"
def made_of(c, sh, t0, t1):
    bg(sh)
    sh.add(rect(330, 880, 1260, 14, INK, 0, 7))
    c.item(sh, _pile(4, 12), 960, 880, 1, None)
    m = c.item(sh, p.magnifier(150), 620, 560, 1, t0 + .3, "left")
    move(c, m, t0 + 1.2, 2.4, 0, 0, 560, 40)


# "Here’s the surprise. Very little of it is bank debt."
def not_bank(c, sh, t0, t1):
    bg(sh)
    tv_, tb = W(c, "Very", t0), W(c, "bank", t0)
    sh.add(rect(230, 880, 1460, 14, INK, 0, 7))
    c.item(sh, _pile(3, 14), 1290, 880, 1, None)
    c.item(sh, bank_front(.85), 420, 880, 1, tb - .5, "pop")
    c.item(sh, bundle(2, 180, "₺"), 770, 880, 1, tb + .1, "drop")
    printed(c, sh, tb, "BANK DEBT", 770, 960, 40, "plain")


# "According to figures compiled by Anadolu Agency from the clubs’ own filings,"
def filings(c, sh, t0, t1):
    bg(sh, "desk")
    tf = W(c, "own filings,", t0)
    for k, n in enumerate(CLUBS):
        s_ = rect(-170, -230, 340, 460, WHITE, 6, 6) + logo(n, 0, -130, 130) + "".join(rect(-120, -30 + q * 48, (240, 240, 150, 240, 180)[q], 14, INK2, 0, 7, .35) for q in range(5))
        c.item(sh, s_, 330 + k * 420, 590, 1, t0 + .05 + k * .3, "up", rot=(-3, 1, -1, 3)[k])
    printed(c, sh, W(c, "Anadolu", t0), "ANADOLU AGENCY", 960, 190, 50, "card")


# "only about 7.7 billion lira," / "around 7% of the total, was classed as financial borrowing."
def seven(c, sh, t0, t1):
    bg(sh)
    ta, tb = W(c, "around", t0), W(c, "financial", t0)
    pie(c, sh, 600, 550, 320, (.07, .93), (RED, "#DCCFAE"), (t0 + .25, t0 + .02))
    pen(c, sh, ta + .1, "7%", 1370, 470, 230, RED, sfx="scribble")
    printed(c, sh, tb - .1, "FINANCIAL BORROWING", 1370, 680, 48, "red")


# "The biggest item, almost 44 billion lira, is trade payables:"
def payables(c, sh, t0, t1):
    bg(sh)
    ta, tp = W(c, "almost", t0), W(c, "trade", t0)
    pie(c, sh, 600, 550, 320, (.07, .41, .52), (RED, MUSTARD, "#DCCFAE"), (t0, t0 + .3, t0))
    printed(c, sh, ta, "ALMOST ₺44 BILLION", 1390, 480, 56, "plain")
    printed(c, sh, tp - .1, "TRADE PAYABLES", 1390, 610, 52, "pill")


# "money owed for transfer fees, agents and other suppliers."
def owed(c, sh, t0, t1):
    bg(sh, "wall")
    for k, (w, lk, seed) in enumerate((("transfer fees,", dict(BANKER, mustache=False, glasses=False), 1), ("agents", AGENT, 2), ("other", C.worker(), 3))):
        t = W(c, w, t0) - .25
        x = 480 + k * 480
        ch = char(c, sh, x, 1000, 1.35, lk, 0, "holdup", "flat", t0, t1, seed)
        hx, hy = hand_xy(x, 1000, 1.35, "holdup")
        inn = (shirt(SKY, "", .42), f'<g transform="scale(.62)">{case()}</g>', "")[k]
        s_ = rect(-62, -84, 124, 168, WHITE, 5, 5) + T("€", 0, 8, 62, RED) + "".join(rect(-40, 34 + q * 20, 80, 8, INK2, 0, 4, .4) for q in range(2))
        c.item(sh, s_, hx, hy - 60, 1, t, "pop")
        ch.nod(t + .2, 1)


# "The second biggest, nearly 29.5 billion lira, is more unusual."
def advance(c, sh, t0, t1):
    bg(sh)
    tn = W(c, "nearly", t0)
    pie(c, sh, 600, 550, 320, (.07, .41, .27, .25), (RED, MUSTARD, INK2, "#DCCFAE"), (t0, t0, t0 + .25, t0))
    pen(c, sh, tn, "₺29.5 billion", 1400, 580, 135, INK, sfx="scribble")


# "It’s money the clubs have already collected for future seasons."
def future_money(c, sh, t0, t1):
    bg(sh)
    tc, tf = W(c, "already", t0), W(c, "future", t0)
    for k in range(3):
        x = 1050 + k * 300
        c.item(sh, rect(-125, -150, 250, 300, WHITE, 6, 12) + rect(-125, -150, 250, 84, INK2, 6, 12) + f'<g transform="translate(0 -108) scale(.5)">{p.football(60)}</g>' + "".join(rect(-90 + (q % 4) * 50, -36 + (q // 4) * 54, 30, 30, INK2, 0, 5, .25) for q in range(12)), x, 420, 1, None)
    printed(c, sh, tf - .1, "FUTURE SEASONS", 1350, 680, 46, "pill")
    c.item(sh, crest("fenerbahce", 210, True), 420, 430, 1, None)
    for k in range(3):
        coins_fly(c, sh, tc - .2 + k * .35, 1050 + k * 300, 560, 520, 640, 4, .18, .7, 34, -170, "₺")
    c.item(sh, bundle(6, 260, "₺"), 420, 780, 1, tc + .5, "up")


# "Payments for executive boxes, season tickets, sponsorship and advertising, received in advance."
def in_advance(c, sh, t0, t1):
    bg(sh)
    box = rect(-150, -100, 300, 200, "#DDE3E0", 6, 10) + rect(-126, -78, 252, 104, SOFT_BLUE, 5, 6) + "".join(rect(-116 + k * 60, 44, 44, 50, BRICK, 5, 8) for k in range(4))
    card = rect(-150, -95, 300, 190, FBN, 6, 18) + f'<circle cx="-78" r="44" fill="{CREAM}" {p.S} stroke-width="4"/>' + rect(-10, -40, 130, 18, CREAM, 0, 9) + rect(-10, 0, 90, 18, CREAM, 0, 9)
    ad = shirt(SKY, rect(-38, -34, 76, 46, WHITE, 4, 6), 1.15)
    for k, (w, s_, tx) in enumerate((("executive", box, "EXECUTIVE BOXES"), ("season tickets,", card, "SEASON TICKETS"), ("sponsorship", ad, "SPONSORSHIP"))):
        x, t = 420 + k * 540, W(c, w, t0) - .1
        c.item(sh, s_, x, 420, 1, t, "pop")
        printed(c, sh, t + .15, tx, x, 610, 38, "plain")
    c.item(sh, stamp("PAID IN ADVANCE", MONEY, 64), 960, 850, 1, W(c, "received", t0), "stamp", rot=-3)


# "There’s nothing wrong with collecting money early." / "Plenty of businesses do it."
def early(c, sh, t0, t1):
    bg(sh)
    tp = W(c, "Plenty", t0)
    items = ((400, 560, ticket("", 400, 200, SOFT_BLUE, f'<g transform="translate(-40 0) scale(.85)">{p.plane(WHITE)}</g>'), "FLIGHTS"),
             (960, 560, ticket("", 400, 200, "#D9A7A0", f'<g transform="translate(-40 6)"><path d="M-46 -46 H46 V-6 Q46 50 0 52 Q-46 50 -46 -6 Z" fill="{WHITE}" {p.S} stroke-width="5"/><circle cx="-18" cy="-14" r="6" fill="{INK}"/><circle cx="18" cy="-14" r="6" fill="{INK}"/><path d="M-22 14 Q0 36 22 14" fill="none" {p.S} stroke-width="5"/></g>'), "THEATRE"),
             (1520, 560, ticket("", 400, 200, MUSTARD, f'<g transform="translate(-40 0)">{p.football(54)}</g>'), "FOOTBALL"))
    for k, (x, y, s_, tx) in enumerate(items):
        t = (tp - .2, tp + .25, t0 + .1)[k]
        c.item(sh, s_, x, y, 1, t, "pop")


# "The risk comes when next season’s income has already been spent on this season’s squad."
def borrowed_season(c, sh, t0, t1):
    bg(sh)
    tn, ts, tq = W(c, "next", t0), W(c, "spent", t0), W(c, "this season’s", t0)
    sh.add(rect(200, 900, 1520, 14, INK, 0, 7))
    for x, tx in ((560, "NEXT SEASON"), (1360, "THIS SEASON")):
        sh.add(rect(x - 200, 400, 400, 500, WHITE, 0, 30))
        printed(c, sh, tn if x < 900 else tq - .1, tx, x, 980, 44, "plain")
    level(c, sh, 560, 896, 386, 420, 24, ts - .2, 1.8, LIRA)
    level(c, sh, 1360, 896, 386, 30, 420, ts - .1, 1.8, LIRA)
    for x in (560, 1360):
        sh.add(f'<rect x="{x - 200}" y="400" width="400" height="500" rx="30" fill="none" {p.S} stroke-width="8"/>' + rect(x - 220, 372, 440, 40, CREAM, 6, 12))
    arrow(c, sh, ts - .2, 640, 330, 1280, 330, RED, -120, 14, .7)


# "And even 108 billion lira isn’t the full picture."
def full_picture(c, sh, t0, t1):
    bg(sh, "wall")
    te = W(c, "full", t0)
    sh.add(rect(480, 150, 960, 640, "#C99A3C", 6, 6) + rect(520, 190, 880, 560, WHITE, 5))
    sh.add(f'<clipPath id="fpc"><rect x="522" y="192" width="876" height="556"/></clipPath><g clip-path="url(#fpc)"><g transform="translate(1180 748)">{_pile(4, 14)}</g></g>')
    c.item(sh, f'<g>{_pile(2, 14)}</g>', 1590, 1040, 1, te - .1, "pop")


# "It doesn’t include future wages that clubs have promised players for services they haven’t yet provided."
def future_wages(c, sh, t0, t1):
    bg(sh, "desk")
    tf, tp, ts = W(c, "future", t0), W(c, "promised", t0), W(c, "services", t0)
    printed(c, sh, tf + .2, "FUTURE WAGES", 960, 910, 50, "pill")
    for k in range(4):
        s_ = rect(-165, -220, 330, 440, WHITE, 6, 6) + T("WAGES", 0, -140, 54) + T("€", 0, -50, 76, RED) + "".join(rect(-115, 0 + q * 46, (230, 230, 140, 180)[q], 14, INK2, 0, 7, .35) for q in range(4))
        c.item(sh, s_, 330 + k * 420, 470, 1, (t0 + .15, tf + .35, tp + .05, ts - .15)[k], "up", rot=(-2, 2, -1, 2)[k])


# "Against all of that, the four clubs reported annual income of around 58 billion lira."
def vs_income(c, sh, t0, t1):
    bg(sh)
    ti, ta = W(c, "annual", t0), W(c, "around", t0)
    sh.add(rect(330, 880, 1260, 14, INK, 0, 7))
    c.item(sh, bundle(24, 330, "₺"), 640, 880, 1, None)
    c.item(sh, bundle(13, 330, "₺"), 1280, 880, 1, ti - .2, "up")
    printed(c, sh, t0 + .1, "OWED", 640, 960, 44, "plain")
    printed(c, sh, ti, "ANNUAL INCOME", 1280, 960, 44, "plain")
    pen(c, sh, ta + .1, "₺58 billion", 1280, 420, 150, INK, sfx="scribble")
