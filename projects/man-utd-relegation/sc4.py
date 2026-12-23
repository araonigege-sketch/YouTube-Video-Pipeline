"""Part 4: Adidas again (three podiums), the supporter in Lagos, exposure, and what it all adds up to."""
from common import *  # noqa: F401,F403
from places import *  # noqa: F401,F403


def back_adidas(c, sh, t0, t1):
    """Back in the boardroom with the kit rail: the Adidas executive holds up the shirt."""
    boardroom(sh)
    ta, tn = W(c, "back to Adidas.", t0), W(c, "£90 million", t0)
    sh.add(rect(1240, 480, 480, 14, BRASS, 5, 6) + rect(1250, 490, 14, 550, BRASS, 5) + rect(1696, 490, 14, 550, BRASS, 5))
    for k in range(3):
        sh.add(f'<g transform="translate({1340 + k * 140} 500)"><path d="M-62 10 L-20 0 Q0 16 20 0 L62 10 L82 74 L52 86 L48 56 L48 190 L-48 190 L-48 56 L-52 86 L-82 74 Z" fill="{RED}" {p.S}/>{logo("manutd", 26, 62, 34)}{logo("adidas", -26, 62, 22)}</g>')
    a = char(c, sh, -160, 1050, 1.3, ADI, 1, "rest", "smile", t0, t1, 1)
    a.walk(t0 + .05, t0 + 1.5, 620)
    u = char(c, sh, 1060, 1050, 1.3, CHIEF, -1, "rest", "smile", t0, t1, 2)
    c.item(sh, crest("adidas", 100, True), 830, 470, 1, ta, "pop", sfx="pop")
    a.pose(ta + .4, "present"); u.pose(ta + .8, "hips")


def ninety_avg(c, sh, t0, t1):
    """On paper: the contract on the table with the average written on it."""
    boardroom(sh)
    tn = W(c, "£90 million", t0)
    a = char(c, sh, 500, 1000, 1.25, ADI, 1, "rest", "smile", t0, t1, 3)
    u = char(c, sh, 1420, 1000, 1.25, CHIEF, -1, "rest", "smile", t0, t1, 4)
    sh.add(table(960, 860, 1240))
    c.item(sh, sheet(420, 330, "CONTRACT", 0, WHITE), 960, 690, 1, None)
    c.item(sh, T("£90M", 0, 0, 96, INK) + T("A YEAR, ON AVERAGE", 0, 56, 32, INK), 960, 700, 1, tn - .1, "pop")
    a.pose(tn, "point").look_at(tn, .8, .3); u.look_at(tn, -.8, .3).nod(tn + .6)


def podiums(c, sh, t0, t1):
    """Three plinths with the same shirt on them: Champions League, no Champions League, outside the Premier League."""
    base(sh, "#C9D3D6", "#7D8A90", 860)
    sh.add("".join(lamp(x, 0, 60, INK, False) for x in (330, 860, 1560)))
    t9, t8, t4 = W(c, "£90 million in", t0), W(c, "£80 million without", t0), W(c, "£40 million.", t0)
    tq, to = W(c, "But on Quinn’s", t0), W(c, "Outside the Premier", t0)
    sh_ = lambda col: f'<path d="M-92 14 L-30 0 Q0 24 30 0 L92 14 L122 108 L78 126 L72 84 L72 280 L-72 280 L-72 84 L-78 126 L-122 108 Z" fill="{col}" {p.S}/>{logo("manutd", 38, 92, 48)}{logo("adidas", -38, 92, 32)}'
    for k, (x, h, t, n, v, st, col) in enumerate(((330, 420, t9, "CHAMPIONS LEAGUE", "£90M", "pill", RED), (860, 373, t8, "NO CHAMPIONS LEAGUE", "£80M", "card", RED), (1560, 187, to, "OUTSIDE THE PREMIER LEAGUE", "≈ £40M", "red", "#A85A5E"))):
        c.item(sh, rect(-170, -h, 340, h, WHITE, 6, 6) + rect(-190, -h - 24, 380, 30, "#E3DCC8", 6, 6), x, 1000, 1, (tq + .2 if k == 0 else t - .5), "up", bleed=True)
        c.item(sh, f'<g transform="scale(.82)">{sh_(col)}</g>', x, 1000 - h - 262, 1, (tq + .6 if k == 0 else t - .1), "pop")
        c.item(sh, T(n, 0, 0, 30, INK) if k == 0 else T("WITHOUT", 0, -34, 27, INK) + T("CHAMPIONS LEAGUE", 0, 0, 28, INK) if k == 1 else T("OUTSIDE THE", 0, -34, 27, INK) + T("PREMIER LEAGUE", 0, 0, 27, INK), x, 1000 - h + 60 + (30 if k else 0), 1, t, "fade")
        label(c, sh, (t9 if k == 0 else t8 if k == 1 else t4) - .05, v, x, 1000 - h + (140, 164, 142)[k], st, 64 if k < 2 else 56, sfx="ding" if k == 2 else None)
    q = char(c, sh, 1210, 1060, .95, dict(hair="side", hair_color="#8A7A66", glasses=True, **C.casual("#F3F0E4", "#4A5A6A", collar=INK2)), -1, "rest", "flat", t0, t1, 5)
    q.pose(t9, "pointL").pose(t8, "rest").look_at(t8, -.7, -.2).pose(to, "point").look_at(to, .8, -.2).feel(t4, "worried")


def lagos(c, sh, t0, t1):
    """A street in Lagos: the supporter hears the news from a friend's phone, looks at the shirt, and keeps it on."""
    lagos_street(sh)
    tl, tn, tb = W(c, "supporter in Lagos", t0), W(c, "isn’t going to throw", t0), W(c, "got relegated.", t0)
    c.item(sh, danfo(1.25), 1480, 890, 1, t0 + .2, "right", d=1.1)
    sh.add(f'<g transform="translate(270 1010) scale(1.15)">{umbrella_stall(MONEY, MUSTARD)}</g>')
    sh.add(rect(520, 930, 130, 130, "#8B9A9E", 5, 8) + rect(506, 914, 158, 24, INK2, 5, 6) + T("BIN", 585, 1010, 38, WHITE))
    f = char(c, sh, 880, 1050, 1.4, LAGOS_FAN, 1, "rest", "smile", t0, t1, 6)
    g = char(c, sh, 1260, 1050, 1.3, dict(hair="curly", hair_color="#22282C", skin="#9A6A44", **C.casual("#5E8FC0", "#4A5A6A")), -1, "rest", "o", t0, t1, 7,
             held={"R": rect(-24, -78, 48, 84, BLACK, 5, 8) + rect(-18, -70, 36, 62, "#CFE0DC", 0, 4) + rect(-14, -40, 28, 14, BRICK, 0, 2)})
    label(c, sh, tl + .1, "LAGOS", 960, 110, "tag", 60)
    g.pose(t0 + .5, "present").pose(tb - .2, "shrug")
    f.look_at(t0 + .8, .9, 0).look_at(tn - .2, -.9, .7).shake_head(tn + .2)
    f.pose(tn + .9, "hips").feel(tn + 1.2, "smug")
    f.pose(tb + .1, "fistup").mouth(tb, "grin")


def sponsor_buys(c, sh, t0, t1):
    """A market with two stalls: the supporter's sells scarves, the sponsor's stall sells eyes on a screen."""
    market(sh)
    tb, te = W(c, "very different", t0), W(c, "buying exposure.", t0)
    for x, n, col in ((500, "LOYALTY", RED), (1400, "EXPOSURE", INK2)):
        sh.add(rect(x - 270, 380, 16, 470, DARKWOOD, 4) + rect(x + 254, 380, 16, 470, DARKWOOD, 4) + awning(x, 330, 580, 80, col))
        c.item(sh, sign(n, 330, 70, col, WHITE, 46), x, 280, 1, (t0 + .2 if x == 500 else te - .1), "pop")
    for k in range(3):
        sh.add(f'<g transform="translate({360 + k * 140} 470)"><path d="M-22 0 L22 0 L22 200 L-22 200 Z" fill="{[RED, WHITE, BLACK][k]}" {p.S}/>' + "".join(rect(-22, 30 + q * 50, 44, 22, [WHITE, RED, RED][k], 3) for q in range(3)) + "</g>")
    c.item(sh, rect(-190, -120, 380, 230, BLACK, 7, 12) + rect(-176, -106, 352, 202, "#6FA36A", 0, 4) + f'<g transform="translate(0 -8)">{logo("adidas", 0, 0, 90)}</g>', 1400, 560, 1, tb - .2, "pop")
    eye = f'<path d="M-46 0 Q0 -44 46 0 Q0 44 -46 0 Z" fill="{WHITE}" {p.S} stroke-width="4"/><circle r="16" fill="{INK}"/>'
    for k, (x, y) in enumerate(((1130, 460), (1130, 600), (1130, 740), (1690, 460), (1690, 600), (1690, 740))):
        c.item(sh, eye, x, y, .9, te + .1 + k * .08, "pop")
    f = char(c, sh, 500, 1060, 1.15, LAGOS_FAN, 1, "rest", "smile", t0, t1, 8)
    a = char(c, sh, 850, 1060, 1.15, ADI, 1, "rest", "flat", t0, t1, 9)
    a.look_at(t0 + .2, -.8, 0).pose(tb, "point").look_at(tb, .8, -.5).feel(te, "happy")
    f.look_at(tb, .8, -.3)


def exposure(c, sh, t0, t1):
    """The same shirt, two nights: a blazing Champions League evening, then a wet Saturday in front of a few umbrellas."""
    tu, tw, ts = W(c, "Champions League night", t0), W(c, "a lot more", t0), W(c, "a wet Saturday", t0)
    sh.surface = "night"
    for k, x in enumerate((0, 960)):
        night = k == 0
        sh.add(f'<svg x="{x}" y="0" width="960" height="1080" viewBox="0 0 960 1080">' + rect(0, 0, 960, 1080, NIGHT if night else "#A9B4B6", 0) + f'<g transform="scale(.5 1)">{stand(250, 600, seed=5 + k, night=night, full=1.0 if night else .28, cols=(RED, WHITE, RED, "#E7B7A8") if night else (GREY, SKY, MUSTARD))}</g>'
               + rect(0, 590, 960, 60, NAVY if night else INK2, 5) + T("CHAMPIONS LEAGUE" if night else "CHAMPIONSHIP", 250, 634, 38, WHITE) + rect(0, 650, 960, 430, "#6FA36A" if night else "#8C9A62", 0)
               + ("" if night else "".join(f'<ellipse cx="{cx}" cy="{cy}" rx="{r}" ry="{r * .18}" fill="#8FA9AE"/>' for cx, cy, r in ((220, 980, 130), (700, 900, 110), (560, 1040, 150))))
               + ("".join(f'<path d="M{lx} 60 L{lx - 130} 640 L{lx + 130} 640 Z" fill="#F6E7B0" opacity=".14"/>' + rect(lx - 70, 20, 140, 56, "#F6E7B0", 5, 8) for lx in (170, 790)) if night else "") + "</svg>")
    sh.add('<svg x="968" y="0" width="952" height="1080" viewBox="968 0 952 1080">')
    rain(c, sh, t0, t1, 44, 8)
    sh.add("</svg>")
    sh.add(rect(952, 0, 16, 1080, INK, 0))
    for k, x in enumerate((690, 1650)):
        u = player(c, sh, "united", x, 1040, 1.25, 0, "rest", "grin" if k == 0 else "flat", 9, k, t0, t1, 10 + k)
        if k == 0:
            u.pose(tu, "celebrate")
        else:
            u.pose(ts, "hips").feel(ts, "sad")
    for q in range(5):
        c.item(sh, rect(-34, -24, 68, 44, BLACK, 4, 6) + f'<circle r="15" fill="#CFE0DC" {p.S} stroke-width="3"/><path d="M0 -54 L14 -30 L-14 -30 Z" fill="{MUSTARD}"/>', (70, 190, 310, 430, 890)[q], 560, 1, tu + .2 + q * .1, "pop")
    c.item(sh, rect(-34, -24, 68, 44, BLACK, 4, 6) + f'<circle r="15" fill="#CFE0DC" {p.S} stroke-width="3"/>', 1420, 560, 1, ts + .2, "pop")
    label(c, sh, tw - .1, "WORTH FAR MORE", 480, 180, "pill", 58)
    label(c, sh, ts, "WET SATURDAY", 1440, 180, "card", 54)


def adds_up(c, sh, t0, t1):
    """The three jars again, all lower: the clerk turns the counter to £392 million."""
    counting_room(sh)
    tq, tm, tf = W(c, "In Quinn’s model", t0), W(c, "£392 million.", t0), W(c, "United’s revenue", t0)
    for k, (x, n, col, h0, h1) in enumerate(((380, "COMMERCIAL", RED, 330, 210), (760, "BROADCASTING", "#4B2A66", 215, 60), (1140, "MATCHDAY", MONEY, 160, 118))):
        sh.add(rect(x - 38, 0, 76, 190, BRASS, 6) + rect(x - 54, 180, 108, 32, BRASS, 6, 6))
        level(c, sh, x, 844, 246, h0, h1, tf - .1 + k * .25, 1.1, MUSTARD)
        sh.add(glass_jar(x, 850, 260, 440) + rect(x - 170, 850, 340, 26, DARKWOOD, 5, 4) + f'<g transform="translate({x} 925)">{sign(n, 300, 58, col, WHITE, 32)}</g>')
    sh.add(rect(1360, 170, 480, 300, INK, 7, 12) + "" + rect(1390, 250, 420, 190, CREAM, 5, 8))
    i = c.item(sh, T("£677.6M", 0, 0, 88, INK), 1600, 376, 1, None)
    a1 = c.item(sh, T("YEAR TO JUNE 2026", 0, 0, 36, WHITE), 1600, 226, 1, None)
    c.hide(i, tm - .25)
    c.hide(a1, tm - .25)
    c.item(sh, T("IN THE CHAMPIONSHIP", 0, 0, 36, WHITE), 1600, 226, 1, tm - .2, "fade", d=.1)
    c.item(sh, chip("a hypothetical first season", INK2, 32), 1600, 508, 1, W(c, "hypothetical first", t0) - .1, "pop")
    label(c, sh, tq, "QUINN’S MODEL", 1600, 110, "card", 38)
    c.item(sh, T("≈ £392M", 0, 0, 92, BRICK), 1600, 376, 1, tm - .15, "pop", sfx="ding")
    k_ = char(c, sh, 1450, 1050, 1.12, CLERK, 1, "rest", "flat", t0, t1, 12)
    f = char(c, sh, 1740, 1050, 1.12, CFO, -1, "rest", "flat", t0, t1, 13)
    k_.look_at(tf, -.8, -.2).pose(tm - .3, "holdup").feel(tm, "shocked")
    f.look_at(tf, -.8, -.2).look_at(tm, -.2, -.8).pose(tm + .2, "facepalm").feel(tm, "worried")


def scenario(c, sh, t0, t1):
    """A model on a table, not a crystal ball; and next to last year's stack, a gap of £286 million."""
    office(sh, planner=False, cabinets=False)
    ts, tl, te = W(c, "a scenario,", t0), W(c, "£286 million", t0), W(c, "earned in the year", t0)
    label(c, sh, ts - .1, "A SCENARIO, NOT A FORECAST", 640, 90, "card", 46)
    # two stacks to scale on one plinth: 677.6 and 392
    sh.add(rect(330, 950, 900, 34, DARKWOOD, 6, 6) + rect(360, 984, 840, 96, "#8E6A48", 6))
    H = lambda v: round(v / 677.6 * 24)
    sh.add(f'<g transform="translate(560 950)">{notes_stack(H(677.6), 230)}</g><g transform="translate(990 950)">{notes_stack(H(392), 230)}</g>')
    sh.add(T("YEAR TO JUNE 2026", 560, 1040, 30, WHITE) + T("CHAMPIONSHIP", 990, 1040, 30, WHITE))
    top = H(677.6) * 25
    c.item(sh, f'<path d="M-115 0 L115 0 M-115 {-(H(677.6) - H(392)) * 25} L115 {-(H(677.6) - H(392)) * 25}" stroke="{BRICK}" stroke-width="7" stroke-dasharray="16 12"/>' + f'<path d="M0 -12 L0 {-(H(677.6) - H(392)) * 25 + 12}" stroke="{BRICK}" stroke-width="7"/>', 990, 950 - H(392) * 25, 1, tl - .3, "fade")
    label(c, sh, tl - .1, "≈ £286M LESS", 990, 950 - H(392) * 25 - 110, "red", 50, sfx="thud")
    f = char(c, sh, 1530, 1050, 1.3, CFO, -1, "rest", "flat", t0, t1, 14)
    f.pose(ts, "pointL").pose(tl - .2, "rest").look_at(tl, -.9, -.1).feel(tl + .2, "shocked").pose(te, "facepalm")


def cut_costs(c, sh, t0, t1):
    """An ordinary workshop next door takes a pair of scissors to its bills, and it works."""
    base(sh, "#C9D8C8", "#A98F66", 810)
    tb, tc = W(c, "most businesses", t0), W(c, "cut their costs.", t0)
    sh.add(rect(110, 110, 560, 330, "#BFD6DA", 7, 6) + sign("BAKERY", 300, 72, "#A5542E", WHITE, 46).join(('<g transform="translate(390 180)">', "</g>")) + "".join(rect(150 + k * 130, 330, 110, 60, "#D9A15F", 5, 28) for k in range(4)))
    b = char(c, sh, 760, 1050, 1.35, dict(hair="bun", hair_color="#22282C", skin="#C99A74", **C.casual(WHITE, "#4A5A6A", collar=BRICK)), 1, "rest", "flat", t0, t1, 15)
    top = c.item(sh, rect(-190, -290, 380, 290, WHITE, 6, 6) + T("COSTS", 0, -220, 54, INK) + "".join(rect(-140, -180 + k * 40, 280 - k * 30, 14, "#C2CACA", 0, 6) for k in range(4)), 1210, 657, 1, None)
    bot = c.item(sh, rect(-190, 0, 380, 270, WHITE, 6, 6) + "".join(rect(-140, 40 + k * 44, 240 - (k % 2) * 60, 14, "#C2CACA", 0, 6) for k in range(5)) + f'<line x1="-190" y1="0" x2="190" y2="0" stroke="{WHITE}" stroke-width="8"/><line x1="-190" y1="0" x2="190" y2="0" stroke="{INK}" stroke-width="4" stroke-dasharray="14 10"/>', 1210, 657, 1, None)
    sc = f'<path d="M0 0 L150 -34 M0 0 L150 34" stroke="#8B979C" stroke-width="16" stroke-linecap="round"/><circle cx="-34" cy="-30" r="30" fill="none" stroke="{BRICK}" stroke-width="14"/><circle cx="-34" cy="30" r="30" fill="none" stroke="{BRICK}" stroke-width="14"/><circle r="8" fill="{INK}"/>'
    s = c.item(sh, sc, 1010, 657, 1, tb + .1, "pop")
    c.tween(s, tc - .5, .5, "translate(0 0) scale(1)", "translate(330 0) scale(1)", "power1.inOut")
    c.tween(bot, tc, .7, "translate(0 0) rotate(0)", "translate(30 640) rotate(12)", "power2.in")
    tn = W(c, "nearly £300", t0)
    sh.add(rect(1500, 130, 330, 260, WHITE, 6, 6) + f'<path d="M1530 350 L1800 350 M1530 160 L1530 350" {p.S} stroke-width="5" fill="none"/>')
    li = c.item(sh, f'<path d="M1545 200 L1620 190 L1690 215 L1790 330 M1790 330 l -34 -8 M1790 330 l -4 -34" fill="none" stroke="{BRICK}" stroke-width="11" stroke-linecap="round"/>', 0, 0, 1, tn, "fade")
    b.look_at(tn, .9, -.6).pose(tb, "point").look_at(tb, .9, 0).feel(tc + .1, "happy").pose(tc + .3, "relaxed")
    c.sfx_at(tc - .3, "snap")


def contracts_chained(c, sh, t0, t1):
    """At United the scissors bounce off: the contracts are chained shut."""
    office(sh, night=True, planner=False)
    ti = W(c, "a lot more", t0)
    for k, x in enumerate((640, 900, 1160)):
        sh.add(f'<g transform="translate({x} 560)">{sheet(210, 290, "CONTRACT", 6, WHITE, RED)}</g>')
    link = "".join(f'<ellipse cx="{x}" cy="{560 + 26 * math.sin(x / 90):.0f}" rx="30" ry="18" fill="none" stroke="#7D8A90" stroke-width="13"/><ellipse cx="{x}" cy="{560 + 26 * math.sin(x / 90):.0f}" rx="30" ry="18" fill="none" stroke="{INK}" stroke-width="3" opacity=".6"/>' for x in range(560, 1330, 48))
    c.item(sh, link, 0, 0, 1, t0 + .5, "fade")
    c.item(sh, rect(-52, -20, 104, 90, BRASS, 6, 10) + f'<path d="M-32 -20 L-32 -56 Q0 -96 32 -56 L32 -20" fill="none" {p.S} stroke-width="14"/><circle cx="0" cy="20" r="11" fill="{INK}"/>', 900, 590, 1, t0 + .9, "pop", sfx="thud")
    a = char(c, sh, 380, 1050, 1.3, CFO, 1, "rest", "flat", t0, t1, 16)
    b = char(c, sh, 1500, 1050, 1.3, CHIEF, -1, "rest", "flat", t0, t1, 17)
    a.pose(t0 + .3, "point").feel(t0 + 1.0, "shocked").pose(ti, "facepalm")
    b.look_at(t0 + .4, -.8, -.1).feel(ti, "worried").pose(ti, "shrug")
