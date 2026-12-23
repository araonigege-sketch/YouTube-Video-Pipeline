"""Part 1, the hook: the 2023 signing, the buried clause, the cut and the notice, the laugh; Arsenal in the rain,
bottom at Christmas, the record results three months earlier; the second envelope; the lift that only goes down."""
from common import *  # noqa: F401,F403
from places import *  # noqa: F401,F403


def doc_contract(w=210, h=270, title="CONTRACT", seal=RED):
    return sheet(w, h, title, 6, WHITE, seal)


def sign_deal(c, sh, t0, t1):
    """2023, the boardroom: the Adidas executive and United's chief sign, then shake hands."""
    boardroom(sh)
    ts, ta = W(c, "signed a 10-year", t0), W(c, "Adidas,", t0)
    a = char(c, sh, 560, 1050, 1.3, ADI, 1, "rest", "smile", t0, t1, 1)
    b = char(c, sh, 1360, 1050, 1.3, CHIEF, -1, "rest", "smile", t0, t1, 2)
    sh.add(table(960, 770, 1200))
    c.item(sh, f'<g transform="scale(1 .45)">{doc_contract(300, 330)}</g>', 960, 800, 1, t0 + .1, "fade")
    c.item(sh, calendar("SIGNED", "2023", .78), 1202, 250, 1, t0 + .15, "pop")
    b.pose(ts - .15, "shakeL").look_at(ts - .2, -.8, .9)
    pen = f'<g transform="rotate(28)"><rect x="-6" y="-92" width="12" height="80" rx="5" fill="{BLACK}" {p.S} stroke-width="3"/><path d="M-6 -12 L6 -12 L0 4 Z" fill="{BRASS}" {p.S} stroke-width="3"/></g>'
    i = c.item(sh, pen, 1010, 798, 1.1, ts - .1, "pop")
    c.tween(i, ts + .2, .22, "translate(0 0) scale(1.1)", "translate(36 -5) scale(1.1)", "sine.inOut", 5, True)
    label(c, sh, W(c, "10-year", t0) + .1, "10 YEARS", 960, 520, "tag", 56)
    c.item(sh, crest("adidas", 80, True), 600, 965, 1, ta - .15, "pop", sfx="pop")
    sh.add(f'<g transform="translate(1320 965)">{crest("manutd", 84, True)}</g>')
    c.hide(i, ta - .05)
    a.pose(ta - .1, "shake").mouth(ta - .1, "grin")
    b.look_at(ta - .1, 0, 0).mouth(ta, "grin")
    a.nod(ta + .5, 2)


def money_deal(c, sh, t0, t1):
    """The guarantee: a trolley of cash is wheeled into the boardroom; a small asterisk is hung on it."""
    boardroom(sh)
    b = char(c, sh, 1520, 1030, 1.35, CHIEF, -1, "rest", "smile", t0, t1, 3)
    tr = (f'<g transform="translate(0 0)">{notes_stack(8, 190)}<g transform="translate(200 0)">{notes_stack(9, 190)}</g><g transform="translate(-200 0)">{notes_stack(7, 190)}</g></g>'
          + rect(-330, 0, 660, 28, INK2, 5, 6) + "".join(f'<circle cx="{x}" cy="62" r="34" fill="{BLACK}" {p.S} stroke-width="5"/><circle cx="{x}" cy="62" r="12" fill="{GREY}"/>' for x in (-240, 240)))
    tr += f'<g transform="translate(0 66)">{crest("adidas", 46, True)}</g>'
    i = c.item(sh, tr, 860, 920, 1, None)
    slide(c, i, t0 + .05, 1.3, -1300, 0, 0, 0, ease="power2.out")
    a = char(c, sh, -900, 1030, 1.35, ADI, 1, "shake", "smile", t0, t1, 4)
    a.walk(t0 + .05, t0 + 1.35, 390)
    tm, tj = W(c, "£900 million,", t0), W(c, "subject to", t0)
    b.look_at(t0 + .4, -.9, .3).pose(tm - .1, "celebrate").feel(tm - .1, "happy")
    b.jump(tm, 40)
    label(c, sh, tm - .1, "£900 MILLION", 860, 560, "pill", 84, sfx="cash")
    label(c, sh, W(c, "a minimum", t0) - .1, "GUARANTEED MINIMUM", 860, 460, "tag", 40)
    b.pose(tj - .1, "rest").mouth(tj + .1, "smile")
    c.item(sh, f'<line x1="0" y1="-60" x2="0" y2="-20" {p.S} stroke-width="4"/>' + chip("* CERTAIN ADJUSTMENTS", MUSTARD, 30, INK), 860, 868, 1, tj, "pop")
    a.look_at(tj, .9, .6).pose(tj - .15, "present")


def clause_hunt(c, sh, t0, t1):
    """The records room: the lawyer pulls out the agreement; one line in it glows under the lens."""
    archive(sh)
    l = char(c, sh, 620, 1040, 1.35, LAWYER, 1, "rest", "flat", t0, t1, 5)
    sh.add(desk(1020, 860, 700))
    dc = rect(-230, -330, 460, 480, WHITE, 6, 6) + T("AGREEMENT", 0, -276, 40) + "".join(f'<line x1="-180" y1="{y}" x2="{180 - (k % 3) * 40}" y2="{y}" stroke="{INK2}" stroke-width="6" opacity=".35"/>' for k, y in enumerate((-230, -196, -162, -128, 10, 44, 78, 112)))
    c.item(sh, dc, 1040, 640, 1, t0 + .15, "up")
    tb, ti = W(c, "buried", t0), W(c, "interesting clause.", t0)
    l.pose(t0 + .4, "point").look_at(t0 + .4, .9, .2)
    c.item(sh, rect(-196, -34, 392, 78, MUSTARD, 4, 6) + "".join(f'<line x1="-170" y1="{y}" x2="{x}" y2="{y}" stroke="{INK}" stroke-width="7"/>' for y, x in ((-10, 170), (18, 90))), 1040, 586, 1, ti - .3, "fade")
    m = c.item(sh, p.magnifier(118), 1040, 592, 1, None)
    slide(c, m, tb - .1, 1.0, 560, 300, 0, 0)
    c.tw(f'tl.set("#{m}",{{opacity:0}},{sh.t0 if sh.t0 < tb - .1 else tb - .2:.3f});tl.set("#{m}",{{opacity:1}},{tb - .1:.3f});')
    l.feel(ti - .1, "shocked")
    c.sfx_at(ti - .3, "ding")


def lift_down(c, sh, t0, t1):
    """The league building: United ride the lift down, out of the Premier League."""
    league_building(sh)
    tp, to = W(c, "playing outside", t0), W(c, "Premier League,", t0)
    cab = c.uid("cab")
    sh.add(f'<g transform="translate(960 470)"><g id="{cab}" data-bleed="1" transform="translate(0 0)">{lift_cabin(f"<g transform=\"translate(0 -318)\">{crest("manutd", 50)}</g>")}</g></g>')
    u = player(c, sh, "united", 960, 456, .6, 0, "rest", "smile", 7, 0, t0, t1, 6)
    d1 = max(1.4, to - tp + .5)
    c.tween(cab, tp - .1, d1, "translate(0 0)", "translate(0 530)", "power1.inOut")
    u.move(tp - .1, d1, y=986, ease="power1.inOut")
    u.feel(tp + .1, "worried").look_at(tp + .1, 0, -1)
    for k, (x, lk) in enumerate(((250, RIVAL), (400, RIVAL2), (1290, RIVAL3), (1620, OFFICIAL))):
        r_ = char(c, sh, x, 438, .52, lk, 1 if x < 960 else -1, "rest", "smile", t0, t1, 10 + k)
        r_.look_at(tp + .2, 1 if x < 960 else -1, .8)
        if k == 1:
            r_.pose(tp + .5, "wave").wave(tp + .8, 3)
    sh.add(f'<g transform="translate(380 974)">{Y.box("", 120, 80)}</g><g transform="translate(1330 974)"><path d="M-40 -60 L40 -60 L32 0 L-32 0 Z" fill="{SKY}" {p.S} stroke-width="5"/></g>')
    f = char(c, sh, 1560, 972, .72, CLERK, -1, "rest", "o", t0, t1, 15)
    f.pose(to + .1, "present")


def half_cheque(c, sh, t0, t1):
    """The Adidas executive takes scissors to the yearly payment."""
    meeting_room(sh)
    a = char(c, sh, 480, 1040, 1.4, ADI, 1, "point", "flat", t0, t1, 7)
    b = char(c, sh, 1690, 1040, 1.3, CHIEF, -1, "rest", "flat", t0, t1, 8)
    w, h = 820, 330
    def half(x0, clip):
        return (f'<clipPath id="{clip}"><rect x="{x0}" y="{-h / 2 - 20}" width="{w / 2 + 14}" height="{h + 40}"/></clipPath><g clip-path="url(#{clip})">' + rect(-w / 2, -h / 2, w, h, "#EEF3E4", 6, 10) + rect(-w / 2, -h / 2, w, 62, BLACK, 5, 10)
                + T("ANNUAL PAYMENT", 0, -h / 2 + 44, 34, WHITE) + f'<g transform="translate({-w / 4} 40)">{crest("adidas", 100)}</g><g transform="translate({w / 4} 40)">{crest("manutd", 130)}</g>'
                + f'<line x1="0" y1="{-h / 2 + 70}" x2="0" y2="{h / 2}" stroke="{INK2}" stroke-width="5" stroke-dasharray="14 12"/></g>')
    c.item(sh, half(-w / 2 - 14, c.uid("cl")), 1010, 560, 1, None)
    r = c.item(sh, half(0, c.uid("cl")), 1010, 560, 1, None)
    tc, t5 = W(c, "cut its annual", t0), W(c, "50%.", t0)
    sc = c.item(sh, f'<g stroke-linejoin="round"><path d="M0 -120 L16 70 L0 80 Z M0 -120 L-16 70 L0 80 Z" fill="#C9D2D4" {p.S} stroke-width="5"/><circle cx="-34" cy="112" r="30" fill="none" stroke="{RED}" stroke-width="15"/><circle cx="34" cy="112" r="30" fill="none" stroke="{RED}" stroke-width="15"/></g>', 1010, 850, 1, t0 + .15, "fade")
    slide(c, sc, tc - .1, .9, 0, 0, 0, -330, ease="power1.inOut")
    b.look_at(t0 + .1, -.9, .2)
    c.tween(r, t5 - .15, .7, "translate(0 0) rotate(0)", "translate(40 240) rotate(7)", "power2.in")
    c.hide(sc, t5 - .1)
    label(c, sh, t5 - .1, "−50%", 1220, 420, "red", 110, sfx="snap")
    b.feel(t5 - .1, "shocked").pose(t5 - .1, "facepalm")
    a.pose(tc - .2, "present").mouth(t5, "smile")


def terminate(c, sh, t0, t1):
    """One season's notice: he hands over an envelope and walks out; the season's calendar runs down."""
    boardroom(sh)
    tg, tn = W(c, "by giving", t0), W(c, "one full season’s", t0)
    b = char(c, sh, 1330, 1030, 1.35, CHIEF, -1, "rest", "flat", t0, t1, 9)
    a = char(c, sh, 900, 1030, 1.35, ADI, 1, "rest", "flat", t0, t1, 10)
    env = rect(-90, -58, 180, 116, WHITE, 5, 4) + f'<path d="M-90 -58 L0 14 L90 -58" fill="none" {p.S} stroke-width="5"/>' + T("NOTICE", 0, 44, 32, BRICK)
    a.pose(t0 + .15, "shake")
    c.item(sh, env, 1120, 770, 1, t0 + .25, "pop")
    b.pose(t0 + .7, "shakeL").look_at(t0 + .4, -.6, .8).feel(W(c, "terminate", t0), "shocked")
    a.pose(tg - .1, "rest")
    c.item(sh, calendar("NOTICE", "1 SEASON", .8, INK2), 1202, 250, 1, tn - .1, "pop")
    a.walk(tg + .1, t1 - .1, 260)
    b.look_at(tg + .5, -1, 0)


def trophy_wall(c, sh, t0, t1):
    """The corridor of history: framed years since 1974; nobody has seen that word in nearly fifty years."""
    corridor(sh, "#D9B98C", lamps=False)
    sh.surface = "wood"
    tn = W(c, "nearly 50 years.", t0)
    for k, yr in enumerate(("1974", "1984", "1994", "2004", "2014", "2023")):
        dark = k == 0
        inner = (f'<g transform="translate(0 -10)">{Y.trophy("big") if False else ""}</g>' + (T("RELEGATED", 0, -10, 34, BRICK) if dark else f'<g transform="translate(0 40) scale(1.15)"><path d="M-26 -92 L26 -92 Q24 -44 6 -38 L6 -20 L20 -20 L20 0 L-20 0 L-20 -20 L-6 -20 L-6 -38 Q-24 -44 -26 -92 Z" fill="{MUSTARD}" {p.S} stroke-width="4"/></g>'))
        sh.add(framed(200 + k * 304, 330, 250, 250, inner) + T(yr, 200 + k * 304, 512, 40, INK))
    a = char(c, sh, -160, 1030, 1.02, CHIEF, 1, "rest", "smile", t0, t1, 11)
    b = char(c, sh, 1990, 1030, 1.02, ADI2, -1, "rest", "smile", t0, t1, 12)
    a.walk(t0 + .05, t0 + 1.7, 700)
    b.walk(t0 + .05, t0 + 1.7, 1180)
    a.pose(t0 + 1.8, "present").look_at(t0 + 1.8, .4, -.8)
    b.look_at(t0 + 1.9, -.4, -.8)
    L_ = 1760
    pid = c.uid("ar")
    sh.add(f'<path id="{pid}" d="M200 145 L1740 145" fill="none" stroke="{BRICK}" stroke-width="10" stroke-linecap="round" stroke-dasharray="{L_}" stroke-dashoffset="{L_}"/>')
    c.draw_on(f"#{pid}", tn - 1.2, 1.1, L_)
    label(c, sh, tn - .05, "NEARLY 50 YEARS", 960, 145, "tag", 54)
    b.feel(tn, "happy")


def formality(c, sh, t0, t1):
    """“A formality”: the lawyer points at the clause; the chief laughs and waves it away."""
    boardroom(sh)
    tf, tl = W(c, "formality.", t0), W(c, "That clause", t0)
    b = char(c, sh, 1240, 1050, 1.3, CHIEF, -1, "rest", "smile", t0, t1, 13)
    l = char(c, sh, 640, 1050, 1.3, LAWYER, 1, "rest", "frown", t0, t1, 14)
    sh.add(table(960, 770, 1240))
    c.item(sh, sheet(210, 150, "CLAUSE", 2, "#F6E3A8", BRICK), 920, 700, 1, None)
    l.pose(tl + .1, "point").brow(tl + .1, "worry")
    b.look_at(tl + .3, -.7, .6)
    b.pose(tf - .5, "shrug").feel(tf - .4, "happy")
    b.nod(tf, 3, 8)
    label(c, sh, tf - .1, "A FORMALITY", 940, 520, "card", 42, rot=-2)
    l.pose(tf + .1, "facepalm")


def arsenal_loss(c, sh, t0, t1):
    """20 December 2026: rain at Arsenal. The home side celebrate; United's players stand beaten."""
    pitch(sh, True, "ARSENAL", "#9E2A24", 1, ("#D8372F", WHITE, "#D8372F", "#E7B7A8"))
    tl, ta = W(c, "United lost", t0), W(c, "Arsenal,", t0)
    c.item(sh, calendar("DECEMBER", "20", .85), 230, 350, 1, t0 + .1, "pop")
    sb = X.scoreboard([""], 900, 210)
    sh.add(f'<g transform="translate(960 220)">{rect(-470, -115, 940, 230, BLACK, 8, 16)}<g transform="translate(-350 0)">{crest("arsenal", 130)}</g><g transform="translate(350 0)">{crest("manutd", 130)}</g></g>')
    c.item(sh, T("3 – 2", 0, 48, 140, MUSTARD), 960, 220, 1, tl + .35, "pop", sfx="crowd")
    for k, (x, y, s) in enumerate(((330, 1040, 1.05), (590, 1000, .95), (155, 990, .9))):
        a = player(c, sh, "arsenal", x, y, s, 1, "rest", "smile", 8 + k, k, t0, t1, 20 + k)
        a.pose(tl + .25 + k * .1, "celebrate").mouth(tl + .25, "grin").jump(tl + .5 + k * .15, 50).jump(tl + 1.3 + k * .15, 40)
    for k, (x, y, s) in enumerate(((1180, 1010, 1.1), (1440, 960, 1.0), (1700, 1020, 1.1))):
        u = player(c, sh, "united", x, y, s, -1, "rest", "flat", 4 + k, k + 1, t0, t1, 24 + k)
        u.feel(tl + .4, "sad").pose(tl + .5 + k * .2, ("facepalm", "hips", "relaxed")[k])

        u.look_at(tl + .6, 0, 1)
    rain(c, sh, t0, t1, 60, 7)


def eleven_points(c, sh, t0, t1):
    """The dressing room after: silence, the manager, two numbers on the board."""
    dressing_room(sh)
    sh.add(rect(680, 90, 560, 420, WHITE, 6, 8) + rect(700, 110, 520, 380, "#F4F6F2", 0, 4) + f'<g transform="translate(960 160)">{crest("manutd", 74)}</g>')
    tp, tg = W(c, "11 points", t0), W(c, "16 games.", t0)
    sh.surface = "#F4F6F2"
    c.handwrite(sh, tp - .1, "11 points", 960, 300, 110, BRICK, anchor="middle", box=(700, 200, 1220, 330))
    c.handwrite(sh, tg - .1, "16 games", 960, 440, 96, INK, anchor="middle", box=(700, 350, 1220, 480))
    for k, x in enumerate((230, 500, 1420, 1690)):
        u = player(c, sh, "united", x, 1060, 1.22, 1 if x < 960 else -1, "rest", "frown", (5, 11, 9, 3)[k], k, t0, t1, 30 + k, brows="worry")
        u.pose(t0 + .3 + k * .25, ("facepalm", "think", "hips", "facepalm")[k]).look_at(t0 + .3, 0, 1)
    m = char(c, sh, 960, 1050, 1.25, MANAGER, 0, "cross", "flat", t0, t1, 35)
    m.shake_head(tp + .6, 2)
    sh.add(rect(90, 940, 560, 44, DARKWOOD, 5, 6) + rect(1270, 940, 560, 44, DARKWOOD, 5, 6) + "".join(rect(x, 984, 20, 96, DARKWOOD, 4) for x in (120, 600, 1300, 1780)))


def table_tv(w=560, h=340):
    """The league table on a TV: only United's position is shown (the script gives no other club's)."""
    o = rect(-w / 2, -h / 2, w, 52, "#4B2A66", 0) + T("PREMIER LEAGUE", 0, -h / 2 + 37, 30, WHITE)
    for k in range(5):
        o += rect(-w / 2 + 16, -h / 2 + 62 + k * 42, w - 32, 36, "#DCE4E2", 0, 4) + rect(-w / 2 + 70, -h / 2 + 71 + k * 42, 150 + (k * 37) % 90, 18, "#A9B8B6", 0, 4) + rect(w / 2 - 66, -h / 2 + 71 + k * 42, 30, 18, "#A9B8B6", 0, 4)
    return o


def xmas_table(c, sh, t0, t1):
    """Christmas in Manchester: the family see the table on the television, and who is at the bottom of it."""
    living_room(sh)
    tb, tx = W(c, "rooted to the", t0), W(c, "at Christmas.", t0)
    sh.add(xmas_tree(150, 900, .95) if False else "")
    b, f = sofa(560, 1090, 760)
    sh.add(xmas_tree(1010, 900, .92) + b)
    kw = dict(t0=t0, t1=t1)
    g = char(c, sh, 330, 1090, 1.12, GRANDAD, 1, "rest", "flat", seed=41, **kw)
    d = char(c, sh, 560, 1090, 1.2, DAD, 1, "rest", "smile", seed=42, **kw)
    k_ = char(c, sh, 780, 1070, .9, KID, 1, "rest", "smile", seed=43, **kw)
    sh.add(f + tvset(1470, 470, 600, 360, table_tv(600, 360)))
    row = rect(-284, -26, 568, 58, RED, 4, 6) + f'<g transform="translate(-196 3)">{crest("manutd", 48)}</g>' + T("20", -252, 16, 34, WHITE) + T("MAN UNITED", 30, 16, 36, WHITE)
    i = c.item(sh, row, 1470, 612, 1, tb - .1, "fade")
    c.sfx_at(tb, "thud")
    for ch, m in ((g, "sad"), (d, "shocked"), (k_, "sad")):
        ch.look_at(t0 + .1, .9, -.2).feel(tb + .05, m)
    d.pose(tb + .2, "facepalm")
    g.shake_head(tb + .5, 3)
    label(c, sh, W(c, "bottom", t0), "BOTTOM", 1470, 180, "red", 62)
    k_.pose(tx, "hold")
    snow(c, sh, t0, t1, 12, 5, (140, 150, 400, 300), 3)


def ninety_years(c, sh, t0, t1):
    """First time in ninety years: grandad opens the old scrapbook; he was not born the last time."""
    living_room(sh)
    b, f = sofa(960, 1090, 860)
    sh.add(xmas_tree(1640, 900, 1.0) + b)
    tn = W(c, "90 years.", t0)
    g = char(c, sh, 760, 1090, 1.25, GRANDAD, 1, "hold", "o", t0, t1, 44, brows="up")
    d = char(c, sh, 1160, 1090, 1.25, DAD, -1, "rest", "o", t0, t1, 45)
    sh.add(f)
    bk = rect(-190, -120, 380, 240, "#8E4B36", 6, 8) + rect(-176, -108, 170, 216, CREAM, 3) + rect(6, -108, 170, 216, CREAM, 3) + rect(-156, -84, 130, 90, "#B9AD90", 3) + rect(26, -84, 130, 90, "#B9AD90", 3) + "".join(f'<line x1="{x}" y1="{y}" x2="{x + 120}" y2="{y}" stroke="{INK2}" stroke-width="4" opacity=".4"/>' for x in (-150, 30) for y in (36, 60, 84))
    c.item(sh, bk, 960, 880, 1, None)
    d.look_at(t0 + .1, -.7, .8)
    g.look_at(t0 + .1, .5, .9)
    label(c, sh, tn - .5, "FIRST TIME IN 90 YEARS", 1010, 250, "card", 62, sfx="ding")
    g.look_at(tn, 0, 0).shake_head(tn, 2)
    d.feel(tn, "shocked")


def record_revenue(c, sh, t0, t1):
    """Three months earlier: results day. The covers come off the highest revenue in the club's history."""
    press_room(sh)
    tm, th = W(c, "three months earlier,", t0), W(c, "the highest revenue", t0)
    c.item(sh, calendar("3 MONTHS", "EARLIER", .9, INK2), 170, 240, 1, tm - .1, "pop")
    ch = char(c, sh, 560, 1010, 1.3, CHIEF, 1, "rest", "smile", t0, t1, 46)
    cf = char(c, sh, 1560, 1010, 1.25, CFO, -1, "rest", "smile", t0, t1, 47)
    brd = rect(-250, -330, 500, 520, WHITE, 6, 8) + T("REVENUE", 0, -268, 48) + f'<line x1="-200" y1="120" x2="210" y2="120" {p.S} stroke-width="5"/>'
    sh.add(f'<g transform="translate(1060 720)">{brd}<path d="M-180 190 L-230 300 M180 190 L230 300" {p.S} stroke-width="10"/></g>')
    for k, h in enumerate((90, 130, 160, 220, 300)):
        i = c.uid("rb")
        sh.add(f'<g transform="translate({880 + k * 82} 838)"><g id="{i}" transform="scale(1 0.001)">{rect(-28, -h, 56, h, MUSTARD if k == 4 else SKY, 4, 3)}</g></g>')
        c.tw(f'tl.set("#{i}",{{attr:{{transform:"scale(1 0.001)"}}}},{sh.t0:.3f});tl.fromTo("#{i}",{{attr:{{transform:"scale(1 0.001)"}}}},{{attr:{{transform:"scale(1 1)"}},duration:.4,ease:"power2.out",immediateRender:false}},{th - .6 + k * .16:.3f});')
        c.mark(th - .6 + k * .16)
    ch.pose(th - .8, "point").mouth(th, "grin")
    label(c, sh, th + .4, "RECORD REVENUE", 1060, 200, "pill", 60, sfx="cash")
    cf.pose(th + .4, "celebrate").mouth(th + .4, "grin")
    sh.add("".join(person_bg(x, 1130, 1.1, cc, None, h) for x, cc, h in ((150, INK2, "#22282C"), (330, SKY, "#8A6A3A"), (1330, "#4A5A6A", "#5A4632"), (1780, BRICK, "#22282C"))))


def torn_cheque(c, sh, t0, t1):
    """Night in the finance office: half the Adidas payment lies torn on the desk."""
    office(sh, night=True)
    ta = W(c, "losing half", t0)
    f = char(c, sh, 1010, 1060, 1.35, CFO, -1, "rest", "frown", t0, t1, 48, brows="worry")
    sh.add(desk(960, 800, 1040))
    sh.add(f'<path d="M470 800 L470 700 L520 640" fill="none" {p.S} stroke-width="9"/><path d="M490 610 L570 650 L540 700 L460 660 Z" fill="{MUSTARD}" {p.S} stroke-width="5"/><path d="M500 690 L640 800 L420 800 Z" fill="#F6E7B0" opacity=".35"/>')
    h1 = rect(-130, -66, 130, 132, "#EEF3E4", 5, 4) + f'<g transform="translate(-65 6)">{crest("adidas", 56)}</g>'
    h2 = rect(0, -66, 130, 132, "#EEF3E4", 5, 4) + T("50%", 65, 20, 46, BRICK)
    c.item(sh, h1, 800, 742, 1, None)
    i = c.item(sh, h2, 806, 742, 1, None)
    c.tween(i, ta - .1, .6, "translate(0 0) rotate(0)", "translate(420 6) rotate(7)", "power2.out")
    f.pose(ta - .1, "facepalm").look_at(ta, -.6, .9)
    c.item(sh, chip("LOST", BRICK, 34), 1290, 640, 1, ta + .4, "pop")


def second_envelope(c, sh, t0, t1):
    """Behind the Adidas file: another agreement. She pulls it out, reads the name on it, and freezes."""
    office(sh, night=True, win=False, cabinets=False, planner=False)
    ta, tb, tr = W(c, "another agreement", t0), W(c, "buried inside", t0), W(c, "make relegation", t0)
    for k in range(4):
        x = 1090 + k * 200
        sh.add(rect(x, 260, 190, 550, "#7D8A90", 6, 4) + "".join(rect(x + 14, 276 + q * 132, 162, 118, "#93A0A5", 5, 4) + rect(x + 60, 322 + q * 132, 70, 16, BLACK, 0, 4) for q in range(4)))
    sh.add(sign("UNITED’S ACCOUNTS", 640, 78, RED, WHITE, 42).join(('<g transform="translate(1480 200)">', '</g>')))
    dr = rect(1104, 408, 162, 118, "#5E6C72", 5) + rect(1060, 440, 250, 110, "#A9B4B8", 6, 4) + rect(1150, 480, 70, 16, BLACK, 0, 4)
    f = char(c, sh, 760, 1030, 1.45, CFO, 1, "rest", "flat", t0, t1, 49)
    c.item(sh, dr, 0, 0, 1, t0 + .3, "fade")
    f.pose(t0 + .2, "point")
    env = rect(-150, -100, 300, 200, "#E9D7A6", 6, 6) + f'<path d="M-150 -100 L0 20 L150 -100" fill="none" {p.S} stroke-width="5"/>' + T("LENDERS", 0, 74, 46, BRICK)
    i = c.item(sh, env, 1180, 470, 1, ta - .1, "up")
    slide(c, i, tb, .8, 0, 0, -80, 20)
    f.feel(tb, "shocked").look_at(ta, .8, -.2)
    f.pose(tr - .1, "celebrate", .3, armL=(48, -98), armR=(88, 4))
    lamp_ = c.uid("al")
    label(c, sh, tr, "THE SECOND AGREEMENT", 520, 210, "red", 46, sfx="ding")
    f.brow(tr, "worry").mouth(tr, "frown")


def go_down(c, sh, t0, t1):
    """The lift again: going down is one press of a button."""
    league_building(sh)
    td = W(c, "to go down.", t0)
    cab = c.uid("cab")
    sh.add(f'<g transform="translate(960 470)"><g id="{cab}" data-bleed="1" transform="translate(0 0)">{lift_cabin(f"<g transform=\"translate(0 -318)\">{crest("manutd", 50)}</g>")}</g></g>')
    u = char(c, sh, 960, 456, .66, CHIEF, 0, "rest", "flat", t0, t1, 50, held={"R": case()})
    for k, (x, lk) in enumerate(((300, RIVAL), (620, RIVAL3), (1330, RIVAL2), (1600, TVEXEC))):
        r_ = char(c, sh, x, 438, .52, lk, 1 if x < 960 else -1, "rest", "flat", t0, t1, 52 + k)
        r_.look_at(t0 + .3, 1 if x < 960 else -1, .4)
    c.tween(cab, td - .5, 1.1, "translate(0 0)", "translate(0 530)", "power1.inOut")
    u.move(td - .5, 1.1, y=986, ease="power1.inOut")
    u.feel(td - .4, "worried")
    label(c, sh, W(c, "simply whether", t0), "AFFORD TO GO DOWN?", 1455, 760, "card", 38)


def stay_down(c, sh, t0, t1):
    """The lift leaves without him: the arrow up is dark, and he is still in the basement with his case."""
    league_building(sh)
    ts = W(c, "stay down.", t0)
    cab = c.uid("cab")
    sh.add(f'<g transform="translate(960 470)"><g id="{cab}" data-bleed="1" transform="translate(0 530)">{lift_cabin(f"<g transform=\"translate(0 -318)\">{crest("manutd", 50)}</g>")}</g></g>')
    c.tween(cab, t0 + .5, 1.0, "translate(0 530)", "translate(0 0)", "power1.inOut")
    u = char(c, sh, 1270, 976, .82, CHIEF, -1, "rest", "worry" if False else "frown", t0, t1, 57, held={"L": case()}, brows="worry")
    u.look_at(t0 + .6, -.7, -.9)
    sh.add(rect(1118, 760, 60, 110, INK2, 4, 8))
    c.item(sh, f'<path d="M0 -22 L18 8 L-18 8 Z" fill="{BRICK}" {p.S} stroke-width="3"/>', 1148, 794, 1, t0 + .7, "pop")
    sh.add(f'<path d="M1148 850 L1166 822 L1130 822 Z" fill="#7D7866" {p.S} stroke-width="3"/>')
    label(c, sh, ts - .15, "STAY DOWN?", 1590, 700, "red", 54)
    c.sfx_at(ts, "thud")
    u.feel(ts, "shocked")
    for k, (x, lk) in enumerate(((300, RIVAL), (620, RIVAL3))):
        char(c, sh, x, 438, .52, lk, 1, "rest", "flat", t0, t1, 58 + k).look_at(t0 + .2, .8, .9)
