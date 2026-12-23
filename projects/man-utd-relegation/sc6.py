"""Part 6: the refinancing and its condition. The lender as doctor; the earnings floor as a bar that has been raised."""
from common import *  # noqa: F401,F403
from places import *  # noqa: F401,F403


def sell_pay(c, sh, t0, t1):
    """A transfer market: a player walks out, coins come in, a couple of bills leave the spike."""
    market(sh)
    ts, tb, tp, th = W(c, "sell some", t0), W(c, "bring the wage", t0), W(c, "pay off", t0), W(c, "certainly help.", t0)
    for x, n, col in ((430, "UNITED", RED), (1500, "BUYER", INK2)):
        sh.add(rect(x - 270, 400, 16, 460, DARKWOOD, 4) + rect(x + 254, 400, 16, 460, DARKWOOD, 4) + awning(x, 350, 580, 80, col) + f'<g transform="translate({x} 300)">{sign(n, 280, 68, col, WHITE, 44)}</g>')
    s = char(c, sh, 330, 1050, 1.15, CFO, 1, "rest", "smile", t0, t1, 1)
    b = char(c, sh, 1640, 1050, 1.15, RIVAL, -1, "rest", "smile", t0, t1, 2)
    u = player(c, sh, "united", 600, 1050, 1.1, 1, "rest", "flat", 8, 1, t0, t1, 3)
    u.walk(ts + .1, ts + 1.8, 1370)
    coins_fly(c, sh, ts + 1.4, 1560, 760, 470, 780, 7, .13, .8, 24, -260)
    c.item(sh, notes_stack(6, 150), 520, 1040, 1, ts + 2.4, "pop")
    label(c, sh, tb, "WAGE BILL DOWN", 960, 180, "tag", 48)
    s.pose(ts, "present").pose(tp, "fistup").mouth(th, "grin")
    for k in range(2):
        i = c.item(sh, rect(-60, -80, 120, 160, WHITE, 5, 6) + T("BILL", 0, -20, 40, INK), 860 + k * 170, 620, 1, tb + .2 + k * .15, "pop")
        c.item(sh, p.tick_chip(34), 860 + k * 170 + 44, 690, 1, tp + .2 + k * .4, "pop")


def agreement26(c, sh, t0, t1):
    """But there is one paper money from the market will not settle: the agreement of June 2026, in the lender's safe."""
    bank_hall(sh, "LENDERS")
    ta, tj = W(c, "an agreement", t0), W(c, "June 2026.", t0)
    b = char(c, sh, 330, 1050, 1.3, BANKER, 1, "rest", "smile", t0, t1, 4)
    a = char(c, sh, 1580, 1050, 1.3, CFO, -1, "rest", "flat", t0, t1, 5)
    c.item(sh, sheet(330, 440, "AGREEMENT", 6, WHITE, RED), 955, 690, 1, ta - .1, "pop")
    c.item(sh, calendar("JUNE", "2026", .8), 1290, 420, 1, tj - .1, "pop")
    b.pose(ta, "point"); a.look_at(ta, -.8, .1).feel(ta + .3, "worried").pose(tj, "hips")


def old_bonds(c, sh, t0, t1):
    """The old bonds came with the family's takeover: the family's name card, a yellowed bundle, and a date coming closer."""
    archive(sh)
    tr, tg, to = W(c, "refinanced the bonds", t0), W(c, "Glazer family’s", t0), W(c, "due in 2027.", t0)
    c.item(sh, rect(-215, -150, 430, 300, CREAM, 7, 8) + T("THE GLAZER", 0, -20, 58, INK) + T("FAMILY", 0, 50, 58, INK), 1500, 420, 1, tg - .1, "pop", rot=3)
    c.item(sh, f'<g transform="rotate(-3)">{sheet(330, 420, "OLD BONDS", 6, "#EAD9A8", "#7A4A34")}</g>', 930, 590, 1, tr - .1, "pop")
    f = char(c, sh, 430, 1050, 1.3, CFO, 1, "rest", "flat", t0, t1, 6)
    f.pose(tr, "present").look_at(tg, 1, -.4)
    c.item(sh, calendar("DUE", "2027", .8, BRICK), 930, 880, 1, to - .1, "pop")
    f.feel(to, "worried")


def new_bonds(c, sh, t0, t1):
    """The road of years: the repayment signpost is carried from 2027 to 2031 and everyone breathes out."""
    sh.surface = "sky"
    sh.add(rect(0, 0, 1920, 1080, "#CFE0DC", 0) + f'<path d="M0 640 Q480 560 960 620 T1920 600 L1920 1080 L0 1080 Z" fill="#8FB58A" {p.S} stroke-width="5"/>' + f'<path d="M-20 860 L1940 860 L1940 1010 L-20 1010 Z" fill="#6E767A" {p.S} stroke-width="5"/>' + "".join(rect(40 + k * 150, 928, 86, 12, WHITE, 0) for k in range(13)))
    tn, t5, t3, tb = W(c, "The new ones,", t0), W(c, "$550 million,", t0), W(c, "until 2031.", t0), W(c, "buys the club time.", t0)
    for k, y in enumerate(range(2027, 2032)):
        x = 330 + k * 330
        sh.add(rect(x - 6, 760, 12, 100, DARKWOOD, 4) + f'<g transform="translate({x} 740)">{sign(str(y), 160, 66, WHITE, INK, 44)}</g>')
    fl = c.item(sh, rect(-7, -250, 14, 250, DARKWOOD, 4) + f'<path d="M7 -250 L190 -250 L160 -205 L190 -160 L7 -160 Z" fill="{RED}" {p.S}/>' + T("REPAY", 84, -190, 44, WHITE), 330, 700, 1, None)
    c.tween(fl, t3 - .9, 1.1, "translate(0 0)", "translate(1320 0)", "power2.inOut")
    c.mark(t3 - .5)
    label(c, sh, t5 - .1, "$550 MILLION", 960, 210, "pill", 84, sfx="cash")
    a = char(c, sh, 560, 1060, 1.0, CFO, 1, "rest", "flat", t0, t1, 7)
    a.walk(t3 - .7, t3 + .8, 1485)
    a.pose(tb, "relaxed").feel(tb, "happy")


def condition(c, sh, t0, t1):
    """The banker hands over the money with a string still tied to it."""
    bank_hall(sh, "LENDERS")
    tc = W(c, "a condition.", t0)
    b = char(c, sh, 470, 1050, 1.35, BANKER, 1, "present", "smile", t0, t1, 8)
    a = char(c, sh, 1450, 1050, 1.35, CFO, -1, "rest", "smile", t0, t1, 9)
    c.item(sh, sack("$", 1.25), 1080, 1010, 1, None)
    c.item(sh, f'<path d="M0 0 Q150 170 330 130" fill="none" stroke="{BRICK}" stroke-width="9"/>' + f'<g transform="translate(180 124) rotate(6)">{chip("CONDITION", BRICK, 42)}</g>', 700, 720, 1, tc - .1, "pop", sfx="ding")
    b.feel(tc, "smug"); a.look_at(tc, -.9, .4).feel(tc + .2, "worried")


def doctor(c, sh, t0, t1):
    """The lender as a doctor: not waiting for a missed repayment, but listening to the patient's heart the whole time."""
    base(sh, "#D5E2DE", "#8FA9A4", 820)
    tm, tw, th, tc = W(c, "missed repayment", t0), W(c, "gone wrong.", t0), W(c, "stay financially healthy", t0), W(c, "called covenants.", t0)
    tk = W(c, "When a bank lends", t0)
    sh.add(rect(140, 120, 300, 380, WHITE, 6, 8) + "".join(T(l, 290, 210 + k * 70, sz, INK) for k, (l, sz) in enumerate((("£", 80), ("% $", 56), ("£ $ €", 40), ("¥ % £ $", 28)))))
    sh.add(rect(1080, 760, 600, 60, WHITE, 6, 20) + rect(1110, 820, 26, 230, GREY, 5) + rect(1630, 820, 26, 230, GREY, 5))
    d = char(c, sh, 740, 1050, 1.35, DOCTOR, 1, "rest", "flat", t0, t1, 10)
    a = char(c, sh, 1150, 1060, 1.25, CHIEF, -1, "rest", "smile", t0, t1, 11)
    c.item(sh, sign("DR LENDER", 280, 60, INK2, WHITE, 38), 740, 410, 1, tk, "pop")
    hx, hy = hand_xy(740, 1050, 1.35, "present")
    d.pose(tm, "present")
    c.item(sh, f'<path d="M{700 - hx:.0f} {640 - hy:.0f} Q{720 - hx:.0f} {840 - hy:.0f} 0 0 L{1088 - hx:.0f} 4" fill="none" stroke="{BLACK}" stroke-width="11" stroke-linecap="round"/><circle cx="{1098 - hx:.0f}" cy="4" r="25" fill="#9AA3A8" {p.S}/>', hx, hy, 1, tm + .2, "fade")
    mon = rect(-230, -120, 460, 240, BLACK, 7, 12) + rect(-212, -102, 424, 204, "#12343A", 0, 4)
    c.item(sh, mon, 1380, 270, 1, None)
    ok = c.item(sh, f'<path d="M-200 10 L-120 10 L-96 -50 L-66 60 L-40 10 L40 10 L64 -50 L94 60 L120 10 L200 10" fill="none" stroke="#7FD08A" stroke-width="9" stroke-linejoin="round"/>', 1380, 270, 1, tk + .5, "fade")
    a.look_at(tw, -.8, .4).feel(tw, "worried")
    label(c, sh, th - .1, "STAY HEALTHY", 1450, 450, "tag", 44)
    d.nod(th).nod(tc)
    a.pose(th + .3, "relaxed").feel(th + .4, "calm")
    label(c, sh, tc - .1, "COVENANTS", 790, 220, "pill", 74, sfx="ding")


def ebitda(c, sh, t0, t1):
    """A machine on the clerk's bench: earnings go in; interest, tax and accounting costs are lifted off the top."""
    workshop(sh)
    tb, ti, tt, ta, tc = W(c, "adjusted EBITDA.", t0), W(c, "before interest,", t0), W(c, "tax and", t0), W(c, "certain accounting", t0), W(c, "transfer fees spread", t0)
    sh.add(rect(690, 940, 760, 40, DARKWOOD, 6, 6) + rect(720, 980, 20, 100, DARKWOOD, 4) + rect(1400, 980, 20, 100, DARKWOOD, 4))
    sh.add(rect(800, 720, 540, 220, MONEY, 6, 10) + T("EARNINGS", 1070, 854, 76, WHITE))
    for k, (n, t, col, y) in enumerate((("ACCOUNTING COSTS", ta, GREY, 680), ("TAX", tt, "#8FB0B8", 600), ("INTEREST", ti, "#C9A46A", 520))):
        i = c.item(sh, rect(-270, -38, 540, 76, col, 6, 10) + T(n, 0, 16, 44, INK), 1070, y, 1, None)
        c.tween(i, t - .1, .8, "translate(0 0)", f"translate({500} {(-250, -260, -270)[k]})", "power2.inOut")
        c.mark(t)
    f = char(c, sh, 400, 1050, 1.3, BANKER2, 1, "rest", "flat", t0, t1, 12)
    c.item(sh, sign("ADJUSTED EBITDA", 620, 100, INK, WHITE, 66), 700, 330, 1, tb - .1, "pop", sfx="ding")
    c.item(sh, chip("transfer fees, spread over contracts", BRICK, 32), 1510, 510, 1, tc, "pop")
    f.pose(tb, "present").pose(ti - .1, "point").look_at(ti, .8, -.4).look_at(tc, .8, .2)


def not_cash(c, sh, t0, t1):
    """It is not the till and not the bottom line. The lender likes it because it shows the engine."""
    base(sh, "#D9CFB4", "#8A6A4E", 820)
    tc, tp, tl, th = W(c, "cash flow", t0), W(c, "the profit you see", t0), W(c, "But lenders like", t0), W(c, "underlying business", t0)
    c.item(sh, rect(-130, -190, 260, 190, INK2, 6, 10) + rect(-100, -170, 200, 60, "#CFE0DC", 5, 6) + "".join(rect(-90 + (k % 4) * 48, -90 + (k // 4) * 40, 36, 28, WHITE, 3, 4) for k in range(8)) + T("£", 0, -124, 44, INK), 530, 640, 1, tc - .4, "pop")
    c.item(sh, sign("CASH FLOW", 270, 60, INK, WHITE, 38), 530, 700, 1, tc - .2, "pop")
    c.item(sh, p.reject_chip(36), 660, 460, 1, tc + .3, "pop")
    c.item(sh, sheet(230, 300, "ACCOUNTS", 4, WHITE) + rect(-90, 74, 180, 50, "#F0D98A", 4, 4) + T("PROFIT", 0, 110, 36, INK), 880, 500, 1, tp - .3, "pop")
    c.item(sh, p.reject_chip(36), 990, 640, 1, tp + .5, "pop")
    eng = rect(-230, -160, 460, 190, "#9AA3A8", 7, 14) + "".join(rect(-190 + k * 100, -230, 74, 80, "#7D8A90", 6, 8) for k in range(4)) + T("THE BUSINESS", 0, -50, 50, INK) + f'<circle cx="-250" cy="-60" r="58" fill="{INK2}" {p.S}/><circle cx="-250" cy="-60" r="20" fill="{BRASS}" {p.S} stroke-width="4"/>'
    c.item(sh, eng, 1540, 720, 1, tl - .1, "up")
    b = char(c, sh, 1140, 1060, 1.15, BANKER, 1, "rest", "flat", t0, t1, 13)
    b.look_at(tc - .2, -.9, -.4).pose(tl + .3, "present").feel(tl + .4, "pleased").look_at(tl + .2, .8, 0)
    h = char(c, sh, 210, 1060, 1.15, HOST, 1, "rest", "flat", t0, t1, 14)
    h.shake_head(tc + .4).pose(tp, "shrug")
    label(c, sh, th, "WHAT IT EARNS", 1540, 400, "tag", 48)


def bar_raised(c, sh, t0, t1):
    """The high-jump: the bar stood at £65m until June 2026; now the officials lift it to £125m, and check it every quarter."""
    pitch(sh, False, "", INK, .9, None, False, False, 11)
    sh.add(f'<g transform="translate(960 96)">{sign("THE EARNINGS TEST", 520, 76, INK, WHITE, 48)}</g>')
    t1_, tr, tq, t6 = W(c, "£125 million", t0), W(c, "every rolling 12", t0), W(c, "checked every", t0), W(c, "Before June 2026,", t0)
    t65 = W(c, "£65 million.", t0)
    X0, X1, G = 720, 1240, 1000
    H = lambda v: v * 4.2
    sh.add(rect(X0 - 14, G - 640, 28, 640, WHITE, 6, 4) + rect(X1 - 14, G - 640, 28, 640, WHITE, 6, 4) + rect(X0 - 60, G, 120, 22, INK, 5) + rect(X1 - 60, G, 120, 22, INK, 5))
    c.item(sh, rect(X0 - 40, -11, X1 - X0 + 80, 22, RED, 5, 8) + "".join(rect(X0 + 30 + k * 100, -11, 50, 22, WHITE, 0) for k in range(5)), 0, G - H(125), 1, t1_ - .5, "fade")
    label(c, sh, t1_ - .1, "£125 MILLION", 980, G - H(125) - 66, "pill", 66, sfx="thud")
    c.item(sh, f'<line x1="{X0}" y1="0" x2="{X1}" y2="0" stroke="{INK}" stroke-width="12" stroke-dasharray="22 14"/>', 0, G - H(65), 1, t6, "fade")
    label(c, sh, t65 - .1, "WAS £65 MILLION", 980, G - H(65) + 58, "card", 48)
    c.item(sh, calendar("ROLLING", "12 MONTHS", .95, INK2), 1590, 270, 1, tr - .1, "pop")
    c.item(sh, chip("checked every 3 months", BRICK, 34), 1590, 440, 1, tq, "pop")
    u = player(c, sh, "united", 360, 1040, 1.2, 1, "rest", "flat", 7, 1, t0, t1, 15)
    o = char(c, sh, 1590, 1050, 1.15, BANKER, -1, "rest", "flat", t0, t1, 16)
    u.look_at(t1_, .7, -.5).feel(t1_ + .3, "worried").pose(t6, "hips").look_at(t65, .7, .2)
    o.pose(t1_, "pointL").pose(tq, "cross")


def credit_line(c, sh, t0, t1):
    """The borrowing tap: a tank of up to £400m the club can draw on, with the same test wired to its handle."""
    workshop(sh)
    tl, tr, tb, tm = W(c, "term loan", t0), W(c, "£400 million", t0), W(c, "borrow as needed", t0), W(c, "a matching", t0)
    sh.add(rect(1010, 190, 560, 330, "#9AA3A8", 8, 20) + rect(1040, 220, 500, 270, "#B8C8CC", 5, 14))
    c.item(sh, T("CREDIT FACILITY", 0, -20, 50, INK) + T("UP TO £400M", 0, 54, 64, BRICK), 1290, 345, 1, tr - .1, "pop", sfx="ding")
    sh.add(rect(1080, 520, 56, 130, "#9AA3A8", 6) + rect(1000, 640, 136, 46, "#9AA3A8", 6, 10) + rect(1000, 680, 40, 40, "#7D8A90", 5))
    sh.add(rect(900, 900, 240, 150, "#8B9A9E", 6, 8) + T("CLUB", 1020, 995, 48, WHITE))
    coins_fly(c, sh, tb - .1, 1020, 730, 1020, 890, 7, .22, .5, 20, 0)
    c.item(sh, f'<circle r="44" fill="{BRICK}" {p.S}/><path d="M0 -44 L0 44 M-44 0 L44 0" {p.S} stroke-width="7"/>', 1108, 585, 1, None)
    c.item(sh, sheet(190, 250, "TERM LOAN", 4, WHITE, RED), 700, 420, 1, tl - .1, "pop")
    label(c, sh, tm - .1, "THE SAME EARNINGS TEST", 960, 120, "red", 48)
    f = char(c, sh, 420, 1050, 1.3, CFO, 1, "rest", "flat", t0, t1, 17)
    b = char(c, sh, 1690, 1050, 1.25, BANKER2, -1, "rest", "flat", t0, t1, 18)
    f.pose(tl, "present").pose(tb, "point").feel(tm, "worried").pose(tm + .2, "think")
    b.pose(tr, "pointL").look_at(tr, -.6, -.7).pose(tm, "cross").feel(tm, "smug")
