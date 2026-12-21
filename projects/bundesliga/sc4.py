"""Parts 6–8 — academies (Euro 2000, Wirtz, Bellingham, 2014), the investor vote, the protests, Hannover, France's choice, CTA."""
import math
import random

from common import (AUDITOR, BANKER, BVB_FAN, BVB_FAN2, CHILD, CLUB_PRES, DFL_EXEC, DFL_EXEC2, FACE, FR_EXEC, HOST, INVESTOR, MEMBER,
                    MEMBER2, MEMBER3, NAVY, PE_INVESTOR, C, Char, K, L, PH, W, X, Y, badge, bg, cal, char, cheque_eur, crest, de_map, door,
                    europe_map, label, logo, money_pile, p, pie_slices, player, price_tag, shield, terrace, ticket, tv_screen,
                    INK, INK2, CREAM, MUSTARD, MONEY, BRICK, SKY, WOOD, WHITE)
from sc1 import BAY, BVB, ballot_box, clubhouse, office
from sc2 import stands_bg
from sc3 import bar, folder

KIND = dict(hair="bald", hair_color="#B9B4A8", glasses=False, **C.executive("charcoal", tie="#3E8E5A", pin="#3E8E5A"))
YOUTH = dict(hair="short", **C.player("germany", None))


def academy(w=700, h=380):
    return (f'<rect x="{-w / 2}" y="{-h}" width="{w}" height="{h}" fill="{WHITE}" {p.S}/>'
            f'<rect x="{-w / 2}" y="{-h}" width="{w}" height="80" fill="{MONEY}" {p.S}/>' + p._t("ACADEMY", 0, -h + 56, 46, WHITE)
            + "".join(f'<rect x="{-w / 2 + 50 + k * 160}" y="{-h + 120}" width="110" height="90" rx="6" fill="{SKY}" {p.S} stroke-width="4"/>' for k in range(4)))


# ================================================================ 599.5 "But sharing money is only half of the equation."
def half_equation(c, sh, t0, t1):
    bg(sh, "paper")
    c.item(sh, f'<circle r="240" fill="{WHITE}" {p.S}/><line x1="0" y1="-240" x2="0" y2="240" {p.S} stroke-width="6"/>'
           f'<path d="M0 -240 A240 240 0 0 0 0 240 Z" fill="{MONEY}" {p.S}/>', 960, 520, 1, t0 + 0.05, "pop")
    c.item(sh, p.euro_coin(50), 860, 520, 1, t0 + 0.2, "pop")
    c.item(sh, p.question(110), 1080, 520, 1, W(c, "half", t0) + 0.2, "pop")
    label(c, sh, W(c, "only half", t0), "HALF THE EQUATION", 960, 880, "tag", 44)


# 603.0 "Germany also built a system for creating something every football club needs and very few can afford to buy."
def create_talent(c, sh, t0, t1):
    bg(sh, "paper")
    c.item(sh, Y.flag_de(140, 92), 260, 200, 1, t0 + 0.05, "pop")
    c.item(sh, p.blueprint(620, 380), 640, 520, 1, W(c, "built a system", t0) - 0.2, "pop")
    tn = W(c, "every football club needs", t0)
    pl = player(c, sh, "germany", 1360, 1010, 1.2, face=-1, number="10", t0=t0, t1=t1, seed=1)
    pl.enter(tn - 0.2, "up", 0.5, dist=500)
    c.item(sh, p.sparkle_star(40), 1460, 420, 1, tn + 0.2, "pop")
    c.item(sh, price_tag("€€€€", 260, BRICK, WHITE), 1560, 640, 1, W(c, "afford to buy.", t0) - 0.4, "pop", rot=-8)
    label(c, sh, tn + 0.3, "TALENT", 1360, 260, "pill", 50)


# 610.3 "At Euro 2000, Germany finished bottom of its group."
def euro2000(c, sh, t0, t1):
    bg(sh, "paper")
    c.item(sh, badge("euro2000", 120, "EURO 2000"), 1480, 260, 1, t0 + 0.05, "pop")
    rows = [("1", "PORTUGAL"), ("2", "ROMANIA"), ("3", "ENGLAND"), ("4", "GERMANY")]
    for k, (pos, nm) in enumerate(rows):
        row = (f'<rect x="-420" y="-46" width="840" height="92" rx="10" fill="{"#F4D5CF" if k == 3 else WHITE}" {p.S} stroke-width="5"/>'
               + p._t(pos, -360, 16, 40, INK) + p._t(nm, -60, 16, 40, INK))
        c.item(sh, row, 760, 380 + k * 120, 1, t0 + 0.1 + k * 0.08, "left")
    c.item(sh, Y.flag_de(90, 60), 1100, 380 + 3 * 120, 1, W(c, "bottom", t0) - 0.2, "pop")
    label(c, sh, W(c, "bottom", t0), "BOTTOM OF THE GROUP", 1480, 860, "red", 40)
    label(c, sh, t0 + 0.1, "GROUP A", 760, 240, "tag", 40)


# 614.3 "It was a national embarrassment, and it forced a rethink."
def rethink(c, sh, t0, t1):
    bg(sh, "wall")
    for k in range(3):
        ex = char(c, sh, 520 + k * 440, 1010, 1.1, [DFL_EXEC, DFL_EXEC2, AUDITOR][k], face=[1, 0, -1][k], pose="facepalm" if k == 1 else "think", mouth="frown",
                  t0=t0, t1=t1, seed=2 + k)
    c.item(sh, Y.flag_de(160, 106), 960, 250, 1, t0 + 0.05, "pop")
    tr = W(c, "rethink.", t0)
    c.item(sh, p.bulb(), 1220, 300, 0.6, tr - 0.2, "pop", sfx="ding")
    label(c, sh, W(c, "embarrassment", t0), "A NATIONAL EMBARRASSMENT", 960, 130, "red", 40)


# 618.6 "From 2001, Bundesliga clubs had to run a proper youth academy to get their licence, and the rule soon applied to the second division too."
def academy_rule(c, sh, t0, t1):
    bg(sh, "sky", skyline="generic")
    cal(c, sh, t0 + 0.05, "FROM", "2001", 260, 220, 0.75)
    ta = W(c, "youth academy", t0) - 0.4
    c.item(sh, academy(), 860, 960, 1, ta, "up")
    for k in range(4):
        y = char(c, sh, 620 + k * 160, 1010, 0.6, YOUTH, face=0, t0=t0, t1=t1, seed=5 + k)
        y.enter(ta + 0.3 + k * 0.08, "up", 0.4, dist=300)
    c.item(sh, f'<rect x="-240" y="-150" width="480" height="300" rx="18" fill="{CREAM}" {p.S}/>' + p._t("LICENCE", 0, -80, 44, INK)
           + p._t("✓ ACADEMY", 0, 20, 40, MONEY), 1500, 420, 0.8, W(c, "licence,", t0) - 0.2, "pop")
    c.item(sh, badge("bundesliga2", 70, "2. BUNDESLIGA"), 1500, 760, 1, W(c, "second division", t0) - 0.2, "pop")


# 627.8 "Since then, clubs have invested well over €1 billion in them."
def academy_billion(c, sh, t0, t1):
    bg(sh, "sky", skyline="generic")
    c.item(sh, academy(), 760, 960, 1, None)
    tb = W(c, "€1 billion", t0)
    for k in range(3):
        c.item(sh, money_pile(8), 1420, 960 - k * 140, 1.1, tb - 0.6 + k * 0.12, "drop" if k else "up")
    c.handwrite(sh, tb - 0.1, "€1 billion+", 1160, 300, 110, INK, d=0.6)


# 632.4 "That turned player development from an option into an obligation."
def obligation(c, sh, t0, t1):
    bg(sh, "paper")
    c.item(sh, f'<rect x="-260" y="-70" width="520" height="140" rx="16" fill="{WHITE}" {p.S}/>' + p._t("OPTION", 0, 20, 60, INK2), 560, 520, 1, t0 + 0.05, "pop")
    c.strike(sh, W(c, "option", t0) + 0.3, 560, 520, 420)
    c.item(sh, f'<path d="M-90 -24 L60 -24 L60 -56 L120 0 L60 56 L60 24 L-90 24 Z" fill="{INK}" {p.S} stroke-width="4"/>', 960, 520, 1, W(c, "into", t0), "pop")
    c.item(sh, f'<rect x="-300" y="-70" width="600" height="140" rx="16" fill="{MONEY}" {p.S}/>' + p._t("OBLIGATION", 0, 20, 60, WHITE), 1400, 520, 1, W(c, "obligation.", t0) - 0.2, "stamp")


# 637.1 "Local clubs find the talent. Academies coach it. First teams give young players minutes."
def pipeline_steps(c, sh, t0, t1):
    bg(sh, "sky")
    steps = [("Local clubs", "LOCAL CLUB", 380), ("Academies coach", "ACADEMY", 960), ("First teams", "FIRST TEAM", 1540)]
    yo = char(c, sh, 380, 1010, 0.7, dict(hair="curly", **C.player("generic_a", None, crest=None)), face=1, t0=t0, t1=t1, seed=9)
    for k, (w, txt, x) in enumerate(steps):
        tw = W(c, w, t0) - 0.2
        c.item(sh, f'<rect x="-230" y="-70" width="460" height="140" rx="16" fill="{[MUSTARD, MONEY, BAY][k]}" {p.S}/>' + p._t(txt, 0, 16, 44, WHITE), x, 320, 1, tw, "pop")
        if k:
            yo.move(tw, 0.7, x=x, s=0.7 + k * 0.2)
            c.item(sh, f'<path d="M-60 0 L40 0 M10 -30 L40 0 L10 30" fill="none" stroke="{INK}" stroke-width="12" stroke-linecap="round"/>', x - 290, 320, 1, tw - 0.1, "pop")
    c.item(sh, p.clock(60), 1700, 560, 1, W(c, "minutes.", t0) - 0.2, "pop")


# 643.4 "And those players either become stars or get sold, with the money going back into the system."
def stars_or_sold(c, sh, t0, t1):
    bg(sh, "paper")
    pl = player(c, sh, "germany", 960, 1010, 1.2, number="10", t0=t0, t1=t1, seed=10)
    ts = W(c, "become stars", t0)
    c.item(sh, p.sparkle_star(50), 1080, 400, 1, ts, "pop")
    label(c, sh, ts, "STAR", 560, 400, "pill", 50)
    tsold = W(c, "get sold,", t0)
    c.item(sh, price_tag("SOLD", 220, BRICK, WHITE), 1400, 400, 1, tsold - 0.2, "stamp", rot=-8)
    tm = W(c, "money going back", t0)
    i = c.uid("loop")
    sh.add(f'<path id="{i}" d="M1500 700 Q1720 900 1500 1000 Q960 1080 420 1000 Q200 900 420 700" fill="none" stroke="{MONEY}" stroke-width="10" stroke-dasharray="2400" stroke-dashoffset="2400"/>')
    c.draw_on(f"#{i}", tm - 0.2, 0.9, 2400)
    c.item(sh, p.euro_coin(40), 420, 700, 1, tm + 0.7, "pop")


# 649.5 "Florian Wirtz is the perfect example."
def wirtz(c, sh, t0, t1):
    bg(sh, "cork")
    ph = PH("wirtz")
    if ph:
        K.photo(c, sh, t0 + 0.05, ph, "Florian Wirtz", 760, 520, 520, rot=-3, credit="wirtz")
    else:
        pl = player(c, sh, "leverkusen", 760, 1010, 1.4, number="10", t0=t0, t1=t1, seed=11, hair="side", hair_color="#8A6A3A")
        label(c, sh, t0 + 0.1, "FLORIAN WIRTZ", 760, 220, "pill", 50)
    label(c, sh, W(c, "perfect example.", t0) - 0.3, "THE PERFECT EXAMPLE", 1420, 520, "tag", 44)


# 652.3 "A product of German youth football, he became one of the best players in Europe at Bayer Leverkusen, before joining Liverpool in 2025 for a fee worth up to £116 million."
def wirtz_path(c, sh, t0, t1):
    bg(sh, "paper")
    stops = [("youth football", None, "GERMAN YOUTH FOOTBALL", 300), ("Leverkusen,", "leverkusen", "BAYER LEVERKUSEN", 860), ("Liverpool", "liverpool", "LIVERPOOL · 2025", 1500)]
    for k, (w, key, txt, x) in enumerate(stops):
        tw = W(c, w, t0) - 0.3
        icon = badge(key, 120, txt) if key else f'<circle r="80" fill="{WHITE}" {p.S}/>' + Y.flag_de(100, 66)
        c.item(sh, icon, x, 420, 1, tw, "pop")
        label(c, sh, tw + 0.1, txt, x, 600, "plain", 34)
        if k:
            c.item(sh, f'<path d="M-90 0 L70 0 M40 -30 L70 0 L40 30" fill="none" stroke="{INK}" stroke-width="12" stroke-linecap="round"/>', x - 290, 420, 1, tw - 0.15, "pop")
    tb = W(c, "best players", t0)
    c.item(sh, p.sparkle_star(40), 960, 300, 1, tb, "pop")
    tf = W(c, "£116", t0)
    c.handwrite(sh, tf - 0.1, "up to £116 million", 980, 860, 90, INK, d=0.8)


# 665.4 "Jude Bellingham shows the other side of the model. He wasn't developed in Germany."
def bellingham(c, sh, t0, t1):
    bg(sh, "cork")
    ph = PH("bellingham")
    if ph:
        K.photo(c, sh, t0 + 0.05, ph, "Jude Bellingham", 760, 520, 520, rot=3, credit="bellingham")
    else:
        pl = player(c, sh, "dortmund", 760, 1010, 1.4, number="22", t0=t0, t1=t1, seed=12, hair="curly", hair_color="#22282C")
        label(c, sh, t0 + 0.1, "JUDE BELLINGHAM", 760, 220, "pill", 50)
    label(c, sh, W(c, "other side", t0), "THE OTHER SIDE", 1420, 400, "tag", 44)
    tn = W(c, "wasn't developed", t0)
    c.item(sh, Y.flag_de(140, 92), 1420, 640, 1, tn - 0.2, "pop")
    c.item(sh, f'<path d="M-40 -40 L40 40 M40 -40 L-40 40" stroke="{BRICK}" stroke-width="12" stroke-linecap="round"/>', 1420, 640, 1, tn + 0.3, "pop")


# 670.3 "Dortmund signed him from Birmingham at 17, gave him a regular first-team role, and sold him to Real Madrid three years later for an initial €103 million."
def bellingham_path(c, sh, t0, t1):
    bg(sh, "paper")
    stops = [("Birmingham", "birmingham", "BIRMINGHAM · 17", 300), ("Dortmund signed", "dortmund", "DORTMUND", 860), ("Real Madrid", "realmadrid", "REAL MADRID", 1500)]
    for k, (w, key, txt, x) in enumerate(stops):
        tw = W(c, w, t0) - 0.3
        c.item(sh, badge(key, 130, txt), x, 420, 1, tw, "pop")
        label(c, sh, tw + 0.1, txt, x, 600, "plain", 34)
    tr = W(c, "first-team role,", t0) - 0.3
    c.item(sh, p.clock(50), 860, 740, 1, tr, "pop")
    label(c, sh, tr + 0.1, "FIRST-TEAM ROLE", 860, 830, "tag", 32)
    ts = W(c, "sold him", t0)
    c.item(sh, f'<path d="M-90 0 L70 0 M40 -30 L70 0 L40 30" fill="none" stroke="{INK}" stroke-width="12" stroke-linecap="round"/>', 1210, 420, 1, ts, "pop")
    tm = W(c, "€103", t0)
    c.handwrite(sh, tm - 0.1, "€103 million", 1240, 760, 84, INK, d=0.6)
    label(c, sh, W(c, "three years later", t0), "3 YEARS LATER", 1500, 260, "red", 34)


# 682.3 "Germany won the World Cup in 2014, at the height of this era."
def world_cup_2014(c, sh, t0, t1):
    ph = PH("lahm")
    if ph:
        bg(sh, "cork")
        K.photo(c, sh, t0 + 0.05, ph, "Germany, World Cup 2014", 760, 520, 820, rot=-2, credit="lahm", head=(640, 140))   # frame on the team, not the fans above
    else:
        bg(sh, "night")
        c.item(sh, Y.trophy("slim"), 760, 800, 1.6, t0 + 0.1, "up")
        for k in range(5):
            c.item(sh, p.firework(110, [MUSTARD, BRICK, WHITE, SKY, MONEY][k]), 300 + k * 300, 260 + (k % 2) * 100, 1, t0 + 0.3 + k * 0.1, "grow")
    cal(c, sh, t0 + 0.2, "WORLD CUP", "2014", 1560, 380, 0.9, tab=MUSTARD)
    c.item(sh, Y.flag_de(140, 92), 1560, 680, 1, t0 + 0.4, "pop")


# 686.9 "The academies weren't the only reason, but the development system has continued to produce players the rest of Europe wants to buy."
def europe_wants(c, sh, t0, t1):
    pts = europe_map(c, sh, keys=("Germany",))
    gx, gy = pts["leipzig"]
    tp = W(c, "produce players", t0) - 0.3
    for k, key in enumerate(("london", "madrid", "paris", "liverpool")):
        x, y = pts[key]
        i = c.uid("arc")
        L_ = 1600
        sh.add(f'<path id="{i}" d="M{gx} {gy} Q{(gx + x) / 2:.0f} {min(gy, y) - 180:.0f} {x} {y}" fill="none" stroke="{BRICK}" stroke-width="7" stroke-dasharray="{L_}" stroke-dashoffset="{L_}"/>')
        c.draw_on(f"#{i}", tp + k * 0.15, 0.7, L_)
        c.item(sh, p.money_bag("€"), x, y - 40, 0.5, tp + 0.5 + k * 0.15, "pop")
    c.item(sh, f'<circle r="34" fill="{WHITE}" {p.S}/>' + p.football(20), gx, gy, 1, t0 + 0.1, "pop")
    label(c, sh, W(c, "only reason,", t0), "NOT THE ONLY REASON", 960, 120, "card", 40)


# 694.9 "And that's the catch."
def the_catch(c, sh, t0, t1):
    bg(sh, "wall")
    host = char(c, sh, 960, 1010, 1.4, HOST, face=0, t0=t0, t1=t1, seed=13)
    host.pose(t0 + 0.05, "fistup").mouth(t0 + 0.05, "o")
    hook = f'<path d="M0 -300 L0 0 Q0 80 -60 80 Q-120 80 -120 20" fill="none" stroke="{INK2}" stroke-width="14" stroke-linecap="round"/>'
    c.item(sh, hook, 1340, 300, 1, t0 + 0.2, "down", bleed=True)


# 696.7 "Germany has built a system that produces valuable footballers. The uncomfortable question is whether it can afford to keep them."
def afford_keep(c, sh, t0, t1):
    bg(sh, "sky", skyline="generic")
    c.item(sh, academy(600, 340), 520, 960, 1, None)
    for k in range(3):
        pl = player(c, sh, "germany", 520 + k * 120, 1010, 0.8, number=str(8 + k), t0=t0, t1=t1, seed=14 + k)
        pl.walk(W(c, "afford to keep", t0) - 0.4 + k * 0.1, t1 + 0.3, 1500 + k * 120, step=0.22)
    c.item(sh, p.money_bag("€"), 1600, 700, 1.0, W(c, "valuable", t0), "pop")
    label(c, sh, W(c, "uncomfortable", t0), "CAN IT KEEP THEM?", 1300, 220, "red", 44)


# 704.7 "And in 2023, the people running German football came up with a rather controversial answer."
def controversial(c, sh, t0, t1):
    bg(sh, "wall")
    for k in range(3):
        ex = char(c, sh, 560 + k * 400, 1010, 1.1, [DFL_EXEC, DFL_EXEC2, AUDITOR][k], face=[1, 0, -1][k], t0=t0, t1=t1, seed=17 + k)
    c.item(sh, badge("bundesliga", 70, "DFL"), 960, 200, 1, t0 + 0.05, "pop")
    cal(c, sh, W(c, "2023,", t0) - 0.2, "YEAR", "2023", 300, 240, 0.75)
    ta = W(c, "controversial answer.", t0)
    env = f'<rect x="-200" y="-130" width="400" height="260" rx="12" fill="{WHITE}" {p.S}/><path d="M-200 -130 L0 20 L200 -130" fill="none" {p.S}/>'
    c.item(sh, env, 1640, 380, 0.75, ta - 0.6, "drop", rot=-6)
    label(c, sh, ta, "CONTROVERSIAL", 1640, 560, "red", 40)


# ================================================================ 712.0 "In December 2023, the 36 professional clubs voted on whether to bring in a private equity partner."
def pe_vote(c, sh, t0, t1):
    bg(sh, "wall")
    cal(c, sh, t0 + 0.05, "DECEMBER", "2023", 260, 220, 0.75)
    t36 = W(c, "36 professional", t0) - 0.3
    for k in range(36):
        x, y = 560 + (k % 12) * 100, 360 + (k // 12) * 110
        c.item(sh, shield([BAY, BVB, SKY, MONEY, NAVY, MUSTARD][k % 6], 70), x, y, 1, t36 + k * 0.02, "pop")
    c.item(sh, ballot_box(), 960, 960, 1, W(c, "voted", t0) - 0.2, "up")
    tp = W(c, "private equity", t0)
    inv = char(c, sh, 1700, 1010, 1.1, PE_INVESTOR, face=-1, t0=t0, t1=t1, seed=20)
    inv.enter(tp - 0.3, "right", 0.5, dist=600)
    label(c, sh, tp + 0.1, "PRIVATE EQUITY", 1640, 260, "tag", 40)


# 719.5 "The investor would get up to 8% of the league's media income for 20 years."
def eight_percent(c, sh, t0, t1):
    bg(sh, "paper")
    t8 = W(c, "8%", t0) - 0.4
    pie_slices(c, sh, 700, 560, 300, [0.08, 0.92], [BRICK, SKY], t8, 0.2)
    label(c, sh, t8 + 0.3, "UP TO 8%", 1200, 360, "red", 48)
    label(c, sh, W(c, "media income", t0), "OF MEDIA INCOME", 1300, 500, "tag", 40)
    c.handwrite(sh, W(c, "20 years.", t0) - 0.2, "for 20 years", 1060, 760, 96, INK, d=0.6)


# 724.8 "In return, the league would get around €1 billion up front."
def billion_up_front(c, sh, t0, t1):
    bg(sh, "desk")
    sh.surface = "wood"
    cheque_eur(c, sh, t0 + 0.05, "DEUTSCHE FUSSBALL LIGA", "1,000,000,000", 960, 520, memo="Up front · around", header="PRIVATE EQUITY PARTNER",
               write_t=W(c, "€1 billion", t0))
    label(c, sh, W(c, "up front.", t0) - 0.2, "AROUND €1 BILLION UP FRONT", 960, 900, "tag", 40)


# 729.6 "The vote passed with 24 votes, exactly the two-thirds majority required."
def vote_24(c, sh, t0, t1):
    bg(sh, "paper")
    t24 = W(c, "24 votes,", t0) - 0.5
    for k in range(36):
        x, y = 360 + (k % 12) * 110, 330 + (k // 12) * 130
        c.item(sh, shield("#E6DBBE", 80), x, y, 1, None)
        if k < 24:
            c.item(sh, shield(MONEY, 80), x, y, 1, t24 + k * 0.025, "pop")
    c.handwrite(sh, t24 + 0.6, "24 of 36", 420, 820, 100, INK, d=0.5)
    label(c, sh, W(c, "two-thirds", t0), "EXACTLY TWO-THIRDS", 1340, 800, "pill", 44)


# 735.1 "The executives had a real argument. They wanted money to market the Bundesliga abroad, build digital products and close the gap on richer leagues. It wasn't a reckless idea."
def execs_argument(c, sh, t0, t1):
    bg(sh, "wall")
    ex = char(c, sh, 420, 1010, 1.25, DFL_EXEC, face=1, pose="present", t0=t0, t1=t1, seed=21)
    c.item(sh, f'<rect x="-460" y="-280" width="920" height="560" rx="16" fill="{WHITE}" {p.S}/>', 1200, 500, 1, t0 + 0.05, "pop")
    plans = [("abroad,", "MARKET ABROAD"), ("digital products", "DIGITAL PRODUCTS"), ("close the gap", "CLOSE THE GAP")]
    for k, (w, txt) in enumerate(plans):
        tw = W(c, w, t0) - 0.2
        c.item(sh, f'<rect x="-34" y="-34" width="68" height="68" rx="10" fill="{CREAM}" {p.S} stroke-width="4"/>', 860, 340 + k * 150, 1, tw, "pop")
        c.item(sh, p.tick(56), 866, 332 + k * 150, 1, tw + 0.2, "stamp")
        label(c, sh, tw + 0.1, txt, 1240, 340 + k * 150, "plain", 46)
    label(c, sh, W(c, "real argument.", t0) - 0.2, "A REAL ARGUMENT", 1200, 130, "tag", 44)


# 744.5 "It wasn't a reckless idea."
def not_reckless(c, sh, t0, t1):
    bg(sh, "wall")
    host = char(c, sh, 960, 1010, 1.4, HOST, face=0, t0=t0, t1=t1, seed=22)
    host.pose(t0 + 0.05, "present").nod(t0 + 0.3, 2)
    label(c, sh, t0 + 0.2, "NOT RECKLESS", 1360, 380, "card", 48)


# 746.7 "But the fans saw it differently. They worried an investor would start pushing for new kick-off times, or league games played abroad."
def fans_worry(c, sh, t0, t1):
    bg(sh, "wall")
    for k in range(4):
        f = char(c, sh, 260 + k * 180, 1010, 1.0, [BVB_FAN, MEMBER, BVB_FAN2, MEMBER2][k], face=1, mouth="frown", t0=t0, t1=t1, seed=23 + k)
        f.pose(W(c, "differently.", t0) + k * 0.05, "cross")
    for k in range(3):
        c.item(sh, f'<circle r="{14 + k * 5}" fill="{WHITE}" {p.S} stroke-width="4"/>', 900 + k * 70, 560 - k * 60, 1, W(c, "worried", t0) + k * 0.05, "pop")
    c.item(sh, f'<ellipse rx="420" ry="250" fill="{WHITE}" {p.S}/>', 1400, 380, 1, W(c, "worried", t0) + 0.2, "pop")
    tk = W(c, "kick-off times,", t0)
    c.item(sh, p.clock(70), 1260, 330, 1, tk - 0.3, "pop")
    label(c, sh, tk, "NEW KICK-OFF TIMES", 1400, 460, "plain", 34)
    ta = W(c, "played abroad.", t0)
    c.item(sh, p.plane(), 1560, 300, 0.5, ta - 0.4, "pop")
    label(c, sh, ta - 0.1, "GAMES ABROAD", 1440, 540, "plain", 34)


# 755.2 "So they made matches almost impossible to finish. At ground after ground, they threw tennis balls and chocolate coins onto the pitch."
def tennis_balls(c, sh, t0, t1):
    ph = PH("protest")
    sh.add(X.pitch_scene(stands=True))
    sh.surface = "busy"
    r = random.Random(3)
    tb = W(c, "tennis balls", t0) - 0.3
    for k in range(26):
        ball = f'<circle r="18" fill="#D7E04A" {p.S} stroke-width="3"/><path d="M-14 -10 Q0 0 -14 10 M14 -10 Q0 0 14 10" fill="none" stroke="{WHITE}" stroke-width="3"/>'
        x, y = r.uniform(120, 1800), r.uniform(760, 1040)
        i = c.uid("tb")
        sh.add(f'<g id="{i}" transform="translate({x:.0f} -60)">{ball}</g>')
        c.tw(f'tl.set("#{i}",{{attr:{{transform:"translate({x:.0f} -60)"}}}},{sh.t0:.3f});'
             f'tl.to("#{i}",{{attr:{{transform:"translate({x:.0f} {y:.0f})"}},duration:0.7,ease:"bounce.out"}},{tb + k * 0.06:.3f});')
    c.mark(tb)
    tc = W(c, "chocolate coins", t0) - 0.2
    for k in range(10):
        x, y = r.uniform(200, 1700), r.uniform(800, 1040)
        c.item(sh, f'<circle r="22" fill="{MUSTARD}" {p.S} stroke-width="3"/><circle r="12" fill="none" stroke="#B88A2E" stroke-width="3"/>', x, y, 1, tc + k * 0.06, "drop")
    label(c, sh, W(c, "impossible to finish.", t0) - 0.3, "MATCHES STOPPED", 960, 160, "red", 50)


# 764.1 "Some games were held up for half an hour."
def held_up(c, sh, t0, t1):
    sh.add(X.pitch_scene(stands=True))
    sh.surface = "busy"
    ref = char(c, sh, 960, 1010, 1.2, dict(hair="short", **C.casual("#22282C", "#22282C")), face=0, pose="hips", mouth="flat", t0=t0, t1=t1, seed=27)
    c.item(sh, Y.stopwatch(110), 1440, 420, 1, t0 + 0.1, "pop")
    c.handwrite(sh, t0 + 0.4, "30 min", 1320, 640, 90, INK, d=0.4, note=True)


# 766.9 "Then there was Hannover 96."
def hannover(c, sh, t0, t1):
    bg(sh, "cork")
    c.item(sh, badge("hannover", 200, "H96"), 960, 500, 1, t0 + 0.05, "pop")


# 769.1 "The club's members had instructed its managing director, Martin Kind, to vote against the deal."
def kind_instructed(c, sh, t0, t1):
    bg(sh, "wall")
    for k in range(4):
        m = char(c, sh, 220 + k * 160, 1010, 0.9, [MEMBER, MEMBER2, MEMBER3, BVB_FAN][k], face=1, t0=t0, t1=t1, seed=28 + k)
        m.pose(W(c, "instructed", t0) + k * 0.05, "point")
    ph = None   # 2026-12-21: the only Kind photo cuts the top of his head (owner: heads whole); drawn Kind instead
    tk = W(c, "Martin Kind,", t0)
    if ph:
        K.photo(c, sh, tk - 0.3, ph, "Martin Kind", 1300, 480, 460, rot=3, credit="kind")
    else:
        k_ = char(c, sh, 1300, 1010, 1.3, KIND, face=-1, t0=t0, t1=t1, seed=32)
        label(c, sh, tk, "MARTIN KIND", 1300, 260, "tag", 44)
    c.item(sh, f'<rect x="-170" y="-50" width="340" height="100" rx="14" fill="{BRICK}" {p.S}/>' + p._t("VOTE NO", 0, 18, 50, WHITE), 860, 420, 1,
           W(c, "vote against", t0) - 0.2, "pop")
    c.item(sh, badge("hannover", 70, "H96"), 260, 200, 1, t0 + 0.05, "pop")


# 775.3 "He refused to say how he voted."
def refused_say(c, sh, t0, t1):
    bg(sh, "wall")
    k_ = char(c, sh, 760, 1010, 1.35, KIND, face=1, pose="cross", mouth="flat", t0=t0, t1=t1, seed=33)
    c.item(sh, ballot_box(), 1300, 960, 1, None)
    c.item(sh, f'<rect x="-50" y="-70" width="100" height="140" rx="8" fill="{WHITE}" {p.S} stroke-width="4"/>' + p._t("?", 0, 26, 80, INK), 1300, 600, 1, t0 + 0.2, "pop")
    label(c, sh, t0 + 0.3, "NO COMMENT", 760, 260, "card", 44)


# 777.6 "But many suspected he had voted yes, and that his vote had been the one that got the deal over the line."
def over_the_line(c, sh, t0, t1):
    bg(sh, "paper")
    for k in range(24):
        x, y = 360 + (k % 12) * 110, 360 + (k // 12) * 130
        c.item(sh, shield(MONEY, 80), x, y, 1, None)
    c.item(sh, f'<line x1="0" y1="-60" x2="0" y2="60" stroke="{BRICK}" stroke-width="8" stroke-dasharray="14 10"/>', 1690, 420, 1, None)
    tl_ = W(c, "over the line.", t0) - 0.5
    i = c.item(sh, shield(MONEY, 80) + p._t("?", 0, 14, 50, WHITE), 1300, 800, 1, W(c, "voted yes,", t0) - 0.2, "pop")
    c.tween(i, tl_, 0.6, "translate(0 0) scale(1)", "translate(-330 -310) scale(1)", "power2.inOut")
    label(c, sh, W(c, "suspected", t0), "SUSPECTED", 960, 140, "card", 44)
    c.item(sh, badge("hannover", 70, "H96"), 1600, 800, 1, W(c, "his vote", t0), "pop")


# 784.3 "If that was true, the rule designed to protect members had just been ignored in the most important vote in years."
def rule_ignored(c, sh, t0, t1):
    bg(sh, "paper")
    st = f'<rect x="-300" y="-140" width="600" height="280" rx="30" fill="none" stroke="{BRICK}" stroke-width="16"/>' + p._t("50+1", 0, 50, 150, BRICK)
    i = c.item(sh, st, 960, 480, 1, t0 + 0.1, "pop")
    ti = W(c, "ignored", t0)
    c.tw(f'tl.to("#{i}",{{opacity:0.25,duration:0.4}},{ti - 0.1:.3f});')
    c.mark(ti)
    label(c, sh, ti, "IGNORED?", 960, 800, "red", 56)
    label(c, sh, W(c, "If that was true,", t0), "IF TRUE", 300, 200, "card", 40)


# 791.7 "By February 2024, a private equity firm called CVC Capital Partners was the only remaining bidder."
def cvc_only(c, sh, t0, t1):
    bg(sh, "wall")
    cal(c, sh, t0 + 0.05, "FEBRUARY", "2024", 260, 220, 0.75)
    inv = char(c, sh, 960, 1010, 1.3, PE_INVESTOR, face=0, t0=t0, t1=t1, seed=34)
    c.item(sh, badge("cvc", 90, "CVC"), 960, 260, 1, W(c, "CVC", t0) - 0.2, "pop")
    for k in range(2):
        g = char(c, sh, 1400 + k * 220, 1010, 1.0, [INVESTOR, BANKER][k], face=1, t0=t0, t1=t1, seed=35 + k)
        g.walk(t0 + 0.3, t0 + 2.2, 2200 + k * 200, step=0.22)
    label(c, sh, W(c, "only remaining", t0), "THE ONLY BIDDER LEFT", 960, 420, "tag", 40)


# 799.5 "On the 21st of February 2024, the league gave up and walked away from the money."
def walked_away(c, sh, t0, t1):
    bg(sh, "wall")
    cal(c, sh, t0 + 0.05, "21 FEBRUARY", "2024", 300, 240, 0.8)
    c.item(sh, money_pile(9), 1400, 860, 1.2, None)
    ex = char(c, sh, 1100, 1010, 1.2, DFL_EXEC, face=-1, t0=t0, t1=t1, seed=37)
    tw = W(c, "walked away", t0) - 0.3
    ex.walk(tw, tw + 1.6, 300, step=0.22)
    label(c, sh, W(c, "gave up", t0), "DEAL ABANDONED", 960, 140, "red", 48)


# 805.6 "France had made the opposite choice."
def france_opposite(c, sh, t0, t1):
    pts = europe_map(c, sh, keys=("France",), fit=[[-5.0, 41.5], [15.5, 55.0]])
    x, y = pts["paris"]
    c.item(sh, Y.flag_fr(160, 106), x, y - 90, 1, t0 + 0.1, "pop")
    label(c, sh, t0 + 0.3, "THE OPPOSITE CHOICE", 960, 120, "tag", 48)


# 808.0 "In 2022, its league sold 13% of a new commercial company to the same private equity firm, CVC, for €1.5 billion."
def france_cvc(c, sh, t0, t1):
    bg(sh, "paper")
    cal(c, sh, t0 + 0.05, "YEAR", "2022", 260, 220, 0.75)
    c.item(sh, badge("ligue1", 90, "LIGUE 1"), 640, 220, 1, W(c, "its league", t0), "pop")
    t13 = W(c, "13%", t0) - 0.4
    pie_slices(c, sh, 640, 600, 280, [0.13, 0.87], [BRICK, "#22385E"], t13, 0.2)
    label(c, sh, t13 + 0.4, "13% SOLD", 640, 940, "red", 40)
    c.item(sh, badge("cvc", 90, "CVC"), 1360, 300, 1, W(c, "CVC,", t0) - 0.2, "pop")
    c.handwrite(sh, W(c, "€1.5", t0) - 0.1, "€1.5 billion", 1120, 640, 100, INK, d=0.6)
    label(c, sh, W(c, "commercial company", t0), "NEW COMMERCIAL COMPANY", 1360, 820, "tag", 34)


# 819.2 "On the 8th of December 2026, France announced its next domestic television deal. Ligue 1's rights are worth an average of €300 million a season from 2027."
def ligue1_300(c, sh, t0, t1):
    bg(sh, "paper")
    cal(c, sh, t0 + 0.05, "8 DECEMBER", "2026", 300, 240, 0.8)
    c.item(sh, tv_screen(400, 240, ""), 1000, 380, 1, W(c, "television deal.", t0) - 0.4, "pop")
    c.item(sh, badge("ligue1", 80, "LIGUE 1"), 1000, 380, 1, W(c, "television deal.", t0) - 0.2, "pop")
    t3 = W(c, "€300", t0)
    c.handwrite(sh, t3 - 0.1, "~€300 million a season", 640, 800, 88, BRICK, d=0.9)
    label(c, sh, W(c, "from 2027.", t0) - 0.2, "FROM 2027", 1500, 900, "tag", 40)


# 831.9 "Germany's domestic agreement, covering both of its top divisions, is worth more than €1.1 billion a year."
def de_vs_fr(c, sh, t0, t1):
    bg(sh, "paper")
    base = 920
    bar(c, sh, 1180, base, 600, "#22282C", W(c, "€1.1", t0) - 0.5, 300, "GERMANY · €1.1BN+")
    c.item(sh, Y.flag_de(120, 80), 1180, base - 680, 1, W(c, "Germany's", t0), "pop")
    bar(c, sh, 700, base, 600 * 0.3 / 1.1, "#22385E", None, 300, "FRANCE · ~€300M")
    c.item(sh, Y.flag_fr(120, 80), 700, base - 600 * 0.3 / 1.1 - 80, 1, None)
    c.item(sh, f'<line x1="-560" y1="0" x2="560" y2="0" {p.S} stroke-width="6"/>', 940, base, 1, None)
    label(c, sh, t0 + 0.1, "DOMESTIC TV PER YEAR", 940, 140, "tag", 40)


# 839.8 "To be fair, those are very different deals, and private equity didn't cause France's TV crisis. But it shows why keeping control of your future income can matter so much when the market turns against you."
def control_income(c, sh, t0, t1):
    bg(sh, "paper")
    label(c, sh, t0 + 0.05, "VERY DIFFERENT DEALS", 960, 140, "card", 44)
    tc = W(c, "didn't cause", t0)
    c.item(sh, badge("cvc", 70, "CVC"), 620, 420, 1, tc - 0.3, "pop")
    c.item(sh, p._t("≠", 0, 40, 140, BRICK), 820, 430, 1, tc + 0.4, "stamp")
    c.item(sh, tv_screen(260, 150, p._t("CRISIS", 0, 12, 40, BRICK)), 1080, 420, 1, tc + 0.2, "pop")
    tf = W(c, "future income", t0)
    c.item(sh, p.money_bag("€"), 960, 760, 1.2, tf - 0.3, "pop")
    lock = (f'<rect x="-60" y="-20" width="120" height="100" rx="12" fill="{MUSTARD}" {p.S}/>'
            f'<path d="M-36 -20 L-36 -60 A36 36 0 0 1 36 -60 L36 -20" fill="none" {p.S} stroke-width="12"/>')
    c.item(sh, lock, 1120, 700, 0.8, tf, "pop")
    label(c, sh, W(c, "turns against you.", t0) - 0.4, "WHEN THE MARKET TURNS", 1440, 920, "red", 36)


# 853.3 "In most industries, customers can complain about a decision that a company makes. In Germany, football supporters helped stop a billion-euro decision from being made at all."
def supporters_stopped(c, sh, t0, t1):
    bg(sh, "wall")
    cu = char(c, sh, 420, 1010, 1.1, dict(hair="short", **C.casual("#9AA3A8", "#4A5A6A")), face=1, pose="point", mouth="frown", t0=t0, t1=t1, seed=38)
    c.item(sh, f'<ellipse rx="200" ry="80" fill="{WHITE}" {p.S}/>' + p._t("COMPLAINT", 0, 12, 34, INK), 640, 420, 1, W(c, "complain", t0), "pop")
    tg = W(c, "In Germany,", t0)
    for k in range(4):
        f = char(c, sh, 1100 + k * 190, 1010, 1.0, [BVB_FAN, MEMBER, BVB_FAN2, MEMBER3][k], face=-1, pose="celebrate", mouth="grin", t0=t0, t1=t1, seed=39 + k)
        f.enter(tg + k * 0.08, "right", 0.5, dist=800)
    stop = f'<path d="M-60 -145 L60 -145 L145 -60 L145 60 L60 145 L-60 145 L-145 60 L-145 -60 Z" fill="{BRICK}" {p.S}/>' + p._t("STOP", 0, 22, 66, WHITE)
    c.item(sh, stop, 1380, 330, 0.9, W(c, "helped stop", t0), "stamp", sfx="stamp")
    label(c, sh, W(c, "billion-euro", t0), "A €1 BILLION DECISION", 1380, 560, "tag", 36)


# 864.9 "If you want more stories like this one, about the money behind the game, subscribe to Football Telly. It genuinely helps."
def mid_cta(c, sh, t0, t1):
    bg(sh, "wall")
    host = char(c, sh, 560, 1010, 1.4, HOST, face=1, t0=t0, t1=t1, seed=43)
    host.pose(t0 + 0.2, "wave").wave(t0 + 0.5, 3)
    heart = f'<path d="M0 60 C-120 -20 -80 -120 0 -60 C80 -120 120 -20 0 60 Z" fill="{BRICK}" {p.S}/>'
    c.item(sh, heart, 1650, 560, 0.85, W(c, "enjoying", t0) - 0.1, "pop")
    c.item(sh, money_pile(4), 1300, 560, 0.9, W(c, "money", t0) - 0.2, "pop")
    ts = W(c, "subscribe", t0)
    sub = (f'<rect x="-280" y="-80" width="560" height="160" rx="80" fill="{BRICK}" {p.S} stroke-width="8"/>' + p._t("SUBSCRIBE", 0, 30, 70, CREAM))
    si = c.item(sh, sub, 1300, 820, 1, ts - 0.2, "pop")
    c.tween(si, ts + 0.5, 0.16, "translate(0 0) scale(1)", "translate(0 0) scale(0.92)", "power1.inOut", repeat=1, yoyo=True)
    c.sfx_at(ts + 0.5, "click")
    label(c, sh, W(c, "Football Telly.", t0) - 0.2, "FOOTBALL TELLY", 1300, 300, "pill", 54)
