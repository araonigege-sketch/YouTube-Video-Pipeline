"""Part 6: depth, not giants; and the transfer money that stays in the league."""
from bench import *
import places as PL


# "By the twenty twenty-four to twenty-five season, Premier League clubs were collectively generating" / "almost twice as much revenue as their counterparts in Germany or Spain."
def twice_revenue(c, sh, t0, t1):
    bg(sh)
    ta, tg, ts = W(c, "almost", t0), W(c, "Germany", t0), W(c, "Spain.", t0)
    sh.add(rect(330, 900, 1260, 14, INK, 0, 7))
    solid(c, sh, 560, 900, 260, 600, "#B9A3C9", None, inner=f'<g transform="translate(0 -300)">{Y.flag_en(150, 100)}</g>')
    solid(c, sh, 1060, 900, 260, 318, CREAM, tg - .3, inner=f'<g transform="translate(0 -160)">{Y.flag_de(150, 100)}</g>')
    solid(c, sh, 1440, 900, 260, 308, CREAM, ts - .3, inner=f'<g transform="translate(0 -156)">{Y.flag_es(150, 100)}</g>')
    printed(c, sh, t0 + .1, "2024–25", 560, 975, 46, "pill")
    c.item(sh, pl_badge(130, False), 560, 190, 1, W(c, "Premier", t0) - .1, "pop")
    pen(c, sh, ta - .05, "almost 2×", 1250, 380, 160, INK, sfx="scribble")


# "But you can see something even more interesting when you look at the individual clubs."
def look_clubs(c, sh, t0, t1):
    bg(sh, "desk")
    tl = W(c, "look", t0)
    for k, n in enumerate(("manutd", "liverpool", "arsenal", "chelsea", "newcastle")):
        c.item(sh, disc(n, 170), 320 + k * 320, 520, 1, None if k == 0 else t0 + .08 * k, "pop")
    m = c.item(sh, p.magnifier(165), 1600, 520, 1, None)
    slide(c, m, tl - .9, 1.7, -1280, 0, 0, 0, ease="power1.inOut")


def _league_sheet(rows=4):
    s_ = rect(-470, -470, 940, 940, WHITE, 6, 6) + logo("deloitte", 0, -385, 70)
    for k in range(rows):
        y = -210 + k * 165
        s_ += T(str(k + 1), -380, y + 24, 66, INK2) + rect(-290, y - 62, 700, 124, "none", 4, 12, .35)
    return s_


# "In Deloitte’s 2026 Football Money League, not a single English club appeared in the top four."
def top_four(c, sh, t0, t1):
    bg(sh, "desk")
    tn = W(c, "not a single", t0)
    c.item(sh, _league_sheet(), 960, 540, 1, None)
    printed(c, sh, W(c, "Money", t0) - .1, "MONEY LEAGUE 2026", 960, 953, 40, "tag")
    c.item(sh, Y.flag_en(230, 146), 1680, 540, 1, tn - .1, "right", rot=3)
    for k in range(4):
        c.item(sh, cross(52), 960 + 60, 330 + k * 165, 1, W(c, "top four.", t0) - .6 + k * .14, "pop")


# "Real Madrid, Barcelona, Bayern Munich and Paris Saint-Germain all finished ahead of them."
def the_four(c, sh, t0, t1):
    bg(sh, "desk")
    c.item(sh, _league_sheet(), 960, 540, 1, None)
    printed(c, sh, t0 - 1, "MONEY LEAGUE 2026", 960, 953, 40, "tag")
    for k, (n, w, nm) in enumerate((("realmadrid", "Real", "REAL MADRID"), ("barcelona", "Barcelona,", "BARCELONA"), ("bayern", "Bayern", "BAYERN MUNICH"), ("psg", "Paris", "PARIS SAINT-GERMAIN"))):
        c.item(sh, crest(n, 104) .replace("<g", "<g", 1), 760, 330 + k * 165, 1, None if k == 0 else W(c, w, t0) - .15, "pop")
        c.item(sh, T(nm, 0, 15, 42, INK, anchor="start"), 850, 330 + k * 165, 1, None if k == 0 else W(c, w, t0) - .1, "fade")


def _flag_disc(c, sh, r):
    ck = c.uid("ck")
    sh.add(f'<clipPath id="{ck}"><circle r="{r}"/></clipPath>')
    return f'<g clip-path="url(#{ck})">{Y.flag_en(r * 3.1, r * 2.1)}</g><circle r="{r}" fill="none" {p.S} stroke-width="5"/>'


GREYD = lambda r: f'<circle r="{r}" fill="#D8CDB2" {p.S} stroke-width="4"/>'


# "Yet nine of the top 20 clubs were English."   (two groups, not a ranking)
def nine_of20(c, sh, t0, t1):
    bg(sh)
    f = _flag_disc(c, sh, 62)
    tn = W(c, "nine", t0)
    for k in range(11):
        c.item(sh, GREYD(62), 720 + (k % 4) * 145, 395 + (k // 4) * 145, 1, None)
    for k in range(9):
        c.item(sh, f, 200 + (k % 3) * 145, 395 + (k // 3) * 145, 1, None if k == 0 else tn - .2 + k * .07, "pop")
    pen(c, sh, W(c, "top 20", t0) - .15, "9 of 20", 1545, 575, 160, INK, sfx="scribble")


# "Expand that list to 30, and the Premier League accounted for half of them."
def half_of30(c, sh, t0, t1):
    bg(sh)
    f = _flag_disc(c, sh, 62)
    te, th = W(c, "30,", t0), W(c, "accounted", t0)
    for k in range(15):
        c.item(sh, GREYD(62), 1070 + (k % 5) * 150, 340 + (k // 5) * 150, 1, None if k < 11 else te - .3 + (k - 11) * .1, "pop")
        c.item(sh, f, 250 + (k % 5) * 150, 340 + (k // 5) * 150, 1, None if k < 9 else th - .3 + (k - 9) * .1, "pop")
    printed(c, sh, W(c, "half", t0) - .05, "HALF OF THE TOP 30", 960, 860, 58, "tag")


# "That tells you something important."
def important(c, sh, t0, t1):
    bg(sh, "wall")
    h = char(c, sh, 960, 1000, 1.55, HOST, 0, "rest", "smile", t0, t1, 9)
    h.pose(t0 + .15, "present")


BENEATH = ("brighton", "bournemouth", "brentford", "palace", "fulham")


# "The Premier League’s greatest advantage isn’t necessarily the size of its giants."
def giants(c, sh, t0, t1):
    bg(sh, "sky")
    c.item(sh, stad(900), 960, 900, 1, None)
    for k, n in enumerate(("manutd", "liverpool", "arsenal")):
        c.item(sh, crest(n, 150, True), 600 + k * 360, 180, 1, W(c, "giants.", t0) - 1.2 + k * .2, "drop")


# "It’s the financial strength of the clubs beneath them."
def beneath(c, sh, t0, t1):
    bg(sh)
    sh.add(rect(200, 900, 1520, 14, INK, 0, 7))
    for k, n in enumerate(BENEATH):
        x = 340 + k * 310
        c.item(sh, crest(n, 150, True), x, 280, 1, None)
        c.item(sh, bundle(15, 220), x, 900, 1, t0 + .15 + k * .22, "up")


# "And that depth shows up in the transfer market."
def shop_window(c, sh, t0, t1):
    bg(sh, "sky")
    its = "".join(f'<g transform="translate({-300 + k * 200} -320) scale(1)">{shirt(col)}</g>' for k, col in enumerate((RED, GOLD, SKY, CLARET)))
    c.item(sh, Y.shopwindow(its, "TRANSFER MARKET"), 960, 890, 1.15, None)
    a = char(c, sh, 250, 1010, 1.2, SMALL, 1, "rest", "smile", t0, t1, 1)
    b = char(c, sh, 1670, 1010, 1.2, SMALL2, -1, "rest", "smile", t0, t1, 2)
    a.pose(t0 + .5, "point")
    b.pose(t0 + .9, "pointL")
    for k in range(4):
        c.item(sh, f'<g transform="scale(.8)">{Y.price_tag("£")}</g>', 625 + k * 230, 690, 1, W(c, "transfer", t0) - .4 + k * .15, "pop")


# "In the summer of 2026, Premier League clubs spent around £3.46 billion on transfer fees," / "another record."
def summer346(c, sh, t0, t1):
    bg(sh)
    c.item(sh, calendar("SUMMER", "2026", 1.0), 330, 260, 1, None)
    sh.add(rect(330, 940, 1260, 14, INK, 0, 7))
    ts = W(c, "spent", t0)
    for k in range(6):
        c.item(sh, bundle(7, 180), 450 + k * 204, 940, 1, t0 + .5 + k * .22, "up")
    pen(c, sh, W(c, "£3.46", t0) - .1, "£3.46 billion", 1110, 520, 170, INK, sfx="scribble")
    printed(c, sh, W(c, "record.", t0) - .1, "A RECORD", 1110, 260, 54, "red")


ENG = ((-5.4, 50.6), (3.2, 54.2))


def _deal(c, sh, t0, frm, to, a, b, photo, name, fee, t_ph, t_go, t_fee, dx):
    g = eu_map(c, sh, {"United Kingdom": "#D9C7E0"}, [(a, b)], ENG, dx=dx)
    x, y = g["points"][a]; u, v = g["points"][b]
    route(c, sh, g, f"{a}-{b}", t_go, .9, BRICK, 10)
    c.item(sh, crest(frm, 120, True), x, y, 1, None)
    c.item(sh, crest(to, 120, True), u, v, 1, None)
    return g


# "Two of the biggest deals were Manchester City paying a reported £116 million"
def anderson1(c, sh, t0, t1):
    bg(sh, "cork")
    tm, tf = W(c, "Manchester", t0), W(c, "£116", t0)
    c.item(sh, crest("mancity", 330, True), 560, 520, 1, tm - .7, "pop")
    sh.add("")
    c.item(sh, rect(-330, -130, 660, 260, WHITE, 6, 10) + T("£116 MILLION", 0, 28, 78), 1320, 520, 1, tf - .15, "pop", rot=2)


# "for Elliot Anderson from Nottingham Forest,"
def anderson2(c, sh, t0, t1):
    bg(sh, "cork")
    pic(c, sh, t0, "anderson", "Elliot Anderson", 560, 530, 600, 660, -3)
    c.item(sh, crest("forest", 230, True), 1140, 520, 1, W(c, "Nottingham", t0) - .15, "pop")
    arrow(c, sh, W(c, "Nottingham", t0) + .3, 1330, 520, 1450, 520, CREAM, 0, 16, .3)
    c.item(sh, crest("mancity", 230, True), 1640, 520, 1, None)


# "and Chelsea paying a reported £117 million"
def rogers1(c, sh, t0, t1):
    bg(sh, "cork")
    c.item(sh, crest("chelsea", 330, True), 560, 520, 1, None)
    c.item(sh, rect(-330, -130, 660, 260, WHITE, 6, 10) + T("£117 MILLION", 0, 28, 78), 1320, 520, 1, W(c, "£117", t0) - .15, "pop", rot=-2)


# "for Morgan Rogers from Aston Villa."
def rogers2(c, sh, t0, t1):
    bg(sh, "cork")
    pic(c, sh, t0, "rogers", "Morgan Rogers", 560, 530, 600, 660, 3)
    c.item(sh, crest("astonvilla", 230, True), 1140, 520, 1, W(c, "Aston", t0) - .15, "pop")
    arrow(c, sh, W(c, "Aston", t0) + .3, 1330, 520, 1450, 520, CREAM, 0, 16, .3)
    c.item(sh, crest("chelsea", 230, True), 1640, 520, 1, None)


# "Notice who received that money. Two other Premier League clubs."
def who_received(c, sh, t0, t1):
    bg(sh)
    tt = W(c, "Two", t0)
    sh.add(rect(330, 900, 1260, 14, INK, 0, 7))
    for k, (n, x) in enumerate((("forest", 640), ("astonvilla", 1280))):
        c.item(sh, bundle(13, 300), x, 900, 1, None if k == 0 else t0 + .15, "up")
        c.item(sh, crest(n, 190, True), x, 330, 1, tt - .1 + k * .3, "drop")


# "In the summer of 2026, more than a third of fee-paying transfers involving Premier League clubs" / "took place between English top-flight teams."
def third(c, sh, t0, t1):
    bg(sh)
    tm, tb = W(c, "more than a third", t0), W(c, "took place", t0)
    for k in range(18):
        x, y = 250 + (k % 6) * 165, 300 + (k // 6) * 235
        c.item(sh, shirt("#CDBE9C", s=.82), x, y, 1, None if k == 0 else t0 + .05 + k * .05, "pop", d=.3)
    for k in range(7):
        x, y = 250 + (k % 6) * 165, 300 + (k // 6) * 235
        c.item(sh, shirt(PURPLE, s=.82), x, y, 1, tm + k * .14, "pop", d=.3)
    pen(c, sh, W(c, "third", t0) - .2, "over 1/3", 1520, 520, 160, INK, sfx="scribble")
    c.item(sh, pl_badge(110, False), 1520, 730, 1, tb, "pop")


# "Money that one club spends becomes income that another can use to strengthen its own squad."
def passes_on(c, sh, t0, t1):
    bg(sh, "wall")
    tb, ts = W(c, "becomes", t0), W(c, "strengthen", t0)
    a = char(c, sh, 380, 1000, 1.35, SMALL2, 1, "rest", "smile", t0, t1, 1)
    b = char(c, sh, 1030, 1000, 1.35, SMALL, -1, "rest", "smile", t0, t1, 2)
    i = c.item(sh, sack("£", 1.3), 820, 1000, 1, None)
    slide(c, i, tb - .4, .9, -240, 0, 0, 0)
    b.feel(tb + .5, "happy")
    q = player(c, sh, "brick", 1960, 1000, 1.3, -1, "rest", "smile", 9, 1, t0, t1, 3)
    q.walk(ts - .4, ts + 1.1, 1520)
    q.pose(ts + 1.2, "wave")


# "That creates a cycle. More money attracts better players. Better players make the league more appealing. A more appealing league earns more money."
def cycle(c, sh, t0, t1):
    bg(sh)
    t = [t0 + .02, W(c, "better players.", t0) - .1, W(c, "appealing.", t0) - .3]
    pts = ((960, 250), (1400, 800), (520, 800))
    arcs = (("M1110 270 Q1400 330 1420 600", 1420, 600, 90), ("M1220 860 Q960 960 710 860", 710, 860, 205), ("M500 600 Q520 330 800 265", 800, 265, -12))
    starts = (W(c, "attracts", t0) - .1, W(c, "Better players", t0) + .7, W(c, "A more appealing", t0) + .9)
    for (d, x, y, a), s_ in zip(arcs, starts):
        stroke(c, sh, s_, d, .6, BRICK, 14, 900)
        c.item(sh, f'<g transform="rotate({a})"><path d="M-34 -30 L6 0 L-34 30" fill="none" stroke="{BRICK}" stroke-width="14" stroke-linecap="round" stroke-linejoin="round"/></g>', x, y, 1, s_ + .5, "pop", d=.2)
    ic = (f'<g transform="translate(0 72)">{bundle(5, 170)}</g>', f'<g transform="scale(.95)">{shirt(RED, T("10", 0, 44, 62, WHITE))}</g>', tv(190, 114, pitch_tv(190, 114), stand=False))
    for k, (x, y) in enumerate(pts):
        c.item(sh, f'<circle r="150" fill="{WHITE}" {p.S}/>' + ic[k], x, y, 1, t[k] if k else None, "pop")
    te = W(c, "earns", t0)
    coins_fly(c, sh, te, 960, -40, 960, 230, 5, .15, .45, 36, 0)


# "Other leagues aren’t just competing against the money English football has earned."
def against_money(c, sh, t0, t1):
    bg(sh, "wall")
    a = char(c, sh, 420, 1000, 1.3, ABROAD, 1, "rest", "flat", t0, t1, 1)
    for k, n in enumerate((6, 11, 15, 11, 6)):
        c.item(sh, bundle(n, 180), 900 + k * 195, 1000, 1, None if k == 2 else t0 + .1 + abs(k - 2) * .15, "up")
    c.item(sh, pl_badge(140), 1290, 290, 1, None)
    a.look_at(t0 + .6, .5, -1).feel(t0 + 1.2, "worried")


# "They’re competing against the football that money has already bought."
def against_team(c, sh, t0, t1):
    bg(sh, "wall")
    a = char(c, sh, 420, 1000, 1.3, ABROAD, 1, "rest", "frown", t0, t1, 1)
    tb = W(c, "football", t0)
    for k, kt in enumerate(("ars", "mci", "che", "avl")):
        q = player(c, sh, kt, 860 + k * 270, 1000, 1.2, 0, "rest", "smile", (10, 9, 7, 8)[k], k, t0, t1, 3 + k)
        q.pose(tb - .3 + k * .15, ("fistup", "hips", "celebrate", "fistup")[k])
    c.item(sh, pl_badge(140), 1290, 290, 1, None)
