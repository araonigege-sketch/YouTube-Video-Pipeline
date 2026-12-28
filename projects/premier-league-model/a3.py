"""Part 3: rivals are part of the product, and how the money is shared."""
from bench import *
import places as PL

PIEC = (EURO, MUSTARD, "#6FA7A0")


# "And that matters, because football has a very unusual kind of economics."
def unusual(c, sh, t0, t1):
    bg(sh)
    tu = W(c, "unusual", t0)
    c.item(sh, Y.scale(), 960, 930, 1.35, None)
    c.item(sh, p.football(84), 555, 440, 1, t0 + .15, "drop")
    for k, (x, y) in enumerate(((1325, 475), (1408, 475), (1366, 402))):
        c.item(sh, coin(46), x, y, 1, tu - .5 + k * .55, "drop")


# "In most industries, your competitors are an obstacle to your business."
def obstacle(c, sh, t0, t1):
    bg(sh, "sky", horizon=860)
    tc = W(c, "competitors", t0)
    sh.add(f'<g transform="translate(360 900)">{shop(1.12, "BAKERY", BRICK)}</g><g transform="translate(1560 900)">{shop(1.12, "BAKERY", INK2)}</g>')
    a = char(c, sh, 800, 1010, 1.15, SHOPA, 1, "rest", "flat", t0, t1, 1)
    b = char(c, sh, 1120, 1010, 1.15, SHOPB, -1, "rest", "flat", t0, t1, 2)
    a.pose(tc, "cross").feel(tc, "angry")
    b.pose(tc + .3, "cross").feel(tc + .3, "angry")


# "In football, they’re also part of your product."
def product(c, sh, t0, t1):
    bg(sh)
    tp = W(c, "part", t0)
    for k, (n, x, t) in enumerate((("arsenal", 640, None), ("chelsea", 1280, tp - .4))):
        c.item(sh, rect(-330, -230, 660, 460, MUSTARD, 7, 18) + crest(n, 250, True), x + (10 if k else -10), 540, 1, t, "right")
    c.item(sh, f'<circle r="62" fill="{INK}"/>' + T("V", 0, 24, 66, WHITE), 960, 540, 1, tp + .2, "pop")


# "A club can’t produce a match on its own."
def alone(c, sh, t0, t1):
    PL.pitch(sh, False, "", INK2, seed=9)
    tm = W(c, "match", t0)
    for k, x in enumerate((330, 560, 790)):
        q = player(c, sh, "ars", x, 1000, 1.2, 1, "rest", "flat", None, k, t0, t1, k)
        q.look_at(t0 + .5, .7, 0)
        if k == 2:
            q.pose(tm, "shrug").feel(tm, "worried")
    c.item(sh, p.football(36), 1000, 965, 1, None)
    

# "The value of every game depends partly on the opponent:" / "its history, its players and whether it has a real chance of winning."
def opponent(c, sh, t0, t1):
    bg(sh)
    th = W(c, "its history,", t0)
    second = t0 > th - .5
    if not second:
        c.item(sh, crest("arsenal", 280, True), 560, 520, 1, None)
        c.item(sh, crest("liverpool", 280, True), 1360, 520, 1, W(c, "opponent:", t0) - .3, "pop")
        sh.add(T("v", 960, 552, 110, INK))
        return
    c.item(sh, crest("liverpool", 190, True), 960, 210, 1, None)
    c.item(sh, Y.trophy("big"), 420, 900, 1.35, t0 + .05, "drop")
    q = player(c, sh, "brick", 960, 960, 1.05, 0, "rest", "smile", 9, 1, t0, t1, 1)
    q.pose(W(c, "players", t0), "celebrate")
    c.item(sh, rect(-250, -140, 500, 280, "#1E2A31", 8, 18) + T("? : ?", 0, 44, 130, MUSTARD), 1500, 740, 1, W(c, "real", t0) - .2, "pop")


# "So the Premier League sells its television rights collectively, as one league," / "and then shares the money in a way that helps keep its members competitive."
def collective(c, sh, t0, t1):
    bg(sh)
    ta = W(c, "and then shares", t0)
    second = t0 > ta - .5
    tc = W(c, "collectively,", t0)
    xy = [(240 + (k % 5) * 150, 280 + (k // 5) * 170) for k in range(20)]
    for k, n in enumerate(PL20):
        c.item(sh, disc(n, 88), *xy[k], 1, None if second else t0 + .02 + k * .03, "pop")
    if not second:
        arrow(c, sh, tc - .1, 1020, 540, 1200, 540, INK, 0, 16)
        c.item(sh, telly(440, 270), 1500, 520, 1, W(c, "one league,", t0) - .2, "pop")
    else:
        c.item(sh, pl_badge(210), 1500, 540, 1, None)
        for k in range(20):
            coins_fly(c, sh, t0 + .3 + k * .13, 1390, 540, xy[k][0], xy[k][1], 1, .1, .6, 28, -90)
            c.item(sh, coin(30), xy[k][0] + 48, xy[k][1] + 40, 1, t0 + .85 + k * .13, "pop", d=.25)


def _pie(c, sh, n, t):
    """The domestic pot: a half, a quarter, a quarter (the first n slices; the last one arrives at t)."""
    a = -90
    for k, f in enumerate((.5, .25, .25)[:n]):
        c.item(sh, wedge(310, f, PIEC[k], a), 600, 540, 1, None if k < n - 1 else t, "grow")
        a += f * 360
    if n < 3:
        sh.add(f'<circle cx="600" cy="540" r="310" fill="none" {p.S} stroke-width="6" stroke-dasharray="16 14" opacity=".5"/>')


# "Half of the domestic television money is split equally between all 20 clubs."
def pie_half(c, sh, t0, t1):
    bg(sh)
    te = W(c, "equally", t0)
    _pie(c, sh, 1, t0)
    for k, n in enumerate(PL20):
        x, y = 1150 + (k % 5) * 140, 330 + (k // 5) * 150
        c.item(sh, disc(n, 76), x, y, 1, te - .3 + k * .05, "pop")
    printed(c, sh, te, "EQUAL", 770, 540, 52, "plain")


# "A quarter is based on where clubs finish in the table."
def pie_place(c, sh, t0, t1):
    bg(sh)
    _pie(c, sh, 2, t0)
    t = W(c, "finish", t0)
    s_ = rect(-300, -340, 600, 680, WHITE, 6, 6)
    for k in range(6):
        s_ += T(str(k + 1), -225, -238 + k * 104, 50, INK2) + rect(-160, -266 + k * 104, 380 - k * 34, 24, INK2, 0, 12, .3)
    c.item(sh, s_, 1430, 540, 1, t0 + .1, "up")
    sh.add("")
    printed(c, sh, t, "FINAL POSITION", 1430, 950, 44, "tag")


# "The final quarter depends on how often each club is shown live on British television."
def pie_live(c, sh, t0, t1):
    bg(sh)
    _pie(c, sh, 3, t0)
    t = W(c, "shown", t0)
    c.item(sh, telly(600, 350), 1400, 480, 1, t0 + .15, "pop")
    c.item(sh, disc("arsenal", 110), 1260, 480, 1, t - .1, "pop")
    c.item(sh, disc("newcastle", 110), 1540, 480, 1, t + .1, "pop")
    printed(c, sh, W(c, "live", t0) - .05, "LIVE ON TV", 1400, 800, 48, "tag")


# "International money was once shared entirely equally."
def intl_equal(c, sh, t0, t1):
    src = ("new_york", "sao", "lagos", "mumbai", "singapore", "tokyo")
    g = world_map(c, sh, None, [("london", d) for d in src], ((-125, 60), (165, -40)))
    x, y = g["points"]["london"]
    for k, d in enumerate(src):
        route(c, sh, g, f"london-{d}", t0, 1.0, "#C9A24A", 5)
        fly(c, sh, g, f"london-{d}", t0 + .1 + k * .12, 1.5, coin(44), .8, back=True, keep=False)
    c.item(sh, pl_badge(50), x, y, 1, None)


# "Since 2019, part of the growth has been linked to performance," / "but the gap between the top and bottom earners is capped."
def capped(c, sh, t0, t1):
    bg(sh)
    tb = W(c, "but the gap", t0)
    second = t0 > tb - .5
    sh.add(rect(430, 900, 1060, 14, INK, 0, 7))
    hs = (520, 470, 430, 385, 340)
    for k, h in enumerate(hs):
        solid(c, sh, 560 + k * 200, 900, 150, 340, EURO, None)
        if h > 340:
            c.item(sh, rect(-75, -(h - 340), 150, h - 340, MUSTARD, 6), 560 + k * 200, 560, 1, W(c, "growth", t0) - .2 + k * .12 if not second else None, "drop")
    if second:
        c.item(sh, rect(-600, -16, 1200, 32, RED, 6, 8), 960, 350, 1, W(c, "capped.", t0) - .35, "drop", sfx="thud")
    else:
        printed(c, sh, t0 + .1, "SINCE 2019", 960, 230, 48, "pill")


# "And central commercial income is shared equally."
def commercial(c, sh, t0, t1):
    bg(sh, "desk")
    te = W(c, "equally.", t0)
    c.item(sh, pl_badge(150), 960, 230, 1, None)
    for k in range(6):
        c.item(sh, sack("£", 1.15), 330 + k * 252, 840, 1, te - 1.3 + k * .12, "up")


# "In the twenty twenty-five to twenty-six season, the league distributed around £3.14 billion this way."
def three14(c, sh, t0, t1):
    bg(sh)
    td = W(c, "distributed", t0)
    c.item(sh, pl_badge(200, False), 960, 210, 1, None)
    sh.add(rect(300, 940, 1320, 14, INK, 0, 7))
    for k, n in enumerate((3, 5, 7, 7, 5, 3)):
        c.item(sh, bundle(n, 190), 435 + k * 210, 940, 1, t0 + .3 + k * .1, "up")
    pen(c, sh, W(c, "£3.14", t0) - .1, "£3.14 billion", 960, 580, 170, INK, sfx="scribble")


# "Every club received £99.6 million from the equal shares alone."
def equal996(c, sh, t0, t1):
    bg(sh, "cork")
    for k, n in enumerate(PL20):
        x, y = 240 + (k % 10) * 160, 330 + (k // 10) * 420
        c.item(sh, disc(n, 96), x, y, 1, None)
        c.item(sh, bundle(3, 116), x, y + 178, 1, t0 + .3 + k * .05, "up")
    printed(c, sh, W(c, "£99.6", t0) - .05, "£99.6 MILLION EACH", 960, 150, 60, "card")


# "The gap between the highest and lowest earners was just 1.69 to 1."
def gap169(c, sh, t0, t1):
    bg(sh)
    sh.add(rect(330, 900, 1260, 14, INK, 0, 7))
    c.item(sh, bundle(17, 280), 620, 900, 1, None)
    c.item(sh, bundle(10, 280), 1300, 900, 1, t0 + .4, "up")
    printed(c, sh, W(c, "highest", t0) - .05, "HIGHEST", 620, 970, 44, "tag")
    printed(c, sh, W(c, "lowest", t0) - .05, "LOWEST", 1300, 970, 44, "tag")
    pen(c, sh, W(c, "1.69", t0) - .1, "1.69 to 1", 1300, 480, 150, INK, sfx="scribble")


# "For comparison, in the twenty twenty-four to twenty-five season,"
def to_spain(c, sh, t0, t1):
    g = eu_map(c, sh, {"Spain": "#E0B08A"}, [], ((-19, 27), (6, 44.5)))
    x, y = g["points"]["madrid"]
    c.item(sh, crest("realmadrid", 130, True), x, y, 1, t0 + .35, "pop")
    x, y = g["points"]["laspalmas"]
    sh.add(f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="16" ry="14" fill="#E0B08A" {p.S} stroke-width="4"/><path d="M{x - 90:.0f} {y - 10:.0f} q20 -26 44 0 q-20 22 -44 0 Z M{x + 40:.0f} {y + 6:.0f} q18 -34 30 -40 q8 28 -30 40 Z" fill="#E0B08A" {p.S} stroke-width="4"/>')
    c.item(sh, crest("laspalmas", 120, True), x, y - 120, 1, t0 + .9, "pop")
    printed(c, sh, t0 + .1, "2024–25", 1600, 940, 48, "pill")


# "Real Madrid received almost four times as much in broadcasting distributions" / "from La Liga as Las Palmas."
def four_times(c, sh, t0, t1):
    bg(sh)
    tl = W(c, "from La Liga", t0)
    second = t0 > tl - .5
    sh.add(rect(330, 900, 1260, 14, INK, 0, 7))
    c.item(sh, bundle(24, 260), 620, 900, 1, None if second else t0 + .02, "up")
    c.item(sh, crest("realmadrid", 150, True), 620, 175, 1, None)
    if second:
        c.item(sh, bundle(6, 260), 1300, 900, 1, W(c, "Las", t0) - .3, "up")
        c.item(sh, crest("laspalmas", 150, True), 1300, 600, 1, W(c, "Las", t0) - .1, "pop")
    pen(c, sh, t0 - 1 if second else W(c, "almost", t0) - .05, "almost 4×", 1290, 400, 150, INK, sfx="scribble")


opponent2, collective2, capped2, four_times2 = opponent, collective, capped, four_times
