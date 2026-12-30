"""Part 15: the balancing act, and Botafogo: champions one year, relegated and in the courts soon after."""
from bench import *
import places as PL

BOTA = "#22282C"


# "Put it all together, from London to Riyadh, and you can see what football is now trying to balance:"
def london_riyadh(c, sh, t0, t1):
    g = world_map(c, sh, {"United Kingdom": UK_FILL, "Saudi Arabia": "#A8CBA0"}, [("london", "riyadh")], ((-14, 60), (62, 12)), 30, -20)
    pin(c, sh, g, "london", None)
    route(c, sh, g, "london-riyadh", t0 + .5, 1.7)
    pin(c, sh, g, "riyadh", W(c, "Riyadh,", t0))
    for n, tx, w, dy in (("london", "LONDON", None, 70), ("riyadh", "RIYADH", "Riyadh,", 70)):
        x, y = g["points"][n]
        printed(c, sh, t0 + .1 if w is None else W(c, w, t0) + .1, tx, x, y + dy, 46)


# "sporting ambition, outside investment, competitive fairness and financial resilience."
def four_goals(c, sh, t0, t1):
    bg(sh, "wall")
    for k, (svg, tx, w) in enumerate(((cup(.95), "AMBITION", "sporting"), (sack("£", 1.2), "INVESTMENT", "outside"), (whistle(1.0), "FAIRNESS", "competitive"), (umbrella(.5), "RESILIENCE", "financial"))):
        x, t = 330 + k * 420, W(c, w, t0)
        c.item(sh, svg, x, (640, 640, 540, 520)[k], 1, None if k == 0 else t, "pop")
        printed(c, sh, t + .2, tx, x, 780, 46)


# "Those goals don’t always point in the same direction."
def directions(c, sh, t0, t1):
    bg(sh, "sky")
    sh.add(rect(946, 190, 28, 800, DARKWOOD, 6))
    for k, (dx, y, col) in enumerate(((1, 270, MUSTARD), (-1, 410, "#8FB3D9"), (1, 550, "#C9CFB0"), (-1, 690, "#E2A79A"))):
        d = f'<path d="M-40 -52 H{300} L370 0 L300 52 H-40 Z" fill="{col}" {p.S}/>'
        ic = (cup(.38), sack("£", .42), whistle(.42), umbrella(.2))[k]
        c.item(sh, f'<g transform="scale({dx} 1)">{d}</g><g transform="translate({dx * 130} {(38, 38, 0, -8)[k]})">{ic}</g>', 960, y, 1, None if k == 0 else t0 + .15 + k * .4, "pop")


# "And if anyone needed a reminder of why financial sustainability matters,"
def reminder(c, sh, t0, t1):
    bg(sh, "wall")
    b = c.item(sh, bell(1.5), 960, 440, 1, None)
    tr = W(c, "reminder", t0)
    for k in range(5):
        c.tween(b, tr + k * .16, .16, f"translate({-9 if k % 2 else 9} 0)", f"translate({9 if k % 2 else -9} 0)", "none")
    c.tween(b, tr + .8, .1, "translate(9 0)", "translate(0 0)", "none")
    for sx in (-1, 1):
        for k in range(2):
            stroke(c, sh, tr + k * .15, f"M{960 + sx * (260 + k * 70)} {330 - k * 26} Q{960 + sx * (310 + k * 84)} 440 {960 + sx * (260 + k * 70)} {550 + k * 26}", .25, RED, 14, 400)


# "2026 produced two extraordinary stories. Both involved champions,"
def two_stories(c, sh, t0, t1):
    bg(sh, "wall")
    tb = W(c, "champions,", t0)
    sh.add(rect(300, 700, 1320, 34, DARKWOOD, 6, 6))
    for k, (x, col) in enumerate(((620, "#3B4650"), (1300, "#B8333B"))):
        c.item(sh, book("", 330, 430, col, T(str(k + 1), 16, 70, 200, CREAM)), x, 480, 1, None if k == 0 else W(c, "two", t0), "up")
        c.item(sh, medal(.8), x + 180, 330, 1, tb - .25 + k * .15, "pop")


# "and both revealed something rather peculiar about the economics of winning football matches."
def peculiar(c, sh, t0, t1):
    bg(sh, "wall")
    tw = W(c, "winning", t0)
    c.item(sh, cup(2.2), 960, 900, 1, None)
    te = W(c, "economics", t0)
    for k in range(9):
        t = te + k * .28
        if t > t1 - .7:
            break
        x = 820 + (k * 97) % 280
        i = c.item(sh, coin(30, "£"), x, 420, 1, t, "fade", d=.06)
        c.tween(i, t, .5, "translate(0 0)", f"translate({(-1) ** k * 220} -130)", "power1.out")
        c.tween(i, t + .5, .5, f"translate({(-1) ** k * 220} -130)", f"translate({(-1) ** k * 330} 560)", "power1.in")


# "In 2024, Botafogo won both the Brazilian league and the Copa Libertadores,"
def double24(c, sh, t0, t1):
    bg(sh, "wall")
    tl, tc = W(c, "Brazilian", t0), W(c, "Copa", t0)
    printed(c, sh, t0, "2024", 960, 150, 66, "pill")
    c.item(sh, badge("botafogo", 280), 960, 480, 1, W(c, "Botafogo", t0) - .3, "pop")
    c.item(sh, cup(1.5), 430, 760, 1, tl, "pop")
    c.item(sh, cup(1.5, "slim"), 1490, 760, 1, tc, "pop")
    printed(c, sh, tl + .2, "BRASILEIRÃO", 430, 850, 50)
    printed(c, sh, tc + .2, "LIBERTADORES", 1490, 850, 50)


# "South America’s equivalent of the Champions League."
def equivalent(c, sh, t0, t1):
    split_floor(sh)
    c.item(sh, cup(1.9, "slim"), 480, 780, 1, None)
    printed(c, sh, t0 + .1, "SOUTH AMERICA", 480, 880, 50)
    c.item(sh, badge("ucl", 300), 1440, 520, 1, W(c, "Champions", t0) - .2, "pop")
    printed(c, sh, W(c, "Champions", t0), "EUROPE", 1440, 880, 50)


# "In June 2025, at the Club World Cup in the United States," / "they beat Paris Saint-Germain, the reigning champions of Europe, 1–0."
def cwc25(c, sh, t0, t1):
    g = world_map(c, sh, {"United States of America": "#D9A79C", "Brazil": "#A8CBA0"}, [("rio", "la")], ((-128, 52), (-30, -34)), 30, 75)
    x, y = g["points"]["rio"]
    x1, y1 = g["points"]["la"]
    c.item(sh, badge("botafogo", 110), x, y, 1, None)
    route(c, sh, g, "rio-la", t0 + .5, 1.5)
    printed(c, sh, W(c, "Club", t0), "CLUB WORLD CUP 2025", 1330, 150, 52, "card")


def beat_psg(c, sh, t0, t1):
    PL.pitch(sh, False, "", INK2, 1, seed=15)
    result(c, sh, "botafogo", "psg", 1, 0, None, W(c, "1–0.", t0) - .1, 520)
    c.item(sh, badge("ucl", 90), 1360, 800, 1, W(c, "reigning", t0) - .1, "pop")


# "On 2 December 2026, they lost 4–0 at Santos on the final day of the Brazilian season," / "finished 17th, one point from safety, and were relegated."
def lost_santos(c, sh, t0, t1):
    PL.pitch(sh, False, "", INK2, 1, seed=17)
    result(c, sh, "santos", "botafogo", 4, 0, None, W(c, "4–0", t0) - .1, 580)
    c.item(sh, calendar("DECEMBER", "2", 1.0), 960, 190, 1, t0 + .05, "drop")


def down17(c, sh, t0, t1):
    bg(sh, "wall")
    tr = W(c, "relegated.", t0)
    rows = [(15, gshield(GCOLS[1], 46), ""), (16, gshield(GCOLS[3], 46), ""), (17, logo("botafogo", 0, 0, 62), ""), (18, gshield(GCOLS[4], 46), ""), (19, gshield(GCOLS[5], 46), "")]
    c.item(sh, table_rows(rows, 1100, 116, 17), 900, 300, 1, None)
    sh.add(rect(330, 466 + 6, 1140, 10, RED, 0, 5))
    printed(c, sh, W(c, "one point", t0) - .1, "1 POINT", 1610, 474, 54, "red")
    c.item(sh, down(RED, 1.7), 1610, 660, 1, tr - .15, "drop")


# "The collapse on the pitch was matched by one off it."
def off_pitch(c, sh, t0, t1):
    split_floor(sh)
    to = W(c, "matched", t0)
    c.item(sh, stad(620, "#3B4650"), 480, 860, 1, None)
    c.item(sh, down(RED, 1.4), 480, 240, 1, t0 + .4, "drop")
    c.item(sh, tower_block(logo("botafogo", 0, 0, 80), .7), 1440, 860, 1, to - .2, "up")
    c.item(sh, down(RED, 1.4), 1440, 240, 1, W(c, "off it.", t0) - .1, "drop")


# "In April, an independent valuation report on the club’s football company"
def bota_report(c, sh, t0, t1):
    bg(sh, "desk")
    c.item(sh, book("VALUATION REPORT", 560, 720, "#3B4650", f'<g transform="translate(16 -120)">{rect(-120, -120, 240, 240, WHITE, 0, 14)}{logo("botafogo", 0, 0, 190)}</g>'), 960, 540, 1, W(c, "an independent", t0) - .5, "up", rot=-2)
    c.item(sh, calendar("", "APR", .95), 330, 260, 1, t0, "drop", rot=-4)


# "found around 1.6 billion reais in debts due within 12 months," / "and a loss of 287 million reais for 2025."
def debts16(c, sh, t0, t1):
    bg(sh)
    t12 = W(c, "12 months,", t0)
    pen(c, sh, W(c, "1.6", t0) - .15, "R$1.6 billion", 960, 380, 220, RED, sfx="scribble")
    for k in range(12):
        c.item(sh, rect(-46, -46, 92, 92, CREAM, 5, 8) + rect(-46, -46, 92, 24, RED, 5, 6) + T(str(k + 1), 0, 30, 42), 355 + k * 110, 740, 1, None if k == 0 else t12 - 1.1 + k * .1, "pop")


def loss287(c, sh, t0, t1):
    bg(sh, "desk")
    c.item(sh, receipt(1.25, 7, "", 330), 620, 180, 1, None)
    pen(c, sh, W(c, "287", t0) - .15, "–R$287m", 1310, 500, 210, RED, sfx="scribble")
    printed(c, sh, W(c, "2025.", t0) - .1, "2025", 1310, 640, 54, "pill")


# "That was in a year of record revenue, around 1.4 billion reais," / "boosted by more than 700 million reais from player sales."
def record_rev(c, sh, t0, t1):
    bg(sh)
    sh.add(rect(420, 920, 1080, 14, INK, 0, 7))
    ta = W(c, "1.4", t0)
    solid(c, sh, 720, 920, 330, 640, MONEY, t0 + .1)
    printed(c, sh, ta - .1, "R$1.4 BILLION", 720, 210, 60, "card")
    c.item(sh, badge("botafogo", 150), 1300, 420, 1, None)


def player_sales(c, sh, t0, t1):
    bg(sh)
    sh.add(rect(420, 920, 1080, 14, INK, 0, 7))
    ta = W(c, "700", t0)
    solid(c, sh, 720, 920, 330, 640, MONEY, None)
    printed(c, sh, t0 - 1, "R$1.4 BILLION", 720, 210, 60, "card")
    solid(c, sh, 720, 600, 330, 320, MUSTARD, t0 + .2)
    printed(c, sh, ta - .1, "MORE THAN R$700 MILLION", 1380, 440, 50, "card")
    for k in range(4):
        c.item(sh, shirt(WHITE, "".join(rect(-46 + q * 30, -78, 14, 170, INK, 0) for q in range(4)), .95, INK), 1040 + k * 180, 640, 1, W(c, "player", t0) - .2 + k * .14, "pop")


# "Within weeks, the football company had filed for judicial recovery," / "Brazil’s version of bankruptcy protection,"
def filed(c, sh, t0, t1):
    bg(sh, "sky")
    c.item(sh, court(1.15, "TRIBUNAL"), 1240, 890, 1, None)
    f = c.item(sh, folder("", "#C9CFC6", 300, 220, f'<g transform="translate(0 20)">{logo("botafogo", 0, 0, 120)}</g>'), 420, 640, 1, t0 + .1, "pop")
    slide(c, f, W(c, "filed", t0) - .2, 1.0, 0, 0, 330, 60)
    printed(c, sh, W(c, "judicial", t0) - .1, "JUDICIAL RECOVERY", 960, 200, 62, "card")


def protection(c, sh, t0, t1):
    bg(sh, "sky")
    c.item(sh, badge("botafogo", 200), 1160, 690, 1, None)
    c.item(sh, umbrella(1.35, "#1E9A4B"), 960, 470, 1, t0 + .15, "drop")
    for k in range(9):
        x = 260 + k * 175
        t = t0 + .5 + (k * .37) % 1.3
        i = c.item(sh, bill("DEBT", 150, 78, "#F3D9D2"), x, -50, 1, t, "fade", d=.06, rot=(-1) ** k * 6)
        c.tween(i, t, .8, "translate(0 0)", f"translate(0 {470 - 364 * math.sqrt(max(0, 1 - ((x - 960) / 446) ** 2)) + 5 if abs(x - 960) < 420 else 960:.0f})", "power1.in")
        c.hide(i, t + .8, .1)


# "amid a bitter dispute with its majority shareholder, Eagle Football," / "the multi-club group of the same John Textor."
def dispute(c, sh, t0, t1):
    bg(sh, "wall")
    te = W(c, "Eagle", t0)
    a = char(c, sh, 520, 1000, 1.4, BRAZ, 1, "rest", "frown", t0, t1, 3)
    b = char(c, sh, 1400, 1000, 1.4, OWNER, -1, "rest", "frown", t0, t1, 5)
    a.pose(t0 + .4, "point")
    b.pose(t0 + 1.2, "fistup")
    c.item(sh, badge("botafogo", 150), 520, 290, 1, None)
    printed(c, sh, te - .1, "EAGLE FOOTBALL", 1400, 300, 54, "card")


def same_textor(c, sh, t0, t1):
    bg(sh, "wall")
    pic(c, sh, t0, "textor", "John Textor", 620, 500, 480, 560, -3)
    for k, n in enumerate(("botafogo", "lyon")):
        c.item(sh, badge(n, 190), 1330, 330 + k * 330, 1, t0 + .7 + k * .5, "pop")


# "An arbitration ruling removed Textor from running the club."
def removed(c, sh, t0, t1):
    bg(sh, "wall")
    tr = W(c, "removed", t0)
    c.item(sh, badge("botafogo", 170), 960, 210, 1, None)
    ch = c.item(sh, armchair(INK2, 1.5), 960, 860, 1, None)
    sh.add(desk(960, 860, 900))
    n = c.item(sh, sign("TEXTOR", 420, 96, INK, WHITE, 52), 960, 800, 1, None)
    c.tween(n, tr, .5, "translate(0 0) rotate(0)", "translate(560 60) rotate(24)", "power1.in")
    c.tween(n, tr + .5, .4, "translate(560 60) rotate(24)", "translate(760 520) rotate(60)", "power1.in")
    c.item(sh, gavel(.9), 420, 800, 1, t0 + .4, "drop")


# "This is the difference between being valuable and being liquid."
def liquid(c, sh, t0, t1):
    split_floor(sh)
    tl = W(c, "liquid.", t0)
    c.item(sh, glass_case(430, 520, f'<g transform="translate(0 -230)">{gshield(GOLD, 230)}</g>'), 480, 800, 1, None)
    printed(c, sh, W(c, "valuable", t0) - .1, "VALUABLE", 480, 940, 58, "pill")
    c.item(sh, tap(1.7), 1380, 230, 1, W(c, "being liquid", t0) - .5, "drop")
    for k in range(4):
        i = c.item(sh, coin(34, "£"), 1486, 420, 1, tl - .1 + k * .22, "fade", d=.06)
        c.tween(i, tl - .1 + k * .22, .5, "translate(0 0)", "translate(0 360)", "power1.in")
    pen(c, sh, tl - .1, "liquid", 1440, 980, 160, INK, sfx="scribble")


# "A club can own players worth hundreds of millions, generate record income and fill its stadium."
def looks_rich(c, sh, t0, t1):
    bg(sh, "sky")
    ti, ts = W(c, "generate", t0), W(c, "fill", t0)
    c.item(sh, stad(760, "#2F5D9E"), 1370, 900, 1, ts - .2, "up")
    for k in range(3):
        c.item(sh, tagged_(shirt("#2F5D9E", "", 1.25), "£", 70, 90, .5), 260 + k * 250, 400, 1, None if k == 0 else t0 + .3 + k * .2, "pop")
    c.item(sh, bundle(11, 340, "£"), 510, 910, 1, ti, "up")


# "But if the bills due in the next 12 months are bigger than the cash coming in," / "it’s in serious trouble."
def bills12(c, sh, t0, t1):
    bg(sh)
    tb = W(c, "bigger", t0)
    sh.add(rect(420, 920, 1080, 14, INK, 0, 7))
    for k in range(9):
        c.item(sh, bill("", 340, 58, "#F3D9D2"), 700 + (-1) ** k * 6, 888 - k * 62, 1, None if k == 0 else t0 + .1 + k * .14, "drop")
    printed(c, sh, t0 + .2, "BILLS", 700, 990, 56, "red")
    c.item(sh, bundle(5, 340, "£"), 1220, 920, 1, tb + .2, "up")
    printed(c, sh, W(c, "cash", t0) - .1, "CASH", 1220, 990, 56, "pill")


def serious(c, sh, t0, t1):
    bg(sh, "wall")
    c.item(sh, gshield("#2F5D9E", 230), 960, 330, 1, None)
    a = char(c, sh, 960, 1130, 1.45, SMALL, 0, "rest", "frown", t0, t1, 3)
    sh.add(desk(960, 860, 1000))
    a.pose(t0 + .3, "facepalm")
    for k, x in enumerate((560, 1360)):
        c.item(sh, notes_paper(9 + 3 * k), x, 860, 1, None)


# "And a club that is forced to sell rarely sells well."
def forced(c, sh, t0, t1):
    bg(sh, "wall")
    tr = W(c, "rarely", t0)
    sh.add(rect(360, 330, 1200, 14, INK, 0, 7))
    for k in range(4):
        x = 500 + k * 310
        c.item(sh, shirt(("#2F5D9E"), "", 1.5), x, 490, 1, None)
        c.item(sh, stamp("SALE", RED, 54), x + 10, 700, 1, t0 + .3 + k * .22 if k < 3 else tr, "stamp", rot=-8)


# "Money alone doesn’t explain a relegation."
def not_alone(c, sh, t0, t1):
    bg(sh, "wall")
    c.item(sh, table_rows([(16, gshield(GCOLS[1], 46), ""), (17, logo("botafogo", 0, 0, 62), "")], 900, 126, 17), 700, 480, 1, None)
    c.item(sh, sack("R$", 1.5), 1480, 700, 1, t0 + .2, "pop")


# "But it’s very hard to build a team when your owners are fighting in court" / "and your debts are falling due."
def hard_build(c, sh, t0, t1):
    split_floor(sh)
    tc = W(c, "owners", t0)
    a = char(c, sh, 480, 1000, 1.2, dict(COACH, hair="short"), 0, "rest", "frown", t0, t1, 3)
    c.item(sh, rect(-230, -170, 460, 340, "#5C9A57", 6, 6) + f'<circle r="60" fill="none" stroke="{WHITE}" stroke-width="5"/><path d="M-230 0 H230" stroke="{WHITE}" stroke-width="5"/>' + "".join(f'<circle cx="{x}" cy="{y}" r="18" fill="{WHITE if q < 4 else "none"}" {p.S} stroke-width="4"/>' for q, (x, y) in enumerate(((0, 140), (-130, 80), (130, 80), (0, 70), (-130, -40), (130, -40), (0, -110)))), 480, 280, 1, None)
    a.pose(t0 + .7, "shrug")
    c.item(sh, court(.95), 1440, 890, 1, tc - .2, "up")


def debts_due(c, sh, t0, t1):
    bg(sh, "desk")
    c.item(sh, hourglass(1.7), 600, 540, 1, None)
    for k in range(5):
        c.item(sh, bill("DUE", 520, 120, "#F3D9D2"), 1290 + (-1) ** k * 12, 780 - k * 128, 1, t0 + .2 + k * .3, "drop", rot=(-1) ** k * 2)
