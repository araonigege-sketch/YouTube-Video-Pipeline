"""Parts 9–11 — the problems (Bayern, money from abroad, the exceptions), the Bundeskartellamt, and the ending."""
import math
import random

from common import (AUDITOR, BANKER, BVB_FAN, BVB_FAN2, CHILD, CLUB_PRES, DFL_EXEC, DFL_EXEC2, FACE, FR_EXEC, HOST, INVESTOR, MEMBER,
                    MEMBER2, MEMBER3, NAVY, PE_INVESTOR, C, Char, K, L, PH, W, X, Y, badge, bg, cal, char, cheque_eur, crest, de_map, door,
                    europe_map, label, logo, money_pile, p, pie_slices, player, price_tag, shield, terrace, ticket, tv_screen,
                    INK, INK2, CREAM, MUSTARD, MONEY, BRICK, SKY, WOOD, WHITE)
from sc1 import BAY, BVB, ballot_box, clubhouse, office, wheel
from sc2 import PARENT, stands_bg
from sc3 import bar, licence
from sc4 import KIND

HOPP = dict(hair="bald", hair_color="#B9B4A8", glasses=True, **C.executive("navy", tie="#2F5FA6", pin="#2F5FA6"))


def stamp50(col=BRICK, s=1.0):
    return f'<rect x="-260" y="-120" width="520" height="240" rx="30" fill="{CREAM}" stroke="{col}" stroke-width="14"/>' + p._t("50+1", 0, 46, 130, col)


# ================================================================ 872.9 "Now, all of this makes German football sound like something the rest of Europe should simply copy."
def simply_copy(c, sh, t0, t1):
    bg(sh, "wall")
    c.item(sh, Y.photocopier(), 960, 900, 1.0, t0 + 0.05, "up")
    c.item(sh, Y.flag_de(160, 106), 960, 420, 1, t0 + 0.2, "pop")
    tc = W(c, "simply copy.", t0) - 0.3
    for k in range(3):
        c.item(sh, f'<rect x="-110" y="-80" width="220" height="160" rx="8" fill="{WHITE}" {p.S}/>' + Y.flag_de(140, 92), 1400 + k * 40, 700 - k * 40, 1, tc + k * 0.15, "right")
    label(c, sh, W(c, "rest of Europe", t0), "COPY IT?", 420, 300, "card", 48)


# 878.6 "Except there's a problem. Actually, there are several."
def problems(c, sh, t0, t1):
    bg(sh, "wall")
    tri = f'<path d="M0 -110 L120 100 L-120 100 Z" fill="{MUSTARD}" {p.S}/>' + p._t("!", 0, 80, 110, INK)
    c.item(sh, tri, 960, 520, 1.2, t0 + 0.05, "pop", sfx="ding")
    ts = W(c, "several.", t0) - 0.2
    c.item(sh, tri, 520, 560, 0.9, ts, "pop")
    c.item(sh, tri, 1400, 560, 0.9, ts + 0.12, "pop")
    label(c, sh, ts + 0.3, "SEVERAL PROBLEMS", 960, 880, "red", 48)


# 882.6 "And the biggest one has spent much of the past decade collecting trophies in Munich."
def biggest_munich(c, sh, t0, t1):
    bg(sh, "cork")
    ph = PH("allianzarena")
    if ph:
        K.photo(c, sh, t0 + 0.05, ph, "Allianz Arena, Munich", 700, 520, 700, rot=-2, credit="allianzarena")
    c.item(sh, badge("bayern", 140, "FCB"), 1460, 340, 1, W(c, "biggest", t0), "pop")
    tt = W(c, "trophies", t0) - 0.2
    for k in range(4):
        c.item(sh, Y.trophy("slim"), 1300 + k * 110, 900, 0.45, tt + k * 0.08, "pop")


# 888.1 "Bayern won the Bundesliga every year from 2013 to 2023."
def eleven_years(c, sh, t0, t1):
    bg(sh, "paper")
    c.item(sh, f'<line x1="-820" y1="0" x2="820" y2="0" {p.S} stroke-width="8"/>', 960, 620, 1, None)
    tw = W(c, "every year", t0) - 0.3
    for k in range(11):
        x = 180 + k * 156
        label(c, sh, tw + k * 0.08, str(2013 + k), x, 700, "plain", 30)
        c.item(sh, f'<circle r="56" fill="{WHITE}" {p.S}/>' + logo("bayern", 0, 0, 90), x, 540, 1, tw + k * 0.08, "pop")
    label(c, sh, t0 + 0.1, "BUNDESLIGA CHAMPIONS", 960, 200, "tag", 48)


# 893.6 "Bayer Leverkusen finally broke the run in 2024, without losing a single league game."
def leverkusen_2024(c, sh, t0, t1):
    bg(sh, "paper")
    c.item(sh, f'<line x1="-820" y1="0" x2="820" y2="0" {p.S} stroke-width="8"/>', 960, 620, 1, None)
    for k in range(4):
        x = 180 + k * 156
        label(c, sh, t0, str(2020 + k), x, 700, "plain", 30)
        c.item(sh, f'<circle r="56" fill="{WHITE}" {p.S}/>' + logo("bayern", 0, 0, 90), x, 540, 1, None)
    tb = W(c, "broke the run", t0) - 0.3
    c.item(sh, f'<circle r="90" fill="{WHITE}" {p.S}/>' + logo("leverkusen", 0, 0, 140), 1000, 520, 1, tb, "drop", sfx="thud")
    label(c, sh, tb + 0.2, "2024", 1000, 700, "pill", 40)
    c.item(sh, f'<rect x="-220" y="-60" width="440" height="120" rx="14" fill="{CREAM}" stroke="{MONEY}" stroke-width="10"/>' + p._t("UNBEATEN", 0, 20, 60, MONEY),
           1440, 400, 1, W(c, "without losing", t0), "stamp", rot=-6)


# 900.2 "Bayern simply won the next two, and in the 2025–26 season, they scored a record 122 league goals."
def next_two(c, sh, t0, t1):
    bg(sh, "paper")
    tn = W(c, "next two,", t0) - 0.3
    for k, yr in enumerate(("2025", "2026")):
        c.item(sh, f'<circle r="70" fill="{WHITE}" {p.S}/>' + logo("bayern", 0, 0, 110), 400 + k * 260, 420, 1, tn + k * 0.15, "pop")
        label(c, sh, tn + k * 0.15, yr, 400 + k * 260, 560, "plain", 40)
    tg = W(c, "122", t0)
    c.item(sh, Y.goal(560, 230), 1380, 620, 1, tg - 0.8, "pop")
    for k in range(9):
        c.item(sh, p.football(20), 1180 + (k % 5) * 90, 560 + (k // 5) * 60, 1, tg - 0.5 + k * 0.04, "pop")
    c.handwrite(sh, tg - 0.1, "122 goals", 1160, 940, 100, INK, d=0.5)
    label(c, sh, tg + 0.3, "RECORD", 1640, 300, "red", 44)


# 909.6 "Off the pitch, they made a record €988.2 million in revenue, with a net profit of €22.8 million."
def bayern_money(c, sh, t0, t1):
    bg(sh, "paper")
    c.item(sh, badge("bayern", 100, "FCB"), 300, 200, 1, t0 + 0.05, "pop")
    tr = W(c, "€988.2", t0)
    c.item(sh, money_pile(12), 700, 860, 1.4, tr - 0.6, "up")
    c.handwrite(sh, tr - 0.1, "€988.2 million", 1000, 420, 100, INK, d=0.8)
    label(c, sh, tr + 0.3, "RECORD REVENUE", 1340, 560, "red", 40)
    tp = W(c, "€22.8", t0)
    c.handwrite(sh, tp - 0.1, "net profit €22.8m", 1040, 780, 80, MONEY, d=0.8, sfx=None)


# 920.0 "Bayern didn't need a billionaire takeover to build that business."
def no_billionaire(c, sh, t0, t1):
    bg(sh, "wall")
    b = char(c, sh, 760, 1010, 1.3, PE_INVESTOR, face=1, t0=t0, t1=t1, seed=1)
    c.item(sh, money_pile(5), 1000, 900, 0.8, None)
    c.item(sh, f'<path d="M-70 -70 L70 70 M70 -70 L-70 70" stroke="{BRICK}" stroke-width="14" stroke-linecap="round"/>', 1060, 380, 0.9, W(c, "takeover", t0), "pop")
    c.item(sh, badge("bayern", 120, "FCB"), 1440, 460, 1, t0 + 0.1, "pop")
    label(c, sh, W(c, "billionaire takeover", t0), "NO BILLIONAIRE NEEDED", 960, 140, "tag", 44)


# 924.1 "It comes from decades of winning, Champions League money, global sponsors and a brand nobody else in Germany can match."
def bayern_sources(c, sh, t0, t1):
    bg(sh, "paper")
    items = [("decades of winning,", Y.trophy("slim"), "DECADES OF WINNING", 0.6),
             ("Champions League", logo("ucl", 0, 0, 140) or Y.trophy("big"), "CHAMPIONS LEAGUE", 1.0),
             ("global sponsors", logo("adidas", 0, 0, 110) or money_pile(3), "GLOBAL SPONSORS", 1.0),
             ("a brand", logo("bayern", 0, 0, 150), "THE BRAND", 1.0)]
    for k, (w, svg, txt, s) in enumerate(items):
        tw = W(c, w, t0) - 0.2
        c.item(sh, f'<circle r="140" fill="{WHITE}" {p.S}/>', 300 + k * 440, 480, 1, tw, "pop")
        c.item(sh, svg, 300 + k * 440, 480 + (60 if k == 0 else 0), s, tw + 0.05, "pop")
        label(c, sh, tw + 0.1, txt, 300 + k * 440, 700, "tag", 30)
    label(c, sh, W(c, "nobody else", t0), "NOBODY ELSE CAN MATCH IT", 960, 900, "pill", 44)


# 932.5 "And that's the irony. Bayern's dominance was built inside the German system."
def irony_inside(c, sh, t0, t1):
    pts = de_map(c, sh, None, dx=0)
    x, y = pts["munich"]
    c.item(sh, f'<circle r="70" fill="{WHITE}" {p.S}/>' + logo("bayern", 0, 0, 110), x, y - 90, 1, W(c, "Bayern's dominance", t0) - 0.2, "pop")
    for k in range(3):
        c.item(sh, Y.trophy("slim"), x - 260 + k * 90, y - 40, 0.35, W(c, "built inside", t0) + k * 0.08, "pop")
    label(c, sh, t0 + 0.1, "THE IRONY", 360, 160, "red", 48)


# 938.1 "And by making it harder for a new owner to pour money into a rival, 50+1 may also make it harder for anyone to catch them."
def harder_to_catch(c, sh, t0, t1):
    bg(sh, "paper")
    inv = char(c, sh, 300, 1010, 1.1, PE_INVESTOR, face=1, t0=t0, t1=t1, seed=2)
    bagi = c.item(sh, p.money_bag("€"), 460, 760, 1.0, W(c, "pour money", t0) - 0.3, "pop")
    c.item(sh, stamp50(), 760, 620, 0.6, W(c, "50+1", t0) - 0.3, "pop")
    c.item(sh, f'<rect x="-20" y="-260" width="40" height="260" fill="{INK2}" {p.S}/>', 640, 1000, 1, W(c, "harder for a new", t0), "up")
    c.item(sh, shield(BVB, 110), 900, 860, 1, W(c, "a rival,", t0) - 0.2, "pop")
    c.item(sh, f'<circle r="70" fill="{WHITE}" {p.S}/>' + logo("bayern", 0, 0, 110), 1600, 400, 1, W(c, "catch them.", t0) - 0.6, "pop")
    i = c.uid("ln")
    sh.add(f'<path id="{i}" d="M960 820 Q1300 600 1540 440" fill="none" stroke="{INK}" stroke-width="8" stroke-dasharray="20 14"/>')
    label(c, sh, W(c, "catch them.", t0) - 0.3, "HARDER TO CATCH", 1300, 900, "red", 44)


# 946.9 "That doesn't mean the rule caused Bayern's dominance."
def not_caused(c, sh, t0, t1):
    bg(sh, "paper")
    c.item(sh, stamp50(), 560, 520, 1, t0 + 0.05, "pop")
    c.item(sh, p._t("≠", 0, 50, 200, BRICK), 960, 540, 1, W(c, "caused", t0), "stamp")
    c.item(sh, f'<circle r="140" fill="{WHITE}" {p.S}/>' + logo("bayern", 0, 0, 210), 1360, 520, 1, W(c, "dominance.", t0) - 0.5, "pop")


# 950.1 "But a system that protects clubs from financial disruption can also protect the club already at the top."
def protects_top(c, sh, t0, t1):
    bg(sh, "paper")
    c.item(sh, p.podium_steps(("2", "1", "3")), 960, 980, 1.2, None)
    c.item(sh, f'<circle r="80" fill="{WHITE}" {p.S}/>' + logo("bayern", 0, 0, 120), 960, 470, 1, W(c, "already at the top.", t0) - 0.6, "drop")
    c.item(sh, shield(BVB, 90), 600, 600, 1, t0 + 0.1, "pop")
    c.item(sh, shield(SKY, 90), 1320, 660, 1, t0 + 0.15, "pop")
    dome = f'<path d="M-560 0 A560 420 0 0 1 560 0" fill="#CFE0DC" opacity=".4" stroke="{INK}" stroke-width="8"/>'
    c.item(sh, dome, 960, 760, 1, W(c, "protects clubs", t0), "grow")
    label(c, sh, W(c, "protect the club", t0), "PROTECTS THE TOP TOO", 960, 140, "red", 44)


# ================================================================ 957.7 "The second problem is money from abroad."
def money_abroad(c, sh, t0, t1):
    bg(sh, "paper")
    from common import project
    g = project({"projection": "orthographic", "rotate": [-10, -30], "scale": 380, "translate": [960, 560], "land": True, "sphere": True})
    sh.add(f'<path d="{g["paths"]["__sphere"]}" fill="#CFE0DC" {p.S}/><path d="{g["paths"]["__land"]}" fill="#E4D8B8" stroke="{INK2}" stroke-width="2"/>')
    sh.surface = "busy"
    c.item(sh, p.money_bag("€"), 1500, 300, 1, t0 + 0.3, "pop")
    label(c, sh, t0 + 0.2, "PROBLEM 2: MONEY FROM ABROAD", 960, 960, "red", 44)


# 960.7 "At home, the Bundesliga's TV deal is huge. Overseas, it's a different story."
def home_vs_abroad(c, sh, t0, t1):
    bg(sh, "paper")
    c.item(sh, Y.flag_de(160, 106), 520, 220, 1, t0 + 0.05, "pop")
    c.item(sh, money_pile(12), 520, 860, 1.4, W(c, "huge.", t0) - 0.4, "up")
    label(c, sh, t0 + 0.2, "AT HOME", 520, 380, "tag", 44)
    to = W(c, "Overseas,", t0)
    c.item(sh, f'<circle r="90" fill="#CFE0DC" {p.S}/>' + "".join(f'<path d="M{-60 + k * 30} -40 q 20 40 0 80" fill="none" stroke="{INK2}" stroke-width="4"/>' for k in range(5)), 1400, 260, 1, to - 0.2, "pop")
    c.item(sh, money_pile(2), 1400, 860, 1.0, to + 0.1, "up")
    label(c, sh, to + 0.2, "OVERSEAS", 1400, 420, "red", 44)


# 966.7 "The league's international media income was around €218 million in the 2025–26 season. The Premier League earns close to €2 billion a year..."
def intl_bars(c, sh, t0, t1):
    bg(sh, "paper")
    base, H = 920, 640
    tb = W(c, "€218", t0)
    bar(c, sh, 700, base, H * 0.218 / 2.0, "#22282C", tb - 0.4, 300, "BUNDESLIGA · ~€218M")
    c.item(sh, badge("bundesliga", 60, "BUNDESLIGA"), 700, base - H * 0.218 / 2.0 - 80, 1, tb - 0.2, "pop")
    tp = W(c, "Premier League", t0)
    bar(c, sh, 1240, base, H, "#5B3A8C", tp, 300, "PREMIER LEAGUE · ~€2BN")
    c.item(sh, badge("premierleague", 70, "PREMIER LEAGUE"), 1240, base - H - 70, 1, tp + 0.4, "pop")
    c.item(sh, f'<line x1="-560" y1="0" x2="560" y2="0" {p.S} stroke-width="6"/>', 960, base, 1, None)
    label(c, sh, t0 + 0.1, "INTERNATIONAL MEDIA INCOME / YEAR", 600, 160, "tag", 36)


# 980.0 "England has the global language, decades of overseas marketing and some of the most famous players."
def england_has(c, sh, t0, t1):
    bg(sh, "paper")
    c.item(sh, Y.flag_en(140, 92), 960, 200, 1, t0 + 0.05, "pop")
    items = [("global language", f'<ellipse rx="130" ry="80" fill="{WHITE}" {p.S}/>' + p._t("ENGLISH", 0, 14, 40, INK), "GLOBAL LANGUAGE"),
             ("overseas marketing", f'<circle r="90" fill="#CFE0DC" {p.S}/>' + p._t("ADS", 0, 16, 50, INK), "OVERSEAS MARKETING"),
             ("famous players", p.sparkle_star(70), "FAMOUS PLAYERS")]
    for k, (w, svg, txt) in enumerate(items):
        tw = W(c, w, t0) - 0.2
        c.item(sh, svg, 420 + k * 540, 520, 1, tw, "pop")
        label(c, sh, tw + 0.1, txt, 420 + k * 540, 720, "tag", 36)


# 986.3 "Germany has to balance its traditions against a product built for audiences thousands of miles away."
def balance_traditions(c, sh, t0, t1):
    bg(sh, "paper")
    sc = Y.scale(left_svg=f'<rect x="-130" y="-90" width="260" height="90" rx="12" fill="{BVB}" {p.S}/>' + p._t("TRADITION", 0, -34, 34, INK),
                 right_svg=f'<rect x="-130" y="-90" width="260" height="90" rx="12" fill="#CFE0DC" {p.S}/>' + p._t("GLOBAL TV", 0, -34, 34, INK), tilt=0)
    c.item(sh, sc, 960, 860, 1.2, t0 + 0.05, "pop")
    c.handwrite(sh, W(c, "thousands of miles", t0) - 0.2, "thousands of miles away", 600, 220, 80, INK, d=1.0)


# 993.2 "And that financial gap helps explain why even Germany's most talented players can be so difficult to keep."
def gap_keep(c, sh, t0, t1):
    bg(sh, "sky")
    c.item(sh, f'<path d="M-960 0 L-200 0 L-140 300 L-960 300 Z" fill="#BDB08E" {p.S}/>', 960, 780, 1, None, bleed=True)
    c.item(sh, f'<path d="M960 0 L200 0 L140 300 L960 300 Z" fill="#BDB08E" {p.S}/>', 960, 780, 1, None, bleed=True)
    c.item(sh, Y.flag_de(130, 86), 300, 560, 1, None)
    c.item(sh, Y.flag_en(130, 86), 1620, 560, 1, None)
    label(c, sh, W(c, "financial gap", t0), "THE FINANCIAL GAP", 960, 160, "red", 48)
    pl = player(c, sh, "germany", 500, 790, 1.0, number="10", t0=t0, t1=t1, seed=3)
    tk = W(c, "difficult to keep.", t0) - 0.8
    pl.jump(tk, 260)
    pl.move(tk, 0.7, x=1400)


# 1000.6 "Wirtz's move to Liverpool is a perfect illustration."
def wirtz_move(c, sh, t0, t1):
    bg(sh, "cork")
    ph = PH("wirtz")
    if ph:
        K.photo(c, sh, t0 + 0.05, ph, "Florian Wirtz", 660, 520, 460, rot=-3, credit="wirtz")
    c.item(sh, badge("leverkusen", 110, "B04"), 1200, 520, 1, t0 + 0.1, "pop")
    c.item(sh, f'<path d="M-80 0 L60 0 M30 -30 L60 0 L30 30" fill="none" stroke="{INK}" stroke-width="12" stroke-linecap="round"/>', 1400, 520, 1, t0 + 0.3, "pop")
    c.item(sh, badge("liverpool", 130, "LFC"), 1640, 520, 1, W(c, "Liverpool", t0) - 0.2, "pop")


# 1004.2 "It's also the problem the investor deal was meant to solve. Rejecting the solution didn't make the problem go away."
def problem_stays(c, sh, t0, t1):
    bg(sh, "desk")
    sh.surface = "wood"
    doc = (f'<rect x="-280" y="-340" width="560" height="680" rx="10" fill="{WHITE}" {p.S}/>' + p._t("INVESTOR DEAL", 0, -260, 44, INK)
           + "".join(f'<line x1="-200" y1="{-160 + k * 60}" x2="200" y2="{-160 + k * 60}" stroke="{INK2}" stroke-width="5" opacity=".45"/>' for k in range(6)))
    c.item(sh, doc, 600, 540, 1, t0 + 0.05, "up")
    tr = W(c, "Rejecting", t0)
    c.item(sh, f'<rect x="-230" y="-70" width="460" height="140" rx="14" fill="{CREAM}" stroke="{BRICK}" stroke-width="12"/>' + p._t("REJECTED", 0, 22, 64, BRICK),
           600, 560, 1, tr, "stamp", rot=-10, sfx="stamp")
    c.item(sh, f'<rect x="-260" y="-70" width="520" height="140" rx="16" fill="{MUSTARD}" {p.S}/>' + p._t("THE GAP REMAINS", 0, 18, 46, INK), 1360, 540, 1, W(c, "go away.", t0) - 0.3, "pop")


# 1011.8 "And the third problem is that Germany hasn't always followed its own rule."
def third_problem(c, sh, t0, t1):
    bg(sh, "paper")
    c.item(sh, stamp50(), 960, 500, 1.1, t0 + 0.05, "pop")
    for k, (x, y, r) in enumerate(((620, 300, -8), (1320, 320, 6), (700, 760, 4), (1260, 760, -6))):
        c.item(sh, f'<rect x="-120" y="-60" width="240" height="120" fill="#F7E58A" {p.S} stroke-width="4"/>' + p._t("EXCEPTION", 0, 12, 30, INK), x, y, 1,
               W(c, "its own rule.", t0) - 0.5 + k * 0.1, "pop", rot=r)
    label(c, sh, t0 + 0.2, "PROBLEM 3", 960, 140, "red", 48)


# 1016.6 "Bayer Leverkusen and Wolfsburg were allowed to be controlled by Bayer and Volkswagen, because both companies had backed them for more than 20 years."
def company_clubs(c, sh, t0, t1):
    bg(sh, "paper")
    pairs = [("Leverkusen", "leverkusen", "Bayer and", "bayer", 320), ("Wolfsburg", "wolfsburg", "Volkswagen,", "volkswagen", 700)]
    for k, (w1, c1, w2, c2, y) in enumerate(pairs):
        c.item(sh, badge(c1, 130, c1.upper()), 520, y, 1, W(c, w1, t0) - 0.2, "pop")
        tc = W(c, w2, t0)
        c.item(sh, f'<path d="M0 0 L420 0" stroke="{INK}" stroke-width="8"/><path d="M390 -24 L420 0 L390 24" fill="none" stroke="{INK}" stroke-width="8"/>', 1240, y, 1, tc - 0.2, "pop", rot=180)
        c.item(sh, badge(c2, 130, c2.upper()), 1500, y, 1, tc - 0.1, "pop")
    label(c, sh, W(c, "20 years.", t0) - 0.4, "BACKED FOR 20+ YEARS", 960, 920, "pill", 44)


# 1025.9 "RB Leipzig follows the rule on paper, but critics say its tight voting membership defeats the point."
def leipzig_members(c, sh, t0, t1):
    bg(sh, "sky", skyline="generic")
    c.item(sh, badge("leipzig", 130, "RBL"), 380, 300, 1, t0 + 0.05, "pop")
    c.item(sh, door(260, 480, "#C8202F", "MEMBERS"), 1100, 960, 1, None)
    c.item(sh, p.tick(90), 380, 520, 1, W(c, "on paper,", t0) - 0.2, "stamp")
    label(c, sh, W(c, "on paper,", t0), "ON PAPER", 380, 640, "tag", 40)
    tt = W(c, "tight voting", t0)
    for k in range(3):
        m = char(c, sh, 1400 + k * 130, 1010, 0.8, [CLUB_PRES, DFL_EXEC2, BANKER][k], face=-1, t0=t0, t1=t1, seed=4 + k)
    for k in range(4):
        f = char(c, sh, 520 + k * 120, 1010, 0.8, [MEMBER, MEMBER2, MEMBER3, CHILD][k], face=1, mouth="frown", t0=t0, t1=t1, seed=7 + k)
        f.enter(tt + k * 0.06, "left", 0.5, dist=600)
    label(c, sh, W(c, "critics say", t0), "CRITICS: TOO TIGHT", 1100, 300, "red", 40)


# 1032.9 "Hannover showed what happens when a club's members and the man running its football company stop pulling in the same direction."
def tug_of_war(c, sh, t0, t1):
    bg(sh, "wall")
    c.item(sh, f'<line x1="-560" y1="0" x2="560" y2="0" stroke="{WOOD}" stroke-width="14"/>', 960, 640, 1, t0 + 0.1, "grow")
    for k in range(3):
        m = char(c, sh, 300 + k * 140, 1010, 0.95, [MEMBER, MEMBER2, MEMBER3][k], face=1, pose="hold", t0=t0, t1=t1, seed=11 + k)
    kd = char(c, sh, 1600, 1010, 1.05, KIND, face=-1, pose="hold", t0=t0, t1=t1, seed=14)
    c.item(sh, badge("hannover", 90, "H96"), 960, 220, 1, t0 + 0.05, "pop")
    label(c, sh, W(c, "members", t0), "MEMBERS", 440, 400, "tag", 40)
    label(c, sh, W(c, "the man running", t0), "MARTIN KIND", 1600, 400, "tag", 40)
    label(c, sh, W(c, "same direction.", t0) - 0.3, "PULLING APART", 960, 800, "red", 44)


# 1040.5 "Hoffenheim went the other way, when Dietmar Hopp handed majority voting control back to the members in 2023."
def hopp_hands_back(c, sh, t0, t1):
    bg(sh, "cork")
    ph = PH("hopp")
    th = W(c, "Dietmar Hopp", t0)
    if ph:
        K.photo(c, sh, th - 0.3, ph, "Dietmar Hopp", 520, 480, 420, rot=-3, credit="hopp")
    else:
        hp = char(c, sh, 520, 1010, 1.2, HOPP, face=1, t0=t0, t1=t1, seed=15)
        label(c, sh, th, "DIETMAR HOPP", 520, 260, "tag", 44)
    c.item(sh, badge("hoffenheim", 110, "TSG"), 960, 200, 1, t0 + 0.05, "pop")
    tg = W(c, "handed", t0)
    key = (f'<circle cx="-60" cy="0" r="40" fill="none" stroke="{MUSTARD}" stroke-width="16"/><rect x="-20" y="-10" width="140" height="20" fill="{MUSTARD}"/>'
           f'<rect x="90" y="10" width="16" height="30" fill="{MUSTARD}"/>')
    k_ = c.item(sh, key, 820, 560, 1, tg - 0.2, "pop")
    c.tween(k_, tg + 0.1, 0.8, "translate(0 0) scale(1)", "translate(560 0) scale(1)", "power2.inOut")
    for k in range(3):
        m = char(c, sh, 1360 + k * 150, 1010, 0.85, [MEMBER, MEMBER2, MEMBER3][k], face=-1, pose="celebrate", mouth="grin", t0=t0, t1=t1, seed=16 + k)
    cal(c, sh, W(c, "2023.", t0) - 0.3, "YEAR", "2023", 1680, 260, 0.7)


# ================================================================ 1048.7 "On the 12th of August 2026, Germany's competition authority, the Bundeskartellamt, finished an eight-year review of 50+1."
def kartellamt(c, sh, t0, t1):
    bg(sh, "cork")
    cal(c, sh, t0 + 0.05, "12 AUGUST", "2026", 280, 240, 0.8)
    ph = PH("kartellamt_bldg")
    tk = W(c, "Bundeskartellamt,", t0) - 0.3
    if ph:
        K.photo(c, sh, tk, ph, "Bundeskartellamt, Bonn", 900, 460, 640, rot=2, credit="kartellamt_bldg")
    else:
        c.item(sh, office(520, 420, "BUNDESKARTELLAMT"), 900, 800, 1, tk, "up")
    label(c, sh, W(c, "competition authority", t0), "COMPETITION AUTHORITY", 900, 900, "tag", 40)
    tr = W(c, "eight-year review", t0)
    c.item(sh, stamp50(), 1560, 640, 0.6, tr - 0.2, "pop")
    c.item(sh, p.magnifier(90), 1640, 700, 1, tr, "pop")
    label(c, sh, tr + 0.2, "8-YEAR REVIEW", 1560, 420, "red", 40)


# 1058.3 "It accepted that the rule itself is permissible under competition law."
def permissible(c, sh, t0, t1):
    bg(sh, "paper")
    c.item(sh, stamp50(MONEY), 760, 500, 1, t0 + 0.05, "pop")
    c.item(sh, p.tick(150), 1200, 480, 1, W(c, "permissible", t0) - 0.2, "stamp", sfx="ding")
    label(c, sh, W(c, "competition law.", t0) - 0.3, "PERMISSIBLE UNDER COMPETITION LAW", 960, 860, "tag", 40)


# 1063.2 "But it has to be applied consistently, and that means dealing with the exceptions, with genuine access to club membership and with how the league itself makes decisions."
def apply_consistently(c, sh, t0, t1):
    bg(sh, "paper")
    label(c, sh, W(c, "consistently,", t0) - 0.3, "APPLIED CONSISTENTLY", 960, 140, "pill", 48)
    items = [("the exceptions,", "THE EXCEPTIONS"), ("genuine access", "OPEN MEMBERSHIP"), ("makes decisions.", "HOW THE LEAGUE DECIDES")]
    for k, (w, txt) in enumerate(items):
        tw = W(c, w, t0) - 0.3
        c.item(sh, f'<rect x="-34" y="-34" width="68" height="68" rx="10" fill="{WHITE}" {p.S}/>', 420, 360 + k * 190, 1, tw, "pop")
        label(c, sh, tw + 0.1, txt, 980, 360 + k * 190, "plain", 52)


# 1074.5 "On the 3rd of December 2026, the clubs voted to keep the rule, with 30 in favour, two against and three abstentions."
def keep_vote(c, sh, t0, t1):
    bg(sh, "paper")
    cal(c, sh, t0 + 0.05, "3 DECEMBER", "2026", 280, 240, 0.8)
    rows = [("30 in favour", "IN FAVOUR", 30, MONEY), ("two against", "AGAINST", 2, BRICK), ("three abstentions.", "ABSTAINED", 3, "#9AA3A8")]
    for k, (w, txt, n, col) in enumerate(rows):
        tw = W(c, w, t0) - 0.3
        y = 420 + k * 200
        for j in range(n):
            c.item(sh, shield(col, 50), 480 + (j % 15) * 62, y - 30 + (j // 15) * 66, 1, tw + j * 0.015, "pop")
        label(c, sh, tw, f"{n} {txt}", 1640, y, "plain", 40)
    label(c, sh, W(c, "keep the rule,", t0) - 0.2, "50+1 STAYS", 960, 160, "pill", 48)


# 1083.2 "The league plans to present its final proposals in May 2027."
def may_2027(c, sh, t0, t1):
    bg(sh, "desk")
    sh.surface = "wood"
    c.item(sh, p.calendar("MAY", "2027", 320, 300, MONEY), 560, 520, 1, t0 + 0.05, "drop")
    c.item(sh, f'<rect x="-300" y="-200" width="600" height="400" rx="12" fill="{WHITE}" {p.S}/>' + p._t("FINAL PROPOSALS", 0, -120, 40, INK)
           + "".join(f'<line x1="-220" y1="{-40 + k * 60}" x2="220" y2="{-40 + k * 60}" stroke="{INK2}" stroke-width="5" opacity=".45"/>' for k in range(4)),
           1280, 540, 1, W(c, "final proposals", t0) - 0.3, "up")


# 1088.3 "So the system that defines German football is still being rebuilt in real time."
def rebuilt(c, sh, t0, t1):
    bg(sh, "sky", skyline="generic")
    c.item(sh, X.crane(620), 1300, 940, 0.8, t0 + 0.05, "up")
    c.item(sh, stamp50(), 700, 700, 0.9, t0 + 0.2, "pop")
    scaff = "".join(f'<line x1="{x}" y1="0" x2="{x}" y2="-360" {p.S} stroke-width="5"/>' for x in range(-300, 320, 100)) + \
            "".join(f'<line x1="-320" y1="{-y}" x2="320" y2="{-y}" {p.S} stroke-width="5"/>' for y in (100, 220, 340))
    c.item(sh, scaff, 700, 920, 1, W(c, "rebuilt", t0) - 0.3, "up")
    label(c, sh, W(c, "real time.", t0) - 0.3, "BEING REBUILT", 700, 200, "tag", 48)


# 1093.9 "Germany hasn't discovered a football system without weaknesses. It has discovered a different set of priorities."
def priorities(c, sh, t0, t1):
    bg(sh, "paper")
    c.item(sh, Y.flag_de(160, 106), 960, 200, 1, t0 + 0.05, "pop")
    tw = W(c, "weaknesses.", t0) - 0.3
    c.item(sh, f'<rect x="-280" y="-60" width="560" height="120" rx="14" fill="{WHITE}" {p.S}/>' + p._t("NO WEAKNESSES", 0, 18, 46, INK2), 960, 400, 1, tw, "pop")
    c.strike(sh, tw + 0.4, 960, 400, 520)
    tp = W(c, "priorities.", t0) - 0.3
    for k, txt in enumerate(("FANS", "STABILITY", "SHARING")):
        c.item(sh, f'<rect x="-190" y="-56" width="380" height="112" rx="14" fill="{[BAY, MONEY, "#2F5D9E"][k]}" {p.S}/>' + p._t(txt, 0, 16, 44, WHITE),
               500 + k * 460, 720, 1, tp + k * 0.12, "pop")


# 1101.3 "And every priority, no matter how admirable, comes with a price."
def comes_with_price(c, sh, t0, t1):
    bg(sh, "paper")
    for k, txt in enumerate(("FANS", "STABILITY", "SHARING")):
        c.item(sh, f'<rect x="-190" y="-56" width="380" height="112" rx="14" fill="{[BAY, MONEY, "#2F5D9E"][k]}" {p.S}/>' + p._t(txt, 0, 16, 44, WHITE), 500 + k * 460, 520, 1, None)
        c.item(sh, price_tag("COST", 200, MUSTARD), 560 + k * 460, 700, 0.8, W(c, "price.", t0) - 0.5 + k * 0.12, "pop", rot=-8)
    label(c, sh, W(c, "admirable,", t0), "ADMIRABLE", 960, 240, "card", 44)


# 1105.9 "The Bundesliga hasn't eliminated inequality."
def inequality(c, sh, t0, t1):
    bg(sh, "paper")
    base = 900
    hs = [560, 230, 210, 190, 160, 150, 140, 120]
    for k, h in enumerate(hs):
        bar(c, sh, 420 + k * 150, base, h, BAY if k == 0 else "#CFC3A4", t0 + 0.05 + k * 0.05, 110)
    c.item(sh, f'<circle r="54" fill="{WHITE}" {p.S}/>' + logo("bayern", 0, 0, 86), 420, base - 620, 1, t0 + 0.4, "pop")
    c.item(sh, f'<line x1="-620" y1="0" x2="620" y2="0" {p.S} stroke-width="6"/>', 960, base, 1, None)
    label(c, sh, t0 + 0.4, "INEQUALITY REMAINS", 1260, 300, "red", 44)


# 1109.0 "It hasn't stopped footballers from leaving for richer leagues."
def still_leaving(c, sh, t0, t1):
    bg(sh, "sky")
    c.item(sh, Y.flag_de(130, 86), 260, 300, 1, None)
    c.item(sh, Y.flag_en(130, 86), 1660, 300, 1, None)
    for k in range(3):
        pl = player(c, sh, ["germany", "leverkusen", "dortmund"][k], 300 + k * 140, 1010, 0.95, face=1, number=str(7 + k), t0=t0, t1=t1, seed=20 + k)
        pl.walk(t0 + 0.2 + k * 0.1, t1 + 0.2, 1600 + k * 120, step=0.22)
    c.item(sh, p.money_bag("€"), 1660, 600, 1.0, t0 + 0.3, "pop")


# 1112.5 "And it certainly hasn't figured out how to stop Bayern Munich from winning."
def bayern_winning(c, sh, t0, t1):
    bg(sh, "wall")
    c.item(sh, f'<rect x="-800" y="0" width="1600" height="40" fill="{WOOD}" {p.S}/>', 960, 720, 1, None)
    for k in range(8):
        c.item(sh, Y.trophy("slim"), 300 + k * 190, 720, 0.55, t0 + 0.05 + k * 0.06, "pop")
    c.item(sh, f'<circle r="80" fill="{WHITE}" {p.S}/>' + logo("bayern", 0, 0, 130), 960, 220, 1, t0 + 0.4, "pop")
    label(c, sh, W(c, "winning.", t0) - 0.3, "STILL WINNING", 960, 900, "red", 48)


# 1116.7 "But it has managed to protect something that gets harder to protect as football gets more valuable."
def protect_something(c, sh, t0, t1):
    stands_bg(sh, (BVB, "#22282C", BAY, WHITE), 31)
    dome = f'<path d="M-700 0 A700 520 0 0 1 700 0" fill="#FBF5E6" opacity=".6" stroke="{INK}" stroke-width="12"/>'
    c.item(sh, dome, 960, 1080, 1, W(c, "protect something", t0) - 0.2, "grow", bleed=True)
    tv = W(c, "more valuable.", t0)
    for k in range(4):
        c.item(sh, money_pile(3), 300 + k * 440, 200, 0.8, tv - 0.6 + k * 0.1, "drop")


# 1123.0 "The idea that a club belongs to more than just the people who can afford to buy it."
def belongs(c, sh, t0, t1):
    bg(sh, "sky", skyline="generic")
    c.item(sh, clubhouse(560, 400, "OUR CLUB"), 960, 960, 1, None)
    tb = W(c, "belongs", t0)
    for k in range(6):
        x = 260 + k * 280 if k < 3 else 1100 + (k - 3) * 260
        m = char(c, sh, x if k < 3 else x + 200, 1010, 0.85, [MEMBER, BVB_FAN, CHILD, MEMBER2, BVB_FAN2, MEMBER3][k], face=1 if k < 3 else -1,
                 pose="celebrate", mouth="grin", t0=t0, t1=t1, seed=24 + k)
        m.enter(tb - 0.2 + k * 0.06, "up", 0.4, dist=400)
    tf = W(c, "afford to buy it.", t0) - 0.4
    c.item(sh, Y.signboard("FOR SALE", 300, BRICK, WHITE, 48), 960, 300, 1, tf, "pop", rot=-5)
    c.strike(sh, tf + 0.4, 960, 300, 300)


# 1128.6 "Germany's football system isn't built around rejecting money. It's built around deciding what money should and shouldn't be allowed to control."
def money_on_leash(c, sh, t0, t1):
    bg(sh, "wall")
    c.item(sh, p.money_bag("€"), 560, 640, 1.5, t0 + 0.05, "pop")
    c.item(sh, p.tick(110), 760, 420, 1, W(c, "rejecting money.", t0) - 0.2, "stamp")
    td = W(c, "deciding", t0)
    m = char(c, sh, 1400, 1010, 1.25, MEMBER, face=-1, pose="hold", t0=t0, t1=t1, seed=30)
    c.item(sh, wheel(80), 1400, 520, 1, td, "pop")
    i = c.uid("leash")
    sh.add(f'<path id="{i}" d="M640 600 Q1000 460 1330 620" fill="none" stroke="{BRICK}" stroke-width="8" stroke-dasharray="900" stroke-dashoffset="900"/>')
    c.draw_on(f"#{i}", W(c, "allowed to control.", t0) - 0.5, 0.6, 900)
    label(c, sh, W(c, "should and shouldn't", t0), "WHAT MONEY MAY CONTROL", 960, 160, "tag", 44)


# 1137.6 "And perhaps the most impressive thing about the Bundesliga isn't that it generates billions of euros."
def billions_not(c, sh, t0, t1):
    bg(sh, "paper")
    c.item(sh, badge("bundesliga", 110, "BUNDESLIGA"), 960, 200, 1, t0 + 0.05, "pop")
    tb = W(c, "billions of euros.", t0) - 0.6
    for k in range(4):
        c.item(sh, money_pile(8), 600 + k * 240, 860 - (k % 2) * 60, 1.1, tb + k * 0.1, "drop")
    label(c, sh, W(c, "most impressive", t0), "THE MOST IMPRESSIVE THING?", 960, 420, "card", 44)


# 1143.5 "It's that a supporter can still experience part of that billion-euro industry for around €12."
def twelve_euros(c, sh, t0, t1):
    stands_bg(sh, (BVB, "#22282C"), 35)
    par = char(c, sh, 760, 1010, 1.25, PARENT, face=1, pose="celebrate", mouth="grin", t0=t0, t1=t1, seed=31)
    kid = char(c, sh, 960, 1010, 0.85, CHILD, face=1, pose="celebrate", mouth="grin", t0=t0, t1=t1, seed=32)
    t12 = W(c, "€12.", t0)
    c.item(sh, ticket("STANDING", "", 520, 240, MUSTARD), 1420, 520, 1, t12 - 0.8, "drop", rot=-4)
    c.handwrite(sh, t12 - 0.4, "€12", 1310, 600, 120, INK, d=0.4, box=(1190, 440, 1580, 650), surface="#E3B14B")


# 1150.4 "In modern football, that might be one of Germany's greatest achievements."
def greatest(c, sh, t0, t1):
    ph = PH("yellowwall")
    if ph:
        bg(sh, "cork")
        K.photo(c, sh, t0 + 0.05, ph, "The Yellow Wall, Dortmund", 960, 480, 640, rot=-1, credit="yellowwall")
    else:
        stands_bg(sh, (BVB, "#22282C"), 37)
    label(c, sh, W(c, "greatest achievements.", t0) - 0.4, "GERMANY'S GREATEST ACHIEVEMENT?", 960, 960, "pill", 44)
