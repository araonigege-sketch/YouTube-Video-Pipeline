"""Part 4: the Premier League's new Squad Cost Ratio, and the line in the guidance about concerts."""
from stadia import *
from a2 import till, person_back, old_ground, fox


# "An extra customer is obviously good news for any business."
def extra(c, sh, t0, t1):
    bg(sh, "wall")
    sh.add(rect(300, 250, 1320, 110, BRICK, 6, 10) + "".join(path(f"M{300 + k * 132} 360 h132 v40 q-66 50 -132 0 Z", CREAM if k % 2 else BRICK, 5) for k in range(10)))
    a = char(c, sh, 1180, 1000, 1.25, WAITER, -1, "rest", "smile", t0, t1, 1)
    sh.add(rect(640, 800, 980, 280, "#8E6A48", 6) + rect(610, 770, 1040, 36, DARKWOOD, 5, 6))
    c.item(sh, g(till(.9)), 1470, 772, 1, None)
    c.item(sh, burger(1.0), 900, 772, 1, t0 + .9, "pop")
    b = char(c, sh, 440, 1040, 1.3, FANU, 1, "rest", "smile", t0, t1, 4)
    b.enter(t0 + .1, "left", .6)


# "But in football, the money those customers generate can have a rather more interesting consequence."
def dominoes(c, sh, t0, t1):
    bg(sh, "wall")
    sh.add(rect(0, 800, 1920, 280, "#B98B5A", 5))
    k0 = W(c, "interesting", t0) - 1.2
    n = 8
    for k in range(n):
        i = c.uid("dm")
        face = (p.football(44) if k == n - 1 else coin(34) if k == 0 else "".join(f'<circle cx="0" cy="{y}" r="13" fill="{INK}"/>' for y in (-60, 60)))
        sh.add(f'<g transform="translate({330 + k * 170} 880)"><g id="{i}" transform="rotate(0)"><g transform="translate(-34 -300)">{rect(0, 0, 68, 300, WHITE, 6, 10) + line(6, 150, 62, 150, INK, 4) + g(face, 34, 150 if k in (0, n - 1) else 150)}</g></g></g>')
        a = 32 if k < n - 1 else 80
        if k < n - 1:
            c.tween(i, k0 + k * .2, .32, "rotate(0)", f"rotate({a})", "power2.in")
    sh.add("")


# "From the 2026–27 season, the Premier League replaced its old spending rules" / "with a new system called the Squad Cost Ratio."
def new_rules(c, sh, t0, t1):
    bg(sh, "desk")
    tn = W(c, "with a new", t0)
    printed(c, sh, t0 + .3, "2026–27", 260, 170, 52, "pill")
    i = c.item(sh, rulebook("OLD|RULES", "premierleague", "#7C7F86", 470, 620), 960, 540, 1, None, rot=-3)
    slide(c, i, tn - .3, .7, 0, 0, -1500, 60)
    c.item(sh, rulebook("SQUAD COST|RATIO", "premierleague", PURPLE, 560, 680), 960, 540, 1, tn - .1, "right")
    k = stroke(c, sh, W(c, "replaced", t0), "M760 800 L1150 300", .5, BRICK, 14, 700)
    c.hide(k, tn - .3, .15)


# "It sounds fancy, but the idea is simple."
def fancy(c, sh, t0, t1):
    bg(sh, "wall")
    ts = W(c, "but the idea", t0)
    a = char(c, sh, 400, 1000, 1.35, PLM, 1, "point", "smile", t0, t1, 2)
    sh.add(rect(700, 130, 1060, 640, DARKWOOD, 6, 8) + rect(724, 154, 1012, 592, "#37534F", 4, 4))
    i = c.item(sh, "".join(T(q, x, y, s, "#DCE8E0") for q, x, y, s in (("∑", -360, -90, 150), ("∫", -200, -60, 170), ("÷", 20, -110, 120), ("√", 180, -70, 140), ("π", 360, -100, 130), ("≈", -300, 160, 130), ("%", -60, 170, 120), ("Δ", 170, 160, 130), ("∞", 370, 170, 130))), 1230, 450, 1, None)
    c.hide(i, ts - .1, .3)
    c.item(sh, g(shirt(LILY, "", 1.05, SPN), 0, -140) + rect(-230, 0, 460, 12, "#DCE8E0", 0, 6) + "".join(g(coin(46), x, 110) for x in (-110, 0, 110)), 1230, 440, 1, ts + .15, "fade")


# "A club’s spending on its squad, which covers player and head coach wages," / "agents’ fees" / "and the cost of transfers spread across a player’s contract,"
def wages(c, sh, t0, t1):
    bg(sh, "wall")
    tp, th = W(c, "player", t0), W(c, "head coach", t0)
    for k, x in enumerate((420, 700, 980)):
        player_(c, sh, x, 1000, 1.25, t0, t1, (1, 9, 10)[k], k, 3 + k)
        c.item(sh, slip(.5, 3), x, 300, 1, tp + .05 + k * .12, "down")
    char(c, sh, 1400, 1000, 1.35, HEADC, -1, "rest", "smile", t0, t1, 6)
    c.item(sh, slip(.5, 3), 1400, 290, 1, th - .1, "down")


HEADC = dict(hair="bald", hair_color="#5A4632", beard=True, **C.casual(SPN, "#22282C", collar=WHITE))


def agents_fee(c, sh, t0, t1):
    bg(sh, "wall")
    a = char(c, sh, 700, 1000, 1.4, AGENT, 1, "hold", "smile", t0, t1, 2)
    c.item(sh, case(), 1120, 900, 1.5, None)
    for k in range(3):
        c.item(sh, coin(42), 1020 + k * 100, 420 + (k % 2) * 30, 1, t0 + .1 + k * .15, "down")


def spread(c, sh, t0, t1):
    bg(sh)
    ts = W(c, "spread", t0)
    w = 300
    for k in range(5):
        x = 360 + k * w
        i = c.item(sh, rect(-w / 2 + 6, -90, w - 12, 180, EURO, 6, 6) + T("£", 0, 34, 96, CREAM), x, 540, 1, None)
        slide(c, i, ts - .2, .8, (2 - k) * 262, 0, 0, 0)
        c.item(sh, rect(-60, -24, 120, 48, CREAM, 4, 8) + T(f"YEAR {k + 1}", 0, 11, 26), x, 720, 1, ts + .5 + k * .1, "pop")
    c.item(sh, shirt(LILY, T("10", 0, 34, 70, SPN), 1.1, SPN), 960, 260, 1, None)


# "is measured against the club’s football-related revenue and net profits or losses from selling players."
def measured(c, sh, t0, t1):
    bg(sh, "wall")
    tr, tn = W(c, "football-related", t0), W(c, "selling players", t0)
    squad = g(shirt(LILY, "", .62, SPN), -50, -62) + g(shirt(LILY, "", .62, SPN), 56, -62)
    rev = "".join(g(coin(34), x, y) for x, y in ((-70, -32), (0, -32), (70, -32), (-35, -92), (35, -92), (0, -152)))
    scales(c, sh, 960, 1010, 1.55, -13, 7, tr - .1, squad, rev, 1.1)
    printed(c, sh, t0 + .1, "SQUAD COSTS", 440, 190, 50, "card")
    printed(c, sh, tr - .1, "REVENUE", 1470, 190, 50, "card")


# "The main threshold is 85%."
def threshold(c, sh, t0, t1):
    bg(sh, "wall")
    c.item(sh, gauge(.85), 960, 860, 1, None)
    pen(c, sh, W(c, "85%", t0) - .15, "85%", 960, 260, 190, INK, sfx="scribble")


# "And here’s the interesting part." / "According to the Premier League’s own guidance, that football-related revenue includes"
def part_open(c, sh, t0, t1):
    bg(sh, "desk")
    c.item(sh, rulebook("GUIDANCE", "premierleague", PURPLE, 520, 660), 960, 540, 1, None, rot=3)
    m = c.item(sh, p.magnifier(150), 1700, 950, 1, None)
    slide(c, m, t0 + .9, 2.2, 0, 0, -610, -380, ease="sine.inOut")


# … "the net profits from non-football events held at a club’s stadium."
def guidance(c, sh, t0, t1):
    bg(sh, "desk")
    tn = W(c, "net profits", t0)
    c.item(sh, rect(-560, -440, 1120, 900, WHITE, 6, 6) + logo("premierleague", 0, -350, 110) + "".join(rect(-460, y, w, 14, INK2, 0, 7, .25) for y, w in ((-250, 920), (-206, 860), (-162, 900), (-118, 620), (190, 920), (234, 880), (278, 760), (322, 900))), 960, 560, 1, None)
    hl = c.item(sh, rect(-470, -72, 940, 144, "#F4DE7A", 0, 10), 960, 594, 1, tn - .2, "fade")
    c.item(sh, T("NET PROFITS FROM", 0, -12, 50) + T("NON-FOOTBALL EVENTS", 0, 52, 50), 960, 594, 1, None)
    a = c.item(sh, p.magnifier(150), 0, 0, 1, None) if False else None
    c.item(sh, p.tick(64), 1478, 596, 1, W(c, "held at", t0), "pop")


# "Such as concerts."
def such_as(c, sh, t0, t1):
    f = concert(sh)
    sh.add(g(guitar(1.5, GOLD), 960, 800, 1, 8))
    sh.add(f)
