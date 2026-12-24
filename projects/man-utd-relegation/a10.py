"""Part 10: the rivals, the difference with 1974, the table."""
from bench import *
from a1 import table_tv


# "And here’s perhaps the strangest part." / "Some Premier League clubs celebrating a United relegation" / "might have a commercial reason to be less enthusiastic."
def rivals(c, sh, t0, t1):
    bg(sh, "wall")
    tc, tl = W(c, "celebrating", t0), W(c, "less enthusiastic.", t0)
    who = [char(c, sh, x, 1000, 1.4, lk, 0, "rest", "smile", t0, t1, 30 + k) for k, (x, lk) in enumerate(((430, RIVAL), (960, RIVAL3), (1490, RIVAL2)))]
    for k, q in enumerate(who):
        q.pose(tc - .2 + k * .12, "celebrate").feel(tc - .2, "happy").jump(tc + .2 + k * .12, 34)
        q.pose(W(c, "commercial", t0) + k * .15, "rest").pose(tl - .2 + k * .12, ("think", "shrug", "facepalm")[k]).feel(tl - .3 + k * .1, "worried")
    pen(c, sh, tc, "hooray!", 680, 230, 170)
    pen(c, sh, tl - .1, "wait…", 1330, 230, 170, RED)


# "When broadcasters negotiate the price of showing the Premier League,"
def tv_map(c, sh, t0, t1):
    src = ("new_york", "lagos", "mumbai", "tokyo", "sao")
    prs = [("manchester", s) for s in src]
    g = world_map(c, sh, {"United Kingdom": RED}, prs)
    tp = W(c, "price of", t0)
    for k, s in enumerate(src):
        route(c, sh, g, f"manchester-{s}", t0 + .1 + k * .06, 1.0, INK2, 6)
        x, y = g["points"][s]
        c.item(sh, f'<g transform="scale(.3)">{tv(420, 250, pitch_tv(420, 250))}</g>', min(1790, x), min(900, y), 1, t0 + .7 + k * .1, "pop")
    x, y = g["points"]["manchester"]
    c.item(sh, badge("premierleague", 74), x, y, 1, None)
    pen(c, sh, tp, "how much?", 1360, 965, 114)


# "the clubs they’re paying to show are part of the product," / "and United are one of its most recognisable brands."
def product(c, sh, t0, t1):
    bg(sh)
    tp, tu = W(c, "product,", t0), W(c, "United", t0)
    c.item(sh, f'<g transform="scale(1)">{tv(1100, 560, "", "#E8EFE9")}</g>', 960, 400, 1, None)
    X = (590, 810, 1060, 1310)
    cr = ("arsenal", "liverpool", "manutd", "chelsea")
    for k, n in enumerate(cr):
        if n == "manutd":
            i = c.item(sh, crest(n, 170, True), X[k], 400, 1, t0 + .1 + k * .1, "pop")
        else:
            c.item(sh, crest(n, 130, True), X[k], 400, 1, t0 + .1 + k * .1, "pop")
    pen(c, sh, tp - .1, "the product", 500, 940, 136)
    ring(c, sh, tu, 1060, 400, 146, 146, RED, 12)
    pen(c, sh, W(c, "recognisable", t0), "the big name", 1390, 940, 136, RED)


# "Of course, the Championship could gain a huge new audience," / "so one league’s loss could be another’s windfall."
def windfall(c, sh, t0, t1):
    bg(sh)
    tg, tl, tw = W(c, "huge new", t0), W(c, "loss", t0), W(c, "windfall.", t0)
    c.item(sh, badge("premierleague", 150), 420, 250, 1, None)
    c.item(sh, badge("efl", 210), 1500, 250, 1, None)
    look = ((RED, None, "#5A4632"), (INK2, "#B98A62", "#22282C"), (MUSTARD, None, "#8A6A3A"), ("#5C9A57", "#8A5A3A", "#22282C"), (NAVY, None, "#8A4A2E"), (RED, "#DDB592", "#5A4632"))
    for k, (col, sk, hr) in enumerate(look):
        x = 200 + (k % 3) * 200
        y = 560 + (k // 3) * 170
        i = c.item(sh, person_bg(0, 0, 1.0, col, sk, hr), x, y, 1, None)
        if k != 0:
            c.tween(i, tg - .3 + k * .1, .9, "translate(0 0) scale(1)", "translate(1100 0) scale(1)", "power2.inOut")
    c.sfx_at(tg - .2, "whoosh")
    pen(c, sh, tl - .1, "a loss", 400, 960, 160, RED)
    pen(c, sh, tw - .1, "a windfall", 1450, 960, 140)


# "Now, none of this means relegation would automatically bankrupt Manchester United."
def not_bankrupt(c, sh, t0, t1):
    bg(sh, "desk")
    tb = W(c, "bankrupt", t0)
    s_ = rect(-346, -424, 720, 880, INK, 0, 10, .15) + rect(-360, -440, 720, 880, WHITE, 6, 10) + f'<g transform="translate(0 -150)">{crest("manutd", 260, True)}</g>'
    c.item(sh, s_, 660, 540, 1, t0 + .05, "up")
    c.item(sh, f'<g transform="rotate(-8)">{stamp("BANKRUPT", RED, 80)}</g>', 660, 740, 1, tb - .2, "stamp")
    c.strike(sh, tb + .5, 660, 740, 640, 12, INK, 22)
    pen(c, sh, tb + .5, "no", 1400, 620, 320, CREAM)


# "The club would still have its history, its supporters" / "and one of the most recognisable brands in world football."
def still_has(c, sh, t0, t1):
    bg(sh, "cork")
    th, ts, tb = W(c, "history,", t0), W(c, "supporters", t0), W(c, "recognisable", t0)
    pic(c, sh, th - .3, "law", "Denis Law, 2011", 370, 430, 400, 480, -4)
    pic(c, sh, ts - .3, "oldtrafford", "Old Trafford", 960, 430, 520, 400, 2)
    c.item(sh, crest("manutd", 330, True), 1560, 420, 1, tb - .2, "pop")
    pen(c, sh, th, "history", 370, 880, 120, INK)
    pen(c, sh, ts, "supporters", 960, 880, 120, INK)
    pen(c, sh, tb + .1, "the brand", 1560, 880, 120, INK)


# "But surviving relegation and escaping it are two very different things."
def survive(c, sh, t0, t1):
    bg(sh)
    ts, te = W(c, "surviving", t0), W(c, "escaping", t0)
    sh.add(step(1430, 360, 700, 720, WHITE) + step(730, 760, 700, 320, "#EADFC3"))
    c.item(sh, badge("premierleague", 120), 1430, 560, 1, None)
    c.item(sh, badge("efl", 150), 730, 930, 1, None)
    c.item(sh, crest("manutd", 180, True), 730, 645, 1, None)
    pen(c, sh, ts, "survive", 520, 470, 140)
    pen(c, sh, te, "escape", 1430, 300, 150, RED)
    arrow(c, sh, te + .3, 860, 600, 1040, 380, RED, -30, 14)


# "When Manchester United went down in 1974, the biggest challenge" / "was getting the football team back into the First Division." / "And they did it in a year."
def in74(c, sh, t0, t1):
    bg(sh, "grass", horizon=820)
    t7, tg, ty = W(c, "1974,", t0), W(c, "getting", t0), W(c, "in a year.", t0)
    pen(c, sh, t7 - .1, "1974", 470, 280, 190)
    ks = [player(c, sh, "united74", x, 1000, 1.12, 0, "rest", "flat", None, k, t0, t1, 40 + k, hair=("long", "side", "curly")[k], skin=None) for k, x in enumerate((560, 960, 1360))]
    for k, q in enumerate(ks):
        q.pose(tg + .2 + k * .1, "hips").feel(ty, "happy").pose(ty + k * .08, "celebrate").jump(ty + .3 + k * .1, 34)
    pen(c, sh, W(c, "First Division.", t0) - .2, "win promotion", 1300, 200, 124)
    pen(c, sh, ty, "done in a year", 1300, 350, 130, RED)


# "A modern Manchester United relegation would present a rather different challenge."
def modern(c, sh, t0, t1):
    bg(sh, "wall")
    td = W(c, "different", t0)
    a = char(c, sh, 520, 1000, 1.4, CHIEF, 1, "rest", "flat", t0, t1, 50)
    sh.add(desk(1300, 800, 700, DARKWOOD, "#A97F55"))
    for k, n in enumerate(("LOANS", "WAGES", "SPONSORS", "TRANSFERS", "BONDS")):
        c.item(sh, rect(-190, -84, 380, 84, (WHITE, "#EADFC3")[k % 2], 6, 6) + T(n, 0, -24, 46), 1300 + (-14, 10, -6, 14, 0)[k], 800 - k * 84, 1, t0 + .3 + k * .22, "drop")
    a.look_at(t0 + .4, .8, -.3).feel(td, "worried").pose(td + .1, "facepalm")
    pen(c, sh, td - .1, "not just football", 1200, 230, 140, RED)


# "This time, the club would need to rebuild its finances" / "while paying for a team" / "capable of getting it back to where those finances were designed to be."
def two_jobs(c, sh, t0, t1):
    bg(sh)
    tr, tp, tb = W(c, "rebuild", t0), W(c, "while paying", t0), W(c, "getting it", t0)
    c.item(sh, notes_stack(3, 200), 330, 600, 1, t0 + .25, "drop")
    c.item(sh, notes_stack(6, 200), 580, 600, 1, t0 + .5, "drop")
    pen(c, sh, tr, "fix the money", 470, 760, 120)
    pen(c, sh, tp - .1, "+", 960, 590, 240, RED)
    for k in range(3):
        c.item(sh, shirt(RED, T(str((4, 8, 10)[k]), 0, 40, 74, WHITE), .95), 1260 + k * 210, 510, 1, tp + .2 + k * .1, "pop")
    pen(c, sh, tp + .4, "pay for the team", 1440, 760, 104)
    pen(c, sh, tb, "at the same time", 960, 960, 150, RED)


# "Manchester United have spent decades building a business" / "that belongs in the Premier League."
def built(c, sh, t0, t1):
    bg(sh)
    tb = W(c, "belongs in", t0)
    names = (("STADIUM", RED, WHITE), ("SPONSORS", NAVY, WHITE), ("TV DEALS", MUSTARD, INK), ("WAGES", MONEY, WHITE), ("DEBT", "#8E7AA8", WHITE))
    for k, (n, col, ink) in enumerate(names):
        c.item(sh, rect(-250, -116, 500, 116, col, 6, 8) + T(n, 0, -40, 54, ink), 640, 960 - k * 116, 1, t0 + .3 + k * .28, "drop")
    c.item(sh, crest("manutd", 170, True), 640, 266, 1, t0 + 1.9, "drop")
    sh.add(rect(1060, 380, 720, 24, INK, 5, 8))
    c.item(sh, badge("premierleague", 150), 1420, 262, 1, tb, "pop")
    arrow(c, sh, tb - .2, 800, 300, 1040, 300, INK, 0, 13)
    pen(c, sh, tb + .2, "built for this", 1420, 550, 122)


# "Unfortunately, the league table doesn’t care how big your business is." / "Thanks for watching."
def table(c, sh, t0, t1):
    bg(sh, "wall")
    tc, tt = W(c, "doesn’t care", t0), W(c, "Thanks", t0)
    c.item(sh, tv(980, 600, table_tv(980, 600), stand=False), 760, 420, 1, None)
    h = char(c, sh, 1560, 1000, 1.45, HOST, -1, "rest", "smile", t0, t1, 60)
    h.look_at(t0 + .2, -.8, -.1).pose(tc, "shrug").pose(tt, "wave").look_at(tt - .1, 0, 0).feel(tt, "happy")
    pen(c, sh, tc, "doesn’t care", 760, 980, 150, RED)
    pen(c, sh, tt - .4, "thanks!", 1520, 250, 130)
