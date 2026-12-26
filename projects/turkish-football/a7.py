"""Part 7: the prize everybody is chasing, and the rules that cannot hold them back."""
from bench import *


# "To be fair, there is a rational reason for some of this ambition."
def rational(c, sh, t0, t1):
    bg(sh, "wall")
    tr = W(c, "rational", t0)
    c.item(sh, badge("ucl", 210), 960, 220, 1, tr - .2, "drop")
    for k, lk in enumerate(PRES):
        ch = char(c, sh, 420 + k * 360, 1000, 1.25, lk, (1, 1, -1, -1)[k], "rest", "flat", t0, t1, k)
        ch.look_at(tr + .1 + k * .08, (.7, .4, -.4, -.7)[k], -1).feel(tr + .3 + k * .1, "pleased")


# "The Champions League pays in euros,"
def pays_euros(c, sh, t0, t1):
    bg(sh)
    c.item(sh, badge("ucl", 220), 960, 230, 1, None)
    c.item(sh, stad(720), 960, 960, 1, None)
    coins_fly(c, sh, t0 + .3, 960, 390, 960, 720, 9, .16, .5, 40, 0)
    coins_fly(c, sh, t0 + .4, 820, 390, 800, 720, 8, .18, .5, 40, 0)
    coins_fly(c, sh, t0 + .5, 1100, 390, 1120, 720, 8, .18, .5, 40, 0)


# "and it puts a club in front of a global audience."
def audience(c, sh, t0, t1):
    dst = ("new_york", "sao", "lagos", "london", "mumbai", "tokyo", "singapore")
    g = world_map(c, sh, None, [("istanbul", d) for d in dst])
    x, y = g["points"]["istanbul"]
    for k, d in enumerate(dst):
        route(c, sh, g, f"istanbul-{d}", t0 + .1 + k * .08, 1.0, BRICK, 7)
        q = g["points"][d]
        c.item(sh, tv(120, 72, pitch_tv(120, 72), stand=False), q[0], q[1], 1, t0 + 1.0 + k * .1, "pop")
    c.item(sh, crest("galatasaray", 100, True), x, y, 1, None)


# "Galatasaray earned €273.6 million in the twenty twenty-four to twenty-five season,"
def earned(c, sh, t0, t1):
    bg(sh)
    te, ts = W(c, "€273.6", t0), W(c, "twenty twenty-four", t0)
    c.item(sh, crest("galatasaray", 300, True), 500, 520, 1, t0 + .02, "pop")
    pen(c, sh, te - .05, "€273.6 million", 1250, 540, 155, INK, sfx="scribble")
    printed(c, sh, ts, "2024–25 SEASON", 1250, 710, 48, "tag")


# "enough to rank 21st in the world in Deloitte’s Football Money League."
def money_league(c, sh, t0, t1):
    bg(sh, "desk")
    tr, td = W(c, "21st", t0), W(c, "Deloitte’s", t0)
    s_ = rect(-460, -470, 920, 940, WHITE, 6, 6)
    for k, n in enumerate((19, 20, 21, 22, 23)):
        y = -190 + k * 125
        s_ += T(str(n), -370, y + 22, 58, INK2) + (rect(-280, y - 12, 420 - k * 14, 24, INK2, 0, 12, .3) if n != 21 else "")
    c.item(sh, s_, 960, 540, 1, None)
    c.item(sh, f'<g>{logo("deloitte", 0, 0, 60)}</g>', 960, 170, 1, td - .1, "pop")
    c.item(sh, rect(-425, -56, 850, 112, MUSTARD, 5, 12) + T("21", -335, 22, 62) + f'<g transform="translate(-210 0)">{logo("galatasaray", 0, 0, 90)}</g>' + T("GALATASARAY", 70, 17, 48), 960, 600, 1, tr - .1, "left")


# "The following season, it won a fourth league title in a row,"
def four_titles(c, sh, t0, t1):
    bg(sh, "wall")
    tf = W(c, "fourth", t0)
    sh.add(rect(280, 760, 1360, 40, DARKWOOD, 6, 6))
    for k in range(4):
        c.item(sh, Y.trophy("big"), 460 + k * 333, 760, 1.05, None if k < 3 else tf - .1, "drop")
    c.item(sh, crest("galatasaray", 170, True), 960, 250, 1, t0 + .15, "pop")


# "reached the Champions League round of 16, and was the only one of the big four to make a profit."
def only_profit(c, sh, t0, t1):
    bg(sh)
    tr, to = W(c, "round of", t0), W(c, "only", t0)
    c.item(sh, badge("ucl", 130), 760, 190, 1, t0 + .02, "pop")
    printed(c, sh, tr - .1, "ROUND OF 16", 1110, 190, 50, "tag")
    ids = club_row(c, sh, 520, 200)
    for i in ids[1:]:
        c.tw(f'tl.to("#{i}",{{opacity:0.28,duration:.4}},{to:.3f});')
    c.item(sh, up(MONEY, 1.5), 330, 800, 1, W(c, "profit.", t0) - .3, "pop")
    printed(c, sh, W(c, "profit.", t0) - .1, "PROFIT", 520, 800, 52, "plain")


# "But several clubs can raise their spending to chase the same few Champions League places." / "Not all of them can get there."
def chairs(c, sh, t0, t1):
    bg(sh, "wall")
    tc, tn = W(c, "chase", t0), W(c, "Not", t0)
    seat = lambda: rect(-90, -330, 180, 190, SOFT_BLUE, 6, 14) + logo("ucl", 0, -236, 110) + rect(-100, -150, 200, 36, DARKWOOD, 6, 6) + "".join(rect(x, -114, 18, 114, DARKWOOD, 4) for x in (-88, 70))
    for x in (1130, 1470):
        c.item(sh, seat(), x, 1000, 1.25, t0 + .1, "pop")
    for k, lk in enumerate(PRES):
        ch = char(c, sh, -100 - k * 190 + 420, 1000, 1.2, lk, 1, "rest", "flat", t0, t1, k)
        dest = (1470, 1130, 760, 450)[k]
        ch.walk(tc - .5 + k * .1, tn - .1 + k * .12, dest)
        if k < 2:
            ch.pose(tn + .25, "celebrate").feel(tn + .25, "happy")
        else:
            ch.feel(tn + .35, "sad").pose(tn + .35, "shrug")


# "There are rules, too." 
def rules(c, sh, t0, t1):
    bg(sh, "desk")
    c.item(sh, book("RULES", 520, 660, INK2, f'<g transform="translate(14 -80)"><circle r="130" fill="{WHITE}"/>{logo("tff", 0, 0, 200)}</g>'), 960, 540, 1, t0 + .02, "drop", rot=-3)


# "The Turkish federation sets spending limits for clubs."
def limits(c, sh, t0, t1):
    bg(sh)
    ts = W(c, "spending", t0)
    c.item(sh, crest("tff", 170), 960, 180, 1, None)
    sh.add(rect(280, 900, 1360, 14, INK, 0, 7))
    for k, (n, h) in enumerate(zip(CLUBS, (15, 13, 10, 9))):
        c.item(sh, bundle(h, 210), 450 + k * 340, 900, 1, t0 + .2 + k * .14, "up")
        c.item(sh, crest(n, 74, True), 450 + k * 340, 985, 1, None)
    stroke(c, sh, ts - .2, "M280 430 H1640", .6, RED, 12, 1500)
    printed(c, sh, ts, "SPENDING LIMIT", 960, 340, 50, "red")


# "In June 2026, UEFA fined Fenerbahçe €7 million" / "after its squad costs reached 84% ... well above the 70% limit."
def uefa_fine(c, sh, t0, t1):
    bg(sh)
    tf, t7 = W(c, "fined", t0), W(c, "€7", t0)
    c.item(sh, badge("uefa", 170), 480, 420, 1, t0 + .4, "pop")
    c.item(sh, crest("fenerbahce", 220, True), 480, 760, 1, tf + .1, "pop")
    pen(c, sh, t7 - .05, "€7 million", 1240, 560, 200, RED, sfx="scribble")
    printed(c, sh, t7 + .5, "FINE, JUNE 2026", 1240, 730, 46, "tag")


def squad_costs(c, sh, t0, t1):
    bg(sh)
    t8, tl = W(c, "84%", t0), W(c, "70%", t0)
    sh.add(rect(480, 150, 300, 740, WHITE, 0, 0))
    level(c, sh, 630, 890, 300, 0, 622, t0 + .3, max(.8, t8 - t0), FBN)
    sh.add(f'<rect x="480" y="150" width="300" height="740" fill="none" {p.S} stroke-width="8"/>')
    c.item(sh, crest("fenerbahce", 130, True), 630, 740, 1, None)
    printed(c, sh, t8, "84% OF FOOTBALL REVENUE", 1230, 268, 52, "plain")
    stroke(c, sh, tl - .4, "M440 372 H820", .4, RED, 14, 500)
    printed(c, sh, tl - .1, "70% LIMIT", 1030, 372, 52, "red")
    printed(c, sh, W(c, "2025,", t0) - .1, "SQUAD COSTS, 2025", 630, 960, 44, "plain")


# "The club announced that it would appeal."
def appeal(c, sh, t0, t1):
    bg(sh, "wall")
    ta = W(c, "announced", t0)
    ch = char(c, sh, 720, 1000, 1.5, FBP, 1, "rest", "flat", t0, t1, 1)
    ch.pose(ta, "present")
    hx, hy = hand_xy(720, 1000, 1.5, "present")
    c.item(sh, envelope(250, 160, T("APPEAL", 0, 52, 40, INK)), hx + 60, hy - 20, 1, ta + .1, "pop")
    c.item(sh, badge("uefa", 170), 1430, 480, 1, None)


# "But rules struggle when the incentives push this hard against them."
def push(c, sh, t0, t1):
    bg(sh, "wall")
    tp = W(c, "push", t0)
    i = c.item(sh, rect(-30, -520, 60, 520, INK2, 6, 8) + f'<g transform="translate(0 -430)">{sign("LIMIT", 260, 120, RED, WHITE, 62)}</g>', 1080, 1000, 1, None)
    c.tween(i, tp - .2, .7, "translate(0 0) rotate(0)", "translate(60 0) rotate(14)", "power2.inOut")
    for k, lk in enumerate((GSP, FBP, BJP)):
        ch = char(c, sh, 260 + k * 270, 1000, 1.3, lk, 1, "rest", "flat", t0, t1, k)
        ch.walk(t0 + .2, tp - .2, 330 + k * 280)
        ch.pose(tp - .1, "point").feel(tp - .1, "angry")
    r = char(c, sh, 1560, 1000, 1.3, UEFAM, -1, "rest", "flat", t0, t1, 9)
    r.feel(tp + .1, "worried").pose(tp + .1, "shrug")
