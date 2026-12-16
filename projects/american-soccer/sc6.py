"""Part 6 — the new calendar, the new format, the hybrid; the mid-video subscribe line."""
import math

from common import (BANKER, COMMISH, EURO_FAN, HOST, INVESTOR, MLS_EXEC, MLS_EXEC2, NAVY, OWNER_A, OWNER_B, US_FAN, C, Char, K, L, PH,
                    W, X, Y, bg, cal, char, crest, door, label, logo, money_pile, p, player, shield, tv_screen, us_map,
                    INK, INK2, CREAM, MUSTARD, MONEY, BRICK, SKY, WOOD, WHITE)
from sc3 import mls_badge
from sc5 import apple_badge

MONTHS = ["JAN", "FEB", "MAR", "APR", "MAY", "JUN", "JUL", "AUG", "SEP", "OCT", "NOV", "DEC"]
EU_EXEC = dict(hair="side", hair_color="#8A6A3A", **C.executive("navy", tie="#2F5D9E", pin=MUSTARD))
GROUP_COLS = [BRICK, NAVY, MONEY, MUSTARD, "#5B3A8C"]


def month_strip(c, sh, t, y=560, x0=180, w=1560, order=MONTHS, how="fade"):
    """Twelve month boxes in a row; returns {month: (x, width)}."""
    cw = w / len(order)
    out = {}
    for k, m in enumerate(order):
        x = x0 + k * cw
        out[m] = (x + cw / 2, cw)
        c.item(sh, f'<rect x="{-cw / 2 + 4}" y="-50" width="{cw - 8}" height="100" rx="10" fill="{WHITE}" {p.S} stroke-width="4"/>'
               + p._t(m, 0, 12, 30, INK), x + cw / 2, y, 1, None if t is None else t + k * 0.02, how)
    return out


def season_band(c, sh, t, strip, a, b, y, color, text, wrap=False, d=0.9, tx=0.5):
    """A band over the months a..b (inclusive) drawn left to right."""
    xa = strip[a][0] - strip[a][1] / 2
    xb = strip[b][0] + strip[b][1] / 2
    i = c.uid("band")
    w = xb - xa
    sh.add(f'<g transform="translate({xa:.0f} {y})"><g id="{i}" transform="translate(0 0) scale(0.001 1)">'
           f'<rect x="0" y="-36" width="{w:.0f}" height="72" rx="36" fill="{color}" {p.S} stroke-width="5"/>'
           + p._t(text, w * tx, 12, 32, WHITE) + '</g></g>')
    c.tween(i, t, d, "translate(0 0) scale(0.001 1)", "translate(0 0) scale(1 1)", "power2.inOut")
    return i


# 615.1 "Back in November 2025, the same month as the Apple changes,"
def nov_2025(c, sh, t0, t1):
    bg(sh, "cork")
    cal(c, sh, t0 + 0.05, "NOVEMBER", "2025", 760, 500, 1.3)
    c.item(sh, apple_badge(110), 1340, 440, 1, W(c, "Apple changes,", t0) - 0.3, "pop", rot=6)
    label(c, sh, W(c, "same month", t0), "SAME MONTH", 1340, 660, "tag", 44)


# 619.6 "the owners also voted to change the calendar."
def owners_vote(c, sh, t0, t1):
    bg(sh, "wall")
    tv = W(c, "voted", t0)
    for k, look in enumerate((OWNER_A, OWNER_B, INVESTOR, MLS_EXEC2, BANKER)):
        ch = char(c, sh, 340 + k * 310, 960, 0.95, look, face=0, t0=t0, t1=t1, seed=1 + k)
        ch.pose(tv + k * 0.08, "fistup").mouth(tv + k * 0.08, "grin")
    c.item(sh, f'<rect x="-820" y="0" width="1640" height="44" fill="{WOOD}" {p.S}/><rect x="-800" y="44" width="1600" height="200" fill="#8E6A48" {p.S}/>', 960, 800, 1, None)
    c.item(sh, p.calendar("SEASON", "NEW", 300, 280, BRICK), 960, 260, 0.8, W(c, "calendar.", t0) - 0.3, "pop")
    label(c, sh, tv, "OWNERS VOTE", 1580, 200, "tag", 44)


# 622.9 "Since 1996, the season has run from spring to autumn, like baseball."
def spring_autumn(c, sh, t0, t1):
    bg(sh, "paper")
    strip = month_strip(c, sh, None, 560)
    label(c, sh, t0, "SINCE 1996", 960, 200, "tag", 48)
    season_band(c, sh, W(c, "spring", t0) - 0.1, strip, "MAR", "DEC", 440, "#2F5D9E", "MLS SEASON")
    tb = W(c, "baseball.", t0)
    lg = logo("mlb", 0, 0, 90)
    c.item(sh, f'<rect x="-110" y="-80" width="220" height="160" rx="16" fill="{WHITE}" {p.S}/>' + (lg or p._t("MLB", 0, 18, 50, INK)),
           960, 820, 1, tb - 0.3, "pop")
    label(c, sh, tb, "LIKE BASEBALL", 1360, 820, "plain", 46)


# 628.3 "From July 2027, after a short 14-game Sprint Season,"
def sprint_season(c, sh, t0, t1):
    bg(sh, "paper")
    ts = W(c, "14-game", t0) - 0.2
    box = f'<rect x="-300" y="-110" width="600" height="220" rx="20" fill="{MUSTARD}" {p.S}/>' + p._t("SPRINT SEASON", 0, -20, 50, INK) + p._t("14 GAMES", 0, 56, 44, INK)
    c.item(sh, box, 560, 520, 1, ts, "pop")
    c.item(sh, f'<path d="M-90 -24 L60 -24 L60 -56 L120 0 L60 56 L60 24 L-90 24 Z" fill="{INK}" {p.S} stroke-width="4"/>', 1000, 520, 1, ts + 0.4, "pop")
    cal(c, sh, t0 + 0.1, "JULY", "2027", 1400, 520, 1.1, tab=MONEY)
    label(c, sh, ts + 0.2, "SHORT", 560, 330, "red", 40)


# 631.3 "it will run from summer to spring, like most of Europe, with a winter break from December to February."
def summer_spring(c, sh, t0, t1):
    bg(sh, "paper")
    order = MONTHS[6:] + MONTHS[:6]
    strip = month_strip(c, sh, None, 640, order=order)
    label(c, sh, t0, "FROM 2027", 300, 180, "tag", 44)
    ts = W(c, "summer to spring,", t0) - 0.3
    season_band(c, sh, ts, strip, "JUL", "MAY", 520, MONEY, "NEW MLS SEASON", d=1.1, tx=0.2)
    te = W(c, "Europe,", t0)
    for k, f in enumerate((Y.flag_en, Y.flag_it, Y.flag_es, Y.flag_fr)):
        c.item(sh, f(110, 74), 900 + k * 150, 230, 1, te - 0.2 + k * 0.08, "pop")
    tw = W(c, "winter break", t0)
    xa = strip["DEC"][0] - strip["DEC"][1] / 2
    xb = strip["FEB"][0] + strip["FEB"][1] / 2
    snow = (f'<rect x="0" y="-44" width="{xb - xa:.0f}" height="88" rx="16" fill="#E4EEF0" {p.S} stroke-width="5"/>'
            + "".join(f'<g transform="translate({(xb - xa) * (j + 0.5) / 3:.0f} 0)">{p.snowflake(22, NAVY)}</g>' for j in range(3)))
    c.item(sh, snow, xa, 520, 1, tw - 0.1, "fade")
    label(c, sh, tw, "WINTER BREAK", (xa + xb) / 2, 820, "tag", 40)


# 640.6 "The logic is simple."
def logic_simple(c, sh, t0, t1):
    bg(sh, "wall")
    host = char(c, sh, 960, 1010, 1.4, HOST, face=0, t0=t0, t1=t1, seed=6)
    host.pose(t0 + 0.1, "present").mouth(t0 + 0.1, "grin")
    c.item(sh, p.bulb(), 1180, 320, 0.6, t0 + 0.3, "pop")


# 642.2 "In 2026, MLS clubs earned a record $218 million from selling players."
def sold_218(c, sh, t0, t1):
    bg(sh, "sky")
    c.item(sh, mls_badge(80), 260, 200, 1, t0 + 0.05, "pop")
    c.item(sh, Y.flag_en(110, 74), 1680, 200, 1, t0 + 0.1, "pop")
    pl = player(c, sh, "generic_a", 420, 1010, 1.15, face=1, number="8", t0=t0, t1=t1, seed=7, crest=None)
    tsel = W(c, "selling", t0)
    pl.walk(t0 + 0.4, tsel + 0.4, 1500, step=0.24)
    bag = c.item(sh, p.money_bag("$"), 1500, 800, 1.0, None)
    c.tween(bag, t0 + 0.5, 1.4, "translate(0 0) scale(1)", "translate(-1080 40) scale(1)", "power2.inOut")
    c.handwrite(sh, W(c, "$218", t0) - 0.1, "$218 million", 640, 420, 100, INK, d=0.8)
    label(c, sh, W(c, "record", t0), "A RECORD", 1060, 290, "pill", 46)


# 649.7 "If you want to keep doing business with European clubs,"
def euro_business(c, sh, t0, t1):
    bg(sh, "wall")
    a = char(c, sh, 620, 1010, 1.25, MLS_EXEC, face=1, t0=t0, t1=t1, seed=8)
    b = char(c, sh, 1300, 1010, 1.25, EU_EXEC, face=-1, t0=t0, t1=t1, seed=9)
    c.item(sh, mls_badge(80), 380, 260, 1, t0 + 0.05, "pop")
    tb = W(c, "business", t0)
    for k, f in enumerate((Y.flag_en, Y.flag_it, Y.flag_es)):
        c.item(sh, f(100, 66), 1420 + k * 130, 260, 1, W(c, "European", t0) - 0.2 + k * 0.08, "pop")
    a.pose(tb - 0.1, "shake").move(tb - 0.1, 0.4, x=780)
    b.pose(tb - 0.1, "shakeL").move(tb - 0.1, 0.4, x=1130)
    c.item(sh, p.handshake_burst(), 955, 610, 1, tb + 0.3, "pop")


# 653.0 "it helps to play at the same time and have your transfer windows open together."
def same_time(c, sh, t0, t1):
    bg(sh, "paper")
    order = MONTHS[6:] + MONTHS[:6]
    s1 = month_strip(c, sh, None, 360, x0=300, w=1520, order=order)
    s2 = month_strip(c, sh, None, 720, x0=300, w=1520, order=order)
    label(c, sh, t0, "MLS", 100, 360, "tag", 36)
    label(c, sh, t0, "EUROPE", 120, 720, "tag", 32)
    tt = W(c, "same time", t0) - 0.3
    season_band(c, sh, tt, s1, "AUG", "MAY", 260, MONEY, "SEASON", d=0.7)
    season_band(c, sh, tt + 0.1, s2, "AUG", "MAY", 620, "#2F5D9E", "SEASON", d=0.7)


# 656.0 "and have your transfer windows open together."
def windows(c, sh, t0, t1):
    bg(sh, "wall")
    tw = W(c, "windows", t0)
    for k, (x, tag) in enumerate(((620, "MLS"), (1300, "EUROPE"))):
        frame = (f'<rect x="-220" y="-260" width="440" height="520" rx="10" fill="#CFE0DC" stroke="{WOOD}" stroke-width="22"/>'
                 f'<line x1="0" y1="-260" x2="0" y2="260" stroke="{WOOD}" stroke-width="12"/>')
        c.item(sh, frame, x, 480, 1, None)
        for side in (-1, 1):
            i = c.uid("sash")
            sh.add(f'<g transform="translate({x + side * 110} 480)"><g id="{i}" transform="translate(0 0) scale(1 1)">'
                   f'<rect x="-104" y="-250" width="208" height="500" fill="#E4EEF0" stroke="{WOOD}" stroke-width="10"/></g></g>')
            c.tween(i, tw - 0.2, 0.6, "translate(0 0) scale(1 1)", f"translate({side * 100} 0) scale(0.06 1)", "power2.inOut")
        label(c, sh, t0, tag, x, 820, "tag", 44)
    label(c, sh, W(c, "together.", t0) - 0.2, "OPEN TOGETHER", 960, 140, "pill", 48)


# 657.6 "There are costs, though."
def costs(c, sh, t0, t1):
    bg(sh, "wall")
    host = char(c, sh, 960, 1010, 1.4, HOST, face=0, t0=t0, t1=t1, seed=10)
    host.pose(t0 + 0.1, "hold").mouth(t0 + 0.1, "flat")
    c.item(sh, price_tag_svg("COSTS"), 1360, 380, 1, t0 + 0.3, "pop", rot=-8)


def price_tag_svg(txt):
    w = len(txt) * 30 + 90
    return (f'<path d="M{-w / 2} -50 L{w / 2 - 30} -50 L{w / 2 + 20} 0 L{w / 2 - 30} 50 L{-w / 2} 50 Z" fill="{BRICK}" {p.S}/>'
            f'<circle cx="{w / 2 - 22}" cy="0" r="9" fill="{CREAM}" {p.S} stroke-width="4"/>' + p._t(txt, -14, 16, 46, WHITE))


# 659.3 "Much of the regular season will now run straight through American football season,"
def nfl_clash(c, sh, t0, t1):
    bg(sh, "paper")
    order = MONTHS[6:] + MONTHS[:6]
    strip = month_strip(c, sh, None, 640, order=order)
    season_band(c, sh, t0 + 0.1, strip, "JUL", "MAY", 760, MONEY, "MLS SEASON", d=0.6)
    tn = W(c, "American football", t0) - 0.2
    season_band(c, sh, tn, strip, "SEP", "JAN", 520, "#7A4A2E", "NFL SEASON", d=0.6)
    lg = logo("nfl", 0, 0, 120)
    c.item(sh, f'<rect x="-100" y="-100" width="200" height="200" rx="16" fill="{WHITE}" {p.S}/>' + (lg or p._t("NFL", 0, 20, 60, INK)),
           1480, 260, 1, tn + 0.3, "pop")
    ball = f'<ellipse rx="70" ry="44" fill="#8B4A2B" {p.S}/><line x1="-30" y1="0" x2="30" y2="0" stroke="{WHITE}" stroke-width="6"/>' + \
           "".join(f'<line x1="{x}" y1="-10" x2="{x}" y2="10" stroke="{WHITE}" stroke-width="5"/>' for x in (-18, -6, 6, 18))
    c.item(sh, ball, 520, 260, 1, tn + 0.4, "pop", rot=-20)


# 664.8 "and in cities like Toronto, Montreal and Minneapolis,"
def cold_cities(c, sh, t0, t1):
    pts = us_map(c, sh, None, keys=("tor", "mtl", "min"), fit=[[-100, 50], [-68, 50], [-100, 38], [-68, 38]], pad=60)
    for k, (key, cr, col, word) in enumerate((("tor", "toronto", "#C4363F", "Toronto,"), ("mtl", "montreal", "#22282C", "Montreal"),
                                              ("min", "minnesota", "#9AA3A8", "Minneapolis,"))):
        x, y = pts[key]
        tw = W(c, word, t0) - 0.2
        c.item(sh, p.pin(BRICK, 0.8), x, y, 1, tw, "drop")
        c.item(sh, f'<circle r="74" fill="{WHITE}" {p.S}/>' + crest(cr, 110, word[:3].upper(), col), x, y - 200, 1, tw + 0.2, "pop")


# 668.0 "winter football is a real challenge."
def snow_pitch(c, sh, t0, t1):
    sh.add(X.pitch_scene(stands=True, night=True))
    sh.add('<rect x="0" y="600" width="1920" height="480" fill="#F4F7F8" opacity=".7"/>')
    sh.surface = "busy"
    for k in range(3):
        pl = player(c, sh, ["toronto", "montreal", "minnesota"][k], 560 + k * 400, 1010, 1.1, face=0, mouth="frown",
                    t0=t0, t1=t1, seed=11 + k, pose="cross")
        pl.shake_head(t0 + 0.3 + k * 0.1, 6, 4)
    import random
    r = random.Random(5)
    for k in range(26):
        x = r.uniform(40, 1880)
        i = c.uid("sf")
        sh.add(f'<g id="{i}" transform="translate({x:.0f} -40)">{p.snowflake(16, WHITE)}</g>')
        c.tween(i, sh.t0 + r.uniform(0, 1.2), 2.6, f"translate({x:.0f} -40)", f"translate({x + r.uniform(-80, 80):.0f} 1120)", "none", repeat=1)
    label(c, sh, t0 + 0.2, "A REAL CHALLENGE", 960, 160, "red", 52)


# 671.2 "Then, on 3 December 2026, MLS revealed how the new seasons will actually work."
def reveal_format(c, sh, t0, t1):
    bg(sh, "wall")
    cal(c, sh, t0 + 0.05, "3 DECEMBER", "2026", 330, 300, 0.85)
    c.item(sh, X.easel_legs(420), 1240, 470, 1, None)
    board = f'<rect x="-320" y="-210" width="640" height="420" rx="14" fill="{WHITE}" {p.S}/>' + p._t("NEW FORMAT", 0, 18, 64, INK)
    c.item(sh, board, 1240, 470, 1, None)
    cov = c.uid("cover")
    sh.add(f'<g transform="translate(1240 470)">{X.easel_cover(640, 420, BRICK, cov)}</g>')
    boss = char(c, sh, 560, 1010, 1.25, COMMISH, face=1, t0=t0, t1=t1, seed=30)
    boss.enter(t0 + 0.4, "left", 0.6, dist=800)
    tr = W(c, "revealed", t0)
    boss.pose(tr - 0.3, "point").mouth(tr - 0.3, "grin")
    c.tw(f'tl.to("#{cov}",{{attr:{{transform:"translate(0 -900)"}},duration:0.6,ease:"power2.in"}},{tr:.3f});')
    c.mark(tr)
    c.sfx_at(tr + 0.1, "whoosh")
    c.item(sh, mls_badge(60), 1240, 190, 1, t0 + 0.2, "pop")
    label(c, sh, W(c, "actually work.", t0) - 0.3, "HOW IT WILL WORK", 1240, 900, "pill", 44)


# 677.8 "The Eastern and Western Conferences will disappear."
def conferences_go(c, sh, t0, t1):
    bg(sh, "paper")
    for k, (nm, x, col) in enumerate((("EASTERN", 560, "#2F5D9E"), ("WESTERN", 1360, BRICK))):
        card = (f'<rect x="-330" y="-300" width="660" height="600" rx="20" fill="{WHITE}" {p.S}/>'
                f'<rect x="-330" y="-300" width="660" height="100" rx="20" fill="{col}" {p.S}/>' + p._t(nm + " CONFERENCE", 0, -234, 40, WHITE)
                + "".join(f'<rect x="-280" y="{-170 + j * 64}" width="560" height="50" rx="8" fill="#F2EAD3" {p.S} stroke-width="3"/>' for j in range(7)))
        i = c.item(sh, card, x, 560, 1, t0 + 0.05 + k * 0.1, "pop")
        td = W(c, "disappear.", t0)
        c.tw(f'tl.to("#{i}",{{opacity:0.18,attr:{{transform:"translate(0 40) scale(0.9)"}},duration:0.5}},{td - 0.1 + k * 0.1:.3f});')
    c.mark(W(c, "disappear.", t0) - 0.1)
    label(c, sh, W(c, "disappear.", t0) + 0.3, "NO MORE CONFERENCES", 960, 560, "red", 56)


# 681.1 "In their place will be a single league table of all 30 clubs,"
def single_table(c, sh, t0, t1):
    bg(sh, "paper")
    tab = (f'<rect x="-430" y="-470" width="860" height="940" rx="20" fill="{WHITE}" {p.S}/>'
           f'<rect x="-430" y="-470" width="860" height="90" rx="20" fill="{NAVY}" {p.S}/>' + p._t("ONE TABLE · 30 CLUBS", 0, -410, 40, WHITE))
    c.item(sh, tab, 960, 560, 1, t0 + 0.05, "up")
    t30 = W(c, "all 30", t0) - 0.4
    for j in range(30):
        x = 960 - 200 + (j // 15) * 400
        y = 210 + (j % 15) * 54
        row = (f'<rect x="-180" y="-22" width="360" height="44" rx="6" fill="#F2EAD3" {p.S} stroke-width="3"/>'
               + p._t(str(j + 1), -150, 10, 24, INK) + f'<rect x="-110" y="-14" width="22" height="28" rx="4" fill="{[NAVY, BRICK, MONEY, MUSTARD, SKY, "#5B3A8C"][j % 6]}"/>')
        c.item(sh, row, x, y, 1, t30 + j * 0.025, "left")


# 684.6 "with the first two playoff rounds played over two legs,"
def two_legs(c, sh, t0, t1):
    bg(sh, "paper")
    tl_ = W(c, "two legs,", t0) - 0.3
    for r in range(2):
        for k in range(4 // (r + 1)):
            x = 420 + r * 560
            y = 300 + k * 200 if r == 0 else 400 + k * 400
            tie = (f'<rect x="-200" y="-70" width="400" height="140" rx="14" fill="{WHITE}" {p.S} stroke-width="5"/>'
                   f'<rect x="-180" y="-50" width="36" height="44" rx="6" fill="{GROUP_COLS[(k + r) % 5]}" {p.S} stroke-width="3"/>'
                   f'<rect x="-180" y="6" width="36" height="44" rx="6" fill="{GROUP_COLS[(k + r + 2) % 5]}" {p.S} stroke-width="3"/>')
            c.item(sh, tie, x, y, 1, t0 + 0.05 + r * 0.2 + k * 0.05, "pop")
            legs = f'<rect x="-70" y="-22" width="140" height="44" rx="10" fill="{MUSTARD}" {p.S} stroke-width="4"/>' + p._t("2 LEGS", 0, 12, 28, INK)
            c.item(sh, legs, x + 60, y, 1, tl_ + r * 0.25 + k * 0.05, "pop")
    c.item(sh, f'<path d="M0 0 L120 0" stroke="{INK}" stroke-width="6" stroke-dasharray="14 10"/>' + p._t("→", 160, 18, 60, INK), 1260, 600, 1, t0 + 0.5, "left")
    label(c, sh, t0 + 0.6, "THEN THE LATER ROUNDS", 1560, 760, "plain", 36)
    label(c, sh, W(c, "first two", t0), "FIRST TWO PLAYOFF ROUNDS", 960, 120, "tag", 44)


# 688.6 "just like in European competition."
def like_europe(c, sh, t0, t1):
    bg(sh, "night")
    lg = logo("ucl", 0, 0, 300)
    c.item(sh, f'<circle r="220" fill="{WHITE}" {p.S}/>' + (lg or Y.trophy("big")), 960, 500, 1, t0 + 0.05, "pop")
    label(c, sh, t0 + 0.3, "HOME & AWAY", 960, 860, "pill", 52)


# 691.5 "But the clubs will also be divided into five regional groups of six."
def five_groups(c, sh, t0, t1):
    bg(sh, "paper")
    tg = W(c, "five", t0) - 0.2
    for g in range(5):
        cx = 260 + g * 350
        box = f'<rect x="-150" y="-260" width="300" height="520" rx="24" fill="none" stroke="{GROUP_COLS[g]}" stroke-width="8" stroke-dasharray="20 12"/>'
        c.item(sh, box, cx, 560, 1, tg + g * 0.1, "grow")
        for j in range(6):
            x0, y0 = 260 + ((g * 6 + j) % 10) * 150 - 0, 300 + ((g * 6 + j) // 10) * 170
            tx, ty = cx + (j % 2 - 0.5) * 130, 380 + (j // 2) * 170
            i = c.item(sh, shield(GROUP_COLS[g], 100), x0 + 30, y0, 1, t0 + 0.03 + (g * 6 + j) * 0.01, "pop")
            c.tween(i, tg + 0.3 + g * 0.08, 0.7, "translate(0 0) scale(1)", f"translate({tx - x0 - 30:.0f} {ty - y0:.0f}) scale(1)", "power2.inOut")
    label(c, sh, W(c, "regional", t0), "5 REGIONAL GROUPS OF 6", 960, 120, "tag", 46)


# 696.7 "And here's where it gets interesting."
def gets_interesting(c, sh, t0, t1):
    bg(sh, "wall")
    host = char(c, sh, 760, 1010, 1.4, HOST, face=1, t0=t0, t1=t1, seed=14)
    host.pose(t0 + 0.1, "point").mouth(t0 + 0.1, "grin")
    c.item(sh, p.magnifier(120), 1360, 500, 1, t0 + 0.3, "pop")


# 698.7 "Only the 10 matches against your regional rivals will decide whether you win your division."
def ten_matches(c, sh, t0, t1):
    bg(sh, "paper")
    c.item(sh, shield(BRICK, 220) + p._t("YOU", 0, 10, 56, WHITE), 960, 540, 1, None)
    tr = W(c, "regional rivals", t0) - 0.4
    for k in range(5):
        a = k / 5 * 2 * math.pi - math.pi / 2
        x, y = 960 + 420 * math.cos(a), 540 + 360 * math.sin(a)
        c.item(sh, shield(NAVY, 120), x, y, 1, tr + k * 0.08, "pop")
        c.item(sh, f'<rect x="-46" y="-26" width="92" height="52" rx="10" fill="{MUSTARD}" {p.S} stroke-width="4"/>' + p._t("×2", 0, 12, 34, INK),
               (960 + x) / 2, (540 + y) / 2, 1, tr + 0.5 + k * 0.08, "pop")
    c.handwrite(sh, W(c, "10 matches", t0) - 0.1, "10 matches", 1440, 960, 84, INK, d=0.6)
    tdiv = W(c, "win your division.", t0)
    c.item(sh, Y.trophy("plate"), 300, 900, 0.8, tdiv - 0.3, "pop")
    label(c, sh, tdiv, "DIVISION TITLE", 300, 980, "plain", 36)


# 704.9 "Win that little competition and you're automatically in the playoffs,"
def auto_playoffs(c, sh, t0, t1):
    bg(sh, "wall")
    c.item(sh, Y.trophy("plate"), 560, 800, 1.2, t0 + 0.05, "pop")
    tk = (f'<rect x="-300" y="-140" width="600" height="280" rx="18" fill="{MUSTARD}" {p.S}/>'
          f'<line x1="160" y1="-140" x2="160" y2="140" stroke="{INK}" stroke-width="5" stroke-dasharray="14 12"/>' + p._t("PLAYOFFS", -60, 20, 70, INK))
    ta = W(c, "automatically", t0)
    c.item(sh, tk, 1260, 500, 1, ta - 0.2, "drop", rot=-4)
    label(c, sh, ta + 0.4, "AUTOMATIC", 1260, 760, "red", 48)


# 708.4 "regardless of where you finish in the overall table."
def regardless(c, sh, t0, t1):
    bg(sh, "paper")
    for j in range(10):
        row = (f'<rect x="-330" y="-26" width="660" height="52" rx="8" fill="{"#F4D5CF" if j == 7 else WHITE}" {p.S} stroke-width="3"/>'
               + p._t(str(j + 12), -290, 10, 26, INK))
        c.item(sh, row, 720, 250 + j * 66, 1, t0 + 0.02 + j * 0.02, "left")
    c.item(sh, shield(BRICK, 44), 520, 250 + 7 * 66, 1, t0 + 0.3, "pop")
    tk = (f'<rect x="-190" y="-80" width="380" height="160" rx="14" fill="{MUSTARD}" {p.S}/>' + p._t("PLAYOFFS", 0, 16, 50, INK))
    c.item(sh, tk, 1420, 712, 1, t0 + 0.4, "pop", rot=-4)
    c.item(sh, f'<line x1="-280" y1="0" x2="0" y2="0" stroke="{INK}" stroke-width="6" stroke-dasharray="14 10"/>', 1230, 712, 1, t0 + 0.6, "left")
    label(c, sh, W(c, "overall table.", t0) - 0.3, "OVERALL TABLE", 720, 150, "tag", 40)


# 712.1 "Somewhere between the Premier League, the Champions League and the NFL,"
def three_models(c, sh, t0, t1):
    bg(sh, "paper")
    for k, (key, word, x) in enumerate((("premierleague", "Premier League,", 460), ("ucl", "Champions League", 960), ("nfl", "NFL,", 1460))):
        lg = logo(key, 0, 0, 200)
        c.item(sh, f'<circle r="190" fill="{WHITE}" {p.S}/>' + (lg or p._t(word.upper().strip(","), 0, 14, 40, INK)), x, 500, 1, W(c, word, t0) - 0.3, "pop")


# 717.0 "America has built something that looks a little like all three."
def venn(c, sh, t0, t1):
    bg(sh, "paper")
    for k, (dx, dy, col, key) in enumerate(((-200, -120, "#5B3A8C", "premierleague"), (200, -120, NAVY, "ucl"), (0, 200, "#7A4A2E", "nfl"))):
        c.item(sh, f'<circle r="330" fill="{col}" opacity=".22" stroke="{col}" stroke-width="8"/>', 960 + dx, 560 + dy, 1, None)
        lg = logo(key, 0, 0, 110)
        c.item(sh, lg, 960 + dx * 2.1, 560 + dy * 2.3, 1, None) if lg else None
    c.item(sh, mls_badge(100), 960, 560, 1, W(c, "all three.", t0) - 0.4, "pop", sfx="ding")


# 720.7 "And to be fair, regional rivalries sell tickets,"
def rivalries(c, sh, t0, t1):
    sh.add(X.pitch_scene(stands=True))
    sh.surface = "busy"
    for k in range(6):
        look = dict(hair=["short", "long", "curly"][k % 3], **C.fan(["galaxy", "lafc", "sanjose"][k % 3]))
        f = char(c, sh, 260 + k * 280, 1010, 0.95, look, face=1 if k < 3 else -1, pose="celebrate", mouth="grin", t0=t0, t1=t1, seed=15 + k)
        f.jump(W(c, "rivalries", t0) + k * 0.05, 30)
    tk = W(c, "sell tickets,", t0)
    for k in range(4):
        tick_ = f'<rect x="-90" y="-50" width="180" height="100" rx="10" fill="{MUSTARD}" {p.S} stroke-width="5"/>' + p._t("TICKET", 0, 12, 30, INK)
        c.item(sh, tick_, 500 + k * 300, 220, 1, tk - 0.3 + k * 0.08, "drop", rot=-6 + k * 4)
    label(c, sh, W(c, "regional", t0), "REGIONAL RIVALRIES", 960, 380, "tag", 44)


# 724.6 "and a playoff gives American audiences the big finish they expect."
def big_finish(c, sh, t0, t1):
    bg(sh, "night")
    c.item(sh, Y.trophy("big"), 960, 820, 1.4, t0 + 0.1, "up")
    tb = W(c, "big finish", t0)
    for k in range(6):
        c.item(sh, p.firework(120, [MUSTARD, BRICK, SKY, MONEY, CREAM, PINK_][k]), 300 + k * 260, 300 + (k % 2) * 140, 1, tb - 0.3 + k * 0.08, "grow")
    label(c, sh, tb, "THE BIG FINISH", 960, 980, "pill", 50)


PINK_ = "#F2B3C6"


# 729.3 "The hybrid isn't irrational."
def hybrid(c, sh, t0, t1):
    bg(sh, "paper")
    a = f'<rect x="-260" y="-200" width="260" height="400" fill="#2F5D9E" {p.S}/>' + p._t("EUROPE", -130, 14, 40, WHITE)
    b = f'<rect x="0" y="-200" width="260" height="400" fill="{BRICK}" {p.S}/>' + p._t("AMERICA", 130, 14, 40, WHITE)
    i = c.item(sh, a, 660, 540, 1, t0 + 0.05, "pop")
    j = c.item(sh, b, 1260, 540, 1, t0 + 0.05, "pop")
    c.tween(i, t0 + 0.4, 0.5, "translate(0 0) scale(1)", "translate(300 0) scale(1)", "power2.inOut")
    c.tween(j, t0 + 0.4, 0.5, "translate(0 0) scale(1)", "translate(-300 0) scale(1)", "power2.inOut")
    c.item(sh, p.tick(110), 1400, 260, 1, W(c, "irrational.", t0) - 0.2, "stamp")
    label(c, sh, t0 + 0.2, "A HYBRID", 960, 880, "pill", 52)


# 731.5 "It's designed for the market it's in."
def its_market(c, sh, t0, t1):
    pts = us_map(c, sh, None)
    c.item(sh, mls_badge(140), 960, 520, 1, t0 + 0.05, "pop")
    label(c, sh, W(c, "market", t0), "THE AMERICAN MARKET", 960, 880, "tag", 48)


# 733.9 "By the way, if you want more stories about the money behind the game, subscribe to Football Telly."
def mid_cta(c, sh, t0, t1):
    bg(sh, "wall")
    host = char(c, sh, 560, 1010, 1.4, HOST, face=1, t0=t0, t1=t1, seed=21)
    host.pose(t0 + 0.2, "wave").wave(t0 + 0.5, 3)
    tm = W(c, "money", t0)
    c.item(sh, money_pile(4), 1300, 560, 0.9, tm - 0.2, "pop")
    ts = W(c, "subscribe", t0)
    sub = (f'<rect x="-280" y="-80" width="560" height="160" rx="80" fill="{BRICK}" {p.S} stroke-width="8"/>' + p._t("SUBSCRIBE", 0, 30, 70, CREAM))
    si = c.item(sh, sub, 1300, 820, 1, ts - 0.2, "pop")
    c.tween(si, ts + 0.5, 0.16, "translate(0 0) scale(1)", "translate(0 0) scale(0.92)", "power1.inOut", repeat=1, yoyo=True)
    c.sfx_at(ts + 0.5, "click")
    label(c, sh, W(c, "Football Telly.", t0) - 0.2, "FOOTBALL TELLY", 1300, 300, "pill", 54)
