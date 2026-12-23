"""Part 7: the jump. £216m clears it; near zero does not come close. Sales pay bills but cannot lift the bar's number."""
from common import *  # noqa: F401,F403
from places import *  # noqa: F401,F403

X0, X1, G = 720, 1240, 1000


def bar(c, sh):
    pitch(sh, False, "", INK, .9, None, False, False, 11)
    sh.add(f'<g transform="translate(1380 96)">{sign("THE EARNINGS TEST", 520, 76, INK, WHITE, 48)}</g>')
    H = 125 * 3.0
    sh.add(rect(X0 - 14, G - 560, 28, 560, WHITE, 6, 4) + rect(X1 - 14, G - 560, 28, 560, WHITE, 6, 4) + rect(X0 - 60, G, 120, 22, INK, 5) + rect(X1 - 60, G, 120, 22, INK, 5)
           + rect(X0 - 40, G - H - 11, X1 - X0 + 80, 22, RED, 5, 8) + "".join(rect(X0 + 30 + k * 100, G - H - 11, 50, 22, WHITE, 0) for k in range(5)))
    sh.add(f'<g transform="translate({X1 + 170} {G - H:.0f})">{sign("£125M", 170, 58, RED, WHITE, 40)}</g>')
    return H


def clears(c, sh, t0, t1):
    """In the year to June 2026 United sail over: £216.4 million."""
    H = bar(c, sh)
    ts, t2 = W(c, "that seemed manageable.", t0), W(c, "£216.4 million.", t0)
    u = player(c, sh, "united", 330, 1030, .82, 1, "rest", "smile", 7, 1, t0, t1, 1)
    b = char(c, sh, 1640, 1050, 1.2, BANKER, -1, "rest", "flat", t0, t1, 2)
    u.pose(ts - .2, "fistup").mouth(ts, "grin")
    u.pose(t2 - .3, "celebrate")
    u.move(t2 - .2, .8, 980, 604, ease="power2.out")
    c.mark(t2)
    label(c, sh, t2 + .1, "£216.4 MILLION", 430, 190, "pill", 80, sfx="cash")
    c.item(sh, chip("adjusted EBITDA, year to June 2026", INK, 32), 430, 296, 1, W(c, "United reported", t0), "pop")
    b.look_at(t2, -.8, -.8).nod(t2 + .5).feel(t2 + .2, "pleased")


def near_zero(c, sh, t0, t1):
    """In the relegation scenario they do not jump lower. They stay on the grass."""
    H = bar(c, sh)
    tn, tz, tg = W(c, "doesn’t fall to", t0), W(c, "around zero.", t0), W(c, "the gap.", t0)
    u = player(c, sh, "united", 960, 1040, 1.05 * .72, 0, "rest", "flat", 7, 1, t0, t1, 3)
    b = char(c, sh, 1640, 1050, 1.2, BANKER, -1, "rest", "flat", t0, t1, 4)
    label(c, sh, tz - .1, "≈ ZERO", 420, 940, "red", 80, sfx="thud")
    u.look_at(tn, 0, -1).feel(tz, "sad").pose(tz, "shrug")
    b.look_at(tz, -.8, .4).feel(tz + .2, "worried").pose(W(c, "can differ", t0) - .2, "shrug")
    c.item(sh, f'<path d="M0 -8 L0 {-H + 40:.0f} M-22 -34 L0 -8 L22 -34 M-22 {-H + 66:.0f} L0 {-H + 40:.0f} L22 {-H + 66:.0f}" fill="none" stroke="{BRICK}" stroke-width="13" stroke-linecap="round" stroke-linejoin="round"/>', 1130, G, 1, tg - .5, "fade")
    label(c, sh, tg - .3, "THE GAP", 960, 230, "tag", 64)
    c.item(sh, chip("a scenario, not a formal test", INK2, 36), 960, 330, 1, W(c, "That isn’t a formal", t0) + .3, "pop")


def sell150(c, sh, t0, t1):
    """The obvious idea: line the squad up, price tags on, and the clerk fills a sack with £150 million."""
    dressing_room(sh)
    ts, tw = W(c, "sell £150 million", t0), W(c, "sort the whole", t0)
    for k, x in enumerate((250, 500, 750)):
        u = player(c, sh, "united", x, 1050, 1.15, 1, "rest", "flat", (8, 11, 4)[k], k, t0, t1, 5 + k)
        c.item(sh, f'<path d="M-74 -32 L44 -32 L80 0 L44 32 L-74 32 Z" fill="{MUSTARD}" {p.S}/><circle cx="54" cy="0" r="7" fill="{WHITE}" {p.S} stroke-width="3"/>' + T("SALE", -14, 12, 34, INK), x, 868, 1, ts - .3 + k * .2, "pop")
        u.look_at(ts + k * .2, 0, .8).feel(ts + k * .2, "shocked")
    h = char(c, sh, 1560, 1050, 1.3, CFO, -1, "rest", "smile", t0, t1, 8)
    c.item(sh, sack("£150M", 1.45), 1180, 1040, 1, ts + .3, "drop", sfx="cash")
    h.pose(ts, "pointL").pose(tw, "celebrate").mouth(tw, "grin")


def bills_paid(c, sh, t0, t1):
    """It does pay bills: the sack empties across the counter and the stamps come down."""
    office(sh, planner=False)
    tb = W(c, "pay their bills.", t0)
    f = char(c, sh, 700, 1050, 1.3, CFO, 1, "rest", "smile", t0, t1, 9)
    k_ = char(c, sh, 1330, 1050, 1.3, CLERK, -1, "rest", "smile", t0, t1, 10)
    sh.add(desk(1010, 830, 1000))
    for k in range(3):
        c.item(sh, rect(-70, -120, 140, 120, WHITE, 5, 6) + T("BILL", 0, -60, 42, INK), 860 + k * 150, 830, 1, None)
        c.item(sh, p.tick_chip(34), 910 + k * 150, 712, 1, tb - .2 + k * .2, "pop")
    f.pose(tb - .2, "fistup").mouth(tb, "grin"); k_.nod(tb)


def excluded(c, sh, t0, t1):
    """At the lender's gate the profit from player sales is turned away: wrong ticket for this calculation."""
    bank_hall(sh, "LENDERS")
    tp, tx = W(c, "profits from selling", t0), W(c, "are excluded", t0)
    sh.add(rect(980, 560, 26, 490, BRASS, 6, 6) + f'<circle cx="993" cy="548" r="22" fill="{BRASS}" {p.S}/>')
    ar = c.item(sh, rect(0, -13, 560, 26, WHITE, 5, 10) + "".join(rect(40 + k * 110, -13, 54, 26, RED, 0) for k in range(5)), 1000, 760, 1, None)
    s = c.item(sh, sack("£", 1.3) + f'<g transform="translate(0 -250)">{chip("PLAYER SALE PROFIT", INK, 38)}</g>', 640, 1040, 1, tp - .2, "left")
    c.item(sh, sign("EARNINGS CALCULATION", 480, 66, INK, WHITE, 38), 1440, 420, 1, tp, "pop")
    b = char(c, sh, 1500, 1050, 1.35, BANKER, -1, "rest", "flat", t0, t1, 11)
    b.pose(tx, "pointL").shake_head(tx + .2)
    c.item(sh, p.reject_chip(46), 840, 640, 1, tx + .1, "pop", sfx="ding")
    f = char(c, sh, 260, 1050, 1.25, CFO, 1, "rest", "smile", t0, t1, 12)
    f.feel(tx + .3, "shocked").pose(tx + .4, "shrug")


def cant_fill(c, sh, t0, t1):
    """Cash fills one hole in the pitch. The other hole, the earnings hole, stays open."""
    pitch(sh, False, "OLD TRAFFORD", RED, .9, None, True, False, 12)
    ts, tw, tg, th = W(c, "Sales would bring", t0), W(c, "lower future wages,", t0), W(c, "The profit from", t0), W(c, "fill the hole.", t0)
    for x, n, col in ((560, "CASH", MONEY), (1360, "EARNINGS", BRICK)):
        sh.add(f'<ellipse cx="{x}" cy="960" rx="270" ry="66" fill="#3B2F26" {p.S}/>')
        c.item(sh, sign(n, 270, 66, col, WHITE, 42, 0), x, 815, 1, (t0 + .3 if x == 560 else tg - .1), "pop")
    c.item(sh, f'<ellipse cx="0" cy="0" rx="246" ry="54" fill="{MONEY}"/>' + "".join(f'<g transform="translate({dx} {dy}) scale(.8)">{notes_stack(2, 130)}</g>' for dx, dy in ((-150, 14), (0, 26), (150, 14))), 560, 962, 1, ts + .5, "pop")
    f = char(c, sh, 960, 1050, 1.2, CFO, 0, "rest", "smile", t0, t1, 13)
    f.pose(ts, "pointL").look_at(ts, -.8, .5).feel(ts + .6, "pleased")
    label(c, sh, tw, "LOWER FUTURE WAGES", 440, 710, "tag", 40)
    f.pose(tg, "point").look_at(tg, .8, .5).pose(th - .1, "shrug").feel(th, "worried")
    c.item(sh, p.reject_chip(40), 1530, 760, 1, th, "pop")


def two_problems(c, sh, t0, t1):
    """Two doors in the corridor: football's bills, and the lenders. One key does not open both."""
    corridor(sh, "#CBD3CF", "#6B5A48")
    ts, tl, td = W(c, "selling footballers", t0), W(c, "satisfying your lenders", t0), W(c, "two very different", t0)
    sh.add(door(520, 830, 280, 480, RED, "BILLS", RED) + door(1400, 830, 280, 480, INK, "LENDERS", INK))
    f = char(c, sh, 960, 1050, 1.3, CFO, 0, "rest", "flat", t0, t1, 14)
    f.pose(ts, "pointL").look_at(ts, -.8, 0).pose(tl, "point").look_at(tl, .8, 0).pose(td, "shrug").feel(td, "worried")
    c.item(sh, p.tick_chip(48), 700, 380, 1, ts + .4, "pop")
    c.item(sh, p.question(120, BRICK), 1620, 430, 1, tl + .5, "pop")


def refuse(c, sh, t0, t1):
    """If they fall short: the tap is shut, and the lender slides a harder paper across the counter."""
    bank_hall(sh, "LENDERS")
    tr, tw, tt, to = W(c, "refuse to extend", t0), W(c, "negotiate a waiver,", t0), W(c, "worse terms,", t0), W(c, "lean harder", t0)
    b = char(c, sh, 440, 1050, 1.35, BANKER, 1, "rest", "flat", t0, t1, 15)
    f = char(c, sh, 1330, 1050, 1.35, CFO, -1, "rest", "flat", t0, t1, 16)
    i = c.item(sh, rect(-190, -70, 380, 140, INK, 6, 10) + T("NO MORE", 0, -8, 52, WHITE) + T("CREDIT", 0, 46, 52, WHITE), 890, 660, 1, tr - .1, "pop", sfx="thud")
    b.pose(tr, "cross").feel(tr, "smug").shake_head(tr + .2); f.feel(tr, "shocked").pose(tr + .3, "facepalm")
    c.hide(i, tw - .2)
    c.item(sh, sheet(290, 380, "WAIVER", 5, WHITE), 890, 680, 1, tw - .1, "pop")
    b.pose(tw, "present"); f.pose(tw, "think").feel(tw, "worried")
    c.item(sh, chip("WORSE TERMS", BRICK, 40), 890, 800, 1, tt, "pop")
    o = char(c, sh, 2100, 1050, 1.25, dict(hair="slick", hair_color="#8A7A66", **C.executive("camel", tie=RED, pocket=WHITE)), -1, "rest", "flat", t0, t1, 17)
    o.walk(to - .4, to + .9, 1660)
    c.item(sh, sign("OWNERS", 230, 58, RED, WHITE, 38), 1640, 430, 1, to + .3, "pop")
    f.look_at(to + .4, .9, 0)


def drawn(c, sh, t0, t1):
    """The £400m tank with a gauge: £200m drawn at the end of September, £240m by 16 November."""
    workshop(sh)
    ts, t2, tn, t4, tm = W(c, "end of September", t0), W(c, "£200 million", t0), W(c, "by 16 November,", t0), W(c, "£240 million.", t0), W(c, "that credit matters.", t0)
    X, B, HH = 880, 960, 640
    sh.add(rect(X - 210, B - HH, 420, HH, "#DDE8E6", 0))
    level(c, sh, X, B, 420, 0, HH * .5, t2 - .6, .9, "#D98E5F")
    lv = HH * .5
    lv2 = c.item(sh, rect(-210, -HH * .1, 420, HH * .1, BRICK, 0), X, B - HH * .5, 1, t4 - .4, "fade")
    sh.add(rect(X - 210, B - HH, 420, HH, "none", 8, 16) + "".join(f'<line x1="{X - 210}" y1="{B - HH * k / 4:.0f}" x2="{X - 170}" y2="{B - HH * k / 4:.0f}" {p.S} stroke-width="6"/>' for k in range(1, 4)) + f'<g transform="translate({X} {B - HH - 50})">{sign("LIMIT: £400M", 330, 62, INK, WHITE, 40)}</g>' + rect(X - 250, B, 500, 30, DARKWOOD, 5, 6))
    label(c, sh, t2 - .1, "£200M", X, B - HH * .25, "card", 72, sfx="ding")
    label(c, sh, t4 - .1, "£240M", X, B - HH * .55 - 80, "red", 72, sfx="ding")
    c.item(sh, calendar("SEPTEMBER", "END", .85), 1350, 780, 1, ts - .1, "pop")
    c.item(sh, calendar("NOVEMBER", "16", .85), 1350, 480, 1, tn - .1, "pop")
    c.item(sh, chip("interim statements", INK, 30), 1350, 628, 1, W(c, "interim financial", t0), "pop")
    f = char(c, sh, 380, 1050, 1.3, CFO, 1, "rest", "flat", t0, t1, 18)
    b = char(c, sh, 1680, 1050, 1.25, BANKER2, -1, "rest", "flat", t0, t1, 19)
    f.pose(tm, "present").look_at(t2, .8, .1).feel(t4, "worried").pose(t4 + .1, "facepalm")
    b.look_at(t2, -.8, .1).pose(t4, "think")


def cta(c, sh, t0, t1):
    """The host in the counting room asks for the like and the subscribe."""
    counting_room(sh)
    tl, ts = W(c, "like this video", t0), W(c, "subscribe to", t0)
    for k in range(5):
        sh.add(f'<g transform="translate({250 + k * 130} 860)">{notes_stack(4 + (k * 3) % 5, 116)}</g>')
    h = char(c, sh, 960, 1060, 1.4, HOST, 0, "rest", "smile", t0, t1, 20)
    h.pose(t0 + .4, "present")
    c.item(sh, rect(-220, -62, 440, 124, INK, 7, 62) + f'<path d="M-150 -4 L-128 -4 L-108 -44 Q-90 -44 -92 -22 L-94 -8 L-62 -8 Q-50 -4 -54 8 L-62 38 Q-66 46 -76 46 L-126 46 L-150 40 Z" fill="{WHITE}"/>' + T("LIKE", 60, 20, 60, WHITE), 1480, 420, 1, tl - .1, "pop", sfx="pop")
    c.item(sh, rect(-250, -62, 500, 124, RED, 7, 62) + T("SUBSCRIBE", 0, 20, 62, WHITE), 1480, 590, 1, ts - .1, "pop", sfx="ding")
    h.pose(tl, "point").mouth(ts, "grin").pose(ts + .6, "wave")
