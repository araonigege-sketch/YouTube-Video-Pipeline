"""Part 2: England before 1992, the breakaway, and a company owned by its clubs."""
from bench import *
import places as PL


# "English football then looked very different."
def muddy(c, sh, t0, t1):
    PL.pitch(sh, False, "", INK2, .8, roof=True, muddy=True, seed=7)
    a = player(c, sh, "brick", 560, 1000, 1.25, 1, "rest", "flat", None, 1, t0, t1, 1)
    b = player(c, sh, "plain", 1300, 1000, 1.25, -1, "rest", "flat", None, 4, t0, t1, 2)
    a.walk(t0 + .05, t0 + 1.8, 760)
    b.walk(t0 + .15, t0 + 1.8, 1120)
    i = c.item(sh, p.football(34), 940, 965, 1, None)
    slide(c, i, t0 + .05, 1.7, -190, 0, 0, 0)


# "Many grounds were old and in need of rebuilding."
def old_ground(c, sh, t0, t1):
    bg(sh, "grey")
    c.item(sh, Y.old_stadium(1240), 960, 900, 1, None)
    tn = W(c, "need", t0)
    for k, (x, y) in enumerate(((560, 560), (1290, 540), (980, 520))):
        i = c.item(sh, rect(-32, -22, 64, 44, "#BFAE8C", 5, 4), x, y, 1, None)
        fall(c, i, tn - .1 + k * .3, .5, 370)


# "English clubs had only recently returned from a ban on European competition."
def ban(c, sh, t0, t1):
    g = eu_map(c, sh, None, [("london", "madrid"), ("london", "milan"), ("london", "munich")], ((-12, 36), (26, 58)))
    tr = W(c, "returned", t0)
    x, y = g["points"]["london"]
    for k, d in enumerate(("madrid", "milan", "munich")):
        route(c, sh, g, f"london-{d}", tr - .1 + k * .2, 1.0)
        q = g["points"][d]
        c.item(sh, stad(130), q[0], q[1] + 24, 1, None)
    i = c.item(sh, padlock(1.5), x + 10, y - 10, 1, None)
    fall(c, i, tr - .3, .7, 900)


# "And television money was a fraction of what it would become."
def fraction(c, sh, t0, t1):
    bg(sh)
    tb = W(c, "become.", t0)
    sh.add(rect(300, 900, 1320, 14, INK, 0, 7))
    c.item(sh, Y.tv90s(p.pitch_mini(280, 220)), 520, 900, 1.05, None)
    c.item(sh, bundle(1, 280), 960, 900, 1, t0 + .3, "pop")
    c.item(sh, f'<rect x="-150" y="-650" width="300" height="650" rx="10" fill="{EURO}" opacity=".25"/><rect x="-150" y="-650" width="300" height="650" rx="10" fill="none" {p.S} stroke-dasharray="22 16"/>', 1400, 900, 1, tb - .6, "up")


# "After the Taylor Report,"
def taylor(c, sh, t0, t1):
    bg(sh, "desk")
    c.item(sh, book("", 560, 740, INK2, T("THE TAYLOR", 16, -90, 70, WHITE) + T("REPORT", 16, 0, 70, WHITE) + rect(-120, 60, 272, 8, MUSTARD, 0, 4)), 960, 540, 1, None, rot=-3)


# "the biggest clubs began moving to all-seater stadiums,"
def seats(c, sh, t0, t1):
    bg(sh)
    ts = W(c, "all-seater", t0) - .5
    seat = rect(-54, -120, 108, 92, RED, 5, 16) + rect(-60, -40, 120, 34, RED, 5, 12) + rect(-46, -8, 14, 48, INK, 0, 3) + rect(32, -8, 14, 48, INK, 0, 3)
    for r_ in range(3):
        sh.add(rect(160 - r_ * 0, 420 + r_ * 220, 1600, 18, "#CDBE9C", 5, 4))
        for k in range(11):
            c.item(sh, seat, 230 + k * 146, 380 + r_ * 220, 1, None if r_ == 0 and k < 3 else t0 + .15 + (r_ * 11 + k) * .055, "pop", d=.3)


# "just as a new kind of subscription television was arriving."
def dish(c, sh, t0, t1):
    bg(sh, "sky")
    ts = W(c, "subscription", t0)
    for x, col in ((420, "#DABBA3"), (960, "#CDBE98"), (1500, "#D2A99A")):
        sh.add(f'<g transform="translate({x} 890)">{house(1.75, col, NAVY)}</g>')
    d = f'<path d="M0 0 L40 40" {p.S} stroke-width="10"/><path d="M-70 -60 Q-60 50 50 60 Q40 -30 -70 -60 Z" fill="{WHITE}" {p.S}/><line x1="-10" y1="0" x2="44" y2="-50" {p.S} stroke-width="6"/><circle cx="46" cy="-52" r="10" fill="{RED}"/>'
    for k, x in enumerate((420, 960, 1500)):
        c.item(sh, d, x + 210, 560, 1, None if k == 0 else ts - .5 + k * .35, "drop")


# "In 1992, the 22 clubs of the old First Division" / "broke away from the Football League and formed the Premier League."
def breakaway(c, sh, t0, t1):
    bg(sh)
    tb = W(c, "broke", t0)
    c.item(sh, sign("FOOTBALL LEAGUE", 560, 96, INK2, WHITE, 46), 480, 200, 1, None)
    k0 = c.item(sh, calendar("", "1992", 1.1, PURPLE), 1420, 600, 1, None)
    c.hide(k0, tb - .15, .15)
    for k in range(22):
        x, y = 210 + (k % 6) * 110, 380 + (k // 6) * 150
        i = c.item(sh, gshield(GCOLS[k % 8], 78), x, y, 1, t0 + .1 + k * .06, "pop")
        slide(c, i, tb - .05 + (k % 6) * .05, .9, 0, 0, 870, 0)
    c.item(sh, pl_badge(190, False), 1370, 200, 1, W(c, "formed", t0), "pop")


# "Its first television deal, with Sky for live matches and the BBC for highlights,"
def first_deal(c, sh, t0, t1):
    bg(sh)
    tb = W(c, "BBC", t0)
    c.item(sh, telly(560, 330, "sky", 130), 520, 480, 1, None)
    c.item(sh, telly(560, 330, "bbc", 90), 1400, 480, 1, tb - .25, "pop")
    printed(c, sh, W(c, "live", t0) - .05, "LIVE MATCHES", 520, 790, 50)
    printed(c, sh, W(c, "highlights,", t0) - .05, "HIGHLIGHTS", 1400, 790, 50)


# "was worth £304 million over five years."
def deal304(c, sh, t0, t1):
    bg(sh)
    sh.add(rect(360, 860, 1200, 14, INK, 0, 7))
    for k in range(5):
        c.item(sh, bundle(5, 200), 480 + k * 240, 860, 1, None if k == 0 else t0 + .1 + k * .14, "up")
    pen(c, sh, W(c, "£304", t0) - .1, "£304 million", 960, 480, 170, INK, sfx="scribble")
    printed(c, sh, W(c, "five", t0) - .05, "OVER FIVE YEARS", 960, 950, 46, "pill")


# "Sky mattered."
def sky_mattered(c, sh, t0, t1):
    bg(sh, "wall")
    c.item(sh, telly(820, 460, "sky", 200), 960, 480, 1, None)
    ch = char(c, sh, 330, 1000, 1.2, FAN_AR, 1, "rest", "smile", t0, t1, 4)
    ch.pose(t0 + .3, "fistup")


# "But the more important decision was how the clubs organised themselves."
def round_table(c, sh, t0, t1):
    bg(sh, "wall")
    c.item(sh, pl_badge(170, False), 960, 180, 1, None)
    for k, lk in enumerate((MUP, SMALL, ARP, LIP, SMALL2)):
        ch = char(c, sh, 340 + k * 310, 1040, 1.15, lk, (1, 1, 0, -1, -1)[k], "rest", "flat", t0, t1, k)
        ch.look_at(t0 + .5 + k * .15, (.6, .4, 0, -.4, -.6)[k], 0).feel(W(c, "organised", t0) + k * .1, "pleased")
    sh.add(PL.table(960, 800, 1640))


# "The Premier League is a company owned by the clubs playing in it."
def company(c, sh, t0, t1):
    bg(sh, "sky")
    to = W(c, "owned", t0)
    win = "".join(rect(-190 + k * 104, -470 + r * 110, 66, 70, SOFT_BLUE, 4, 4) for r in range(3) for k in range(4))
    c.item(sh, rect(-240, -720, 480, 720, WHITE, 6, 6) + win + rect(-50, -130, 100, 130, DARKWOOD, 5) + f'<g transform="translate(0 -600)">{pl_badge(140, False)}</g>', 960, 890, 1, None)
    for k, n in enumerate(("arsenal", "everton", "leeds", "liverpool", "manutd", "newcastle", "wolves", "chelsea")):
        x, y = ((190, 300), (420, 420), (190, 560), (420, 690), (1730, 300), (1500, 420), (1730, 560), (1500, 690))[k]
        c.item(sh, disc(n, 116), x, y, 1, to - .2 + k * .1, "pop")


# "Each of the 20 clubs holds one share and one vote."
def share_vote(c, sh, t0, t1):
    bg(sh, "desk")
    c.item(sh, cert("ONE SHARE", 780, 500), 620, 540, 1, None, rot=-3)
    c.item(sh, vote(2.6), 1430, 540, 1, W(c, "one vote", t0) - .1, "up", rot=3)


# "Most major decisions need the support of at least 14 of them."
def fourteen(c, sh, t0, t1):
    bg(sh)
    ta = W(c, "at least", t0)
    grid(c, sh, PL20, 300, 270, 5, 190, 190, None, 0, lambda n: disc(n, 100))
    for k in range(14):
        c.item(sh, p.tick(46), 300 + (k % 5) * 190 + 58, 270 + (k // 5) * 190 + 54, 1, t0 + .6 + k * .11, "pop", d=.25)
    pen(c, sh, W(c, "14", t0) - .1, "14 of 20", 1500, 580, 170, INK, sfx="scribble")


# "The Football Association holds a special share of its own."
def fa_share(c, sh, t0, t1):
    bg(sh, "desk")
    c.item(sh, cert("SPECIAL SHARE", 900, 580, CREAM, CREAM, T("THE FOOTBALL ASSOCIATION", 0, -190, 44, INK2)), 960, 540, 1, None, rot=-2)
    c.item(sh, f'<circle r="96" fill="{RED}" {p.S}/><circle r="76" fill="none" stroke="{WHITE}" stroke-width="5"/>' + T("THE FA", 0, 13, 36, WHITE), 1230, 650, 1, W(c, "special", t0), "stamp", rot=-8)


# "And when a club is relegated, it surrenders its share," / "with the incoming club receiving one."
def pass_share(c, sh, t0, t1):
    bg(sh, "wall")
    ts, ti = W(c, "surrenders", t0), W(c, "with the incoming", t0)
    PLX = 960
    second = t0 > ts + .5
    c.item(sh, pl_badge(150, False), 960, 190, 1, None)
    m = char(c, sh, 960, 1000, 1.35, PLM, 1 if second else -1, "rest", "flat", t0, t1, 1)
    a = char(c, sh, 400, 1000, 1.3, WOP, 1, "rest", "flat", t0, t1, 2)
    b = char(c, sh, 1520, 1000, 1.3, SMALL, -1, "rest", "smile", t0, t1, 3)
    c.item(sh, disc("wolves", 130), 400, 300, 1, None)
    c.item(sh, shield("#5C9A57", 130) + up(WHITE, .62), 1520, 300, 1, None)
    k = c.item(sh, cert("ONE SHARE", 230, 150), 1290 if second else 730, 720, 1, None)
    if second:
        slide(c, k, W(c, "incoming", t0), .8, -330 + 100, 0, 0, 0)
        b.pose(W(c, "receiving", t0) - .2, "celebrate").feel(W(c, "receiving", t0) - .2, "happy")
        a.feel(t0, "sad")
    else:
        slide(c, k, ts, .9, -190, 0, 0, 0)
        a.feel(ts, "sad")


# "That means a newly promoted club has exactly the same vote" / "as Manchester United, Liverpool or Arsenal."
def same_vote(c, sh, t0, t1):
    bg(sh)
    tm = W(c, "as Manchester", t0)
    second = t0 > tm - .5
    xs = (330, 750, 1170, 1590)
    c.item(sh, shield("#5C9A57", 170) + up(WHITE, .8), xs[0], 310, 1, None)
    c.item(sh, vote(1.7), xs[0], 680, 1, W(c, "same vote", t0) - .1 if not second else None, "pop")
    printed(c, sh, W(c, "promoted", t0) - .1 if not second else t0, "PROMOTED CLUB", xs[0], 940, 40, "tag")
    if second:
        for k, (n, w) in enumerate((("manutd", "Manchester"), ("liverpool", "Liverpool"), ("arsenal", "Arsenal"))):
            t = W(c, w, t0) - .1
            c.item(sh, crest(n, 180), xs[k + 1], 310, 1, t if k else None, "pop")
            c.item(sh, vote(1.7), xs[k + 1], 680, 1, t + .15, "pop")


# "The richest clubs can’t simply impose what they want."
def cant_impose(c, sh, t0, t1):
    bg(sh, "wall")
    tc = W(c, "can’t", t0)
    c.item(sh, bundle(5, 520), 480, 1000, 1, None)
    a = char(c, sh, 480, 875, 1.15, MUP, 1, "point", "open", t0, t1, 1)
    for k, lk in enumerate((SMALL, SMALL2, WOP)):
        ch = char(c, sh, 1050 + k * 300, 1000, 1.25, lk, -1, "rest", "flat", t0, t1, 2 + k)
        ch.shake_head(tc + k * .12, 3).pose(tc + k * .12, "cross")
    a.feel(tc + .5, "worried").pose(tc + .6, "rest")


pass_share2, same_vote2 = pass_share, same_vote
