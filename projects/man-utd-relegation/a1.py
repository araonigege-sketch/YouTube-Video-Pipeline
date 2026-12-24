"""Part 1, the hook: the Adidas deal and its clause, bottom at Christmas, the second agreement."""
from bench import *
from places import xmas_tree, sofa, tvset


def table_tv(w, h, k=1.0):
    """The bottom of the table, readable across a room: 20 is United."""
    rows = [("17", INK2), ("18", INK2), ("19", INK2)]
    o = rect(-w / 2, -h / 2, w, h, "#F6F1E2", 0, 6)
    rh = h / 4.4
    for q, (n, cc) in enumerate(rows):
        y = -h / 2 + rh * (.55 + q)
        o += T(n, -w / 2 + rh * .5, y + rh * .17, rh * .46, INK2) + f'<g transform="translate({-w / 2 + rh * 1.2} {y})">{shield(["#8FB0B8", MUSTARD, "#9DB07C"][q], rh * .5)}</g>' + rect(-w / 2 + rh * 1.65, y - rh * .12, w * .42, rh * .24, INK2, 0, 8, .3)
    y = -h / 2 + rh * 3.7
    o += rect(-w / 2 + 6, y - rh * .52, w - 12, rh * 1.04, RED, 4, 8) + T("20", -w / 2 + rh * .5, y + rh * .19, rh * .5, WHITE) + f'<g transform="translate({-w / 2 + rh * 1.35} {y})"><circle r="{rh * .44}" fill="{WHITE}"/>{crest("manutd", rh * .68)}</g>' + T("MAN UNITED", rh * .75, y + rh * .19, rh * .5, WHITE)
    return o


# "In 2023, Manchester United signed"
def signing(c, sh, t0, t1):
    bg(sh, "wall")
    c.item(sh, crest("manutd", 150, True), 560, 250, 1, None)
    a = char(c, sh, 560, 1000, 1.35, CHIEF, 1, "rest", "smile", t0, t1, 1)
    b = char(c, sh, 1360, 1000, 1.35, ADI, -1, "rest", "smile", t0, t1, 2)
    c.item(sh, crest("adidas", 90, True), 1360, 250, 1, W(c, "Manchester", t0) - .2, "pop")
    sh.add(desk(960, 720, 520, DARKWOOD, "#A97F55"))
    c.item(sh, sheet(190, 120, "", 3, seal=RED), 960, 664, 1, None)
    ts = W(c, "signed", t0)
    a.pose(ts - .25, "point").look_at(ts - .3, .7, .4)
    b.nod(ts, 2)
    pen(c, sh, t0 + .25, "2023", 960, 230, 150, sfx="scribble")


# "a 10-year contract extension with Adidas,"
def ten_shirts(c, sh, t0, t1):
    bg(sh)
    ta = W(c, "Adidas,", t0)
    line = 'M90 330 Q960 420 1830 330'
    sh.add(f'<path d="{line}" fill="none" {p.S} stroke-width="5"/>')
    for k in range(10):
        x = 175 + k * 175
        y = 330 + 45 * (1 - ((x - 960) / 870) ** 2)
        c.item(sh, shirt(RED, f'<g transform="translate(0 -14)">{crest("adidas", 26)}</g>' if False else "", .92) + rect(-34, -104, 12, 30, WOOD, 3, 3) + rect(22, -104, 12, 30, WOOD, 3, 3), x, y + 92, 1, t0 + .1 + k * .09, "pop")
    pen(c, sh, W(c, "10-year", t0) + .1, "10 years", 800, 790, 170, sfx=None)
    c.item(sh, crest("adidas", 100, True), 1330, 745, 1, ta - .1, "pop")


# "guaranteeing the club a minimum of £900 million," / "subject to certain adjustments."
def cheque_900(c, sh, t0, t1):
    bg(sh, "desk")
    cheque(c, sh, t0 + .05, "MAN UNITED", "900 million", 960, 470, 1.25, "10 years, minimum", "ADIDAS", W(c, "£900", t0) - .1, how="left")
    ts = W(c, "subject to", t0)
    pen(c, sh, ts + .1, "* subject to adjustments", 960, 930, 92, CREAM)


# "But buried inside that agreement is a rather interesting clause."
def clause(c, sh, t0, t1):
    bg(sh, "desk")
    svg, ys = big_sheet(700, 900, 11, "AGREEMENT")
    c.item(sh, svg, 960, 560, 1, t0 + .02, "up")
    ti = W(c, "interesting", t0)
    y = 560 + ys[7]
    c.item(sh, rect(-290, -22, 580, 44, MUSTARD, 0, 10, .8), 960, y, 1, ti - .1, "fade")
    m = c.item(sh, p.magnifier(120), 960, 540, 1, t0 + .5, "pop")
    move(c, m, t0 + .9, ti - t0 - 1.0, -120, -260, 0, y - 540)
    arrow(c, sh, ti + .15, 1560, 420, 1330, y - 20, RED, 40)
    pen(c, sh, ti + .3, "this one", 1600, 370, 110, CREAM)


# "If Manchester United ever find themselves playing outside the Premier League,"
def outside(c, sh, t0, t1):
    bg(sh)
    to = W(c, "outside", t0)
    for x, y, col in ((960, 430, INK), (960, 900, INK2)):
        sh.add(rect(x - 620, y, 1240, 30, col, 5, 8))
    c.item(sh, badge("premierleague", 130), 520, 350, 1, None)
    c.item(sh, badge("efl", 170), 520, 800, 1, None)
    i = c.item(sh, crest("manutd", 190, True), 960, 290, 1, None)
    c.tween(i, t0 + .3, to - t0 - .3, "translate(0 0) scale(1)", "translate(430 0) scale(1)", "power1.inOut")
    c.tween(i, to, .75, "translate(430 0) scale(1)", "translate(430 470) scale(1)", "bounce.out")
    c.sfx_at(to + .3, "thud")


# "Adidas can cut its annual payments by 50%."
def cut_half(c, sh, t0, t1):
    bg(sh)
    th = W(c, "cut", t0)
    n = note(1000, 440, f'<g transform="translate(0 0)">{crest("adidas", 84)}</g>')
    halves(c, sh, 960, 420, 1000, 440, n, th + .35)
    sc = c.item(sh, scissors(1.5), 960, 60, 1, t0 + .05, "drop", rot=90)
    c.tween(sc, th - .1, .5, "translate(0 0) scale(1)", "translate(480 0) scale(1)")
    c.hide(sc, th + .5, .2)
    pen(c, sh, W(c, "50%.", t0) - .1, "−50%", 1230, 480, 230, RED, sfx="scribble")


# "It can even terminate the entire agreement by giving one full season’s notice."
def notice(c, sh, t0, t1):
    bg(sh, "wall")
    ch = char(c, sh, 1330, 1000, 1.35, CHIEF, -1, "rest", "flat", t0, t1, 3)
    a = char(c, sh, 560, 1000, 1.35, ADI, 1, "rest", "flat", t0, t1, 4)
    tt = W(c, "terminate", t0)
    a.pose(tt - .4, "present")
    hx, hy = hand_xy(560, 1000, 1.35, "present")
    e = c.item(sh, envelope(230, 150, f'<g transform="translate(0 28)">{crest("adidas", 44)}</g>'), hx + 70, hy, 1, tt - .25, "pop")
    slide(c, e, tt + .5, .7, 0, 0, 1115 - hx - 70, 0)
    ch.pose(tt + .9, "shrug").feel(tt + .9, "worried")
    pen(c, sh, W(c, "one full", t0), "1 season’s notice", 960, 250, 140, RED)


# "When United signed that deal, they hadn’t been relegated in nearly 50 years."
def fifty_years(c, sh, t0, t1):
    bg(sh)
    tr, tn = W(c, "relegated", t0), W(c, "nearly", t0)
    stroke(c, sh, t0 + .15, "M230 640 Q900 622 1690 640", 1.2, INK, 10, 1600)
    c.item(sh, p.calendar("1974", "", 230, 200, INK2) + f'<path d="M0 -10 V50 M-26 26 L0 54 L26 26" fill="none" stroke="{BRICK}" stroke-width="14" stroke-linecap="round"/>', 270, 480, 1, tr - .3, "pop")
    c.item(sh, p.calendar("2023", "", 230, 200, RED) + f'<g transform="translate(0 34)">{crest("adidas", 46)}</g>', 1650, 480, 1, t0 + .3, "pop")
    for k in range(6):
        c.item(sh, f'<g transform="scale(.62)">{Y.trophy("big", [MUSTARD, "#C9D2D4"][k % 2])}</g>', 520 + k * 178, 620, 1, tr + .1 + k * .1, "pop")
    pen(c, sh, tn - .1, "nearly 50 years", 960, 860, 170, sfx="scribble")


# "That clause probably seemed like a formality."
def formality(c, sh, t0, t1):
    bg(sh, "wall")
    a = char(c, sh, 720, 1000, 1.4, CHIEF, 1, "relaxed", "grin", t0, t1, 5)
    b = char(c, sh, 1200, 1000, 1.4, ADI, -1, "relaxed", "grin", t0, t1, 6)
    tf = W(c, "formality.", t0)
    sheet_ = c.item(sh, sheet(150, 190, "", 5, seal=RED), 960, 640, 1, None)
    a.pose(t0 + .4, "shake")
    b.pose(t0 + .4, "shake")
    slide(c, sheet_, t0 + .3, .5, 0, 0, 0, -330)
    a.nod(t0 + 1.0, 2)
    pen(c, sh, tf - .15, "just a formality", 960, 160, 100)


# "Then, on 20 December 2026," / "United lost 3–2 at Arsenal,"
def to_arsenal(c, sh, t0, t1):
    ta, tl = W(c, "Arsenal,", t0), W(c, "lost", t0)
    g = uk_map(c, sh, [("manchester", "london")])
    mx, my = g["points"]["manchester"]
    lx, ly = g["points"]["london"]
    c.item(sh, p.calendar("DECEMBER", "20", 330, 300, RED), 1520, 270, 1, t0 + .15, "drop")
    c.item(sh, crest("manutd", 100, True), mx, my, 1, None)
    route(c, sh, g, "manchester-london", t0 + .6, 1.0)
    c.item(sh, crest("arsenal", 110, True), lx, ly, 1, tl - .1, "pop")
    pen(c, sh, tl + .15, "Arsenal 3–2", 1530, 610, 128, RED, sfx="scribble")


# "leaving them with 11 points from 16 games."
def eleven(c, sh, t0, t1):
    bg(sh)
    t16 = W(c, "16", t0)
    for k in range(16):
        c.item(sh, p.football(62), 330 + (k % 8) * 180, 330 + (k // 8) * 180, 1, t0 + .1 + k * .07, "pop")
    pen(c, sh, W(c, "11", t0) - .05, "11 points", 700, 790, 190, RED, sfx="scribble")
    pen(c, sh, t16, "16 games", 1330, 790, 120)


# "That result means the Red Devils are firmly rooted to the bottom"
def rooted(c, sh, t0, t1):
    bg(sh)
    tr = W(c, "firmly", t0)
    sh.add(rect(1000, 50, 560, 980, WHITE, 6, 12))
    for k in range(19):
        y = 76 + k * 46
        sh.add(T(str(k + 1), 1052, y + 28, 28, INK2) + rect(1096, y + 6, 26, 28, [SKY, MUSTARD, "#8FB0B8", "#9DB07C", "#C9A47A"][k % 5], 3, 5) + rect(1144, y + 12, [250, 200, 290, 220][k % 4], 16, INK2, 0, 8, .28) + rect(1486, y + 12, 40, 16, INK2, 0, 8, .45))
    sh.add(rect(1000, 950, 560, 80, "#F1C9BE", 6, 12) + T("20", 1056, 1006, 44, RED))
    i = c.item(sh, crest("manutd", 104, True), 1260, 990, 1, None)
    c.tween(i, t0 + .1, max(.8, tr - t0), "translate(0 -900) scale(1)", "translate(0 0) scale(1)", "bounce.out")
    c.sfx_at(tr - .1, "thud")
    pen(c, sh, W(c, "bottom", t0) - .1, "bottom", 560, 900, 200, RED)


def _room(sh):
    sh.surface = "wall"
    sh.add(rect(0, 0, 1920, 860, "#EADBC2", 0) + rect(0, 860, 1920, 220, "#C08A72", 0) + f'<line x1="0" y1="860" x2="1920" y2="860" {p.S} stroke-width="5"/>')


# "of the Premier League table at Christmas."
def xmas(c, sh, t0, t1):
    _room(sh)
    b, f = sofa(480, 1090, 700)
    sh.add(xmas_tree(1050, 1000, .95) + b)
    g = char(c, sh, 270, 1090, 1.12, GRANDAD, 1, "rest", "flat", t0, t1, 41)
    d = char(c, sh, 490, 1090, 1.2, DAD, 1, "rest", "flat", t0, t1, 42)
    k_ = char(c, sh, 700, 1070, .9, KID, 1, "rest", "flat", t0, t1, 43)
    sh.add(f + tvset(1530, 470, 540, 360, table_tv(540, 360)))
    for ch, m in ((g, "sad"), (d, "shocked"), (k_, "sad")):
        ch.look_at(t0 + .1, .9, -.2).feel(t0 + .4, m)
    d.pose(t0 + .8, "facepalm")
    g.shake_head(t0 + .9, 3)


# "The first time in 90 years."
def ninety(c, sh, t0, t1):
    _room(sh)
    b, f = sofa(700, 1090, 760)
    sh.add(xmas_tree(1640, 1000, 1.15) + b)
    g = char(c, sh, 540, 1090, 1.25, GRANDAD, 1, "rest", "o", t0, t1, 44, brows="up")
    k_ = char(c, sh, 880, 1080, 1.0, KID, -1, "rest", "o", t0, t1, 45)
    sh.add(f)
    k_.look_at(t0 + .1, -.8, -.3)
    g.shake_head(t0 + .4, 3).pose(t0 + .3, "present")
    pen(c, sh, t0 + .25, "first time in", 1190, 300, 110, RED, sfx=None, d=.45)
    pen(c, sh, W(c, "90", t0), "90 years", 1190, 460, 170, RED, sfx="scribble")


# "This was the same club that, three months earlier,"
def three_months(c, sh, t0, t1):
    bg(sh)
    tq = W(c, "three", t0)
    names = ("SEPTEMBER", "OCTOBER", "NOVEMBER", "DECEMBER")
    for k, n in enumerate(names):
        x = 390 + k * 380
        c.item(sh, p.calendar(n, "", 310, 290, RED if k in (0, 3) else INK2) + (f'<g transform="translate(0 44)">{crest("manutd", 110)}</g>' if k in (0, 3) else ""), x, 470, 1, (t0 + .1) if k == 3 else tq + (2 - k) * .16, "pop")
    arrow(c, sh, tq + .1, 1530, 700, 420, 700, BRICK, 130, 11, .55)
    pen(c, sh, tq + .1, "3 months earlier", 960, 950, 110)


# "had reported the highest revenue in its history."
def record(c, sh, t0, t1):
    bg(sh)
    th = W(c, "highest", t0)
    sh.add(rect(240, 880, 1540, 14, INK, 0, 7))
    for k, n in enumerate((2, 4, 5, 7, 9)):
        c.item(sh, notes_stack(n, 190), 380 + k * 250, 880, 1, t0 + .05 + k * .14, "pop")
    top = c.item(sh, notes_stack(17, 230), 1660 - 30, 880, 1, th - .25, "up")
    c.item(sh, crest("manutd", 130, True), 1630, 340, 1, th + .1, "pop")
    pen(c, sh, th, "highest ever", 830, 380, 190, sfx="scribble")


# "Now, as painful as losing half your Adidas money might sound,"
def half_left(c, sh, t0, t1):
    bg(sh, "wall")
    u = char(c, sh, 760, 1000, 1.45, CFO, 1, "rest", "sad", t0, t1, 7)
    k = c.uid("cp")
    sh.defs.append(f'<clipPath id="{k}"><path d="M-300 -200 L0 -200 L-24 -120 L20 -60 L-20 10 L22 70 L-10 200 L-300 200 Z"/></clipPath>')
    c.item(sh, f'<g clip-path="url(#{k})">{note(560, 260, crest("adidas", 54))}</g>', 1390, 620, 1.3, t0 + .15, "pop")
    u.look_at(t0 + .3, .9, .1).pose(t0 + .4, "present").feel(W(c, "painful", t0), "worried")
    pen(c, sh, W(c, "half", t0), "½", 1690, 660, 280, RED)


# "there’s another agreement buried inside United’s accounts"
def second_agreement(c, sh, t0, t1):
    bg(sh, "desk")
    tb = W(c, "buried", t0)
    c.item(sh, book("ACCOUNTS", 560, 740, RED, f'<g transform="translate(14 -110)"><circle r="120" fill="{WHITE}" {p.S}/>{crest("manutd", 170)}</g>'), 760, 560, 1, None)
    s_, _ = big_sheet(480, 600, 6, "", "BANK")
    i = c.uid("sl")
    k = c.uid("ck")
    sh.defs.append(f'<clipPath id="{k}"><rect x="1040" y="0" width="900" height="1080"/></clipPath>')
    sh.add(f'<g clip-path="url(#{k})"><g transform="translate(1310 560)"><g id="{i}" data-bleed="1" transform="translate(0 0) scale(1)">{s_}</g></g></g>')
    c.tween(i, tb - .2, .8, "translate(-560 0) scale(1)", "translate(0 0) scale(1)", "power2.out")
    pen(c, sh, W(c, "another", t0), "another agreement", 1400, 150, 110, CREAM)


# "that could make relegation considerably more complicated."
def complicated(c, sh, t0, t1):
    bg(sh, "wall")
    s_, _ = big_sheet(420, 540, 6, "", "BANK")
    c.item(sh, s_, 1240, 480, 1, None)
    u = char(c, sh, 640, 1000, 1.45, CHIEF, 1, "think", "flat", t0, t1, 8)
    tc = W(c, "complicated.", t0)
    u.look_at(t0 + .2, .8, 0).feel(tc - .2, "worried")
    d = "M1040 430 C1120 280 1330 330 1300 470 C1270 610 1100 560 1150 440 C1200 320 1420 380 1390 540 C1360 690 1090 660 1090 540"
    stroke(c, sh, t0 + .5, d, 1.6, RED, 11, 2400)


def _steps(sh):
    sh.add(rect(200, 420, 560, 700, CREAM, 6) + rect(760, 640, 560, 480, "#EADFC3", 6) + rect(1320, 860, 420, 300, "#D9CBAA", 6))


# "Because the real question isn’t simply whether Manchester United could afford to go down."
def go_down(c, sh, t0, t1):
    bg(sh)
    _steps(sh)
    tg = W(c, "go down.", t0)
    c.item(sh, badge("premierleague", 100), 480, 560, 1, None)
    c.item(sh, badge("efl", 130), 1040, 790, 1, t0 + .9, "pop")
    i = c.item(sh, crest("manutd", 190, True), 580, 280, 1, None)
    c.tween(i, tg - .1, .7, "translate(0 0) scale(1)", "translate(460 220) scale(1)", "bounce.out")
    c.sfx_at(tg + .15, "thud")
    pen(c, sh, W(c, "afford", t0) - .1, "go down?", 1400, 300, 170)


# "It’s whether they could afford to stay down."
def stay_down(c, sh, t0, t1):
    bg(sh)
    _steps(sh)
    c.item(sh, badge("premierleague", 100), 480, 560, 1, None)
    c.item(sh, badge("efl", 130), 1040, 790, 1, None)
    i = c.item(sh, crest("manutd", 190, True), 1040, 500, 1, None)
    c.tween(i, t0 + .3, .45, "translate(0 0) scale(1)", "translate(-90 -130) scale(1)", "power2.out")
    c.tween(i, t0 + .8, .5, "translate(-90 -130) scale(1)", "translate(0 0) scale(1)", "bounce.out")
    pen(c, sh, W(c, "stay", t0) - .15, "stay down?", 1400, 300, 190, RED, sfx="scribble")
