"""Part 1, the hook: a documentary that pays the club nothing, and a club that earned £33.3 million."""
from clubs import *


def screen_hills(w, h, title=True):
    """What is on the viewer's television: Welsh hills, a little ground, the title."""
    k = c_ = "#BFDADB"
    o = rect(-w / 2, -h / 2, w, h, k, 0, 4) + path(f"M{-w / 2} {h * .12} Q{-w * .3} {-h * .16} {-w * .08} {h * .08} Q{w * .18} {-h * .2} {w / 2} {h * .1} V{h / 2} H{-w / 2} Z", "#A9C6A4", 4) + path(f"M{-w / 2} {h * .28} Q0 {h * .12} {w / 2} {h * .3} V{h / 2} H{-w / 2} Z", "#8DB183", 4)
    o += g(small_stand(.34, WXR, "", True), 0, h * .4)
    if title:
        o += T("WELCOME TO", 0, -h * .31, h * .075, INK) + T("WREXHAM", 0, -h * .13, h * .17, WXR)
    return o


# "There’s something strange about the television documentary Welcome to Wrexham."
def doc_tv(c, sh, t0, t1):
    den(sh)
    w, h = 820, 470
    i = c.uid("sc")
    sh.add(rect(1240 - w / 2 - 60, 800, w + 120, 130, DARKWOOD, 5, 8) + rect(1200, 720, 80, 84, BLACK, 4) + rect(1240 - w / 2 - 18, 470 - h / 2 - 18, w + 36, h + 36, BLACK, 6, 14))
    sh.add(g(screen_hills(w, h, False), 1240, 470))
    c.item(sh, T("WELCOME TO", 0, -h * .31, h * .085, INK) + T("WREXHAM", 0, -h * .12, h * .18, WXR), 1240, 470, 1, W(c, "Welcome", t0) - .15, "fade")
    b, f = sofa(440, 1110, 620)
    sh.add(b)
    a = char(c, sh, 440, 1110, 1.28, VIEW0, 1, "rest", "smile", t0, t1, 3)
    a.look_at(t0 + .1, 1, -.1)
    sh.add(f)
    c.item(sh, popcorn(1.1), 640, 940, 1, None)
    a.feel(t0 + 2.2, "shocked")


# "Millions of people discovered a small football club in North Wales through it."
def north_wales(c, sh, t0, t1):
    g_ = eu_map(c, sh, {"United Kingdom": UK_FILL}, box=((-11.5, 50.0), (4.5, 58.2)), dx=-120)
    x, y = pin(c, sh, g_, "wrexham", t0 + .1, WXR, .9)
    c.item(sh, badge("wrexham", 190), 1480, 430, 1, W(c, "small football", t0) - .1, "pop")
    printed(c, sh, W(c, "North Wales", t0) - .1, "WREXHAM, NORTH WALES", 1480, 620, 46, "tag")
    stroke(c, sh, W(c, "North Wales", t0), f"M1290 600 Q{(x + 1290) / 2:.0f} 640 {x + 46:.0f} {y - 20:.0f}", .6, INK, 7)


# "They learnt the players’ names,"
def names(c, sh, t0, t1):
    bg(sh, "cork")
    for k in range(4):
        x = 330 + k * 420
        sh.add(rect(x - 165, 290, 330, 500, WHITE, 5, 8) + rect(x - 140, 314, 280, 350, ("#CFE0DC", "#F0DDB6", "#E3D2DC", "#D5DFC8")[k], 4, 4))
        q = bust(c, sh, {**C.player("wrx", str((9, 10, 7, 1)[k])), "hair": HAIRS[k], "skin": SKINS[k], "hair_color": ("#22282C", "#5A4632", "#8A6A3A", "#22282C")[k]}, x, 676, 1.0, t0, t1, k)
        c.tw(f'tl.set("{q.sel("pos")} ellipse[opacity=\'0.13\']",{{opacity:0}},0);')
        sh.add(rect(x - 161, 662, 322, 124, WHITE, 0) + line(x - 140, 662, x + 140, 662, INK, 4))
        c.item(sh, rect(-115, -20, 230, 22, INK2, 0, 11) + rect(-70, 24, 140, 14, INK2, 0, 7, .45), x, 722, 1, None if k == 0 else t0 + .15 + k * .38, "pop")


# "lived through its promotion battles" / "and started wearing its shirt."
def battles(c, sh, t0, t1):
    den(sh, True, "#B9CBC9")
    b, f = sofa(960, 1110, 900)
    sh.add(b)
    a = char(c, sh, 1180, 1100, 1.25, VIEW0, 0, "rest", "flat", t0, t1, 4)
    k = char(c, sh, 760, 1100, 1.25, FAN_GR, 0, "rest", "flat", t0, t1, 6)
    sh.add(f)
    a.pose(t0 + .7, "celebrate").feel(t0 + .7, "happy")
    k.pose(t0 + .85, "celebrate").feel(t0 + .85, "happy")
    a.jump(t0 + .9)
    k.jump(t0 + 1.05)
    for j in range(7):
        i = c.item(sh, circ(0, 0, 15, "#FBE9B0", 4), 930 + j * 16, 820, 1, t0 + .75, "fade", .05)
        slide(c, i, t0 + .78, .8, 0, 0, -260 + j * 86, -330 - (j % 3) * 70, ease="power2.out")


def wearing(c, sh, t0, t1):
    sky_scene(sh, 860)
    crest_ = C.KITS["wrx"]["crest"]
    for k, x in enumerate((230, 620, 1010, 1400, 1760)):
        lk = {**(VIEW1 if k == 2 else fan_in(k, WXR, collar=WHITE)), "crest": crest_}
        a = char(c, sh, x, 1000, 1.18, lk, 0, ("rest", "hips", "wave", "rest", "fistup")[k], "smile", t0, t1, k)
        if k not in (2,):
            a.enter(t0 + .05 + k * .13, "pop")


# "And yet, by the club’s own account,"
def account(c, sh, t0, t1):
    bg(sh, "desk")
    c.item(sh, book("ANNUAL REPORT", 560, 700, WXR, g(circ(0, 0, 130, WHITE) + logo("wrexham", 0, 0, 180), 16, -90)), 960, 540, 1, None, rot=-3)
    c.item(sh, p.magnifier(90), 1380, 640, 1, t0 + .4, "right")


# "the documentary itself earns it no direct financial return."
def noreturn(c, sh, t0, t1):
    bg(sh, "desk")
    c.item(sh, clapper(1.25), 500, 560, 1, None, rot=-4)
    c.item(sh, rect(-400, -300, 800, 600, WHITE, 6, 8) + T("DIRECT PAYMENT", 0, -196, 52) + T("TO THE CLUB", 0, -130, 40, INK2) + rect(-320, -92, 640, 7, INK, 0), 1270, 540, 1, t0 + .15, "right", rot=1.5)
    pen(c, sh, W(c, "no direct", t0) - .1, "nothing", 1270, 610, 200, BRICK, surface="cream", sfx="scribble")


# "But in the 2024 to 25 season, while playing in the third tier of English football,"
def third(c, sh, t0, t1):
    bg(sh)
    tt = W(c, "third tier", t0)
    printed(c, sh, t0 + .1, "2024–25", 300, 170, 54, "pill")
    lab = ("PREMIER LEAGUE", "CHAMPIONSHIP", "LEAGUE ONE")
    for k in range(3):
        w = 560 + k * 290
        c.item(sh, rect(-w / 2, -95, w, 190, ("#D9CBE6", "#CFE0DC", "#F3DFA9")[k], 6, 10) + T(lab[k], 0, 18, 54), 960, 300 + k * 214, 1, None if k == 0 else t0 + .5 * k, "up")
    c.item(sh, badge("wrexham", 170), 1530, 728, 1, tt - .15, "drop")


# "Wrexham brought in a record £33.3 million."
def rec33(c, sh, t0, t1):
    bg(sh)
    tp = W(c, "£33.3", t0)
    c.item(sh, badge("wrexham", 250), 430, 540, 1, None)
    for k in range(5):
        c.item(sh, g(bundle(2 + k, 190), 0, 0), 820 + k * 215, 900, 1, t0 + .1 + k * .2, "up")
    pen(c, sh, tp - .15, "£33.3m", 1260, 430, 210, INK, sfx="scribble")
    printed(c, sh, W(c, "record", t0) - .05, "RECORD REVENUE", 1260, 200, 50, "tag")


# "Almost 60% of it came from outside the UK."
def outside(c, sh, t0, t1):
    far = ("chicago", "la", "toronto", "lagos", "delhi", "sydney", "sao", "tokyo")
    g_ = world_map(c, sh, {"United Kingdom": UK_FILL}, [(a, "wrexham") for a in far])
    x, y = g_["points"]["wrexham"]
    for k, a in enumerate(far):
        route(c, sh, g_, f"{a}-wrexham", t0 + .05 + k * .1, .9, BRICK, 6)
        fly(c, sh, g_, f"{a}-wrexham", t0 + .3 + k * .22, 1.5, coin(34), .9, keep=False)
    c.item(sh, disc("wrexham", 104), x, y, 1, None)
    printed(c, sh, t0 + .25, "ALMOST 60%", 330, 800, 72, "card")
    printed(c, sh, W(c, "outside", t0) - .1, "FROM OUTSIDE THE UK", 330, 910, 42, "tag")


# "So how does a football club make that kind of money from a television programme that doesn’t pay it?"
def howpay(c, sh, t0, t1):
    bg(sh, "wall")
    c.item(sh, tv(480, 290, screen_hills(480, 290)), 400, 520, 1, None)
    sh.add(rect(130, 720, 540, 80, DARKWOOD, 5, 8))
    for k in range(3):
        c.item(sh, g(sack("£", 1.25), (k - 1) * 190, 0 if k != 1 else -10), 1480, 880, 1, t0 + .5 + k * .25, "drop")
    c.item(sh, badge("wrexham", 120), 1480, 560, 1, t0 + .3, "pop")
    a = char(c, sh, 960, 1010, 1.4, WXD, 0, "rest", "flat", t0, t1, 3)
    a.look_at(W(c, "television", t0) - 1.6, 1, 0)
    a.look_at(W(c, "television", t0), -1, -.1)
    a.pose(W(c, "doesn’t", t0) - .1, "shrug")


# "To answer that, we need to work out what a football club actually sells."
def sells(c, sh, t0, t1):
    bg(sh, "wall")
    stall(sh, 1560)
    for k in range(5):
        c.item(sh, dome(1.0), 372 + k * 294, 758, 1, None if k == 0 else t0 + .1 + k * .2, "down")
    c.item(sh, badge("wrexham", 130), 960, 920, 1, None)
    for k in range(5):
        c.item(sh, T("?", 0, 0, 84, INK), 372 + k * 294, 736, 1, t0 + 1.3 + k * .32, "pop", .25)


# "Because it turns out the football is only part of the business."
def onlypart(c, sh, t0, t1):
    bg(sh, "wall")
    stall(sh, 1560)
    tf = W(c, "football", t0)
    ts = (tf - .2, tf + .75, tf + 1.05, tf + 1.35, tf + 1.65)
    for k in range(5):
        x = 372 + k * 294
        sh.add(g(goods(k), x, 758))
        i = c.item(sh, dome(1.0) if k not in (3, 4) else dome(1.0), x, 758, 1, None)
        slide(c, i, ts[k], .6, 0, 0, 0, -1100, ease="power2.in")
    c.item(sh, badge("wrexham", 130), 960, 920, 1, None)
