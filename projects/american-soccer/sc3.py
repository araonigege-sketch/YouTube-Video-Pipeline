"""Part 3 — what investors buy: valuations, the closed league as a protected seat, losses, and Garber's reason."""
import math

from common import (BANKER, BILLIONAIRE, COMMISH, HOST, INVESTOR, MLS_EXEC, NAVY, OWNER_A, OWNER_B, C, Char, K, L, PH, W, X, Y, bg,
                    cal, char, crest, door, label, logo, money_pile, p, player, shield, tv_screen,
                    INK, INK2, CREAM, MUSTARD, MONEY, BRICK, SKY, WOOD, WHITE)

SHOPPER = dict(hair="short", **C.casual("#7FA6A0", "#4A5A6A"))
SHOPPER2 = dict(hair="long", hair_color="#5A4632", **C.casual(MUSTARD, "#3B4650"))
SHOPPER3 = dict(hair="curly", hair_color="#3A2A1E", **C.casual(BRICK, "#4A5A6A"))


def mls_badge(h=110, pad=24):
    lg = logo("mls", 0, 0, h)
    w = h * 1.4
    return f'<rect x="{-w / 2}" y="{-h / 2 - pad / 2}" width="{w}" height="{h + pad}" rx="14" fill="{WHITE}" {p.S} stroke-width="5"/>' + (lg or p._t("MLS", 0, h * 0.18, h * 0.5, INK))


def price_tag(txt, w=None):
    w = w or (len(txt) * 30 + 90)
    return (f'<path d="M{-w / 2} -50 L{w / 2 - 30} -50 L{w / 2 + 20} 0 L{w / 2 - 30} 50 L{-w / 2} 50 Z" fill="{MUSTARD}" {p.S}/>'
            f'<circle cx="{w / 2 - 22}" cy="0" r="9" fill="{CREAM}" {p.S} stroke-width="4"/>' + p._t(txt, -14, 16, 46, INK))


def shop(w=560, h=460, name="SHOP", awning=MONEY):
    return (f'<rect x="{-w / 2}" y="{-h}" width="{w}" height="{h}" fill="{WHITE}" {p.S}/>'
            f'<path d="M{-w / 2 - 20} {-h} L{w / 2 + 20} {-h} L{w / 2} {-h + 90} L{-w / 2} {-h + 90} Z" fill="{awning}" {p.S}/>'
            f'<rect x="{-w / 2 + 40}" y="{-h + 140}" width="{w * 0.45}" height="{h * 0.45}" fill="{SKY}" {p.S} stroke-width="5"/>'
            f'<rect x="{w / 2 - 170}" y="{-h + 160}" width="120" height="{h - 160}" fill="{WOOD}" {p.S} stroke-width="5"/>'
            + p._t(name, 0, -h + 60, 40, WHITE))


# 231.8 "But what exactly are they buying?"
def what_buying(c, sh, t0, t1):
    bg(sh, "wall")
    inv = char(c, sh, 760, 1010, 1.35, INVESTOR, face=1, pose="think", t0=t0, t1=t1, seed=1)
    c.item(sh, mls_badge(150), 1340, 420, 1, t0 + 0.1, "pop")
    c.item(sh, p.question(300), 1340, 760, 1, W(c, "buying?", t0) - 0.2, "pop")


# 234.4 "According to Sportico, the average MLS club"
def sportico_card(c, sh, t0, t1):
    bg(sh, "desk")
    K.news(c, sh, t0 + 0.1, "SPORTICO", "MLS club valuations", 960, 500, 1000, date="2026")


# 237.9 "is now worth around $767 million,"
def avg_767(c, sh, t0, t1):
    bg(sh, "paper")
    c.item(sh, shield(NAVY, 300), 700, 520, 1, None)
    label(c, sh, t0 + 0.05, "THE AVERAGE MLS CLUB", 700, 160, "tag", 44)
    tw = W(c, "$767", t0)
    c.item(sh, price_tag("", 560), 1320, 520, 1, tw - 0.4, "pop", rot=-6)
    c.handwrite(sh, tw - 0.1, "$767 million", 1080, 540, 74, INK, d=0.8, box=(1040, 470, 1560, 570), surface="#E3B14B")


# 241.0 "and five are worth more than $1 billion."
def five_billion(c, sh, t0, t1):
    bg(sh, "paper")
    tf = W(c, "five", t0)
    for k in range(30):
        x, y = 340 + (k % 10) * 138, 300 + (k // 10) * 170
        gold = k in (2, 7, 12, 19, 25)
        i = c.item(sh, shield(MUSTARD if gold else "#E6DBBE", 100), x, y, 1, None)
        if gold:
            c.item(sh, p.sparkle_star(26), x + 44, y - 50, 1, tf + 0.1 + (k % 5) * 0.08, "pop")
    c.handwrite(sh, W(c, "$1 billion.", t0) - 0.2, "5 clubs worth $1bn+", 560, 920, 90, INK, d=0.9)


# 245.4 "Those figures include stadiums and related businesses,"
def includes_stadium(c, sh, t0, t1):
    bg(sh, "paper")
    c.item(sh, shield(NAVY, 220), 360, 540, 1, t0 + 0.05, "pop")
    c.item(sh, p._t("+", 0, 30, 120, INK), 620, 540, 1, t0 + 0.2, "pop")
    ts = W(c, "stadiums", t0)
    c.item(sh, p.stadium(420), 940, 640, 1, ts - 0.2, "pop")
    label(c, sh, ts, "STADIUM", 940, 760, "tag", 40)
    c.item(sh, p._t("+", 0, 30, 120, INK), 1240, 540, 1, ts + 0.2, "pop")
    tb = W(c, "businesses,", t0)
    c.item(sh, shop(360, 320, "SHOP", BRICK), 1560, 700, 1, tb - 0.3, "pop")
    label(c, sh, tb, "RELATED BUSINESSES", 1560, 780, "tag", 34)


# 248.6 "but they tell you how investors see the league."
def investors_see(c, sh, t0, t1):
    bg(sh, "sky", skyline="generic")
    inv = char(c, sh, 520, 1010, 1.35, INVESTOR, face=1, pose="hold", t0=t0, t1=t1, seed=2)
    bino = (f'<rect x="-50" y="-30" width="44" height="60" rx="14" fill="#22282C" {p.S} stroke-width="4"/>'
            f'<rect x="6" y="-30" width="44" height="60" rx="14" fill="#22282C" {p.S} stroke-width="4"/>')
    c.item(sh, bino, 560, 450, 1, t0 + 0.2, "pop")
    c.item(sh, mls_badge(170), 1360, 430, 1, W(c, "investors", t0) - 0.1, "pop")
    for k in range(2):
        c.item(sh, f'<circle r="190" fill="none" stroke="{INK}" stroke-width="8" stroke-dasharray="20 14"/>', 1360, 430, 1 + k * 0.2,
               W(c, "see", t0) + k * 0.1, "grow")


# 252.2 "When Sacramento was awarded its place in 2019,"
def sac_2019(c, sh, t0, t1):
    bg(sh, "cork")
    c.item(sh, crest("sacramento", 260, "SAC", "#B8333B"), 620, 500, 1, t0 + 0.05, "pop")
    cal(c, sh, W(c, "2019,", t0) - 0.3, "AWARDED", "2019", 1300, 500, 1.0)


# 255.7 "the proposed expansion fee was $200 million."
def fee_200(c, sh, t0, t1):
    bg(sh, "cork")
    c.item(sh, crest("sacramento", 260, "SAC", "#B8333B"), 620, 500, 1, None)
    tw = W(c, "$200", t0)
    c.item(sh, price_tag("", 560), 1300, 500, 1, tw - 0.5, "pop", rot=-5)
    c.handwrite(sh, tw - 0.1, "$200 million", 1060, 520, 74, INK, d=0.7, box=(1020, 450, 1540, 550), surface="#E3B14B")
    label(c, sh, W(c, "expansion fee", t0), "PROPOSED EXPANSION FEE", 960, 860, "tag", 44)


# 260.0 "Four years later, San Diego paid $500 million."
def fee_bars(c, sh, t0, t1):
    bg(sh, "paper")
    base = 900
    bars = [("2019 · SACRAMENTO", 200, "#B8333B", 640, t0 + 0.1), ("2023 · SAN DIEGO", 500, "#24324F", 1280, W(c, "$500", t0) - 0.4)]
    for nm, v, col, x, tb in bars:
        h = v * 1.25
        i = c.uid("bar")
        sh.add(f'<g transform="translate({x} {base})"><g id="{i}" transform="translate(0 0) scale(1 0.001)">'
               f'<rect x="-140" y="{-h}" width="280" height="{h}" fill="{col}" {p.S}/></g></g>')
        c.tween(i, tb, 0.6, "translate(0 0) scale(1 0.001)", "translate(0 0) scale(1 1)", "power2.out")
        label(c, sh, tb, nm, x, base + 60, "plain", 36)
        c.handwrite(sh, tb + 0.4, f"${v}m", x - 90, base - h - 40, 84, INK, d=0.4, sfx=None)
    c.item(sh, f'<line x1="-800" y1="0" x2="800" y2="0" {p.S} stroke-width="6"/>', 960, base, 1, None)
    label(c, sh, W(c, "Four years later,", t0), "4 YEARS LATER", 960, 170, "tag", 44)


# 264.4 "Think of it this way."
def think_way(c, sh, t0, t1):
    bg(sh, "wall")
    host = char(c, sh, 960, 1010, 1.4, HOST, face=0, t0=t0, t1=t1, seed=3)
    host.pose(t0 + 0.1, "think")
    c.item(sh, p.bulb(), 1150, 300, 0.6, t0 + 0.4, "pop", sfx="ding")


# 265.6 "Imagine a business where one bad year could cost you your most valuable customers."
def shop_a(c, sh, t0, t1):
    bg(sh, "sky", skyline="generic")
    c.item(sh, shop(620, 520, "BUSINESS A", "#2F5D9E"), 820, 960, 1, None)
    tb = W(c, "bad year", t0)
    c.item(sh, Y.signboard("BAD YEAR", 320, BRICK, WHITE, 44), 820, 330, 1, tb - 0.1, "drop", rot=-4)
    tc = W(c, "customers.", t0)
    for k, look in enumerate((SHOPPER, SHOPPER2, SHOPPER3)):
        ch = char(c, sh, 1000 + k * 150, 1010, 0.95, look, face=1, t0=t0, t1=t1, seed=4 + k)
        ch.walk(tc - 0.6 + k * 0.1, tc + 1.2, 2100, step=0.22)
    label(c, sh, tc - 0.2, "CUSTOMERS LEAVE", 1500, 200, "tag", 40)


# 271.3 "Now imagine one where those customers stay with you however badly you perform."
def shop_b(c, sh, t0, t1):
    bg(sh, "sky", skyline="generic")
    c.item(sh, shop(620, 520, "BUSINESS B", MONEY), 820, 960, 1, None)
    for k, look in enumerate((SHOPPER, SHOPPER2, SHOPPER3)):
        ch = char(c, sh, 1180 + k * 190, 1010, 0.95, look, face=-1, t0=t0, t1=t1, seed=7 + k)
        ch.nod(W(c, "stay", t0) + k * 0.1, 1)
    tb = W(c, "badly", t0)
    c.item(sh, Y.signboard("BAD YEAR", 320, BRICK, WHITE, 44), 820, 330, 1, tb - 0.1, "drop", rot=-4)
    label(c, sh, W(c, "stay", t0), "CUSTOMERS STAY", 1500, 200, "pill", 40)


# 276.9 "You can probably guess which one a bank would rather lend against."
def bank_lends(c, sh, t0, t1):
    bg(sh, "wall")
    c.item(sh, shop(420, 380, "A", "#2F5D9E"), 380, 800, 1, None)
    c.item(sh, shop(420, 380, "B", MONEY), 1540, 800, 1, None)
    bk = char(c, sh, 960, 1010, 1.25, BANKER, face=0, t0=t0, t1=t1, seed=10)
    tl_ = W(c, "lend", t0)
    bk.pose(tl_ - 0.4, "point").move(tl_ - 0.4, 0.4, x=1000)
    bag = c.item(sh, p.money_bag("$"), 1100, 720, 0.8, tl_ - 0.3, "pop")
    c.tween(bag, tl_, 0.5, "translate(0 0) scale(0.8)", "translate(300 40) scale(0.8)", "power2.inOut")
    c.item(sh, Y.signboard("BANK", 220, WHITE, INK, 44), 960, 150, 1, t0 + 0.05, "pop")


# 281.1 "That's what a closed league sells."
def closed_league(c, sh, t0, t1):
    bg(sh, "sky", skyline="generic")
    gate = X.gate("CLOSED", "MEMBERS ONLY")
    c.item(sh, gate, 960, 1000, 1, t0 + 0.05, "up")
    label(c, sh, W(c, "closed", t0), "A CLOSED LEAGUE", 960, 360, "pill", 54)
    c.item(sh, mls_badge(110), 960, 200, 1, t0 + 0.3, "pop")


# 283.7 "Clubs still chase trophies and playoff places, of course."
def chase_trophies(c, sh, t0, t1):
    sh.add(X.pitch_scene(stands=True))
    sh.surface = "busy"
    c.item(sh, Y.trophy("big"), 1620, 860, 1.0, t0 + 0.05, "pop")
    for k, kit in enumerate(("galaxy", "intermiami", "lafc")):
        pl = player(c, sh, kit, -100 - k * 260, 1010, 1.0, face=1, number=str(7 + k), t0=t0, t1=t1, seed=11 + k)
        pl.walk(t0 + 0.05, t1, 1200 - k * 260, step=0.2, swing=28)
    label(c, sh, W(c, "playoff", t0), "PLAYOFF PLACES", 760, 200, "pill", 48)


# 287.2 "But an MLS club can finish bottom"
def finish_bottom(c, sh, t0, t1):
    bg(sh, "paper")
    for k in range(6):
        pos = ["25", "26", "27", "28", "29", "30"][k]
        row = (f'<rect x="-440" y="-40" width="880" height="80" rx="10" fill="{"#F4D5CF" if k == 5 else WHITE}" {p.S} stroke-width="5"/>'
               + p._t(pos, -380, 14, 36, INK) + f'<rect x="-310" y="-22" width="36" height="44" rx="6" fill="{[NAVY, MONEY, MUSTARD, SKY, "#2F5D9E", BRICK][k]}" {p.S} stroke-width="3"/>')
        c.item(sh, row, 820, 230 + k * 110, 1, t0 + 0.03 + k * 0.04, "left")
    tb = W(c, "bottom", t0)
    c.item(sh, f'<path d="M-30 0 L30 -30 L30 30 Z" fill="{BRICK}" {p.S} stroke-width="4"/>', 1310, 780, 1, tb - 0.1, "pop")
    label(c, sh, tb, "LAST PLACE", 1540, 780, "red", 44)
    c.item(sh, mls_badge(80), 1560, 200, 1, t0 + 0.1, "pop")


# 290.0 "and still be in MLS next season."
def still_in(c, sh, t0, t1):
    bg(sh, "wall")
    cal(c, sh, t0 + 0.05, "NEXT", "", 420, 360, 1.0, tab=MONEY)
    c.item(sh, shield(BRICK, 140), 420, 400, 1, t0 + 0.2, "pop")
    c.item(sh, mls_badge(160), 1300, 430, 1, t0 + 0.1, "pop")
    tk = W(c, "still", t0)
    c.item(sh, p.tick(140), 1300, 760, 1, tk + 0.2, "stamp")
    label(c, sh, W(c, "next season.", t0) - 0.1, "STILL IN MLS", 960, 920, "tag", 52)


# 292.4 "You're not just buying a football club."
def not_just_club(c, sh, t0, t1):
    bg(sh, "wall")
    inv = char(c, sh, 620, 1010, 1.3, INVESTOR, face=1, pose="hold", t0=t0, t1=t1, seed=14)
    c.item(sh, shield(NAVY, 200), 1250, 560, 1, t0 + 0.05, "pop")
    c.item(sh, p.football(50), 1250, 560, 1, t0 + 0.15, "pop")
    label(c, sh, W(c, "football club.", t0) - 0.2, "A FOOTBALL CLUB", 1250, 820, "tag", 44)


# 294.5 "You're buying a protected seat at the table."
def protected_seat(c, sh, t0, t1):
    bg(sh, "wall")
    c.item(sh, f'<ellipse rx="760" ry="120" fill="{WOOD}" {p.S}/>', 960, 760, 1, None)
    for k in range(7):
        x = 300 + k * 220
        c.item(sh, X.chair_back(0, 0, "#5B4636"), x, 540, 0.8, None)
    tp = W(c, "protected", t0)
    dome = f'<path d="M-170 0 A170 200 0 0 1 170 0 Z" fill="#CFE0DC" opacity=".55" stroke="{INK}" stroke-width="8"/>'
    c.item(sh, X.chair_back(0, 0, MUSTARD), 960, 540, 0.8, t0 + 0.1, "pop")
    c.item(sh, dome, 960, 700, 1, tp - 0.1, "grow")
    c.item(sh, f'<rect x="-80" y="-30" width="160" height="60" rx="6" fill="{WHITE}" {p.S} stroke-width="4"/>' + p._t("RESERVED", 0, 10, 26, INK),
           960, 700, 1, tp + 0.1, "pop")
    label(c, sh, W(c, "seat", t0), "A PROTECTED SEAT", 960, 160, "pill", 54)


# 297.7 "Here's the strange part, though."
def strange_part(c, sh, t0, t1):
    bg(sh, "wall")
    host = char(c, sh, 960, 1010, 1.4, HOST, face=0, t0=t0, t1=t1, seed=15)
    host.pose(t0 + 0.1, "shrug").mouth(t0 + 0.1, "o")
    c.item(sh, p.question(140), 1240, 300, 1, t0 + 0.3, "pop")


# 299.4 "The clubs might be worth a fortune, but many of them don't make money."
def fortune_no_profit(c, sh, t0, t1):
    bg(sh, "paper")
    c.item(sh, money_pile(10), 600, 860, 1.2, t0 + 0.05, "up")
    c.item(sh, shield(NAVY, 200), 600, 480, 1, t0 + 0.2, "pop")
    label(c, sh, W(c, "fortune,", t0) - 0.1, "WORTH A FORTUNE", 600, 180, "pill", 44)
    tm = W(c, "don't make money.", t0)
    reg = (f'<rect x="-200" y="-160" width="400" height="200" rx="16" fill="#7D8A90" {p.S}/>'
           f'<rect x="-150" y="-130" width="300" height="80" rx="8" fill="#22282C" {p.S} stroke-width="4"/>'
           + p._t("$0", 0, -72, 48, MUSTARD) + f'<rect x="-230" y="40" width="460" height="90" rx="10" fill="#9AA3A8" {p.S}/>')
    c.item(sh, reg, 1360, 700, 1, tm - 0.4, "pop")
    label(c, sh, tm, "NO PROFIT", 1360, 300, "red", 48)


# 303.9 "Forbes estimates that 19 of the league's 30 clubs"
def forbes_19(c, sh, t0, t1):
    bg(sh, "paper")
    lg = logo("forbes", 0, 0, 70)
    c.item(sh, f'<rect x="-160" y="-60" width="320" height="120" rx="12" fill="{WHITE}" {p.S}/>' + (lg or p._t("FORBES", 0, 16, 46, INK)),
           960, 130, 1, t0 + 0.05, "pop")
    t19 = W(c, "19", t0) - 0.2
    for k in range(30):
        x, y = 340 + (k % 10) * 138, 340 + (k // 10) * 170
        c.item(sh, shield("#E6DBBE", 100), x, y, 1, None)
        if k < 19:
            c.item(sh, shield(BRICK, 100), x, y, 1, t19 + k * 0.04, "pop")
    c.handwrite(sh, t19 + 0.9, "19 of 30", 820, 950, 100, INK, d=0.5)


# 307.6 "operated at a loss in 2025."
def loss_2025(c, sh, t0, t1):
    bg(sh, "desk")
    sh.surface = "wood"
    c.item(sh, Y.ledger(9, 0, 620), 760, 540, 1, t0 + 0.05, "up")
    tl_ = W(c, "loss", t0)
    c.handwrite(sh, tl_ - 0.1, "LOSS", 600, 640, 120, BRICK, d=0.5, surface="cream")
    cal(c, sh, W(c, "2025.", t0) - 0.2, "SEASON", "2025", 1480, 500, 0.9)


# 311.0 "So investors aren't necessarily buying these clubs for the money they make today."
def not_today(c, sh, t0, t1):
    bg(sh, "wall")
    inv = char(c, sh, 1300, 1010, 1.3, INVESTOR, face=-1, t0=t0, t1=t1, seed=16)
    cal(c, sh, t0 + 0.05, "TODAY", "", 520, 420, 0.9, tab=INK2)
    c.item(sh, shield(NAVY, 150), 960, 380, 1, W(c, "buying", t0) - 0.1, "pop")
    c.item(sh, p.euro_coin(36).replace("€", "$"), 520, 470, 1, W(c, "money", t0) - 0.1, "pop")
    label(c, sh, W(c, "make", t0), "PROFIT TODAY", 520, 700, "tag", 40)
    tt = W(c, "today.", t0)
    inv.shake_head(tt - 0.4, 3)
    c.item(sh, f'<path d="M-40 -40 L40 40 M40 -40 L-40 40" stroke="{BRICK}" stroke-width="10" stroke-linecap="round"/>', 700, 320, 0.7, tt - 0.1, "pop")


# 315.9 "They're buying a seat in the business they believe MLS could become."
def could_become(c, sh, t0, t1):
    bg(sh, "sky", skyline="generic")
    inv = char(c, sh, 460, 1010, 1.3, INVESTOR, face=1, pose="point", mouth="grin", t0=t0, t1=t1, seed=17)
    for k in range(3):
        c.item(sh, f'<circle r="{18 - k * 4}" fill="{WHITE}" {p.S} stroke-width="4"/>', 720 + k * 70, 560 - k * 60, 1, t0 + 0.1 + k * 0.06, "pop")
    cloud = f'<ellipse rx="480" ry="300" fill="{WHITE}" {p.S}/>'
    c.item(sh, cloud, 1300, 420, 1, t0 + 0.3, "pop")
    tb = W(c, "could become.", t0)
    c.item(sh, Y.new_stadium(620, "#2E4766", None), 1300, 560, 1, tb - 0.6, "up")
    c.item(sh, mls_badge(80), 1300, 220, 1, tb - 0.3, "pop")
    c.item(sh, f'<path d="M0 60 L0 -60 M-30 -30 L0 -60 L30 -30" fill="none" stroke="{MONEY}" stroke-width="14" stroke-linecap="round"/>', 1640, 420, 1, tb, "pop")


# 321.0 "That's exactly why MLS has always resisted promotion and relegation."
def resisted(c, sh, t0, t1):
    bg(sh, "wall")
    c.item(sh, Y.pyramid(("TOP", "2ND", "3RD")), 1360, 800, 0.8, None)
    boss = char(c, sh, 620, 1010, 1.3, COMMISH, face=1, t0=t0, t1=t1, seed=18)
    tr = W(c, "resisted", t0)
    boss.pose(tr - 0.2, "cross").shake_head(tr, 3)
    label(c, sh, W(c, "promotion", t0), "PROMOTION & RELEGATION", 1360, 260, "card", 40)
    c.item(sh, f'<circle r="60" fill="none" stroke="{BRICK}" stroke-width="10"/><line x1="-42" y1="42" x2="42" y2="-42" stroke="{BRICK}" stroke-width="10"/>',
           1720, 260, 0.8, W(c, "relegation.", t0), "stamp")


# 326.3 "As Don Garber, the commissioner, explained in December 2025,"
def garber(c, sh, t0, t1):
    bg(sh, "cork")
    ph = PH("garber")
    tg = W(c, "Don Garber,", t0)
    if ph:
        K.photo(c, sh, tg - 0.2, ph, "Don Garber, MLS commissioner", 660, 520, 520, rot=-3, credit="garber")
    else:
        g = char(c, sh, 660, 1010, 1.4, COMMISH, face=1, t0=t0, t1=t1, seed=19)
        label(c, sh, tg, "DON GARBER", 660, 210, "tag", 50)
        label(c, sh, W(c, "commissioner,", t0), "MLS COMMISSIONER", 660, 300, "plain", 36)
    cal(c, sh, W(c, "December", t0) - 0.2, "DECEMBER", "2025", 1360, 500, 1.0)


# 330.0 "if an owner borrows heavily to build a stadium"
def borrows(c, sh, t0, t1):
    bg(sh, "wall")
    own = char(c, sh, 520, 1010, 1.25, OWNER_A, face=1, pose="hold", t0=t0, t1=t1, seed=20)
    bk = char(c, sh, 1060, 1010, 1.15, BANKER, face=-1, t0=t0, t1=t1, seed=21)
    c.item(sh, Y.signboard("BANK", 220, WHITE, INK, 44), 1060, 170, 1, None)
    tb = W(c, "borrows", t0)
    bag = c.item(sh, p.money_bag("$"), 960, 700, 1.0, tb - 0.2, "pop")
    c.tween(bag, tb + 0.2, 0.5, "translate(0 0) scale(1)", "translate(-380 40) scale(1)", "power2.inOut")
    bk.pose(tb - 0.2, "present")
    ts = W(c, "stadium", t0)
    c.item(sh, p.stadium(460), 1560, 760, 1, ts - 0.3, "up")
    label(c, sh, W(c, "heavily", t0), "BIG LOAN", 500, 240, "tag", 44)


# 333.5 "and then gets relegated"
def relegated(c, sh, t0, t1):
    bg(sh, "paper")
    levels = ("TOP DIVISION", "SECOND DIVISION", "THIRD DIVISION")
    for k, lv in enumerate(levels):
        y = 380 + k * 250
        c.item(sh, f'<rect x="-760" y="0" width="1520" height="34" rx="6" fill="{[MUSTARD, SKY, "#E6DBBE"][k]}" {p.S} stroke-width="5"/>', 960, y, 1, None)
        label(c, sh, t0, lv, 460, y - 60, "plain", 46)
    st = c.item(sh, p.stadium(300), 1300, 380, 1, None)
    tr = W(c, "relegated", t0)
    c.tween(st, tr - 0.2, 0.6, "translate(0 0) scale(1)", "translate(0 250) scale(1)", "bounce.out")
    c.item(sh, f'<path d="M0 -60 L0 60 M-34 26 L0 60 L34 26" fill="none" stroke="{BRICK}" stroke-width="14" stroke-linecap="round"/>', 1560, 470, 1, tr - 0.1, "pop")
    label(c, sh, tr + 0.1, "RELEGATED", 1640, 220, "red", 46)


# 335.0 "and loses that revenue,"
def loses_revenue(c, sh, t0, t1):
    bg(sh, "paper")
    c.item(sh, p.stadium(520), 760, 760, 1, None)
    tl_ = W(c, "loses", t0)
    for k in range(6):
        coin = c.item(sh, p.euro_coin(34).replace("€", "$"), 960 + k * 30, 520, 1, tl_ - 0.2 + k * 0.06, "pop")
        c.tween(coin, tl_ + k * 0.08, 0.8, "translate(0 0) scale(1)", f"translate({600 + k * 40} {-200 + k * 60}) scale(1)", "power2.in")
    label(c, sh, W(c, "revenue,", t0), "REVENUE GONE", 1400, 260, "red", 46)


# 336.5 "the business could collapse."
def biz_collapse(c, sh, t0, t1):
    bg(sh, "wall")
    own = char(c, sh, 1450, 1010, 1.2, OWNER_A, face=-1, mouth="frown", t0=t0, t1=t1, seed=22)
    st = c.item(sh, p.stadium(620), 700, 860, 1, None)
    tc = W(c, "collapse.", t0)
    c.tw(f'tl.to("#{st}",{{attr:{{transform:"translate(0 60) rotate(-6) scale(1 0.6)"}},duration:0.5,ease:"power3.in"}},{tc - 0.2:.3f});')
    c.mark(tc - 0.2)
    c.sfx_at(tc + 0.25, "thud")
    own.pose(tc, "facepalm")
    c.item(sh, f'<ellipse rx="380" ry="60" fill="#D9CBAA" opacity=".9"/>', 700, 900, 1, tc + 0.1, "grow")


# 338.7 "So protecting owners from a bad season is half the system."
def half_one(c, sh, t0, t1):
    bg(sh, "paper")
    circ = f'<circle r="260" fill="{WHITE}" {p.S}/><line x1="0" y1="-260" x2="0" y2="260" {p.S} stroke-width="6"/>'
    c.item(sh, circ, 960, 540, 1, None)
    th = W(c, "half", t0)
    c.item(sh, f'<path d="M0 -260 A260 260 0 0 0 0 260 Z" fill="{SKY}" {p.S}/>', 960, 540, 1, th - 0.3, "fade")
    c.item(sh, f'<path d="M-70 -80 L70 -80 L70 0 Q70 70 0 100 Q-70 70 -70 0 Z" fill="{MONEY}" {p.S}/>', 830, 520, 1, t0 + 0.2, "pop")
    label(c, sh, W(c, "protecting", t0), "PROTECT OWNERS", 500, 860, "tag", 40)


# 342.7 "The other half is controlling how much they spend trying to have a good one."
def half_two(c, sh, t0, t1):
    bg(sh, "paper")
    c.item(sh, f'<circle r="260" fill="{WHITE}" {p.S}/><line x1="0" y1="-260" x2="0" y2="260" {p.S} stroke-width="6"/>'
           f'<path d="M0 -260 A260 260 0 0 0 0 260 Z" fill="{SKY}" {p.S}/>', 960, 540, 1, None)
    c.item(sh, f'<path d="M-70 -80 L70 -80 L70 0 Q70 70 0 100 Q-70 70 -70 0 Z" fill="{MONEY}" {p.S}/>', 830, 520, 1, None)
    to = W(c, "other half", t0)
    c.item(sh, f'<path d="M0 -260 A260 260 0 0 1 0 260 Z" fill="{MUSTARD}" {p.S}/>', 960, 540, 1, to, "fade")
    c.item(sh, money_pile(3), 1090, 600, 0.7, to + 0.3, "pop")
    tc = W(c, "controlling", t0)
    c.item(sh, f'<rect x="-110" y="-20" width="220" height="40" rx="8" fill="{BRICK}" {p.S} stroke-width="5"/>', 1090, 470, 1, tc, "down")
    label(c, sh, tc + 0.2, "CONTROL SPENDING", 1440, 860, "tag", 40)
    label(c, sh, t0, "PROTECT OWNERS", 500, 860, "tag", 40)


# 347.5 "And that's where Lionel Messi makes things interesting."
def messi_enters(c, sh, t0, t1):
    bg(sh, "dark")
    spot = f'<path d="M-120 -1100 L120 -1100 L420 0 L-420 0 Z" fill="#FBF5E6" opacity=".18"/><ellipse rx="420" ry="70" fill="#FBF5E6" opacity=".25"/>'
    c.item(sh, spot, 960, 1010, 1, t0 + 0.05, "fade", bleed=True)
    tm = W(c, "Lionel Messi", t0)
    ph = PH("messi")
    if ph:
        K.photo(c, sh, tm - 0.2, ph, "Lionel Messi, Inter Miami", 960, 500, 520, rot=2, credit="messi")
    else:
        pl = player(c, sh, "intermiami", 960, 1010, 1.4, face=0, number="10", t0=t0, t1=t1, seed=23, hair="side", hair_color="#5A4632", beard=True)
        pl.enter(tm - 0.3, "up", 0.6, dist=500)
        label(c, sh, tm + 0.2, "LIONEL MESSI", 960, 170, "pill", 56)
    c.item(sh, f'<circle r="105" fill="{WHITE}" {p.S}/>' + crest("intermiami", 160, "MIA", "#F2B3C6"), 1560, 300, 1, W(c, "interesting.", t0) - 0.3, "pop")
