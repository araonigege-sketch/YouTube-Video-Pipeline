"""Part 14: running your own shop, and selling the name far beyond shirts."""
from clubs import *


# "Some clubs have gone further and taken retail into their own hands."
def shutter(c, sh, t0, t1):
    sky_scene(sh, 880)
    sh.add(rect(520, 200, 1000, 682, "#DABBA3", 7) + rect(480, 170, 1080, 120, INK2, 7, 8) + T("CLUB SHOP", 1020, 256, 88, CREAM) + rect(620, 350, 800, 532, "#F6E7B0", 6) + line(660, 440, 1380, 440, STEEL2, 10) + "".join(g(shirt((WXR, WHITE, INK2, MUSTARD)[k], "", 1.0), 760 + k * 175, 540) for k in range(4)) + "".join(g(p.football(44), 720 + k * 150, 830) for k in range(5)))
    i = c.item(sh, f'<g>' + rect(620, 350, 800, 532, STEEL, 6) + "".join(line(624, 350 + k * 44, 1416, 350 + k * 44, INK2, 4, .6) for k in range(1, 12)) + "</g>", 0, 0, 1, None)
    c.tween(i, t0 + .6, 1.6, "translate(0 0) scale(1 1)", "translate(0 322) scale(1 .08)", "power2.inOut")
    a = char(c, sh, 330, 1010, 1.25, YOU, 1, "present", "smile", t0, t1, 2)
    a.pose(t0 + .6, "holdup")
    a.feel(t0 + 2.3, "happy")


# "Barcelona regained control of its global retail and online business,"
def barcakeys(c, sh, t0, t1):
    bg(sh, "wall")
    a = char(c, sh, 1280, 1010, 1.4, {**INV3, "pin": GRANA}, -1, "holdup", "smile", t0, t1, 2)
    c.item(sh, badge("barcelona", 300), 560, 430, 1, None)
    hx, hy = hand_xy(1280, 1010, 1.4, "holdup")
    c.item(sh, key(1.3), 2 * 1280 - hx - 20, hy - 30, 1, t0 + .3, "pop", rot=180)
    for k, n in enumerate(("SHOPS", "ONLINE")):
        printed(c, sh, W(c, ("retail", "online")[k], t0) - .1, n, 430 + k * 260, 700, 50, "tag")


# "and in the 2024 to 25 season its merchandising revenue reached €170 million,"
def m170(c, sh, t0, t1):
    bg(sh, "desk")
    c.item(sh, receipt_(520, 860), 620, 520, 1, None, rot=-3)
    c.item(sh, badge("barcelona", 110), 620, 210, 1, None)
    c.item(sh, rect(-360, -190, 720, 380, CREAM, 6, 6), 1370, 560, 1, None, rot=2)
    printed(c, sh, W(c, "merchandising", t0) - .1, "MERCHANDISING", 1370, 290, 54, "tag")
    pen(c, sh, W(c, "€170", t0) - .1, "€170m", 1370, 620, 190, INK, surface="cream", sfx="scribble")


def receipt_(w, h):
    z = "".join(f"l{w / 20} 22 l{w / 20} -22 " for _ in range(10))
    n = ("SHIRTS", "SCARVES", "BALLS", "CAPS")
    return path(f"M{-w / 2} {h / 2} V{-h / 2} H{w / 2} V{h / 2} " + "".join(f"l{-w / 20} 22 l{-w / 20} -22 " for _ in range(10)) + "Z", WHITE, 6) + "".join(T(n[k], -w / 2 + 50, -110 + k * 110, 50, anchor="start") + rect(w / 2 - 190, -140 + k * 110, 140, 20, INK2, 0, 8, .4) for k in range(4)) + line(-w / 2 + 50, 290, w / 2 - 50, 290, INK, 5)


# "with online sales in more than 170 countries."
def parcels(c, sh, t0, t1):
    ct = ("new_york", "sao", "lagos", "mumbai", "tokyo", "sydney", "perth", "lima", "istanbul", "johannesburg") if "johannesburg" in CITY else ("new_york", "sao", "lagos", "mumbai", "tokyo", "sydney", "perth", "lima", "istanbul")
    g_ = world_map(c, sh, {"Spain": "#D9A6B2"}, [("barcelona", a) for a in ct])
    for k, a in enumerate(ct):
        route(c, sh, g_, f"barcelona-{a}", t0 + .05 + k * .09, .9, GRANA, 6)
        x, y = g_["points"][a]
        c.item(sh, g(parcel(.5)), x, y + 20, 1, None if k == 0 else t0 + .4 + k * .18, "drop", .3)
    c.item(sh, disc("barcelona", 92), *g_["points"]["barcelona"], 1, None)
    printed(c, sh, W(c, "170", t0) - .1, "170+ COUNTRIES", 960, 1000, 56, "card")


# "Running your own shops costs money."
def shopcost(c, sh, t0, t1):
    bg(sh, "desk")
    for k, (n, x, y, r) in enumerate((("RENT", 420, 430, -6), ("STAFF", 960, 380, 3), ("STOCK", 1500, 440, -3))):
        c.item(sh, rect(-200, -250, 400, 500, WHITE, 6, 6) + T(n, 0, -150, 72) + "".join(rect(-140, -90 + q * 52, 280 - 60 * (q % 2), 16, INK2, 0, 7, .35) for q in range(3)) + rect(-140, 100, 280, 84, "#F0D2CB", 5, 8) + T("£ £ £", 0, 162, 56, BRICK), x, y + 110, 1, None if k == 0 else t0 + .15 + k * .25, "drop", rot=r)


# "But you can capture a greater share of each sale, and you have a more direct relationship with the customer."
def greater(c, sh, t0, t1):
    bg(sh)
    c.item(sh, circ(0, 0, 320, "#E4DFD0", 7), 620, 540, 1, None)
    c.item(sh, wedge(320, .12, WXR), 620, 540, 1, None)
    c.item(sh, wedge(320, .34, WXR), 620, 540, 1, W(c, "greater", t0) - .1, "fade")
    printed(c, sh, W(c, "greater", t0) + .1, "THE CLUB’S SHARE", 1330, 420, 56, "card")
    c.item(sh, shirt(WXR, "", 1.2), 1330, 660, 1, t0 + .3, "pop")


def direct(c, sh, t0, t1):
    shopset(sh, None)
    sh.add("".join(g(shirt((WXR, WHITE, INK2)[k], "", .8), 1290 + k * 165, 265) for k in range(3)))
    a = char(c, sh, 1230, 1010, 1.35, SHOPK, -1, "present", "smile", t0, t1, 2)
    b = char(c, sh, 720, 1010, 1.35, VIEW0, 1, "hold", "smile", t0, t1, 3)
    c.item(sh, parcelbag(), 980, 730, 1, t0 + .3, "pop")
    b.feel(t0 + .7, "happy")
    b.pose(t0 + .6, "present")


def parcelbag():
    return rect(-90, -60, 180, 200, CREAM, 6, 6) + path("M-44 -60 C-44 -130 44 -130 44 -60", sw=7) + g(shirt(WXR, "", .5), 0, 46)


# "And it goes well beyond shirts."
def beyond(c, sh, t0, t1):
    bg(sh, "wall")
    c.item(sh, globe(250), 960, 590, 1, None)
    sh.add(line(200, 250, 1720, 250, STEEL2, 12))
    for k in range(5):
        i = c.item(sh, g(shirt((WXR, WHITE, INK2, MUSTARD, WXR)[k], "", 1.5), 0, 130) + path("M0 20 q20 -16 8 -30 q-18 -10 -18 10 M0 20 L-60 52 M0 20 L60 52", sw=6), 440 + k * 260, 250, 1, None)
        slide(c, i, t0 + .35, 1.1, 0, 0, (k - 2) * 420 if k != 2 else 900, 0) if k != 2 else c.hide(i, t0 + .9)
    c.item(sh, door_(260, 480, INK2, ""), 960, 860, 1, None) if False else None


# "Clubs can license their identity to video game developers,"
def game(c, sh, t0, t1):
    den(sh, True, "#B9CBC9")
    sh.add(rect(560, 760, 800, 130, DARKWOOD, 5, 8))
    c.item(sh, tv(820, 480, pitch_tv(820, 480) + rect(-390, -226, 250, 54, INK, 0, 8) + T("2", -310, -186, 40, WHITE) + T("1", -220, -186, 40, WHITE)), 960, 440, 1, None)
    for k in range(2):
        a = c.item(sh, g(C.__dict__.get("x", "") or circ(0, 0, 26, (RED, "#4F7FB8")[k], 5)), 960, 440, 1, None)
        slide(c, a, t0, 2.4, (-200, 160)[k], (60, -70)[k], (110, -90)[k], (-40, 90)[k], ease="sine.inOut")
    c.item(sh, g(gamepad(1.5)), 960, 960, 1, t0 + .2, "up")


# "operate football schools overseas,"
def school(c, sh, t0, t1):
    hills(sh, sheep=False)
    sh.add(rect(1180, 300, 600, 330, CREAM, 7, 10) + T("FOOTBALL", 1480, 430, 84) + T("SCHOOL", 1480, 530, 84) + rect(1230, 630, 22, 260, INK, 0) + rect(1708, 630, 22, 260, INK, 0))
    a = char(c, sh, 380, 1000, 1.15, COACH, 1, "point", "smile", t0, t1, 2)
    for k in range(3):
        q = player(c, sh, "blu", 660 + k * 230, 1030, .78, 1, "rest", "grin", (7, 8, 9)[k], k, t0, t1, k + 4)
        q.jump(t0 + .4 + k * .3)
    i = c.item(sh, p.football(30), 760, 1000, 1, None)
    slide(c, i, t0 + .2, 1.4, 0, 0, 520, -30)


# "charge for digital memberships"
def digital(c, sh, t0, t1):
    bg(sh, "wall")
    c.item(sh, phone(rect(-50, -96, 100, 188, CREAM, 0, 6) + rect(-40, -70, 80, 54, WXR, 1.6, 6) + T("MEMBER", 0, -38, 15, WHITE) + rect(-34, 10, 68, 12, INK2, 0, 5, .4) + rect(-34, 34, 50, 12, INK2, 0, 5, .4), 3.4), 960, 540, 1, None)
    c.item(sh, rect(-150, -60, 300, 120, MONEY, 6, 22) + T("PAID", 0, 28, 76, WHITE), 1380, 420, 1, t0 + .7, "pop")


# "and receive appearance fees for international tours."
def tour(c, sh, t0, t1):
    CITY.update({"chicago": (-87.6, 41.9), "hongkong": (114.2, 22.3), "sgp": (103.8, 1.35)})
    ct = [("london", "new_york"), ("new_york", "chicago"), ("london", "sgp"), ("sgp", "hongkong")]
    g_ = world_map(c, sh, {"United States of America": "#CDBDE0", "Singapore": MUSTARD}, ct)
    for k, (a, b) in enumerate(ct):
        route(c, sh, g_, f"{a}-{b}", t0 + .05 + (k % 2) * .7, .8, BRICK, 8)
    fly(c, sh, g_, "london-sgp", t0 + .1, 1.4, g(airliner(.5, "", INK2)), .62)
    for k, a in enumerate(("new_york", "chicago", "sgp", "hongkong")):
        x, y = g_["points"][a]
        c.item(sh, g(bundle(3, 110), 0, -20), x, y - (60 if a == "sgp" else 0), 1, t0 + .7 + k * .35, "drop")


# "A football club can become a lifestyle brand,"
def lifestyle(c, sh, t0, t1):
    bg(sh, "wall")
    sh.add(rect(160, 690, 1600, 30, DARKWOOD, 6, 8))
    for k, s_ in enumerate((mug(), g(cap(1.1)), g(backpack(1.5)), g(shirt(WXR, "", 1.25), 0, -128), bottle(), g(notebook(1.1), 0, -108))):
        c.item(sh, s_, 300 + k * 264, 690, 1, None if k == 0 else t0 + .1 + k * .2, "drop", .3)


def mug(s=1.0):
    return g(path("M70 -150 C150 -150 150 -40 70 -50", sw=18) + rect(-80, -180, 160, 180, WXR, 6, 12) + circ(0, -90, 42, WHITE, 5), s=s)


def cap(s=1.0):
    return g(path("M-80 -20 A80 80 0 0 1 80 -20 Z", WXR, 6) + path("M76 -24 Q150 -26 160 0 H-80 V-20 Z", "#9E1C24", 6) + circ(0, -100, 8, WHITE, 4), s=s)


def bottle(s=1.0):
    return g(rect(-50, -230, 100, 230, INK2, 6, 20) + rect(-34, -280, 68, 54, CREAM, 6, 10) + rect(-50, -140, 100, 60, WXR, 5), s=s)


# "finding new ways to sell a relationship that already exists."
def relation(c, sh, t0, t1):
    den(sh, False)
    b, f = sofa(560, 1110, 760)
    sh.add(b)
    a = char(c, sh, 430, 1110, 1.2, GRAN, 1, "rest", "smile", t0, t1, 3)
    k_ = char(c, sh, 720, 1110, .9, {**KID, **C.casual(WXR, "#22385E")}, -1, "rest", "grin", t0, t1, 4)
    sh.add(f)
    sh.add(rect(1160, 860, 560, 40, DARKWOOD, 5, 8) + rect(1200, 900, 30, 150, DARKWOOD, 5) + rect(1650, 900, 30, 150, DARKWOOD, 5))
    for k, s_ in enumerate((mug(.9), g(cap(1.1)), g(p.football(50), 0, -50))):
        c.item(sh, s_, 1260 + k * 175, 860, 1, None)
    c.item(sh, rect(-150, -110, 300, 220, WHITE, 6, 6) + rect(-126, -88, 252, 176, "#CFE0DC", 4) + g(small_stand(.2, WXR, "", False), 0, 84), 1440, 430, 1, None)
    a.look_at(t0 + .6, 1, .1)
    k_.look_at(t0 + .9, -1, -.3)
    a.feel(t0 + 1.1, "happy")
    k_.jump(t0 + 1.9)


# "and in the 2024 to 25 season"
def barcashop(c, sh, t0, t1):
    bg(sh, "wall")
    sh.add(rect(150, 190, 1620, 110, GRANA, 6, 8) + T("FC BARCELONA STORE", 960, 268, 74, CREAM) + line(240, 400, 1000, 400, STEEL2, 12) + "".join(g(shirt((BLAU, GRANA)[k % 2], "", 1.1), 330 + k * 190, 490) for k in range(4)))
    sh.add(rect(1240, 690, 560, 36, DARKWOOD, 6, 6) + rect(1270, 726, 500, 360, GRANA, 6))
    c.item(sh, till(.9), 1540, 690, 1, None)
    for k, lk in enumerate((fan_in(1, "#5F7F8E"), fan_in(3, MUSTARD), fan_in(0, "#7A8B6E"))):
        a = char(c, sh, 760 - k * 270, 1010, 1.15, lk, 1, "rest", "smile", t0, t1, k)
        a.walk(t0 + k * .1, t1, 1010 - k * 270)
