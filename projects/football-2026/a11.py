"""Part 11: MLS moves its calendar, Brazil's divided league, and the four answers to one question."""
from bench import *
import places as PL


# "Major League Soccer tried something else entirely."
def mls_else(c, sh, t0, t1):
    sh.surface = "paper"
    g = project({"projection": "mercator", "fit": {"points": [[-128, 24], [-64, 54]], "pad": 40}, "countries": ["United States of America", "Canada", "Mexico", "Cuba"], "points": {"c": [-98, 39.5]}})
    sh.add("".join(f'<path d="{d}" fill="{"#D9A79C" if n == "United States of America" else LAND}" stroke="{INK if n == "United States of America" else SEA_LINE}" stroke-width="{4 if n == "United States of America" else 2.5}" data-bleed="1"/>' for n, d in sorted(g["paths"].items(), key=lambda q: q[0] == "United States of America")))
    x, y = g["points"]["c"]
    c.item(sh, badge("mls", 220), x, y, 1, t0 + .15, "pop")


# "From 2026, its matches became part of a standard Apple TV subscription instead of a separate Season Pass,"
def apple_tv(c, sh, t0, t1):
    bg(sh, "wall")
    ts = W(c, "standard", t0)
    c.item(sh, telly(760, 450, "apple", 190), 700, 440, 1, None)
    c.item(sh, badge("mls", 120), 700, 860, 1, ts - .6, "pop")
    k = c.item(sh, ticket("SEASON PASS", 440, 220, "#8FB3D9", f'<g transform="translate(-50 36)">{p.football(42)}</g>'), 1500, 440, 1, None)


# "and on 3 December, it unveiled a new format for its move to a European-style calendar from July 2027."
def unveiled(c, sh, t0, t1):
    bg(sh, "wall")
    c.item(sh, calendar("DECEMBER", "3", 1.0), 380, 330, 1, None, rot=-3)
    a = char(c, sh, 760, 1000, 1.4, dict(INV3, tie=RED), 1, "rest", "smile", t0, t1, 1)
    a.pose(t0 + .6, "present")
    c.item(sh, poster(620, 440, logo("mls", 0, -50, 210) + T("NEW FORMAT", 0, 160, 58)), 1360, 480, 1, W(c, "unveiled", t0) - .1, "pop")


def euro_calendar(c, sh, t0, t1):
    bg(sh)
    tj = W(c, "July", t0)
    ms = "JFMAMJJASOND"
    for k, m in enumerate(ms):
        c.item(sh, rect(-58, -58, 116, 116, CREAM, 5, 8) + T(m, 0, 20, 58), 245 + k * 130, 330, 1, None)
    for k in range(10):
        c.item(sh, rect(-58, -12, 116, 24, "#D9A79C", 4, 6), 245 + (k + 1) * 130, 430, 1, None)
    sea = "JASONDJFMAM"
    for k, m in enumerate(sea):
        c.item(sh, rect(-58, -58, 116, 116, "#CFE0F0", 5, 8) + T(m, 0, 20, 58), 310 + k * 130, 700, 1, t0 + .2 + k * .12, "pop")
    printed(c, sh, tj - .1, "FROM JULY 2027", 960, 900, 58, "pill")


# "Easier to find, easier to trade players with Europe, and still recognisably American."
def easier(c, sh, t0, t1):
    tt = W(c, "easier to trade", t0)
    g = world_map(c, sh, {"United States of America": "#D9A79C"}, [("new_york", "london"), ("madrid", "florida")], ((-128, 64), (30, 8)), rotate=50)
    x, y = g["points"]["new_york"]
    c.item(sh, badge("mls", 110), g["points"]["la"][0] + 180, y + 10, 1, None)
    for k, (key, col) in enumerate((("new_york-london", RED), ("madrid-florida", "#24408E"))):
        route(c, sh, g, key, tt - .1 + k * .3, .9)
        fly(c, sh, g, key, tt - .1 + k * .3, 1.0, shirt(col, "", .8), .8)
    c.item(sh, flag("us", 160, 106), g["points"]["la"][0] + 380, y + 10, 1, W(c, "American.", t0) - .2, "pop")


# "In Brazil, the problem was more basic still."
def in_brazil(c, sh, t0, t1):
    sh.surface = "paper"
    g = project({"projection": "mercator", "fit": {"points": [[-76, -35], [-30, 7]], "pad": 10}, "countries": ["Brazil", "Argentina", "Uruguay", "Paraguay", "Bolivia", "Peru", "Colombia", "Venezuela", "Guyana", "Suriname", "France", "Ecuador", "Chile", "Panama"], "points": {"c": [-52, -11]}})
    sh.add("".join(f'<path d="{d}" fill="{"#A9CBA0" if n == "Brazil" else LAND}" stroke="{INK if n == "Brazil" else SEA_LINE}" stroke-width="{5 if n == "Brazil" else 2.5}" data-bleed="1"/>' for n, d in sorted(g["paths"].items(), key=lambda q: q[0] == "Brazil")))
    x, y = g["points"]["c"]
    c.item(sh, flag("br", 250, 166), x, y, 1, t0 + .15, "pop")


# "In April, the Brazilian federation showed clubs a study arguing that their league was badly undervalued."
def cbf_study(c, sh, t0, t1):
    bg(sh, "wall")
    a = char(c, sh, 420, 1000, 1.4, BRAZ, 1, "rest", "flat", t0, t1, 2)
    a.pose(t0 + .4, "present")
    c.item(sh, rect(-420, -270, 840, 540, WHITE, 6, 8), 1230, 440, 1, None)
    c.item(sh, badge("cbf", 130), 420, 215, 1, None)
    c.item(sh, shirt("#F2D13C", "", 1.5, "#2F9A5A"), 1230, 430, 1, t0 + .8, "pop")


# "Around 140 million Brazilians support a club,"
def fans140(c, sh, t0, t1):
    bg(sh)
    tn = W(c, "140", t0)
    cols = (BLACK, "#C8202F", "#1F7A4A", "#22385E", WHITE, "#4F86C6")
    for k in range(30):
        c.item(sh, person_bg(0, 0, .95, cols[(k * 5 + k // 10) % 6], SKINS[(k * 2 + 1) % 5], ("#22282C", "#5A4632", "#22282C")[k % 3]), 260 + (k % 10) * 155, 570 + k // 10 * 175, 1, None if k < 10 else t0 + (k - 10) * .05, "up")
    pen(c, sh, tn - .1, "140 million", 960, 260, 190, INK, sfx="scribble")


# "yet the league’s revenue was less than a third of the Bundesliga’s."
def less_third(c, sh, t0, t1):
    bg(sh)
    tb = W(c, "Bundesliga", t0)
    sh.add(rect(420, 900, 1080, 14, INK, 0, 7))
    solid(c, sh, 1220, 900, 320, 640, "#C8202F", t0 + .7, inner=f'<g transform="translate(0 -330)"><rect x="-100" y="-90" width="200" height="180" rx="12" fill="{WHITE}" {p.S} stroke-width="5"/>{logo("bundesliga", 0, 0, 150)}</g>')
    solid(c, sh, 700, 900, 320, 195, "#2F9A5A", t0, inner=f'<g transform="translate(0 -98)">{flag("br", 150, 100)}</g>')
    printed(c, sh, W(c, "less than", t0) + .2, "LESS THAN A THIRD", 700, 610, 50, "card")


# "Part of the reason is that Brazil doesn’t sell its league as one product."
def not_one(c, sh, t0, t1):
    bg(sh, "wall")
    td = W(c, "one product.", t0)
    box = lambda s_: rect(-230, -260, 460, 260, "#C9A46A", 6, 6) + rect(-246, -300, 492, 60, "#B98F56", 6, 6) + s_
    halves(c, sh, 960, 700, 760, 430, f'<g transform="translate(0 208) scale(1.42)">{box(T("BRASILEIRÃO", 0, -100, 60))}</g>', td - .1, gap=330, drop=0, d=.8, rot=6)


# "Its clubs are split between two rival commercial blocs, LIBRA and Futebol Forte União,"
def two_blocs(c, sh, t0, t1):
    split_floor(sh, "#DDE6D2", "#E3DCCB")
    tl, tf = W(c, "LIBRA", t0), W(c, "Futebol Forte", t0)
    cols = (BLACK, "#C8202F", "#1F7A4A", WHITE, "#22385E", "#8A2A3A")
    for q in range(2):
        for k in range(9):
            if q == 1 or k < 9:
                c.item(sh, gshield(cols[(k + q * 2) % 6], 96), 250 + q * 960 + (k % 3) * 230, 470 + k // 3 * 190, 1, t0 + .05 + k * .05 + q * .25, "pop")
    for q, (n, tx, t) in enumerate((("libra", "LIBRA", tl), ("ffu", "FORTE UNIÃO", tf))):
        if L(n):
            c.item(sh, badge(n, 110), 480 + q * 960, 220, 1, t - .1, "pop")
        else:
            printed(c, sh, t - .1, tx, 480 + q * 960, 230, 64, "card")


# "and which one sells a match depends on who is playing at home."
def who_home(c, sh, t0, t1):
    PL.pitch(sh, False, "", INK2, .8, seed=7)
    th = W(c, "at home.", t0)
    a = player(c, sh, "plain", 620, 1000, 1.35, 1, "rest", "flat", 10, 1, t0, t1, 1, shirt="#C8202F", socks="#C8202F")
    b = player(c, sh, "plain", 1300, 1000, 1.35, -1, "rest", "flat", 9, 2, t0, t1, 2, shirt="#1F7A4A", socks="#1F7A4A")
    c.item(sh, p.football(44), 960, 960, 1, None)
    i = c.item(sh, telly(260, 150), 620, 185, 1, t0 + .4, "pop")
    slide(c, i, th - .6, .7, 0, 0, 680, 0)


# "On 29 December, the technical arm of Brazil’s competition authority recommended that from 2030, the clubs sell their rights together."
def cade(c, sh, t0, t1):
    bg(sh, "sky")
    c.item(sh, calendar("DECEMBER", "29", 1.0), 330, 280, 1, None)
    c.item(sh, tower_block(logo("cade", 0, 0, 90, 220) if L("cade") else T("CADE", 0, 30, 84), 1.05, "#E9DFC4"), 1100, 890, 1, None)
    printed(c, sh, W(c, "competition", t0) - .1, "COMPETITION AUTHORITY", 1100, 975, 44)


def together(c, sh, t0, t1):
    bg(sh, "wall")
    tt = W(c, "together.", t0)
    cols = (BLACK, "#C8202F", "#1F7A4A", WHITE, "#22385E", "#8A2A3A", "#4F86C6", GOLD)
    box_ = lambda: rect(-300, -260, 600, 260, "#C9A46A", 6, 6)
    for k in range(8):
        i = c.item(sh, gshield(cols[k], 100), 260 + k * 200, 330, 1, None)
        slide(c, i, tt - 1.1 + k * .07, .7, 0, 0, 960 - (260 + k * 200) + (k - 3.5) * 62, 370)
    c.item(sh, box_() + T("ONE PRODUCT", 0, -100, 66), 960, 990, 1, None)
    printed(c, sh, W(c, "2030,", t0 - 4) if W(c, "2030,", t0 - 4) > t0 else t0 + .1, "FROM 2030", 960, 150, 54, "pill")


# "The existing contracts run until 2029, and it’s a recommendation, not a final ruling."
def until2029(c, sh, t0, t1):
    bg(sh, "desk")
    tr, tn = W(c, "recommendation,", t0), W(c, "not a final", t0)
    s_, ys = big_sheet(560, 740, 8, "CONTRACT")
    c.item(sh, s_, 520, 540, 1, None, rot=-3)
    printed(c, sh, W(c, "2029,", t0) - .1, "UNTIL 2029", 520, 770, 54, "card")
    printed(c, sh, tr - .1, "RECOMMENDATION", 1340, 400, 58, "card")
    printed(c, sh, tn, "FINAL RULING", 1310, 620, 58, "card")
    c.item(sh, cross(76), 1640, 620, 1, tn + .4, "pop")


# "But it points to one of football’s oldest lessons." / "A league is usually worth more when it’s sold as one."
def lesson(c, sh, t0, t1):
    bg(sh, "wall")
    c.item(sh, rect(-520, -300, 1040, 600, "#2F5B4A", 14, 8) + rect(-540, 300, 1080, 30, DARKWOOD, 5), 960, 440, 1, None)
    a = char(c, sh, 270, 1010, 1.35, HOST, 1, "rest", "smile", t0, t1, 9)
    a.pose(t0 + .3, "present")
    for k in range(6):
        c.item(sh, gshield(GCOLS[k % 5], 110), 620 + k * 136, 420, 1, t0 + .2 + k * .2, "pop")


def sold_as_one(c, sh, t0, t1):
    bg(sh, "wall")
    c.item(sh, rect(-520, -300, 1040, 600, "#2F5B4A", 14, 8) + rect(-540, 300, 1080, 30, DARKWOOD, 5), 960, 440, 1, None)
    a = char(c, sh, 270, 1010, 1.35, HOST, 1, "present", "smile", t0, t1, 9)
    tw = W(c, "worth", t0)
    for k in range(6):
        i = c.item(sh, gshield(GCOLS[k % 5], 110), 620 + k * 136, 420, 1, None)
        slide(c, i, t0 + .2, .8, 0, 0, 960 - (620 + k * 136) + (k - 2.5) * 74, 20)
    pen(c, sh, W(c, "sold as", t0) - .5, "sold as one", 960, 640, 130, CREAM, surface="#2F5B4A", sfx="scribble")


# "So in 2026, French football decided to hand more of the risk of selling its matches to someone else."
def recap_fr(c, sh, t0, t1):
    bg(sh, "cork")
    c.item(sh, poster(560, 420, f'<g transform="translate(-120 10)">{logo("ligue1", 0, 0, 170)}</g><g transform="translate(140 110)">{weight("RISK", .62)}</g>'), 560, 330, 1, t0 + .05, "drop", rot=-2)
    _recap(c, sh, 0)


def recap_en(c, sh, t0, t1):
    bg(sh, "cork")
    _recap(c, sh, 1)
    c.item(sh, poster(560, 420, f'<g transform="translate(-120 10)">{pl_badge(110, False)}</g><g transform="translate(150 110)">{weight("RISK", .62)}</g>'), 1360, 330, 1, t0 + .05, "drop", rot=2)


def recap_us(c, sh, t0, t1):
    bg(sh, "cork")
    _recap(c, sh, 2)
    c.item(sh, poster(560, 420, f'<g transform="translate(-130 10)">{logo("mls", 0, 0, 180)}</g><g transform="translate(130 10)">{telly(210, 124, "apple", 56)}</g>'), 560, 800, 1, t0 + .05, "drop", rot=2)


def recap_br(c, sh, t0, t1):
    bg(sh, "cork")
    _recap(c, sh, 3)
    c.item(sh, poster(560, 420, f'<g transform="translate(-130 10)">{flag("br", 200, 133)}</g>' + "".join(f'<g transform="translate({60 + k * 80} {-60 + (k % 2) * 130})">{gshield(col, 66)}</g>' for k, col in enumerate((BLACK, "#1F7A4A", "#22385E")))), 1360, 800, 1, t0 + .05, "drop", rot=-2)


def _recap(c, sh, n):
    """The answers already pinned to the board."""
    q = [(560, 330, -2, f'<g transform="translate(-120 10)">{logo("ligue1", 0, 0, 170)}</g><g transform="translate(140 110)">{weight("RISK", .62)}</g>'),
         (1360, 330, 2, f'<g transform="translate(-120 10)">{pl_badge(110, False)}</g><g transform="translate(150 110)">{weight("RISK", .62)}</g>'),
         (560, 800, 2, f'<g transform="translate(-130 10)">{logo("mls", 0, 0, 180)}</g><g transform="translate(130 10)">{telly(210, 124, "apple", 56)}</g>')]
    for x, y, r_, s_ in q[:n]:
        c.item(sh, poster(560, 420, s_), x, y, 1, None, rot=r_)
