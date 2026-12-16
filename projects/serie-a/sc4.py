"""Part 4: the investors arrive; London house vs Milan palazzo; the league's own business."""
from common import (HOST, INVESTOR, PRESIDENT, C, Char, K, L, PH, W, X, Y, bg, char, label, logo, p, project,
                    INK, INK2, CREAM, MUSTARD, MONEY, BRICK, SKY, WOOD, WHITE)


def _owner_card(name, sub, color="#22385E"):
    return (f'<rect x="-230" y="-90" width="460" height="180" rx="16" fill="{WHITE}" {p.S}/>'
            f'<rect x="-230" y="-90" width="460" height="56" rx="16" fill="{color}" {p.S} stroke-width="5"/>'
            + p._t(sub, 0, -50, 26, WHITE) + p._t(name, 0, 40, 46, INK))


# 297.9 "And if you're an investor looking for a football club to buy,"
def investor_catalogue(c, sh, t0, t1):
    bg(sh, "wall")
    inv = char(c, sh, 560, 1000, 1.45, INVESTOR, face=1, pose="hold", mouth="smile", t0=t0, t1=t1, seed=1)
    book = (f'<rect x="-330" y="-230" width="660" height="460" rx="12" fill="{WHITE}" {p.S}/><line x1="0" y1="-230" x2="0" y2="230" {p.S} stroke-width="4"/>'
            + p._t("CLUBS FOR SALE", -165, -170, 30, INK2))
    c.item(sh, book, 1260, 560, 1, t0 + 0.05, "up")
    for k, kit in enumerate(("roma", "fiorentina", "como", "atalanta")):
        x = 1260 - 170 + (k % 2) * 340
        y = 500 + (k // 2) * 170
        lg = logo(kit, 0, 0, 120)
        if lg:
            c.item(sh, lg, x, y, 1, t0 + 0.4 + k * 0.25, "pop")
    tb = W(c, "buy,", t0)
    inv.pose(tb, "point").mouth(tb, "grin")


# 302.0 "that combination of a famous brand, a loyal audience"
def ingredients_a(c, sh, t0, t1):
    bg(sh, "paper")
    tb = W(c, "brand,", t0) - 0.3
    c.item(sh, logo("milan", 0, 0, 220), 520, 500, 1, tb, "pop")
    label(c, sh, tb + 0.1, "A FAMOUS BRAND", 520, 760, "tag", 40)
    ta = W(c, "loyal", t0) - 0.2
    for k in range(9):
        fan = Char(c, 1100 + (k % 3) * 170, 640 + (k // 3) * 160, 0.48, face=0, pose="celebrate", mouth="grin", hair="short",
                   **C.fan(["milan", "inter", "roma"][k % 3]))
        sh.add(fan.svg())
        fan.enter(ta + k * 0.05, "pop", 0.3)
    label(c, sh, ta + 0.2, "A LOYAL AUDIENCE", 1270, 940, "tag", 40)


# 304.9 "and an underdeveloped business can be rather attractive."
def ingredients_b(c, sh, t0, t1):
    bg(sh, "sky", skyline="milan")
    c.item(sh, Y.old_stadium(900), 760, 900, 1, None)
    scaff = "".join(f'<line x1="{x}" y1="0" x2="{x}" y2="-420" {p.S} stroke-width="5"/>' for x in range(-420, 440, 140)) + \
            "".join(f'<line x1="-440" y1="{-y}" x2="440" y2="{-y}" {p.S} stroke-width="5"/>' for y in (120, 260, 400))
    c.item(sh, scaff, 760, 900, 1, W(c, "underdeveloped", t0) - 0.1, "up")
    label(c, sh, W(c, "underdeveloped", t0), "AN UNDERDEVELOPED BUSINESS", 760, 140, "card", 42)
    inv = char(c, sh, 1560, 1000, 1.3, INVESTOR, face=-1, t0=t0, t1=t1, seed=2)
    ta = W(c, "attractive.", t0)
    inv.pose(ta - 0.2, "hold").mouth(ta, "grin").nod(ta, 2)


# 309.0 "That's exactly what's happened."
def sold_map(c, sh, t0, t1):
    g = project({"projection": "mercator", "fit": {"countries": ["Italy"], "pad": 60}, "countries": ["Italy"],
                 "points": {"mi": [9.19, 45.46], "ro": [12.5, 41.9], "co": [9.08, 45.81], "fi": [11.25, 43.77]}})
    sh.add(f'<path d="{g["paths"]["Italy"]}" fill="{MONEY}" {p.S} stroke-width="5"/>')
    sold = f'<rect x="-90" y="-36" width="180" height="72" rx="10" fill="{BRICK}" {p.S} stroke-width="5"/>' + p._t("SOLD", 0, 14, 40, WHITE)
    for k, key in enumerate(("mi", "ro", "co", "fi")):
        x, y = g["points"][key]
        c.item(sh, sold, x + 40, y, 0.8, t0 + 0.2 + k * 0.3, "stamp", rot=-8 + k * 5, sfx="stamp" if k == 0 else None)


# 311.3 "According to Il Foglio, by September 2026,"
def il_foglio(c, sh, t0, t1):
    bg(sh, "desk")
    K.news(c, sh, t0 + 0.1, "IL FOGLIO", "Most Serie A clubs now have foreign owners", 960, 520, 1060, date="September 2026")


# 314.6 "13 of Serie A's 20 clubs had foreign owners,"
def owners_grid(c, sh, t0, t1):
    bg(sh, "paper")
    grid, centres = Y.shields_grid(20, 5, lit=())
    c.item(sh, grid, 960, 560, 1, t0 + 0.05, "fade")
    t13 = W(c, "foreign", t0) - 0.5
    lit = [0, 1, 2, 3, 5, 6, 8, 9, 10, 12, 14, 16, 18]
    na = set(lit[:10])
    for k, idx in enumerate(lit):
        x, y = centres[idx]
        col = "#2E4766" if idx in na else MUSTARD
        sh_ = f'<path d="M-75 -75 L75 -75 L75 0 Q75 67 0 90 Q-75 67 -75 0 Z" fill="{col}" {p.S} stroke-width="5"/>'
        c.item(sh, sh_, 960 + x, 560 + y, 1, t13 + k * 0.08, "pop")
    c.handwrite(sh, W(c, "13", t0), "13 of 20", 1560, 300, 96, INK, d=0.5)
    label(c, sh, t13 + 0.5, "FOREIGN-OWNED", 1560, 420, "tag", 36)


# 318.3 "10 of them from North America."
def north_america(c, sh, t0, t1):
    g = project({"projection": "naturalEarth", "rotate": [40, 0], "fit": {"points": [[-125, 55], [20, 30]], "pad": 50}, "land": True,
                 "countries": ["Italy", "United States of America", "Canada"],
                 "points": {"it": [12.5, 42.5]},
                 "arcs": {f"a{k}": [[-120 + k * 5.5, 37 + (k % 4) * 3], [9 + k * 0.5, 45 - k * 0.3]] for k in range(10)}})
    sh.add(f'<path d="{g["paths"]["__land"]}" fill="#E4D8B8" stroke="{INK2}" stroke-width="2.5"/>'
           f'<path d="{g["paths"]["United States of America"]}" fill="#BFD6DA" {p.S} stroke-width="3"/>'
           f'<path d="{g["paths"]["Canada"]}" fill="#D9E6E3" {p.S} stroke-width="3"/>'
           f'<path d="{g["paths"]["Italy"]}" fill="{MONEY}" {p.S} stroke-width="3"/>')
    tn = W(c, "North America.", t0) - 0.6
    for k in range(10):
        L_ = 4000
        i = c.uid("na")
        sh.add(f'<path id="{i}" d="{g["lines"][f"a{k}"]}" fill="none" stroke="#2E4766" stroke-width="6" stroke-linecap="round" stroke-dasharray="{L_}" stroke-dashoffset="{L_}" opacity=".85"/>')
        c.draw_on(f"#{i}", tn + k * 0.08, 1.0, L_)
    c.handwrite(sh, W(c, "10", t0), "10 from North America", 160, 960, 80, INK, d=0.8, sfx=None)


# 321.4 "RedBird Capital controls AC Milan, Oaktree owns Inter,"
def owners_ab(c, sh, t0, t1):
    bg(sh, "cork")
    pairs = [("RedBird Capital", "milan", "RedBird", "controls", 360), ("Oaktree", "inter", "Oaktree", "Inter,", 760)]
    for (nm, club, w1, w2, y) in pairs:
        ta, tb = W(c, w1, t0), W(c, w2, t0)
        lg = L({"RedBird": "redbird", "Oaktree": "oaktree"}[w1])
        card = (_owner_card(nm, "OWNER") if not lg else f'<rect x="-230" y="-90" width="460" height="180" rx="16" fill="{WHITE}" {p.S}/>' + X.logo(lg, 0, 0, 110))
        c.item(sh, card, 560, y, 1, ta - 0.1, "pop")
        c.item(sh, f'<line x1="0" y1="0" x2="560" y2="0" stroke="{BRICK}" stroke-width="6"/>', 790, y, 1, tb, "left")
        c.item(sh, logo(club, 0, 0, 170), 1480, y, 1, tb + 0.15, "pop")


# 325.9 "and the Friedkin Group owns Roma."
def owners_c(c, sh, t0, t1):
    bg(sh, "cork")
    c.item(sh, _owner_card("The Friedkin Group", "OWNER"), 560, 540, 1, t0 + 0.05, "pop")
    tr = W(c, "Roma.", t0)
    c.item(sh, f'<line x1="0" y1="0" x2="560" y2="0" stroke="{BRICK}" stroke-width="6"/>', 790, 540, 1, tr - 0.4, "left")
    c.item(sh, logo("roma", 0, 0, 200), 1480, 540, 1, tr - 0.2, "pop")
    c.item(sh, Y.flag_us(110, 74), 560, 380, 1, t0 + 0.3, "pop")


# 328.5 "Even Como, the club meant to play in Perth,"
def como_reminder(c, sh, t0, t1):
    bg(sh, "cork")
    if PH("lakecomo"):
        K.photo(c, sh, t0 + 0.05, PH("lakecomo"), "Como · Lake Como", 760, 520, 700, rot=-3, credit="lakecomo")
    c.item(sh, logo("como", 0, 0, 200), 1420, 400, 1, W(c, "Como,", t0), "pop")
    c.handwrite(sh, W(c, "Perth,", t0) - 0.3, "(the Perth match)", 1180, 720, 70, BRICK, d=0.7, sfx=None)


# 331.1 "is backed by Indonesia's Hartono family."
def hartono(c, sh, t0, t1):
    g = project({"projection": "naturalEarth", "rotate": [-60, 0], "fit": {"points": [[-5, 55], [140, -15]], "pad": 50}, "land": True,
                 "countries": ["Italy", "Indonesia"], "points": {"co": [9.08, 45.81], "jk": [106.8, -6.2]},
                 "arcs": {"a": [[106.8, -6.2], [9.08, 45.81]]}})
    sh.add(f'<path d="{g["paths"]["__land"]}" fill="#E4D8B8" stroke="{INK2}" stroke-width="2.5"/>'
           f'<path d="{g["paths"]["Indonesia"]}" fill="{BRICK}" {p.S} stroke-width="3"/><path d="{g["paths"]["Italy"]}" fill="{MONEY}" {p.S} stroke-width="3"/>')
    L_ = 3000
    sh.add(f'<path id="ht" d="{g["lines"]["a"]}" fill="none" stroke="{BRICK}" stroke-width="8" stroke-dasharray="{L_}" stroke-dashoffset="{L_}" stroke-linecap="round"/>')
    c.draw_on("#ht", W(c, "backed", t0), 1.2, L_)
    x, y = g["points"]["jk"]
    c.item(sh, Y.flag_id(110, 74), x, y - 110, 1, W(c, "Indonesia's", t0), "pop")
    c.item(sh, _owner_card("Hartono family", "OWNERS · INDONESIA", BRICK), min(x, 1500), min(y - 260, 820), 0.8, W(c, "Hartono", t0), "pop")
    cx, cy = g["points"]["co"]
    c.item(sh, logo("como", 0, 0, 100), cx, cy - 60, 1, t0 + 0.1, "pop")


# 334.6 "So why Italy?"
def why_italy(c, sh, t0, t1):
    bg(sh, "wall")
    h = char(c, sh, 760, 1000, 1.5, HOST, face=1, pose="think", mouth="flat", t0=t0, t1=t1, seed=3)
    c.item(sh, p.question(220), 1240, 420, 1, t0 + 0.2, "pop", sfx="pop")
    c.item(sh, Y.flag_it(150, 100), 1240, 640, 1, t0 + 0.4, "pop")


# 336.5 "Imagine choosing between a beautifully renovated house in central London,"
def london_house(c, sh, t0, t1):
    bg(sh, "sky", sky="#CFE0DC", ground="#B8B0A0", skyline="generic")
    c.item(sh, Y.townhouse(), 760, 920, 1, t0 + 0.05, "up")
    c.item(sh, Y.flag_en(110, 74), 1160, 320, 1, W(c, "London,", t0), "pop")
    label(c, sh, W(c, "London,", t0), "CENTRAL LONDON", 1240, 180, "tag", 44)
    inv = char(c, sh, 1400, 1000, 1.2, INVESTOR, face=-1, t0=t0, t1=t1, seed=4)
    inv.pose(W(c, "renovated", t0), "point")


# 340.9 "priced for every good thing about it,"
def priced(c, sh, t0, t1):
    bg(sh, "sky", sky="#CFE0DC", ground="#B8B0A0", skyline="generic")
    c.item(sh, Y.townhouse(), 760, 920, 1, None)
    tag = c.item(sh, Y.price_tag("£££££"), 1320, 500, 1.4, t0 + 0.1, "pop", sfx="coin")
    c.tween(tag, t0 + 0.5, 1.2, "translate(0 0) scale(1.4)", "translate(0 0) scale(2.2)", "power2.out")


# 343.6 "and a magnificent old palazzo in Milan"
def palazzo_grand(c, sh, t0, t1):
    bg(sh, "sky", sky="#E8DCC0", ground="#BFA77F", skyline="milan", skyline_color="#D3C7A6")
    c.item(sh, Y.palazzo(tired=False), 960, 920, 0.95, t0 + 0.05, "up")
    label(c, sh, W(c, "palazzo", t0), "A PALAZZO IN MILAN", 960, 140, "card", 46)


# 346.5 "where the plumbing needs replacing"
def palazzo_plumbing(c, sh, t0, t1):
    bg(sh, "sky", sky="#E8DCC0", ground="#BFA77F", skyline="milan", skyline_color="#D3C7A6")
    c.item(sh, Y.palazzo(tired=True), 960, 920, 0.95, None)
    for k in range(4):
        i = c.uid("drp")
        sh.add(f'<g transform="translate({960 + 437} {920 - 285})"><g id="{i}"><path d="M0 0 q 9 20 0 30 q -9 -10 0 -30" fill="{SKY}" {p.S} stroke-width="2"/></g></g>')
        c.tw(f'tl.fromTo("#{i}",{{attr:{{transform:"translate(0 0)"}},opacity:1}},{{attr:{{transform:"translate(0 260)"}},opacity:0,duration:0.8,ease:"power1.in",repeat:2,immediateRender:false}},{t0 + 0.2 + k * 0.25:.3f});')
    c.mark(t0 + 0.2)
    w = char(c, sh, 1560, 1000, 1.1, C.worker(), face=-1, pose="shrug", mouth="frown", t0=t0, t1=t1, seed=5)


# 348.6 "and nobody has worked out what to do with half the building."
def palazzo_half(c, sh, t0, t1):
    bg(sh, "sky", sky="#E8DCC0", ground="#BFA77F", skyline="milan", skyline_color="#D3C7A6")
    c.item(sh, Y.palazzo(tired=True), 960, 920, 0.95, None)
    sheet = c.uid("half")
    sh.add(f'<rect id="{sheet}" x="960" y="200" width="475" height="720" fill="#22282C" opacity="0"/>')
    c.tw(f'tl.to("#{sheet}",{{opacity:.45,duration:0.5}},{W(c, "half", t0) - 0.2:.3f});')
    c.mark(W(c, "half", t0))
    c.item(sh, p.question(140), 1200, 520, 1, W(c, "half", t0), "pop")


# 351.2 "An investor might prefer the palazzo."
def prefer_palazzo(c, sh, t0, t1):
    bg(sh, "sky", sky="#E8DCC0", ground="#BFA77F", skyline="milan", skyline_color="#D3C7A6")
    c.item(sh, Y.palazzo(tired=True), 1180, 920, 0.75, None)
    inv = Char(c, 200, 1000, 1.25, face=1, pose="rest", mouth="grin", **INVESTOR)
    sh.add(inv.svg())
    inv.walk(t0 + 0.05, t0 + 1.4, 640)
    inv.alive(t0, t1, 6)
    tp = W(c, "prefer", t0)
    inv.pose(t0 + 1.5, "holdup")
    key = f'<circle cx="-30" cy="0" r="28" fill="none" stroke="{MUSTARD}" stroke-width="12"/><path d="M0 0 L90 0 M60 0 L60 26 M80 0 L80 20" stroke="{MUSTARD}" stroke-width="12" stroke-linecap="round"/>'
    c.item(sh, key, 760, 380, 1, t0 + 1.6, "pop", sfx="sparkle")


# 354.1 "A historic Italian club can have global recognition while earning far less than it could."
def recognition_gap(c, sh, t0, t1):
    bg(sh, "paper")
    tr = W(c, "recognition", t0)
    c.item(sh, f'<rect x="-120" y="-560" width="240" height="560" rx="8" fill="{MUSTARD}" {p.S}/>', 640, 880, 1, tr - 0.2, "up")
    label(c, sh, tr, "FAME", 640, 940, "plain", 44)
    c.item(sh, logo("milan", 0, 0, 110), 640, 420, 1, tr, "pop")
    te = W(c, "earning", t0)
    c.item(sh, f'<rect x="-120" y="-200" width="240" height="200" rx="8" fill="{MONEY}" {p.S}/>', 1240, 880, 1, te - 0.1, "up")
    c.item(sh, f'<rect x="-120" y="-560" width="240" height="360" rx="8" fill="none" stroke="{INK}" stroke-width="5" stroke-dasharray="16 12"/>', 1240, 680, 1, W(c, "could.", t0) - 0.3, "fade")
    label(c, sh, te, "EARNINGS", 1240, 940, "plain", 44)


# 360.2 "That gap is the opportunity,"
def the_gap(c, sh, t0, t1):
    bg(sh, "paper")
    sh.add(f'<rect x="1120" y="680" width="240" height="200" rx="8" fill="{MONEY}" {p.S}/>'
           f'<rect x="1120" y="320" width="240" height="360" rx="8" fill="none" stroke="{INK}" stroke-width="5" stroke-dasharray="16 12"/>')
    L_ = 600
    sh.add(f'<path id="gp" d="M1480 660 L1480 340" fill="none" stroke="{BRICK}" stroke-width="10" stroke-linecap="round" stroke-dasharray="{L_}" stroke-dashoffset="{L_}"/>')
    c.draw_on("#gp", t0 + 0.1, 0.5, L_)
    c.handwrite(sh, W(c, "opportunity,", t0) - 0.2, "the opportunity", 1530, 520, 80, BRICK, d=0.7)
    inv = char(c, sh, 520, 1000, 1.3, INVESTOR, face=1, pose="point", mouth="grin", t0=t0, t1=t1, seed=7)


# 362.4 "although it's not a guaranteed return."
def not_guaranteed(c, sh, t0, t1):
    bg(sh, "desk")
    die = (f'<rect x="-70" y="-70" width="140" height="140" rx="22" fill="{WHITE}" {p.S}/>'
           + "".join(f'<circle cx="{x}" cy="{y}" r="12" fill="{INK}"/>' for x, y in ((-35, -35), (35, 35), (0, 0))))
    d1 = c.item(sh, die, 760, 560, 1.4, t0 + 0.05, "left")
    c.tween(d1, t0 + 0.05, 0.6, "translate(0 0) scale(1.4) rotate(0)", "translate(0 0) scale(1.4) rotate(380)", "power2.out")
    label(c, sh, W(c, "guaranteed", t0), "NOT GUARANTEED", 1300, 560, "red", 52)


# 365.0 "Of course, improving individual clubs is only part of the opportunity."
def puzzle_part(c, sh, t0, t1):
    bg(sh, "paper")
    c.item(sh, Y.puzzle_piece(SKY, "CLUBS"), 720, 560, 1.2, t0 + 0.1, "pop")
    c.item(sh, f'<path d="M-120 -120 L120 -120 L120 120 L-120 120 Z" fill="none" stroke="{INK}" stroke-width="6" stroke-dasharray="18 14"/>', 1180, 560, 1.2, W(c, "part", t0) - 0.2, "fade")
    c.item(sh, p.question(120), 1180, 560, 1, W(c, "opportunity.", t0) - 0.2, "pop")


# 369.6 "Because one of the most valuable businesses in Italian football doesn't belong to Milan, Inter or Juventus."
def not_the_clubs(c, sh, t0, t1):
    bg(sh, "wall")
    c.item(sh, Y.vault(), 960, 520, 0.9, t0 + 0.05, "pop")
    for k, (club, word) in enumerate((("milan", "Milan,"), ("inter", "Inter"), ("juventus", "Juventus."))):
        x = 420 + k * 540
        tw = W(c, word, t0)
        c.item(sh, logo(club, 0, 0, 140), x, 900, 1, tw - 0.1, "pop")
        c.item(sh, p.reject_chip(26), x + 70, 840, 1, tw + 0.2, "pop")


# 376.4 "It belongs to the league itself."
def league_vault(c, sh, t0, t1):
    bg(sh, "wall")
    door = c.item(sh, Y.vault(logo("seriea", 0, 0, 200)), 960, 520, 0.9, None)
    c.tween(door, W(c, "league", t0) - 0.1, 0.6, "translate(0 0) scale(0.9)", "translate(0 0) scale(1.05)", "back.out(1.4)")
    c.sfx_at(W(c, "league", t0), "ding")
    pres = char(c, sh, 1560, 1000, 1.25, PRESIDENT, face=-1, pose="present", mouth="grin", t0=t0, t1=t1, seed=8)
