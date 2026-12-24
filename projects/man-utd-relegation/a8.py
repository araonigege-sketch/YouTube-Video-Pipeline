"""Part 8: the exemption, the choice, and Leeds."""
from bench import *


# "Now, there is a possible escape route."
def escape(c, sh, t0, t1):
    bg(sh, "wall")
    te = W(c, "escape", t0)
    u = char(c, sh, 560, 1000, 1.45, CHIEF, 1, "rest", "flat", t0, t1, 1)
    sh.add(rect(1130, 230, 380, 570, WHITE, 7, 6) + rect(1160, 260, 320, 540, "#F7E7BC", 5))
    d = c.uid("dr")
    sh.add(f'<g transform="translate(1160 260)"><g id="{d}" transform="scale(1 1)">{rect(0, 0, 320, 540, DARKWOOD, 6)}<circle cx="270" cy="290" r="16" fill="{BRASS}" {p.S} stroke-width="4"/></g></g>')
    c.tw(f'tl.fromTo("#{d}",{{attr:{{transform:"scale(1 1)"}}}},{{attr:{{transform:"scale(.22 1)"}},duration:.7,ease:"power2.inOut",immediateRender:false}},{te - .2:.3f});')
    c.mark(te - .2)
    c.item(sh, rect(-120, -46, 240, 92, MONEY, 6, 10) + T("EXIT", 0, 24, 66, WHITE), 1320, 160, 1, None)
    u.look_at(te - .3, .9, -.1).feel(te + .1, "happy")
    pen(c, sh, te, "a way out?", 560, 250, 150)


# "The agreement governing United’s bonds" / "allows the club to claim an exemption from the earnings requirement" / "if they fail to qualify for the Champions League."
def exemption(c, sh, t0, t1):
    bg(sh)
    tx, tf = W(c, "exemption", t0), W(c, "fail to", t0)
    s_, ys = big_sheet(420, 600, 7, "BONDS")
    c.item(sh, s_, 340, 500, 1, t0 + .1, "left", rot=-3)
    arrow(c, sh, tx - .4, 580, 500, 700, 500, INK, 0, 13)
    c.item(sh, ticket("", 620, 280, MUSTARD, T("EXEMPTION", -50, 24, 72)), 1060, 500, 1, tx - .1, "pop", rot=-3)
    pen(c, sh, W(c, "earnings requirement", t0), "skip the test", 1060, 800, 150)
    c.item(sh, badge("ucl", 170), 1630, 500, 1, tf - .1, "pop")
    c.strike(sh, tf + .5, 1630, 500, 330, -35, RED, 18)
    pen(c, sh, tf + .3, "if…", 1630, 330, 130)


# "The catch? They can only use it twice during the life of those bonds," / "and never in consecutive financial years."
def catch(c, sh, t0, t1):
    bg(sh, "desk")
    t2, tn = W(c, "twice", t0), W(c, "never", t0)
    for k in range(2):
        c.item(sh, ticket("", 520, 240, MUSTARD, T("EXEMPTION", -46, 22, 58)), 600 + k * 720, 340, 1, t2 - .35 + k * .25, "drop", rot=(-3, 3)[k])
    pen(c, sh, W(c, "catch?", t0) - .1, "the catch", 960, 150, 110, CREAM)
    pen(c, sh, t2, "only twice", 960, 640, 180, CREAM, sfx="scribble")
    pen(c, sh, tn, "never two years in a row", 960, 860, 140, CREAM)


# "So even if United could use that exemption to get through a first season in the Championship," / "they couldn’t simply rely on it again the following year."
def season2(c, sh, t0, t1):
    bg(sh)
    tf, tc = W(c, "first season", t0), W(c, "couldn’t", t0)
    for k, x in enumerate((510, 1410)):
        sh.add(rect(x - 330, 260, 660, 440, WHITE, 6, 16))
        pen(c, sh, (tf - .4, W(c, "again", t0) - .3)[k], ("season 1", "season 2")[k], x, 210, 140, INK if k == 0 else RED)
    tk = ticket("", 440, 200, MUSTARD, T("EXEMPTION", -44, 18, 44))
    c.item(sh, tk, 510, 420, 1, t0 + .7, "drop", rot=-3)
    c.item(sh, p.tick(90), 510, 610, 1, tf + .2, "pop")
    c.item(sh, f'<g opacity=".35">{tk}</g>', 1410, 420, 1, tc - .1, "fade")
    c.item(sh, cross(100), 1410, 600, 1, tc + .2, "pop")
    pen(c, sh, tc + .5, "not again", 1410, 860, 150, RED)


# "Which brings us to the most important question in this whole story."
def big_question(c, sh, t0, t1):
    bg(sh, "wall")
    h = char(c, sh, 760, 1000, 1.5, HOST, 0, "rest", "smile", t0, t1, 2)
    tq = W(c, "question", t0)
    h.pose(t0 + .3, "present").pose(tq - .1, "holdup").feel(tq + .3, "flat") if False else h.pose(t0 + .3, "present").pose(tq - .1, "holdup")
    c.item(sh, p.question(340), 1360, 430, 1, tq - .1, "pop", sfx="pop")


# "What happens if they don’t come straight back up?"
def stay_down8(c, sh, t0, t1):
    bg(sh)
    ts = W(c, "straight", t0)
    sh.add(rect(300, 380, 1320, 26, INK, 5, 8) + rect(300, 850, 1320, 26, INK2, 5, 8) + f'<g transform="translate(480 270)">{badge("premierleague", 110)}</g><g transform="translate(480 730)">{badge("efl", 160)}</g>')
    i = c.item(sh, crest("manutd", 180, True), 1300, 710, 1, None)
    c.tween(i, t0 + .3, .5, "translate(0 0) scale(1)", "translate(0 -210) scale(1)", "power2.out")
    c.tween(i, t0 + .8, .5, "translate(0 -210) scale(1)", "translate(0 0) scale(1)", "power2.in")
    c.sfx_at(t0 + 1.2, "thud")
    pen(c, sh, ts - .1, "and if not?", 1100, 270, 180, RED)


# "A relegated United would face a horrible choice." / "Keep their expensive squad and gamble on immediate promotion," / "or sell players and rebuild…" / "Neither guarantees anything."
def choice(c, sh, t0, t1):
    bg(sh)
    tk, ts, tn = W(c, "Keep", t0), W(c, "or sell", t0), W(c, "Neither", t0)
    c.item(sh, crest("manutd", 180, True), 960, 230, 1, None)
    arrow(c, sh, W(c, "horrible", t0), 850, 330, 600, 470, INK, 20, 13)
    arrow(c, sh, W(c, "horrible", t0) + .2, 1070, 330, 1320, 470, INK, -20, 13)
    for k in range(3):
        c.item(sh, shirt(RED, T(str((4, 8, 10)[k]), 0, 40, 74, WHITE), .8), 230 + k * 175, 620, 1, tk + k * .1, "pop")
    die = lambda pips: rect(-62, -62, 124, 124, WHITE, 6, 20) + "".join(f'<circle cx="{a}" cy="{b}" r="11" fill="{INK}"/>' for a, b in pips)
    for k in range(3):
        c.item(sh, rect(-92, -46, 184, 92, ("#9DB07C", MUSTARD, SKY)[k], 6, 8), (1320, 1520, 1420)[k], (690, 690, 596)[k], 1, W(c, "rebuild", t0) - .2 + k * .16, "drop")
    pen(c, sh, W(c, "gamble", t0) - .1, "keep & gamble", 490, 860, 135)
    c.item(sh, die(((-30, -30), (30, 30), (0, 0))), 780, 640, 1, W(c, "gamble", t0), "drop", rot=12)
    pen(c, sh, W(c, "rebuild", t0), "sell & rebuild", 1420, 860, 135)
    pen(c, sh, tn, "no guarantees", 960, 1025, 150, RED)


# "And selling isn’t as simple as it sounds." / "Every club in Europe would know United needed cash,"
def buyers_map(c, sh, t0, t1):
    spots = (("madrid", "realmadrid"), ("munich", "bayern"), ("milan", "inter"), ("paris", "psg"), ("dortmund", "dortmund"), ("barcelona", "barcelona"), ("rome", "roma"))
    g = eu_map(c, sh, {"United Kingdom": UK_FILL}, [("manchester", a) for a, _ in spots], dx=150)
    te, tn = W(c, "Every club", t0), W(c, "needed", t0)
    x, y = g["points"]["manchester"]
    for k, (a, lg) in enumerate(spots):
        q = g["points"][a]
        c.item(sh, crest(lg, 88, True), q[0], q[1], 1, te - .1 + k * .1, "pop")
        route(c, sh, g, f"manchester-{a}", te + .7 + k * .06, .5, RED, 7)
    c.item(sh, crest("manutd", 140, True), x, y, 1, None)
    pen(c, sh, W(c, "as simple", t0) - .1, "not so simple", 325, 420, 92)
    pen(c, sh, tn, "needs cash", 320, 620, 112, RED)


# "and when buyers know you’re desperate, they have rather more negotiating power."
def bargain(c, sh, t0, t1):
    bg(sh, "wall")
    td, tn = W(c, "desperate,", t0), W(c, "negotiating", t0)
    b = char(c, sh, 400, 1000, 1.4, RIVAL, 1, "rest", "smile", t0, t1, 3)
    u = char(c, sh, 1520, 1000, 1.4, CHIEF, -1, "rest", "flat", t0, t1, 4)
    sh.add(desk(960, 760, 560, DARKWOOD, "#A97F55"))
    c.item(sh, shirt(RED, f'<g transform="translate(26 -34)">{crest("manutd", 34)}</g>', 1.1), 960, 640, 1, None)
    b.pose(t0 + .3, "hips").look_at(t0 + .3, .8, 0)
    u.feel(td, "worried").pose(tn, "facepalm")
    pen(c, sh, t0 + .2, "£££", 960, 260, 190)
    c.strike(sh, td, 960, 215, 420, -8, RED, 18)
    pen(c, sh, tn - .2, "£", 960, 460, 170, RED)


# "Some of the most expensive players might be hard to sell at all," / "because few clubs could afford their wages."
def wages_hard(c, sh, t0, t1):
    bg(sh)
    th, tf = W(c, "hard to sell", t0), W(c, "few clubs", t0)
    sh.add(rect(150, 900, 1620, 12, INK, 0, 6))
    player(c, sh, "united", 330, 900, 1.15, 1, "rest", "smile", 10, 2, t0, t1, 5)
    c.item(sh, notes_stack(20, 250), 660, 900, 1, t0 + .3, "up")
    for k, col in enumerate((SKY, MUSTARD, "#9DB07C")):
        c.item(sh, shield(col, 130), 1090 + k * 270, 600, 1, tf - .1 + k * .1, "pop")
        c.item(sh, notes_stack(5, 190), 1090 + k * 270, 900, 1, tf + .15 + k * .1, "up")
    pen(c, sh, th, "hard to sell", 1300, 270, 150, RED)
    pen(c, sh, t0 + .7, "wages", 660, 1020, 110)
    pen(c, sh, W(c, "afford", t0), "can’t match it", 1360, 1020, 110)


# "Then there’s the football. In the 2023–24 season, Leeds United came down from the Premier League," / "collected 90 points and still didn’t go up."
def leeds_map(c, sh, t0, t1):
    g = uk_map(c, sh)
    tl, t9, ts = W(c, "Leeds", t0), W(c, "90", t0), W(c, "still", t0)
    x, y = g["points"]["leeds"]
    c.item(sh, crest("leeds", 160, True), x, y, 1, tl - .1, "drop")
    pen(c, sh, W(c, "season,", t0) - .5, "2023–24", 1540, 250, 130)
    c.item(sh, badge("premierleague", 100), 1540, 390, 1, W(c, "came down", t0) - .1, "pop")
    arrow(c, sh, W(c, "came down", t0) + .5, 1540, 490, 1540, 610, RED, 0, 14, .3)
    pen(c, sh, t9 - .1, "90 points", 1530, 760, 150, sfx="scribble")
    pen(c, sh, ts + .1, "still not up", 1520, 930, 120, RED)


# "They lost the play-off final at Wembley to Southampton."
def wembley_map(c, sh, t0, t1):
    g = uk_map(c, sh, [("leeds", "wembley"), ("southampton", "wembley")])
    tl, tw, ts = W(c, "lost", t0), W(c, "Wembley", t0), W(c, "Southampton.", t0)
    for k, (a, t) in enumerate((("leeds", t0 + .1), ("southampton", tw - .3))):
        route(c, sh, g, f"{a}-wembley", t, .6, RED if k == 0 else INK, 9)
        x, y = g["points"][a]
        c.item(sh, crest(a, 150, True), x - (0 if k == 0 else 60), y + (0 if k == 0 else 50), 1, None if k == 0 else tw - .4, "pop")
    pin(c, sh, g, "wembley", tw - .1, s=.8)
    pen(c, sh, tw, "Wembley", 1540, 300, 150)
    c.item(sh, crest("southampton", 110, True), 1360, 470, 1, ts - .1, "pop")
    c.item(sh, p.tick(62), 1530, 470, 1, ts + .1, "pop")
    c.item(sh, crest("leeds", 110, True), 1360, 650, 1, ts + .3, "pop")
    c.item(sh, cross(80), 1530, 650, 1, ts + .5, "pop")


# "And the particularly uncomfortable thing about trying to buy your way out of the Championship" / "is that there’s no refund" / "if you finish third and lose at Wembley."
def no_refund(c, sh, t0, t1):
    bg(sh, "desk")
    tn, t3, tw = W(c, "no refund", t0), W(c, "third", t0), W(c, "Wembley.", t0)
    s_ = rect(-246, -424, 520, 880, INK, 0, 0, .15) + f'<path d="M-260 -440 H260 V430 l-43 26 l-43 -26 l-43 26 l-43 -26 l-44 26 l-43 -26 l-43 26 l-43 -26 l-43 26 l-43 -26 l-43 26 l-46 -26 Z" fill="{WHITE}" {p.S}/>' + T("RECEIPT", 0, -340, 64) + "".join(T(n, -200 + 14 * len(n), -200 + k * 120, 46) + T("£££", 150, -200 + k * 120, 46) for k, n in enumerate(("PLAYERS", "WAGES", "FEES"))) + rect(-200, 110, 400, 8, INK, 0)
    c.item(sh, s_, 560, 540, 1, t0 + .1, "up", rot=-3)
    pen(c, sh, W(c, "buy your", t0), "buying promotion", 1370, 300, 135, CREAM)
    pen(c, sh, tn, "NO REFUND", 560, 790, 100, RED, surface="cream", sfx="scribble")
    pen(c, sh, t3 - .1, "3rd place", 1370, 560, 150, CREAM)
    pen(c, sh, tw - .1, "lost at Wembley", 1370, 750, 135, CREAM)
