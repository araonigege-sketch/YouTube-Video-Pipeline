"""Part 4: a smaller slice of a much bigger pie, and the financial floor."""
from bench import *
import places as PL

R0 = 270
R1 = 308          # a £2.6bn pie next to a £2bn one: same area scale (√1.3)


# "So why would the biggest English clubs accept that?"
def why_accept(c, sh, t0, t1):
    bg(sh, "wall")
    ta = W(c, "accept", t0)
    for k, (n, lk) in enumerate((("manutd", MUP), ("arsenal", ARP), ("liverpool", LIP))):
        x = 480 + k * 480
        c.item(sh, crest(n, 170), x, 210, 1, None if k == 0 else t0 + .1 + k * .15, "pop")
        ch = char(c, sh, x, 1000, 1.35, lk, (1, 0, -1)[k], "rest", "flat", t0, t1, k)
        ch.pose(ta - .4 + k * .12, "think").look_at(ta - .3 + k * .12, .2, -1)


def _money_pie(r):
    return f'<circle r="{r}" fill="{EURO}" {p.S} stroke-width="8"/>'


# "Imagine a club that takes 8% of a £2 billion market."
def eight(c, sh, t0, t1):
    bg(sh)
    t8 = W(c, "8%", t0)
    c.item(sh, _money_pie(R0), 700, 540, 1, None)
    c.item(sh, wedge(R0, .08, MUSTARD, 20), 700, 540, 1, t8 - .2, "grow")
    printed(c, sh, t8 - .05, "8%", 1080, 540 + 100, 70, "plain")
    printed(c, sh, W(c, "£2", t0) - .05, "£2 BILLION MARKET", 700, 920, 50, "tag")


# "That’s £160 million."
def sum160(c, sh, t0, t1):
    bg(sh)
    c.item(sh, _money_pie(R0), 700, 540, 1, None)
    i = c.item(sh, wedge(R0, .08, MUSTARD, 20), 700, 540, 1, None)
    slide(c, i, t0 + .05, .5, 0, 0, 150, 105)
    printed(c, sh, t0 - 1, "£2 BILLION MARKET", 700, 920, 50, "tag")
    printed(c, sh, W(c, "£160", t0) - .1, "£160 MILLION", 1430, 700, 70, "card")


# "Now imagine that by sharing more, the league becomes so competitive that the market grows to £2.6 billion."
def grows(c, sh, t0, t1):
    bg(sh)
    ts, tg = W(c, "sharing", t0), W(c, "grows", t0)
    i = c.item(sh, _money_pie(R1), 700, 510, 1, None)
    c.tween(i, tg - .1, 1.0, f"translate(0 0) scale({R0 / R1:.4f})", "translate(0 0) scale(1)")
    c.tw(f'tl.set("#{i}",{{attr:{{transform:"translate(0 0) scale({R0 / R1:.4f})"}}}},{t0:.3f});')
    for k, n in enumerate(("arsenal", "wolves", "chelsea", "brentford", "newcastle", "everton")):
        c.item(sh, disc(n, 100), 1240 + (k % 2) * 330, 270 + (k // 2) * 250, 1, ts - .1 + k * .28, "pop")
        if k % 2 == 0:
            c.item(sh, T("v", 0, 16, 56, INK2), 1405, 270 + (k // 2) * 250, 1, ts - .1 + k * .28, "pop")
    printed(c, sh, W(c, "£2.6", t0) - .05, "£2.6 BILLION MARKET", 700, 935, 50, "tag")


# "The club’s share drops to 7%."
def seven(c, sh, t0, t1):
    bg(sh)
    c.item(sh, _money_pie(R1), 700, 510, 1, None)
    c.item(sh, wedge(R1, .07, MUSTARD, 20), 700, 510, 1, t0 + .1, "grow")
    printed(c, sh, W(c, "7%", t0) - .1, "7%", 1110, 610, 70, "plain")
    printed(c, sh, t0 - 1, "£2.6 BILLION MARKET", 700, 935, 50, "tag")


# "But it now receives £182 million."
def sum182(c, sh, t0, t1):
    bg(sh)
    c.item(sh, _money_pie(R1), 700, 510, 1, None)
    i = c.item(sh, wedge(R1, .07, MUSTARD, 20), 700, 510, 1, None)
    slide(c, i, t0 + .05, .6, 0, 0, 150, 98)
    printed(c, sh, t0 - 1, "£2.6 BILLION MARKET", 700, 935, 50, "tag")
    pen(c, sh, W(c, "£182", t0) - .15, "£182 million", 1505, 560, 120, INK, sfx="scribble")


# "A smaller slice of a much bigger pie."
def bigger_pie(c, sh, t0, t1):
    bg(sh, "desk")
    tb = W(c, "much", t0)
    plate = lambda r: f'<circle r="{r}" fill="{WHITE}" {p.S} stroke-width="7"/><circle r="{r * .86:.0f}" fill="none" stroke="{INK2}" stroke-width="3" opacity=".4"/>'
    c.item(sh, plate(260) + food_pie(200) + wedge(200, .08, BRICK, -30), 480, 560, 1, None)
    c.item(sh, plate(440) + food_pie(370) + wedge(370, .07, BRICK, -30), 1300, 540, 1, tb - .3, "right")


# "That’s only an illustration. But it captures the logic."
def illustration(c, sh, t0, t1):
    bg(sh, "cork")
    tb = W(c, "captures", t0)
    c.item(sh, rect(-560, -330, 1120, 660, WHITE, 6, 8) + f'<g transform="translate(-270 -20)">{_money_pie(150)}{wedge(150, .08, MUSTARD, 20)}</g><g transform="translate(230 -20)">{_money_pie(215)}{wedge(215, .07, MUSTARD, 20)}</g>', 960, 560, 1, None, rot=-1)
    printed(c, sh, W(c, "illustration.", t0) - .3, "AN ILLUSTRATION", 960, 130, 52, "pill")
    c.item(sh, p.bulb(), 1705, 290, 1.0, tb - .1, "pop")


# "And we should be clear about two things."
def two_things(c, sh, t0, t1):
    bg(sh, "wall")
    h = char(c, sh, 560, 1000, 1.5, HOST, 1, "rest", "smile", t0, t1, 9)
    h.pose(t0 + .3, "present")
    for k in range(2):
        c.item(sh, f'<circle r="120" fill="{INK2}" {p.S}/>' + T(str(k + 1), 0, 46, 130, WHITE), 1130 + k * 340, 480, 1, t0 + .45 + k * .4, "pop")


# "The Premier League didn’t invent collective selling." / "Other leagues do it too."
def others_too(c, sh, t0, t1):
    g = eu_map(c, sh, None, [], ((-10, 36.5), (24, 56)))
    to = W(c, "Other", t0)
    x, y = g["points"]["london"]
    c.item(sh, pl_badge(90), x - 60, y - 90, 1, None)
    printed(c, sh, W(c, "collective", t0) - .1, "COLLECTIVE SELLING", 1500, 130, 48)
    for k, (n, ci, dx, dy) in enumerate((("laliga", "madrid", 0, 0), ("ligue1", "lyon", -120, -60), ("bundesliga", "dortmund", 90, 0), ("seriea", "rome", 0, -40))):
        u, v = g["points"][ci]
        c.item(sh, badge(n, 110), u + dx, v + dy, 1, to - .15 + k * .14, "pop")


# "And the biggest English clubs still have huge advantages of their own, from stadiums to sponsorship to the Champions League."
def advantages(c, sh, t0, t1):
    bg(sh, "sky")
    c.item(sh, stad(1000), 960, 900, 1, None)
    for k, n in enumerate(("liverpool", "manutd", "arsenal")):
        c.item(sh, crest(n, 150, True), 600 + k * 360, 180, 1, t0 + .02 + k * .5, "pop")
    for k in range(9):
        c.item(sh, bundle(2, 90), 560 + k * 100, 1010, 1, t0 + 1.7 + k * .09, "up")


# "from stadiums to sponsorship to the Champions League."
def advantages2(c, sh, t0, t1):
    bg(sh)
    c.item(sh, stad(500), 400, 760, 1, None)
    c.item(sh, shirt(RED, rect(-40, -30, 80, 44, WHITE, 4, 5) + T("£", 0, 6, 38), 1.9), 960, 560, 1, W(c, "sponsorship", t0) - .15, "up")
    c.item(sh, badge("ucl", 260), 1510, 560, 1, W(c, "Champions", t0) - .15, "up")


HS = (560, 430, 330, 300, 280)


# "The Premier League hasn’t created financial equality."
def no_equality(c, sh, t0, t1):
    bg(sh)
    sh.add(rect(330, 900, 1260, 14, INK, 0, 7))
    for k, h in enumerate(HS):
        solid(c, sh, 480 + k * 240, 900, 170, h, (EURO, EURO, EURO, EURO, EURO)[k], None if k == 0 else t0 + .1 + k * .3, "up")


# "What it has created is an extraordinarily high financial floor."
def floor(c, sh, t0, t1):
    bg(sh)
    tf = W(c, "extraordinarily", t0)
    sh.add(rect(330, 900, 1260, 14, INK, 0, 7))
    for k, h in enumerate(HS):
        solid(c, sh, 480 + k * 240, 900, 170, h, EURO, None)
    c.item(sh, rect(-640, -260, 1280, 260, INK2, 7, 6) + T("FINANCIAL FLOOR", 0, -108, 72, WHITE), 960, 900, 1, tf - .1, "up")


# "And that floor becomes much more powerful when you start selling English football" / "to the rest of the world."
def to_world(c, sh, t0, t1):
    dst = ("new_york", "sao", "lagos", "cape", "mumbai", "singapore", "tokyo")
    g = world_map(c, sh, None, [("london", d) for d in dst], ((-125, 60), (165, -40)))
    ts = W(c, "start", t0)
    x, y = g["points"]["london"]
    for k, d in enumerate(dst):
        route(c, sh, g, f"london-{d}", ts - .4 + k * .22, .9, BRICK, 7)
        q = g["points"][d]
        c.item(sh, tv(120, 72, pitch_tv(120, 72), stand=False), q[0], q[1], 1, ts + .4 + k * .22, "pop")
    c.item(sh, pl_badge(56), x, y, 1, None)
