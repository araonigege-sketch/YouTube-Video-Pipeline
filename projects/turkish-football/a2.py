"""Part 2: two currencies at once."""
from bench import *


# "To answer that, you have to start with the currency."
def currency(c, sh, t0, t1):
    bg(sh)
    tc = W(c, "currency.", t0)
    c.item(sh, note(900, 400, "", None, "₺"), 960, 540, 1, t0 + .15, "pop")
    c.item(sh, p.magnifier(130), 1330, 660, 1, tc - .6, "right")


# "In December 2012, one euro cost about 2.36 Turkish lira."
def lira2012(c, sh, t0, t1):
    bg(sh)
    to, tl = W(c, "one euro", t0), W(c, "2.36", t0)
    c.item(sh, p.calendar("2012", "", 230, 200, INK2), 250, 230, 1, t0 + .05, "pop")
    c.item(sh, coin(150), 560, 580, 1, to - .1, "pop")
    sh.add(T("=", 880, 620, 130, INK))
    c.item(sh, bundle(1, 330, "₺"), 1310, 640, 1, tl - .3, "pop")
    pen(c, sh, tl - .1, "₺2.36", 1310, 520, 170, INK, sfx="scribble")


# "By December 2026, it cost around 55."
def lira2026(c, sh, t0, t1):
    bg(sh)
    tl = W(c, "around", t0)
    c.item(sh, p.calendar("2026", "", 230, 200, RED), 250, 230, 1, None)
    c.item(sh, coin(150), 560, 580, 1, None)
    sh.add(T("=", 880, 620, 130, INK))
    for k in range(3):
        c.item(sh, bundle(14 + (k == 1) * 3, 200, "₺"), 1130 + k * 230, 960, 1, tl - .7 + k * .12, "up")
    pen(c, sh, tl + .05, "₺55", 1310, 420, 230, RED, sfx="scribble")


# "Over that period, the lira has lost more than 95%" / "of its value against the euro."
def lost95(c, sh, t0, t1):
    bg(sh)
    tl = W(c, "lost", t0)
    i = c.item(sh, note(1000, 450, "", None, "₺"), 960, 440, 1, None)
    c.tween(i, tl - .2, 1.1, "translate(0 0) scale(1)", "translate(0 0) scale(0.05)", "power2.inOut")
    sh.add(f'<rect x="460" y="215" width="1000" height="450" rx="14" fill="none" stroke="{INK2}" stroke-width="5" stroke-dasharray="20 18" opacity=".7"/>')
    printed(c, sh, W(c, "value", t0) - .1, "THE LIRA AGAINST THE EURO", 960, 800, 44)


# "That matters because Turkish clubs live in two currencies at once."
def two_boats(c, sh, t0, t1):
    sh.surface = "sky"
    sh.add(rect(0, 0, 1920, 1080, "#DCE7E2", 0) + istanbul(700) + rect(0, 700, 1920, 380, "#9FC3CC", 0) + f'<line x1="0" y1="700" x2="1920" y2="700" {p.S} stroke-width="5"/>')
    tt = W(c, "two", t0)
    def boat(sym, col):
        return f'<path d="M-250 0 H250 Q220 120 150 130 H-150 Q-220 120 -250 0 Z" fill="{col}" {p.S}/><circle cy="62" r="46" fill="{CREAM}" {p.S} stroke-width="5"/>' + T(sym, 0, 82, 58)
    a = c.item(sh, boat("₺", LIRA), 690, 830, 1, None)
    b = c.item(sh, boat("€", EURO), 1230, 830, 1, None)
    ch = char(c, sh, 960, 860, 1.35, FBP, 0, "relaxed", "flat", t0, t1, 1)
    ch.pose(t0 + .05, None, .05, legL=26, legR=26)
    ch.pose(tt, "shrug").feel(tt, "worried")
    c.tween(a, t0 + .3, 1.8, "translate(0 0) scale(1)", "translate(-26 6) scale(1)", "sine.inOut")
    c.tween(b, t0 + .3, 1.8, "translate(0 0) scale(1)", "translate(26 6) scale(1)", "sine.inOut")


def _icon(k):
    return (ticket("", 300, 150, MUSTARD, f'<g transform="translate(-50 0) scale(.62)">{p.football(60)}</g>'),
            rect(-150, -95, 300, 190, GSR, 6, 18) + f'<circle cx="-78" r="44" fill="{CREAM}" {p.S} stroke-width="4"/>' + rect(-10, -40, 130, 18, CREAM, 0, 9) + rect(-10, 0, 90, 18, CREAM, 0, 9),
            f'<g transform="translate(0 8)">{shirt(SKY, rect(-38, -34, 76, 46, WHITE, 4, 6), .95)}</g>')[k]


# "Much of their income, from tickets, season tickets and domestic sponsors, is earned in lira."
def in_lira(c, sh, t0, t1):
    bg(sh)
    tl = W(c, "earned", t0)
    for k, w in enumerate(("tickets,", "season tickets", "domestic")):
        c.item(sh, _icon(k), 400 + k * 560, 330, 1, (W(c, w, t0) - .15) if k else t0 + .02, "pop")
        arrow(c, sh, tl - .3 + k * .1, 400 + k * 560, 470, 760 + k * 200, 640, INK, 0, 9, .35)
    c.item(sh, note(660, 290, "", None, "₺"), 960, 820, 1, tl, "up")


# "But international transfer fees," / "and the contracts of many foreign players, are priced in euros."
def in_euros(c, sh, t0, t1):
    src = ("paris", "milan", "madrid", "munich", "amsterdam")
    g = eu_map(c, sh, {"Turkey": TR_FILL}, [(s, "istanbul") for s in src], dx=-20)
    tp = W(c, "players,", t0)
    te = W(c, "priced", t0)
    x, y = g["points"]["istanbul"]
    for k, s in enumerate(src):
        route(c, sh, g, f"{s}-istanbul", t0 + .5 + k * .2, 1.1, INK2, 7)
        q = g["points"][s]
        c.item(sh, f'<g transform="scale(.55)">{shirt((SKY, WHITE, MUSTARD, "#9DB07C", BRICK)[k])}</g>', q[0], q[1], 1, t0 + .15 + k * .12, "pop")
    c.item(sh, stad(200), x + 10, y + 40, 1, None)
    for k, s in enumerate(src):
        q = g["points"][s]
        c.item(sh, coin(36), q[0] + 62, q[1] + 36, 1, te - .1 + k * .1, "pop")


HOUSE_X = 1130


def _house(sh):
    ist_bg(sh, 880)
    sh.add(f'<g transform="translate({HOUSE_X} 880)">{house(2.3, "#E2CDB6", "#7A5434")}</g>')


# "Imagine being paid in lira while your landlord insists the rent is paid in euros."
def landlord(c, sh, t0, t1):
    _house(sh)
    tl, te = W(c, "landlord", t0), W(c, "euros.", t0)
    a = char(c, sh, 460, 1010, 1.4, TENANT, 1, "rest", "smile", t0, t1, 1)
    b = char(c, sh, 1560, 1010, 1.4, LANDLORD, -1, "rest", "flat", t0, t1, 2)
    a.pose(t0 + .3, "present")
    hx, hy = hand_xy(460, 1010, 1.4, "present")
    c.item(sh, note(240, 110, "", None, "₺"), hx + 60, hy - 30, 1, t0 + .4, "pop")
    b.pose(tl, "hips").shake_head(tl + .6, 3).feel(tl + .4, "smug")
    c.item(sh, sign("RENT: €", 330, 100, WHITE, INK, 58), HOUSE_X, 330, 1, te - .7, "drop")
    a.feel(te, "worried")


# "Even if the rent never goes up," / "it gets more expensive every time your currency weakens."
def rent_same(c, sh, t0, t1):
    bg(sh)
    tn, te, tw = W(c, "never", t0), W(c, "expensive", t0), W(c, "weakens.", t0)
    sh.add(rect(200, 900, 1520, 14, INK, 0, 7) + f'<g transform="translate(560 900)">{house(1.7, "#E2CDB6", "#7A5434")}</g>')
    c.item(sh, sign("RENT: €", 330, 100, WHITE, INK, 58), 560, 290, 1, None)
    sh.add(T("=", 930, 790, 110, INK))
    n0 = c.item(sh, bundle(5, 300, "₺"), 1340, 900, 1, t0 + .2, "pop")
    for k, t in enumerate((te - .3, te + .5, tw - .1)):
        c.item(sh, f'<g transform="translate(0 {-125 - k * 125})">{bundle(5, 300, "₺")}</g>', 1340, 900, 1, t, "drop")


# "Turkish clubs face the same mismatch."
def mismatch(c, sh, t0, t1):
    bg(sh, "wall")
    tm = W(c, "same", t0)
    a = char(c, sh, 560, 1000, 1.45, GSP, 1, "present", "flat", t0, t1, 1)
    b = player(c, sh, "gs", 1360, 1000, 1.45, -1, "rest", "smile", "9", 0, t0, t1, 2, skin="#8A5A3A")
    hx, hy = hand_xy(560, 1000, 1.45, "present")
    c.item(sh, note(220, 100, "", None, "₺"), hx + 50, hy - 30, 1, None)
    s_ = sheet(210, 270, "CONTRACT", 0, big="€")
    c.item(sh, s_, 1110, 560, 1, t0 + .3, "pop")
    a.feel(tm + .3, "worried")


# "It isn’t total. Ticket prices can rise with inflation,"
def tickets_rise(c, sh, t0, t1):
    bg(sh)
    tt, tr = W(c, "Ticket", t0), W(c, "rise", t0)
    i = c.item(sh, ticket("", 560, 270, MUSTARD, f'<g transform="translate(-70 0)">{p.football(62)}</g>'), 860, 640, 1, None)
    move(c, i, tr - .1, .9, 0, 0, 0, -160)
    arrow(c, sh, tr, 1290, 700, 1290, 400, MONEY, 0, 18, .5)


# "and UEFA prize money and some sponsorship deals arrive in foreign currency."
def foreign_income(c, sh, t0, t1):
    bg(sh)
    tu, ts, ta = W(c, "UEFA", t0), W(c, "sponsorship", t0), W(c, "arrive", t0)
    c.item(sh, badge("ucl", 230), 660, 420, 1, tu - .1, "pop")
    c.item(sh, f'<g transform="scale(1.6)">{shirt(SKY, rect(-38, -34, 76, 46, WHITE, 4, 6))}</g>', 1260, 420, 1, ts - .1, "pop")
    c.item(sh, coin(80), 660, 730, 1, ta, "drop")
    c.item(sh, coin(80, "$"), 1260, 730, 1, ta + .15, "drop")


# "But a player can become far more expensive in lira" / "without a single word of his contract changing."
def same_words(c, sh, t0, t1):
    bg(sh, "desk")
    tf, tw = W(c, "far more", t0), W(c, "without", t0)
    s_, ys = big_sheet(600, 820, 8, "CONTRACT", "€€€")
    c.item(sh, s_, 560, 540, 1, t0 + .02, "up")
    for k in range(5):
        c.item(sh, f'<g transform="translate(0 {-k * 125})">{bundle(5, 330, "₺")}</g>', 1360, 960, 1, tf - .3 + k * .22, "drop")
    m = c.item(sh, p.magnifier(110), 560, 420, 1, tw - .1, "pop")
    move(c, m, tw + .3, 1.6, -130, -40, 130, 260)
