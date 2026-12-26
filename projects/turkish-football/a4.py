"""Part 4: members elect the president, and nobody wins an election on restraint."""
from bench import *


# "Now, you might reasonably assume that clubs in this position would want to spend less on footballers."
def spend_less(c, sh, t0, t1):
    bg(sh, "wall")
    ts = W(c, "spend less", t0)
    sh.add(rect(980, 250, 720, 550, SOFT_BLUE, 7, 6) + rect(940, 200, 800, 80, GSR, 6, 8) + T("TRANSFER MARKET", 1340, 258, 48, WHITE))
    for k, (kt, col) in enumerate((("9", SKY), ("10", MUSTARD), ("7", BRICK))):
        c.item(sh, shirt(col, T(kt, 0, 30, 60, WHITE), 1.1), 1130 + k * 210, 500, 1, t0 + .3 + k * .9, "pop")
    ch = char(c, sh, 560, 1000, 1.5, BJP, 1, "think", "flat", t0, t1, 1)
    ch.look_at(t0 + .3, .9, -.2)
    ch.pose(ts - .3, "cross").shake_head(ts, 3).look_at(ts, -.5, 0)


# "But that overlooks something rather important about Turkish football."
def overlooks(c, sh, t0, t1):
    ist_bg(sh, 860)
    for k, lk in enumerate(PRES):
        ch = char(c, sh, 420 + k * 360, 1010, 1.3, lk, 0, "rest", "flat", t0, t1, k)
        ch.look_at(t0 + .5 + k * .3, (1, 1, -1, -1)[k], 0)
        ch.pose(t0 + 1.4 + k * .2, "cross")


# "Spending less becomes much harder when your rivals refuse to do the same."
def rivals(c, sh, t0, t1):
    bg(sh, "wall")
    tr = W(c, "rivals", t0)
    a = char(c, sh, 330, 1000, 1.3, BJP, 1, "cross", "flat", t0, t1, 1)
    for k, (lk, col, n) in enumerate(((GSP, "gs", "9"), (FBP, "fb", "10"), (TSP, "ts", "11"))):
        x = 900 + k * 370
        ch = char(c, sh, x, 1000, 1.3, lk, -1, "rest", "smile", t0, t1, 5 + k)
        t = tr - .3 + k * .35
        ch.pose(t, "holdup").feel(t, "happy")
        hx, hy = hand_xy(x, 1000, 1.3, "holdup")
        c.item(sh, kit_shirt(col, n, .95), hx, hy - 80, 1, t + .1, "pop")
    a.feel(tr + .4, "worried").look_at(tr, 1, -.2)
    a.pose(tr + 1.3, "shrug")


# "Galatasaray, Fenerbahçe, Beşiktaş and Trabzonspor"
def four_map(c, sh, t0, t1):
    g = tr_map(c, sh)
    ix, iy = g["points"]["istanbul"]
    tx, ty = g["points"]["trabzon"]
    sh.add(f'<circle cx="{ix}" cy="{iy}" r="14" fill="{INK}"/><circle cx="{tx}" cy="{ty}" r="14" fill="{INK}"/>')
    for n, w, x, y, px, py in (("galatasaray", "Galatasaray,", 150, 150, ix, iy), ("fenerbahce", "Fenerbahçe,", 385, 150, ix, iy), ("besiktas", "Beşiktaş", 620, 150, ix, iy), ("trabzonspor", "Trabzonspor", tx, 170, tx, ty)):
        t = t0 + .02 if n == "galatasaray" else W(c, w, t0) - .15
        stroke(c, sh, t, f"M{x} {y} L{px} {py}", .3, INK, 6, 600)
        c.item(sh, crest(n, 135, True), x, y, 1, t, "pop")
    printed(c, sh, t0 + .3, "ISTANBUL", ix - 10, iy + 120, 40, "plain")
    printed(c, sh, W(c, "Trabzonspor", t0) + .2, "TRABZON", tx, ty + 60, 40, "plain")


# "each run a football company listed on the Istanbul stock exchange."
def listed(c, sh, t0, t1):
    bg(sh, "wall")
    tl = W(c, "listed", t0)
    sh.add(rect(330, 170, 1260, 720, "#24323A", 8, 18))
    printed(c, sh, tl, "ISTANBUL STOCK EXCHANGE", 960, 100, 46, "plain")
    r = random.Random(4)
    for k, n in enumerate(CLUBS):
        y = 270 + k * 172
        c.item(sh, f'<circle r="66" fill="{WHITE}"/>' + logo(n, 0, 0, 96), 460, y, 1, None)
        v, pts = 0, []
        for q in range(23):
            v = max(-48, min(48, v + r.uniform(-26, 26)))
            pts.append(f"{600 + q * 41} {y + v:.0f}")
        stroke(c, sh, t0 + .2 + k * .2, "M" + " L".join(pts), 2.4, (GSY, FBY, WHITE, TSB)[k], 8, 2200)


# "But the clubs that control those companies are member-based associations."
def members(c, sh, t0, t1):
    bg(sh, "wall")
    tm = W(c, "member-based", t0)
    c.item(sh, crest("galatasaray", 270, True), 960, 270, 1, None)
    for k, lk in enumerate((FAN_GS, KID, FAN_GS2, FAN_BJ, TENANT)):
        lk = dict(lk, scarf=(GSY, GSR)[k % 2])
        x = 320 + k * 320
        ch = char(c, sh, x, 1000, 1.05, lk, 0, "rest", "smile", t0, t1, k)
        t = tm - .3 + k * .14
        ch.pose(t, "holdup")
        hx, hy = hand_xy(x, 1000, 1.05, "holdup")
        c.item(sh, rect(-52, -34, 104, 68, GSR, 5, 8) + f'<circle cx="-26" r="15" fill="{CREAM}"/>' + rect(-2, -14, 42, 8, CREAM, 0, 4) + rect(-2, 6, 30, 8, CREAM, 0, 4), hx, hy - 26, 1, t + .12, "pop")


# "And the members elect the president. That shapes everything."
def elect(c, sh, t0, t1):
    bg(sh, "wall")
    te, tp, ts = W(c, "elect", t0), W(c, "president.", t0), W(c, "shapes", t0)
    c.item(sh, ballot(1.5, f'<g transform="translate(0 -100)">{logo("galatasaray", 0, 0, 110)}</g>'), 960, 1000, 1, None)
    for k, (lk, x) in enumerate(((FAN_GS, 420), (FAN_GS2, 640))):
        char(c, sh, x, 1000, 1.25, lk, 1, "present", "smile", t0, t1, k)
    for k in range(4):
        i = c.item(sh, rect(-48, -34, 96, 68, WHITE, 5, 4) + p.tick(34, MONEY), 960, 440, 1, te - .5 + k * .38, "drop")
        move(c, i, te - .1 + k * .38, .3, 0, 0, 0, 230, 1, .5, "power2.in")
        c.hide(i, te + .15 + k * .38, .08)
    b = char(c, sh, 1450, 1000, 1.4, GSP, -1, "rest", "smile", t0, t1, 7)
    b.pose(tp, "celebrate").feel(tp, "happy")


def _hustings(c, sh, t0, t1, lk, pose, mouth, back, happy_t=None):
    """A candidate at a lectern (left) and the members, seen from behind on the right."""
    bg(sh, "wall")
    ch = char(c, sh, 560, 960, 1.45, lk, 1, pose, mouth, t0, t1, 1)
    sh.add(rect(400, 700, 320, 380, DARKWOOD, 6, 10) + f'<circle cx="560" cy="850" r="86" fill="{WHITE}" {p.S} stroke-width="5"/>' + logo("fenerbahce", 560, 850, 140))
    fs = [char(c, sh, 990 + k * 235, 1060, 1.15, dict(f, scarf=(FBY, FBN)[k % 2]), -1, "rest", "flat", t0, t1, 10 + k) for k, f in enumerate((FAN_FB, FAN_FB2, KID, TENANT))]
    return ch, fs


# "A president promising five years of financial restraint"
def restraint(c, sh, t0, t1):
    ch, fs = _hustings(c, sh, t0, t1, BJP, "present", "flat", None)
    tf = W(c, "financial", t0)
    printed(c, sh, tf - .1, "FINANCIAL RESTRAINT", 560, 190, 48, "card")
    for k, f in enumerate(fs):
        f.look_at(tf + .1 * k, (.6, -.6, .4, -.8)[k], .7)
        if k % 2:
            f.feel(tf + .3, "sad")


# "will struggle to excite voters the way one promising a world-class striker can."
def striker(c, sh, t0, t1):
    ch, fs = _hustings(c, sh, t0, t1, FBP, "holdup", "grin", None)
    tw = W(c, "world-class", t0)
    hx, hy = hand_xy(560, 960, 1.45, "holdup")
    c.item(sh, kit_shirt("fb", "9", 1.55), hx + 10, hy - 120, 1, tw - .3, "pop")
    for k, f in enumerate(fs):
        f.pose(tw + .1 + k * .1, "celebrate").feel(tw + .1 + k * .1, "happy")
        f.jump(tw + .5 + k * .1)


# "At an ordinary business, the chief executive who saves €30 million might be considered a genius."
def genius(c, sh, t0, t1):
    bg(sh, "wall")
    ts, tg = W(c, "saves", t0), W(c, "genius.", t0)
    ch = char(c, sh, 900, 1000, 1.5, BOSS, 0, "rest", "smile", t0, t1, 1)
    c.item(sh, sack("€", 1.45), 1330, 1000, 1, ts, "drop")
    pen(c, sh, ts + .2, "€30 million", 1450, 560, 130, INK, sfx="scribble")
    for k, (lk, x) in enumerate(((BANKER, 330), (TAXMAN, 600))):
        q = char(c, sh, x, 1000, 1.3, lk, 1, "rest", "flat", t0, t1, 5 + k)
        q.pose(tg - .5 + k * .15, "celebrate").feel(tg - .5, "happy")
    ch.feel(tg - .2, "happy").pose(tg - .2, "hips")


# "At a football club desperate to win the league, he might be accused of lacking ambition."
def no_ambition(c, sh, t0, t1):
    bg(sh, "wall")
    ta = W(c, "accused", t0)
    b = char(c, sh, 960, 1000, 1.5, GSP, 0, "rest", "smile", t0, t1, 1)
    c.item(sh, sack("€", 1.45), 1330, 1000, 1, None)
    for k, (lk, x, f) in enumerate(((FAN_GS, 270, 1), (FAN_GS2, 570, 1), (dict(KID, scarf=GSR), 1650, -1))):
        q = char(c, sh, x, 1000, 1.3 if k < 2 else 1.1, lk, f, "rest", "flat", t0, t1, 5 + k)
        q.pose(ta - .3 + k * .15, "fistup").feel(ta - .3, "angry")
    b.feel(ta, "worried").pose(ta, "shrug")
    printed(c, sh, W(c, "lacking", t0) - .1, "NO AMBITION?", 960, 170, 50, "red")


# "Look at Fenerbahçe, which hadn’t won the league since 2014."
def since2014(c, sh, t0, t1):
    bg(sh, "wall")
    tw = W(c, "hadn’t", t0)
    sh.add(rect(560, 190, 800, 700, DARKWOOD, 7, 10) + rect(600, 230, 720, 620, "#EADFC3", 5) + rect(600, 530, 720, 18, DARKWOOD, 4))
    c.item(sh, crest("fenerbahce", 190, True), 960, 390, 1, None)
    c.item(sh, Y.trophy("big"), 780, 850, .62, None)
    c.item(sh, f'<g fill="none" stroke="{INK2}" stroke-width="4" opacity=".6"><path d="M0 0 L-180 0 M0 0 L-160 90 M0 0 L-90 160 M0 0 L0 180"/><path d="M-60 0 Q-54 34 -34 60 Q-20 64 0 66 M-120 0 Q-104 60 -66 116 Q-34 126 0 130"/></g>', 1318, 550, 1, tw, "fade")
    printed(c, sh, tw + .5, "2014", 1090, 780, 60, "plain")


# "Between September 2025 and June 2026, the club went through three presidents."
def three_presidents(c, sh, t0, t1):
    bg(sh, "wall")
    tt = W(c, "three", t0)
    c.item(sh, crest("fenerbahce", 140, True), 960, 150, 1, None)
    c.item(sh, armchair(FBN, 1.5), 960, 1010, 1, None)
    d = (tt - t0) / 2
    for k, lk in enumerate((dict(TSP, tie=FBY, pocket=None), dict(BJP, tie=FBY), FBP)):
        ch = char(c, sh, 960, 1010, 1.35, lk, 0, "rest", ("flat", "flat", "smile")[k], t0, t1, k)
        if k:
            ch.enter(t0 + k * d - .1, "right", .5)
        if k < 2:
            ch.move(t0 + (k + 1) * d - .35, .5, x=-300, ease="power2.in")
    printed(c, sh, tt - .05, "THREE PRESIDENTS", 960, 325, 50, "red")


# "The man elected in June, Aziz Yıldırım,"
def yildirim(c, sh, t0, t1):
    bg(sh, "cork")
    ty = W(c, "Aziz", t0)
    if PH("yildirim"):
        pic(c, sh, ty - .2, "yildirim", "Aziz Yıldırım", 960, 520, 600, 600, -2)
    else:
        c.item(sh, rect(-430, -230, 860, 460, WHITE, 6, 10) + logo("fenerbahce", 0, -70, 230) + T("AZİZ YILDIRIM", 0, 150, 72), 960, 540, 1, t0 + .15, "drop", rot=-2)


# "had included a promise to sign two leading strikers in his campaign."
def two_strikers(c, sh, t0, t1):
    bg(sh)
    tt = W(c, "two leading", t0)
    st = lambda n: kit_shirt("fb", n, 2.6)
    for k in range(2):
        c.item(sh, st("9"), 660 + k * 600, 500, 1, (t0 + .02, tt - .1)[k], "drop")
    printed(c, sh, W(c, "campaign.", t0) - .3, "CAMPAIGN PROMISE", 960, 860, 50, "pill")
