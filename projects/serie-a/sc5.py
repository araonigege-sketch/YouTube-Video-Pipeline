"""Part 5: TV money at home and abroad; the Avenue Capital offer; Lissone; targeted audiences; Supercoppa; Perth."""
from common import (HOST, INVESTOR, PRESIDENT, C, Char, K, L, PH, W, X, Y, bg, char, label, logo, p, project,
                    INK, INK2, CREAM, MUSTARD, MONEY, BRICK, SKY, WOOD, WHITE)

AVENUE = dict(C.investor(), sunglasses=False, glasses=True, hair="side")


def _living(c, sh, t0, t1, tv_logo=None, look=None, x=0, seed=0, react=None, bubble=None):
    back, front, deco = X.living_room("", "#D9CBAA", (X.logo(tv_logo, 0, 0, 60) if tv_logo else p.pitch_mini(150, 90)))
    v = Char(c, 170, 440, 0.7, face=1, pose="relaxed", mouth="smile", **(look or C.casual()))
    g = c.uid("lv")
    sh.add(f'<g transform="translate({x} 160) scale(1.5)"><g id="{g}">{back}{v.svg()}{front}'
           f'<rect x="0" y="0" width="600" height="420" rx="4" fill="none" stroke="{INK}" stroke-width="10"/></g></g>')
    v.alive(t0, t1, seed)
    if react:
        v.pose(react, "celebrate").mouth(react, "grin")
    return v


# 379.5 "Serie A's domestic TV deal with Da-Zone and Sky"
def domestic_tv(c, sh, t0, t1):
    bg(sh, "wall")
    _living(c, sh, t0, t1, L("seriea"), C.fan("roma", hair="short"), x=60, seed=1, react=W(c, "Sky", t0))
    c.item(sh, logo("dazn", 0, 0, 120), 1560, 360, 1, W(c, "Da-Zone", t0), "pop")
    c.item(sh, logo("sky", 0, 0, 110), 1560, 620, 1, W(c, "Sky", t0), "pop")
    label(c, sh, t0 + 0.1, "SERIE A IN ITALY", 1560, 140, "tag", 44)


# 384.1 "is worth around €900 million a year until 2029."
def domestic_value(c, sh, t0, t1):
    bg(sh, "desk")
    contract = (f'<rect x="-300" y="-380" width="600" height="760" rx="12" fill="{WHITE}" {p.S}/>' + p._t("DOMESTIC TV RIGHTS", 0, -300, 40, INK)
                + "".join(f'<rect x="-240" y="{y}" width="{480 - (y % 3) * 40}" height="14" rx="7" fill="{INK2}" opacity=".3"/>' for y in range(-230, 60, 44)))
    c.item(sh, contract, 760, 560, 1, None)
    c.item(sh, logo("dazn", 0, 0, 70), 640, 840, 1, None)
    c.item(sh, logo("sky", 0, 0, 64), 880, 840, 1, None)
    c.handwrite(sh, W(c, "€900", t0) - 0.1, "€900m a year", 560, 680, 76, INK, d=0.8, surface="cream")
    c.handwrite(sh, W(c, "2029.", t0) - 0.3, "until 2029", 1200, 400, 90, BRICK, d=0.6)


# 388.5 "That's stable, but there's not much room to grow."
def no_room(c, sh, t0, t1):
    bg(sh, "wall")
    sh.add(f'<rect x="560" y="140" width="800" height="40" fill="{INK2}"/>')
    pot = f'<path d="M-140 0 L-110 -180 L110 -180 L140 0 Z" fill="{WOOD}" {p.S}/>'
    c.item(sh, pot, 960, 1000, 1, None)
    tree = (f'<line x1="0" y1="0" x2="0" y2="-560" stroke="{WOOD}" stroke-width="26" stroke-linecap="round"/>'
            + "".join(f'<g transform="translate({x} {y})">{p.euro_coin(34)}</g>' for x, y in ((-120, -420), (110, -470), (-60, -600), (70, -620), (0, -660))))
    t_ = c.item(sh, tree, 960, 820, 1, None)
    c.tween(t_, t0 + 0.1, 1.6, "translate(0 0) scale(0.7)", "translate(0 0) scale(0.98)", "power2.out")
    label(c, sh, W(c, "stable,", t0), "STABLE", 560, 600, "tag", 44)
    label(c, sh, W(c, "grow.", t0) - 0.2, "NO ROOM TO GROW", 1380, 600, "red", 44)


# 391.6 "The real opportunity is abroad, where Serie A has fallen furthest behind."
def abroad(c, sh, t0, t1):
    g = project({"projection": "naturalEarth", "fit": {"points": [[-160, 70], [170, -50]], "pad": 30}, "land": True, "countries": ["Italy"],
                 "points": {"it": [12.5, 42.5]},
                 "arcs": {k: [[12.5, 42.5], v] for k, v in {"us": [-95, 38], "br": [-50, -12], "jp": [138, 36], "ng": [8, 9], "au": [134, -25], "in": [78, 22]}.items()}})
    sh.add(f'<path d="{g["paths"]["__land"]}" fill="#E4D8B8" stroke="{INK2}" stroke-width="2.5"/><path d="{g["paths"]["Italy"]}" fill="{MONEY}" {p.S} stroke-width="3"/>')
    ta = W(c, "abroad,", t0) - 0.3
    for k, key in enumerate(("us", "br", "jp", "ng", "au", "in")):
        L_ = 4000
        i = c.uid("ab")
        sh.add(f'<path id="{i}" d="{g["lines"][key]}" fill="none" stroke="{MUSTARD}" stroke-width="7" stroke-dasharray="{L_}" stroke-dashoffset="{L_}" stroke-linecap="round"/>')
        c.draw_on(f"#{i}", ta + k * 0.1, 1.0, L_)
    label(c, sh, ta, "THE REAL OPPORTUNITY: ABROAD", 960, 110, "card", 46)
    c.handwrite(sh, W(c, "furthest", t0), "furthest behind", 1200, 980, 74, BRICK, d=0.7, sfx=None)


# 396.9 "Its international rights bring in around €250 million a year,"
def intl_250(c, sh, t0, t1):
    bg(sh, "paper")
    K.bars(c, sh, t0, [("SERIE A", 0.25, "#2F6DB5", L("seriea"), W(c, "€250", t0) - 0.3, "€250m")], x0=820, bw=280, hmax=600, vmax=2.0)
    label(c, sh, t0 + 0.05, "INTERNATIONAL RIGHTS · PER YEAR", 960, 110, "tag", 42)


# 401.3 "a fraction of what the Premier League and La Liga earn overseas."
def intl_fraction(c, sh, t0, t1):
    bg(sh, "paper")
    items = [("SERIE A", 0.25, "#2F6DB5", L("seriea"), t0 - 5, "€250m"),
             ("PREMIER LEAGUE", 2.0, "#3D195B", L("premierleague"), W(c, "Premier", t0) - 0.2, "many times more"),
             ("LALIGA", 1.2, "#E4572E", L("laliga"), W(c, "Liga", t0) - 0.1, "much more")]
    K.bars(c, sh, t0, items, x0=430, bw=260, gap=200, hmax=600, vmax=2.0, write=False)
    c.handwrite(sh, W(c, "fraction", t0), "a fraction", 560, 600, 80, BRICK, d=0.6)
    label(c, sh, t0 + 0.05, "INTERNATIONAL RIGHTS · PER YEAR", 960, 110, "tag", 42)


# 405.9 "In 2026, Serie A began looking for an investor"
def wanted(c, sh, t0, t1):
    bg(sh, "wall")
    poster = (f'<rect x="-260" y="-340" width="520" height="680" rx="8" fill="#F3E7C8" {p.S}/>' + p._t("WANTED", 0, -230, 96, BRICK)
              + X.logo(L("seriea"), 0, -30, 200) + p._t("AN INVESTOR", 0, 190, 58, INK) + p._t("2026", 0, 270, 44, INK2))
    c.item(sh, poster, 760, 520, 1, t0 + 0.05, "pop")
    pres = char(c, sh, 1360, 1000, 1.35, PRESIDENT, face=-1, pose="pointL", mouth="grin", t0=t0, t1=t1, seed=2)


# 410.1 "to take a minority stake in a new company"
def minority_stake(c, sh, t0, t1):
    bg(sh, "sky", skyline="milan")
    c.item(sh, p.tower(10, 300, 58, hl_id="tf2", logo_svg=X.logo(L("seriea"), 0, -330, 90)), 900, 910, 1, None)
    tm = W(c, "minority", t0)
    c.show("tf2", tm, 0.2)
    c.handwrite(sh, tm + 0.1, "a minority stake", 1130, 360, 80, BRICK, d=0.7)
    label(c, sh, W(c, "new company", t0), "A NEW COMPANY", 900, 140, "tag", 46)


# 413.5 "holding its international broadcasting, sponsorship and betting rights."
def three_rights(c, sh, t0, t1):
    bg(sh, "paper")
    icons = [(p.tv(220, 140, SKY, p.pitch_mini(170, 100)), "BROADCASTING", "broadcasting,"),
             (f'<circle r="90" fill="{MUSTARD}" {p.S}/>' + p._t("BRAND", 0, 14, 40, INK), "SPONSORSHIP", "sponsorship"),
             (f'<rect x="-90" y="-110" width="180" height="220" rx="10" fill="{WHITE}" {p.S}/>' + p._t("2.10", 0, -30, 44, INK) + p._t("1.85", 0, 40, 44, INK), "BETTING", "betting")]
    for k, (svg, nm, word) in enumerate(icons):
        x = 460 + k * 500
        tw = W(c, word, t0)
        c.item(sh, svg, x, 520, 1, tw - 0.15, "pop")
        label(c, sh, tw, nm, x, 760, "tag", 40)
    label(c, sh, t0 + 0.05, "INTERNATIONAL RIGHTS", 960, 130, "card", 48)


# 417.2 "In October, Reuters reported that the frontrunner,"
def reuters_oct(c, sh, t0, t1):
    bg(sh, "desk")
    lg = L("reuters")
    K.news(c, sh, t0 + 0.1, "REUTERS", "Avenue Capital is frontrunner for a stake in Serie A's international rights company",
           960, 520, 1150, date="October 2026", logo=c.asset(lg) if lg else None)


# 421.5 "Avenue Capital, was offering €320 million for 10%."
def avenue_offer(c, sh, t0, t1):
    bg(sh, "wall")
    inv = char(c, sh, 520, 1000, 1.4, AVENUE, face=1, pose="rest", mouth="grin", t0=t0, t1=t1, seed=3)
    c.item(sh, Y.signboard("AVENUE CAPITAL", size=36), 520, 330, 1, t0 + 0.05, "pop")
    to = W(c, "offering", t0)
    inv.pose(to, "present")
    cheque = X.cheque(header="AVENUE CAPITAL", memo="for ~10% of the international rights company")
    c.item(sh, cheque, 1260, 540, 0.62, to, "right")
    c.handwrite(sh, W(c, "€320", t0), "320,000,000", 1360, 482, 42, INK, d=0.7, sfx=None)
    c.handwrite(sh, W(c, "10%.", t0) - 0.1, "for 10%", 1300, 840, 90, BRICK, d=0.5, sfx=None)


# 425.9 "That would value the whole company at €3.2 billion."
def valuation_math(c, sh, t0, t1):
    bg(sh, "paper")
    c.handwrite(sh, t0 + 0.15, "€320m for 10%", 520, 360, 110, INK, d=0.7)
    c.handwrite(sh, t0 + 1.2, "× 10", 760, 520, 110, INK2, d=0.4, sfx=None, pencil=False)   # one pencil at a time
    c.item(sh, f'<line x1="-320" y1="0" x2="320" y2="0" {p.S} stroke-width="8"/>', 820, 580, 1, t0 + 1.7, "fade")
    c.handwrite(sh, max(W(c, "€3.2", t0) - 0.2, t0 + 0.15 + 0.7 + 1.05), "= €3.2 billion", 520, 720, 120, BRICK, d=0.8)
    c.item(sh, p.tower(10, 260, 50, logo_svg=X.logo(L("seriea"), 0, -280, 80)), 1560, 960, 1, W(c, "whole", t0), "up")


# 430.5 "For a business with revenue of around €250 million."
def value_vs_revenue(c, sh, t0, t1):
    bg(sh, "paper")
    items = [("VALUATION", 3.2, "#2E4766", None, t0 - 5, "€3.2bn"), ("REVENUE", 0.25, MONEY, None, W(c, "revenue", t0) - 0.1, "€250m")]
    K.bars(c, sh, t0, items, x0=600, bw=300, gap=260, hmax=620, vmax=3.2)
    h = char(c, sh, 1700, 1000, 1.0, HOST, face=-1, mouth="o", brows="up", t0=t0, t1=t1, seed=4)


# 435.1 "Now, nobody makes an offer like that"
def nobody_offers(c, sh, t0, t1):
    bg(sh, "wall")
    inv = char(c, sh, 760, 1000, 1.45, AVENUE, face=1, pose="think", mouth="flat", t0=t0, t1=t1, seed=5)
    c.item(sh, X.cheque(header="AVENUE CAPITAL"), 1380, 520, 0.5, t0 + 0.1, "pop")


# 437.8 "simply because they enjoy watching Juventus on a Sunday."
def sofa_juve(c, sh, t0, t1):
    bg(sh, "wall")
    _living(c, sh, t0, t1, L("juventus"), AVENUE, x=460, seed=6)
    tj = W(c, "Juventus", t0)
    c.item(sh, Y.signboard("SUNDAY", size=40), 1540, 200, 1, W(c, "Sunday.", t0) - 0.3, "pop")
    c.item(sh, p.reject_chip(30), 1460, 820, 1, W(c, "Sunday.", t0), "pop")


# 440.3 "According to Reuters, the business already generates"
def reuters_earnings(c, sh, t0, t1):
    bg(sh, "desk")
    lg = L("reuters")
    K.news(c, sh, t0 + 0.1, "REUTERS", "The business already generates about €200 million in annual core earnings",
           960, 520, 1150, date="October 2026", logo=c.asset(lg) if lg else None)


# 443.6 "around €200 million in annual core earnings."
def earnings_machine(c, sh, t0, t1):
    bg(sh, "sky", skyline="generic")
    c.item(sh, Y.machine(620, 420, "", SKY) + X.logo(L("seriea"), 0, -240, 120), 760, 900, 1, None)
    for k in range(7):
        c.item(sh, p.euro_coin(32), 1150 + k * 70, 860 - (k % 2) * 40, 1, t0 + 0.2 + k * 0.18, "pop")
    c.handwrite(sh, W(c, "€200", t0) - 0.1, "€200m a year", 1180, 420, 90, MONEY, d=0.7)


# 447.5 "So the investor isn't just buying a football league's ambitions."
def ambitions(c, sh, t0, t1):
    bg(sh, "wall")
    inv = char(c, sh, 620, 1000, 1.4, AVENUE, face=1, pose="think", mouth="smile", t0=t0, t1=t1, seed=7)
    bub = (f'<ellipse cx="0" cy="0" rx="330" ry="200" fill="{CREAM}" {p.S} stroke-width="7"/>'
           f'<circle cx="-300" cy="190" r="30" fill="{CREAM}" {p.S}/><g transform="translate(0 110) scale(.6)">{Y.trophy("big")}</g>')
    c.item(sh, bub, 1260, 420, 1, t0 + 0.2, "pop")
    c.item(sh, p.reject_chip(30), 1500, 280, 1, W(c, "ambitions.", t0), "pop")


# 451.5 "It's buying an established source of income,"
def income(c, sh, t0, t1):
    bg(sh, "sky", skyline="generic")
    c.item(sh, Y.machine(620, 420, "", SKY) + X.logo(L("seriea"), 0, -240, 120), 760, 900, 1, None)
    for k in range(6):
        c.item(sh, p.euro_coin(32), 1150 + k * 70, 860 - (k % 2) * 40, 1, t0 + 0.1 + k * 0.15, "pop")
    label(c, sh, W(c, "established", t0), "AN ESTABLISHED INCOME", 960, 130, "card", 46)


# 454.5 "with the possibility of making it considerably bigger."
def bigger_machine(c, sh, t0, t1):
    bg(sh, "sky", skyline="generic")
    m = c.item(sh, Y.machine(620, 420, "", SKY) + X.logo(L("seriea"), 0, -240, 120), 960, 940, 1, None)
    c.tween(m, W(c, "bigger.", t0) - 0.6, 0.9, "translate(0 0) scale(1)", "translate(0 0) scale(1.5)", "back.out(1.3)")
    c.sfx_at(W(c, "bigger.", t0) - 0.6, "rise")
    c.handwrite(sh, W(c, "possibility", t0), "possibly bigger", 160, 200, 74, BRICK, d=0.7, sfx=None)


# 458.1 "And the league is already building towards that."
def building_towards(c, sh, t0, t1):
    bg(sh, "sky", skyline="milan")
    c.item(sh, X.crane(620), 1500, 880, 1, None)
    scaff = "".join(f'<line x1="{x}" y1="0" x2="{x}" y2="-420" {p.S} stroke-width="5"/>' for x in range(-420, 440, 140)) + \
            "".join(f'<line x1="-440" y1="{-y}" x2="440" y2="{-y}" {p.S} stroke-width="5"/>' for y in (120, 260, 400))
    c.item(sh, scaff + X.logo(L("seriea"), 0, -220, 160), 760, 880, 1, t0 + 0.05, "up")
    w = char(c, sh, 1180, 1000, 1.1, C.worker(), face=-1, pose="hold", t0=t0, t1=t1, seed=8)


# 461.0 "Since 2021, every Serie A match has been produced centrally"
def control_room(c, sh, t0, t1):
    sh.add(Y.control_room())
    sh.surface = "dark"
    d = char(c, sh, 960, 1040, 1.0, dict(hair="side", **C.casual("#5B6E7A", "#3B4650")), face=0, pose="hold", t0=t0, t1=t1, seed=9)
    c.handwrite(sh, t0 + 0.2, "since 2021", 120, 1040, 70, CREAM, d=0.6, sfx=None)
    label(c, sh, W(c, "centrally", t0), "ONE PRODUCTION CENTRE", 960, 50, "tag", 40)


# 464.9 "in Lissone, just outside Milan,"
def lissone_map(c, sh, t0, t1):
    g = project({"projection": "mercator", "fit": {"points": [[8.6, 46.0], [9.8, 45.3]], "pad": 120}, "countries": ["Italy", "Switzerland"],
                 "points": {"mi": [9.19, 45.464], "li": [9.24, 45.61]}})
    sh.add(f'<path d="{g["paths"]["Switzerland"]}" fill="#E4D8B8" stroke="{INK2}" stroke-width="4"/>'
           f'<path d="{g["paths"]["Italy"]}" fill="#DCE8C8" {p.S} stroke-width="5"/>')
    mx, my = g["points"]["mi"]
    lx, ly = g["points"]["li"]
    c.item(sh, p.duomo(200), mx, my + 40, 1, t0 + 0.05, "pop")
    label(c, sh, t0 + 0.2, "MILAN", mx, my + 110, "plain", 44)
    c.item(sh, p.pin(BRICK, 0.9), lx, ly, 1, W(c, "Lissone,", t0) - 0.1, "pop")
    label(c, sh, W(c, "Lissone,", t0), "LISSONE", lx + 180, ly - 70, "card", 50)


# 467.8 "with tailored feeds for Europe, Asia, the Middle East and the Americas."
def feeds(c, sh, t0, t1):
    g = project({"projection": "naturalEarth", "fit": {"points": [[-160, 70], [170, -50]], "pad": 30}, "land": True,
                 "countries": ["Italy"], "points": {"it": [9.24, 45.61], "eu": [10, 52], "as": [105, 35], "me": [45, 25], "am": [-90, 20]},
                 "arcs": {"eu": [[9.24, 45.61], [10, 52]], "as": [[9.24, 45.61], [105, 35]], "me": [[9.24, 45.61], [45, 25]], "am": [[9.24, 45.61], [-90, 20]]}})
    sh.add(f'<path d="{g["paths"]["__land"]}" fill="#E4D8B8" stroke="{INK2}" stroke-width="2.5"/>')
    for k, (key, word, nm, col) in enumerate((("eu", "Europe,", "EUROPE", SKY), ("as", "Asia,", "ASIA", BRICK), ("me", "Middle", "MIDDLE EAST", MUSTARD), ("am", "Americas.", "AMERICAS", MONEY))):
        tw = W(c, word, t0) - 0.2
        L_ = 4000
        i = c.uid("fd")
        sh.add(f'<path id="{i}" d="{g["lines"][key]}" fill="none" stroke="{col}" stroke-width="9" stroke-dasharray="{L_}" stroke-dashoffset="{L_}" stroke-linecap="round"/>')
        c.draw_on(f"#{i}", tw, 0.6, L_)
        x, y = g["points"][key]
        label(c, sh, tw + 0.3, nm, x, y - 50, "card", 34)
    x, y = g["points"]["it"]
    c.item(sh, p.pin(BRICK, 0.6), x, y, 1, t0 + 0.05, "pop")


# 473.6 "And rather than selling one package to a whole country,"
def one_package(c, sh, t0, t1):
    bg(sh, "paper")
    c.item(sh, Y.box("ONE PACKAGE", 420, 300, WOOD), 330, 820, 1, t0 + 0.05, "up")
    g = project({"projection": "mercator", "fit": {"points": [[-125, 49], [-66, 25]], "pad": 160, "dx": 380}, "countries": ["United States of America"]})
    c.item(sh, f'<path d="{g["paths"]["United States of America"]}" fill="#E4D8B8" {p.S} stroke-width="4"/>', 0, 0, 1, W(c, "whole", t0) - 0.3, "fade")


# 476.9 "Serie A is targeting specific audiences."
def targeting(c, sh, t0, t1):
    bg(sh, "paper")
    target = "".join(f'<circle r="{r}" fill="{col}" {p.S} stroke-width="5"/>' for r, col in ((260, WHITE), (190, BRICK), (120, WHITE), (50, BRICK)))
    c.item(sh, target, 1200, 540, 1, t0 + 0.05, "pop")
    dart = f'<line x1="0" y1="0" x2="-200" y2="-90" {p.S} stroke-width="10"/><path d="M-200 -90 l-40 -30 M-200 -90 l-46 4" {p.S} stroke-width="8"/>'
    c.item(sh, dart, 1200, 540, 1, W(c, "specific", t0) - 0.1, "right", sfx="thud")
    pres = char(c, sh, 420, 1000, 1.3, PRESIDENT, face=1, pose="point", mouth="grin", t0=t0, t1=t1, seed=10)


# 480.2 "In the United States, Telemundo now holds the exclusive Spanish-language rights."
def telemundo(c, sh, t0, t1):
    g = project({"projection": "mercator", "fit": {"points": [[-125, 49], [-66, 25]], "pad": 120, "dx": -300}, "countries": ["United States of America"]})
    sh.add(f'<path d="{g["paths"]["United States of America"]}" fill="#E4D8B8" {p.S} stroke-width="4"/>')
    c.item(sh, logo("telemundo", 0, 0, 120), 1500, 300, 1, W(c, "Telemundo", t0), "pop")
    c.item(sh, p.tv(360, 230, MONEY, p._t("¡GOL!", 0, 20, 70, WHITE)), 1500, 640, 1, W(c, "Spanish-language", t0) - 0.2, "pop")
    label(c, sh, W(c, "exclusive", t0), "SPANISH-LANGUAGE RIGHTS", 1500, 900, "tag", 38)


# 485.7 "That's not selling to America as a whole."
def not_whole_america(c, sh, t0, t1):
    g = project({"projection": "mercator", "fit": {"points": [[-125, 49], [-66, 25]], "pad": 120}, "countries": ["United States of America"]})
    us = c.item(sh, f'<path d="{g["paths"]["United States of America"]}" fill="#E4D8B8" {p.S} stroke-width="4"/>', 0, 0, 1, None)
    c.item(sh, p.reject_chip(40), 1640, 260, 1, W(c, "whole.", t0) - 0.2, "pop")
    label(c, sh, t0 + 0.1, "NOT 'AMERICA'", 960, 120, "card", 46)


# 488.0 "It's selling to millions of Spanish-speaking fans who already love football."
def spanish_fans(c, sh, t0, t1):
    bg(sh, "paper")
    for k in range(3):
        _living(c, sh, t0, t1, L("telemundo"), C.casual(["#C9A2A0", "#7FA6A0", MUSTARD][k], hair=["long", "short", "curly"][k]),
                x=60 + k * 620, seed=11 + k, react=W(c, "love", t0) + k * 0.1)
    sh.svg[-3:] = [s.replace("scale(1.5)", "scale(0.98)").replace("translate(60 160)", "translate(40 300)").replace("translate(680 160)", "translate(660 300)").replace("translate(1300 160)", "translate(1280 300)") for s in sh.svg[-3:]]
    for k in range(3):
        c.item(sh, f'<ellipse rx="120" ry="60" fill="{WHITE}" {p.S}/>' + p._t("¡VAMOS!", 0, 14, 40, BRICK), 300 + k * 620, 220, 1, W(c, "love", t0) + k * 0.15, "pop")


# 493.0 "Serie A has expanded its Supercoppa into a four-team tournament"
def supercoppa(c, sh, t0, t1):
    bg(sh, "wall")
    board, pos = Y.bracket([])
    c.item(sh, board.replace("SEMI-FINALS", "SUPERCOPPA · FOUR TEAMS"), 960, 520, 1, t0 + 0.05, "pop")
    tf = W(c, "four-team", t0)
    for k, (x, y) in enumerate(pos):
        sh_ = f'<path d="M-70 -70 L70 -70 L70 0 Q70 60 0 80 Q-70 60 -70 0 Z" fill="{[BRICK, SKY, MUSTARD, MONEY][k]}" {p.S} stroke-width="5"/>'
        c.item(sh, sh_, 960 + x, 520 + y, 0.9, tf - 0.2 + k * 0.15, "pop")


# 496.9 "and taken it to Saudi Arabia."
def to_saudi(c, sh, t0, t1):
    sh.add(Y.desert())
    c.item(sh, Y.new_stadium(900, "#2E4766"), 960, 900, 1, t0 + 0.05, "up")
    c.item(sh, p.plane(), 300, 260, 0.8, t0 + 0.1, "left")
    label(c, sh, W(c, "Saudi", t0), "SAUDI ARABIA", 960, 140, "card", 52)


# 500.1 "And Perth was the same idea, pushed one step further."
def step_further(c, sh, t0, t1):
    g = project({"projection": "naturalEarth", "rotate": [-60, 0], "fit": {"points": [[-12, 62], [158, -45]], "pad": 70}, "land": True,
                 "countries": ["Italy", "Saudi Arabia", "Australia"],
                 "points": {"mi": [9.19, 45.46], "ry": [46.7, 24.7], "pe": [115.86, -31.95]},
                 "arcs": {"a": [[9.19, 45.46], [46.7, 24.7]], "b": [[46.7, 24.7], [115.86, -31.95]]}})
    sh.add(f'<path d="{g["paths"]["__land"]}" fill="#E4D8B8" stroke="{INK2}" stroke-width="2.5"/>'
           f'<path d="{g["paths"]["Italy"]}" fill="{MONEY}" {p.S} stroke-width="3"/><path d="{g["paths"]["Saudi Arabia"]}" fill="#E2B877" {p.S} stroke-width="3"/>'
           f'<path d="{g["paths"]["Australia"]}" fill="{MUSTARD}" {p.S} stroke-width="3"/>')
    for k, (key, tt) in enumerate((("a", t0 + 0.1), ("b", W(c, "further.", t0) - 0.8))):
        L_ = 3000
        i = c.uid("sf")
        sh.add(f'<path id="{i}" d="{g["lines"][key]}" fill="none" stroke="{BRICK}" stroke-width="9" stroke-dasharray="{L_}" stroke-dashoffset="{L_}" stroke-linecap="round"/>')
        c.draw_on(f"#{i}", tt, 0.8, L_)
    x, y = g["points"]["pe"]
    c.item(sh, p.pin(SKY, 0.8), x, y, 1, W(c, "further.", t0) - 0.1, "pop")
    label(c, sh, W(c, "Perth", t0), "PERTH", x + 150, y - 90, "card", 46)
