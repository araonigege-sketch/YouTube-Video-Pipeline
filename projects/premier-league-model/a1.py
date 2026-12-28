"""Part 1, the hook: last place pays £117 million, and why the champions agreed to it."""
from bench import *
import places as PL


# "In the twenty twenty-five to twenty-six season,"
def season(c, sh, t0, t1):
    bg(sh)
    c.item(sh, pl_badge(190, False), 960, 190, 1, None)
    grid(c, sh, PL20, 195, 520, 10, 170, 230, t0 + .02, .11, lambda n: disc(n, 100))
    printed(c, sh, t0 + .3, "2025–26", 1560, 190, 52, "pill")


# "Wolverhampton Wanderers finished last in the Premier League."
def wolves_last(c, sh, t0, t1):
    bg(sh, "desk")
    tl = W(c, "last", t0)
    s_ = rect(-450, -470, 900, 940, WHITE, 6, 6) + pl_badge(110, False).replace("<g", '<g', 1)
    s_ = rect(-450, -470, 900, 940, WHITE, 6, 6) + f'<g transform="translate(0 -380)">{pl_badge(120, False)}</g>'
    for k, n in enumerate((16, 17, 18, 19, 20)):
        y = -240 + k * 140
        s_ += T(str(n), -365, y + 22, 58, INK2)
    c.item(sh, s_, 960, 540, 1, None)
    for k in range(4):
        w_ = 470 - k * 22
        c.item(sh, rect(-w_ / 2, -13, w_, 26, INK2, 0, 13, .28), 960 - 270 + w_ / 2, 540 - 240 + k * 140, 1, t0 + .15 + k * .5, "left")
    i = c.item(sh, rect(-420, -60, 840, 120, GOLD, 5, 12) + T("20", -335, 22, 62) + f'<g transform="translate(-190 0)">{mini("wolves", 96)}</g>' + T("WOLVES", 90, 19, 54), 960, 860, 1, None)
    slide(c, i, t0 + .35, tl - t0 - .2, 0, -560, 0, 0, ease="power1.inOut")


# "Their reward was a £117 million payout from the league."
def reward117(c, sh, t0, t1):
    bg(sh, "desk")
    cheque(c, sh, t0, "WOLVES", "£117 m", 960, 500, 1.4, "", "PREMIER LEAGUE", None, "up")
    pen(c, sh, W(c, "£117", t0) - .1, "£117 million", 960, 958, 150, CREAM, sfx="scribble")


# "No trophy. No European qualification. Not even another season in the competition."
def none_of_it(c, sh, t0, t1):
    bg(sh)
    te, tn = W(c, "No European", t0), W(c, "Not even", t0)
    for k, (x, svg, t) in enumerate(((390, f'<g transform="translate(0 150)">{Y.trophy("big")}</g>', t0), (850, badge("ucl", 210), te), (1420, pl_badge(200), tn))):
        c.item(sh, svg, x, 470, 1.1, None if k == 0 else t - .05, "pop")
        c.item(sh, cross(120), x, 780, 1, t + (.35 if k < 2 else .9), "pop")


# "Meanwhile, Arsenal won the title and received £198 million."
def champions(c, sh, t0, t1):
    bg(sh, "wall")
    tw = W(c, "title", t0)
    c.item(sh, crest("arsenal", 230), 380, 300, 1, None)
    ch = player(c, sh, "ars", 620, 1000, 1.45, 0, "holdup", "grin", None, 1, t0, t1, 3)
    hx, hy = hand_xy(620, 1000, 1.45, "holdup")
    c.item(sh, Y.trophy("big"), hx + 20, hy + 60, .9, tw - .35, "drop")
    pen(c, sh, W(c, "£198", t0) - .1, "£198 million", 1330, 560, 160, INK, sfx="scribble")


# "In other words, the worst team in the competition" / "received nearly 60% as much money from the league as the champions."
def sixty(c, sh, t0, t1):
    bg(sh)
    tr, ts = W(c, "received nearly", t0), W(c, "champions.", t0)
    sh.add(rect(330, 900, 1260, 14, INK, 0, 7))
    solid(c, sh, 640, 900, 320, 325, GOLD, None, inner=f'<g transform="translate(0 -160)">{mini("wolves", 130)}</g>')
    solid(c, sh, 1280, 900, 320, 550, RED, W(c, "competition", t0) + .1 if t0 < tr else None, inner=f'<g transform="translate(0 -270)">{disc("arsenal", 150)}</g>')
    printed(c, sh, t0 + .3, "£117 MILLION", 640, 970, 46, "tag")
    printed(c, sh, W(c, "champions.", t0) - .1, "£198 MILLION", 1280, 970, 46, "tag")
    pen(c, sh, W(c, "nearly", t0), "nearly 60%", 640, 470, 120, INK, sfx="scribble")


# "Now, imagine you’re Arsenal."
def imagine(c, sh, t0, t1):
    bg(sh, "wall")
    c.item(sh, crest("arsenal", 300), 960, 270, 1, None)
    ch = char(c, sh, 960, 1130, 1.5, ARP, 0, "rest", "flat", t0, t1, 5)
    sh.add(desk(960, 840, 1000))
    ch.look_at(t0 + .6, 0, -.6).feel(t0 + 1.0, "pleased")


# "Why would you agree to a business arrangement that gives your opponents so much money"
def why_agree(c, sh, t0, t1):
    bg(sh, "wall")
    tg = W(c, "opponents", t0)
    a = char(c, sh, 430, 1000, 1.4, ARP, 1, "rest", "flat", t0, t1, 6)
    for k, (lk, n) in enumerate(((SMALL, "wolves"), (LIP, "liverpool"), (MUP, "manutd"))):
        x = 1010 + k * 310
        ch = char(c, sh, x, 1000, 1.25, lk, -1, "rest", "smile", t0, t1, 7 + k)
        c.item(sh, disc(n, 120), x, 300, 1, None)
        c.item(sh, sack("£", .95), x + 118, 1000, 1, tg - .2 + k * .3, "drop")
        ch.feel(tg + k * .3, "happy")
    a.pose(tg, "shrug").feel(tg, "worried")


# "to spend on footballers who might eventually beat you?"
def beat_you(c, sh, t0, t1):
    PL.pitch(sh, True, "", INK2, seed=4)
    tb = W(c, "beat", t0)
    sh.add(PL.goal(1500, 960, 1.35))
    k = player(c, sh, "ars", 1330, 980, 1.05, -1, "rest", "flat", 1, 2, t0, t1, 8)
    q = player(c, sh, "wol", 560, 1010, 1.2, 1, "rest", "smile", 9, 1, t0, t1, 9)
    q.walk(t0 + .1, tb - .1, 760)
    b = c.item(sh, p.football(34), 1560, 780, 1, None)
    slide(c, b, tb - .1, .5, -700, 190, 0, 0, ease="power1.out")
    q.pose(tb + .5, "celebrate").feel(tb + .5, "happy")
    k.pose(tb, "celebrate").feel(tb + .4, "sad")


# "Well, buried inside that arrangement is one of the cleverest business decisions in modern football."
def buried(c, sh, t0, t1):
    bg(sh, "desk")
    tc = W(c, "cleverest", t0)
    s_, ys = big_sheet(760, 900, 11)
    c.item(sh, s_, 960, 540, 1, None)
    c.item(sh, rect(-320, -26, 640, 52, MUSTARD, 0, 10, .8) + rect(-304, -8, 608, 16, INK, 0, 8, .6), 960, 540 + ys[6], 1, tc - .1, "fade")
    c.item(sh, f'<circle r="58" fill="{PURPLE}" {p.S}/><circle r="42" fill="none" stroke="{WHITE}" stroke-width="4"/>', 1230, 905, 1, tc + 1.7, "stamp")
    m = c.item(sh, p.magnifier(130), 1130, 540 + ys[6] - 10, 1, None)
    slide(c, m, t0 + .1, tc - t0, 560, -330, 0, 0)


# "The Premier League has built a system in which making your competitors richer" / "can actually make you richer."
def richer(c, sh, t0, t1):
    bg(sh)
    tc, ty = W(c, "competitors", t0), W(c, "can actually", t0)
    sh.add(rect(300, 900, 1320, 14, INK, 0, 7))
    for x, n in ((600, "liverpool"), (1320, "arsenal")):
        c.item(sh, crest(n, 150, True), x, 220, 1, None)
    for x, t in ((600, tc), (1320, W(c, "make you", ty) if t0 < ty else W(c, "make you", t0))):
        c.item(sh, bundle(5, 280), x, 900, 1, None)
        for k in range(8):
            c.item(sh, bundle(1, 280), x + (k % 2) * 5, 900 - 125 - k * 25, 1, t - .1 + k * .09, "drop")


# "And in August 2026, it took a step towards making that system even more powerful."
def august(c, sh, t0, t1):
    bg(sh, "wall")
    ts = W(c, "step", t0)
    c.item(sh, calendar("AUGUST", "2026", 1.25), 420, 330, 1, None)
    for k in range(3):
        sh.add(rect(1000 + k * 260, 880 - k * 130, 920 - k * 260, 1080 - 880 + k * 130, CREAM, 6))
    ch = char(c, sh, 700, 1000, 1.2, PLM, 1, "rest", "smile", t0, t1, 11)
    ch.walk(t0 + .4, ts, 880)
    ch.move(ts, .55, 1130, 880)
    ch.pose(ts + .8, "present")


# "To understand how, you have to go back to the early 1990s."
def nineties(c, sh, t0, t1):
    bg(sh, "wall")
    te = W(c, "early", t0)
    sh.add(rect(560, 860, 800, 40, DARKWOOD, 6, 8) + rect(620, 900, 40, 180, DARKWOOD, 5) + rect(1260, 900, 40, 180, DARKWOOD, 5))
    c.item(sh, Y.tv90s(f'<g transform="scale(1.25 1.7)">{p.pitch_mini(200, 120)}</g><g transform="translate(0 10)">{p.football(26)}</g>'), 960, 860, 1.5, None)
    c.item(sh, chip("EARLY 1990s", MUSTARD, 56, INK), 960, 985, 1, te - .05, "pop")
