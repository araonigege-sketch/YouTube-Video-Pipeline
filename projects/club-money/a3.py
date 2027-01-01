"""Part 3: the same match, ten times the price; seats sold before they exist."""
from clubs import *


# "So clubs found another answer."
def rope(c, sh, t0, t1):
    bg(sh, "wall")
    sh.add(g(door_(360, 620, "#6B2F3A"), 1180, 800) + rect(960, 130, 440, 74, GOLD, 5, 8) + T("LOUNGE", 1180, 184, 50))
    sh.add(velvet(820, 1540, 980))
    a = char(c, sh, 480, 1010, 1.45, YOU, 1, "rest", "smile", t0, t1, 3)
    a.pose(t0 + .4, "present")


# "Instead of selling more seats, they started selling different experiences."
def different(c, sh, t0, t1):
    bg(sh, "wall")
    td = W(c, "different", t0)
    sh.add(rect(120, 200, 800, 640, "#DCE3E3", 6, 10))
    for r_ in range(3):
        sh.add(g(seats_row(6, 122, INK2, 1.05), 520, 400 + r_ * 200))
    c.item(sh, rect(-400, -320, 800, 640, "#F0DDB6", 6, 10), 1400, 520, 1, None)
    for k, (svg, x, y) in enumerate(((vseat("#6B2F3A", 1.45), 1180, 830), (dinner(0, 0, 1.3), 1440, 830), (lamp_(1.0), 1660, 830))):
        c.item(sh, svg, x, y, 1, td - .2 + k * .3, "up")


def lamp_(s=1.0):
    return g(rect(-5, -300, 10, 300, DARKWOOD, 4) + path("M-60 -300 L-36 -390 H36 L60 -300 Z", MUSTARD) + rect(-44, -10, 88, 12, DARKWOOD, 4, 5), s=s)


# "Someone paying £40 gets a plastic seat and a decent view."
def plastic(c, sh, t0, t1):
    PL.pitch(sh, False, "", "#5E8F93")
    sh.add(rect(0, 900, 1920, 180, "#AEB9BC", 6))
    for x in (260, 640, 1280, 1660):
        sh.add(g(fold(INK2, 2.1), x, 1000))
    sh.add(g(fold(INK2, 2.1), 960, 1000))
    a = seated(c, sh, FAN_GR, 960, 880, 1.3, t0, t1, 1066, 4, 0, "hold", "smile", INK2)
    x, y = hand_xy(960, 880 + 178 * 1.3, 1.3, "hold")
    c.item(sh, g(path("M-50 -4 L-38 -44 H38 L50 -4 Z", "#D9A25A") + path("M-44 -44 Q0 -74 44 -44 Z", "#C98B45")), 960, y + 8, 1, None)
    printed(c, sh, t0 + .1, "£40", 300, 200, 78, "card")
    i = c.item(sh, p.football(26), 300, 720, 1, None)
    slide(c, i, t0 + 1.9, 1.7, 0, 0, 1500, -60, ease="sine.inOut")
    a.look_at(t0 + 2.0, -1, 0)
    a.look_at(t0 + 3.0, 1, 0)


# "Someone paying £400 gets a better seat, a private lounge, food, drinks"
def lounge400(c, sh, t0, t1):
    lounge(sh, False, None, "#6B2F3A")
    sh.add(g(vseat("#6B2F3A", 2.1), 760, 1030))
    a = seated(c, sh, CLIENT, 760, 850, 1.3, t0, t1, 1050, 2, 1, "rest", "smile", "#6B2F3A")
    tf = W(c, "food,", t0)
    sh.add(round_table(1180, 850, 380))
    b = char(c, sh, 1700, 1040, 1.3, WAITER, -1, "hold", "smile", t0, t1, 5)
    b.enter(W(c, "private", t0), "right")
    c.item(sh, dinner(0, 0, 1.2), 1150, 850, 1, tf - .15, "down")
    printed(c, sh, t0 + .1, "£400", 330, 660, 78, "pill")


# "drinks and somewhere to entertain clients."
def clients(c, sh, t0, t1):
    bg(sh, "wall")
    a = char(c, sh, 620, 1010, 1.4, CLIENT, 1, "holdup", "smile", t0, t1, 2)
    b = char(c, sh, 1300, 1010, 1.4, CLIENT2, -1, "holdup", "smile", t0, t1, 3)
    for x, f in ((620, 1), (1300, -1)):
        hx, hy = hand_xy(620, 1010, 1.4, "holdup")
        hx = hx if f > 0 else 1920 - hx
        c.item(sh, g(path("M-20 -84 H20 Q18 -36 0 -30 Q-18 -36 -20 -84 Z", "#F3DFA9", 5) + line(0, -30, 0, 16, INK, 6) + line(-16, 16, 16, 16, INK, 6)), hx, hy - 10, 1.25, None)
    a.nod(t0 + 1.0)
    c.item(sh, p.handshake_burst() if False else g("".join(line(30 * math.cos(k), 30 * math.sin(k), 62 * math.cos(k), 62 * math.sin(k), MUSTARD, 8) for k in (0, .785, 1.57, 2.356, 3.14, 3.93, 4.71, 5.5))), 960, 300, 1, t0 + .5, "pop")


# "Both watch exactly the same match."
def same(c, sh, t0, t1):
    PL.pitch(sh, False, "", "#5E8F93")
    sh.add(rect(0, 950, 1920, 130, "#DCE3E3", 6) + rect(950, 950, 20, 130, INK, 0))
    a = char(c, sh, 480, 1350, 1.35, FAN_GR, 1, "rest", "smile", t0, t1, 4)
    b = char(c, sh, 1440, 1350, 1.35, CLIENT, -1, "rest", "smile", t0, t1, 2)
    i = c.item(sh, p.football(44), 960, 560, 1, None)
    slide(c, i, t0, max(1.4, t1 - t0 - .2), -520, 110, 520, 110, ease="sine.inOut")
    for q in (a, b):
        q.look_at(t0, -1, -.3)
        q.look_at(t0 + 1.1, 1, -.3, .5)


# "One brings in ten times as much revenue."
def tentimes(c, sh, t0, t1):
    bg(sh)
    tt = W(c, "ten times", t0)
    sh.add(rect(260, 900, 1400, 12, INK, 0, 6))
    c.item(sh, g(fold(INK2, 1.3), 0, 0), 560, 1030 if False else 896, 1, None)
    c.item(sh, g(vseat("#6B2F3A", .95), 0, 0), 1330, 896, 1, None)
    c.item(sh, bundle(1, 200), 560, 690, 1, t0 + .15, "pop")
    for k in range(10):
        c.item(sh, bundle(1, 200), 1330, 660 - k * 40, 1, tt - .6 + k * .09, "down", .3)
    pen(c, sh, tt - .05, "× 10", 950, 440, 200, INK, sfx="scribble")


# "That’s why modern stadiums devote so much space to hospitality."
def devote(c, sh, t0, t1):
    bg(sh, "desk")
    c.item(sh, p.blueprint(1480, 860), 960, 540, 1, None)
    for k, (rx, ry) in enumerate(((600, 340), (490, 268), (380, 196))):
        sh.add(f'<ellipse cx="960" cy="540" rx="{rx}" ry="{ry}" fill="none" stroke="{WHITE}" stroke-width="5"/>')
    sh.add(rect(740, 440, 440, 200, "none", 0) + f'<rect x="740" y="440" width="440" height="200" fill="#7FB07A" stroke="{WHITE}" stroke-width="5"/>' + line(960, 440, 960, 640, WHITE, 4))
    th = W(c, "so much", t0)
    i = c.uid("rg")
    sh.add(f'<ellipse id="{i}" cx="960" cy="540" rx="435" ry="232" fill="none" stroke="{GOLD}" stroke-width="62" pathLength="100" stroke-dasharray="100 100" stroke-dashoffset="100" opacity=".95"/>')
    c.tw(f'tl.set("#{i}",{{attr:{{"stroke-dashoffset":100}}}},{sh.t0:.3f});tl.fromTo("#{i}",{{attr:{{"stroke-dashoffset":100}}}},{{attr:{{"stroke-dashoffset":0}},duration:1.5,ease:"power1.inOut",immediateRender:false}},{t0 + .5:.3f});')
    c.mark(t0 + .5)
    printed(c, sh, W(c, "hospitality", t0) - .2, "HOSPITALITY", 960, 950 if False else 205, 46, "pill")


# "Earning more from each customer can be worth more than finding new ones."
def eachcust(c, sh, t0, t1):
    bg(sh, "wall")
    a = char(c, sh, 520, 1010, 1.4, FAN_CL, 1, "rest", "smile", t0, t1, 2)
    sh.add(desk(1200, 760, 1060, "#8A5F3C", "#C79B6B"))
    for k, (svg, x) in enumerate(((g(ticket("", 170, 96, MUSTARD), 0, -52, 1, -5), 800), (burger(1.0), 1000), (pint(1.1), 1170), (g(scarfroll(), 0, -44), 1360), (g(shirt(INK2, "", .9), 0, -92), 1580))):
        c.item(sh, svg, x, 758, 1, t0 + .1 + k * .42, "down")
    a.feel(t0 + 2, "happy")


def scarfroll(col=WXR):
    return rect(-90, -40, 180, 80, col, 5, 30) + rect(-46, -40, 30, 80, WHITE, 0) + rect(18, -40, 30, 80, WHITE, 0) + "".join(line(92, -28 + k * 14, 116, -30 + k * 15, col, 6) for k in range(5))


# "Some clubs have started selling the future, too."
def future(c, sh, t0, t1):
    bg(sh, "wall")
    c.item(sh, rect(-240, -40, 480, 200, CREAM, 6, 8) + rect(-270, -66, 540, 40, DARKWOOD, 6, 8), 1180, 920, 1, None)
    q = g(vseat("none", 1.7, False)).replace(DARKWOOD, "none").replace(INK2, "none")
    c.item(sh, f'<g stroke-dasharray="16 13">{q}</g>', 1180, 852, 1, None)
    c.item(sh, g(sign("SOLD", 220, 92, RED, WHITE, 56)), 1390, 480, 1, W(c, "future", t0) - .1, "pop", rot=8)
    a = char(c, sh, 560, 1010, 1.45, BEX, 1, "rest", "smile", t0, t1, 3)
    a.pose(t0 + .3, "present")


# "In December 2024, Barcelona agreed deals worth €100 million for long-term licences"
def barca100(c, sh, t0, t1):
    bg(sh, "desk")
    cheque(c, sh, t0, "FC BARCELONA", "100,000,000", 960, 560, 1.15, "LONG-TERM SEAT LICENCES", "", W(c, "€100", t0) - .1, None, cur="€", words="One hundred million euros")
    printed(c, sh, t0 + .15, "DECEMBER 2024", 320, 170, 50, "pill")
    c.item(sh, badge("barcelona", 120), 1660, 180, 1, t0 + 1.6, "pop")


# "covering 475 VIP seats at the rebuilt Camp Nou,"
def vip475(c, sh, t0, t1):
    sky_scene(sh, 850)
    c.item(sh, campnou(1.15, True), 960, 860, 1, None)
    tv_ = W(c, "475", t0)
    for k in range(5):
        c.item(sh, vseat(GRANA, .62), 640 + k * 160, 1010, 1, t0 + .15 + k * .3, "pop")
    printed(c, sh, tv_ - .05, "475 VIP SEATS", 960, 190, 58, "card")
    c.item(sh, badge("barcelona", 120), 300, 210, 1, W(c, "Camp Nou", t0) - .1, "pop")


# "lasting up to 30 years,"
def thirty(c, sh, t0, t1):
    bg(sh, "desk")
    c.item(sh, rect(-430, -280, 860, 560, CREAM, 6, 10) + rect(-406, -256, 812, 512, "none", 4, 6) + T("SEAT LICENCE", 0, -130, 62) + T("UP TO", 0, 0, 50, INK2) + T("30 YEARS", 0, 120, 120), 960, 540, 1, None, rot=-2)
    c.item(sh, hourglass(.85), 1560, 720, 1, t0 + .3, "right")


# "before those seats had even been built."
def beforebuilt(c, sh, t0, t1):
    PL.building_site(sh)
    sh.add(g(tower_crane(760, 1.0), 1500, 950))
    sh.add(g(scaffold(560, 400), 420, 950))
    sh.add(g(vseat(GRANA, 1.9), 960, 1010))
    a = seated(c, sh, VIP, 960, 850, 1.3, t0, t1, 1030, 3, 0, "rest", "smile", GRANA)
    sh.add(g(hardhat(1.2), 960, 850 + (178 - 438) * 1.3))
    a.look_at(t0 + .6, 1, -.3)
    a.look_at(t0 + 1.7, -1, -.3)


# "Add season tickets, which give clubs predictable income before a ball is kicked,"
def season(c, sh, t0, t1):
    bg(sh, "grass", horizon=640)
    sh.add(f'<ellipse cx="960" cy="880" rx="420" ry="120" fill="none" stroke="{WHITE}" stroke-width="8"/>' + line(0, 880, 1920, 880, WHITE, 8) + g(p.football(58), 960, 852))
    for k in range(7):
        c.item(sh, bankcard(.62, (INK2, WXR, BLAU, MUSTARD, "#6B2F3A", MONEY, INK2)[k]), 300 + k * 220, 330 + (k % 2) * 60, 1, t0 + .1 + k * .22, "down", rot=(-7, 4, -3, 6, -5, 3, 8)[k])
    printed(c, sh, W(c, "predictable", t0) - .2, "PAID BEFORE KICK-OFF", 960, 560, 48, "tag")


# "plus food, drink, tours, museums and concerts,"
def extras(c, sh, t0, t1):
    bg(sh, "wall")
    sh.add(rect(140, 700, 1640, 34, DARKWOOD, 5, 6))
    its = (("food,", burger(1.35), 300), ("drink,", pint(1.5), 610), ("tours,", g(hardcam(), 0, -74), 930), ("museums", g(cup(1.25), 0, 0), 1270), ("concerts,", guitar(.95, BRICK), 1600))
    for k, (w_, svg, x) in enumerate(its):
        c.item(sh, svg, x, 698 if k != 4 else 606, 1, None if k == 0 else W(c, w_, t0) - .15, "down")


def hardcam():
    """A visitor's camera."""
    return rect(-90, -56, 180, 124, BLACK, 5, 14) + rect(-40, -84, 80, 32, BLACK, 5, 6) + circ(0, 8, 44, STEEL) + circ(0, 8, 24, GLASS) + rect(50, -42, 26, 18, GOLD, 3, 3)


# "and the stadium becomes a business of its own."
def ownbiz(c, sh, t0, t1):
    evening(sh)
    c.item(sh, p.stadium(1180, roof=INK2), 960, 880, 1, None)
    for k, (txt, x) in enumerate((("TOURS", 330), ("RESTAURANT", 960), ("MUSEUM", 1590))):
        c.item(sh, sign(txt, 330, 84, MUSTARD, INK, 42, 130), x, 830, 1, t0 + .15 + k * .3, "up")


# "for long-term licences"
def longterm(c, sh, t0, t1):
    bg(sh, "wall")
    c.item(sh, vseat(GRANA, 1.6), 760, 960, 1, None)
    c.item(sh, rect(-250, -170, 500, 340, WHITE, 6, 8) + T("LICENCE", 0, -70, 84) + rect(-180, -30, 360, 16, INK2, 0, 8, .4) + rect(-180, 10, 300, 16, INK2, 0, 8, .4) + circ(150, 100, 44, GRANA, 5), 1340, 560, 1, t0 + .15, "drop", rot=3)
    printed(c, sh, t0 + .5, "LONG-TERM", 1340, 800, 52, "tag")
