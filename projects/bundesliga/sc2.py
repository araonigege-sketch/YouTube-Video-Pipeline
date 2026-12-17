"""Parts 3–4 — the stands (prices, full grounds, the Yellow Wall, fans as the product) and life after relegation."""
import math
import random

from common import (AUDITOR, BANKER, BVB_FAN, BVB_FAN2, CHILD, CLUB_PRES, DFL_EXEC, DFL_EXEC2, FACE, HOST, INVESTOR, MEMBER, MEMBER2,
                    MEMBER3, NAVY, PE_INVESTOR, C, Char, K, L, PH, W, X, Y, badge, bg, cal, char, crest, de_map, door, label, logo,
                    money_pile, p, pie_slices, player, price_tag, shield, terrace, ticket, tv_screen,
                    INK, INK2, CREAM, MUSTARD, MONEY, BRICK, SKY, WOOD, WHITE)
from sc1 import BAY, BVB, clubhouse

PARENT = dict(hair="long", hair_color="#5A4632", **C.casual("#7FA6A0", "#3B4650"), scarf=BAY)
SHOPPER = dict(hair="short", **C.casual("#9AA3A8", "#4A5A6A"))
HSV_FAN = dict(hair="short", **C.casual("#FFFDF7", "#22282C"), scarf="#2F5FA6")
S04_FAN = dict(hair="curly", hair_color="#3A2A1E", **C.casual("#1F4E9E", "#4A5A6A"), scarf=WHITE)


def stands_bg(sh, cols=(BVB, "#22282C"), seed=1):
    sh.add(f'<rect x="0" y="0" width="1920" height="1080" fill="#B8AE98"/>')
    sh.add(f'<g transform="translate(0 20)">{terrace(15, 1920, 0, cols, seed)}</g>')
    sh.surface = "busy"


def levels2(c, sh, t, x=960, y0=330, gap=300, names=("BUNDESLIGA", "2. BUNDESLIGA"), keys=("bundesliga", "bundesliga2")):
    ys = []
    for k, (nm, key) in enumerate(zip(names, keys)):
        y = y0 + k * gap
        ys.append(y)
        c.item(sh, f'<rect x="-640" y="-80" width="1280" height="160" rx="18" fill="{[SKY, "#E6DBBE"][k]}" {p.S}/>', x, y, 1, t if t is None else t + k * 0.1, "pop")
        c.item(sh, badge(key, 70, nm), x - 500, y, 1, t if t is None else t + k * 0.1, "pop")
    return ys


# ================================================================ 183.0 "You can see that most clearly in the stands."
def in_the_stands(c, sh, t0, t1):
    stands_bg(sh, (BAY, WHITE, BVB, "#22282C", SKY), 3)
    label(c, sh, t0 + 0.3, "THE STANDS", 960, 120, "pill", 56)


# 186.0 "In the twenty twenty-five to twenty-six season, the average standing ticket at a Bundesliga match cost €12.27."
def standing_ticket(c, sh, t0, t1):
    bg(sh, "paper")
    c.item(sh, ticket("STANDING", "", 760, 340, MUSTARD), 860, 520, 1, W(c, "standing ticket", t0) - 0.3, "drop", rot=-3)
    c.handwrite(sh, W(c, "€12.27.", t0) - 0.2, "€12.27", 640, 640, 120, INK, d=0.6, box=(500, 450, 1080, 690), surface="#E3B14B")
    label(c, sh, t0 + 0.2, "2025–26 · AVERAGE", 860, 180, "tag", 44)
    c.item(sh, badge("bundesliga", 80, "BUNDESLIGA"), 1600, 200, 1, W(c, "Bundesliga match", t0), "pop")


# 194.7 "A seat cost €37.14 on average."
def seat_ticket(c, sh, t0, t1):
    bg(sh, "paper")
    c.item(sh, ticket("STANDING", "€12.27", 520, 240, MUSTARD), 500, 420, 0.9, None, rot=-3)
    c.item(sh, ticket("SEAT", "", 640, 300, SKY), 1300, 600, 1, t0 + 0.1, "drop", rot=3)
    c.handwrite(sh, W(c, "€37.14", t0) - 0.1, "€37.14", 1110, 700, 110, INK, d=0.6, box=(990, 520, 1480, 740), surface="#7FA6C9")
    label(c, sh, t0 + 0.2, "AVERAGE SEAT", 1300, 330, "tag", 40)


# 199.1 "At Bayern Munich, the cheapest season ticket for the twenty twenty-six to twenty-seven season costs €180,"
def season_ticket(c, sh, t0, t1):
    bg(sh, "paper")
    card = (f'<rect x="-420" y="-260" width="840" height="520" rx="30" fill="{BAY}" {p.S}/>'
            f'<rect x="-380" y="-110" width="760" height="300" rx="16" fill="{CREAM}" {p.S} stroke-width="5"/>'
            + p._t("SEASON TICKET 2026–27", 0, -170, 44, WHITE))
    c.item(sh, card, 860, 560, 1, t0 + 0.05, "up")
    c.item(sh, f'<circle r="74" fill="{WHITE}" {p.S}/>' + logo("bayern", 0, 0, 120), 1360, 300, 1, t0 + 0.2, "pop")
    label(c, sh, W(c, "season ticket", t0), "SEASON TICKET", 420, 200, "tag", 40)
    c.item(sh, p.sparkle_star(34), 360, 600, 1, W(c, "twenty-seven season", t0), "pop")
    c.handwrite(sh, W(c, "€180,", t0) - 0.2, "€180", 700, 640, 130, INK, d=0.5, box=(500, 460, 1220, 740), surface="cream")
    label(c, sh, W(c, "cheapest", t0), "CHEAPEST", 1440, 860, "red", 44)


# 207.5 "or about €10.59 a game."
def per_game(c, sh, t0, t1):
    bg(sh, "paper")
    for k in range(17):
        x, y = 330 + (k % 9) * 160, 330 + (k // 9) * 180
        c.item(sh, f'<circle r="58" fill="{WHITE}" {p.S}/>' + p.football(30), x, y, 1, t0 + 0.05 + k * 0.03, "pop")
    label(c, sh, t0 + 0.4, "17 HOME GAMES", 960, 160, "tag", 44)
    c.handwrite(sh, W(c, "€10.59", t0) - 0.1, "≈ €10.59 a game", 520, 880, 104, INK, d=0.8)


# 210.5 "And the grounds are full."
def grounds_full(c, sh, t0, t1):
    stands_bg(sh, (BAY, WHITE, BVB, "#22282C", SKY, MONEY), 5)
    c.item(sh, Y.signboard("SOLD OUT", 400, BRICK, WHITE, 60), 960, 540, 1, t0 + 0.2, "stamp", rot=-6, sfx="stamp")


# 212.3 "The Bundesliga averaged 41,562 tickets per match in the 2025–26 season, with stadiums 96.1% occupied."
def avg_crowd(c, sh, t0, t1):
    bg(sh, "paper")
    c.item(sh, badge("bundesliga", 90, "BUNDESLIGA"), 300, 180, 1, t0 + 0.05, "pop")
    c.item(sh, p.stadium(700), 700, 620, 1, t0 + 0.1, "up")
    c.handwrite(sh, W(c, "41,562", t0) - 0.1, "41,562 a match", 360, 930, 92, INK, d=0.8)
    label(c, sh, W(c, "per match", t0), "TICKETS PER MATCH", 700, 200, "tag", 40)
    label(c, sh, W(c, "season,", t0) - 0.3, "2025–26", 1480, 200, "plain", 44)
    to = W(c, "96.1%", t0)
    gauge = f'<path d="M-220 0 A220 220 0 0 1 220 0" fill="none" stroke="#E6DBBE" stroke-width="54"/>'
    c.item(sh, gauge, 1480, 600, 1, to - 0.6, "pop")
    i = c.uid("g")
    L_ = 691
    sh.add(f'<path id="{i}" d="M1260 600 A220 220 0 0 1 1700 600" fill="none" stroke="{MONEY}" stroke-width="54" stroke-dasharray="{L_}" stroke-dashoffset="{L_}"/>')
    c.tw(f'tl.set("#{i}",{{attr:{{"stroke-dashoffset":{L_}}}}},0);tl.to("#{i}",{{attr:{{"stroke-dashoffset":{L_ * (1 - 0.961):.0f}}},duration:0.8,ease:"power2.out"}},{to - 0.4:.3f});')
    c.mark(to - 0.4)
    label(c, sh, to + 0.2, "96.1% FULL", 1480, 700, "pill", 50)


# 223.8 "At Dortmund, almost 80,000 people turn up for every home game,"
def dortmund_80k(c, sh, t0, t1):
    bg(sh, "cork")
    ph = PH("westfalen")
    if ph:
        K.photo(c, sh, t0 + 0.05, ph, "Signal Iduna Park, Dortmund", 760, 520, 820, rot=-2, credit="westfalen")
    else:
        sh.add(f'<g transform="translate(0 0)">{terrace(9, 1920, 140, (BVB, "#22282C"), 9)}</g>')
    c.item(sh, badge("dortmund", 120, "BVB"), 1600, 260, 1, t0 + 0.1, "pop")
    c.handwrite(sh, W(c, "80,000", t0) - 0.1, "~80,000", 1360, 700, 110, INK, d=0.5, note=True)


# 227.9 "many of them standing on the famous Yellow Wall."
def yellow_wall(c, sh, t0, t1):
    ph = PH("yellowwall")
    if ph:
        bg(sh, "cork")
        K.photo(c, sh, t0 + 0.05, ph, "The Yellow Wall (Südtribüne)", 860, 520, 640, rot=1, credit="yellowwall")
        label(c, sh, W(c, "Yellow Wall.", t0) - 0.2, "THE YELLOW WALL", 1520, 900, "pill", 50)
    else:
        stands_bg(sh, (BVB, BVB, BVB, "#22282C"), 11)
        label(c, sh, W(c, "Yellow Wall.", t0) - 0.2, "THE YELLOW WALL", 960, 120, "pill", 60)


# 231.6 "Now, your first reaction might be that German clubs are leaving a fortune on the table."
def fortune_table(c, sh, t0, t1):
    bg(sh, "wall")
    c.item(sh, f'<rect x="-360" y="0" width="720" height="40" fill="{WOOD}" {p.S}/><rect x="-330" y="40" width="30" height="180" fill="{WOOD}" {p.S}/>'
           f'<rect x="300" y="40" width="30" height="180" fill="{WOOD}" {p.S}/>', 1100, 800, 1, None)
    c.item(sh, money_pile(9), 1100, 790, 1.3, W(c, "fortune", t0) - 0.2, "drop")
    ex = char(c, sh, 420, 1010, 1.25, CLUB_PRES, face=1, t0=t0, t1=t1, seed=1)
    ex.pose(W(c, "leaving", t0), "shrug")
    label(c, sh, W(c, "on the table.", t0) - 0.2, "LEFT ON THE TABLE?", 1100, 300, "card", 46)


# 237.1 "And in a narrow sense, maybe they are."
def maybe_they_are(c, sh, t0, t1):
    bg(sh, "wall")
    host = char(c, sh, 960, 1010, 1.4, HOST, face=0, t0=t0, t1=t1, seed=2)
    host.pose(t0 + 0.1, "shrug").mouth(t0 + 0.1, "flat")
    label(c, sh, t0 + 0.3, "MAYBE", 1320, 380, "card", 50)


# 239.6 "But football supporters aren't ordinary customers."
def not_customers(c, sh, t0, t1):
    bg(sh, "wall")
    a = char(c, sh, 560, 1010, 1.25, SHOPPER, face=1, pose="hold", t0=t0, t1=t1, seed=3)
    c.item(sh, f'<path d="M-60 -40 L60 -40 L50 60 L-50 60 Z" fill="{MUSTARD}" {p.S}/><path d="M-30 -40 Q0 -90 30 -40" fill="none" {p.S} stroke-width="6"/>', 700, 700, 1, None)
    label(c, sh, t0 + 0.1, "CUSTOMER", 560, 300, "tag", 44)
    b = char(c, sh, 1360, 1010, 1.25, BVB_FAN, face=-1, pose="celebrate", mouth="grin", t0=t0, t1=t1, seed=4)
    label(c, sh, W(c, "supporters", t0), "SUPPORTER", 1360, 300, "pill", 44)
    c.item(sh, p._t("≠", 0, 50, 200, BRICK), 960, 640, 1, W(c, "aren't ordinary", t0), "stamp")


# 242.8 "They're also part of the product."
def part_of_product(c, sh, t0, t1):
    bg(sh, "wall")
    c.item(sh, tv_screen(1000, 560, ""), 960, 480, 1, None)
    for k in range(8):
        c.item(sh, f'<circle cx="0" cy="-30" r="26" fill="{FACE}" {p.S} stroke-width="4"/><path d="M-40 40 Q-40 0 0 0 Q40 0 40 40 Z" fill="{[BVB, "#22282C"][k % 2]}" {p.S} stroke-width="4"/>',
               560 + k * 115, 600, 1, t0 + 0.1 + k * 0.05, "up")
    label(c, sh, t0 + 0.4, "PART OF THE PRODUCT", 960, 900, "pill", 50)


# 245.1 "A match played in front of a packed, noisy stadium is a completely different thing to watch from one played in front of empty seats."
def full_vs_empty(c, sh, t0, t1):
    bg(sh, "paper")
    cid = c.uid("lcp")
    left = (f'<rect x="-420" y="-260" width="840" height="520" rx="20" fill="#BFD6DA" {p.S}/>'
            f'<clipPath id="{cid}"><rect x="-420" y="-260" width="840" height="520" rx="20"/></clipPath>'
            f'<g clip-path="url(#{cid})"><g transform="translate(-420 -260)">{terrace(6, 840, 10, (BVB, "#22282C", BAY), 13)}</g></g>')
    c.item(sh, left, 510, 520, 1, W(c, "packed", t0) - 0.2, "pop")
    label(c, sh, W(c, "noisy", t0), "PACKED", 510, 860, "pill", 48)
    right = (f'<rect x="-420" y="-260" width="840" height="520" rx="20" fill="#BFD6DA" {p.S}/>'
             + "".join(f'<rect x="-420" y="{-200 + k * 80}" width="840" height="30" fill="#CFC3A4"/>' for k in range(6)))
    c.item(sh, right, 1410, 520, 1, W(c, "empty seats.", t0) - 0.6, "pop")
    label(c, sh, W(c, "empty seats.", t0) - 0.3, "EMPTY", 1410, 860, "tag", 48)


# 253.2 "That atmosphere is what broadcasters are paying for."
def broadcasters_pay(c, sh, t0, t1):
    stands_bg(sh, (BVB, "#22282C"), 15)
    cam = (f'<rect x="-160" y="-100" width="300" height="200" rx="20" fill="#3B4650" {p.S}/><circle cx="170" cy="0" r="70" fill="#22282C" {p.S}/>'
           f'<circle cx="170" cy="0" r="34" fill="{SKY}"/><rect x="-40" y="100" width="40" height="300" fill="{INK}"/>')
    c.item(sh, cam, 520, 620, 1, t0 + 0.05, "left")
    c.item(sh, p.money_bag("€"), 1360, 640, 1.2, W(c, "paying", t0) - 0.2, "pop")
    label(c, sh, W(c, "broadcasters", t0), "BROADCASTERS", 520, 300, "tag", 44)


# 256.6 "It's what sponsors want their names next to."
def sponsors_next(c, sh, t0, t1):
    stands_bg(sh, (BVB, "#22282C"), 17)
    for k, key in enumerate(("adidas", "allianz", "audi")):
        c.item(sh, f'<rect x="-260" y="-70" width="520" height="140" fill="{WHITE}" {p.S}/>' + (logo(key, 0, 0, 90) or p._t("SPONSOR", 0, 14, 40, INK)),
               380 + k * 580, 900, 1, t0 + 0.1 + k * 0.15, "up")


# 259.4 "And a child who can afford to go with their parents today"
def child_today(c, sh, t0, t1):
    bg(sh, "sky", skyline="generic")
    c.item(sh, p.stadium(800), 1400, 860, 1, None)
    par = char(c, sh, 420, 1010, 1.2, PARENT, face=1, t0=t0, t1=t1, seed=5)
    kid = char(c, sh, 620, 1010, 0.8, CHILD, face=1, t0=t0, t1=t1, seed=6)
    for ch in (par, kid):
        ch.walk(t0 + 0.1, t1, 1000 if ch is par else 1180, step=0.24)
    label(c, sh, W(c, "today", t0) - 0.2, "TODAY", 600, 240, "tag", 48)


# 263.0 "is the season-ticket holder, the shirt buyer and the TV subscriber of tomorrow."
def tomorrow(c, sh, t0, t1):
    bg(sh, "wall")
    ad = char(c, sh, 520, 1010, 1.3, dict(hair="curly", hair_color="#8A6A3A", **C.fan("bayern")), face=1, t0=t0, t1=t1, seed=7)
    for k, (w, svg, txt) in enumerate((("season-ticket", ticket("SEASON", "", 280, 140, MUSTARD, stub=False), "SEASON TICKET"),
                                        ("shirt", f'<path d="M-90 -80 L-40 -100 L40 -100 L90 -80 L120 -20 L80 0 L80 100 L-80 100 L-80 0 L-120 -20 Z" fill="{BAY}" {p.S}/>', "SHIRT"),
                                        ("TV subscriber", tv_screen(200, 120, ""), "TV"))):
        tw = W(c, w, t0) - 0.1
        c.item(sh, svg, 1000 + k * 330, 520, 1, tw, "pop")
        label(c, sh, tw + 0.1, txt, 1000 + k * 330, 760, "plain", 36)
    label(c, sh, W(c, "tomorrow.", t0) - 0.2, "TOMORROW", 1330, 200, "pill", 50)


# 267.9 "So German clubs aren't refusing to make money. They're choosing how and where to make it."
def choosing_how(c, sh, t0, t1):
    bg(sh, "sky")
    c.item(sh, X.signpost(860, 940, [("TICKETS", -1, BAY), ("TV", 1, "#2F5D9E"), ("SPONSORS", -1, MONEY)]), 0, 0, 1, None)
    c.item(sh, p.money_bag("€"), 1500, 700, 1.2, t0 + 0.1, "pop")
    c.item(sh, p.tick(110), 1660, 520, 1, W(c, "aren't refusing", t0), "stamp")
    label(c, sh, W(c, "choosing", t0), "CHOOSING HOW", 960, 160, "pill", 50)


# 274.0 "To be clear, 50+1 doesn't set ticket prices."
def not_prices(c, sh, t0, t1):
    bg(sh, "paper")
    c.item(sh, f'<rect x="-260" y="-130" width="520" height="260" rx="30" fill="none" stroke="{BRICK}" stroke-width="14"/>' + p._t("50+1", 0, 46, 130, BRICK), 560, 520, 1, t0 + 0.1, "pop")
    c.item(sh, price_tag("€ PRICE", 360), 1360, 520, 1, W(c, "ticket prices.", t0) - 0.4, "pop", rot=-6)
    c.item(sh, p._t("≠", 0, 50, 200, INK), 960, 540, 1, W(c, "doesn't", t0), "stamp")


# 278.1 "Stadium sizes, standing terraces, supporter groups and decades of football culture all play a part."
def many_factors(c, sh, t0, t1):
    bg(sh, "paper")
    items = (("Stadium sizes,", p.stadium(260), "STADIUM SIZE"),
             ("standing terraces,", "".join(f'<rect x="{-150 + k * 40}" y="{-60 + k * 40}" width="{300 - k * 40}" height="40" fill="#B8AE98" {p.S} stroke-width="4"/>' for k in range(4))
              + "".join(f'<circle cx="{-110 + j * 55}" cy="-80" r="18" fill="{FACE}" {p.S} stroke-width="3"/><rect x="{-128 + j * 55}" y="-64" width="36" height="14" rx="4" fill="{BVB}"/>' for j in range(5)), "TERRACES"),
             ("supporter groups", "".join(f'<circle cx="{-60 + k * 60}" cy="-10" r="24" fill="{FACE}" {p.S} stroke-width="4"/><rect x="{-80 + k * 60}" y="16" width="40" height="40" rx="8" fill="{[BAY, BVB, SKY][k]}" {p.S} stroke-width="3"/>' for k in range(3)), "SUPPORTER GROUPS"),
             ("decades", f'<circle r="90" fill="{WHITE}" {p.S}/>' + p.football(60), "FOOTBALL CULTURE"))
    for k, (w, svg, txt) in enumerate(items):
        tw = W(c, w, t0) - 0.15
        c.item(sh, svg, 300 + k * 440, 500, 1, tw, "pop")
        label(c, sh, tw + 0.1, txt, 300 + k * 440, 720, "tag", 30)
    label(c, sh, W(c, "play a part.", t0) - 0.2, "ALL PLAY A PART", 960, 920, "pill", 48)


# 284.7 "But clubs that answer to their members are far more likely to think twice before doubling the price of a terrace."
def think_twice(c, sh, t0, t1):
    bg(sh, "wall")
    ex = char(c, sh, 520, 1010, 1.25, CLUB_PRES, face=1, pose="hold", t0=t0, t1=t1, seed=8)
    tag = c.item(sh, price_tag("€12", 260), 800, 560, 1, t0 + 0.1, "pop")
    td = W(c, "doubling", t0)
    c.item(sh, price_tag("€24?", 300, BRICK, WHITE), 800, 400, 1, td - 0.2, "pop")
    for k in range(4):
        m = char(c, sh, 1180 + k * 170, 1010, 0.85, [MEMBER, MEMBER2, MEMBER3, BVB_FAN][k], face=-1, t0=t0, t1=t1, seed=9 + k)
        m.pose(W(c, "members", t0) + k * 0.08, "cross").mouth(W(c, "members", t0), "frown")
    ex.pose(W(c, "think twice", t0), "think")
    label(c, sh, W(c, "think twice", t0) + 0.2, "THINK TWICE", 960, 160, "card", 48)


# ================================================================ 292.1 "But the real test of this philosophy isn't what happens when a club is winning."
def when_winning(c, sh, t0, t1):
    sh.add(X.pitch_scene(stands=True))
    sh.surface = "busy"
    for k in range(3):
        pl = player(c, sh, "hamburg", 600 + k * 360, 1010, 1.1, face=0, pose="celebrate", mouth="grin", number=str(7 + k), t0=t0, t1=t1, seed=13 + k)
    c.item(sh, Y.trophy("big"), 960, 600, 0.8, t0 + 0.1, "pop")
    label(c, sh, W(c, "real test", t0), "THE REAL TEST", 960, 160, "tag", 48)
    label(c, sh, W(c, "philosophy", t0), "PHILOSOPHY", 420, 300, "card", 40)
    c.item(sh, p.sparkle_star(40), 1500, 300, 1, W(c, "winning.", t0) - 0.3, "pop")


# 296.7 "It's what happens when everything goes wrong."
def goes_wrong(c, sh, t0, t1):
    sh.add(X.pitch_scene(stands=True, night=True))
    sh.surface = "busy"
    for k in range(3):
        pl = player(c, sh, "hamburg", 600 + k * 360, 1010, 1.1, face=0, pose="facepalm", mouth="frown", number=str(7 + k), t0=t0, t1=t1, seed=16 + k)
    cloud = f'<ellipse rx="300" ry="110" fill="#7D8A90" {p.S}/>' + "".join(f'<line x1="{x}" y1="110" x2="{x - 30}" y2="220" stroke="{SKY}" stroke-width="8"/>' for x in range(-200, 220, 80))
    c.item(sh, cloud, 960, 300, 1, t0 + 0.1, "down")


# 299.9 "Hamburg had played in every Bundesliga season since the league began."
def hamburg_ever(c, sh, t0, t1):
    bg(sh, "cork")
    ph = PH("volkspark")
    if ph:
        K.photo(c, sh, t0 + 0.05, ph, "Volksparkstadion, Hamburg", 1160, 500, 760, rot=2, credit="volkspark")
    c.item(sh, badge("hamburg", 150, "HSV"), 400, 380, 1, t0 + 0.1, "pop")
    c.handwrite(sh, W(c, "every Bundesliga", t0), "every season since the league began", 160, 990, 62, INK, d=1.0, surface="cork")


# 304.5 "Then, in 2018, they were relegated."
def hamburg_down(c, sh, t0, t1):
    bg(sh, "paper")
    ys = levels2(c, sh, None)
    i = c.item(sh, badge("hamburg", 110, "HSV"), 1100, ys[0], 1, None)
    tr = W(c, "relegated.", t0)
    c.tween(i, tr - 0.3, 0.6, "translate(0 0) scale(1)", f"translate(0 {ys[1] - ys[0]}) scale(1)", "bounce.out")
    cal(c, sh, t0 + 0.05, "RELEGATED", "2018", 1600, 220, 0.75, tab=BRICK)
    c.sfx_at(tr + 0.1, "thud")


# 307.6 "They stayed in the second division for seven seasons before finally coming back up in 2025."
def seven_seasons(c, sh, t0, t1):
    bg(sh, "paper")
    ys = levels2(c, sh, None)
    i = c.item(sh, badge("hamburg", 110, "HSV"), 1100, ys[1], 1, None)
    ts = W(c, "seven seasons", t0) - 0.3
    for k in range(7):
        c.item(sh, f'<rect x="-34" y="-34" width="68" height="68" rx="10" fill="{WHITE}" {p.S} stroke-width="4"/>' + p._t(str(k + 1), 0, 14, 36, INK),
               700 + k * 100, ys[1] + 190, 1, ts + k * 0.08, "pop")
    tb = W(c, "back up", t0)
    c.tween(i, tb - 0.2, 0.7, "translate(0 0) scale(1)", f"translate(0 {ys[0] - ys[1]}) scale(1)", "back.out(1.4)")
    cal(c, sh, W(c, "2025.", t0) - 0.2, "PROMOTED", "2025", 1600, 220, 0.75, tab=MONEY)


# 314.0 "Schalke, one of the biggest clubs in the country, have also dropped down."
def schalke_down(c, sh, t0, t1):
    bg(sh, "cork")
    ph = PH("veltins")
    if ph:
        K.photo(c, sh, t0 + 0.05, ph, "Veltins-Arena, Gelsenkirchen", 1160, 500, 760, rot=-2, credit="veltins")
    i = c.item(sh, badge("schalke", 150, "S04"), 400, 360, 1, t0 + 0.1, "pop")
    td = W(c, "dropped down.", t0)
    c.tween(i, td - 0.3, 0.6, "translate(0 0) scale(1)", "translate(0 320) scale(1)", "bounce.out")
    label(c, sh, td, "2. BUNDESLIGA", 400, 900, "red", 40)


# 318.3 "And in the twenty twenty-five to twenty-six season, they averaged more than 61,000 fans a game in the second division."
def schalke_61k(c, sh, t0, t1):
    stands_bg(sh, ("#1F4E9E", WHITE), 23)
    c.item(sh, f'<circle r="90" fill="{WHITE}" {p.S}/>' + logo("schalke", 0, 0, 140), 300, 220, 1, t0 + 0.05, "pop")
    c.handwrite(sh, W(c, "61,000", t0) - 0.1, "61,000+ a game", 620, 560, 110, INK, d=0.8, note=True)
    label(c, sh, W(c, "second division.", t0) - 0.2, "IN THE SECOND DIVISION", 960, 860, "pill", 48)


# 326.3 "That tells you something important."
def something_important(c, sh, t0, t1):
    bg(sh, "wall")
    host = char(c, sh, 960, 1010, 1.4, HOST, face=0, t0=t0, t1=t1, seed=20)
    host.pose(t0 + 0.1, "fistup").mouth(t0 + 0.1, "o")
    c.item(sh, p.sparkle_star(40), 1220, 320, 1, t0 + 0.3, "pop")


# 328.1 "In Germany, relegation hurts."
def relegation_hurts(c, sh, t0, t1):
    bg(sh, "paper")
    c.item(sh, shield(NAVY, 260), 960, 520, 1, None)
    band = f'<rect x="-120" y="-26" width="240" height="52" rx="10" fill="{CREAM}" {p.S} stroke-width="4"/>'
    c.item(sh, band, 900, 470, 1, t0 + 0.4, "pop", rot=-30)
    c.item(sh, band, 1010, 560, 1, t0 + 0.6, "pop", rot=20)
    label(c, sh, t0 + 0.2, "RELEGATION HURTS", 960, 860, "red", 52)


# 330.8 "But it doesn't wipe out a club's identity."
def identity_stays(c, sh, t0, t1):
    bg(sh, "paper")
    c.item(sh, shield(NAVY, 260), 960, 520, 1, None)
    er = (f'<rect x="-110" y="-50" width="220" height="100" rx="12" fill="{BRICK}" {p.S}/><rect x="-110" y="10" width="220" height="40" rx="8" fill="{CREAM}" {p.S} stroke-width="4"/>')
    e = c.item(sh, er, 1400, 360, 1, t0 + 0.1, "pop", rot=-20)
    c.tween(e, t0 + 0.4, 1.0, "translate(0 0) scale(1)", "translate(-360 140) scale(1)", "sine.inOut", repeat=1, yoyo=True)
    c.item(sh, p.tick(120), 1300, 760, 1, W(c, "identity.", t0) - 0.2, "stamp")
    label(c, sh, W(c, "identity.", t0) - 0.2, "IDENTITY INTACT", 960, 920, "pill", 48)


# 333.5 "And the numbers show it."
def numbers_show(c, sh, t0, t1):
    bg(sh, "paper")
    c.item(sh, badge("bundesliga2", 140, "2. BUNDESLIGA"), 960, 480, 1, t0 + 0.1, "pop")
    c.item(sh, p.magnifier(90), 1200, 600, 1, t0 + 0.4, "pop")


# 335.1 "In the twenty twenty-four to twenty-five season, Germany's second division generated €1.21 billion in revenue,"
def second_revenue(c, sh, t0, t1):
    bg(sh, "paper")
    c.item(sh, badge("bundesliga2", 100, "2. BUNDESLIGA"), 300, 200, 1, t0 + 0.05, "pop")
    label(c, sh, t0 + 0.2, "2024–25", 300, 360, "tag", 40)
    c.item(sh, Y.flag_de(140, 92), 1600, 200, 1, W(c, "Germany's", t0), "pop")
    tb = W(c, "€1.21", t0)
    c.item(sh, money_pile(12), 860, 820, 1.4, tb - 0.6, "up")
    c.handwrite(sh, tb - 0.1, "€1.21 billion", 1100, 400, 110, INK, d=0.7)


# 341.5 "and 15 of its 18 clubs finished in profit."
def fifteen_of_18(c, sh, t0, t1):
    bg(sh, "paper")
    t15 = W(c, "15 of", t0) - 0.3
    for k in range(18):
        x, y = 360 + (k % 9) * 150, 400 + (k // 9) * 200
        c.item(sh, shield("#E6DBBE", 100), x, y, 1, None)
        if k < 15:
            c.item(sh, shield(MONEY, 100), x, y, 1, t15 + k * 0.04, "pop")
    c.handwrite(sh, t15 + 0.8, "15 of 18 in profit", 500, 860, 96, INK, d=0.8)


# 346.8 "The following season, it sold almost 8.7 million tickets, an average of 28,386 a match."
def tickets_87(c, sh, t0, t1):
    bg(sh, "paper")
    c.item(sh, badge("bundesliga2", 90, "2. BUNDESLIGA"), 300, 180, 1, t0 + 0.05, "pop")
    r = random.Random(9)
    t8 = W(c, "8.7 million", t0) - 0.5
    for k in range(12):
        c.item(sh, ticket("", "", 180, 90, [MUSTARD, CREAM, SKY][k % 3]), 600 + (k % 6) * 200 + r.uniform(-15, 15), 380 + (k // 6) * 120, 1, t8 + k * 0.04, "drop", rot=r.uniform(-12, 12))
    c.handwrite(sh, t8 + 0.4, "~8.7 million tickets", 520, 780, 90, INK, d=0.8)
    c.handwrite(sh, W(c, "28,386", t0) - 0.1, "28,386 a match", 640, 960, 80, BRICK, d=0.7, sfx=None)


# 355.6 "That's an extraordinary number for a second division. Most football leagues would love to have that level of demand in their top flight."
def envy(c, sh, t0, t1):
    bg(sh, "wall")
    c.item(sh, badge("bundesliga2", 120, "2. BUNDESLIGA"), 960, 300, 1, t0 + 0.05, "pop")
    for k in range(3):
        ex = char(c, sh, 420 + k * 540, 1010, 1.0, [DFL_EXEC2, BANKER, AUDITOR][k], face=1 if k == 0 else -1 if k == 2 else 0, t0=t0, t1=t1, seed=24 + k)
        ex.mouth(W(c, "extraordinary", t0), "o")
    tl_ = W(c, "would love", t0)
    for k in range(3):
        c.item(sh, f'<ellipse rx="140" ry="70" fill="{WHITE}" {p.S}/>' + p._t("TOP FLIGHT?", 0, 12, 26, INK), 420 + k * 540, 560, 1, tl_ + k * 0.1, "pop")
    label(c, sh, W(c, "extraordinary", t0), "EXTRAORDINARY", 960, 130, "pill", 48)


# 363.2 "The structure helps, too. Two clubs go up and two come down automatically."
def two_up_two_down(c, sh, t0, t1):
    bg(sh, "paper")
    ys = levels2(c, sh, None)
    tu = W(c, "go up", t0) - 0.2
    for k in range(2):
        i = c.item(sh, shield(MONEY, 70), 1000 + k * 120, ys[1], 1, tu - 0.2, "pop")
        c.tween(i, tu + k * 0.1, 0.6, "translate(0 0) scale(1)", f"translate(0 {ys[0] - ys[1]}) scale(1)", "power2.inOut")
    td = W(c, "come down", t0) - 0.2
    for k in range(2):
        i = c.item(sh, shield(BRICK, 70), 1300 + k * 120, ys[0], 1, td - 0.2, "pop")
        c.tween(i, td + k * 0.1, 0.6, "translate(0 0) scale(1)", f"translate(0 {ys[1] - ys[0]}) scale(1)", "power2.inOut")
    label(c, sh, W(c, "automatically.", t0) - 0.2, "AUTOMATIC", 960, 900, "tag", 48)


# 368.1 "Then the team that finishes 16th in the Bundesliga plays the team that finishes third in the second division over two legs."
def relegation_playoff(c, sh, t0, t1):
    bg(sh, "paper")
    a = f'<rect x="-220" y="-90" width="440" height="180" rx="18" fill="{SKY}" {p.S}/>' + p._t("16th", 0, -10, 70, INK) + p._t("BUNDESLIGA", 0, 50, 30, INK)
    b = f'<rect x="-220" y="-90" width="440" height="180" rx="18" fill="#E6DBBE" {p.S}/>' + p._t("3rd", 0, -10, 70, INK) + p._t("2. BUNDESLIGA", 0, 50, 30, INK)
    c.item(sh, a, 480, 460, 1, W(c, "16th", t0) - 0.2, "pop")
    c.item(sh, p.vs_badge(70), 960, 460, 1, W(c, "plays", t0), "pop")
    c.item(sh, b, 1440, 460, 1, W(c, "third", t0) - 0.2, "pop")
    tl_ = W(c, "two legs.", t0) - 0.3
    for k in range(2):
        c.item(sh, f'<rect x="-120" y="-40" width="240" height="80" rx="14" fill="{MUSTARD}" {p.S} stroke-width="5"/>' + p._t(f"LEG {k + 1}", 0, 14, 40, INK),
               760 + k * 400, 760, 1, tl_ + k * 0.2, "pop")
    label(c, sh, t0 + 0.1, "RELEGATION PLAY-OFF", 960, 170, "tag", 46)


# 376.1 "It adds drama and television value, although it often favours the top-flight club."
def drama_tv(c, sh, t0, t1):
    bg(sh, "paper")
    c.item(sh, tv_screen(380, 220, p._t("PLAY-OFF", 0, 14, 44, INK)), 460, 440, 1, W(c, "television", t0) - 0.2, "pop")
    label(c, sh, W(c, "drama", t0), "DRAMA", 460, 160, "red", 48)
    sc = Y.scale(left_svg=f'<rect x="-120" y="-90" width="240" height="90" rx="12" fill="{SKY}" {p.S}/>' + p._t("TOP FLIGHT", 0, -34, 30, INK),
                 right_svg=f'<rect x="-120" y="-90" width="240" height="90" rx="12" fill="#E6DBBE" {p.S}/>' + p._t("2ND TIER", 0, -34, 30, INK), tilt=-10)
    c.item(sh, sc, 1340, 840, 1.0, W(c, "favours", t0) - 0.3, "pop")
    label(c, sh, W(c, "favours", t0), "OFTEN FAVOURS THE TOP FLIGHT", 1340, 250, "tag", 34)


# 381.4 "None of this makes relegation painless."
def not_painless(c, sh, t0, t1):
    bg(sh, "wall")
    f = char(c, sh, 960, 1010, 1.35, S04_FAN, face=0, pose="facepalm", mouth="frown", t0=t0, t1=t1, seed=27)
    label(c, sh, t0 + 0.3, "NOT PAINLESS", 1360, 360, "red", 48)


# 383.9 "Schalke are proof that a huge fan base can't make debt disappear."
def schalke_debt(c, sh, t0, t1):
    bg(sh, "paper")
    c.item(sh, f'<circle r="100" fill="{WHITE}" {p.S}/>' + logo("schalke", 0, 0, 150), 480, 400, 1, t0 + 0.05, "pop")
    for k in range(6):
        f = char(c, sh, 180 + k * 120, 1010, 0.6, S04_FAN, face=0, pose="celebrate", mouth="grin", t0=t0, t1=t1, seed=28 + k)
    c.item(sh, Y.chain_ball("DEBT"), 1300, 700, 1.3, W(c, "debt", t0) - 0.3, "drop", sfx="thud")
    label(c, sh, W(c, "huge fan base", t0), "A HUGE FAN BASE", 480, 640, "pill", 40)


# 388.8 "What the system does is let a club fail and still matter."
def fail_and_matter(c, sh, t0, t1):
    bg(sh, "night")
    spot = f'<path d="M-100 -900 L100 -900 L320 0 L-320 0 Z" fill="#FBF5E6" opacity=".18"/><ellipse rx="320" ry="60" fill="#FBF5E6" opacity=".25"/>'
    c.item(sh, spot, 960, 900, 1, t0 + 0.05, "fade", bleed=True)
    c.item(sh, shield(NAVY, 220), 960, 640, 1, t0 + 0.2, "pop")
    label(c, sh, W(c, "fail", t0), "FAIL", 600, 300, "red", 50)
    label(c, sh, W(c, "still matter.", t0) - 0.2, "STILL MATTER", 1320, 300, "pill", 50)
