"""Part 1, the hook: Osimhen's price, the football economy it was paid in, and where the money keeps coming from."""
from bench import *


# "In July 2025, Galatasaray agreed to pay Napoli"
def to_napoli(c, sh, t0, t1):
    g = eu_map(c, sh, {"Turkey": TR_FILL, "Italy": "#9DB07C"}, [("istanbul", "naples")], ((4, 34.5), (40, 49)))
    tn = W(c, "Napoli", t0)
    ix, iy = g["points"]["istanbul"]
    nx, ny = g["points"]["naples"]
    route(c, sh, g, "istanbul-naples", t0 + .5, 1.3)
    c.item(sh, crest("galatasaray", 130, True), ix, iy, 1, None)
    c.item(sh, crest("napoli", 120, True), nx, ny, 1, tn - .35, "pop")
    fly(c, sh, g, "istanbul-naples", t0 + .9, 1.5, sack("€"), .5, keep=False)
    printed(c, sh, t0 + .2, "JULY 2025", 1560, 170, 46, "pill")


# "€75 million for Victor Osimhen,"
def osimhen75(c, sh, t0, t1):
    bg(sh, "cork")
    pic(c, sh, W(c, "Victor", t0) - .3, "osimhen", "Victor Osimhen", 1360, 520, 560, 640, 3)
    c.item(sh, rect(-420, -170, 840, 340, WHITE, 6, 10), 560, 520, 1, t0 + .02, "pop", rot=-2)
    pen(c, sh, t0 + .3, "€75 million", 560, 560, 150, INK, sfx="scribble", surface="cream")


# "the most expensive signing in Turkish football history."
def record_buy(c, sh, t0, t1):
    bg(sh)
    tm = W(c, "most", t0)
    sh.add(rect(220, 900, 1480, 14, INK, 0, 7))
    for k, n in enumerate((3, 4, 6, 7)):
        c.item(sh, bundle(n, 180), 350 + k * 230, 900, 1, t0 + .02 + k * .08, "pop")
    c.item(sh, bundle(20, 240), 1440, 900, 1, tm - .15, "up")
    c.item(sh, crest("galatasaray", 130, True), 1440, 230, 1, tm + .4, "pop")
    printed(c, sh, W(c, "history.", t0) - .5, "TURKISH RECORD", 700, 330, 54)


# "Add the salary, loyalty bonuses and image rights" / "the club promised him over four years,"
def extras(c, sh, t0, t1):
    bg(sh, "desk")
    for k, (w, txt) in enumerate((("salary,", "SALARY"), ("loyalty", "LOYALTY BONUSES"), ("image", "IMAGE RIGHTS"))):
        s_, _ = big_sheet(430, 560, 5, txt, "€")
        c.item(sh, s_, 430 + k * 530, 460, 1, W(c, w, t0) - .2, "up", rot=(-3, 1, 3)[k])
    printed(c, sh, W(c, "four years,", t0), "OVER FOUR YEARS", 960, 900, 46, "pill")


# "and the figures it announced come to €159 million."
def bill159(c, sh, t0, t1):
    bg(sh, "desk")
    s_ = rect(-450, -450, 900, 900, WHITE, 6, 6) + logo("galatasaray", 0, -330, 150) + rect(-370, 180, 740, 6, INK, 0)
    for k in range(4):
        s_ += rect(-370, -190 + k * 86, 420, 18, INK2, 0, 9, .35) + rect(230, -190 + k * 86, 140, 18, INK2, 0, 9, .35)
    c.item(sh, s_, 960, 540, 1, t0 + .02, "up")
    pen(c, sh, W(c, "€159", t0) - .15, "€159 million", 960, 870, 130, RED, sfx="scribble", surface="cream")


# "Now consider the football economy in which that deal was made."
def economy(c, sh, t0, t1):
    g = tr_map(c, sh)
    x, y = g["points"]["istanbul"]
    c.item(sh, stad(330), x + 120, y + 60, 1, t0 + .25, "drop")
    for k, (px, py) in enumerate(((760, 560), (980, 430), (1180, 660), (1420, 450), (900, 740))):
        c.item(sh, coin(40, "₺"), px, py, 1, W(c, "economy", t0) + k * .12, "drop")


# "By August 2026, the companies behind Turkey’s four biggest football clubs"
def four_companies(c, sh, t0, t1):
    ist_bg(sh, 880)
    for k, n in enumerate(CLUBS):
        x, h = 330 + k * 420, (560, 520, 470, 430)[k]
        wins = "".join(rect(-100 + q * 75, -h + 190 + r * 78, 48, 46, SOFT_BLUE, 4, 4) for r in range(int((h - 210) / 78)) for q in range(3))
        c.item(sh, rect(-130, -h, 260, h, WHITE, 6, 6) + wins + f'<g transform="translate(0 {-h + 96})">{logo(n, 0, 0, 140)}</g>', x, 880, 1, t0 + .1 + k * .75, "up")


# "had accumulated 108 billion lira in liabilities,"
def weight108(c, sh, t0, t1):
    bg(sh)
    tl = W(c, "108", t0)
    sh.add(rect(200, 900, 1520, 14, INK, 0, 7))
    club_row(c, sh, 800, 150, (480, 800, 1120, 1440))
    c.item(sh, f'<path d="M-560 0 L-480 -330 H480 L560 0 Z" fill="#4A5960" {p.S} stroke-width="8"/>', 960, 670, 1, t0 + .05, "drop", sfx="thud")
    pen(c, sh, tl - .1, "₺108 billion", 960, 565, 170, CREAM, sfx="scribble", surface="night")
    printed(c, sh, W(c, "liabilities,", t0), "LIABILITIES", 960, 250, 52, "red")


# "equivalent to nearly €2 billion at December 2026 exchange rates."
def two_bn(c, sh, t0, t1):
    bg(sh)
    te = W(c, "€2", t0)
    c.item(sh, note(560, 260, "", None, "₺"), 480, 480, 1, None)
    printed(c, sh, W(c, "December", t0) - .1, "DECEMBER 2026 RATE", 960, 860, 40, "pill")
    arrow(c, sh, t0 + .25, 820, 480, 1080, 480, INK, 0, 14)
    c.item(sh, note(560, 260), 1430, 480, 1, te - .2, "pop")
    printed(c, sh, te + .1, "NEARLY €2 BILLION", 1430, 690, 50)


# "Three of those four companies had lost money in the financial year to May 2026."
def three_lost(c, sh, t0, t1):
    bg(sh)
    tl = W(c, "lost money", t0)
    club_row(c, sh, 380, 190)
    for k, x in enumerate((330, 750, 1170, 1590)):
        c.item(sh, up(MONEY, 1.5) if k == 0 else down(RED, 1.5), x, 690, 1, tl - .2 + (k * .15), "pop")
    printed(c, sh, W(c, "May", t0) - .2, "YEAR TO MAY 2026", 960, 910, 44, "pill")


# "The country’s football federation had discovered" / "that more than a quarter of its professional referees had been placing bets."
def ref_bets(c, sh, t0, t1):
    bg(sh, "wall")
    tq, tb = W(c, "quarter", t0), W(c, "placing", t0)
    c.item(sh, crest("tff", 170), 960, 180, 1, t0 + .05, "pop")
    xs = [170 + k * 226 for k in range(8)]
    r = refs(c, sh, xs, 980, .95, t0, t1, 3)
    for k in (1, 4, 6):
        r[k].pose(tq + k * .06, "holdup").feel(tb, "worried").look_at(tb, -.6, -.4)
        hx, hy = hand_xy(xs[k], 980, .95, "holdup")
        c.item(sh, phone(s=.42), hx, hy - 34, 1, tq + .25 + k * .06, "pop")


# "More than a thousand footballers had been referred for disciplinary proceedings."
def players_queue(c, sh, t0, t1):
    bg(sh, "wall")
    tr = W(c, "referred", t0)
    sh.add(rect(1450, 300, 330, 580, "#C7B58E", 6, 8) + rect(1480, 330, 270, 550, INK2, 5, 4))
    c.item(sh, rect(-150, -100, 300, 200, WHITE, 6, 12) + logo("tff", 0, 0, 160), 1615, 170, 1, None)
    for k, kt in enumerate(("bjk", "gs", "ts", "fb", "plain")):
        x = 1230 - k * 250
        q = player(c, sh, kt, x - 60, 1000, 1.1, 1, "rest", "flat", None, k, t0, t1, 20 + k)
        q.walk(t0 + .3 + k * .05, t0 + 3.6, x + 90)
        q.feel(tr, "sad")
    c.item(sh, folder("", BRICK, 170, 130), 1615, 560, 1, tr, "pop")


# "And yet, in November 2026, a broadcaster won the rights to Turkish football"
def rights_won(c, sh, t0, t1):
    bg(sh, "wall")
    tw = W(c, "won", t0)
    for k, (x, lk) in enumerate(((420, TVEXEC2), (1500, TVEXEC))):
        ch = char(c, sh, x, 1000, 1.35, lk, 1 if k == 0 else -1, "rest", "flat", t0, t1, 30 + k)
        if k:
            ch.pose(tw - .5, "fistup").feel(tw - .3, "happy")
        else:
            ch.feel(tw + .3, "sad")
    hx, hy = hand_xy(1500, 1000, 1.35, "fistup")
    c.item(sh, tv(560, 320, f'<g>{pitch_tv(560, 320)}</g><g transform="translate(0 0)"><circle r="96" fill="{WHITE}"/>{logo("tff", 0, 0, 130)}</g>'), 960, 520, 1, None)
    c.item(sh, paddle("", MUSTARD, 140), hx, hy + 10, 1, tw - .35, "pop")


# "with a bid worth almost twice as much as the previous agreement."
def twice(c, sh, t0, t1):
    bg(sh)
    tt = W(c, "twice", t0)
    sh.add(rect(330, 880, 1260, 14, INK, 0, 7))
    c.item(sh, bundle(9, 270), 640, 880, 1, t0 + .05, "up")
    c.item(sh, bundle(17, 270), 1280, 880, 1, tt - .3, "up")
    printed(c, sh, W(c, "previous", t0), "PREVIOUS DEAL", 640, 950, 40, "plain")
    pen(c, sh, tt - .05, "almost 2×", 780, 330, 150, INK, sfx="scribble")


# "Normally, you’d expect a football economy with this many problems to start running out of money."
def pockets(c, sh, t0, t1):
    bg(sh, "wall")
    tr = W(c, "running", t0)
    ch = char(c, sh, 960, 1000, 1.55, GSP, 0, "rest", "flat", t0, t1, 40)
    sh.add(rect(1290, 700, 430, 380, "#7F8D92", 6, 10))
    c.item(sh, rect(-160, -130, 320, 260, "#4E5D62", 6, 8), 1505, 880, 1, None)
    for k in range(3):
        i = c.item(sh, coin(40), 1420 + k * 86, 965, 1, None)
        c.hide(i, t0 + 1.0 + k * .8, .2)
    ch.look_at(t0 + .4, .8, .2).pose(tr - .2, "shrug").feel(tr - .2, "worried")


# "Turkish football keeps finding more."
def finds_more(c, sh, t0, t1):
    bg(sh, "wall")
    tk = W(c, "finding", t0)
    sh.add(rect(1290, 700, 430, 380, "#7F8D92", 6, 10) + rect(1345, 750, 320, 260, "#4E5D62", 6, 8))
    ch = char(c, sh, 960, 1000, 1.55, GSP, 0, "shrug", "frown", t0, t1, 41)
    c.item(sh, sack("€", 1.5), 1505, 1000, 1, tk - .35, "drop", sfx="thud")
    ch.look_at(tk - .2, .8, .1).pose(tk + .1, "celebrate").feel(tk, "happy")


# "So where is all this money coming from?"
def where_from(c, sh, t0, t1):
    ist_bg(sh, 860)
    c.item(sh, stad(760), 960, 1000, 1, None)
    for k, (x, y) in enumerate(((960, 430), (700, 330), (1230, 300), (820, 170), (1090, 160), (560, 190), (1390, 480), (460, 440), (960, 290))):
        c.item(sh, coin(44, "€" if k % 2 else "₺"), x, y, 1, t0 + .1 + k * .2, "drop")


# "And why does it never seem to solve the problem?"
def leaking(c, sh, t0, t1):
    bg(sh)
    tn = W(c, "never", t0)
    k = c.uid("bk")
    body = "M640 380 L720 900 H1200 L1280 380 Z"
    sh.add(f'<clipPath id="{k}"><path d="{body}"/></clipPath><path d="{body}" fill="{WHITE}"/><g clip-path="url(#{k})">')
    level(c, sh, 960, 900, 660, 400, 190, tn - .2, t1 - tn, MUSTARD)
    sh.add(f'</g><path d="{body}" fill="none" {p.S} stroke-width="8"/><path d="M640 380 Q960 60 1280 380" fill="none" {p.S} stroke-width="12"/>')
    for q, (x, y, x1, w) in enumerate(((752, 800, 560, 1), (1168, 800, 1360, 1), (1190, 700, 1500, 1))):
        sh.add(f'<circle cx="{x}" cy="{y}" r="22" fill="{INK}"/>')
        stroke(c, sh, tn - .3 + q * .15, f"M{x} {y} Q{x1} {y - 30} {x1} 1000", .35, MUSTARD, 26, 700)
        c.item(sh, f'<ellipse rx="120" ry="20" fill="{MUSTARD}"/>', x1, 1004, 1, tn + .1 + q * .15, "grow")
    coins_fly(c, sh, t0 + .1, 960, -40, 960, 470, 8, .3, .5, 34, 0)
    coins_fly(c, sh, t0 + .25, 900, -40, 880, 470, 6, .36, .5, 34, 0, "₺")
