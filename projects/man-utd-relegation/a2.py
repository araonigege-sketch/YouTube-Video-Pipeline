"""Part 2: 1974, and how the club makes its money today."""
from bench import *


# "To answer that, it helps to start with the last time this happened."
def rewind(c, sh, t0, t1):
    bg(sh)
    tl = W(c, "last time", t0)
    ys = ["2026", "2016", "2006", "1996", "1986", "1974"]
    for k, y in enumerate(ys):
        c.item(sh, p.calendar(y, "", 420, 380, RED if k in (0, 5) else INK2) + (f'<g transform="translate(0 60)">{crest("manutd", 170)}</g>' if k == 0 else f'<path d="M0 -20 V110 M-52 62 L0 114 L52 62" fill="none" stroke="{BRICK}" stroke-width="24" stroke-linecap="round" stroke-linejoin="round"/>' if k == 5 else ""),
               960, 440, 1, None if k == 0 else t0 + .6 + (tl - t0 - .5) * k / 5, "drop" if k else "pop")
    arrow(c, sh, t0 + .3, 1500, 760, 440, 760, INK, 110, 12, 1.4)
    pen(c, sh, tl + .1, "the last time", 960, 970, 130)


# "In April 1974, Manchester United were relegated" / "from the old First Division."
def april74(c, sh, t0, t1):
    bg(sh, "sky", ground="#B9AD90")
    tr = W(c, "relegated", t0)
    sh.add(rect(200, 560, 700, 520, WHITE, 6) + rect(900, 820, 700, 260, "#EADFC3", 6) + T("FIRST DIVISION", 550, 680, 58) + T("SECOND DIVISION", 1250, 930, 52))
    u = [player(c, sh, "united74", x, 560, .95, 1, "rest", "flat", None, k, t0, t1, 10 + k, hair=("long", "side", "curly")[k], skin=None) for k, x in enumerate((330, 530, 730))]
    for k, q in enumerate(reversed(u)):
        a = tr - .3 + k * .22
        x1 = 1460 - k * 200
        q.move(a, .35, x=960 + 20, y=560, ease="power1.in")
        q.move(a + .35, .3, x=1040, y=820, ease="power2.in")
        q.move(a + .65, .4, x=x1, ease="power2.out")
        q.feel(a + .6, "sad")
    pen(c, sh, W(c, "April", t0), "April 1974", 1490, 200, 150, sfx="scribble")


# "People often remember it through one moment," / "which is Denis Law, a United legend,"
def law(c, sh, t0, t1):
    bg(sh, "cork")
    tl = W(c, "Denis Law,", t0)
    pic(c, sh, t0 + .1, "law", "Denis Law, 2011", 640, 520, 560, 640, -4)
    pen(c, sh, W(c, "one moment,", t0), "one moment", 1350, 430, 150, INK)
    pen(c, sh, W(c, "a United legend", t0), "a United legend", 1370, 620, 120, INK)


# "backheeling a late goal for Manchester City at Old Trafford."
def backheel(c, sh, t0, t1):
    bg(sh, "grass")
    sh.add(f'<g transform="translate(1440 800)">{Y.goal(640, 330)}</g>')
    k_ = player(c, sh, "united74", 1560, 815, .86, -1, "rest", "o", None, 0, t0, t1, 20, hair="side", shirt="#5C9A57", skin=None)
    s = player(c, sh, "city74", 820, 980, 1.35, -1, "rest", "flat", None, 0, t0, t1, 22, hair="side", skin=None, hair_color="#C9A15E")
    b = c.uid("bl")
    tb = t0 + .35
    sh.add(f'<g id="{b}" transform="translate(770 975)">{p.football(34)}</g>')
    c.tw(f'tl.fromTo("#{b}",{{attr:{{transform:"translate(770 975)"}}}},{{attr:{{transform:"translate(1330 740)"}},duration:.6,ease:"power1.out",immediateRender:false}},{tb + .12:.3f});')
    c.mark(tb)
    s.pose(tb - .1, None, .2, legR=38, lean=-6)
    s.pose(tb + .4, None, .3, legR=3, lean=0)
    k_.pose(tb + .2, "celebrate", .25).feel(tb + .3, "sad")
    s.pose(W(c, "Manchester City", t0) + .1, "facepalm").feel(W(c, "Manchester City", t0), "sad")
    pen(c, sh, W(c, "Manchester City", t0) - .2, "for Man City", 470, 260, 150)


# "But results elsewhere that day" / "meant United were going down regardless."
def elsewhere(c, sh, t0, t1):
    g = uk_map(c, sh)
    te, td = W(c, "elsewhere", t0), W(c, "going down", t0)
    for k, ct in enumerate(("birmingham", "norwich", "southampton", "newcastle", "london")):
        x, y = g["points"][ct]
        c.item(sh, p.football(38), x, y, 1, te - .3 + k * .16, "drop")
    mx, my = g["points"]["manchester"]
    c.item(sh, crest("manutd", 120, True), mx, my, 1, None)
    arrow(c, sh, td - .1, mx, my + 95, mx, my + 270, RED, 0, 18, .4)
    pen(c, sh, te, "other results", 1540, 330, 120)
    pen(c, sh, td + .1, "down anyway", 1520, 500, 140, RED)


# "And what happened next was surprisingly painless."
def painless(c, sh, t0, t1):
    bg(sh)
    ts = W(c, "surprisingly", t0)
    sh.add(rect(180, 380, 560, 26, INK, 5, 8) + rect(1180, 380, 560, 26, INK, 5, 8) + rect(680, 820, 560, 26, INK2, 5, 8) + T("FIRST DIVISION", 460, 470, 44) + T("FIRST DIVISION", 1460, 470, 44) + T("SECOND DIVISION", 960, 910, 44, INK2))
    i = c.item(sh, crest("manutd", 170, True), 460, 250, 1, None)
    c.tween(i, t0 + .4, .6, "translate(0 0) scale(1)", "translate(500 440) scale(1)", "power2.in")
    c.tween(i, t0 + 1.0, .75, "translate(500 440) scale(1)", "translate(1000 0) scale(1)", "power2.out")
    c.sfx_at(t0 + 1.0, "pop")
    pen(c, sh, ts, "painless", 960, 260, 150, INK)


# "Under Tommy Docherty, United won the Second Division at the first attempt"
def docherty(c, sh, t0, t1):
    bg(sh, "cork")
    tw, tf = W(c, "won", t0), W(c, "first attempt", t0)
    pic(c, sh, t0 + .1, "docherty", "Tommy Docherty, 2017", 600, 520, 540, 620, -4)
    c.item(sh, f'<g transform="scale(1.7)">{Y.trophy("big", "#C9D2D4")}</g>', 1370, 660, 1, tw, "drop")
    pen(c, sh, tf - .1, "first attempt", 1370, 850, 150, INK)


# "and came straight back up."
def back_up(c, sh, t0, t1):
    bg(sh, "sky", ground="#B9AD90")
    sh.add(rect(330, 820, 640, 260, "#EADFC3", 6) + rect(970, 560, 640, 520, WHITE, 6) + T("SECOND DIVISION", 650, 930, 52) + T("FIRST DIVISION", 1290, 680, 58))
    for k, x in enumerate((420, 620, 820)):
        q = player(c, sh, "united74", x, 820, .95, 1, "celebrate", "grin", None, k, t0, t1, 30 + k, hair=("long", "side", "curly")[k], skin=None)
        a = t0 + .15 + (2 - k) * .18
        q.move(a, .3, x=930, y=790 - 300, ease="power2.out")
        q.move(a + .3, .35, x=1090 + k * 200, y=560, ease="power1.in")
        q.jump(a + 1.0, 30)


NEED = (("TV deal", 380), ("Champions League", 560), ("global sponsors", 740))


def _icons(k):
    return (tv(190, 116, f'<g transform="scale(.41)">{pitch_tv()}</g>'), rect(-92, -78, 184, 156, WHITE, 5, 14) + logo("ucl", 0, 0, 120),
            f'<circle r="80" fill="{SOFT_BLUE}" {p.S}/><path d="M-78 0 H78 M0 -78 V78 M-52 -58 Q0 -30 52 -58 M-52 58 Q0 30 52 58 M0 -78 Q-60 0 0 78 Q60 0 0 -78" fill="none" {p.S} stroke-width="4"/>')[k]


# "The trouble is, the club that went down in 1974 had" / "no Premier League television deal to lose," / "no Champions League money to miss" / "and no global sponsorship machine to protect."
def had_none(c, sh, t0, t1):
    bg(sh)
    c.item(sh, shirt(RED, "", 2.1), 430, 560, 1, t0 + .1, "pop")
    pen(c, sh, W(c, "1974", t0), "1974", 430, 912, 150)
    for k, (w, (txt, y)) in enumerate(zip(("no Premier", "no Champions", "no global"), NEED)):
        t = W(c, w, t0)
        yy = 250 + k * 260
        c.item(sh, f'<g opacity=".5">{_icons(k)}</g>', 900, yy, 1, t - .1, "pop")
        pen(c, sh, t + .25, "no " + txt, 1070, yy + 34, 96, RED, anchor="start")


# "The Manchester United of 2026 has all three."
def has_all(c, sh, t0, t1):
    bg(sh)
    c.item(sh, shirt(RED, f'<g transform="translate(26 -30)">{crest("manutd", 40)}</g>' + T("9", 0, 60, 74, WHITE), 2.1), 430, 560, 1, None)
    ta = W(c, "all three.", t0)
    pen(c, sh, t0 + .2, "2026", 430, 912, 150)
    for k, (txt, y) in enumerate(NEED):
        yy = 250 + k * 260
        c.item(sh, _icons(k), 900, yy, 1, t0 + .4 + k * .2, "pop")
        c.item(sh, p.tick(60), 1130, yy, 1, ta - .2 + k * .16, "pop", sfx="pop" if k == 0 else None)
    pen(c, sh, ta + .1, "all three", 1560, 590, 150)


# "So to understand a modern relegation," / "you have to look at how the club actually makes its money."
def lift_roof(c, sh, t0, t1):
    bg(sh, "wall")
    tm = W(c, "makes its", t0)
    h = char(c, sh, 420, 1000, 1.4, HOST, 1, "rest", "smile", t0, t1, 1)
    sh.add(rect(780, 780, 1000, 40, DARKWOOD, 6, 8) + rect(840, 820, 40, 260, DARKWOOD, 5) + rect(1680, 820, 40, 260, DARKWOOD, 5))
    for k in range(6):
        c.item(sh, notes_stack(4 + (k * 2) % 5, 100), 1030 + k * 100, 780, 1, tm - .3 + k * .08, "pop")
    i = c.item(sh, stadium_ot(820), 1280, 780, 1, None)
    c.tween(i, tm - .5, .7, "translate(0 0) scale(1)", "translate(0 -330) scale(1)", "power2.out")
    h.pose(t0 + .4, "present").look_at(t0 + .5, .8, -.1).pose(tm - .5, "holdup").feel(tm, "happy")


# "In the financial year ending 30 June 2026," / "Manchester United brought in £677.6 million,"
def total(c, sh, t0, t1):
    bg(sh, "desk")
    tb = W(c, "Manchester United", t0)
    c.item(sh, p.calendar("JUNE 2026", "30", 420, 400, RED), 430, 520, 1, t0 + .1, "drop")
    pen(c, sh, W(c, "financial year", t0), "financial year", 1240, 940, 120, CREAM)
    for k in range(9):
        c.item(sh, notes_stack(3 + (k % 3), 170), 960 + (k % 3) * 210 + (k // 3) * 40, 480 + (k // 3) * 140, 1, tb - .1 + k * .06, "pop")
    pen(c, sh, W(c, "£677.6", t0) - .15, "£677.6m", 1220, 270, 220, CREAM, sfx="scribble")


# "without their men’s first team playing in Europe."
def no_europe(c, sh, t0, t1):
    prs = [("madrid", "munich"), ("milan", "paris"), ("lisbon", "dortmund"), ("barcelona", "vienna"), ("rome", "amsterdam")]
    g = eu_map(c, sh, {"United Kingdom": UK_FILL}, prs, dx=140)
    for k, (a, b) in enumerate(prs):
        key = f"{a}-{b}"
        route(c, sh, g, key, t0 + .1 + k * .12, .6, INK2, 6)
        fly(c, sh, g, key, t0 + .4 + k * .15, 1.6, p.football(44), .6, every=10)
    x, y = g["points"]["manchester"]
    c.item(sh, crest("manutd", 130, True), x, y, 1, None)
    ring(c, sh, W(c, "without", t0) + .5, x, y, 120, 112, RED, 10)
    pen(c, sh, W(c, "Europe.", t0) - .3, "no Europe", 330, 560, 150, RED)


# "Now, here’s the part that surprises a lot of people."
def surprise(c, sh, t0, t1):
    bg(sh, "wall")
    h = char(c, sh, 960, 1000, 1.5, HOST, 0, "rest", "smile", t0, t1, 2)
    ts = W(c, "surprises", t0)
    h.pose(t0 + .3, "present").pose(ts, "shrug").feel(ts, "happy")
    c.item(sh, p.question(230), 1430, 400, 1, ts - .1, "pop", sfx="pop")
    c.item(sh, notes_stack(8, 220), 480, 1000, 1, t0 + .4, "pop")


# "The biggest slice of that money didn’t come from television."
def not_tv(c, sh, t0, t1):
    bg(sh)
    td = W(c, "didn’t", t0)
    fr = (.468, .305, .227)
    pie(c, sh, 660, 540, 330, fr, ("#D9CBAA", "#E6DBBE", "#EFE6CC"), [t0 + .05, t0 + .15, t0 + .25])
    c.item(sh, f'<g transform="scale(1.1)">{tv(420, 250, pitch_tv(420, 250))}</g>', 1370, 470, 1, t0 + .5, "pop")
    c.strike(sh, W(c, "television.", t0) - .1, 1370, 460, 560, -20, RED, 20)
    pen(c, sh, td, "not this one", 1370, 850, 140, RED)


# "It came from commercial deals: £317.3 million," / "compared with £206.8 million from broadcasting" / "and £153.5 million from matchdays."
def slices(c, sh, t0, t1):
    bg(sh)
    tc, tb, tm = W(c, "commercial", t0), W(c, "compared", t0), W(c, "and £153.5", t0)
    sh.add(f'<circle cx="960" cy="560" r="350" fill="#E6DBBE" stroke="{INK}" stroke-width="5"/>')      # the empty pie waits for its slices
    pie(c, sh, 960, 560, 350, (.468, .305, .227), (RED, NAVY, MUSTARD), [tc - .2, tb, tm])
    c.item(sh, shirt(WHITE, f'<g transform="translate(0 0)">{crest("adidas", 40)}</g>', .95), 1130, 520, 1, tc, "pop")
    c.item(sh, f'<g transform="scale(.42)">{tv(420, 250, pitch_tv(420, 250))}</g>', 810, 730, 1, tb + .1, "pop")
    c.item(sh, ticket("", 170, 90, WHITE, T("MATCH", -24, 10, 28)), 800, 440, 1, tm + .1, "pop")
    pen(c, sh, W(c, "£317.3", t0) - .1, "£317.3m", 1370, 420, 145, RED, anchor="start", sfx="scribble")
    pen(c, sh, W(c, "£317.3", t0) + .75, "commercial", 1370, 540, 100, INK, anchor="start", pencil=False)
    pen(c, sh, W(c, "£206.8", t0) - .1, "£206.8m", 130, 880, 140, INK, anchor="start")
    pen(c, sh, W(c, "broadcasting", t0) - .2, "TV", 330, 990, 100, INK, pencil=False)
    pen(c, sh, W(c, "£153.5", t0) - .1, "£153.5m", 130, 300, 140, INK, anchor="start")
    pen(c, sh, W(c, "matchdays.", t0) - .2, "matchdays", 330, 410, 100, INK, pencil=False)


# "That matters, because most clubs at the bottom of the table live off their TV money."
def live_off_tv(c, sh, t0, t1):
    bg(sh)
    tl = W(c, "live off", t0)
    c.item(sh, f'<g transform="scale(1.2)">{tv(420, 250, pitch_tv(420, 250))}</g>', 960, 280, 1, t0 + .1, "pop")
    for k, col in enumerate((SKY, MUSTARD, "#9DB07C", "#C98B5E", "#8E7AA8")):
        x = 320 + k * 320
        c.item(sh, shield(col, 150), x, 860, 1, t0 + .5 + k * .1, "pop")
        stroke(c, sh, tl - .3 + k * .08, f"M960 490 C960 640 {x} 620 {x} 770", .5, INK, 8, 1100)
        c.item(sh, coin(34), x, 700, 1, tl + .3 + k * .08, "pop")
    pen(c, sh, W(c, "TV money.", t0) - .2, "TV money", 1580, 330, 130)


# "United have a cushion most English clubs don’t."
def cushion(c, sh, t0, t1):
    bg(sh)
    tc = W(c, "cushion", t0)
    sh.add('<g transform="translate(0 -70)">' + f'<path d="M560 900 Q500 760 620 740 Q960 700 1300 740 Q1420 760 1360 900 Q1300 960 960 960 Q620 960 560 900 Z" fill="{MUSTARD}" {p.S} stroke-width="7"/>' + "".join(f'<circle cx="{x}" cy="850" r="14" fill="{BRASS}" {p.S} stroke-width="4"/>' for x in (760, 960, 1160)) + "</g>")
    i = c.item(sh, crest("manutd", 230, True), 960, 520, 1, None)
    c.tween(i, t0 + .2, tc - t0, "translate(0 -640) scale(1)", "translate(0 0) scale(1)", "bounce.out")
    pen(c, sh, tc, "commercial money", 960, 1010, 110)
    for k, (x, col) in enumerate(((230, SKY), (1690, "#9DB07C"))):
        j = c.item(sh, shield(col, 150), x, 900, 1, None)
        c.tween(j, t0 + .3 + k * .15, .55, "translate(0 -900) scale(1)", "translate(0 0) scale(1)", "power2.in")


# "But every one of those streams could still take a hit," / "so let’s follow the money, starting with television."
def follow(c, sh, t0, t1):
    bg(sh)
    th, ts = W(c, "take a hit,", t0), W(c, "starting with", t0)
    names = (("commercial", RED, .47), ("TV", NAVY, .305), ("matchdays", MUSTARD, .227))
    for k, (n, col, f) in enumerate(names):
        x = 420 + k * 540
        c.item(sh, notes_stack(round(f * 26), 250), x, 760, 1, None)
        pen(c, sh, t0 - 3, n, x, 900, 120)
        d = f"M{x - 60} {760 - f * 26 * 25 - 30:.0f} l40 60 l-36 44 l50 56 l-30 40"
        stroke(c, sh, th - .1 + k * .12, d, .25, RED, 12, 260)
    ring(c, sh, ts, 960, 720, 220, 260, RED, 12)
