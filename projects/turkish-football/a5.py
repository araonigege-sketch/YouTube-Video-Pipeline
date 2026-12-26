"""Part 5: the banks' grip on the income, and the three ways out."""
from bench import *


# "But ambition needs money. And for years," / "Turkey’s biggest clubs had very little control over theirs."
def locked_money(c, sh, t0, t1):
    bg(sh, "wall")
    tl = W(c, "very little", t0)
    for k, (n, lk) in enumerate(zip(CLUBS, PRES)):
        x = 330 + k * 420
        ch = char(c, sh, x - 90, 1000, 1.2, lk, 1, "rest", "smile", t0, t1, k)
        c.item(sh, sack("₺", 1.25), x + 110, 1000, 1, t0 + .3 + k * .7, "drop")
        c.item(sh, padlock(1.05), x + 110, 905, 1, tl - .1 + k * .13, "drop")
        ch.feel(tl + .2 + k * .13, "worried").look_at(tl + .1, .8, .4)


# "After the lira crisis of 2018,"
def crisis2018(c, sh, t0, t1):
    bg(sh)
    sh.add(f'<path d="M260 180 V880 H1680" fill="none" {p.S} stroke-width="9"/>')
    stroke(c, sh, t0 + .1, "M280 320 L460 350 L620 340 L780 400 L920 420 L1040 470 L1130 700 L1200 640 L1290 740 L1420 710 L1600 760", 1.7, RED, 14, 2200)
    c.item(sh, coin(70, "₺"), 1600, 620, 1, t0 + 1.7, "pop")
    printed(c, sh, W(c, "2018,", t0) - .15, "2018", 1130, 950, 54, "pill")


# "the country’s banks agreed to restructure around $2 billion of club debt."
def restructure(c, sh, t0, t1):
    bg(sh)
    tr, ta = W(c, "restructure", t0), W(c, "around", t0)
    sh.add(rect(200, 880, 1520, 14, INK, 0, 7))
    c.item(sh, bank_front(1.25, "BANKS"), 520, 880, 1, None)
    c.item(sh, rect(-190, -300, 380, 440, WHITE, 6, 6) + T("LOANS", 0, -225, 50) + "".join(rect(-140, -170 + q * 46, (280, 280, 180, 280, 220)[q], 14, INK2, 0, 7, .35) for q in range(5)), 1330, 740, 1, tr - .3, "up")
    pen(c, sh, ta + .1, "$2 billion", 1330, 330, 160, INK, sfx="scribble")
    club_row(c, sh, 985, 90, (1090, 1250, 1410, 1570), tr + .2)


# "It wasn’t written off. The clubs got more time to pay,"
def more_time(c, sh, t0, t1):
    bg(sh)
    tm = W(c, "more time", t0)
    c.item(sh, rect(-190, -260, 380, 520, WHITE, 6, 6) + T("LOANS", 0, -180, 50) + "".join(rect(-140, -120 + q * 50, (280, 280, 180, 280, 220, 260)[q], 14, INK2, 0, 7, .35) for q in range(6)), 460, 540, 1, None, rot=-2)
    printed(c, sh, t0 + .15, "STILL OWED", 460, 900, 46, "red")
    for k in range(3):
        c.item(sh, calendar("", "+1", 1.0, INK2), 1000 + k * 300, 540, 1, tm - .3 + k * .35, "pop")


# "but the banks could take their repayments straight out of the clubs’ income."
def straight_out(c, sh, t0, t1):
    bg(sh)
    tb, ts, ti = W(c, "banks", t0), W(c, "straight", t0), W(c, "income.", t0)
    sh.add(f'<path d="M560 500 H1330" fill="none" stroke="{INK}" stroke-width="96"/><path d="M548 500 H1342" fill="none" stroke="{WHITE}" stroke-width="80"/>'
           f'<path d="M930 545 V700" fill="none" stroke="{INK}" stroke-width="96"/><path d="M930 520 V712" fill="none" stroke="{WHITE}" stroke-width="80"/>')
    c.item(sh, stad(520), 330, 640, 1, None)
    c.item(sh, crest("besiktas", 230, True), 1490, 500, 1, None)
    c.item(sh, bank_front(.72, "BANKS"), 930, 1020, 1, tb - .2, "pop")
    for k in range(9):
        t = t0 + .3 + k * .36
        i = c.item(sh, coin(34, "₺"), 600, 500, 1, None)
        c.tw(f'tl.set("#{i}",{{opacity:0}},{sh.t0:.3f});tl.set("#{i}",{{opacity:1}},{t:.3f});')
        move(c, i, t, .55, 0, 0, 330, 0, ease="none")
        if k % 3 == 2:
            move(c, i, t + .55, .55, 330, 0, 730, 0, ease="none"); c.hide(i, t + 1.05, .08)
        else:
            move(c, i, t + .55, .4, 330, 0, 330, 200, ease="none"); c.hide(i, t + .9, .08)


# "Fenerbahçe’s vice-president later said half of the club’s income had been going to the banks."
def half_income(c, sh, t0, t1):
    bg(sh)
    th, tb = W(c, "half", t0), W(c, "banks.", t0)
    c.item(sh, crest("fenerbahce", 190, True), 1440, 330, 1, None)
    sh.add(f'<circle cx="640" cy="540" r="350" fill="#DCCFAE" {p.S}/>')
    pie(c, sh, 640, 540, 350, (.5, .5), (RED, "#DCCFAE"), (th - .1, t0 + .02))
    pen(c, sh, th + .15, "half", 1440, 660, 230, RED, sfx="scribble")
    printed(c, sh, tb - .4, "TO THE BANKS", 1440, 830, 48, "red")


# "Then, one by one, the clubs found a way out."
def way_out(c, sh, t0, t1):
    bg(sh, "wall")
    tw = W(c, "clubs", t0)
    sh.add(rect(1380, 250, 330, 620, INK, 6, 8) + rect(1410, 280, 270, 590, "#F3E3AE", 5, 4) + rect(1395, 160, 300, 70, MONEY, 5, 8) + T("WAY OUT", 1545, 212, 44, WHITE))
    for k, lk in enumerate((TSP, GSP, FBP)):
        ch = char(c, sh, 1050 - k * 330, 1000, 1.25, lk, 1, "rest", "smile", t0, t1, k)
        ch.walk(t0 + .3 + k * .15, t0 + 3.1, 1240 - k * 330)


def _line(c, sh, n):
    """The road out: three clubs, three dates."""
    bg(sh)
    sh.add(f'<path d="M260 760 H1660" fill="none" {p.S} stroke-width="12" stroke-linecap="round"/>')
    for x in (430, 960, 1490):
        sh.add(f'<circle cx="{x}" cy="760" r="20" fill="{INK}"/>')


def _freed(c, sh, k, t, tl):
    n, d = (("trabzonspor", "SEPTEMBER 2024"), ("galatasaray", "JULY 2025"), ("fenerbahce", "JANUARY 2026"))[k]
    x = (430, 960, 1490)[k]
    c.item(sh, crest(n, 230, True), x, 480, 1, t, "pop")
    printed(c, sh, tl, d, x, 850, 44, "pill")
    if tl + .6 > sh.t0 + .02:
        i = c.item(sh, padlock(1.1), x + 130, 610, 1, t + .05, "pop")
        c.tween(i, tl + .5, .5, "translate(0 0) scale(1)", "translate(40 620) scale(1)", "power2.in")


# "Trabzonspor cleared its restructured loans in September 2024." / "Galatasaray followed in July 2025."
def out_two(c, sh, t0, t1):
    _line(c, sh, 2)
    _freed(c, sh, 0, t0 + .05, W(c, "September", t0) - .1)
    _freed(c, sh, 1, W(c, "Galatasaray", t0) - .1, W(c, "July", t0) - .1)


# "Fenerbahçe paid off the last of its restructured loans in January 2026,"
def out_three(c, sh, t0, t1):
    _line(c, sh, 3)
    _freed(c, sh, 0, t0 - 9, t0 - 9)
    _freed(c, sh, 1, t0 - 9, t0 - 9)
    _freed(c, sh, 2, t0 + .05, W(c, "January", t0) - .1)


# "four years ahead of schedule."
def ahead(c, sh, t0, t1):
    bg(sh)
    c.item(sh, crest("fenerbahce", 210, True), 480, 540, 1, None)
    pen(c, sh, t0 + .1, "4 years early", 1180, 580, 180, INK, sfx="scribble")


def _florya(c, sh, buildings_t=None):
    """The old training ground by the sea, west of the city."""
    sh.surface = "sky"
    sh.add(rect(0, 0, 1920, 1080, "#DCE7E2", 0) + rect(0, 520, 1920, 120, "#9FC3CC", 0) + istanbul(520, "#C3D3CE") + rect(0, 620, 1920, 460, "#C9B994", 0)
           + f'<line x1="0" y1="620" x2="1920" y2="620" {p.S} stroke-width="5"/>')
    sh.add(f'<path d="M560 700 H1500 L1640 1000 H420 Z" fill="#8DB183" {p.S}/><path d="M1030 700 V1000 M600 720 H1462 L1580 980 H480 Z" fill="none" stroke="{WHITE}" stroke-width="7" opacity=".9"/><ellipse cx="1030" cy="836" rx="110" ry="46" fill="none" stroke="{WHITE}" stroke-width="7" opacity=".9"/>')


# "Galatasaray’s route is the most revealing."
def route_map(c, sh, t0, t1):
    _florya(c, sh)
    printed(c, sh, t0 + .3, "FLORYA, ISTANBUL", 960, 130, 48, "tag")
    c.item(sh, sign("", 210, 170, WHITE, INK, 40, 130) + f'<g transform="translate(0 0)">{logo("galatasaray", 0, 0, 130)}</g>', 260, 800, 1, t0 + .1, "pop")


# "The club put its old training ground at Florya up for development,"
def florya(c, sh, t0, t1):
    _florya(c, sh)
    td = W(c, "development,", t0)
    c.item(sh, sign("", 210, 170, WHITE, INK, 40, 130) + f'<g transform="translate(0 0)">{logo("galatasaray", 0, 0, 130)}</g>', 260, 800, 1, None)
    for k, (x, h, w) in enumerate(((640, 430, 170), (850, 560, 180), (1070, 480, 190), (1300, 620, 180))):
        wins = "".join(rect(-w / 2 + 22 + q * (w - 44) / 3, -h + 34 + r * 66, (w - 44) / 3 - 14, 36, SOFT_BLUE, 4, 3) for r in range(int((h - 60) / 66)) for q in range(3))
        c.item(sh, rect(-w / 2, -h, w, h, (CREAM, "#E2CDB6", WHITE, "#E9D9BB")[k], 6, 4) + wins, x, 930, 1, td - .9 + k * .22, "up")


# "and received an advance of around $50 million from the deal."
def fifty(c, sh, t0, t1):
    bg(sh, "desk")
    ta = W(c, "around", t0)
    cheque(c, sh, t0 + .02, "GALATASARAY", "50 million", 960, 540, 1.35, "FLORYA ADVANCE", "PROPERTY DEAL", ta - .1, "up", INK, "$")
    printed(c, sh, ta + .9, "FIFTY MILLION DOLLARS", 745, 584, 46, "plain")


# "It used that money to clear what was left of its debt under the bank restructuring agreement."
def clear_rest(c, sh, t0, t1):
    bg(sh)
    tc, tb = W(c, "clear", t0), W(c, "bank restructuring", t0)
    sh.add(rect(200, 880, 1580, 14, INK, 0, 7))
    c.item(sh, crest("galatasaray", 230, True), 400, 640, 1, None)
    c.item(sh, bank_front(1.2, "BANKS"), 1430, 880, 1, None)
    coins_fly(c, sh, tc - .4, 540, 600, 1420, 640, 9, .2, .8, 36, -190, "$")
    s_ = rect(-150, -200, 300, 400, WHITE, 6, 6) + T("LOANS", 0, -125, 46) + "".join(rect(-105, -70 + q * 46, (210, 210, 130, 210, 160)[q], 14, INK2, 0, 7, .35) for q in range(5))
    c.item(sh, s_ + f'<g transform="translate(0 80) rotate(-8)">{stamp("PAID", MONEY, 62)}</g>', 930, 660, 1, tb - .1, "pop")


# "That’s smart asset management."
def smart(c, sh, t0, t1):
    bg(sh, "wall")
    ch = char(c, sh, 960, 1000, 1.55, GSP, 0, "rest", "smile", t0, t1, 3)
    ch.pose(t0 + .3, "present").feel(t0 + .3, "happy")
    hx, hy = hand_xy(960, 1000, 1.55, "present")
    c.item(sh, folder("", MUSTARD, 200, 150, f'<g transform="translate(0 20)">{logo("galatasaray", 0, 0, 80)}</g>'), hx + 70, hy - 50, 1, t0 + .45, "pop")


# "But it’s worth being precise about what it is." / "Developing land releases value the club already owned."
def land_value(c, sh, t0, t1):
    bg(sh)
    tr, ta = W(c, "releases", t0), W(c, "already", t0)
    plot = f'<path d="M-230 -70 H170 L250 70 H-310 Z" fill="#8DB183" {p.S}/><path d="M-30 -70 V70 M-205 -52 H150 L212 52 H-262 Z" fill="none" stroke="{WHITE}" stroke-width="6"/><path d="M-310 70 V120 H250 V70" fill="#B08D62" {p.S}/>'
    c.item(sh, plot, 520, 560, 1.15, W(c, "precise", t0) - .1, "pop")
    c.item(sh, p.magnifier(120), 720, 470, 1, W(c, "what it is", t0) - .1, "pop")
    arrow(c, sh, tr - .2, 850, 560, 1090, 560, INK, 0, 16, .5)
    c.item(sh, sack("$", 2.0), 1370, 720, 1, tr + .25, "pop")
    printed(c, sh, ta - .1, "ALREADY OWNED", 520, 800, 48, "pill")


# "It isn’t football income, and the same land can only be developed once."
def only_once(c, sh, t0, t1):
    bg(sh)
    tl, to = W(c, "same land", t0), W(c, "once.", t0)
    sh.add(rect(380, 860, 1160, 16, INK, 0, 8) + rect(420, 830, 1080, 34, "#8DB183", 5))
    for k, (x, h, w) in enumerate(((620, 380, 170), (830, 500, 180), (1060, 430, 190), (1290, 540, 180))):
        wins = "".join(rect(-w / 2 + 22 + q * (w - 44) / 3, -h + 34 + r * 66, (w - 44) / 3 - 14, 36, SOFT_BLUE, 4, 3) for r in range(int((h - 60) / 66)) for q in range(3))
        c.item(sh, rect(-w / 2, -h, w, h, (CREAM, "#E2CDB6", WHITE, "#E9D9BB")[k], 6, 4) + wins, x, 830, 1, t0 + .1 + k * .2, "up")
    pen(c, sh, to - .45, "once", 960, 230, 170, RED, sfx="scribble")


# "Still, the effect was real. As Galatasaray’s president put it, leaving the agreement"
def effect(c, sh, t0, t1):
    bg(sh, "wall")
    tl = W(c, "leaving", t0)
    ch = char(c, sh, 960, 980, 1.5, GSP, 0, "rest", "smile", t0, t1, 4)
    sh.add(rect(760, 760, 400, 320, DARKWOOD, 6, 10) + f'<circle cx="960" cy="910" r="96" fill="{WHITE}" {p.S} stroke-width="5"/>' + logo("galatasaray", 960, 906, 136)
           + "".join(f'<path d="M{x} 770 L{x2} 690" {p.S} stroke-width="9"/><rect x="{x2 - 16}" y="650" width="32" height="50" rx="14" fill="{INK}"/>' for x, x2 in ((840, 870), (1080, 1050))))
    ch.nod(t0 + 1.2, 2)
    ch.pose(tl - .2, "holdup")
    hx, hy = hand_xy(960, 980, 1.5, "holdup")
    c.item(sh, f'<path d="M-30 -20 V-66 A34 34 0 0 1 38 -66 V-58" fill="none" stroke="#4E5D62" stroke-width="15"/>' + rect(-56, -24, 112, 88, MUSTARD, 6, 12) + f'<circle cy="12" r="11" fill="{INK}"/><rect x="-5" y="14" width="10" height="26" fill="{INK}"/>', hx, hy - 64, 1.05, tl, "pop")


# "meant the club could finally use its own income and invest."
def own_income(c, sh, t0, t1):
    bg(sh)
    tu, ti = W(c, "use its", t0), W(c, "invest.", t0)
    sh.add(f'<path d="M560 520 H1000" fill="none" stroke="{INK}" stroke-width="96"/><path d="M548 520 H1012" fill="none" stroke="{WHITE}" stroke-width="80"/>')
    c.item(sh, stad(520), 330, 660, 1, None)
    c.item(sh, crest("galatasaray", 250, True), 1150, 520, 1, None)
    for k in range(7):
        t = t0 + .2 + k * .4
        i = c.item(sh, coin(34, "₺"), 600, 520, 1, None)
        c.tw(f'tl.set("#{i}",{{opacity:0}},{sh.t0:.3f});tl.set("#{i}",{{opacity:1}},{t:.3f});')
        move(c, i, t, .8, 0, 0, 400, 0, ease="none"); c.hide(i, t + .75, .06)
    arrow(c, sh, ti - .5, 1350, 520, 1490, 520, INK, 0, 14, .3)
    c.item(sh, kit_shirt("gs", "9", 1.7), 1670, 520, 1, ti - .2, "pop")


# "And the big clubs did exactly that."
def did_that(c, sh, t0, t1):
    bg(sh, "wall")
    for k, (lk, col, n) in enumerate(((GSP, "gs", "9"), (FBP, "fb", "10"), (TSP, "ts", "11"))):
        x = 480 + k * 480
        ch = char(c, sh, x, 1000, 1.4, lk, 0, "rest", "smile", t0, t1, k)
        t = t0 + .3 + k * .3
        ch.pose(t, "holdup").feel(t, "happy")
        hx, hy = hand_xy(x, 1000, 1.4, "holdup")
        c.item(sh, kit_shirt(col, n, 1.1), hx, hy - 92, 1, t + .12, "pop")
