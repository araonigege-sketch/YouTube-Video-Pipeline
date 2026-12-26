"""Part 6: the shopping, and what a net salary really costs."""
from bench import *


def _pair(c, sh, t0, club, a, b):
    bg(sh, "cork")
    c.item(sh, crest(club, 190, True), 960, 540, 1, t0 + .1, "pop")
    for k, (key, cap, w) in enumerate((a, b)):
        pic(c, sh, W(c, w, t0) - .2, key, cap, 480 + k * 960, 530, 520, 600, (-3, 3)[k])


# "In the summer of 2025, Galatasaray signed Osimhen and Leroy Sané."
def gs_signings(c, sh, t0, t1):
    _pair(c, sh, W(c, "Galatasaray", t0) - .4, "galatasaray", ("osimhen", "Victor Osimhen", "Osimhen"), ("sane", "Leroy Sané", "Leroy"))
    printed(c, sh, W(c, "summer", t0), "SUMMER 2025", 960, 330, 38, "pill")


# "Fenerbahçe answered with Ederson and Marco Asensio."
def fb_signings(c, sh, t0, t1):
    _pair(c, sh, t0, "fenerbahce", ("ederson", "Ederson", "Ederson"), ("asensio", "Marco Asensio", "Marco"))


def _move(c, sh, t0, src, club_a, club_b, key, name, fee, tf, tn, px=1650, col="#9DB07C", country="France"):
    g = eu_map(c, sh, {"Turkey": TR_FILL, country: col}, [(src, "istanbul")], ((-4, 33.5), (47, 51)))
    ax, ay = g["points"][src]
    bx, by = g["points"]["istanbul"]
    c.item(sh, crest(club_a, 120, True), ax, ay, 1, t0 + .1, "pop")
    c.item(sh, crest(club_b, 120, True), bx, by, 1, t0 + .02, "pop")
    route(c, sh, g, f"{src}-istanbul", t0 + .4, 1.3)
    pic(c, sh, tn, key, name, px, 290, 360, 400, 3)
    pen(c, sh, tf, fee, 700, 930, 150, INK, sfx="scribble", surface="map")


# "A year later, Fenerbahçe agreed to pay Marseille €39 million for Mason Greenwood,"
def greenwood(c, sh, t0, t1):
    _move(c, sh, t0, "marseille", "marseille", "fenerbahce", "greenwood", "Mason Greenwood", "€39 million", W(c, "€39", t0) - .1, W(c, "Mason", t0) - .3)


# "and Galatasaray committed €38 million to AC Milan for Rafael Leão."
def leao(c, sh, t0, t1):
    _move(c, sh, t0, "milan", "milan", "galatasaray", "leao", "Rafael Leão", "€38 million", W(c, "€38", t0) - .1, W(c, "Rafael", t0) - .3, country="Italy")


# "Even Trabzonspor, whose football company had lost nearly 2 billion lira in the previous financial year,"
def ts_loss(c, sh, t0, t1):
    bg(sh)
    tl, tn = W(c, "lost", t0), W(c, "nearly", t0)
    c.item(sh, crest("trabzonspor", 300, True), 560, 520, 1, t0 + .05, "pop")
    printed(c, sh, W(c, "football company", t0), "FOOTBALL COMPANY", 560, 790, 44, "plain")
    c.item(sh, down(RED, 2.4), 1300, 440, 1, tl - .1, "down")
    printed(c, sh, tn, "LOST NEARLY ₺2 BILLION", 1300, 730, 52, "red")


# "signed Mohamed Salah on a deal guaranteeing him €17 million a season."
def salah(c, sh, t0, t1):
    bg(sh, "cork")
    ts = W(c, "€17", t0)
    pic(c, sh, W(c, "Mohamed", t0) - .25, "salah", "Mohamed Salah", 560, 530, 560, 640, -3)
    c.item(sh, crest("trabzonspor", 150, True), 1360, 210, 1, t0 + .02, "pop")
    c.item(sh, rect(-420, -180, 840, 360, WHITE, 6, 10), 1360, 580, 1, ts - .5, "pop", rot=2)
    pen(c, sh, ts, "€17 million", 1360, 590, 150, INK, sfx="scribble", surface="cream")
    printed(c, sh, W(c, "season.", t0) - .3, "A SEASON, GUARANTEED", 1360, 690, 40, "plain")


# "By March 2026, according to Football Benchmark," / "only the Premier League and the Saudi Pro League had recorded higher net transfer spending that season."
def net_spend(c, sh, t0, t1):
    bg(sh)
    tp, ts, tn = W(c, "Premier", t0), W(c, "Saudi", t0), W(c, "net transfer", t0)
    sh.add(rect(330, 880, 1260, 14, INK, 0, 7))
    printed(c, sh, t0 + .3, "FOOTBALL BENCHMARK, MARCH 2026", 960, 120, 42, "plain")
    c.item(sh, badge("superlig", 120), 1390, 510, 1, t0 + .5, "pop")
    c.item(sh, bundle(10, 270), 1390, 880, 1, t0 + .4, "up")
    c.item(sh, bundle(21, 270), 530, 880, 1, tp - .2, "up")
    c.item(sh, badge("premierleague", 110), 530, 240, 1, tp, "pop")
    c.item(sh, bundle(14, 270), 960, 880, 1, ts - .2, "up")
    c.item(sh, dark_badge("spl", 110), 960, 410, 1, ts, "pop")
    printed(c, sh, tn, "NET TRANSFER SPENDING", 960, 970, 48, "tag")


# "And there’s a cost that rarely makes the headlines."
def small_print(c, sh, t0, t1):
    bg(sh, "desk")
    s_ = rect(-420, -470, 840, 960, WHITE, 6, 4) + T("FOOTBALL", 0, -370, 84) + rect(-370, -335, 740, 8, INK, 0) + rect(-370, -300, 740, 330, SOFT_BLUE, 5) + f'<g transform="translate(0 -130)">{kit_shirt("gs", "9", 1.4)}</g>'
    s_ += "".join(rect(-370 + (q // 6) * 390, 70 + (q % 6) * 38, 350, 14, INK2, 0, 7, .3) for q in range(12)) + rect(110, 330, 260, 110, "#F6EFD9", 4) + T("TAX", 240, 404, 48, RED)
    c.item(sh, s_, 960, 560, 1, None)
    ring(c, sh, W(c, "rarely", t0), 1200, 945, 190, 90, RED, 11)


# "Turkey is often described as a low-tax destination for footballers,"
def low_tax(c, sh, t0, t1):
    src = ("london", "paris", "madrid", "milan")
    g = eu_map(c, sh, {"Turkey": TR_FILL}, [(s, "istanbul") for s in src], dx=-20)
    x, y = g["points"]["istanbul"]
    for k, s in enumerate(src):
        route(c, sh, g, f"{s}-istanbul", t0 + .2 + k * .2, 1.1, INK2, 7)
        fly(c, sh, g, f"{s}-istanbul", t0 + .5 + k * .3, 1.6, p.plane(CREAM), .7, turn=True, keep=False)
    printed(c, sh, W(c, "low-tax", t0) - .1, "LOW TAX", x + 270, y + 90, 52, "pill")


# "because top-flight clubs withhold just 20% of a player’s pay."
def withhold20(c, sh, t0, t1):
    bg(sh)
    tj = W(c, "just", t0)
    i = pie(c, sh, 640, 540, 340, (.2, .8), (RED, EURO), (t0 + .02, t0 + .02))
    c.tween(i[0], tj - .2, .5, "translate(0 0) scale(1)", "translate(60 -78) scale(1)", "back.out(1.3)")
    sh.add(T("€", 510, 690, 170, CREAM))
    pen(c, sh, tj, "20%", 1370, 540, 250, INK, sfx="scribble")
    printed(c, sh, W(c, "player’s", t0) - .2, "WITHHELD BY THE CLUB", 1370, 710, 46, "tag")


# "But that isn’t necessarily the final bill."
def final_bill(c, sh, t0, t1):
    bg(sh, "wall")
    tf = W(c, "final", t0)
    ch = player(c, sh, "ts", 760, 1000, 1.5, 1, "rest", "smile", "11", 1, t0, t1, 3)
    i = c.item(sh, envelope(330, 210, T("TAX", 0, 70, 58, RED)), 1240, 560, 1, tf - .7, "right", rot=3)
    ch.look_at(tf - .4, 1, -.2).feel(tf, "shocked")


# "In 2026, any player earning more than 5.3 million lira, around €96,000,"
def threshold(c, sh, t0, t1):
    bg(sh)
    tm, ta = W(c, "5.3", t0), W(c, "around", t0)
    sh.add(rect(330, 880, 1260, 14, INK, 0, 7))
    stroke(c, sh, tm - .3, "M330 640 H1590", .6, RED, 9, 1400)
    for k, n in enumerate((2, 4, 13, 19)):
        c.item(sh, bundle(n, 210, "₺"), 480 + k * 320, 880, 1, t0 + .1 + k * .12, "up")
    printed(c, sh, tm, "₺5.3 MILLION A YEAR", 560, 580, 46, "red")
    printed(c, sh, ta, "AROUND €96,000", 560, 480, 42, "plain")


# "has to file an annual tax return, where the top rate is 40%." 
def tax_return(c, sh, t0, t1):
    bg(sh, "desk")
    t4 = W(c, "40%.", t0)
    s_ = rect(-340, -420, 680, 840, WHITE, 6, 6) + T("ANNUAL TAX RETURN", 0, -320, 52) + rect(-280, -285, 560, 8, INK, 0) + "".join(rect(-280, -220 + q * 60, (560, 560, 380)[q], 18, INK2, 0, 9, .35) for q in range(3)) + rect(-280, 10, 560, 310, "#F6EFD9", 5, 8) + T("TOP RATE", 0, 75, 40)
    c.item(sh, s_, 960, 540, 1, t0 + .02, "up", rot=0)
    pen(c, sh, t4 - .15, "40%", 960, 790, 210, RED, sfx="scribble", surface="cream")


# "The tax already withheld is credited against it."
def credited(c, sh, t0, t1):
    bg(sh)
    ta, tc = W(c, "already", t0), W(c, "credited", t0)
    sh.add(rect(660, 880, 600, 14, INK, 0, 7))
    sh.add(rect(830, 260, 260, 620, "#E7B9B3", 6, 4))
    i = c.item(sh, rect(-130, -310, 260, 310, INK2, 6, 4), 470, 880, 1, t0 + .1, "pop")
    move(c, i, tc - .2, .7, 0, 0, 490, 0)
    printed(c, sh, tc + .45, "ALREADY WITHHELD", 530, 730, 46, "tag")
    printed(c, sh, tc + .9, "STILL DUE", 1340, 415, 50, "red")


# "And when a player has negotiated his salary after tax, the club may end up covering the difference."
def club_covers(c, sh, t0, t1):
    bg(sh, "wall")
    ta, tc = W(c, "after", t0), W(c, "covering", t0)
    a = char(c, sh, 520, 1000, 1.45, TSP, 1, "rest", "flat", t0, t1, 1)
    b = player(c, sh, "ts", 1400, 1000, 1.45, -1, "rest", "smile", "11", 1, t0, t1, 2)
    c.item(sh, sheet(230, 290, "SALARY", 0, big="AFTER TAX"), 960, 330, 1, ta - .5, "pop")
    a.pose(tc - .4, "present").feel(tc, "worried")
    hx, hy = hand_xy(520, 1000, 1.45, "present")
    c.item(sh, envelope(230, 150, T("TAX", 0, 52, 44, RED)), hx + 40, hy - 20, 1, tc - .2, "pop")
    b.pose(tc, "relaxed").feel(tc, "happy")


# "In other words, when a club promises a footballer €15 million after tax,"
def fifteen(c, sh, t0, t1):
    bg(sh)
    tn = W(c, "€15", t0)
    c.item(sh, bundle(13, 360), 620, 880, 1, t0 + .2, "up")
    sh.add(rect(330, 880, 1260, 14, INK, 0, 7))
    pen(c, sh, tn - .1, "€15 million", 620, 440, 150, INK, sfx="scribble")
    printed(c, sh, W(c, "after tax,", t0), "WHAT HE IS PROMISED", 620, 960, 42, "plain")


# "€15 million is not necessarily what that footballer costs the club."
def real_cost(c, sh, t0, t1):
    bg(sh)
    tn, tc = W(c, "not", t0), W(c, "costs", t0)
    sh.add(rect(330, 880, 1260, 14, INK, 0, 7))
    c.item(sh, bundle(13, 360), 620, 880, 1, None)
    printed(c, sh, t0 - 1, "WHAT HE IS PROMISED", 620, 960, 42, "plain")
    c.item(sh, bundle(13, 360), 1300, 880, 1, tn - .3, "up")
    c.item(sh, notes_stack(9, 360, RED), 1300, 546, 1, tc - .5, "drop")
    printed(c, sh, tc, "WHAT HE MAY COST", 1300, 960, 42, "plain")
    printed(c, sh, tc + .5, "TAX", 1640, 430, 46, "red")
