"""Part 12: the verdict, and the one thing money cannot buy."""
from bench import *
import places as PL


# "So, is Turkish football completely out of control?" / "Not entirely."
def verdict(c, sh, t0, t1):
    bg(sh)
    tn = W(c, "Not", t0)
    c.item(sh, badge("superlig", 260), 960, 400, 1, t0 + .1, "pop")
    q_ = c.item(sh, T("?", 0, 0, 220, RED), 1480, 470, 1, W(c, "control?", t0) - .3, "pop")
    c.hide(q_, tn - .1, .2)
    pen(c, sh, tn - .05, "Not entirely", 960, 790, 190, INK, sfx="scribble")


# "Three of the big four have now escaped their bank restructurings."
def three_free(c, sh, t0, t1):
    bg(sh)
    te = W(c, "escaped", t0)
    club_row(c, sh, 440, 210)
    for k, x in enumerate((330, 750, 1170, 1590)):
        i = c.item(sh, padlock(1.35), x, 740, 1, None)
        if k != 2:
            c.tween(i, te - .2 + k * .14, .55, "translate(0 0) scale(1)", "translate(0 560) scale(1)", "power2.in")


# "Galatasaray has shown that a Turkish club can grow its revenue," / "compete in Europe and make a profit, at least for now."
def gs_shows(c, sh, t0, t1):
    bg(sh)
    tg, tc, tp, tn = W(c, "grow", t0), W(c, "compete", t0), W(c, "profit,", t0), W(c, "for now.", t0)
    c.item(sh, crest("galatasaray", 210, True), 960, 240, 1, None)
    grow = "".join(rect(-130 + q * 90, -(60 + q * 70), 70, 60 + q * 70, MONEY, 5, 4) for q in range(3))
    for k, (s_, tx, t, dy) in enumerate(((grow, "REVENUE", tg, 90), (f'<g transform="translate(0 0)">{badge("ucl", 150)}</g>', "EUROPE", tc, 0), (sack("€", 1.35), "PROFIT", tp - .2, 100))):
        c.item(sh, s_, 440 + k * 520, 620 + dy, 1, t - .1, "pop")
        printed(c, sh, t + .1, tx, 440 + k * 520, 810, 48, "tag")


# "The federation has gone after the betting problem in public rather than burying it,"
def in_public(c, sh, t0, t1):
    bg(sh, "wall")
    tp = W(c, "public", t0)
    ch = char(c, sh, 960, 940, 1.45, TFFM, 0, "rest", "flat", t0, t1, 1)
    sh.add(rect(760, 720, 400, 360, DARKWOOD, 6, 10) + f'<circle cx="960" cy="880" r="96" fill="{WHITE}" {p.S} stroke-width="5"/>' + logo("tff", 960, 880, 140))
    ch.pose(t0 + .6, "holdup")
    hx, hy = hand_xy(960, 940, 1.45, "holdup")
    c.item(sh, folder("", MUSTARD, 190, 140, f'<g transform="translate(0 18) scale(.36)">{phone()}</g>'), hx, hy - 60, 1, t0 + .75, "pop")
    for k, x in enumerate((230, 520, 1400, 1690)):
        cam = rect(-90, -60, 180, 120, BLACK, 6, 12) + f'<circle cx="{(1, 1, -1, -1)[k] * 20}" r="40" fill="{SOFT_BLUE}" {p.S}/><path d="M0 60 V260 M-60 260 L0 120 L60 260" fill="none" {p.S} stroke-width="10"/>'
        c.item(sh, cam, x, 760, 1, tp - .5 + k * .12, "pop")


# "and handed its refereeing to an outsider."
def outsider(c, sh, t0, t1):
    bg(sh, "cork")
    pic(c, sh, t0, "taylor", "Anthony Taylor", 640, 540, 600, 600, -3)
    c.item(sh, f'<circle r="190" fill="{WHITE}" {p.S}/><g transform="translate(-16 10) scale(1.15)">{whistle()}</g>', 1370, 540, 1, W(c, "outsider.", t0) - .5, "pop")


# "From 2027, a much bigger TV deal arrives."
def tv2027(c, sh, t0, t1):
    bg(sh)
    printed(c, sh, t0 + .1, "FROM 2027", 960, 140, 50, "pill")
    c.item(sh, tv(820, 480, pitch_tv(820, 480) + f'<g transform="translate(0 110)">{sack("$", 1.4)}</g>'), 960, 540, 1, W(c, "bigger", t0) - .3, "drop", sfx="thud")


# "And in 2032, Turkey will co-host the European Championship with Italy."
def euro2032(c, sh, t0, t1):
    tt, tc, ti = W(c, "Turkey", t0), W(c, "European", t0), W(c, "Italy.", t0)
    g = eu_map(c, sh, {"Turkey": TR_FILL, "Italy": "#9DB07C"}, (), ((2, 34), (45, 48.5)))
    x, y = g["points"]["ankara"]
    a, b = g["points"]["rome"]
    c.item(sh, Y.trophy("slim"), (x + a) / 2, (y + b) / 2 + 60, 1.1, tc - .1, "drop")
    c.item(sh, stad(270), x + 40, y + 60, 1, tt - .1, "pop")
    c.item(sh, stad(230), a - 20, b + 50, 1, ti - .2, "pop")
    printed(c, sh, t0 + .3, "2032", 960, 130, 64, "tag")


# "That money could help clubs rely less on advance payments and land deals."
def rely_less(c, sh, t0, t1):
    bg(sh)
    tl, ta, td = W(c, "rely", t0), W(c, "advance", t0), W(c, "land", t0)
    sh.add(rect(280, 880, 1360, 14, INK, 0, 7))
    level(c, sh, 520, 880, 250, 160, 560, tl - .4, 1.6, MUSTARD)
    level(c, sh, 960, 880, 250, 460, 150, ta - .3, 1.0, LIRA)
    level(c, sh, 1400, 880, 250, 380, 110, td - .3, .9, "#8DB183")
    printed(c, sh, t0 + .1, "TV MONEY", 520, 950, 44, "plain")
    printed(c, sh, ta - .1, "ADVANCES", 960, 950, 44, "plain")
    printed(c, sh, td - .1, "LAND DEALS", 1400, 950, 44, "plain")


# "Or it could simply fuel the next round of spending."
def next_round(c, sh, t0, t1):
    bg(sh, "wall")
    tf = W(c, "next", t0)
    sh.add(rect(980, 250, 720, 550, SOFT_BLUE, 7, 6) + rect(940, 200, 800, 80, GSR, 6, 8) + T("TRANSFER MARKET", 1340, 258, 48, WHITE))
    for k, col in enumerate((SKY, MUSTARD, BRICK)):
        c.item(sh, shirt(col, T(("9", "10", "7")[k], 0, 30, 60, WHITE), .92), 1130 + k * 210, 500, 1, None)
    for k, lk in enumerate((FBP, GSP)):
        ch = char(c, sh, 160 + k * 260, 1000, 1.35, lk, 1, "rest", "smile", t0, t1, k, held={"R": f'<g transform="translate(0 60)">{sack("$", .75)}</g>'})
        ch.walk(t0 + .2, tf + .6, 480 + k * 270)


# "Because more income doesn’t remove the incentives that created the pressure in the first place."
def incentives(c, sh, t0, t1):
    bg(sh, "wall")
    ti = W(c, "incentives", t0)
    sh.add(rect(850, 720, 220, 280, INK2, 6, 6))
    c.item(sh, Y.trophy("big", MUSTARD), 960, 720, 1.15, None)
    for k, (lk, x, f, ps) in enumerate(((TSP, 230, 1, "point"), (GSP, 610, 1, "point"), (FBP, 1310, -1, "pointL"), (BJP, 1690, -1, "pointL"))):
        ch = char(c, sh, x + (-200 if f > 0 else 200), 1000, 1.25, lk, f, "rest", "flat", t0, t1, k)
        ch.walk(t0 + .1, ti - .2, x)
        ch.pose(ti - .15 + k * .08, ps).feel(ti - .1, "angry")


# "There are football leagues in Europe that would give almost anything to have what Turkish football already has."
def envy(c, sh, t0, t1):
    g = eu_map(c, sh, {"Turkey": TR_FILL})
    tw, th = W(c, "give almost", t0), W(c, "Turkish", t0)
    x, y = g["points"]["istanbul"]
    c.item(sh, stad(330), x + 160, y + 100, 1, th - .2, "pop")
    for k, q in enumerate(("lisbon", "amsterdam", "copenhagen", "vienna", "dublin", "oslo")):
        a, b = g["points"][q]
        if b < 40:
            continue
        eye = f'<ellipse rx="44" ry="30" fill="{WHITE}" {p.S} stroke-width="5"/><circle cx="{18}" cy="6" r="15" fill="{INK}"/>'
        c.item(sh, eye, a, b, 1, t0 + .4 + k * .22, "pop")


# "Clubs with enormous identities."
def identities(c, sh, t0, t1):
    bg(sh)
    club_row(c, sh, 540, 250, (330, 750, 1170, 1590), t0 + .02, .2)


# "Supporters who care deeply."
def supporters(c, sh, t0, t1):
    bg(sh, "wall")
    for k, (lk, col, kt) in enumerate(((FAN_GS, "gs", 0), (FAN_FB, "fb", 0), (FAN_BJ, "bjk", 0), (FAN_TS, "ts", 0))):
        ch = char(c, sh, 390 + k * 380, 1000, 1.35, lk, 0, "celebrate", "grin", t0, t1, k)
        ch.jump(t0 + .3 + k * .18)
        ch.jump(t0 + 1.0 + k * .1)


# "Stadiums capable of producing some of the most extraordinary atmospheres in the game."
def atmosphere(c, sh, t0, t1):
    PL.pitch(sh, True, "", GSR, cols=(GSR, GSY, GSR, GSY, "#E8705A"), hoard_at=())
    tp = W(c, "extraordinary", t0)
    for k, x in enumerate((120, 290, 450, 1470, 1630, 1800)):
        c.item(sh, f'<circle r="86" fill="#E8705A" opacity=".35"/><circle r="50" fill="#F6A25A" opacity=".55"/><circle r="20" fill="{CREAM}"/>', x, 400 + (k % 2) * 60, 1, t0 + .4 + k * .35, "pop")
    c.item(sh, rect(-420, -80, 840, 160, WHITE, 5, 6) + f'<g>{logo("galatasaray", 0, 0, 136)}</g>' + rect(-420, -80, 250, 160, GSR, 5) + rect(170, -80, 250, 160, GSY, 5), 960, 450, 1, tp - .2, "down")
    c.item(sh, p.football(44), 960, 900, 1, None)


# "Turkey doesn’t need to manufacture a football culture. It has one."
def culture(c, sh, t0, t1):
    ist_bg(sh, 860)
    ti = W(c, "It has", t0)
    a = char(c, sh, 760, 1010, 1.45, FAN_FB, 1, "rest", "smile", t0, t1, 1)
    b = char(c, sh, 1170, 1010, .95, dict(KID, scarf=FBN, shirt=FBY), -1, "rest", "smile", t0, t1, 2)
    i = c.item(sh, p.football(44), 960, 962, 1, None)
    for k in range(4):
        d = (-90, 110)[k % 2], (110, -90)[k % 2]
        c.tween(i, t0 + .3 + k * .75, .7, f"translate({d[0]} 0) rotate(0)", f"translate({d[1]} 0) rotate({(200, -200)[k % 2]})", "sine.inOut")
    a.pose(ti - .1, "celebrate").feel(ti - .1, "happy")
    b.pose(ti, "celebrate").feel(ti, "happy")


# "What it needs is a system capable of protecting it."
def protect(c, sh, t0, t1):
    bg(sh)
    tp = W(c, "protecting", t0)
    c.item(sh, p.football(120), 960, 560, 1, None)
    d = "M640 240 Q820 250 960 160 Q1100 250 1280 240 V560 Q1270 820 960 960 Q650 820 640 560 Z"
    stroke(c, sh, tp - .7, d, 1.1, INK, 22, 2600)


# "Because you can spend €75 million on a footballer."
def buy_player(c, sh, t0, t1):
    bg(sh, "cork")
    pic(c, sh, t0 + .1, "osimhen", "Victor Osimhen", 700, 530, 560, 640, -3)
    printed(c, sh, W(c, "€75", t0), "€75 MILLION", 1340, 530, 68, "card")


# "You can negotiate a billion-dollar television deal."
def buy_tv(c, sh, t0, t1):
    bg(sh)
    c.item(sh, tv(720, 420, pitch_tv(720, 420) + f'<circle r="110" fill="{WHITE}"/>{logo("tff", 0, 0, 150)}'), 640, 540, 1, t0 + .02, "pop")
    c.item(sh, bundle(22, 330, "$"), 1390, 850, 1, W(c, "billion-dollar", t0) - .1, "up")


# "You can bring some of the most famous names in the world to Turkey."
def buy_names(c, sh, t0, t1):
    bg(sh, "cork")
    for k, (key, cap) in enumerate((("salah", "Mohamed Salah"), ("sane", "Leroy Sané"), ("leao", "Rafael Leão"))):
        pic(c, sh, W(c, "most famous", t0) - .5 + k * .45, key, cap, 400 + k * 560, 530, 440, 520, (-3, 1, 3)[k])


# "But there’s one thing a football competition can’t simply go out and buy when it runs short."
def cant_buy(c, sh, t0, t1):
    bg(sh, "wall")
    tc = W(c, "can’t", t0)
    sh.add(rect(980, 250, 720, 550, SOFT_BLUE, 7, 6) + rect(940, 200, 800, 80, GSR, 6, 8) + T("TRANSFER MARKET", 1340, 258, 48, WHITE)
           + "".join(f'<path d="M{1130 + k * 210} 330 V380 M{1080 + k * 210} 410 L{1130 + k * 210} 376 L{1180 + k * 210} 410 Z" fill="none" {p.S} stroke-width="7"/>' for k in range(3)))
    ch = char(c, sh, 560, 1000, 1.5, TFFM, 1, "rest", "flat", t0, t1, 1)
    c.item(sh, sack("$", 1.2), 800, 1000, 1, None)
    ch.look_at(t0 + .3, 1, -.3)
    ch.pose(tc, "shrug").feel(tc, "worried")


# "The belief that the result is decided on the pitch."
def on_the_pitch(c, sh, t0, t1):
    PL.pitch(sh, True, "SÜPER LİG", RED, cols=(GSR, GSY, FBN, FBY, WHITE, BLACK), hoard_at=(960,))
    a = player(c, sh, "gs", 470, 1000, 1.35, 1, "rest", "flat", "9", 1, t0, t1, 1)
    b = player(c, sh, "fb", 1450, 1000, 1.35, -1, "rest", "flat", "10", 2, t0, t1, 2)
    c.item(sh, p.football(56), 960, 940, 1, t0 + .3, "drop")
    a.look_at(t0 + .8, 1, .6); b.look_at(t0 + .9, -1, .6)
