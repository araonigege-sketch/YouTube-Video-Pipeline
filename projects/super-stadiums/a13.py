"""Part 13: the Bernabéu goes quiet."""
from stadia import *


# "Because all of these arrangements depend on one assumption. That the building will eventually generate the income everybody expects it to."
def assumption(c, sh, t0, t1):
    bg(sh, "wall")
    ti = W(c, "one assumption", t0)
    sh.add(rect(0, 860, 1920, 220, "#B98B5A", 5))
    c.item(sh, rect(-90, -80, 180, 80, MUSTARD, 6, 6), 960, 890, 1, None)
    for k, (w, lab, col) in enumerate(((420, "LOANS", INK2), (680, "PARTNERS", BLAU), (940, "SEAT LICENCES", GRANA))):
        c.item(sh, rect(-w / 2, -110, w, 110, col, 6, 6) + T(lab, 0, -36, 50, WHITE), 960, 810 - k * 114, 1, None if k == 0 else t0 + .2 + k * .35, "down")
    c.item(sh, spurs(.0) if False else g(bernabeu(.42, crest_=True) if False else bernabeu(.42), 0, 0), 960, 468, 1, t0 + 1.2, "down")
    printed(c, sh, W(c, "income", t0) - .1, "INCOME", 1230, 850, 54, "pill")
    arrow(c, sh, W(c, "income", t0) + .1, 1120, 850, 1064, 850, INK)


# "Real Madrid has invested around €1.4 billion in rebuilding the Bernabéu."
def rm14(c, sh, t0, t1):
    bg(sh, "cork")
    pic(c, sh, t0, "bernabeu", "The Bernabéu", 700, 520, 960, 720, -2)
    c.item(sh, rect(-270, -150, 540, 300, CREAM, 6, 6) + f'<circle cy="-120" r="15" fill="{RED}" {p.S}/>', 1560, 460, 1, None, rot=3)
    pen(c, sh, W(c, "€1.4", t0) - .15, "€1.4bn", 1560, 500, 140, INK, surface="cream", sfx="scribble")


# "It now has a retractable roof," / "a pitch that can be stored away in sections," / "and a business plan built around being busy all year."
def roof_(c, sh, t0, t1):
    """The bowl from above: the roof slides shut."""
    bg(sh)
    sh.add(rect(330, 150, 1260, 780, "#C7D0D4", 7, 190) + rect(470, 250, 980, 580, "#8FA0AA", 6, 90) + g(grass(700, 400), 960, 540))
    for sd in (-1, 1):
        i = c.item(sh, rect(-245, -290, 490, 580, WHITE, 6, 20 if False else 0) + "".join(line(-245 + k * 70, -290, -245 + k * 70, 290, INK, 4, .35) for k in range(1, 7)), 960 + sd * 245, 540, 1, None, bleed=True)
        slide(c, i, t0 + .3, 1.5, sd * 430, 0, sd * 60 if False else 0, 0)


def sections(c, sh, t0, t1):
    """The ground cut open: long strips of pitch ride down and stack in the cave below."""
    bg(sh, "sky", horizon=430)
    sh.add(rect(0, 430, 1920, 650, "#B79A74", 0) + line(0, 430, 1920, 430, INK, 6) + rect(300, 430, 1320, 560, "#6F5A48", 6))
    for k in range(6):
        i = c.item(sh, rect(-520, 0, 1040, 26, TURF, 4) + rect(-520, 26, 1040, 24, STEEL, 4), 960, 910 - k * 76, 1, None)
        slide(c, i, t0 + .1 + k * .3, .9, 0, 430 - (910 - k * 76) - 24, 0, 0)
    c.item(sh, "".join(f'<circle cx="{x}" cy="0" r="13" fill="#F6E7B0" {p.S} stroke-width="4"/>' for x in range(-540, 541, 180)), 960, 466, 1, t0 + 1.0, "fade")


def busy(c, sh, t0, t1):
    bg(sh, "wall")
    L_ = ((g(p.football(66), 0, 10), WHITE), (g(guitar(.56), 0, 90), "#E9A99A"), (g(helmet(.6), 0, 0), "#CFE0DC"), (g(dinner(0, 0, .8), -20, 50), "#F3E2B8"), (g(p.briefcase(.0) if hasattr(p, "briefcase") and False else T("EXPO", 0, 24, 64), 0, 0), "#DCE6D0"))
    for k, (svg, col) in enumerate(L_):
        c.item(sh, rect(-150, -210, 300, 420, col, 6, 6) + rect(-34, -226, 68, 32, "#E7D9A6", 3, 2, .9) + svg, 290 + k * 335, 470, 1, None if k == 0 else t0 + .15 + k * .28, "drop", rot=(-2, 1.5, -1, 2, -1.5)[k])


# "But in September 2024, the club suspended concerts at the stadium" / "after residents complained about the noise."
def noise(c, sh, t0, t1):
    """A moment: past midnight, and a neighbour who cannot sleep."""
    fr = madrid(sh, True, (0,), noise=True)
    a = char(c, sh, 210, 428, .68, NEIGH, 1, "rest", "flat", t0, t1, 3)
    a.pose(t0 + .3, "facepalm").feel(t0 + .3, "angry")
    sh.add(fr)
    waves(c, sh, t0 + .05, 1120, 520, t1, 4, MUSTARD, -1, 70, 110, 1.0, 12)


def suspended(c, sh, t0, t1):
    f = concert(sh, beams=False)
    sh.add(f)
    sh.add(rect(0, 0, 1920, 1080, "#14202E", 0, 0, .35))
    printed(c, sh, t0 + .2, "SEPTEMBER 2024", 960, 90, 50, "pill")
    c.item(sh, g(sign("SUSPENDED", 760, 170, RED, WHITE, 104), 0, 0), 960, 560, 1, W(c, "suspended", t0) - .1, "drop", rot=-3)


# "Real Madrid subsequently invested in additional soundproofing."
def soundproof(c, sh, t0, t1):
    bg(sh, "wall")
    sh.add(rect(620, 90, 1180, 660, "#B9C2C6", 6))
    for k in range(8):
        x, y = 768 + (k % 4) * 295, 240 + (k // 4) * 320
        c.item(sh, rect(-140, -150, 280, 300, "#7C6C9A", 6, 8) + "".join(path(f"M{-110 + q * 74} {-118 + r_ * 84} l36 -0 l-18 50 Z", "#665684", 4) for q in range(3) for r_ in range(3)), x, y, 1, None if k < 2 else t0 + k * .28 - .2, "pop")
    a = char(c, sh, 360, 1010, 1.4, builder("curly", "#DDB592"), 1, "point", "smile", t0, t1, 3)
    c.item(sh, hardhat(1.4), 366, 1010 - 1.4 * 434, 1, None)


# "In November 2026, a half-time show at an NFL game in the stadium" / "was monitored by the city’s police, and the noise remained within the applicable limits."
def halftime(c, sh, t0, t1):
    gridiron_low(sh, True, 1.0)
    printed(c, sh, t0 + .2, "NOVEMBER 2026", 960, 110, 50, "pill")
    c.item(sh, rect(-330, -50, 660, 50, "#8A5A86", 5) + g(speaker(130, 260), -250, -50) + g(speaker(130, 260), 250, -50), 960, 960, 1, None)
    a = char(c, sh, 960, 912, .95, STAR, 1, "holdup", "open", t0, t1, 3)
    for f, x in ((-1, 640), (1, 1280)):
        waves(c, sh, t0 + .5, x, 760, t1, 3, MUSTARD, f, 60, 70, 1.0, 10)


def police_(c, sh, t0, t1):
    bg(sh, "wall")
    tn = W(c, "within", t0)
    a = char(c, sh, 520, 1000, 1.45, POLICE, 1, "present", "smile", t0, t1, 3)
    c.item(sh, policecap(1.5), 528, 1000 - 1.45 * 440, 1, None)
    c.item(sh, meter(1.6)[0], 1230, 570, 1, None)
    needle(c, sh, 1230, 570, 1.6, .05, .42, max(t0 + .1, W(c, "monitored", t0)), .7)
    c.item(sh, p.tick(150), 1640, 500, 1, tn, "pop")


# "But one half-time show isn’t a full concert."
def not_full(c, sh, t0, t1):
    """Three speakers on a helmet-sized stage against a wall of them."""
    bg(sh, "wall")
    tf = W(c, "full concert", t0)
    c.item(sh, speaker(130, 240), 420, 920, 1, None)
    c.item(sh, helmet(.7), 420, 600, 1, None)
    for k in range(12):
        c.item(sh, speaker(170, 230), 930 + (k % 4) * 190, 920 - (k // 4) * 240, 1, None if False else tf - .5 + k * .06, "up")
    c.item(sh, guitar(.8), 1700, 900, 1, tf - .3, "pop")


# "And in December 2026, the city said it had received no application for new concerts."
def no_app(c, sh, t0, t1):
    bg(sh, "wall")
    printed(c, sh, t0 + .2, "DECEMBER 2026", 330, 160, 50, "pill")
    sh.add(rect(0, 820, 1920, 260, DARKWOOD, 5))
    a = char(c, sh, 560, 1060, 1.45, CLERK, 1, "rest", "flat", t0, t1, 3)
    sh.add(rect(0, 840, 1920, 240, DARKWOOD, 5))
    c.item(sh, path("M-260 -40 L-220 60 H220 L260 -40", "#B9C2C6", 6) + rect(-300, 60, 600, 22, STEEL2, 5, 6) + T("APPLICATIONS", 0, 34, 40), 1290, 760, 1, None)
    a.pose(W(c, "no application", t0) - .1, "shrug")


# "According to the Spanish newspaper Vozpópuli, that silence had a financial cost."
def voz(c, sh, t0, t1):
    bg(sh, "desk")
    c.item(sh, newspaper("Vozpópuli", 1.2, pic_=g(bernabeu(.34), 0, 0)), 960, 560, 1, None, rot=-3)
    tf = W(c, "financial", t0)
    for k in range(4):
        j = c.item(sh, coin(46, "€"), 1420, 420 + k * 96, 1, tf - .5 + k * .12, "pop")
        slide(c, j, tf + .1 + k * .14, 1.1, 0, 0, 800, 120, ease="power1.in")


# "The club had budgeted for more than €400 million in stadium revenue, partly expecting concerts to return."
def budget(c, sh, t0, t1):
    bg(sh, "desk")
    t4, tc = W(c, "€400", t0), W(c, "partly", t0)
    c.item(sh, rect(-460, -400, 920, 800, WHITE, 6, 6) + T("BUDGET", 0, -300, 70) + rect(-370, -262, 740, 8, INK, 0) + logo("realmadrid", -360, -322, 100), 960, 550, 1, None)
    pen(c, sh, t4 - .15, "€400m+", 960, 460, 160, INK, surface="cream", sfx="scribble")
    for k, svg in enumerate((p.football(56), g(dinner(0, 0, .7), -14, 30), g(guitar(.5), 0, 80))):
        c.item(sh, svg, 700 + k * 260, 690, 1, None if k < 2 else tc + .2, "pop")
    ring(c, sh, tc + .6, 1220, 660, 110, 150, BRICK, 9)


# "The newspaper also reported that Sixth Street’s agreement had been renegotiated, extending its participation rights until March 2043,"
def y2043(c, sh, t0, t1):
    bg(sh, "wall")
    te, tm = W(c, "extending", t0), W(c, "March 2043", t0)
    c.item(sh, name_card("SIXTH STREET", 440), 430, 300, 1, None, rot=-2)
    c.item(sh, rect(0, -60, 660, 120, INK2, 6, 14), 300, 620, 1, None)
    c.item(sh, rect(0, -60, 560, 120, MUSTARD, 6, 14), 950, 620, 1, te, "fade")
    c.item(sh, path("M0 -60 V-210 L120 -170 L0 -130", RED, 6), 1510, 620, 1, tm - .2, "up")
    printed(c, sh, tm - .1, "MARCH 2043", 1430, 800, 60, "card")
    c.item(sh, sheet(250, 300, "NEW DEAL", 4, seal=RED), 1180, 330, 1, W(c, "renegotiated", t0) - .1, "drop", rot=4)


# "with a €32.5 million payment remaining outstanding under conditions linked to the stadium’s official inauguration."
def inaug(c, sh, t0, t1):
    bg(sh, "sky", horizon=860)
    clouds(c, sh, t0, t1, (300, 330, .8), (1500, 340, .7))
    t3, ti = W(c, "€32.5", t0), W(c, "official", t0)
    c.item(sh, bernabeu(.9), 960, 870, 1, None)
    sh.add(rect(250, 690, 20, 330, BRASS, 5) + rect(1650, 690, 20, 330, BRASS, 5))
    c.item(sh, rect(-690, -24, 1380, 48, RED, 6) + path("M-10 0 Q-120 -110 -140 -20 Q-130 50 -10 0 Q100 -110 130 -20 Q120 50 -10 0 M-10 0 L-70 130 M-10 0 L50 130", RED, 6), 960, 760, 1, None)
    printed(c, sh, t3 - .1, "€32.5 MILLION OUTSTANDING", 960, 200, 58, "red")
    c.item(sh, scissors(1.3), 1390, 620, 1, ti - .1, "down", rot=20)
