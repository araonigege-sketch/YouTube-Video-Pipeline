"""Part 7: the gap, what player sales can and can't do, and the credit line."""
from bench import *
from a6 import bond


BASE = 900


def _chart(sh):
    sh.add(rect(260, BASE, 1400, 12, INK, 0, 6))


# "Based on United’s 2026 earnings, that seemed manageable." / "In the year to June 2026, … adjusted EBITDA of £216.4 million."
def above(c, sh, t0, t1):
    bg(sh)
    t2, tm = W(c, "£216.4", t0), W(c, "manageable.", t0)
    _chart(sh)
    c.item(sh, rect(-170, -649, 340, 649, MONEY, 6, 6), 620, BASE, 1, t0 + .2, "up")
    stroke(c, sh, t0 - .5, "M300 525 H1640", .3, RED, 14, 1500)
    pen(c, sh, t0 - 3, "£125m floor", 1260, 640, 130, RED)
    c.item(sh, p.tick(90), 1260, 400, 1, tm - .1, "pop")
    pen(c, sh, W(c, "In the year", t0) + .3, "year to June 2026", 1260, 810, 110)
    pen(c, sh, t2 - .1, "£216.4m", 1080, 230, 190, INK, sfx="scribble")


# "But in Quinn’s relegation scenario, that number doesn’t fall to £125 million." / "It falls to around zero."
# "That isn’t a formal compliance test, because the lenders’ calculation can differ." / "But it shows the size of the gap."
def to_zero(c, sh, t0, t1):
    bg(sh)
    td, tz, tg = W(c, "doesn’t fall", t0), W(c, "around zero.", t0), W(c, "the gap.", t0)
    _chart(sh)
    k = c.uid("bz")
    sh.add(f'<g transform="translate(620 {BASE})"><g id="{k}" transform="scale(1 1)">{rect(-170, -649, 340, 649, MONEY, 6, 6)}</g></g>')
    if tz + .6 <= sh.t0:
        c.tw(f'tl.set("#{k}",{{attr:{{transform:"scale(1 .02)"}}}},{sh.t0:.3f});')
    else:
        c.tw(f'tl.fromTo("#{k}",{{attr:{{transform:"scale(1 .58)"}}}},{{attr:{{transform:"scale(1 .02)"}},duration:.8,ease:"power2.in",immediateRender:false}},{tz - .5:.3f});')
        c.mark(tz)
        tf = W(c, "£125", t0)
        if tf >= sh.t0:
            c.tw(f'tl.fromTo("#{k}",{{attr:{{transform:"scale(1 1)"}}}},{{attr:{{transform:"scale(1 .58)"}},duration:.7,ease:"power2.inOut",immediateRender:false}},{tf - .2:.3f});')
            c.mark(tf - .2)
        c.sfx_at(tz + .2, "thud")
    stroke(c, sh, t0 - .5, "M300 525 H1640", .3, RED, 14, 1500)
    pen(c, sh, t0 - 3, "£125m floor", 1330, 480, 130, RED)
    pen(c, sh, t0 + .5, "Quinn’s scenario", 1330, 230, 120)
    pen(c, sh, tz - .1, "around zero", 1330, 860, 150, RED, sfx="scribble")
    pen(c, sh, W(c, "isn’t a formal", t0), "not a formal test", 960, 1020, 96)
    arrow(c, sh, tg - .5, 620, 710, 620, 560, RED, 0, 13, .3)
    arrow(c, sh, tg - .3, 620, 710, 620, 868, RED, 0, 13, .3)
    pen(c, sh, tg - .1, "the gap", 850, 700, 150, RED)


# "Now, you might be thinking that United could simply sell £150 million worth of footballers" / "and sort the whole thing out."
def sell150(c, sh, t0, t1):
    bg(sh, "wall")
    t1_, ts = W(c, "£150", t0), W(c, "sort the", t0)
    h = char(c, sh, 420, 1000, 1.45, HOST, 1, "think", "smile", t0, t1, 1)
    h.look_at(t0 + .3, .8, -.4)
    for k in range(4):
        c.item(sh, shirt(RED, f'<g transform="translate(26 -34)">{crest("manutd", 34)}</g>', 1.05) + f'<g transform="translate(0 150)">{rect(-70, -30, 140, 60, WHITE, 5, 10)}{T("£", 0, 20, 48)}</g>', 900 + k * 260, 560, 1, W(c, "simply sell", t0) - .2 + k * .12, "pop")
    pen(c, sh, t1_ - .1, "£150m", 1290, 340, 200, INK, sfx="scribble")
    pen(c, sh, ts, "job done?", 1290, 960, 140, RED)
    h.pose(ts, "shrug")


# "Well, that would certainly help them pay their bills."
def pay_bills(c, sh, t0, t1):
    bg(sh, "desk")
    tp = W(c, "pay their", t0)
    for k in range(3):
        s_, _ = big_sheet(360, 480, 5, "BILL")
        x = 420 + k * 540
        c.item(sh, s_, x, 430, 1, None if k == 0 else t0 + .1 * k, "up", rot=(-3, 2, -2)[k])
        c.item(sh, p.tick(110), x, 470, 1, tp - .2 + k * .2, "pop")
    pen(c, sh, tp, "bills paid", 960, 900, 170, CREAM)


# "But profits from selling players" / "are excluded from this particular calculation."
def excluded(c, sh, t0, t1):
    bg(sh)
    te = W(c, "excluded", t0)
    s_ = rect(-346, -424, 720, 880, INK, 0, 10, .15) + rect(-360, -440, 720, 880, WHITE, 6, 10) + T("WHAT COUNTS", 0, -330, 58) + rect(-280, -290, 560, 8, INK, 0)
    c.item(sh, s_, 640, 540, 1, None)
    for k, n in enumerate(("TV", "matchdays", "sponsors")):
        pen(c, sh, t0 + .15 + k * .28, n, 380, 390 + k * 130, 105, INK, anchor="start", surface="cream", pencil=(k == 0), d=.25)
        c.item(sh, p.tick(52), 890, 360 + k * 130, 1, t0 + .4 + k * .28, "pop")
    pen(c, sh, W(c, "selling", t0) + .2, "player sales", 380, 790, 96, INK, anchor="start", surface="cream", pencil=False)
    c.item(sh, cross(66), 935, 760, 1, te, "pop")
    stroke(c, sh, te + .05, "M370 760 Q600 740 830 756", .35, RED, 13, 520)
    pen(c, sh, te + .2, "don’t count", 1430, 780, 150, RED)


# "Sales would bring in cash" / "and could lower future wages, which genuinely matters."
def helps(c, sh, t0, t1):
    bg(sh)
    tc, tl = W(c, "cash", t0), W(c, "lower", t0)
    c.item(sh, shirt(RED, f'<g transform="translate(26 -34)">{crest("manutd", 36)}</g>', 1.5), 330, 460, 1, t0 + .05, "pop")
    arrow(c, sh, tc - .3, 530, 470, 720, 470, INK, 0, 14)
    c.item(sh, notes_stack(8, 230), 890, 570, 1, tc - .1, "up")
    pen(c, sh, tc, "+ cash", 890, 760, 150)
    for k in range(2):
        i = c.item(sh, notes_stack(4, 230), 1470, 570 - k * 104, 1, tl - .4, "pop")
        if k:
            c.tween(i, tl + .4, .5, "translate(0 0) scale(1)", "translate(0 -800) scale(1)", "power2.in")
    pen(c, sh, tl + .1, "− wages", 1470, 760, 150)


# "The profit from the sale itself, though, can’t fill the hole."
def cant_fill(c, sh, t0, t1):
    bg(sh, "sky", ground="#B9AD90", horizon=620)
    tc = W(c, "can’t fill", t0)
    sh.add(f'<path d="M900 620 L960 1010 L1580 1010 L1640 620 Z" fill="#5C4B3A" {p.S} stroke-width="7"/><path d="M900 620 L1640 620" stroke="#CFE0DC" stroke-width="10"/>')
    for x, d in ((900, -1), (1640, 1)):
        sh.add(f'<path d="M{x} 620 h{d * 60}" {p.S} stroke-width="7"/>')
    i = c.item(sh, sack("£", 2.4), 430, 600, 1, t0 + .1, "drop")
    c.tween(i, tc - .3, .5, "translate(0 0) scale(1)", "translate(170 -10) scale(1)")
    c.item(sh, "".join(rect(q * 90 - 40, -46, 80, 40, WHITE if q % 2 else RED, 4) for q in range(9)) + rect(-60, -6, 860, 18, INK, 0, 4), 910, 616, 1, tc - .1, "drop")
    pen(c, sh, tc + .1, "can’t fill this", 1270, 360, 150, RED)


# "Which means that selling footballers and satisfying your lenders" / "can be two very different problems."
def two_problems(c, sh, t0, t1):
    bg(sh)
    ts, tl, t2 = W(c, "selling", t0), W(c, "lenders", t0), W(c, "two very", t0)
    sh.add(f'<line x1="960" y1="160" x2="960" y2="760" stroke="{INK}" stroke-width="6" stroke-dasharray="4 20" stroke-linecap="round"/>')
    c.item(sh, shirt(RED, f'<g transform="translate(26 -34)">{crest("manutd", 36)}</g>', 1.8), 480, 440, 1, ts - .1, "pop")
    c.item(sh, bank_front(.95), 1400, 640, 1, tl - .3, "pop")
    c.item(sh, p.tick(74), 790, 330, 1, ts + .4, "pop")
    c.item(sh, cross(90), 1740, 260, 1, tl + .3, "pop")
    pen(c, sh, t2 - .1, "two different problems", 960, 910, 160)


# "So what if United fell short?" / "The club’s own filings say lenders could refuse to extend further credit."
def refuse(c, sh, t0, t1):
    bg(sh, "wall")
    tr = W(c, "refuse", t0)
    c.item(sh, bank_front(1.0), 1420, 800, 1, None)
    b = char(c, sh, 1130, 1010, 1.4, BANKER, -1, "rest", "flat", t0, t1, 2)
    u = char(c, sh, 420, 1010, 1.4, CFO, 1, "rest", "flat", t0, t1, 3)
    u.pose(t0 + .3, "present").look_at(t0 + .3, .8, 0)
    b.shake_head(tr).pose(tr - .1, "cross").look_at(t0 + .4, -.8, 0)
    u.feel(tr + .3, "worried")
    pen(c, sh, W(c, "fell short?", t0) - .1, "fell short?", 420, 270, 130)
    pen(c, sh, tr + .1, "no more credit", 1250, 250, 150, RED)


# "In practice, United might have to negotiate a waiver," / "potentially on worse terms," / "and lean harder on the owners."
def waiver(c, sh, t0, t1):
    bg(sh, "desk")
    tw, tt, to = W(c, "waiver,", t0), W(c, "worse", t0), W(c, "lean", t0)
    s_, ys = big_sheet(560, 780, 7, "WAIVER")
    c.item(sh, s_, 560, 540, 1, min(tw - .6, t0 + .3), "up", rot=-2)
    pen(c, sh, tw, "a waiver", 1380, 330, 150, CREAM)
    pen(c, sh, tt - .1, "worse terms", 1380, 520, 150, CREAM)
    ring(c, sh, tt + .2, 560, 540 + ys[4], 260, 50, RED, 13)
    pen(c, sh, to, "ask the owners", 1380, 710, 150, CREAM)


# "And that credit matters. At the end of September 2026," / "£200 million drawn" / "and by 16 November, …" / "it was £240 million."
def drawn(c, sh, t0, t1):
    bg(sh)
    t2, tn, t4 = W(c, "£200", t0), W(c, "16 November,", t0), W(c, "£240", t0)
    X0, W_, H, B = 520, 460, 720, 960
    c0 = c.uid("tk")
    sh.defs.append(f'<clipPath id="{c0}"><rect x="{X0 - W_ / 2}" y="{B - H}" width="{W_}" height="{H}"/></clipPath>')
    lv = c.uid("lv")
    sh.add(rect(X0 - W_ / 2, B - H, W_, H, WHITE, 0, 0) + f'<g clip-path="url(#{c0})"><rect id="{lv}" x="{X0 - W_ / 2}" y="{B}" width="{W_}" height="{H}" fill="{BRICK}"/></g>' + f'<path d="M{X0 - W_ / 2} {B - H - 30} V{B} H{X0 + W_ / 2} V{B - H - 30}" fill="none" {p.S} stroke-width="10"/>')

    def lev(t, d, a, b):
        ya, yb = B - H * a, B - H * b
        if t + d <= sh.t0:
            c.tw(f'tl.set("#{lv}",{{attr:{{y:{yb:.0f}}}}},{sh.t0:.3f});')
        elif t >= sh.t0 - .02:
            c.tw(f'tl.fromTo("#{lv}",{{attr:{{y:{ya:.0f}}}}},{{attr:{{y:{yb:.0f}}},duration:{d},ease:"power1.inOut",immediateRender:false}},{t:.3f});')
            c.mark(t)
    lev(t2 - .5, .8, 0, .5)
    lev(t4 - .4, .7, .5, .6)
    sh.add(f'<line x1="{X0 - W_ / 2 - 40}" y1="{B - H}" x2="{X0 + W_ / 2 + 60}" y2="{B - H}" stroke="{INK}" stroke-width="8" stroke-dasharray="18 14"/>')
    pen(c, sh, t0 + .4, "£400m limit", 1130, B - H + 40, 120)
    pen(c, sh, W(c, "September", t0) - .1, "September:", 820, B - H * .5 + 40, 110, INK, anchor="start")
    pen(c, sh, t2 - .1, "£200m", 1370, B - H * .5 + 40, 150, INK, anchor="start", sfx="scribble")
    pen(c, sh, tn, "16 November:", 820, B - H * .6 - 90, 110, RED, anchor="start")
    pen(c, sh, t4 - .1, "£240m", 1420, B - H * .6 - 90, 150, RED, anchor="start", sfx="scribble")


# "By the way, if you want more stories about the money behind the game," / "please like this video and subscribe to Football Telly."
def cta(c, sh, t0, t1):
    bg(sh, "wall")
    tl, ts = W(c, "like this video", t0), W(c, "subscribe to", t0)
    h = char(c, sh, 640, 1000, 1.5, HOST, 1, "rest", "smile", t0, t1, 20)
    h.pose(t0 + .4, "present")
    pen(c, sh, W(c, "money behind", t0) - .1, "the money behind the game", 1130, 200, 120)
    c.item(sh, rect(-220, -62, 440, 124, INK, 7, 62) + f'<path d="M-150 -4 L-128 -4 L-108 -44 Q-90 -44 -92 -22 L-94 -8 L-62 -8 Q-50 -4 -54 8 L-62 38 Q-66 46 -76 46 L-126 46 L-150 40 Z" fill="{WHITE}"/>' + T("LIKE", 60, 20, 60, WHITE), 1380, 430, 1, tl - .1, "pop", sfx="pop")
    c.item(sh, rect(-250, -62, 500, 124, RED, 7, 62) + T("SUBSCRIBE", 0, 20, 62, WHITE), 1380, 610, 1, ts - .1, "pop", sfx="ding")
    h.pose(tl, "point").mouth(ts, "grin").pose(ts + .6, "wave")
