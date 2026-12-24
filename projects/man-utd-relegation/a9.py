"""Part 9: new rules, a second season, the stadium, the owners."""
from bench import *
from a3 import _chute, _clouds


# "There are new rules to think about, too."
def new_rules(c, sh, t0, t1):
    bg(sh, "desk")
    c.item(sh, book("SPENDING RULES", 480, 620, NAVY, f'<g transform="translate(14 -60)">{badge("efl", 210)}</g>'), 660, 540, 1, t0 + .05, "up", rot=-4)
    pen(c, sh, W(c, "new rules", t0), "new rules", 1390, 580, 190, CREAM)


def _two(sh, k=None, f=(1, 1)):
    sh.add(rect(420, 880, 1080, 12, INK, 0, 6))


# "From the 2026–27 season, the Championship introduced rules linking squad spending" / "to 85% of relevant club revenue,"
# "with adjustments for transfer payments and receipts, and limited additional funding from owners."
def rule85(c, sh, t0, t1):
    bg(sh)
    t8, ta, to = W(c, "85%", t0), W(c, "transfer payments", t0), W(c, "additional", t0)
    _two(sh)
    c.item(sh, badge("efl", 150), 210, 220, 1, t0 + .1, "pop")
    c.item(sh, rect(-150, -560, 300, 560, MONEY, 6, 6), 660, 880, 1, W(c, "revenue,", t0) - .4, "up")
    c.item(sh, rect(-150, -476, 300, 476, MUSTARD, 6, 6), 1220, 880, 1, W(c, "squad", t0) - .1, "up")
    pen(c, sh, t0 + .7, "from 2026–27", 660, 220, 110)
    pen(c, sh, W(c, "squad", t0) + .3, "squad", 1220, 1000, 130)
    pen(c, sh, W(c, "revenue,", t0) - .1, "income", 660, 1000, 130)
    pen(c, sh, t8 - .1, "85%", 1220, 350, 210, RED, sfx="scribble")
    pen(c, sh, ta, "± transfers", 1650, 560, 104)
    pen(c, sh, to, "+ a little", 1650, 690, 104)
    pen(c, sh, W(c, "from owners.", t0), "from owners", 1650, 800, 96, pencil=False)


# "So when United’s income falls," / "their ability to keep spending at Premier League levels could fall with it."
def both_fall(c, sh, t0, t1):
    bg(sh)
    ti, tf = W(c, "income falls,", t0), W(c, "fall with", t0)
    _two(sh)
    for x, h, col, t in ((660, 560, MONEY, ti), (1220, 476, MUSTARD, tf)):
        k = c.uid("bf")
        sh.add(f'<g transform="translate({x} 880)"><g id="{k}" transform="scale(1 1)">{rect(-150, -h, 300, h, col, 6, 6)}</g></g>')
        c.tw(f'tl.fromTo("#{k}",{{attr:{{transform:"scale(1 1)"}}}},{{attr:{{transform:"scale(1 .55)"}},duration:.7,ease:"power2.in",immediateRender:false}},{t:.3f});')
        c.mark(t)
    pen(c, sh, t0 - .5, "income", 660, 1000, 130)
    pen(c, sh, t0 - .5, "squad", 1220, 1000, 130)
    arrow(c, sh, ti + .1, 660, 240, 660, 480, RED, 0, 14)
    arrow(c, sh, tf + .1, 1220, 320, 1220, 540, RED, 0, 14)
    pen(c, sh, tf + .3, "both fall", 1580, 420, 116, RED)


# "That means player sales can help United with football’s spending rules," / "even though the profits don’t count towards the lenders’ test."
def two_tests(c, sh, t0, t1):
    bg(sh)
    tr, tl = W(c, "spending rules,", t0), W(c, "lenders’ test.", t0)
    c.item(sh, shirt(RED, f'<g transform="translate(26 -34)">{crest("manutd", 36)}</g>', 1.7), 330, 540, 1, t0 + .1, "pop")
    arrow(c, sh, tr - .6, 550, 480, 760, 330, INK, 20, 13)
    arrow(c, sh, tl - .8, 550, 600, 760, 750, INK, -20, 13)
    c.item(sh, badge("efl", 170), 900, 300, 1, tr - .3, "pop")
    c.item(sh, bank_front(.5), 900, 860, 1, tl - .5, "pop")
    pen(c, sh, tr - .1, "spending rules", 1335, 330, 104)
    c.item(sh, p.tick(56), 1735, 300, 1, tr + .5, "pop")
    pen(c, sh, tl - .2, "lenders’ test", 1335, 790, 104, RED)
    c.item(sh, cross(74), 1735, 760, 1, tl + .3, "pop")


# "Now put all of that into a second season."
def second(c, sh, t0, t1):
    bg(sh)
    ts = W(c, "second season.", t0)
    c.item(sh, p.calendar("SEASON", "", 420, 400, INK2) + T("1", 0, 130, 210), 620, 480, 1, None)
    i = c.item(sh, p.calendar("SEASON", "", 420, 400, RED) + T("2", 0, 130, 210), 1300, 480, 1, ts - .3, "right")
    arrow(c, sh, ts - .5, 850, 480, 1060, 480, INK, 0, 14, .3)
    pen(c, sh, ts, "still down", 1300, 860, 160, RED)


# "The parachute shrinks."
def chute_small(c, sh, t0, t1):
    _clouds(sh)
    ts = W(c, "shrinks.", t0)
    k = c.uid("cs")
    sh.add(f'<g transform="translate(700 720)"><g id="{k}" transform="scale(1)"><g transform="translate(0 -300)">{_chute(.9, "£")}</g></g></g>' + f'<g transform="translate(700 800)">{crest("manutd", 170, True)}</g>')
    c.tw(f'tl.fromTo("#{k}",{{attr:{{transform:"scale(1)"}}}},{{attr:{{transform:"scale(.5)"}},duration:.6,ease:"power2.inOut",immediateRender:false}},{ts - .2:.3f});')
    c.mark(ts - .2)
    pen(c, sh, ts, "less help", 1450, 520, 160, RED)


# "The spending limit could shrink with the income." / "Adidas could already have given notice…" / "And that lending exemption couldn’t be relied on two years running."
def list2(c, sh, t0, t1):
    bg(sh)
    tl, ta, te = W(c, "limit", t0), W(c, "notice", t0), W(c, "exemption", t0)
    s_ = rect(-846, -404, 1720, 840, INK, 0, 10, .15) + rect(-860, -420, 1720, 840, WHITE, 6, 10) + T("SEASON 2", 0, -300, 72) + rect(-760, -256, 1520, 8, INK, 0)
    c.item(sh, s_, 960, 540, 1, None)
    rows = ((t0 + .1, tl, notes_stack(3, 130), 40, "lower limit"), (W(c, "Adidas", t0) - .1, ta, crest("adidas", 96, True), 0, "Adidas gone?"), (W(c, "lending", t0) - .1, te, ticket("", 200, 110, MUSTARD), 0, "no exemption"))
    for k, (ti, tw, svg, dy, txt) in enumerate(rows):
        y = 430 + k * 190
        c.item(sh, svg, 330, y + dy - 10, 1, ti, "pop")
        pen(c, sh, tw - .1, txt, 520, y + 30, 130, RED, anchor="start", surface="cream")
        c.item(sh, cross(66), 1650, y - 10, 1, tw + .8, "pop")


# "So if United failed at the first attempt," / "they wouldn’t necessarily get another one under the same financial conditions."
def hurdles(c, sh, t0, t1):
    bg(sh, "grass", horizon=860)
    ta, ts = W(c, "first attempt,", t0), W(c, "same financial", t0)
    hur = lambda h: rect(-130, -h, 20, h, INK, 0, 4) + rect(110, -h, 20, h, INK, 0, 4) + rect(-150, -h - 10, 300, 56, WHITE, 6, 8) + "".join(rect(-150 + q * 100, -h - 10, 50, 56, RED, 0) for q in range(3)) + rect(-150, -h - 10, 300, 56, "none", 6, 8)
    c.item(sh, hur(230), 860, 960, 1, None)
    c.item(sh, hur(560), 1480, 960, 1, W(c, "another", t0) - .4, "up")
    u = player(c, sh, "united", 330, 960, 1.15, 1, "rest", "flat", 10, 0, t0, t1, 9)
    u.look_at(W(c, "another", t0), .9, -.4).feel(W(c, "another", t0) + .2, "worried")
    pen(c, sh, ta, "1st try", 860, 620, 140)
    pen(c, sh, W(c, "another", t0) + .2, "2nd try", 1480, 290, 140, RED)
    pen(c, sh, ts, "much harder", 560, 250, 150, RED)


# "And the pressure wouldn’t stop at the football team." / "United have announced plans for a new 100,000-seat stadium,"
# "estimated at around £2 billion and, they say, privately financed."
def blueprint(c, sh, t0, t1):
    bg(sh, "desk")
    t1_, t2 = W(c, "100,000-seat", t0), W(c, "£2", t0)
    W_, H = 1000, 660
    g = "".join(f'<line x1="{x}" y1="{-H / 2}" x2="{x}" y2="{H / 2}" stroke="#5F87A8" stroke-width="2"/>' for x in range(-450, 500, 50)) + "".join(f'<line x1="{-W_ / 2}" y1="{y}" x2="{W_ / 2}" y2="{y}" stroke="#5F87A8" stroke-width="2"/>' for y in range(-300, 330, 50))
    line = f'fill="none" stroke="{WHITE}" stroke-width="8" stroke-linejoin="round" stroke-linecap="round"'
    st = f'<path d="M-360 190 V20 Q0 -70 360 20 V190 Z" {line}/><path d="M-400 20 Q0 -110 400 20 L330 -120 M-400 20 L-330 -120" {line}/><path d="M-330 -120 L0 -250 L330 -120" {line}/><path d="M0 -250 V-66 M-200 -172 V-34 M200 -172 V-34" {line} stroke-width="5"/>' + "".join(f'<rect x="{x}" y="110" width="44" height="80" {line}/>' for x in range(-320, 300, 86))
    c.item(sh, rect(-W_ / 2 + 14, -H / 2 + 16, W_, H, INK, 0, 6, .16) + rect(-W_ / 2, -H / 2, W_, H, "#2F5F86", 6, 6) + g + st, 640, 540, 1, t0 + .15, "up", rot=-2)
    pen(c, sh, t1_ - .1, "100,000", 1530, 380, 170, CREAM, sfx="scribble")
    pen(c, sh, W(c, "stadium,", t0) - .1, "seats", 1530, 510, 130, CREAM, pencil=False)
    pen(c, sh, t2 - .1, "£2 billion", 1510, 730, 146, CREAM, sfx="scribble")
    pen(c, sh, W(c, "privately", t0) - .1, "private money", 1510, 870, 100, CREAM)


# "They’ve secured most of the land, but the funding isn’t yet in place."
def land(c, sh, t0, t1):
    bg(sh)
    tl, tf = W(c, "most of", t0), W(c, "funding", t0)
    for k in range(9):
        x, y = 290 + (k % 3) * 220, 260 + (k // 3) * 190
        got = k != 5
        c.item(sh, rect(-100, -85, 200, 170, "#A9C79A" if got else LAND, 6, 8) if got else rect(-100, -85, 200, 170, LAND, 5, 8).replace(p.S, p.S + ' stroke-dasharray="16 12"'), x, y, 1, t0 + .05 + k * .05, "pop")
        if got:
            c.item(sh, p.tick(44), x, y, 1, tl + k * .06, "pop")
    pen(c, sh, tl + .1, "land", 510, 930, 160)
    c.item(sh, f'<g opacity=".45">{sack("", 2.6)}</g>', 1370, 700, 1, tf - .3, "pop")
    c.item(sh, p.question(190), 1370, 560, 1, tf, "pop")
    pen(c, sh, tf + .1, "funding?", 1370, 930, 160, RED)


# "Relegation wouldn’t automatically cancel the project." / "But raising billions is a very different conversation" / "when the club that will play there earns Championship revenue."
def conversation(c, sh, t0, t1):
    bg(sh, "wall")
    tb, td, tc = W(c, "raising billions", t0), W(c, "different", t0), W(c, "Championship", t0)
    a = char(c, sh, 340, 1000, 1.4, CHIEF, 1, "rest", "smile", t0, t1, 10)
    b = char(c, sh, 1580, 1000, 1.4, BANKER2, -1, "rest", "flat", t0, t1, 11)
    sh.add(rect(620, 780, 680, 40, DARKWOOD, 6, 8) + rect(680, 820, 40, 260, DARKWOOD, 5) + rect(1200, 820, 40, 260, DARKWOOD, 5))
    c.item(sh, stadium_ot(480), 960, 780, 1, None)
    a.pose(tb - .3, "present").look_at(tb, .9, 0)
    b.look_at(tb, -.8, .1).pose(td, "think").shake_head(tc + .3)
    a.feel(tc + .4, "worried")
    pen(c, sh, W(c, "wouldn’t", t0) + .1, "not cancelled", 560, 200, 124)
    c.item(sh, badge("efl", 150), 960, 420, 1, tc - .2, "drop")
    pen(c, sh, td, "a harder sell", 1400, 200, 124, RED)


# "Then there are the owners. The Glazer family still control the club," / "while Sir Jim Ratcliffe’s INEOS owns around 29% and runs the football side."
def owners(c, sh, t0, t1):
    bg(sh, "cork")
    tg, tj, t29 = W(c, "Glazer", t0), W(c, "Sir Jim", t0), W(c, "29%", t0)
    c.item(sh, f'<circle r="262" fill="{WHITE}" {p.S} stroke-width="6"/>', 560, 560, 1, t0 + .1, "pop")
    pie(c, sh, 560, 560, 240, (.71, .29), ("#D9CBAA", RED), [tg - .2, t29 - .3])
    pen(c, sh, tg, "Glazers: control", 560, 210, 120, INK)
    pic(c, sh, tj - .1, "ratcliffe", "Sir Jim Ratcliffe", 1400, 440, 460, 520, 3)
    pen(c, sh, t29 - .1, "INEOS: 29%", 1400, 890, 140, INK, sfx="scribble")
    pen(c, sh, W(c, "runs the", t0), "runs the football", 1400, 1010, 100, INK)


# "Fresh investment, new borrowing or a change in priorities are all possible," / "and each would cost someone something."
def options(c, sh, t0, t1):
    bg(sh)
    ts = (W(c, "Fresh", t0) + .1, W(c, "new borrowing", t0), W(c, "a change", t0))
    tc = W(c, "cost someone", t0)
    plan = rect(-90, -115, 180, 230, WHITE, 6, 10) + "".join(rect(-60, y, 80, 14, INK2, 0, 7, .4) + f'<path d="M36 {y + 4} l12 12 l24 -26" fill="none" stroke="{MONEY}" stroke-width="9" stroke-linecap="round"/>' for y in (-70, -10, 50))
    for k, (svg, y, txt) in enumerate(((sack("£", 1.5), 560, "new money"), (bank_front(.55), 560, "new loan"), (plan, 445, "new plan"))):
        x = 360 + k * 600
        c.item(sh, svg, x, y, 1, ts[k], "pop")
        pen(c, sh, ts[k] + .15, txt, x, 720, 130)
    pen(c, sh, tc - .1, "someone pays", 960, 930, 170, RED)
