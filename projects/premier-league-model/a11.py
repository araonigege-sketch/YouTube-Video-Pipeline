"""Part 11: what the league pays into the wider game, the deal that was never signed, and the same money seen twice."""
from bench import *
import places as PL


# "The Premier League does pay into the wider game." / "It says it distributed £581 million to the rest of football and to community programmes" / "in the 25/26 season."
def pays581(c, sh, t0, t1):
    bg(sh)
    tp, tr, tc = W(c, "£581", t0) if t0 > 859 else None, None, None
    c.item(sh, pl_badge(170), 960, 230, 1, None)
    for k, (x, s_) in enumerate(((400, stad(330, INK2)), (960, f'<g transform="translate(0 -60)">{gshield("#2F5D9E", 150)}</g>'), (1520, f'<g transform="translate(0 -20) scale(.9)">{person_bg(-90, 0, 1, RED)}{person_bg(0, 0, 1, GOLD, "#8A5A3A", "#22282C")}{person_bg(90, 0, 1, "#2F5D9E", "#DDB592")}</g>'))):
        arrow(c, sh, t0 + .7 + k * .3, 960 + (k - 1) * 150, 350, 960 + (k - 1) * 470, 560, BRICK, 0, 13, .35)
        c.item(sh, s_, x, 760, 1, t0 + .95 + k * .3, "pop")


def pays581b(c, sh, t0, t1):
    bg(sh)
    tp, tc, ts = W(c, "£581", t0), W(c, "community", t0), W(c, "twenty twenty-five", t0)
    pen(c, sh, tp - .1, "£581 million", 960, 300, 150, INK, sfx="scribble")
    c.item(sh, pl_badge(120), 290, 300, 1, None)
    c.item(sh, stad(520, INK2), 560, 880, 1, W(c, "rest of", t0) - .15, "up")
    kids = "".join(person_bg(-150 + k * 100, 0, 1.25, col, sk, h) for k, (col, sk, h) in enumerate(((RED, None, "#5A4632"), (GOLD, "#8A5A3A", "#22282C"), ("#2F5D9E", "#DDB592", "#22282C"), ("#6E9C74", None, "#B98A62"))))
    c.item(sh, kids + f'<g transform="translate(0 84)">{p.football(44)}</g>', 1330, 760, 1.2, tc - .15, "up")
    printed(c, sh, ts, "2025–26", 1630, 300, 46, "pill")


# "But a new long-term deal with the Football League still hadn’t been agreed by December 2026."
def no_deal(c, sh, t0, t1):
    bg(sh, "wall")
    tf, td = W(c, "Football League", t0), W(c, "December", t0)
    a = char(c, sh, 520, 1130, 1.4, PLM, 1, "rest", "flat", t0, t1, 1)
    b = char(c, sh, 1400, 1130, 1.4, EFLM, -1, "rest", "flat", t0, t1, 2)
    sh.add(desk(960, 830, 1240))
    c.item(sh, pl_badge(110), 520, 220, 1, None)
    c.item(sh, badge("efl", 110), 1400, 220, 1, tf - .15, "pop")
    c.item(sh, calendar("DECEMBER", "2026", 1.0), 960, 290, 1, td - .2, "drop")
    s_ = rect(-150, -190, 300, 200, WHITE, 6, 6) + "".join(rect(-116, -160 + k * 30, 232 - 60 * (k == 2), 10, INK2, 0, 5, .4) for k in range(3)) + f'<line x1="-90" y1="-30" x2="90" y2="-30" {p.S} stroke-width="5"/>'
    c.item(sh, s_, 960, 826, 1, t0 + .3, "up")
    a.feel(td, "worried")
    b.look_at(td, -.6, .4)


# "The Premier League’s ten-year offer in the summer of 2026" / "was considered inadequate by the lower leagues."
def offer(c, sh, t0, t1):
    bg(sh, "wall")
    ti = W(c, "inadequate", t0)
    a = char(c, sh, 400, 1000, 1.4, PLM, 1, "present", "smile", t0, t1, 1)
    hx, hy = hand_xy(400, 1000, 1.4, "present")
    c.item(sh, folder("TEN-YEAR OFFER", PURPLE, 330, 230).replace(f'fill="{INK}"', f'fill="{WHITE}"'), hx + 130, hy + 10, 1, None)
    for k, lk in enumerate((EFLM, SMALL2, SMALL)):
        f = char(c, sh, 1130 + k * 250, 1000, 1.25, lk, -1, "rest", "flat", t0, t1, 3 + k)
        f.pose(ti - .3 + k * .15, "cross").feel(ti + k * .15, "angry")
    c.item(sh, badge("efl", 110), 1380, 250, 1, W(c, "summer", t0) - .6, "pop")
    pen(c, sh, ti - .1, "inadequate", 800, 230, 140, RED, sfx="scribble")
    a.feel(ti + .6, "worried")


# "And England’s new football regulator has the power to impose a financial settlement" / "under certain conditions if the two sides can’t agree."
def regulator(c, sh, t0, t1):
    bg(sh, "wall")
    tr, ti, tc = W(c, "regulator", t0), W(c, "impose", t0), W(c, "two sides", t0)
    r_ = char(c, sh, 960, 1100, 1.45, REGUL, 0, "rest", "flat", t0, t1, 6)
    sh.add(desk(960, 850, 1000))
    c.item(sh, sign("FOOTBALL REGULATOR", None, 80, INK, WHITE, 46), 960, 915, 1, None)
    for x, b, t in ((330, "premierleague", tr), (1590, "efl", tr + .25)):
        c.item(sh, badge(b, 120), x, 420, 1, t, "pop")
    c.item(sh, folder("SETTLEMENT", MUSTARD, 330, 210), 1270, 745, 1, ti + .2, "drop")
    r_.pose(ti, "point").pose(tc, "hips")


# "Inside the Premier League, sharing television money helps smaller clubs compete with bigger ones."
def inside(c, sh, t0, t1):
    bg(sh)
    ts, tb = W(c, "smaller", t0), W(c, "bigger", t0)
    printed(c, sh, t0 + .02, "INSIDE", 960, 130, 56, "tag")
    sh.add(rect(330, 900, 1260, 14, INK, 0, 7))
    for x, n, base_, extra in ((620, "brentford", 3, 5), (1300, "mancity", 10, 0)):
        c.item(sh, bundle(base_, 270), x, 900, 1, None)
        for k in range(extra):
            c.item(sh, bundle(1, 270), x, 900 - 79 - k * 25, 1, ts - .3 + k * .16, "drop")
        c.item(sh, disc(n, 170), x, 480 if x < 900 else 430, 1, None if x < 900 else t0 + .4, "pop")


# "Outside the Premier League, what’s left of that same money can create enormous differences" / "between clubs in the same division."
def outside(c, sh, t0, t1):
    bg(sh)
    te, ts = W(c, "enormous", t0), W(c, "same division.", t0)
    printed(c, sh, t0 + .02, "OUTSIDE", 960, 130, 56, "red")
    sh.add(rect(330, 900, 1260, 14, INK, 0, 7))
    c.item(sh, bundle(3, 270), 620, 900, 1, None)
    c.item(sh, bundle(3, 270), 1300, 900, 1, None)
    for k in range(10):
        c.item(sh, bundle(1, 270), 620 + (k % 2) * 4, 900 - 79 - k * 25, 1, te - .5 + k * .09, "drop")
    c.item(sh, parachute(.42, (PURPLE, WHITE)) + f'<g transform="translate(0 20)">{gshield("#B8333B", 130)}</g>', 620, 465, 1, t0 + .4, "drop")
    c.item(sh, gshield("#2F5D9E", 130), 1300, 720, 1, t0 + .7, "pop")
    printed(c, sh, ts - .1, "SAME DIVISION", 960, 975, 50, "tag")


# "The system designed to strengthen competition at the top can distort competition further down."
def distort(c, sh, t0, t1):
    bg(sh)
    td = W(c, "distort", t0)
    A = (960, 170)
    def tier(y0, y1, col):
        w0, w1 = (y0 - 170) * .82, (y1 - 170) * .82
        return f'<path d="M{-w0:.0f} {y0 - y1} H{w0:.0f} L{w1:.0f} 0 H{-w1:.0f} Z" fill="{col}" {p.S} stroke-width="7"/>'
    lv = ((170, 440, PURPLE), (460, 640, "#8FB0D0"), (660, 830, "#B9C9A6"), (850, 1000, "#E0C58A"))
    for k, (y0, y1, col) in enumerate(lv):
        i = c.item(sh, tier(y0, y1, col), 960, y1, 1, None)
        if k:
            dx, r_ = ((90, 3), (-120, -4), (150, 3))[k - 1]
            c.tween(i, td - .2 + k * .12, .7, "translate(0 0) rotate(0)", f"translate({dx} 0) rotate({r_})", "power2.inOut")
    c.item(sh, pl_badge(76), 960, 380, 1, t0 + .4, "pop")
