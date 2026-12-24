"""Part 6: the June 2026 agreement and the promise behind it."""
from bench import *


def bond(txt="BOND", w=560, h=360, col="#DDE8DC", inner=""):
    """A bond certificate."""
    return (rect(-w / 2 + 12, -h / 2 + 14, w, h, INK, 0, 10, .15) + rect(-w / 2, -h / 2, w, h, col, 6, 10) + f'<rect x="{-w / 2 + 20}" y="{-h / 2 + 20}" width="{w - 40}" height="{h - 40}" fill="none" stroke="{INK2}" stroke-width="5" stroke-dasharray="2 8"/>'
            + T(txt, 0, -h / 2 + 96, 62) + inner)


# "Of course, United could always sell some of their more expensive players,"
def sell_players(c, sh, t0, t1):
    bg(sh, "sky")
    ts, te = W(c, "sell", t0), W(c, "more expensive", t0)
    q = [player(c, sh, "united", x, 1000, 1.25, 1, "rest", "smile", n, k, t0, t1, 10 + k) for k, (x, n) in enumerate(((420, 4), (800, 8), (1180, 10)))]
    q[2].walk(te, max(1.6, t1 - te - .1), 1720)


# "bring the wage bill down" / "and use the money to pay off some of those bills." / "And that would certainly help."
def wage_down(c, sh, t0, t1):
    bg(sh)
    tb, tu, th = W(c, "down", t0), W(c, "pay off", t0), W(c, "certainly", t0)
    for k in range(3):
        i = c.item(sh, notes_stack(4, 260), 430, 800 - k * 104, 1, None)
        if k:
            c.tween(i, tb - .3 + (2 - k) * .15, .5, "translate(0 0) scale(1)", "translate(0 -900) scale(1)", "power2.in")
    printed(c, sh, W(c, "wage bill", t0), "WAGES", 430, 901, 44)
    arrow(c, sh, tb - .1, 690, 520, 690, 780, INK, 0, 14)
    for k in range(3):
        y = 300 + k * 210
        c.item(sh, rect(-250, -74, 500, 148, WHITE, 6, 10) + T("BILL", -140, 20, 54) + rect(-30, -14, 200, 18, INK2, 0, 8, .32) + rect(-30, 18, 130, 18, INK2, 0, 8, .32), 1330, y, 1, tu - .5 + k * .12, "right")
        c.item(sh, p.tick(66), 1690, y, 1, tu + .5 + k * .2, "pop")


# "But it wouldn’t necessarily solve the problem" / "created by an agreement the club signed in June 2026."
def agreement26(c, sh, t0, t1):
    bg(sh, "desk")
    ta, tj = W(c, "agreement", t0), W(c, "signed", t0)
    s_, ys = big_sheet(600, 860, 7, "AGREEMENT", "")
    c.item(sh, s_ + rect(-280, 210, 560, 200, WHITE, 0) + f'<g transform="translate(-170 320)">{crest("manutd", 130, True)}</g>' + f'<line x1="-40" y1="370" x2="240" y2="370" {p.S} stroke-width="5"/>', 640, 540, 1, t0 + .15, "up", rot=-2)
    stroke(c, sh, tj, "M640 870 q30 -90 50 -10 q16 -70 44 -8 q20 -60 44 0 q30 -44 70 -14", .6, NAVY, 8, 600)
    pen(c, sh, tj + .5, "June 2026", 1400, 540, 160, CREAM, sfx="scribble")


# "That month, United refinanced the bonds" / "that date back to the Glazer family’s takeover."
def bonds_map(c, sh, t0, t1):
    g = world_map(c, sh, {"United Kingdom": RED, "United States of America": SOFT_BLUE}, [("florida", "manchester")], box=((-118, 58), (8, 14)), rotate=50, pad=60)
    tg = W(c, "Glazer", t0)
    x, y = g["points"]["manchester"]
    route(c, sh, g, "florida-manchester", tg - .7, 1.0, RED, 10)
    fly(c, sh, g, "florida-manchester", tg - .6, 1.5, bond("BOND", 480, 300), .42, every=5)
    c.item(sh, crest("manutd", 150, True), x, y, 1, None)
    printed(c, sh, W(c, "refinanced", t0), "REFINANCED", 1060, 690, 48)


# "The old bonds were due in 2027." / "The new ones, worth $550 million, aren’t due until 2031."
def due(c, sh, t0, t1):
    bg(sh)
    t7, tn, t5, t31 = W(c, "2027.", t0), W(c, "new ones,", t0), W(c, "$550", t0), W(c, "2031.", t0)
    c.item(sh, bond("OLD BONDS", 560, 380, "#D9D3BF"), 500, 400, 1, t0 + .1, "left")
    printed(c, sh, t7 - .2, "DUE 2027", 500, 725, 48)
    c.item(sh, bond("NEW BONDS", 560, 380), 1400, 400, 1, tn - .1, "right")
    pen(c, sh, t5 - .1, "$550m", 1400, 490, 140, INK, sfx="scribble", surface="cream")
    printed(c, sh, t31 - .2, "DUE 2031", 1400, 725, 48)


# "On the face of it, that buys the club time."
def buys_time(c, sh, t0, t1):
    bg(sh, "wall")
    tt = W(c, "time.", t0)
    a = char(c, sh, 620, 1000, 1.45, CFO, 1, "rest", "smile", t0, t1, 3)
    c.item(sh, p.clock(200), 1330, 570, 1, t0 + .15, "pop")
    a.pose(t0 + .4, "present").look_at(t0 + .3, .8, -.2).feel(tt, "happy")


# "But the deal came with a condition."
def condition(c, sh, t0, t1):
    bg(sh, "desk")
    tc = W(c, "condition.", t0)
    s_, ys = big_sheet(620, 860, 9, "AGREEMENT")
    c.item(sh, s_, 700, 560, 1, None)
    ring(c, sh, tc - .3, 700, 560 + ys[6], 310, 58, RED, 13)
    pen(c, sh, tc, "a condition", 1450, 560 + ys[6] + 20, 130, CREAM, sfx="scribble")


# "When a bank lends a business money, it doesn’t always wait for a missed repayment"
def bank_lends(c, sh, t0, t1):
    bg(sh, "wall")
    tl = W(c, "lends", t0)
    c.item(sh, bank_front(.9), 420, 800, 1, None)
    b = char(c, sh, 880, 1000, 1.4, BANKER, 1, "rest", "smile", t0, t1, 4)
    u = char(c, sh, 1480, 1000, 1.4, CFO, -1, "rest", "smile", t0, t1, 5)
    b.pose(tl - .4, "present")
    hx, hy = hand_xy(880, 1000, 1.4, "present")
    m = c.item(sh, notes_stack(4, 150), hx + 50, hy + 34, 1, tl - .35, "pop")
    slide(c, m, tl + .2, .8, 0, 0, hand_xy(1480, 1000, 1.4, "shakeL", "L")[0] - hx - 80, 0)
    u.pose(tl + .2, "shakeL").nod(tl + 1.2, 1)
    tm = W(c, "missed", t0)
    b.pose(tm - .4, "think").look_at(tm - .3, .8, .1)


# "before asking whether something has gone wrong." / "It can require the business to stay financially healthy" / "while the money is outstanding."
def health(c, sh, t0, t1):
    bg(sh, "wall")
    d = char(c, sh, 470, 1000, 1.45, dict(BANKER), 1, "present", "flat", t0, t1, 6)
    c.item(sh, crest("manutd", 270, True), 1000, 665, 1, None)
    hx, hy = hand_xy(470, 1000, 1.45, "present")
    sh.add(f'<path d="M470 640 Q560 {hy + 210:.0f} {hx + 40:.0f} {hy:.0f} T830 640" fill="none" stroke="{BLACK}" stroke-width="12" stroke-linecap="round"/><circle cx="840" cy="640" r="34" fill="#AEB9BC" {p.S}/>')
    d.look_at(t0 + .1, .9, .2)
    th, tw = W(c, "healthy", t0), W(c, "wrong.", t0)
    pts = "M1230 640 h110 l30 -70 l44 150 l46 -210 l40 170 l26 -40 h250"
    stroke(c, sh, t0 + .3, pts, 1.6, RED, 13, 1300)
    d.nod(th + .2, 1)
    c.item(sh, p.tick(100), 1500, 390, 1, th, "pop")


# "Those conditions are called covenants."
def covenants(c, sh, t0, t1):
    bg(sh)
    tc = W(c, "covenants.", t0)
    s_, ys = big_sheet(360, 460, 5, "")
    c.item(sh, s_, 400, 540, 1, t0 + .05, "left", rot=-4)
    printed(c, sh, tc - .1, "COVENANTS", 1190, 510, 96)
    stroke(c, sh, tc + .55, "M760 660 Q1200 632 1620 656", .4, RED, 13, 1000)


# "United’s key covenant is built around adjusted EBITDA."
def ebitda(c, sh, t0, t1):
    bg(sh)
    te = W(c, "EBITDA.", t0)
    c.item(sh, crest("manutd", 210, True), 400, 500, 1, None)
    arrow(c, sh, t0 + .7, 560, 500, 760, 500, INK, 0, 14)
    printed(c, sh, te - .3, "ADJUSTED EBITDA", 1220, 506, 84)


# "That’s a measure of earnings before interest, tax" / "and certain accounting costs,"
def before(c, sh, t0, t1):
    bg(sh)
    c.item(sh, rect(-280, -300, 560, 300, MONEY, 6, 10) + T("EARNINGS", 0, -130, 74, WHITE), 960, 900, 1, None)
    names = (("INTEREST", "interest,"), ("TAX", "tax"), ("COSTS", "accounting"))
    for k, (n, w) in enumerate(names):
        t = W(c, w, t0)
        i = c.item(sh, rect(-280, -110, 560, 110, ("#E4D8B8", SOFT_BLUE, "#D9B8A8")[k], 6, 10) + T(n, 0, -36, 54), 960, 596 - k * 114, 1, None)
        c.hide(i, t + .75, .3)


# "like the cost of transfer fees spread across players’ contracts."
def spread(c, sh, t0, t1):
    bg(sh)
    ts = W(c, "spread", t0)
    c.item(sh, shirt(RED, f'<g transform="translate(26 -34)">{crest("manutd", 36)}</g>', 1.8), 960, 290, 1, t0 + .05, "pop")
    for k in range(5):
        x = 320 + k * 320
        c.item(sh, rect(-120, -90, 240, 180, WHITE, 6, 12) + T(f"YEAR {k + 1}", 0, -40, 42), x, 700, 1, ts - .2 + k * .1, "pop")
        c.item(sh, notes_stack(2, 130), x, 770, 1, ts + .05 + k * .1, "drop")


# "It isn’t the same as cash flow" / "or the profit you see at the bottom of the accounts."
def not_same(c, sh, t0, t1):
    bg(sh)
    tc, tp = W(c, "cash flow", t0), W(c, "profit", t0)
    c.item(sh, notes_stack(8, 300), 500, 640, 1, min(tc - .4, t0 + .05), "pop")
    c.strike(sh, tc + .3, 500, 540, 420, -22, RED, 20)
    printed(c, sh, tc, "CASH FLOW", 500, 811, 46)
    s_, ys = big_sheet(380, 520, 6, "ACCOUNTS")
    c.item(sh, s_, 1400, 400, 1, tp - .4, "up")
    ring(c, sh, W(c, "bottom", t0), 1400, 400 + ys[-1], 210, 46, RED, 12)
    printed(c, sh, tp, "PROFIT", 1400, 811, 46)


# "But lenders like it because it helps them assess" / "what the underlying business earns."
def lenders_like(c, sh, t0, t1):
    bg(sh, "wall")
    b = char(c, sh, 500, 1000, 1.45, BANKER, 1, "rest", "smile", t0, t1, 7)
    sh.add(rect(860, 780, 860, 40, DARKWOOD, 6, 8) + rect(920, 820, 40, 260, DARKWOOD, 5) + rect(1620, 820, 40, 260, DARKWOOD, 5))
    c.item(sh, stadium_ot(620), 1290, 780, 1, None)
    ta = W(c, "assess", t0)
    b.nod(W(c, "like it", t0), 2).pose(ta - .5, "present").look_at(ta - .4, .9, .1)
    m = c.item(sh, p.magnifier(120), 960, 620, 1, ta - .4, "pop")
    move(c, m, ta + .3, 1.6, 0, 0, 380, -10)


# "Under the new terms, United have to keep that measure at £125 million or more"
def floor125(c, sh, t0, t1):
    bg(sh)
    t1_ = W(c, "£125", t0)
    sh.add(rect(260, 900, 1400, 12, INK, 0, 6))
    c.item(sh, rect(-170, -560, 340, 560, MONEY, 6, 6), 620, 900, 1, t0 + .2, "up")
    stroke(c, sh, t1_ - .3, "M300 560 H1640", .5, RED, 14, 1500)
    pen(c, sh, t1_ - .1, "£125m", 1260, 540, 170, RED, sfx="scribble")
    printed(c, sh, W(c, "keep", t0), "MINIMUM", 1260, 330, 44)


# "over every rolling 12 months, checked every three months."
def checks(c, sh, t0, t1):
    bg(sh)
    tc = W(c, "checked", t0)
    for k in range(12):
        x, y = 330 + (k % 6) * 252, 330 + (k // 6) * 260
        c.item(sh, p.calendar("", "", 190, 180, INK2 if k % 3 < 2 else RED), x, y, 1, t0 + .05 + k * .05, "pop")
        if k % 3 == 2:
            c.item(sh, p.tick(54), x, y + 30, 1, tc + (k // 3) * .16, "pop")
    printed(c, sh, tc + .2, "CHECKED EVERY 3 MONTHS", 960, 841, 44)


# "Before June 2026, the floor was £65 million."
def floor65(c, sh, t0, t1):
    bg(sh)
    t6 = W(c, "£65", t0)
    sh.add(rect(260, 900, 1400, 12, INK, 0, 6) + rect(450, 340, 340, 560, MONEY, 6, 6))
    stroke(c, sh, t6 - .4, "M300 730 H1640", .4, INK, 14, 1500)
    printed(c, sh, t6 - .1, "BEFORE: £65M", 1240, 658, 48)
    stroke(c, sh, t0 - .5, "M300 560 H1640", .3, RED, 14, 1500)
    printed(c, sh, t0 - 3, "NOW: £125M", 1240, 488, 48, "red")


# "The club’s term loan and its £400 million revolving credit facility," / "which lets United borrow as needed up to that limit,"
def credit(c, sh, t0, t1):
    bg(sh, "desk")
    t4, tb = W(c, "£400", t0), W(c, "borrow", t0)
    card = (rect(-350, -210, 720, 440, INK, 0, 34, .16) + rect(-360, -224, 720, 440, NAVY, 6, 34) + rect(-300, -90, 110, 84, MUSTARD, 5, 12) + T("CREDIT", 170, -130, 56, WHITE) + f'<g transform="translate(250 120)">{crest("manutd", 110, True)}</g>'
            + rect(-300, 60, 300, 20, WHITE, 0, 8, .5) + rect(-300, 110, 200, 20, WHITE, 0, 8, .5))
    c.item(sh, card, 640, 500, 1, t0 + .4, "left", rot=-4)
    pen(c, sh, t4 - .1, "£400m", 1440, 440, 150, CREAM, sfx="scribble")
    for k in range(3):
        c.item(sh, notes_stack(4, 170), 1230 + k * 210, 800, 1, tb + k * .22, "pop")
    printed(c, sh, W(c, "as needed", t0), "CREDIT LIMIT", 1420, 540, 44)


# "carry a matching earnings test."
def same_test(c, sh, t0, t1):
    bg(sh)
    tm = W(c, "matching", t0)
    for k, (n, x) in enumerate((("BONDS", 400), ("LOAN", 960), ("CREDIT", 1520))):
        s_, ys = big_sheet(380, 500, 6, n)
        c.item(sh, s_, x, 440, 1, None)
        ring(c, sh, tm - .2 + k * .2, x, 440 + ys[4], 200, 46, RED, 12, .4)
