"""Part 2: a building that earns money a few dozen days a year, and the idea of selling it to several crowds."""
from stadia import *


def old_ground(sh, night=False, snow_=False, wet=False, name=""):
    """A brick football ground at the end of a terraced street (nobody's in particular)."""
    sh.surface = "night" if night else "sky"
    sky, br, rf, road = (NIGHT, "#6B4A46", "#3B4650", "#4A535C") if night else ("#D5E2E0", "#CF9A85", "#8C9698", "#BDB6A2")
    if snow_:
        road = "#9FB0BE" if night else "#E6ECEC"
    o = rect(0, 0, 1920, 1080, sky, 0)
    for lx in (330, 1590):
        o += rect(lx - 9, 150, 18, 420, "#5B6468" if not night else "#2E3A44", 4) + rect(lx - 84, 96, 168, 76, "#F6E7B0" if night and not snow_ else "#D9D2B8", 5, 8) + "".join(f'<circle cx="{lx - 54 + q * 36}" cy="{118 + r_ * 32}" r="9" fill="{WHITE}" opacity=".9"/>' for q in range(4) for r_ in range(2))
    o += path("M250 470 L420 330 H1500 L1670 470 Z", rf, 6) + rect(270, 470, 1380, 390, br, 6) + "".join(line(272, y, 1648, y, WHITE, 2, .18) for y in range(500, 860, 30))
    if snow_:
        o += path("M250 470 L420 330 H1500 L1670 470 L1640 484 L1480 360 H440 L280 484 Z", WHITE, 4)
    o += rect(700, 500, 520, 84, WHITE, 5, 6) + T(name or "FOOTBALL CLUB", 960, 560, 46)
    o += "".join(rect(x - 46, 690, 92, 170, "#3E5C5E" if not night else "#2B3D40", 5) + line(x, 690, x, 860, INK, 4) for x in (400, 530, 800, 960, 1120, 1390, 1520)) + "".join(rect(x - 40, 606, 80, 52, "#BFD6DA" if not night else "#2F4358", 4) for x in (400, 530, 1390, 1520))
    o += rect(0, 860, 1920, 220, road, 0) + line(0, 860, 1920, 860, INK, 5)
    sh.add(o)


# "The problem with a traditional football stadium isn’t that it struggles to attract customers."
def attract(c, sh, t0, t1):
    old_ground(sh)
    for k in range(9):
        a = char(c, sh, 190 + k * 195, 1010, .82, (FAN_AR, FAN_GR, FAN_LI, FAN_TH, FAN_BL, FAN_CL, FAN_AR, FAN_LI, FAN_GR)[k], 1 if k < 5 else -1, "rest", "smile", t0, t1, 10 + k)
        a.enter(t0 + .05 + k * .22, "left" if k < 5 else "right", .6) if k not in (3, 5) else None


# "It’s that the customers all arrive at exactly the same time."
def same_time(c, sh, t0, t1):
    bg(sh, "wall")
    ts = W(c, "exactly", t0)
    c.item(sh, p.clock(150), 960, 210, 1, None)
    c.item(sh, turnstile_gate(1.5), 960, 1000, 1, None)
    for k in range(10):
        sd = -1 if k % 2 == 0 else 1
        x = 960 + sd * (250 + (k // 2) * 150)
        a = char(c, sh, x, 1010 + (k // 2 % 2) * 24, 1.02, FANS[k % 6], -sd, "rest", "flat" if k > 3 else "smile", t0, t1, 20 + k)
        if k > 1:
            a.enter(t0 + .2 + (k // 2) * .35, "left" if sd < 0 else "right", .5)


# "A Premier League club plays 19 home league matches a season." / "Add cup ties and European nights," / "and a big club might open its doors for football 25 or 30 times a year."
NX, NY = 27, 14


def _year(c, sh, lit, col, t=None, gap=.03, first=0, off=None):
    """A year as 365 little windows; `lit` of them have the lights on."""
    r = random.Random(3)
    days = [4, 11, 25, 39, 46, 60, 74, 88, 95, 109, 123, 137, 151, 166, 180, 194, 208, 222, 236, 250, 257, 264, 271, 285, 292, 299, 306, 313, 320, 327]
    for n, d in enumerate(days[first:lit]):
        x, y = 195 + (d % NX) * 58.5, 300 + (d // NX) * 46
        c.item(sh, rect(-23, -17, 46, 34, col, 3, 5), x, y, 1, None if t is None else t + n * gap, "pop", .25)


def _cells(sh, col="#E4D8B8"):
    sh.add("".join(rect(195 + (d % NX) * 58.5 - 23, 300 + (d // NX) * 46 - 17, 46, 34, col, 2, 5) for d in range(365)))


def year19(c, sh, t0, t1):
    bg(sh)
    _cells(sh)
    t9, tc, tb = W(c, "19", t0), W(c, "cup ties", t0), W(c, "25", t0)
    _year(c, sh, 19, INK, t9 - .5, .05)
    _year(c, sh, 30, MUSTARD, tc, .09, first=19)
    printed(c, sh, t9 - .2, "19 LEAGUE MATCHES", 410, 170, 40, "tag")
    printed(c, sh, tc, "CUPS AND EUROPE", 930, 170, 40, "pill")
    pen(c, sh, tb - .1, "25 or 30", 1540, 200, 140, BRICK, sfx="scribble")


# "But the building doesn’t stop costing money in between."
def empty_night(c, sh, t0, t1):
    """A moment: the night cleaner alone in an empty stand, and a fox on the pitch."""
    PL.pitch(sh, True, "", INK2, 0.0, seed=3)
    a = char(c, sh, 520, 1000, 1.25, CLEANER, 1, "hold", "flat", t0, t1, 3)
    b = c.item(sh, broom(1.1), 560, 1000, 1, None, rot=8)
    c.tween(b, t0 + .2, .55, "translate(0 0) scale(1)", "translate(46 0) scale(1)", "sine.inOut", repeat=5, yoyo=True)
    f = c.item(sh, fox(1.1), 1180, 930, 1, None)
    slide(c, f, t0 + .1, t1 - t0 - .2, 0, 0, 260, -20, ease="none")


def fox(s=1.0):
    o = path("M-90 -34 Q-60 -84 10 -76 Q60 -80 74 -56 L70 -20 Q0 -4 -80 -16 Z", "#CF7A3F") + path("M-84 -30 Q-170 -70 -190 -10 Q-130 10 -80 -14 Z", "#CF7A3F") + path("M-176 -24 Q-196 -18 -190 -4 Q-166 4 -150 -2 Z", WHITE, 4)
    o += path("M66 -62 L72 -110 L96 -88 L120 -108 L124 -70 L150 -46 L100 -30 Z", "#CF7A3F") + path("M104 -34 L150 -46 L126 -62 Z", WHITE, 0) + f'<circle cx="108" cy="-68" r="5" fill="{INK}"/>' + "".join(line(x, -20, x, 14, INK, 11) for x in (-62, -40, 40, 60))
    return g(o, s=s)


# "It still has to be maintained," / "secured, insured and paid for," / "every day of the year."
def maintained(c, sh, t0, t1):
    bg(sh, "cork")
    pic(c, sh, t0, "th_grow", "Grow lights, Tottenham", 960, 500, 1180, 720, 2)


def secured(c, sh, t0, t1):
    bg(sh, "night", )
    ti = W(c, "insured", t0)
    sh.add(rect(0, 880, 1920, 200, "#3B4650", 0) + line(0, 880, 1920, 880, INK, 5))
    c.item(sh, g(Y.umbrella(SKY), 0, 0, 2.2), 1060, 300, 1, ti - .15, "down", bleed=True)
    c.item(sh, g(spurs(.78, True)), 1060, 890, 1, None)
    a = char(c, sh, 330, 1010, 1.3, GUARD, 1, "point", "flat", t0, t1, 5)
    hx, hy = hand_xy(330, 1010, 1.3, "point")
    c.item(sh, path("M30 -14 L560 -150 L560 130 L30 14 Z", MUSTARD, 0, .35) + rect(-30, -14, 70, 28, BLACK, 5, 6), hx, hy, 1, None)


def every_day(c, sh, t0, t1):
    bg(sh)
    _cells(sh, "#E4D8B8")
    _year(c, sh, 30, INK)
    for r_ in range(NY):
        n = NX if r_ < 13 else 365 - 13 * NX
        c.item(sh, "".join(f'<circle cx="{k * 58.5}" r="9" fill="{BRICK}"/>' for k in range(n)), 195, 300 + r_ * 46, 1, t0 + .1 + r_ * .07, "fade", .15)
    printed(c, sh, t0 + .1, "BILLS: 365 DAYS", 960, 160, 54, "red")


# "That doesn’t mean old stadiums sat completely empty." / "Many already offered tours, museums or conference facilities."
def not_empty(c, sh, t0, t1):
    old_ground(sh)
    a = char(c, sh, 560, 1010, 1.05, CLERK, 1, "present", "smile", t0, t1, 2)
    for k, x in enumerate((820, 980, 1140, 1300)):
        q = char(c, sh, x, 1010 + (k % 2) * 20, .95, (FAN_LI, SHOPB, FAN_ES, FAN_TH)[k], -1, "rest", "smile", t0, t1, 4 + k)
        q.look_at(t0 + .3, -1, -.4)


def tours(c, sh, t0, t1):
    bg(sh, "wall")
    tm, tc = W(c, "museums", t0), W(c, "conference", t0)
    c.item(sh, sign("TOURS", 330, 110, INK2, post=330), 340, 560, 1, None)
    c.item(sh, glass_case(360, 430, g(Y.trophy("big"), 0, -100, 1.15)), 960, 940, 1, tm - .15, "up")
    c.item(sh, rect(-230, -250, 460, 290, WHITE, 6, 6) + rect(-196, 40, 12, 380, INK, 0) + rect(184, 40, 12, 380, INK, 0) + "".join(rect(-170 + k * 90, -40 - k * 44, 60, 50 + k * 44, (INK2, MUSTARD, MONEY, BRICK)[k], 4) for k in range(4)), 1540, 520, 1, tc - .15, "up")


# "But the main business was concentrated into a few hours on a few dozen days."
def few_hours(c, sh, t0, t1):
    bg(sh, "wall")
    th, td = W(c, "few hours", t0), W(c, "few dozen", t0)
    c.item(sh, p.clock(260), 560, 480, 1, None)
    c.item(sh, f'<g opacity=".75">{wedge(232, 2 / 12, MUSTARD, 90)}</g>', 560, 480, 1, th - .1, "grow")
    c.item(sh, till(1.5), 1370, 830, 1, None)
    for k in range(4):
        i = c.item(sh, coin(44), 1240 + k * 90, 380, 1, td - .6 + k * .2, "down")


def till(s=1.0):
    """An old shop till (origin = counter)."""
    return g(rect(-150, -70, 300, 70, INK2, 6, 8) + path("M-120 -70 L-96 -190 H96 L120 -70 Z", "#8FB1AE", 6) + "".join(f'<circle cx="{-62 + k * 42}" cy="{-100 - r_ * 36}" r="13" fill="{CREAM}" {p.S} stroke-width="4"/>' for k in range(4) for r_ in range(2)) + rect(-84, -258, 168, 64, WHITE, 5, 8) + rect(-34, -42, 68, 16, MUSTARD, 4, 6), s=s)


# "Tottenham’s idea was to sell the same building to" / "several completely different groups of customers."
def idea(c, sh, t0, t1):
    spurs_walk(sh)
    c.item(sh, spurs(1.0), 960, 826, 1, None)
    a = char(c, sh, 300, 1040, 1.15, SPEX, 1, "rest", "smile", t0, t1, 2)
    a.pose(t0 + .6, "celebrate")


def groups(c, sh, t0, t1):
    spurs_walk(sh)
    c.item(sh, spurs(1.0), 960, 826, 1, None)
    L_ = ((170, FANS_, 1), (400, FANU, 1), (630, FANC, 1), (1290, SHOPB, -1), (1520, INV2, -1), (1750, FAN_ES, -1))
    for k, (x, lk, f) in enumerate(L_):
        a = char(c, sh, x, 1040, 1.0, lk, f, "rest", "smile", t0, t1, 6 + k)
        a.enter(t0 + .05 + k * .22, "left" if f > 0 else "right", .5)


# "Football supporters, obviously." / "But also American football fans," / "many of whom have no interest in Tottenham Hotspur."
def supporters(c, sh, t0, t1):
    bg(sh, "wall")
    for k, x in enumerate((660, 960, 1260)):
        a = char(c, sh, x, 1000, 1.4, (FANS_, dict(FANS_, hair="long", hair_color="#22282C", skin="#C99A74"), dict(FANS_, hair="bald", beard=True))[k], 0, "rest", "smile", t0, t1, 3 + k)
        a.pose(t0 + .2 + k * .12, "celebrate")
    c.item(sh, logo("spurs", 0, 0, 170), 960, 210, 1, None)


def nfl_fans(c, sh, t0, t1):
    bg(sh, "wall")
    tn = W(c, "no interest", t0)
    c.item(sh, logo("spurs", 0, 0, 210), 1480, 430, 1, tn - 1.0, "pop")
    a = char(c, sh, 560, 1000, 1.45, FANU, 1, "hold", "smile", t0, t1, 3)
    c.item(sh, oval(.9), 560, 690, 1, None)
    b = char(c, sh, 960, 1000, 1.4, dict(FANU, hair="long", beard=False, skin="#8A5A3A", hair_color="#22282C"), 1, "rest", "smile", t0, t1, 5)
    a.look_at(tn - .6, 1, -.3)
    a.feel(tn - .1, "meh") if False else a.shake_head(tn)
    b.pose(tn, "shrug")


# "Concert audiences." / "Boxing and rugby crowds." / "Companies hiring conference space."
def audiences(c, sh, t0, t1):
    f = concert(sh)
    sh.add(f)


def ring_(c, sh, t0, t1):
    bg(sh, "wall")
    tr = W(c, "rugby", t0)
    sh.add(rect(0, 860, 1920, 220, "#C9B994", 0) + "".join(line(-10, y, 1930, y, col, 14) for y, col in ((520, RED), (630, WHITE), (740, "#2F5D9E"))) + "".join(rect(x - 24, 440, 48, 430, INK2, 6, 10) for x in (330, 1590)))
    c.item(sh, glove(1.7, RED), 720, 560, 1, None, rot=-8)
    c.item(sh, oval(1.7, True), 1230, 560, 1, tr - .15, "pop", rot=-22)


def conference(c, sh, t0, t1):
    PL.meeting_room(sh, chart=None)
    c.item(sh, rect(-330, -210, 660, 400, WHITE, 6, 8) + "".join(rect(-220 + k * 150, 110 - h, 90, h, col, 4) for k, (h, col) in enumerate(((90, INK2), (150, MUSTARD), (230, MONEY)))), 960, 330, 1, None)
    a = char(c, sh, 1440, 900, 1.05, INV2, -1, "point", "smile", t0, t1, 3)
    sh.add("".join(g(person_back((INK2, "#4A5A66", "#3B4650", "#7A5434", INK2, "#4A5A66")[k], (None, "#22282C", "#5A4632")[k % 3]), 300 + k * 265, 1090, 1.15) for k in range(6)))


def person_back(shirt_=INK2, hair=None):
    """Somebody in the audience, seen from behind."""
    return path("M-96 0 Q-96 -150 0 -150 Q96 -150 96 0 Z", shirt_, 5) + f'<circle cy="-196" r="60" fill="{hair or "#8A6A3A"}" {p.S} stroke-width="5"/>'


# "Tourists climbing over the roof" / "or racing go-karts underneath the stands."
def skywalk(c, sh, t0, t1):
    """A moment: walkers on the roof at dusk, London below them."""
    roof(sh)
    for k, x in enumerate((420, 640, 860)):
        y = 800 - 130 * (1 - ((x - 960) / 1000) ** 2) + 8
        a = char(c, sh, x, y, .8, (SHOPB, FAN_LI, KID)[k], 1, "rest", "smile", t0, t1, 3 + k)
        a.walk(t0, t1, x + 120)


def karts(c, sh, t0, t1):
    bg(sh, "wall")
    sh.add(rect(0, 0, 1920, 1080, "#DAD5C6", 0) + path("M-20 -20 H1940 V250 L-20 90 Z", "#B9B4A4", 6) + "".join(rect(x, 100 + x * .08, 46, 760, "#C7C1AF", 4) for x in (180, 760, 1340)) + rect(0, 840, 1920, 240, "#6E7B82", 0) + line(0, 840, 1920, 840, INK, 6) + "".join(rect(x, 950, 130, 16, WHITE, 0) for x in range(40, 1920, 240)) + "".join(rect(k * 64, 812, 64, 30, RED if k % 2 else WHITE, 3) for k in range(31)))
    for k, (col, n, y, x0, x1, lk) in enumerate(((RED, "7", 940, -300, 1240, SHOPB), (MUSTARD, "3", 1050, -760, 620, FANC))):
        j = c.item(sh, g(seated(lk) + kart(1.0, col, n), 0, 0, 1.75), 0, y, 1, None, bleed=True)
        slide(c, j, t0 - .3, t1 - t0 + .4, x0, 0, x1, 0, ease="none")


def seated(lk):
    """A driver in a helmet, leaning into the wheel."""
    col = lk.get("shirt") or "#4F7F86"
    return g(path("M-60 -60 Q-66 -190 -6 -196 Q44 -192 44 -120 L40 -60 Z", col if isinstance(col, str) else "#4F7F86") + path("M0 -160 L86 -150", stroke=INK, sw=34) + path("M0 -160 L86 -150", stroke=col if isinstance(col, str) else "#4F7F86", sw=22)
             + f'<circle cx="-4" cy="-244" r="56" fill="{WHITE}" {p.S}/>' + path("M6 -262 H52 V-228 H6 Z", INK2, 5) + path("M-58 -262 Q-4 -310 48 -262", stroke=RED, sw=12), s=1.0)
