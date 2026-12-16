"""Part 7: stadiums — the limits of broadcasting, Italy's old grounds, the restaurant, Juventus, San Siro, Euro 2032."""
from common import (HOST, INVESTOR, PRESIDENT, MILAN_EXEC, INTER_EXEC, JUVE_EXEC, C, Char, K, L, PH, W, X, Y, bg, char, label, logo, p,
                    project, seated, INK, INK2, CREAM, MUSTARD, MONEY, BRICK, SKY, WOOD, WHITE)

MAYOR = dict(hair="short", hair_color="#7D8A90", mustache=True, **C.official())
ARCHITECT = dict(hair="curly", glasses=True, **C.casual("#5B6E7A", "#3B4650"))


def _stadium_icons(c, sh, n, t, cols, x0, y0, dx, dy, s=0.13, dt=0.03, color="#2E4766"):
    for k in range(n):
        r, cc = divmod(k, cols)
        c.item(sh, Y.new_stadium(1100, color), x0 + cc * dx, y0 + r * dy, s, t + k * dt, "pop")


# 570.0 "But there's a limit to how much money you can make"
def limit(c, sh, t0, t1):
    bg(sh, "wall")
    sh.add(f'<rect x="460" y="240" width="1000" height="26" fill="{INK2}"/>' + p._t("LIMIT", 960, 220, 40, INK2))
    bag = c.item(sh, p.money_bag("€"), 960, 900, 1, None)
    c.tween(bag, t0 + 0.2, 1.4, "translate(0 0) scale(1)", "translate(0 0) scale(3.4)", "power2.out")
    c.sfx_at(t0 + 1.5, "thud")


# 573.0 "by improving the way you broadcast a football match."
def broadcast_upgrades(c, sh, t0, t1):
    bg(sh, "sky", sky="#CFE0DC", ground="#6FA36A", horizon=760)
    cam = (f'<rect x="-120" y="-80" width="240" height="140" rx="14" fill="#22282C" {p.S}/><circle cx="-130" cy="-10" r="46" fill="{INK2}" {p.S}/>'
           f'<path d="M-40 60 L-80 240 M40 60 L80 240 M0 60 L0 240" {p.S} stroke-width="10"/>')
    c.item(sh, cam, 760, 640, 1.2, t0 + 0.05, "pop")
    op = char(c, sh, 1060, 1000, 1.2, C.casual("#5B6E7A", "#3B4650", hair="side", cap=MUSTARD), face=-1, pose="hold", t0=t0, t1=t1, seed=1)
    for k, tag in enumerate(("HD", "4K", "DRONES", "TAILORED FEEDS")):
        label(c, sh, t0 + 0.4 + k * 0.4, tag, 1500, 260 + k * 140, "pill", 40)


# 575.9 "At some point, you have to improve what the cameras are actually pointing at."
def pointing_at(c, sh, t0, t1):
    bg(sh, "sky", sky="#D7DCCF", ground="#B8AC8A")
    c.item(sh, Y.old_stadium(1000), 1240, 900, 1, None)
    cam = (f'<rect x="-120" y="-80" width="240" height="140" rx="14" fill="#22282C" {p.S}/><circle cx="130" cy="-10" r="46" fill="{INK2}" {p.S}/>'
           f'<path d="M-40 60 L-80 240 M40 60 L80 240 M0 60 L0 240" {p.S} stroke-width="10"/>')
    cm = c.item(sh, cam, 380, 660, 1.1, None)
    vf = f'<path d="M0 0 L760 -260 L760 260 Z" fill="#F3DE8A" opacity=".3"/>'
    c.item(sh, vf, 540, 640, 1, W(c, "pointing", t0) - 0.3, "fade")
    label(c, sh, W(c, "pointing", t0), "THE STADIUM", 1240, 160, "red", 52)


# 580.8 "According to the Italian Football Federation,"
def figc_card(c, sh, t0, t1):
    bg(sh, "desk")
    lg = L("figc")
    K.news(c, sh, t0 + 0.1, "FIGC", "New stadiums opened, 2007–2025: Italy 6, Türkiye 35", 960, 520, 1100,
           date="Italian Football Federation", logo=c.asset(lg) if lg else None)


# 583.9 "Italy opened just six new football stadiums between 2007 and 2025."
def six_stadiums(c, sh, t0, t1):
    bg(sh, "paper")
    c.item(sh, Y.flag_it(150, 100), 260, 220, 1, t0 + 0.05, "pop")
    _stadium_icons(c, sh, 6, W(c, "six", t0) - 0.2, 6, 470, 560, 200, 0, s=0.16, dt=0.12)
    c.handwrite(sh, W(c, "six", t0) + 0.4, "6", 1560, 640, 220, INK, d=0.4)
    c.handwrite(sh, W(c, "2007", t0), "2007 – 2025", 700, 900, 80, INK2, d=0.6, sfx=None)


# 589.4 "Over the same period, Türkiye opened 35."
def turkey_35(c, sh, t0, t1):
    bg(sh, "paper")
    c.item(sh, Y.flag_tr(150, 100), 260, 220, 1, t0 + 0.05, "pop")
    _stadium_icons(c, sh, 35, W(c, "opened", t0) - 0.1, 7, 470, 330, 170, 150, s=0.12, dt=0.04, color=BRICK)
    c.handwrite(sh, W(c, "35.", t0), "35", 1700, 640, 220, BRICK, d=0.4)


# 593.4 "The average Serie A stadium is around 66 years old."
def cake_66(c, sh, t0, t1):
    bg(sh, "wall")
    c.item(sh, Y.old_stadium(700, cracks=True, weeds=False), 760, 820, 1, None)
    c.item(sh, Y.cake(66, 420), 1440, 900, 1, W(c, "66", t0) - 0.4, "up")
    c.handwrite(sh, W(c, "66", t0), "66", 1400, 560, 160, BRICK, d=0.4)
    label(c, sh, t0 + 0.1, "AVERAGE SERIE A STADIUM", 960, 120, "tag", 46)


# 597.9 "That isn't just an architectural problem."
def architect(c, sh, t0, t1):
    bg(sh, "sky", sky="#D7DCCF", ground="#B8AC8A")
    c.item(sh, Y.old_stadium(1000), 1200, 900, 1, None)
    a = char(c, sh, 480, 1000, 1.3, ARCHITECT, face=1, pose="hold", mouth="frown", t0=t0, t1=t1, seed=2)
    c.item(sh, f'<rect x="-120" y="-80" width="240" height="160" rx="8" fill="#3F6E96" {p.S}/>', 660, 560, 1, t0 + 0.2, "pop")
    label(c, sh, W(c, "architectural", t0), "ARCHITECTURE", 1200, 160, "tag", 46)


# 600.4 "It's an economic one."
def economic(c, sh, t0, t1):
    bg(sh, "sky", sky="#D7DCCF", ground="#B8AC8A")
    c.item(sh, Y.old_stadium(1000), 960, 900, 1, None)
    for k in range(6):
        c.item(sh, p.euro_coin(26), 700 + k * 100, 620, 1, t0 + 0.15 + k * 0.1, "drop")
    label(c, sh, W(c, "economic", t0), "ECONOMICS", 960, 160, "red", 50)


# 602.2 "Imagine running a restaurant where you don't own the building"
def restaurant_rent(c, sh, t0, t1):
    bg(sh, "sky", skyline="generic", ground="#C8BCA0")
    c.item(sh, Y.restaurant("TRATTORIA"), 760, 940, 0.95, None)
    chef = char(c, sh, 1300, 1000, 1.25, C.chef(), face=-1, pose="hips", mouth="smile", t0=t0, t1=t1, seed=3)
    ts = W(c, "own", t0)
    c.item(sh, Y.signboard("RENTED", size=40, color=BRICK, ink=WHITE), 760, 200, 1, ts, "pop")
    chef.mouth(ts, "flat")


# 605.7 "and need somebody else's permission to change anything,"
def permission(c, sh, t0, t1):
    bg(sh, "sky", skyline="generic", ground="#C8BCA0")
    c.item(sh, Y.restaurant("TRATTORIA"), 520, 940, 0.8, None)
    chef = char(c, sh, 1000, 1000, 1.25, C.chef(), face=1, pose="present", mouth="o", t0=t0, t1=t1, seed=4)
    land = char(c, sh, 1500, 1000, 1.25, dict(hair="slick", hair_color="#7D8A90", **C.executive("grey", tie=INK2)), face=-1, pose="cross", mouth="flat", t0=t0, t1=t1, seed=5)
    land.shake_head(W(c, "permission", t0), 3)
    c.item(sh, f'<rect x="-110" y="-80" width="220" height="160" rx="10" fill="{WHITE}" {p.S}/>' + p._t("NEW PAINT?", 0, -20, 30, INK) + p._t("NEW KITCHEN?", 0, 30, 30, INK),
           1000, 380, 1, W(c, "change", t0) - 0.2, "pop")
    c.item(sh, p.reject_chip(30), 1500, 380, 1, W(c, "anything,", t0), "pop")


# 608.4 "while your competitors own theirs"
def competitor_owns(c, sh, t0, t1):
    bg(sh, "sky", skyline="generic", ground="#C8BCA0")
    c.item(sh, Y.restaurant("TRATTORIA", awning=BRICK), 480, 940, 0.75, None)
    c.item(sh, Y.restaurant("THE GRILL", awning="#22385E", own=True), 1400, 940, 0.75, t0 + 0.05, "up")
    c.item(sh, Y.flag_en(90, 60), 1400, 160, 1, t0 + 0.3, "pop")


# 610.5 "and make money even when nobody's eating."
def money_no_diners(c, sh, t0, t1):
    bg(sh, "sky", skyline="generic", ground="#C8BCA0")
    c.item(sh, Y.restaurant("THE GRILL", awning="#22385E", own=True), 960, 940, 0.9, None)
    for k, (txt, x, y) in enumerate((("ROOMS", 600, 300), ("EVENTS", 1320, 300), ("SHOP", 600, 520), ("TOURS", 1320, 520))):
        c.item(sh, Y.signboard(txt, size=34, color=MUSTARD), x, y, 1, t0 + 0.2 + k * 0.25, "pop")
    for k in range(5):
        c.item(sh, p.euro_coin(26), 760 + k * 100, 820, 1, W(c, "money", t0) + k * 0.1, "pop")
    label(c, sh, W(c, "nobody's", t0), "EMPTY TABLES, STILL EARNING", 960, 100, "card", 40)


# 613.4 "That's roughly the position of many Italian clubs,"
def club_tenant(c, sh, t0, t1):
    bg(sh, "sky", sky="#D7DCCF", ground="#B8AC8A")
    c.item(sh, Y.old_stadium(1000), 760, 900, 1, None)
    pres = char(c, sh, 1440, 1000, 1.3, PRESIDENT, face=-1, pose="shrug", mouth="flat", t0=t0, t1=t1, seed=6)
    c.item(sh, Y.flag_it(120, 80), 760, 260, 1, t0 + 0.2, "pop")


# 616.9 "which play in municipally owned stadiums."
def municipal(c, sh, t0, t1):
    bg(sh, "sky", sky="#D7DCCF", ground="#B8AC8A")
    c.item(sh, Y.old_stadium(900), 640, 900, 1, None)
    hall = (f'<rect x="-200" y="-420" width="400" height="420" fill="#E8D7B5" {p.S}/><path d="M-230 -420 L0 -540 L230 -420 Z" fill="#C98B5E" {p.S}/>'
            + "".join(f'<rect x="{x}" y="-360" width="40" height="300" fill="#D8C49C" {p.S} stroke-width="4"/>' for x in (-150, -60, 30, 120))
            + p._t("COMUNE", 0, -440, 34, INK))
    c.item(sh, hall, 1480, 900, 1, t0 + 0.05, "up")
    m = char(c, sh, 1180, 1010, 1.05, MAYOR, face=-1, pose="holdup", mouth="smile", t0=t0, t1=t1, seed=7)
    key = f'<circle cx="-30" cy="0" r="28" fill="none" stroke="{MUSTARD}" stroke-width="12"/><path d="M0 0 L90 0 M60 0 L60 26 M80 0 L80 20" stroke="{MUSTARD}" stroke-width="12" stroke-linecap="round"/>'
    c.item(sh, key, 1220, 520, 1, W(c, "owned", t0) - 0.2, "pop")
    label(c, sh, W(c, "municipally", t0), "OWNED BY THE CITY", 640, 160, "tag", 44)


# 619.9 "The alternative already exists."
def alternative(c, sh, t0, t1):
    g = project({"projection": "mercator", "fit": {"countries": ["Italy"], "pad": 60}, "countries": ["Italy"], "points": {"to": [7.68, 45.07]}})
    sh.add(f'<path d="{g["paths"]["Italy"]}" fill="#DCE8C8" {p.S} stroke-width="5"/>')
    x, y = g["points"]["to"]
    c.item(sh, f'<circle r="120" fill="#F3DE8A" opacity=".55"/>', x, y, 1, t0 + 0.1, "grow")
    c.item(sh, p.pin(INK, 0.8), x, y, 1, t0 + 0.3, "pop")
    label(c, sh, t0 + 0.4, "TURIN", x + 170, y - 60, "card", 44)


# 622.2 "In September 2011, Juventus opened a stadium they own,"
def juve_stadium(c, sh, t0, t1):
    bg(sh, "cork")
    if PH("juvestadium"):
        K.photo(c, sh, t0 + 0.05, PH("juvestadium"), "Juventus Stadium · Turin", 760, 520, 760, rot=-2, credit="juvestadium")
    c.item(sh, logo("juventus", 0, 0, 160), 1460, 360, 1, W(c, "Juventus", t0), "pop")
    c.handwrite(sh, W(c, "September", t0), "Sept 2011", 1300, 700, 90, INK, d=0.6)
    c.item(sh, p.tick_chip(34), 1460, 860, 1, W(c, "own,", t0), "pop")
    label(c, sh, W(c, "own,", t0), "OWNED", 1600, 860, "plain", 40)


# 626.3 "with hospitality, naming rights, tours"
def juve_revenue(c, sh, t0, t1):
    bg(sh, "sky", skyline="generic")
    c.item(sh, Y.new_stadium(1000, "#22282C"), 960, 900, 1, None)
    icons = [("HOSPITALITY", "hospitality,"), ("NAMING RIGHTS", "naming"), ("TOURS", "tours")]
    for k, (txt, word) in enumerate(icons):
        c.item(sh, Y.signboard(txt, size=36, color=MUSTARD), 520 + k * 440, 240, 1, W(c, word, t0) - 0.1, "pop")


# 629.5 "and a building that works all year round."
def all_year(c, sh, t0, t1):
    bg(sh, "paper")
    months = "JFMAMJJASOND"
    for k, m in enumerate(months):
        x, y = 560 + (k % 6) * 160, 400 + (k // 6) * 200
        cell = f'<rect x="-64" y="-70" width="128" height="140" rx="12" fill="{MONEY}" {p.S}/>' + p._t(m, 0, 18, 56, WHITE)
        c.item(sh, cell, x, y, 1, t0 + 0.15 + k * 0.08, "pop")
    label(c, sh, W(c, "year", t0), "OPEN ALL YEAR", 960, 160, "tag", 50)
    c.item(sh, logo("juventus", 0, 0, 120), 1600, 500, 1, t0 + 0.1, "pop")


# 631.8 "That doesn't guarantee success."
def no_guarantee(c, sh, t0, t1):
    bg(sh, "desk")
    die = (f'<rect x="-70" y="-70" width="140" height="140" rx="22" fill="{WHITE}" {p.S}/>' + "".join(f'<circle cx="{x}" cy="{y}" r="12" fill="{INK}"/>' for x, y in ((-35, -35), (35, 35))))
    d1 = c.item(sh, die, 960, 540, 1.6, t0 + 0.05, "left")
    label(c, sh, W(c, "guarantee", t0), "NO GUARANTEE", 960, 260, "red", 50)


# 633.6 "But it gives you options most Italian clubs have never had."
def options(c, sh, t0, t1):
    bg(sh, "wall")
    je = char(c, sh, 560, 1000, 1.3, JUVE_EXEC, face=1, pose="holdup", mouth="grin", t0=t0, t1=t1, seed=8)
    keys = "".join(f'<g transform="translate({k * 26 - 60} {k % 2 * 10}) rotate({-20 + k * 10})"><path d="M0 0 L0 80 M0 60 L16 60 M0 74 L12 74" stroke="{MUSTARD}" stroke-width="8"/></g>' for k in range(6))
    c.item(sh, f'<circle r="44" fill="none" stroke="{INK2}" stroke-width="8"/>' + keys, 720, 420, 1, W(c, "options", t0) - 0.1, "pop")
    oe = char(c, sh, 1400, 1000, 1.3, PRESIDENT, face=-1, pose="shrug", mouth="flat", t0=t0, t1=t1, seed=9)
    c.item(sh, logo("juventus", 0, 0, 90), 560, 260, 1, t0 + 0.1, "pop")


# 637.8 "And that's now happening in Milan."
def now_milan(c, sh, t0, t1):
    bg(sh, "sky", skyline="milan")
    c.item(sh, p.stadium(1200, roof=INK, towers=True), 960, 900, 1, t0 + 0.05, "grow")
    label(c, sh, W(c, "Milan.", t0) - 0.2, "MILAN", 960, 140, "card", 56)


# 640.0 "In November 2025, AC Milan and Inter bought San Siro"
def bought_san_siro(c, sh, t0, t1):
    bg(sh, "cork")
    if PH("sansiro"):
        K.photo(c, sh, t0 + 0.05, PH("sansiro"), "San Siro · Milan", 820, 500, 820, rot=-2, credit="sansiro")
    c.item(sh, logo("milan", 0, 0, 120), 1460, 340, 1, W(c, "AC Milan", t0), "pop")
    c.item(sh, logo("inter", 0, 0, 120), 1640, 340, 1, W(c, "Inter", t0), "pop")
    c.handwrite(sh, W(c, "November", t0), "Nov 2025", 1360, 600, 90, INK, d=0.6)
    c.item(sh, Y.signboard("SOLD", size=40, color=BRICK, ink=WHITE), 1540, 800, 1, W(c, "bought", t0), "stamp", sfx="stamp")


# 643.8 "and the land around it from the city"
def the_land(c, sh, t0, t1):
    bg(sh, "sky", sky="#DCE8C8", ground="#C8D8B0", horizon=200)
    c.item(sh, p.stadium(700, roof=INK, towers=True, crowd=False, lights=False), 960, 640, 1, None)
    L_ = 4000
    sh.add(f'<path id="land1" d="M360 300 L1580 280 L1640 900 L320 940 Z" fill="none" stroke="{BRICK}" stroke-width="10" stroke-dasharray="{L_}" stroke-dashoffset="{L_}" stroke-linejoin="round"/>')
    c.draw_on("#land1", W(c, "land", t0) - 0.1, 1.0, L_)
    m = char(c, sh, 1700, 1060, 0.9, MAYOR, face=-1, pose="present", t0=t0, t1=t1, seed=10)
    label(c, sh, W(c, "city", t0), "FROM THE CITY", 960, 120, "tag", 46)


# 646.7 "for €197 million."
def cheque_197(c, sh, t0, t1):
    bg(sh, "desk")
    c.item(sh, X.cheque(header="AC MILAN & INTER", payee="COMUNE DI MILANO", memo="San Siro and the land around it"), 960, 540, 1.15, t0 + 0.02, "up")
    c.handwrite(sh, t0 + 0.3, "197,000,000", 1270, 470, 60, INK, d=0.8, surface="cream")


# 650.0 "Then, on 29 October 2026, they unveiled plans for their new home,"
def unveil_home(c, sh, t0, t1):
    sh.add(X.press_wall([L("milan"), L("inter")]))
    sh.add(f'<rect x="0" y="700" width="1920" height="380" fill="{X.FLOOR}"/>')
    sh.add(f'<g transform="translate(960 420)">{X.easel_legs(420)}{p.blueprint(640, 420)}<g>{p.stadium_plan(460, "plan9", 6000)}</g></g>')
    c.tw('tl.set("#plan9",{attr:{"stroke-dashoffset":6000}},0);')
    tp = W(c, "unveiled", t0)
    cov = c.uid("cov")
    sh.add(f'<g transform="translate(960 420)"><g id="{cov}" transform="translate(0 0) rotate(0)">{X.easel_cover()}</g></g>')
    c.tween(cov, tp, 0.5, "translate(0 0) rotate(0)", "translate(700 900) rotate(40)", "power2.in")
    c.draw_on("#plan9", tp + 0.35, 1.2, 6000)
    em = char(c, sh, 470, 1010, 1.2, MILAN_EXEC, face=1, pose="present", mouth="grin", t0=t0, t1=t1, seed=11)
    ei = char(c, sh, 1450, 1010, 1.2, INTER_EXEC, face=-1, pose="rest", mouth="grin", t0=t0, t1=t1, seed=12)
    ei.pose(tp - 0.1, "present", armR=(10, -6), armL=(55, 40))
    sh.add(X.camera_crowd(4, 260, 470, 1150))
    c.tw(f'var fl9=document.querySelectorAll("#{sh.id} .flash");')
    for k, t in enumerate((tp + 0.2, tp + 0.55, tp + 0.9, tp + 1.3)):
        c.tw(f'tl.fromTo(fl9[{k % 4}],{{opacity:0}},{{opacity:1,duration:0.05,yoyo:true,repeat:1,immediateRender:false}},{t:.3f});')
    c.handwrite(sh, W(c, "29", t0), "29 Oct 2026", 1350, 120, 74, INK, d=0.6, sfx=None)


# 653.9 "Generali Stadium."
def generali(c, sh, t0, t1):
    bg(sh, "sky", skyline="milan")
    c.item(sh, Y.new_stadium(1200, "#2E4766", name="GENERALI STADIUM"), 960, 920, 1, t0 + 0.02, "grow")
    lg = L("generali")
    if lg:
        c.item(sh, X.logo(lg, 0, 0, 110), 960, 200, 1, t0 + 0.3, "pop")


# 657.0 "Around 71,500 seats,"
def seats_71500(c, sh, t0, t1):
    bg(sh, "paper")
    rows = "".join(f'<rect x="{x}" y="{y}" width="34" height="30" rx="6" fill="{["#C0453C", "#2F5D9E"][(x // 40 + y // 40) % 2]}" {p.S} stroke-width="2"/>' for x in range(260, 1680, 44) for y in range(560, 900, 44))
    c.item(sh, rows, 0, 0, 1, t0 + 0.05, "fade")
    c.handwrite(sh, W(c, "71,500", t0) - 0.1, "71,500 seats", 560, 380, 130, INK, d=0.8)


# 659.0 "with construction expected to start in 2028"
def timeline_a(c, sh, t0, t1):
    bg(sh, "paper")
    sh.add(f'<line x1="200" y1="700" x2="1720" y2="700" {p.S} stroke-width="8"/>')
    for k, (yr, lb) in enumerate((("2026", "PLANS"), ("2028", "BUILD"), ("2031–32", "FIRST MATCH"))):
        x = 360 + k * 600
        sh.add(f'<circle cx="{x}" cy="700" r="18" fill="{INK}"/>' + p._t(yr, x, 790, 52, INK) + p._t(lb, x, 850, 34, INK2))
    c.item(sh, X.crane(420), 960, 620, 0.9, W(c, "construction", t0), "up")
    c.item(sh, f'<circle r="34" fill="none" stroke="{BRICK}" stroke-width="8"/>', 960, 700, 1, W(c, "2028", t0) - 0.2, "pop")


# 662.0 "and the first match targeted for the 2031-32 season,"
def timeline_b(c, sh, t0, t1):
    bg(sh, "paper")
    sh.add(f'<line x1="200" y1="700" x2="1720" y2="700" {p.S} stroke-width="8"/>')
    for k, (yr, lb) in enumerate((("2026", "PLANS"), ("2028", "BUILD"), ("2031–32", "FIRST MATCH"))):
        x = 360 + k * 600
        sh.add(f'<circle cx="{x}" cy="700" r="18" fill="{INK}"/>' + p._t(yr, x, 790, 52, INK) + p._t(lb, x, 850, 34, INK2))
    c.item(sh, Y.new_stadium(1100, "#2E4766"), 1560, 620, 0.32, W(c, "first", t0), "up")
    c.item(sh, p.football(30), 1560, 470, 1, W(c, "first", t0) + 0.4, "pop")
    c.item(sh, f'<circle r="34" fill="none" stroke="{BRICK}" stroke-width="8"/>', 1560, 700, 1, W(c, "first", t0) + 0.2, "pop")


# 666.5 "subject to approvals."
def approvals(c, sh, t0, t1):
    bg(sh, "desk")
    for k in range(4):
        c.item(sh, f'<rect x="-200" y="-260" width="400" height="520" rx="8" fill="{WHITE}" {p.S}/>', 820 + k * 30, 540 - k * 20, 1, None)
    c.item(sh, Y.signboard("PENDING APPROVAL", size=40, color=MUSTARD), 900, 520, 1, t0 + 0.1, "stamp", rot=-6)


# 669.2 "For about 90 minutes, these two clubs are supposed to dislike everything about each other."
def ninety_minutes(c, sh, t0, t1):
    sh.add(f'<rect x="0" y="0" width="960" height="1080" fill="#C0453C"/><rect x="960" y="0" width="960" height="1080" fill="#2F5D9E"/>'
           f'<rect x="0" y="0" width="1920" height="1080" fill="{CREAM}" opacity=".55"/>')
    m = char(c, sh, 600, 1010, 1.3, C.fan("milan", hair="short"), face=1, pose="fistup", mouth="open", brows="angry", t0=t0, t1=t1, seed=13)
    i = char(c, sh, 1320, 1010, 1.3, C.fan("inter", hair="side"), face=-1, pose="fistup", mouth="open", brows="angry", t0=t0, t1=t1, seed=14)
    c.item(sh, Y.stopwatch(110), 960, 260, 1, t0 + 0.05, "pop")
    c.handwrite(sh, t0 + 0.4, "90'", 900, 470, 100, INK, d=0.4, sfx=None)
    c.item(sh, logo("milan", 0, 0, 120), 300, 240, 1, t0 + 0.2, "pop")
    c.item(sh, logo("inter", 0, 0, 120), 1620, 240, 1, t0 + 0.3, "pop")
    td = W(c, "dislike", t0)
    m.pose(td, "angry").mouth(td, "frown").jump(td + 0.1, 20)
    i.pose(td + 0.15, "angry").mouth(td + 0.15, "frown").jump(td + 0.25, 20)
    label(c, sh, W(c, "everything", t0), "RIVALS", 960, 640, "red", 50)


# 674.9 "For the rest of the week, they have a rather interesting business problem in common."
def rest_of_week(c, sh, t0, t1):
    back, front = X.boardroom(p._t("MON TUE WED THU FRI", 0, 10, 40, INK2))
    sh.add(back)
    em = seated(c, sh, 760, MILAN_EXEC, face=1, t0=t0, t1=t1, seed=15)
    ei = seated(c, sh, 1160, INTER_EXEC, face=-1, t0=t0, t1=t1, seed=16)
    sh.add(front)
    c.item(sh, Y.old_stadium(260, weeds=False), 960, 704, 1, W(c, "problem", t0) - 0.2, "pop")
    em.nod(W(c, "common.", t0), 2)
    ei.nod(W(c, "common.", t0), 2)
    label(c, sh, W(c, "business", t0), "A SHARED PROBLEM", 960, 100, "card", 44)


# 679.6 "And solving it together makes a lot more financial sense than solving it separately."
def together_cheaper(c, sh, t0, t1):
    bg(sh, "paper")
    c.item(sh, Y.new_stadium(1100, "#C0453C"), 420, 620, 0.32, W(c, "separately.", t0) - 0.6, "pop")
    c.item(sh, Y.new_stadium(1100, "#2F5D9E"), 760, 620, 0.32, W(c, "separately.", t0) - 0.5, "pop")
    c.item(sh, Y.price_tag("€€€€"), 590, 820, 1.2, W(c, "separately.", t0) - 0.3, "pop")
    c.item(sh, Y.new_stadium(1100, "#2E4766"), 1400, 620, 0.5, W(c, "together", t0), "pop")
    c.item(sh, Y.price_tag("€€", MONEY), 1400, 820, 1.2, W(c, "financial", t0), "pop")
    label(c, sh, W(c, "together", t0), "TOGETHER", 1400, 280, "tag", 46)
    label(c, sh, W(c, "separately.", t0) - 0.4, "SEPARATELY", 590, 280, "red", 46)


# 684.8 "The most revealing thing about their new stadium is that it already has a commercial name"
def commercial_name(c, sh, t0, t1):
    bg(sh, "sky", skyline="milan")
    c.item(sh, Y.new_stadium(1200, "#2E4766"), 960, 920, 1, None)
    sign = c.item(sh, f'<rect x="-320" y="-46" width="640" height="92" rx="12" fill="{WHITE}" {p.S}/>' + p._t("GENERALI STADIUM", 0, 18, 50, INK)
                  + f'<line x1="-200" y1="-46" x2="-200" y2="-400" stroke="{INK}" stroke-width="4"/><line x1="200" y1="-46" x2="200" y2="-400" stroke="{INK}" stroke-width="4"/>', 960, 300, 1, None, bleed=True)
    c.tween(sign, W(c, "commercial", t0) - 0.4, 1.0, "translate(0 -400) scale(1)", "translate(0 220) scale(1)", "power2.out")


# 689.3 "before either team has kicked a ball inside it."
def no_ball_kicked(c, sh, t0, t1):
    sh.add(X.pitch_scene(stands=True))
    c.item(sh, p.football(40), 960, 860, 1, None)
    c.item(sh, Y.signboard("GENERALI STADIUM", size=36), 960, 160, 1, None)
    c.item(sh, p.question(120), 1100, 720, 1, W(c, "kicked", t0), "pop")


# 693.3 "So why is this happening now, after decades of delays?"
def decades_delays(c, sh, t0, t1):
    bg(sh, "desk")
    for k in range(6):
        c.item(sh, f'<rect x="-220" y="-150" width="440" height="300" rx="6" fill="#E8DCC0" {p.S} stroke-width="4"/>' + p._t("STADIUM PLAN", 0, 10, 36, INK2),
               760 + (k % 2) * 30, 640 - k * 60, 1, t0 + 0.1 + k * 0.15, "down")
    c.item(sh, p.question(160), 1500, 400, 1, W(c, "now,", t0), "pop")
    c.handwrite(sh, W(c, "decades", t0), "decades of delays", 1180, 900, 76, BRICK, d=0.8, sfx=None)


# 697.8 "Partly because of a deadline."
def deadline(c, sh, t0, t1):
    bg(sh, "wall")
    sw = c.item(sh, Y.stopwatch(220), 960, 560, 1, t0 + 0.05, "pop", sfx="click")
    label(c, sh, W(c, "deadline.", t0) - 0.2, "A DEADLINE", 960, 180, "red", 56)


# 700.0 "Italy is co-hosting Euro 2032 with Türkiye"
def euro_2032(c, sh, t0, t1):
    g = project({"projection": "mercator", "fit": {"points": [[5, 48], [45, 35]], "pad": 60}, "land": True, "countries": ["Italy", "Turkey"]})
    sh.add(f'<path d="{g["paths"]["__land"]}" fill="#E4D8B8" stroke="{INK2}" stroke-width="2.5"/>')
    c.item(sh, f'<path d="{g["paths"]["Italy"]}" fill="{MONEY}" {p.S} stroke-width="4"/>', 0, 0, 1, W(c, "Italy", t0), "fade")
    c.item(sh, f'<path d="{g["paths"]["Turkey"]}" fill="{BRICK}" {p.S} stroke-width="4"/>', 0, 0, 1, W(c, "Türkiye", t0) - 0.1, "fade")
    lg = L("euro2032")
    euro = X.logo(lg, 0, 0, 150) if lg else (f'<rect x="-220" y="-70" width="440" height="140" rx="16" fill="{WHITE}" {p.S}/>' + p._t("EURO 2032", 0, 22, 64, INK))
    c.item(sh, euro, 960, 140, 1, W(c, "Euro", t0), "pop")


# 704.0 "and needs five stadiums that meet UEFA's standards."
def five_slots(c, sh, t0, t1):
    bg(sh, "paper")
    for k in range(5):
        x = 360 + k * 300
        c.item(sh, f'<rect x="-120" y="-120" width="240" height="240" rx="16" fill="none" stroke="{INK}" stroke-width="5" stroke-dasharray="16 12"/>', x, 520, 1, t0 + 0.05 + k * 0.1, "fade")
        c.item(sh, Y.new_stadium(1100, "#2E4766"), x, 580, 0.18, W(c, "five", t0) + 0.2 + k * 0.15, "pop")
    lg = L("uefa")
    c.item(sh, X.logo(lg, 0, 0, 90) if lg else Y.signboard("UEFA STANDARDS", size=36), 960, 820, 1, W(c, "UEFA's", t0), "pop")
    c.handwrite(sh, W(c, "five", t0), "5 stadiums", 760, 220, 96, INK, d=0.6)


# 707.7 "In September 2026, the federation sent UEFA files for 14 stadiums across 13 cities,"
def fourteen_files(c, sh, t0, t1):
    bg(sh, "wall")
    off = char(c, sh, 360, 1000, 1.25, C.official(hair="side"), face=1, pose="hold", mouth="smile", t0=t0, t1=t1, seed=17)
    tf = W(c, "files", t0) - 0.2
    for k in range(14):
        c.item(sh, Y.folder(), 760 + (k % 7) * 150, 520 + (k // 7) * 180, 0.9, tf + k * 0.07, "pop")
    c.handwrite(sh, W(c, "14", t0), "14 stadiums · 13 cities", 760, 900, 80, INK, d=0.9, sfx=None)
    lg = L("figc")
    if lg:
        c.item(sh, X.logo(lg, 0, 0, 100), 360, 320, 1, t0 + 0.1, "pop")


# 713.9 "and it wants projects approved, financed and ready to build by March 2027."
def checklist_2027(c, sh, t0, t1):
    bg(sh, "desk")
    c.item(sh, f'<rect x="-420" y="-320" width="840" height="640" rx="12" fill="{WHITE}" {p.S}/>', 760, 540, 1, None)
    for k, (txt, word) in enumerate((("Approved", "approved,"), ("Financed", "financed"), ("Ready to build", "ready"))):
        y = 360 + k * 150
        c.handwrite(sh, W(c, word, t0), txt, 520, y + 30, 84, INK, d=0.5, pencil=k == 0, sfx=None, surface="cream")
        c.item(sh, f'<rect x="-34" y="-34" width="68" height="68" rx="8" fill="none" stroke="{INK}" stroke-width="5"/>', 440, y, 1, W(c, word, t0) - 0.1, "pop")
        c.item(sh, f'<path d="M-22 0 L-6 18 L26 -22" fill="none" stroke="{MONEY}" stroke-width="10" stroke-linecap="round" stroke-linejoin="round"/>', 440, y, 1, W(c, word, t0) + 0.5, "pop")
    cal = (f'<rect x="-150" y="-160" width="300" height="300" rx="18" fill="{CREAM}" {p.S}/><rect x="-150" y="-160" width="300" height="80" rx="18" fill="{BRICK}" {p.S}/>'
           + p._t("MARCH", 0, -105, 40, WHITE) + p._t("2027", 0, 60, 96, INK))
    c.item(sh, cal, 1500, 520, 1, W(c, "March", t0) - 0.1, "pop")


# 721.4 "And there are finally serious projects on the table."
def projects_table(c, sh, t0, t1):
    bg(sh, "desk")
    for k in range(3):
        bp = p.blueprint(520, 340) + f'<g>{p.stadium_plan(360, f"pt{k}", 3000)}</g>'
        c.item(sh, bp, 460 + k * 500, 520 + (k % 2) * 80, 1, t0 + 0.1 + k * 0.25, "down", rot=-4 + k * 4)
    label(c, sh, W(c, "serious", t0), "SERIOUS PROJECTS", 960, 130, "tag", 48)


# 724.9 "Roma's long-delayed new stadium cleared a key approval in September 2026."
def roma_approval(c, sh, t0, t1):
    bg(sh, "desk")
    c.item(sh, p.blueprint(900, 560) + f'<g>{p.stadium_plan(600, "rp", 4000)}</g>', 860, 560, 1, None)
    c.item(sh, logo("roma", 0, 0, 170), 1520, 300, 1, t0 + 0.05, "pop")
    c.item(sh, Y.signboard("APPROVED", size=44, color=MONEY, ink=WHITE), 1100, 720, 1, W(c, "approval", t0) - 0.1, "stamp", rot=-8, sfx="stamp")
    c.handwrite(sh, W(c, "September", t0), "Sept 2026", 1400, 900, 80, INK, d=0.5, sfx=None)


# 730.8 "And according to the Italian Football Federation, there are now 32 proposed stadium projects across Italy,"
def projects_32(c, sh, t0, t1):
    bg(sh, "paper")
    c.item(sh, Y.flag_it(120, 80), 220, 160, 1, t0 + 0.05, "pop")
    lg = L("figc")
    if lg:
        c.item(sh, X.logo(lg, 0, 0, 120), 960, 200, 1, t0 + 0.2, "pop")
    label(c, sh, t0 + 0.5, "PROPOSED STADIUM PROJECTS", 960, 330, "tag", 44)
    tp = W(c, "32", t0) - 0.3
    for k in range(32):
        r, cc = divmod(k, 8)
        c.item(sh, p.blueprint(110, 70), 470 + cc * 140, 460 + r * 105, 1, tp + k * 0.04, "pop")
    c.handwrite(sh, W(c, "32", t0) + 0.5, "32 proposed projects", 600, 950, 84, INK, d=0.8, sfx=None)


# 736.9 "representing around €6 billion in potential investment."
def six_billion(c, sh, t0, t1):
    bg(sh, "paper")
    bag = f'<g opacity=".9">{p.money_bag("€")}</g>'
    c.item(sh, f'<circle r="260" fill="none" stroke="{INK}" stroke-width="6" stroke-dasharray="18 14"/>', 960, 560, 1, t0 + 0.05, "fade")
    c.item(sh, bag, 960, 660, 1.4, t0 + 0.2, "pop")
    c.handwrite(sh, W(c, "€6", t0), "€6 billion (potential)", 560, 950, 84, BRICK, d=0.9)


# 742.6 "That isn't money in the bank."
def not_in_bank(c, sh, t0, t1):
    bg(sh, "wall")
    c.item(sh, Y.vault(), 760, 520, 0.8, None)
    c.item(sh, f'<circle r="200" fill="#2A3B44"/>' + p._t("EMPTY", 0, 20, 60, CREAM), 760, 520, 1, t0 + 0.3, "pop")
    h = char(c, sh, 1440, 1000, 1.3, HOST, face=-1, pose="shrug", mouth="flat", t0=t0, t1=t1, seed=18)


# 744.6 "But Euro 2032 is creating a sense of urgency"
def urgency(c, sh, t0, t1):
    bg(sh, "sky", skyline="generic")
    c.item(sh, Y.stopwatch(150), 1440, 380, 1, t0 + 0.05, "pop")
    dozer = (f'<rect x="-200" y="-160" width="300" height="140" rx="14" fill="{MUSTARD}" {p.S}/><rect x="-120" y="-240" width="140" height="90" rx="8" fill="{MUSTARD}" {p.S}/>'
             f'<rect x="100" y="-120" width="140" height="120" rx="6" fill="{INK2}" {p.S}/>'
             + "".join(f'<circle cx="{x}" cy="-10" r="42" fill="#22282C" {p.S} stroke-width="4"/>' for x in (-140, 20)))
    dz = c.item(sh, dozer, 300, 940, 1.1, None)
    c.tween(dz, t0 + 0.2, t1 - t0 - 0.3, "translate(0 0) scale(1.1)", "translate(500 0) scale(1.1)", "power1.inOut")
    label(c, sh, W(c, "urgency", t0), "URGENCY", 1440, 640, "red", 52)


# 748.0 "around a problem Italian football has spent decades trying to solve."
def decades_problem(c, sh, t0, t1):
    bg(sh, "sky", sky="#D7DCCF", ground="#B8AC8A")
    c.item(sh, Y.old_stadium(1000), 960, 900, 1, None)
    for k in range(4):
        c.item(sh, f'<rect x="-80" y="-60" width="160" height="120" rx="4" fill="#E8DCC0" {p.S} stroke-width="4"/>' + p._t(str(1990 + k * 10), 0, 12, 34, INK2),
               420 + k * 360, 220, 1, t0 + 0.1 + k * 0.25, "pop", rot=-6 + k * 4)


# 753.3 "The interesting thing about Euro 2032 is that Italy might benefit from it"
def final_whistle(c, sh, t0, t1):
    sh.add(X.pitch_scene(night=True))
    for k in range(14):
        conf = f'<rect x="-8" y="-14" width="16" height="28" rx="3" fill="{[MUSTARD, SKY, BRICK, MONEY][k % 4]}"/>'
        c.item(sh, conf, 200 + k * 120, 200 + (k % 3) * 70, 1, t0 + 0.1 + k * 0.05, "drop", rot=k * 25)
    lg = L("euro2032")
    c.item(sh, X.logo(lg, 0, 0, 140) if lg else Y.signboard("EURO 2032", size=50), 960, 620, 1, t0 + 0.2, "pop")


# 757.2 "long after the last match has been played."
def after_tournament(c, sh, t0, t1):
    bg(sh, "sky", skyline="generic")
    c.item(sh, Y.new_stadium(1100, "#2E4766"), 960, 880, 1, None)
    for k, lk in enumerate((C.fan("roma", hair="short"), C.casual(MUSTARD, hair="bun"), C.fan("milan", hair="side"), C.casual("#7FA6A0", hair="curly"))):
        ch = Char(c, -100 - k * 160, 1020, 0.8, face=1, pose="rest", mouth="grin", **lk)
        sh.add(ch.svg())
        ch.walk(t0 + 0.1 + k * 0.12, t1, 600 + k * 170)
    c.handwrite(sh, W(c, "long", t0), "years later", 1300, 220, 80, INK, d=0.6, sfx=None)


# 761.2 "Because the most valuable thing the tournament leaves behind may not be a trophy."
def not_trophy(c, sh, t0, t1):
    sh.add(f'<rect x="0" y="0" width="1920" height="1080" fill="#2A3B44"/>')
    spot = c.uid("sp2")
    sh.add(f'<g transform="translate(960 0)"><g id="{spot}" opacity="1"><path d="M-80 0 L80 0 L360 1000 L-360 1000 Z" fill="#F3DE8A" opacity=".35"/></g></g>')
    c.item(sh, Y.trophy("big"), 960, 880, 1.4, None)
    c.tw(f'tl.to("#{spot}",{{opacity:0.15,duration:0.8}},{W(c, "trophy.", t0) - 0.5:.3f});')
    c.mark(W(c, "trophy.", t0))
    c.item(sh, p.question(120), 1240, 420, 1, W(c, "trophy.", t0), "pop")


# 766.0 "It may be the buildings."
def the_buildings(c, sh, t0, t1):
    bg(sh, "sky", skyline="milan")
    for k, col in enumerate(("#2E4766", "#8E2A35", "#22282C")):
        c.item(sh, Y.new_stadium(1100, col), 420 + k * 540, 900, 0.45, t0 + 0.05 + k * 0.2, "up")
    label(c, sh, W(c, "buildings.", t0), "THE BUILDINGS", 960, 160, "card", 56)
