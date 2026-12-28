"""Part 9: subscribe; and why the clubs inside this machine still lose money."""
from bench import *
import places as PL


# "By the way, if you enjoy understanding the business decisions that shape what happens on the pitch," / "consider subscribing to Football Telly."
def cta(c, sh, t0, t1):
    bg(sh, "wall")
    ts = W(c, "consider subscribing", t0)
    h = char(c, sh, 640, 1000, 1.5, HOST, 1, "rest", "smile", t0, t1, 20)
    h.pose(t0 + .4, "present")
    a, _ = big_sheet(330, 430, 6, "£")
    s1 = c.item(sh, a, 1180, 500, 1, W(c, "business", t0) - .3, "up", rot=-4)
    s2 = c.item(sh, rect(-180, -130, 360, 260, "#6FA36A", 6, 10) + pitch_tv(340, 240), 1570, 500, 1, W(c, "pitch,", t0) - .5, "up", rot=3)
    c.hide(s1, ts - .1, .15)
    c.hide(s2, ts - .1, .15)
    c.item(sh, rect(-290, -74, 580, 148, RED, 7, 74) + T("SUBSCRIBE", 0, 25, 74, WHITE), 1360, 520, 1, ts + .1, "pop", sfx="ding")
    h.pose(ts, "point").mouth(ts, "grin").pose(ts + 1.1, "wave")


# "Most of football’s biggest stories start long before kick-off."
def before_kickoff(c, sh, t0, t1):
    PL.pitch(sh, False, "", INK2, 0.0, seed=3)
    c.item(sh, p.football(60), 960, 870, 1, None)
    c.item(sh, p.clock(105), 960, 370, 1, t0 + 1.4, "drop")


# "And perhaps the strangest thing about the Premier League’s business model is that, despite all its commercial intelligence,"
def strangest(c, sh, t0, t1):
    bg(sh, "sky")
    ti = W(c, "commercial", t0)
    win = "".join(rect(-320 + k * 116, -430 + r * 120, 70, 76, "#F3DE8A", 4, 4) for r in range(3) for k in range(6))
    c.item(sh, rect(-370, -660, 740, 660, WHITE, 7, 6) + win + rect(-60, -110, 120, 110, DARKWOOD, 5), 960, 890, 1, None)
    c.item(sh, pl_badge(130, False), 960, 340, 1, None)
    coins_fly(c, sh, t0 + .8, 330, 330, 700, 620, 9, .5, .7, 38, -120)
    coins_fly(c, sh, t0 + 1.0, 1590, 330, 1220, 620, 9, .5, .7, 38, -120)
    c.item(sh, p.bulb(), 1560, 330, 1.25, ti - .1, "pop")


# "many of the clubs inside it are still losing money."
def losing(c, sh, t0, t1):
    bg(sh)
    tl = W(c, "losing", t0)
    for k, n in enumerate(("everton", "chelsea", "newcastle", "wolves", "forest")):
        x = 320 + k * 320
        c.item(sh, gshield(GCOLS[k], 190), x, 380, 1, None if k == 0 else t0 + .08 * k, "pop")
        c.item(sh, down(RED, 1.4), x, 730, 1, tl - .2 + k * .12, "drop")


# "In the twenty twenty-four to twenty-five season, Premier League clubs earned a record £6.8 billion, according to Deloitte."
def earned68(c, sh, t0, t1):
    bg(sh)
    te = W(c, "earned", t0)
    sh.add(rect(330, 900, 1260, 14, INK, 0, 7))
    for k in range(5):
        c.item(sh, bundle(9, 220), 460 + k * 250, 900, 1, None if k == 0 else te - 1.0 + k * .2, "up")
    printed(c, sh, t0 + .1, "2024–25", 960, 150, 48, "pill")
    pen(c, sh, W(c, "£6.8", t0) - .1, "£6.8 billion", 960, 480, 170, INK, sfx="scribble")
    c.item(sh, logo("deloitte", 0, 0, 52), 1640, 1000, 1, W(c, "Deloitte.", t0) - .2, "pop")


# "They spent £4.4 billion of it on wages."
def wages44(c, sh, t0, t1):
    bg(sh, "wall")
    tw = W(c, "£4.4", t0)
    for k in range(5):
        c.item(sh, bundle(9, 165), 190 + k * 185, 1000, 1, None)
    for k, kt in enumerate(("mci", "ars", "che")):
        q = player(c, sh, kt, 1300 + k * 225, 1000, 1.1, 0, "rest", "smile", (9, 7, 10)[k], k, t0, t1, k)
        q.pose(tw + k * .12, "celebrate")
    for k in range(3):
        coins_fly(c, sh, t0 + .3 + k * .2, 560 + k * 150, 760, 1300 + k * 225, 480, 7, .2, .6, 34, -260)
    printed(c, sh, tw - .1, "£4.4 BILLION ON WAGES", 960, 150, 60, "card")


# "Together, they lost £948 million before tax."
def lost948(c, sh, t0, t1):
    bg(sh)
    c.item(sh, down(RED, 2.6), 430, 540, 1, None)
    pen(c, sh, W(c, "£948", t0) - .15, "£948 million", 1180, 530, 180, RED, sfx="scribble")
    printed(c, sh, W(c, "before", t0) - .05, "LOSS BEFORE TAX", 1180, 730, 48, "tag")


# "And their combined net debt was £3.6 billion."
def debt36(c, sh, t0, t1):
    bg(sh, "wall")
    td = W(c, "debt", t0)
    a = char(c, sh, 520, 1000, 1.4, SMALL, 1, "rest", "frown", t0, t1, 1)
    c.item(sh, chain(570, 975, 1010, 975) + f'<circle cx="1230" cy="770" r="230" fill="#3B4650" {p.S}/>', 0, 0, 1, None)
    c.item(sh, T("£3.6", 0, 5, 120, WHITE) + T("BILLION", 0, 85, 62, WHITE), 1230, 770, 1, W(c, "£3.6", t0) - .1, "stamp")
    printed(c, sh, td - .1, "NET DEBT", 1230, 420, 54, "red")
    a.look_at(t0 + .5, .5, .5).feel(td, "worried")


# "The Premier League can be extraordinarily good at generating money for its clubs" / "without making those clubs profitable."
def leaky(c, sh, t0, t1):
    bg(sh)
    tw = W(c, "without", t0)
    k = c.uid("bk")
    body = "M640 380 L720 900 H1200 L1280 380 Z"
    sh.add(f'<clipPath id="{k}"><path d="{body}"/></clipPath><path d="{body}" fill="{WHITE}"/><g clip-path="url(#{k})">')
    level(c, sh, 960, 900, 660, 240, 420, t0 + .3, tw - t0 - .5, MUSTARD)
    sh.add(f'</g><path d="{body}" fill="none" {p.S} stroke-width="8"/><path d="M640 380 Q960 60 1280 380" fill="none" {p.S} stroke-width="12"/>')
    sh.add(f'<g transform="translate(960 640)">{pl_badge(120)}</g>')
    coins_fly(c, sh, t0 + .1, 960, -40, 960, 460, 14, .3, .5, 34, 0)
    coins_fly(c, sh, t0 + .25, 860, -40, 860, 460, 12, .36, .5, 34, 0)
    for q, (x, y, x1) in enumerate(((730, 830, 560), (1190, 830, 1360))):
        sh.add(f'<circle cx="{x}" cy="{y}" r="22" fill="{INK}"/>')
        stroke(c, sh, tw - .1 + q * .15, f"M{x} {y} Q{x1} {y - 30} {x1} 1000", .35, MUSTARD, 26, 700)
        c.item(sh, f'<ellipse rx="130" ry="20" fill="{MUSTARD}"/>', x1, 1004, 1, tw + .3 + q * .15, "grow")


# "Part of the reason is competition."
def bidders(c, sh, t0, t1):
    bg(sh, "wall")
    q = player(c, sh, "must", 960, 1000, 1.45, 0, "hips", "smile", 9, 1, t0, t1, 1)
    a = char(c, sh, 380, 1000, 1.35, SMALL, 1, "rest", "flat", t0, t1, 2)
    b = char(c, sh, 1540, 1000, 1.35, SMALL2, -1, "rest", "flat", t0, t1, 3)
    for ch, x, t in ((a, 380, t0 + .25), (b, 1540, t0 + .75)):
        ch.pose(t, "holdup")
        hx, hy = hand_xy(x, 1000, 1.35, "holdup")
        c.item(sh, paddle("£", MUSTARD if x < 900 else WHITE, 150), hx, hy + 8, 1, t + .12, "pop")


# "When clubs receive more money, they face greater pressure to recruit better players."
def pressure(c, sh, t0, t1):
    bg(sh, "wall")
    tp = W(c, "pressure", t0)
    a = char(c, sh, 520, 1000, 1.4, SMALL, 1, "rest", "smile", t0, t1, 1)
    c.item(sh, sack("£", 1.35), 270, 1000, 1, W(c, "money,", t0) - .4, "drop")
    for k, lk in enumerate((FAN_AR, FAN_CL)):
        f = char(c, sh, 1130 + k * 400, 1000, 1.3, lk, -1, "rest", "flat", t0, t1, 3 + k)
        f.pose(tp - .5 + k * .15, "fistup").mouth(tp - .4 + k * .15, "open")
    a.feel(tp, "worried")


# "But there are only so many genuinely elite footballers."
def only_so_many(c, sh, t0, t1):
    bg(sh, "wall")
    to = W(c, "only", t0)
    sh.add(rect(800, 740, 320, 340, CREAM, 6) + T("1", 960, 870, 110, INK))
    q = player(c, sh, "must", 960, 740, 1.1, 0, "celebrate", "grin", 10, 1, t0, t1, 1)
    for k, n in enumerate(("mancity", "chelsea", "arsenal", "manutd", "liverpool", "spurs", "newcastle", "astonvilla")):
        c.item(sh, disc(n, 120), (230, 480, 230, 480, 1440, 1690, 1440, 1690)[k], (420, 560, 720, 860, 420, 560, 720, 860)[k], 1, t0 + .1 + k * .2, "pop")


# "So the price of signing them, and keeping them, goes up."
def price_up(c, sh, t0, t1):
    bg(sh)
    tk, tg = W(c, "keeping", t0), W(c, "goes up.", t0)
    sh.add(rect(330, 900, 1260, 14, INK, 0, 7))
    q = player(c, sh, "must", 420, 900, 1.25, 1, "rest", "smile", 10, 1, t0, t1, 1)
    for k, (n, t) in enumerate(((5, None), (10, tk - .5), (17, tg - .3))):
        c.item(sh, bundle(n, 230), 830 + k * 300, 900, 1, t, "up")
    c.item(sh, up(RED, 1.7), 1430, 330, 1, tg, "pop")


# "A lot of the money the league generates ends up with players, agents and the clubs that sell to England."
def ends_up(c, sh, t0, t1):
    bg(sh, "wall")
    tp, ta, tc = W(c, "players,", t0), W(c, "agents", t0), W(c, "clubs that", t0)
    q = player(c, sh, "mci", 480, 1000, 1.35, 0, "rest", "smile", 9, 1, t0, t1, 1)
    a = char(c, sh, 960, 1000, 1.35, dict(AGENT, **C.executive("charcoal", tie=None, pocket=BRICK)), 0, "rest", "flat", t0, t1, 2)
    b = char(c, sh, 1440, 1000, 1.35, ABROAD, 0, "rest", "flat", t0, t1, 3)
    c.item(sh, pl_badge(130), 960, 210, 1, None)
    for ch, x, t in ((q, 480, tp), (a, 960, ta), (b, 1440, tc)):
        coins_fly(c, sh, t - .9, 960 if x != 960 else 1110, 345, x + 150, 880, 4, .14, .55, 34, -40)
        c.item(sh, sack("£", 1.05), x + 150, 1000, 1, t - .1, "pop")
        ch.feel(t + .1, "happy")


def _jar(c, sh, x, lim, col, t_fill, t_line, h=640, txt=None, now=.92):
    base_ = 940
    level(c, sh, x, base_, 336, 40, h * now, t_fill if t_fill is not None else sh.t0 - 9, 1.3, col)
    sh.add(PL.glass_jar(x, base_, 340, h + 60))
    c.item(sh, rect(-215, -9, 430, 18, RED, 5, 6), x, base_ - h * lim, 1, t_line, "pop")


# "From the twenty twenty-six to twenty-seven season, the league introduced a new financial framework," / "with an 85% squad-cost threshold linked to football revenue and net player-trading results."
def framework(c, sh, t0, t1):
    bg(sh, "desk")
    c.item(sh, book("", 560, 740, PURPLE, f'<g transform="translate(16 -150)">{pl_badge(120)}</g>'), 720, 540, 1, None, rot=-3)
    c.item(sh, T("FINANCIAL", 16, 70, 66, WHITE) + T("RULES", 16, 150, 66, WHITE), 720, 540, 1, W(c, "financial", t0) - .2, "stamp", rot=-3)
    printed(c, sh, W(c, "twenty-six", t0) - .1, "FROM 2026–27", 1390, 540, 60, "pill")


def squad85(c, sh, t0, t1):
    bg(sh)
    ts, tr, tn = W(c, "squad-cost", t0), W(c, "revenue", t0), W(c, "net", t0)
    _jar(c, sh, 620, .85, EURO, t0 + .1, W(c, "85%", t0) + .3, now=.85)
    pen(c, sh, W(c, "85%", t0) - .1, "85%", 1290, 460, 200, RED, sfx="scribble")
    printed(c, sh, ts + .2, "SPENT ON THE SQUAD", 1290, 640, 50, "tag")
    printed(c, sh, tr - .3, "OF REVENUE + PLAYER TRADING", 1290, 750, 44, "plain")


# "Clubs competing in Europe also face UEFA’s stricter 70% limit."
def uefa70(c, sh, t0, t1):
    bg(sh)
    t7 = W(c, "70%", t0)
    for x, lim, t, lg in ((560, .85, None, "premierleague"), (1360, .70, t0 + .2, "uefa")):
        _jar(c, sh, x, lim, EURO, t, None if x < 900 else t7 - .2, h=560, now=lim)
        c.item(sh, badge(lg, 96), x, 170, 1, None if x < 900 else W(c, "UEFA’s", t0) - .2, "pop")
    printed(c, sh, t0 - 1, "85%", 895, 940 - 560 * .85, 84, "plain")
    printed(c, sh, t7 - .1, "70%", 1695, 940 - 560 * .70, 84, "plain")
