"""Part 10: the drop. The Championship, the parachute gap and Leicester City."""
from bench import *
import places as PL

DISC = lambda n, h=150: disc(n, h)


def _cliff(sh, top=420, low=880, x=900):
    sh.add(f'<path d="M-20 1100 V{top} H{x} L{x + 30} {top + 120} L{x - 10} {top + 260} L{x + 20} {low} H1940 V1100 Z" fill="#B9A97F" {p.S}/><path d="M-20 {top} H{x} L{x + 8} {top + 34} H-20 Z" fill="#8DB183" {p.S}/><path d="M{x + 20} {low} H1940 V{low + 34} H{x + 20} Z" fill="#8DB183" {p.S}/>')


# "And the same system creates one of the most expensive drops in sport."
def drop_sport(c, sh, t0, t1):
    bg(sh, "sky")
    _cliff(sh)
    td = W(c, "drops", t0)
    c.item(sh, pl_badge(130), 300, 150, 1, None)
    c.item(sh, badge("efl", 130), 1640, 660, 1, t0 + .5, "pop")
    i = c.item(sh, gshield("#B8333B", 170), 1220, 770, 1, None)
    slide(c, i, t0 + .1, 1.6, -640, -460, -340, -460, ease="power1.inOut")
    c.tween(i, td - .3, .75, "translate(-340 -460)", "translate(0 0)", "power2.in")
    c.item(sh, bundle(5, 200), 300, 420, 1, None)


# "In the twenty twenty-four to twenty-five season, the 24 clubs in the Championship" / "earned £942 million between them."
def champ24(c, sh, t0, t1):
    bg(sh)
    tc, te = W(c, "24 clubs", t0), W(c, "£942", t0)
    printed(c, sh, t0 + .02, "CHAMPIONSHIP 2024–25", 960, 130, 48, "tag")
    for k in range(24):
        c.item(sh, gshield(GCOLS[k % 8], 104), 245 + (k % 12) * 130, 320 + (k // 12) * 170, 1, None if k == 0 else t0 + .3 + k * .1, "pop")
    pen(c, sh, te - .1, "£942 million", 960, 760, 180, INK, sfx="scribble")


# "That’s an average of around £39 million each."
def avg39(c, sh, t0, t1):
    bg(sh)
    sh.add(rect(330, 880, 1260, 14, INK, 0, 7))
    for k in range(5):
        c.item(sh, gshield(GCOLS[k], 150), 480 + k * 240, 420, 1, None)
        c.item(sh, bundle(4, 170), 480 + k * 240, 880, 1, t0 + .3 + k * .1, "up")
    printed(c, sh, W(c, "£39", t0) - .1, "£39 MILLION EACH", 960, 180, 64, "card")


# "Wolves’ central payment alone the following season was three times that."
def three_times(c, sh, t0, t1):
    bg(sh)
    tt = W(c, "three times", t0)
    sh.add(rect(330, 900, 1260, 14, INK, 0, 7))
    c.item(sh, gshield(GCOLS[1], 140), 640, 670, 1, None)
    c.item(sh, bundle(5, 260), 640, 900, 1, None)
    c.item(sh, disc("wolves", 170), 1280, 390 - 60, 1, t0 + .1, "pop")
    for k in range(3):
        c.item(sh, bundle(5, 260), 1280, 900 - k * 131, 1, (t0 + .4, tt - .1, tt + .25)[k], "drop")


# "Championship wages swallowed 96% of revenue."
def swallowed96(c, sh, t0, t1):
    bg(sh)
    sh.add(rect(430, 640, 1060, 200, EURO, 7, 14))
    ts = W(c, "swallowed", t0)
    i = c.uid("w96")
    w = 1060 * .96
    sh.add(f'<g transform="translate(430 640)"><g id="{i}">' + rect(0, 0, w, 200, RED, 7, 14) + "</g></g>")
    c.tw(f'tl.set("#{i}",{{attr:{{transform:"scale(0.02 1)"}}}},{sh.t0:.3f});tl.to("#{i}",{{attr:{{transform:"scale(1 1)"}},duration:1.0,ease:"power2.inOut"}},{ts - .4:.3f});')
    c.mark(ts - .4)
    printed(c, sh, t0 + .02, "CHAMPIONSHIP REVENUE", 960, 910, 46, "tag")
    printed(c, sh, ts + .55, "WAGES", 930, 740, 80, "card")
    pen(c, sh, W(c, "96%", t0) - .1, "96%", 960, 400, 210, RED, sfx="scribble")


# "Only three clubs made a profit."
def only3(c, sh, t0, t1):
    bg(sh)
    tt = W(c, "three", t0)
    for k in range(24):
        x, y = 320 + (k % 8) * 183, 290 + (k // 8) * 250
        on = k in (2, 13, 20)
        c.item(sh, gshield("#CFC4A6" if not on else MONEY, 130), x, y, 1, None)
        if on:
            c.item(sh, coin(46), x + 60, y - 50, 1, tt - .1 + (2, 13, 20).index(k) * .18, "pop")


# "To soften the fall, relegated clubs receive parachute payments for up to three years."
def chutes(c, sh, t0, t1):
    bg(sh, "sky")
    tp, ty = W(c, "parachute", t0), W(c, "three years.", t0)
    i = c.item(sh, parachute(1.15, (PURPLE, WHITE), f'<g transform="translate(0 0)">{gshield("#B8333B", 130)}</g>'), 700, 830, 1, None)
    slide(c, i, t0, t1 - t0 - .1, 0, -190, 0, -20, ease="none")
    for k in range(3):
        c.item(sh, sack("£", 1.15), 1170 + k * 220, 600, 1, tp - .1 + k * .3, "drop")
        c.item(sh, chip(f"YEAR {k + 1}", MUSTARD, 34, INK), 1170 + k * 220, 670, 1, ty - .5 + k * .2, "pop")


# "But those payments create a gap inside the Championship itself."
def gap_inside(c, sh, t0, t1):
    bg(sh)
    tg = W(c, "gap", t0)
    c.item(sh, badge("efl", 110), 960, 150, 1, None)
    sh.add(rect(330, 920, 1260, 14, INK, 0, 7))
    for x, n, col, ch in ((620, 13, "#B8333B", True), (1300, 5, "#2F5D9E", False)):
        c.item(sh, bundle(n, 260), x, 920, 1, None if x < 900 else t0 + .3, "up")
        c.item(sh, (parachute(.42, (PURPLE, WHITE)) if ch else "") + f'<g transform="translate(0 20)">{gshield(col, 120)}</g>', x, 920 - n * 26 - 100, 1, None if x < 900 else t0 + .3, "up")
    stroke(c, sh, tg - .1, "M960 520 V880 M930 556 L960 520 L990 556 M930 844 L960 880 L990 844", .5, BRICK, 11, 900)


# "A ten-year study published in 2026 found"
def study(c, sh, t0, t1):
    bg(sh, "desk")
    ic = "".join(rect(-150 + k * 84, 190 - h, 56, h, col, 5, 4) for k, (h, col) in enumerate(((60, WHITE), (110, WHITE), (170, WHITE), (240, MUSTARD))))
    c.item(sh, book("", 560, 740, INK2, T("TEN-YEAR", 16, -230, 72, WHITE) + T("STUDY", 16, -150, 72, WHITE) + f'<g transform="translate(16 40)">{ic}</g>'), 780, 540, 1, None, rot=-3)
    c.item(sh, calendar("", "2026", 1.15, INK2), 1420, 420, 1, W(c, "2026", t0) - .3, "drop")


# "that Championship clubs receiving parachute payments generated 2.8 times as much revenue as those without them,"
def rev28(c, sh, t0, t1):
    bg(sh)
    t2, tw = W(c, "2.8", t0), W(c, "as those", t0)
    sh.add(rect(330, 900, 1260, 14, INK, 0, 7))
    c.item(sh, parachute(.5, (PURPLE, WHITE), f'<g transform="translate(0 20)">{gshield("#B8333B", 190)}</g>'), 560, 380, 1, None)
    solid(c, sh, 560, 900, 260, 420, EURO, t2 - .8, "up")
    c.item(sh, gshield("#2F5D9E", 100), 1360, 660, 1, t0 + .9, "pop")
    solid(c, sh, 1360, 900, 260, 150, EURO, t0 + 1.1, "up")
    pen(c, sh, t2 - .1, "2.8x", 960, 560, 210, INK, sfx="scribble")


# "and were more than four times as likely to win promotion."
def promo4(c, sh, t0, t1):
    bg(sh)
    tf = W(c, "four", t0)
    c.item(sh, pl_badge(110), 960, 130, 1, None)
    sh.add(rect(330, 900, 1260, 14, INK, 0, 7))
    c.item(sh, parachute(.38, (PURPLE, WHITE), f'<g transform="translate(0 20)">{gshield("#B8333B", 250)}</g>'), 590, 790, 1, None)
    c.item(sh, gshield("#2F5D9E", 96), 1330, 790, 1, None)
    for k in range(4):
        c.item(sh, up(MONEY, .8), 440 + k * 100, 470, 1, tf - .3 + k * .14, "up")
    c.item(sh, up(MONEY, .8), 1330, 470, 1, tf - .3, "up")
    printed(c, sh, W(c, "promotion.", t0) - .2, "MORE THAN 4x AS LIKELY TO GO UP", 960, 985, 46, "tag")


# "Now look at Leicester City."
def look_leicester(c, sh, t0, t1):
    g = eu_map(c, sh, {"United Kingdom": UK_FILL}, [], ((-5.2, 51.4), (3.0, 54.2)), dx=-260)
    x, y = g["points"]["leicester"]
    c.item(sh, p.pin(BLUE_LC), x, y, 1.1, None)
    c.item(sh, disc("leicester", 330), 1450, 540, 1, W(c, "Leicester", t0) - .15, "pop")


BLUE_LC = "#1F4FA3"


# "In 2016, Leicester won the Premier League."
def won2016(c, sh, t0, t1):
    bg(sh, "cork")
    pic(c, sh, t0 - 1, "leicester_trophy", "Leicester City, 2016", 800, 540, 860, 620, -2)
    c.item(sh, disc("leicester", 230), 1540, 380, 1, W(c, "Leicester", t0) - .1, "pop")
    c.item(sh, calendar("", "2016", .95, BLUE_LC), 1540, 720, 1, t0 + .3, "drop")


# "Ten years later, after two successive relegations, they found themselves in League One."
def two_falls(c, sh, t0, t1):
    bg(sh, "sky")
    tr, tl = W(c, "successive", t0), W(c, "League One.", t0)
    pts = ((420, 380, "PREMIER LEAGUE", PURPLE, WHITE), (960, 620, "CHAMPIONSHIP", INK2, WHITE), (1500, 860, "LEAGUE ONE", BRICK, WHITE))
    for x, y, n, col, ink in pts:
        sh.add(rect(x - 260, y, 520, 1100 - y, col, 6, 0) + T(n, x, y + 92, 48, ink))
    i = c.item(sh, disc("leicester", 190), 1500, 741, 1, None)
    c.tween(i, t0 + .02, .05, "translate(-1080 -480)", "translate(-1080 -480)", "none")
    c.tween(i, tr - .5, .6, "translate(-1080 -480)", "translate(-540 -240)", "power2.in")
    c.tween(i, tl - .5, .6, "translate(-540 -240)", "translate(0 0)", "power2.in")


# "Yet they were still reportedly entitled to around £35 million in Premier League parachute payments."
def still35(c, sh, t0, t1):
    bg(sh, "sky")
    tp, tl = W(c, "£35", t0), W(c, "Premier", t0)
    i = c.item(sh, parachute(1.25, (PURPLE, WHITE), f'<g transform="translate(0 10)">{disc("leicester", 150)}</g>'), 560, 860, 1, None)
    slide(c, i, t0, t1 - t0 - .1, 0, -130, 0, 0, ease="none")
    pen(c, sh, tp - .1, "£35 million", 1330, 480, 170, INK, sfx="scribble")
    c.item(sh, pl_badge(120), 1330, 730, 1, tl - .1, "pop")


# "The extraordinary thing?"
def extraordinary(c, sh, t0, t1):
    bg(sh, "wall")
    h = char(c, sh, 760, 1000, 1.5, HOST, 1, "think", "flat", t0, t1, 20)
    c.item(sh, disc("leicester", 260), 1330, 480, 1, None)


# "According to football finance expert Kieran Maguire,"
def maguire(c, sh, t0, t1):
    bg(sh, "desk")
    tm = W(c, "Kieran", t0)
    if PH("maguire"):
        pic(c, sh, t0 + .02, "maguire", "Kieran Maguire", 620, 520, 560, 600, -2)
        printed(c, sh, W(c, "football finance", t0) - .1, "FOOTBALL FINANCE EXPERT", 1400, 520, 44, "card")
        return
    calc = rect(-150, -220, 300, 440, INK2, 6, 22) + rect(-118, -186, 236, 90, "#DCE8D4", 5, 8) + T("£", 86, -122, 64) + "".join(rect(-112 + (k % 4) * 60, -66 + (k // 4) * 66, 46, 50, CREAM if k % 4 < 3 else MUSTARD, 4, 8) for k in range(16))
    c.item(sh, calc, 420, 540, 1.15, None, rot=-6)
    c.item(sh, rect(-470, -160, 940, 320, WHITE, 7, 14) + rect(-470, -160, 26, 320, INK2, 0) + T("KIERAN MAGUIRE", 14, -2, 88) + T("FOOTBALL FINANCE EXPERT", 14, 84, 46, INK2), 1220, 540, 1, tm - .25, "up", rot=2)


# "Leicester had already borrowed against those payments in January 2026."
def borrowed(c, sh, t0, t1):
    bg(sh, "wall")
    tb, tj = W(c, "borrowed", t0), W(c, "January", t0)
    b = char(c, sh, 1430, 1130, 1.4, BANKER, -1, "rest", "flat", t0, t1, 2)
    a = char(c, sh, 420, 1000, 1.4, dict(SMALL, **C.executive("blue" if "blue" in getattr(C, "SUITS", {}) else "navy", tie=WHITE, pocket=WHITE)), 1, "rest", "flat", t0, t1, 1)
    sh.add(desk(1200, 800, 900))
    c.item(sh, disc("leicester", 140), 420, 165, 1, None)
    s1 = c.item(sh, folder("PARACHUTE", PURPLE, 280, 190).replace(f'fill="{INK}"', f'fill="{WHITE}"'), 1180, 712, 1, None)
    slide(c, s1, tb - .5, .7, -520, 40, 0, 0)
    s2 = c.item(sh, bundle(3, 190), 900, 800, 1, tb + .5, "drop")
    c.item(sh, calendar("JANUARY", "2026", .95), 960, 260, 1, tj - .2, "drop")
    a.pose(tb - .5, "present")


# "He estimated that the club would receive only around £2 million in fresh broadcasting cash" / "during its League One campaign."
def fresh2(c, sh, t0, t1):
    bg(sh)
    t2, tl = W(c, "£2", t0), W(c, "League One", t0)
    sh.add(rect(330, 900, 1260, 14, INK, 0, 7))
    ghost = f'<g opacity=".28">{bundle(17, 280)}</g>'
    c.item(sh, ghost, 620, 900, 1, None)
    c.item(sh, bundle(1, 280), 1280, 900, 1, t2 - .4, "drop")
    printed(c, sh, t0 + .3, "£35 MILLION", 620, 980, 48, "plain")
    pen(c, sh, t2 - .1, "£2 million", 1280, 640, 180, RED, sfx="scribble")
    c.item(sh, disc("leicester", 170), 1280, 330, 1, t0 + .8, "pop")
    printed(c, sh, tl - .1, "LEAGUE ONE", 1280, 980, 48, "tag")


# "The financial cushion designed to soften Leicester’s fall"
def _cushion(s=1.0):
    return f'<g transform="scale({s})"><path d="M-330 -150 Q-300 -190 -240 -176 Q0 -210 240 -176 Q300 -190 330 -150 Q310 -90 330 -30 Q300 10 240 -4 Q0 26 -240 -4 Q-300 10 -330 -30 Q-310 -90 -330 -150 Z" fill="#B9A3C9" {p.S} stroke-width="7"/>' + T("£", 0, -48, 120) + "</g>"


def cushion(c, sh, t0, t1):
    bg(sh, "sky")
    tl = W(c, "Leicester’s", t0)
    c.item(sh, _cushion(1.05), 960, 960, 1, None)
    i = c.item(sh, disc("leicester", 190), 960, 460, 1, t0 + .1, "fade", d=.15)
    slide(c, i, t0 + .1, t1 - t0 - .2, 0, -500, 0, 0, ease="none")


# "had effectively been committed before the club even landed."
def cushion_gone(c, sh, t0, t1):
    bg(sh, "sky")
    te = W(c, "landed.", t0)
    b = char(c, sh, 1560, 1000, 1.3, BANKER, 1, "rest", "smile", t0, t1, 2)
    q = c.item(sh, _cushion(1.05), 1500, 960, 1, None)
    c.tween(q, t0 + .1, .9, "translate(-540 0)", "translate(0 0)", "power2.inOut")
    i = c.item(sh, disc("leicester", 190), 960, 900, 1, None)
    c.tween(i, t0 + .02, max(.6, te - t0 - .1), "translate(0 -440)", "translate(0 0)", "power2.in")
    for a in (-1, 1):
        stroke(c, sh, te + .02, f"M{960 + a * 120} 950 L{960 + a * 190} 900 M{960 + a * 130} 985 L{960 + a * 220} 975", .15, INK, 9, 200)
