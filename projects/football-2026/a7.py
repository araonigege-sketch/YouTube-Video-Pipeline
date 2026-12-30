"""Part 7: Atlético, groups of clubs, Kelty Hearts, and UEFA's multi-club rule."""
from bench import *
import places as PL


# "Compare that with Atlético Madrid."
def atleti(c, sh, t0, t1):
    split_floor(sh)
    c.item(sh, badge("liverpool", 300), 480, 540, 1, None)
    c.item(sh, badge("atletico", 300), 1440, 540, 1, W(c, "Atlético", t0) - .15, "pop")


# "When Apollo Sports Capital completed its majority takeover in March,"
def apollo(c, sh, t0, t1):
    bg(sh, "wall")
    tm = W(c, "majority", t0)
    a = char(c, sh, 460, 1000, 1.45, INV2, 1, "rest", "smile", t0, t1, 1)
    a.walk(t0 + .02, t0 + 1.2, 620)
    c.item(sh, badge("atletico", 330), 1240, 470, 1, None)
    printed(c, sh, t0 + .5, "APOLLO SPORTS CAPITAL", 1240, 800, 48)
    a.pose(tm, "present")
    c.item(sh, calendar("MARCH", "2026", .95), 1680, 200, 1, W(c, "March,", t0) - .1, "drop")


# "shareholders also approved up to €100 million in additional capital" / "for the club’s teams and infrastructure."
def capital(c, sh, t0, t1):
    bg(sh)
    tf = W(c, "for the", t0 - 5)
    c.item(sh, badge("atletico", 200), 960, 210, 1, None)
    if sh.t0 < tf - .5:
        c.item(sh, bundle(12, 420, "€"), 960, 900, 1, t0 + .1, "up")
        printed(c, sh, W(c, "€100", t0) - .1, "UP TO €100 MILLION", 960, 440, 62, "card")
        return
    tt, ti = W(c, "teams", t0), W(c, "infrastructure.", t0)
    c.item(sh, shirt("#C8202F", "".join(rect(-40 + k * 36, -84, 16, 180, WHITE, 0) for k in range(3)), 1.7, "#22385E"), 560, 660, 1, tt - .3, "pop")
    c.item(sh, stad(560, "#C8202F"), 1350, 850, 1, ti - .3, "up")
    coins_fly(c, sh, tt - .1, 900, 330, 600, 560, 5, .14, .6, 24, -40, "€")
    coins_fly(c, sh, ti - .1, 1020, 330, 1330, 640, 5, .14, .6, 24, -40, "€")


# "That part is designed to flow into the club itself."
def flow_in(c, sh, t0, t1):
    bg(sh, "wall")
    tf = W(c, "flow", t0)
    c.item(sh, tap(1.6), 900, 260, 1, None)
    c.item(sh, stad(900, "#C8202F"), 1000, 960, 1, None)
    for k in range(int((t1 - tf) / .16)):
        t = tf - .3 + k * .16
        i = c.item(sh, coin(30, "€"), 1000, 420, 1, t, "fade", d=.08)
        c.tween(i, t, .55, "translate(0 0)", "translate(0 330)", "power1.in")
        c.hide(i, t + .55, .08)


# "And these weren’t isolated deals."
def not_isolated(c, sh, t0, t1):
    g = eu_map(c, sh, {"United Kingdom": "#D9A79C", "Spain": "#E8C98A", "Germany": "#C9CFB0", "Italy": "#A9CBA0", "France": "#8FB3D9"})
    for k, n in enumerate(("liverpool", "madrid", "milan", "paris", "munich", "rome", "london", "barcelona")):
        x, y = g["points"][n] if n in g["points"] else (960, 540)
        c.item(sh, shake_hands(.42), x, y, 1, None if k == 0 else t0 + .1 + k * .2, "pop")


# "By the start of the ... season," / "PitchBook found that more than a third of clubs in Europe’s five biggest leagues"
def third(c, sh, t0, t1):
    bg(sh)
    tt = W(c, "third", t0)
    for k in range(24):
        x, y = 260 + (k % 8) * 200, 360 + (k // 8) * 220
        c.item(sh, gshield("#C9CFC6", 120), x, y, 1, None)
        if k % 8 < 3:
            c.item(sh, gshield(MONEY, 120), x, y, 1, tt - .2 + k % 8 * .18 + k // 8 * .06, "pop")
    pen(c, sh, tt - .15, "over a third", 960, 190, 170, INK, sfx="scribble")


# "had money from private equity, venture capital or private debt,"
def kinds(c, sh, t0, t1):
    bg(sh, "desk")
    for k, (tx, w) in enumerate((("PRIVATE EQUITY", "private equity,"), ("VENTURE CAPITAL", "venture"), ("PRIVATE DEBT", "private debt,"))):
        x = 400 + k * 560
        t = t0 if k == 0 else W(c, w, t0) - .25
        c.item(sh, sack("€", 1.55), x, 780, 1, t, "drop")
        printed(c, sh, t + .15, tx, x, 890, 46)


# "and nearly half belonged to groups that own more than one club."
def nearly_half(c, sh, t0, t1):
    bg(sh)
    tn, tg = W(c, "nearly half", t0), W(c, "groups", t0)
    a = char(c, sh, 960, 640, .95, INV, 0, "present", "smile", t0, t1, 2)
    for k in range(5):
        x = 340 + k * 310
        c.item(sh, gshield(GCOLS[k], 150), x, 900, 1, None if k < 1 else t0 + .1 + k * .12, "pop")
        stroke(c, sh, tg - .3 + k * .1, f"M960 650 Q{(960 + x) / 2:.0f} 690 {x} 800", .4, INK, 8, 900)
    printed(c, sh, tn - .05, "NEARLY HALF", 1450, 250, 60, "pill")


# "Nor is the money only chasing giants." / "In January, an American consortium bought 80% of Kelty Hearts,"
def kelty_map(c, sh, t0, t1):
    sh.surface = "paper"
    g = project({"projection": "mercator", "fit": {"points": [[-9.5, 54.4], [1.5, 59.6]], "pad": 30}, "countries": ["United Kingdom", "Ireland", "Norway"], "points": {"kelty": [-3.38, 56.13]}})
    sh.add("".join(f'<path d="{d}" fill="{"#D9DFC6" if n == "United Kingdom" else LAND}" stroke="{INK if n == "United Kingdom" else SEA_LINE}" stroke-width="4" stroke-linejoin="round" data-bleed="1"/>' for n, d in g["paths"].items()))
    x, y = g["points"]["kelty"]
    c.item(sh, p.pin(CLARET), x, y, .9, t0 + .3, "drop")
    c.item(sh, badge("kelty", 190), 1480, 420, 1, W(c, "Kelty", t0) - .15, "pop")
    printed(c, sh, W(c, "Kelty", t0) - .05, "KELTY", x + 210, y + 10, 50)
    c.item(sh, flag("us", 170, 112), 360, 260, 1, W(c, "American", t0) - .1, "pop")
    printed(c, sh, W(c, "80%", t0) - .05, "80%", 1480, 640, 64, "card")


# "a third-tier Scottish club from a former mining town."
def mining_town(c, sh, t0, t1):
    bg(sh, "sky")
    tm = W(c, "mining", t0)
    c.item(sh, headgear(), 460, 890, 1, tm - .2, "up")
    sh.add("".join(f'<g transform="translate({x} 890)">{house(.72, col)}</g>' for x, col in ((850, "#D8C3AC"), (1010, "#C9B7A6"), (1170, "#D8C3AC"), (1330, "#C9B7A6"))))
    c.item(sh, badge("kelty", 150), 1600, 700, 1, None)


# "Owning several clubs has its complications, though."
def complications(c, sh, t0, t1):
    bg(sh, "wall")
    tc = W(c, "complications,", t0)
    a = char(c, sh, 960, 1000, 1.45, INV, 0, "celebrate", "flat", t0, t1, 3)
    ids = [c.item(sh, gshield(GCOLS[k], 140), 560 + k * 270, 260 + abs(k - 1.5) * 50, 1, None) for k in range(4)]
    for k, i in enumerate(ids):
        c.tween(i, tc - .8 + k * .1, .35, "translate(0 0) rotate(-8)", "translate(0 -46) rotate(9)", "sine.inOut", repeat=5, yoyo=True)
    a.feel(tc, "worried")


# "UEFA restricts common control or decisive influence over multiple clubs" / "participating in its competitions."
def restricts(c, sh, t0, t1):
    bg(sh)
    tr = W(c, "multiple", t0)
    c.item(sh, badge("uefa", 120), 960, 170, 1, None)
    a = char(c, sh, 960, 800, .95, INV, 0, "present", "smile", t0, t1, 4)
    for k, x in enumerate((480, 1440)):
        c.item(sh, gshield(GCOLS[k], 190), x, 760, 1, None if k == 0 else t0 + .2, "pop")
        stroke(c, sh, W(c, "control", t0) - .2 + k * .3, f"M{860 if k == 0 else 1060} 640 Q{(960 + x) / 2:.0f} 600 {x + (110 if k == 0 else -110)} 720", .5, INK, 10, 700)
    c.item(sh, cross(110), 1235, 640, 1, tr + .1, "pop")


def participating(c, sh, t0, t1):
    bg(sh, "sky")
    c.item(sh, Y.trophy("big"), 960, 1000, 1.5, None)
    for k, x in enumerate((400, 1520)):
        c.item(sh, gshield(GCOLS[k], 230), x, 600, 1, t0 + .05 + k * .3, "pop")
    c.item(sh, cross(100), 1650, 480, 1, t0 + 1.2, "pop")


# "For the ... season, clubs had to satisfy its multi-club ownership criteria by 1 March."
def deadline(c, sh, t0, t1):
    bg(sh, "wall")
    td = W(c, "by 1 March.", t0)
    c.item(sh, folder("", MUSTARD, 640, 480, T("CRITERIA", 0, -40, 62)), 560, 500, 1, None, rot=-3)
    for k in range(3):
        c.item(sh, p.tick(70), 430 + k * 130, 640, 1, W(c, "satisfy", t0) + k * .3, "pop")
    c.item(sh, calendar("MARCH", "1", 1.8), 1330, 500, 1, td - .15, "drop", rot=2)


# "In 2025, Crystal Palace were moved down to the Conference League" / "because John Textor still had influence over both Palace and Lyon on that date,"
def palace_down(c, sh, t0, t1):
    bg(sh, "wall")
    td = W(c, "moved", t0)
    sh.add(rect(420, 560, 520, 540, CREAM, 6) + rect(940, 800, 560, 300, CREAM, 6))
    c.item(sh, logo("uecl", 0, 0, 110), 1220, 930, 1, W(c, "Conference", t0) - .1, "pop")
    k = c.item(sh, badge("palace", 220), 680, 430, 1, None)
    slide(c, k, td, 1.0, 0, 0, 540, 240)
    printed(c, sh, t0 + .1, "2025", 1500, 250, 56, "pill")


def textor(c, sh, t0, t1):
    bg(sh)
    tb = W(c, "both", t0)
    pic(c, sh, t0, "textor", "John Textor", 960, 480, 480, 560, 0)
    c.item(sh, badge("palace", 190), 360, 540, 1, tb - .1, "pop")
    c.item(sh, badge("lyon", 190), 1560, 540, 1, W(c, "Lyon", t0) - .1, "pop")
    stroke(c, sh, tb, "M700 540 H500", .35, INK, 10, 300)
    stroke(c, sh, W(c, "Lyon", t0), "M1220 540 H1420", .35, INK, 10, 300)


# "and for 2026, UEFA kept the deadline strict."
def strict(c, sh, t0, t1):
    bg(sh, "desk")
    c.item(sh, calendar("MARCH 2026", "1", 1.9), 960, 500, 1, None)
    ring(c, sh, W(c, "kept", t0), 960, 560, 170, 130, RED, 14)
    c.item(sh, badge("uefa", 100), 400, 300, 1, W(c, "UEFA", t0) - .1, "pop")


capital2 = capital
