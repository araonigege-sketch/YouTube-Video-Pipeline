"""Part 1, the hook: a stadium designed for a sport that isn't football, before it existed."""
from stadia import *


# "In July 2015, Tottenham Hotspur signed a ten-year agreement" / "to host American football games in north London."
def signed(c, sh, t0, t1):
    bg(sh, "desk")
    tt = W(c, "ten-year", t0)
    c.item(sh, rect(-430, -360, 860, 720, WHITE, 6, 8) + T("AGREEMENT", 0, -272, 48) + "".join(rect(-340, y, w, 12, INK2, 0, 6, .25) for y, w in ((-220, 680), (62, 680), (96, 430), (300, 680))), 960, 500, 1, None)
    c.item(sh, logo("spurs", 0, 0, 190), 760, 420, 1, None)
    c.item(sh, logo("nfl", 0, 0, 180), 1160, 420, 1, W(c, "signed", t0) - .3, "pop")
    printed(c, sh, t0 + .25, "JULY 2015", 300, 200, 50, "pill")
    pen(c, sh, tt - .15, "10 years", 960, 730, 130, INK, surface="cream", sfx="scribble")


def crossing(c, sh, t0, t1):
    g_ = world_map(c, sh, {"United Kingdom": UK_FILL, "United States of America": "#8FB3D9"}, [("new_york", "london")], box=((-130, 62), (40, 12)), rotate=0)
    x, y = g_["points"]["london"]
    c.item(sh, p.pin(BRICK), x, y, .6, None)
    route(c, sh, g_, "new_york-london", t0 + .05, 1.5)
    fly(c, sh, g_, "new_york-london", t0 + .05, 1.5, helmet(.8), .55)
    printed(c, sh, W(c, "north London", t0) - .1, "NORTH LONDON", 1480, 560, 46, "tag")


# "There was just one small problem." / "The stadium didn’t exist yet."
def no_stadium(c, sh, t0, t1):
    PL.building_site(sh)
    td = W(c, "didn’t exist", t0)
    for k, x in enumerate((420, 1500)):
        c.item(sh, nfl_player(.95, (SPN, "#B8333B")[k], num=("12", "54")[k]), x, 960, 1, t0 + .15 + k * .25, "left" if k == 0 else "right")
    q = "M-430 0 L-464 -170 Q-446 -250 -286 -278 Q0 -316 286 -278 Q446 -250 464 -170 L430 0 Z"
    c.item(sh, f'<path d="{q}" fill="none" stroke="{INK}" stroke-width="7" stroke-dasharray="26 20" stroke-linecap="round"/>', 960, 880, 1, td - .1, "fade")
    c.item(sh, sign("SITE", 190, 90, MUSTARD, INK, post=110), 960, 800, 1, None)


# "So Tottenham designed something rather unusual."
def unusual(c, sh, t0, t1):
    bg(sh, "desk")
    c.item(sh, p.blueprint(1240, 720), 960, 540, 1, None)
    tu = W(c, "unusual", t0)
    for k, (svg, t) in enumerate(((grass(700, 300), t0 + .35), (gridiron(700, 300), tu - .5))):
        c.item(sh, f'<g opacity=".95">{iso(svg)}</g>', 960 + 30 - k * 60, 400 + k * 270, 1, t, "fade")
    c.item(sh, f'<path d="M-330 -70 V70 M390 -70 V70" stroke="{WHITE}" stroke-width="6" stroke-dasharray="14 12"/>', 960 - 30, 535, 1, tu - .3, "fade")


# "Beneath the grass its footballers would eventually play on," / "it installed an entirely different playing surface," / "built for a completely different sport."
def two_layers(c, sh, t0, t1):
    bg(sh)
    te, ts = W(c, "entirely", t0), W(c, "completely", t0)
    c.item(sh, iso(rect(-640, -300, 1280, 640, "#CDBE9C", 6) + gridiron(1280, 600)), 960, 700, 1, te - .5, "fade")
    o = iso(rect(-640, -300, 1280, 600, "#A07A52", 6), 0, 60) + iso(grass(1280, 600))
    i = c.item(sh, o, 960, 700, 1, None)
    slide(c, i, te - .4, 1.0, 0, 0, 0, -290)
    a = player_(c, sh, 960, 760, .8, t0, t1, 10, 0, 1)
    a.move(te - .4, 1.0, y=470)
    c.item(sh, nfl_player(.66), 1230, 800, 1, ts - .1, "pop")


# "It even built separate dressing rooms for American football teams."
def dressing(c, sh, t0, t1):
    PL.base(sh, "#D9E0E2", "#A9B4B6", 800, "wall")
    ts = W(c, "American", t0)
    for k in range(4):
        x = 250 + k * 270
        sh.add(rect(x - 112, 130, 224, 660, "#C6A982", 5, 6) + rect(x - 96, 250, 192, 380, "#B3946B", 3) + rect(x - 112, 716, 224, 74, DARKWOOD, 5, 4))
        c.item(sh, helmet(.52, SPN if k % 2 == 0 else "#31456F"), x - 8, 218, 1, None if k < 2 else t0 + .15 + k * .2, "drop")
        sh.add(g(shirt(SPN if k % 2 == 0 else "#31456F", T(str((12, 54, 7, 88)[k]), 0, 30, 60, WHITE), 1.3), x, 430))
    sh.add(g(door_(270, 520, INK2), 1560, 800) + logo("nfl", 1560, 540, 150))
    c.item(sh, nfl_player(1.15, SPN, num="21"), 1290, 1030, 1, ts - .2, "right")


# "When the stadium opened in 2019,"
def opened(c, sh, t0, t1):
    bg(sh, "cork")
    pic(c, sh, t0, "th_south", "Tottenham Hotspur Stadium", 960, 500, 1180, 720, -2)
    printed(c, sh, W(c, "2019", t0) - .1, "2019", 1660, 180, 60, "pill")


# "its grass pitch could split into three giant steel trays," / "each weighing more than 3,000 tonnes," / "and slide away underneath the South Stand in around 25 minutes."
def _slab(c, sh, k, y0, dy):
    return c.item(sh, tray(k, 1120, 630), 1180, y0 + (k - 1) * dy, 1, None, bleed=True)


def split3(c, sh, t0, t1):
    bg(sh)
    ts = W(c, "split", t0)
    sh.add(g(rect(-580, -345, 1160, 690, "#CDBE9C", 6), 1180, 540))
    for k in range(3):
        i = _slab(c, sh, k, 540, 210)
        slide(c, i, ts, .9, 0, 0, 0, (k - 1) * 62)
    sh.add(g(stand_top(470, 1000), 250, 540) + g(rect(-40, -260, 80, 520, INK2, 5, 10) + f'<g transform="rotate(-90)">{T("SOUTH STAND", 0, 15, 44, WHITE)}</g>', 250, 540))


def tonnes(c, sh, t0, t1):
    bg(sh)
    tn = W(c, "3,000", t0)
    c.item(sh, g(tray(1, 1120, 630), 0, 0), 960, 620, 1, None)
    c.item(sh, "".join(rect(x - 30, -6, 60, 36, INK2, 5, 6) + f'<circle cx="{x}" cy="40" r="26" fill="{STEEL2}" {p.S}/>' for x in range(-480, 481, 160)), 960, 752, 1, None)
    pen(c, sh, tn - .15, "3,000+ tonnes", 960, 250, 160, INK, sfx="scribble")


def away25(c, sh, t0, t1):
    bg(sh)
    t2 = W(c, "25", t0)
    sh.add(g(rect(-580, -345, 1160, 690, "#CDBE9C", 6) + gridiron(1120, 630), 1180, 540))
    for k in range(3):
        i = _slab(c, sh, k, 540, 272)
        slide(c, i, t0 + .1 + k * .35, 2.0, 0, 0, -1260, 0)
    sh.add(g(stand_top(470, 1000), 250, 540) + g(rect(-40, -260, 80, 520, INK2, 5, 10) + f'<g transform="rotate(-90)">{T("SOUTH STAND", 0, 15, 44, WHITE)}</g>', 250, 540))
    printed(c, sh, t2 - .1, "25 MINUTES", 1180, 120, 62, "card")


# "Now, why would a football club go to all that trouble?"
def why_trouble(c, sh, t0, t1):
    gridiron_low(sh, False, .0)
    a = char(c, sh, 700, 1010, 1.4, CLEANER, 1, "rest", "flat", t0, t1, 3)
    a.pose(t0 + .9, "think").look_at(t0 + .5, 1, .2)
    c.item(sh, mower(1.25), 1100, 1010, 1, None)


def mower(s=1.0):
    return g(rect(-120, -96, 190, 70, "#C8402F", 6, 14) + rect(-60, -134, 80, 42, INK2, 5, 8) + path("M-118 -70 L-236 -250 M-236 -250 H-280", stroke=INK, sw=14) + "".join(f'<circle cx="{x}" cy="-30" r="30" fill="{BLACK}" {p.S}/><circle cx="{x}" cy="-30" r="11" fill="{STEEL}"/>' for x in (-84, 46)) + path("M70 -90 Q150 -96 146 -20 H70 Z", MONEY), s=s)


# "Because Tottenham had recognised something about football stadiums" / "that was remarkably easy to overlook."
def recognised(c, sh, t0, t1):
    bg(sh, "wall")
    c.item(sh, g(spurs(.72), 0, 0), 1290, 800, 1, None)
    a = char(c, sh, 420, 1000, 1.45, SPEX, 1, "hold", "flat", t0, t1, 2)
    a.look_at(t0 + .2, 1, -.1)
    i = c.item(sh, p.magnifier(120), 800, 560, 1, None)
    slide(c, i, t0 + .4, 1.5, 0, 0, 380, 40)


def overlook(c, sh, t0, t1):
    PL.terrace_street(sh)
    sh.add(rect(0, 900, 1920, 180, "#B7AF9C", 0) + line(0, 900, 1920, 900, INK, 5))
    a = char(c, sh, 300, 1020, 1.0, SHOPA, 1, "rest", "flat", t0, t1, 2)
    a.walk(t0, t1, 820)
    b = char(c, sh, 1640, 1040, 1.05, FAN_GR, -1, "rest", "smile", t0, t1, 4)
    b.walk(t0 + .1, t1, 1240)


# "And once you understand it, a few other things start to make sense."
def make_sense(c, sh, t0, t1):
    bg(sh, "desk")
    tf = W(c, "few other", t0)
    for k, (col, svg, x, y, t) in enumerate(((SPN, logo("spurs", -14, 0, 230), 560, 540, None), (GOLD, g(fold(BLAU, 1.5), 0, 120), 960, 540, tf), (GRANA, g(guitar(.72, BRICK), 0, 90), 1360, 540, tf + .9))):
        c.item(sh, jig(WHITE, svg, k), x, y, 1, t, ("pop", "down", "up")[k])


def jig(col, inner, k=0):
    """A jigsaw piece, 400 wide."""
    a = "M-200 -190 H200 V-60 q56 -36 56 60 q0 96 -56 60 V190 H-200 V60" + (" q56 36 56 -60 q0 -96 -56 -60" if k else " V-60") + " Z"
    return path(a, col, 7) + inner


# "Like why Barcelona expects to generate €700 million" / "over the coming decades from just 2,000 seats."
def barca700(c, sh, t0, t1):
    bg(sh, "sky", horizon=860)
    c.item(sh, campnou(1.1, works=False), 960, 900, 1, None)
    pen(c, sh, W(c, "€700", t0) - .15, "€700m", 960, 260, 200, INK, sfx="scribble")


def seats2k(c, sh, t0, t1):
    bg(sh, "wall")
    ts = W(c, "2,000", t0)
    for k in range(5):
        c.item(sh, vseat(GRANA, 1.15), 320 + k * 320, 860, 1, None if k < 2 else t0 + .1 + k * .22, "up")
    printed(c, sh, ts - .1, "2,000 SEATS", 960, 330, 66, "card")


# "And why a pop concert can affect" / "how much a football club is allowed to spend on its players."
def pop_night(c, sh, t0, t1):
    f = concert(sh)
    a = char(c, sh, 960, 850, .95, STAR, 1, "holdup", "open", t0, t1, 5)
    sh.add(f)


def spend_players(c, sh, t0, t1):
    bg(sh, "wall")
    ta = W(c, "allowed", t0)
    c.item(sh, ticket("LIVE TONIGHT", 560, 260, "#E9A99A", g(guitar(.5), -60, 62, 1, 50)), 430, 480, 1, None)
    arrow(c, sh, t0 + .35, 760, 520, 980, 560, INK, -30)
    for k, x in enumerate((1160, 1420, 1680)):
        q = player_(c, sh, x, 1000, 1.25, t0, t1, (9, 10, 7)[k], k, 3 + k)
        if k:
            q.enter(ta - .3 + k * .25, "right", .5)
