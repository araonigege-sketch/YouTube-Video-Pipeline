"""Part 8: the escape hatch that opens twice; no way back up; the crossroads; Leeds at Wembley."""
from common import *  # noqa: F401,F403
from places import *  # noqa: F401,F403

TICKET = lambda n="": (f'<path d="M-170 -80 L170 -80 L170 -26 Q140 0 170 26 L170 80 L-170 80 L-170 26 Q-140 0 -170 -26 Z" fill="{MUSTARD}" {p.S}/>'
                       + T("EXEMPTION", 0, 4, 46, INK) + (T(n, 0, 50, 30, INK) if n else ""))


def escape_door(c, sh, t0, t1):
    """At the end of the lenders' corridor there is an emergency exit, and it takes a ticket."""
    corridor(sh, "#CBD3CF", "#6B5A48")
    te, tx, tf = W(c, "escape route.", t0), W(c, "claim an exemption", t0), W(c, "fail to qualify", t0)
    sh.add(door(1240, 830, 300, 520, "#4E8A5A", "", INK))
    c.item(sh, sign("ESCAPE ROUTE", 380, 78, MONEY, WHITE, 46), 1240, 220, 1, te - .2, "pop", sfx="ding")
    f = char(c, sh, -160, 1050, 1.3, CFO, 1, "rest", "flat", t0, t1, 1)
    f.walk(t0 + .05, t0 + 2.2, 800)
    f.pose(te + .3, "point").feel(te + .3, "happy")
    b = char(c, sh, 1650, 1050, 1.3, BANKER, -1, "rest", "flat", t0, t1, 2)
    c.item(sh, TICKET(), 480, 430, 1, tx - .1, "pop")
    b.pose(tx, "pointL")
    c.item(sh, chip("only if: no Champions League", BRICK, 36), 480, 285, 1, tf - .1, "pop")


def only_twice(c, sh, t0, t1):
    """Two tickets for the whole life of the bonds, and no two seasons side by side."""
    office(sh, planner=False, cabinets=False, win=False)
    tc, t2, tn = W(c, "only use it twice", t0), W(c, "life of those", t0), W(c, "never in consecutive", t0)
    f = char(c, sh, 270, 1050, 1.2, CFO, 1, "rest", "smile", t0, t1, 3)
    b = char(c, sh, 1690, 1050, 1.2, BANKER, -1, "rest", "flat", t0, t1, 4)
    for k in range(2):
        c.item(sh, f'<g transform="scale(.9)">{TICKET(f"{k + 1} OF 2")}</g>', 780 + k * 380, 210, 1, tc - .1 + k * .3, "pop")
    sh.add(rect(500, 860, 940, 34, DARKWOOD, 6, 6) + rect(560, 894, 24, 186, DARKWOOD, 4) + rect(1356, 894, 24, 186, DARKWOOD, 4))
    for k in range(5):
        c.item(sh, rect(-80, -190, 160, 190, WHITE, 5, 6) + rect(-80, -190, 160, 50, INK2, 5, 6) + T("SEASON", 0, -154, 30, WHITE) + T(str(k + 1), 0, -44, 84, INK), 610 + k * 180, 860, 1, t0 + .7 + k * .12, "pop")
    c.item(sh, f'<g transform="scale(.42)">{TICKET()}</g>', 790, 640, 1, tn - .6, "pop")
    x = c.item(sh, f'<g transform="scale(.42)">{TICKET()}</g>', 970, 640, 1, tn + .2, "pop")
    c.item(sh, p.reject_chip(36), 1064, 590, 1, tn + .7, "pop", sfx="ding")
    f.look_at(tn, .8, -.1).feel(tn + .7, "worried").pose(tn + .8, "shrug")
    b.pose(tc, "hips").shake_head(tn + .6)


def second_year(c, sh, t0, t1):
    """The first-season gate lets them through; the second-season gate stays shut."""
    corridor(sh, "#D9CFB4", "#4F6B73")
    t1_, tr, tf = W(c, "first season", t0), W(c, "simply rely", t0), W(c, "the following year.", t0)
    sh.add(door(700, 830, 290, 500, "#4E8A5A", "", INK, 1) + door(1500, 830, 290, 500, BRICK, "", INK))
    c.item(sh, sign("FIRST SEASON", 340, 70, MONEY, WHITE, 42), 700, 240, 1, t1_ - .1, "pop")
    c.item(sh, sign("SECOND SEASON", 370, 70, BRICK, WHITE, 42), 1500, 240, 1, tr - .1, "pop")
    f = char(c, sh, 250, 1050, 1.2, CHIEF, 1, "rest", "smile", t0, t1, 5)
    f.walk(t1_, t1_ + 1.2, 700)
    c.item(sh, p.tick_chip(44), 880, 330, 1, t1_ + .9, "pop")
    f.walk(tr - .1, tr + 1.2, 1180)
    f.pose(tf - .2, "fistup").feel(tf, "shocked")
    c.item(sh, rect(-50, -18, 100, 84, BRASS, 6, 10) + f'<path d="M-30 -18 L-30 -52 Q0 -90 30 -52 L30 -18" fill="none" {p.S} stroke-width="13"/><circle cy="20" r="10" fill="{INK}"/>', 1500, 600, 1, tf - .3, "pop", sfx="thud")


def straight_back(c, sh, t0, t1):
    """The basement again: the lift call button glows and nothing comes."""
    league_building(sh)
    tq, tw = W(c, "important question", t0), W(c, "come straight back", t0)
    sh.add(f'<svg x="820" y="84" width="280" height="914" viewBox="820 84 280 914"><g transform="translate(960 470)">' + lift_cabin(f'<g transform="translate(0 -318)">{logo("premierleague", 0, 0, 40)}</g>') + "</g></svg>")
    c.item(sh, rect(-36, -60, 72, 120, "#9AA3A8", 5, 10) + f'<path d="M0 -40 L22 -8 L-22 -8 Z" fill="{RED}" {p.S} stroke-width="4"/><path d="M0 40 L22 8 L-22 8 Z" fill="{GREY}" {p.S} stroke-width="4"/>', 1160, 800, 1, None)
    u = char(c, sh, 1330, 976, .84, CHIEF, -1, "rest", "flat", t0, t1, 6)
    k_ = player(c, sh, "united", 1560, 976, .8, -1, "rest", "flat", 7, 1, t0, t1, 7)
    for k, lk in enumerate((RIVAL, RIVAL3)):
        char(c, sh, 250 + k * 380, 440, .6, lk, 1 if k == 0 else -1, "rest", "smile", t0, t1, 8 + k)
    u.pose(tq - .4, "pointL").look_at(tq, -.7, -.9)
    u.pose(tw + .4, "shrug").feel(tw + .4, "worried"); k_.look_at(tq, -.7, -.9).feel(tw, "sad")
    label(c, sh, tq, "THE BIG QUESTION", 1455, 515, "pill", 46, sfx="ding")
    label(c, sh, tw, "STILL DOWN?", 465, 830, "red", 60)


def crossroads(c, sh, t0, t1):
    """A road that splits: keep the squad and gamble, or sell and rebuild. Fog on both."""
    sh.surface = "sky"
    sh.add(rect(0, 0, 1920, 1080, "#C6D3D4", 0) + f'<path d="M0 600 Q480 520 960 590 T1920 560 L1920 1080 L0 1080 Z" fill="#93B08C" {p.S} stroke-width="5"/>'
           + f'<path d="M790 1080 L910 780 L180 590 L290 560 L960 720 L1630 560 L1740 590 L1010 780 L1130 1080 Z" fill="#B9A98A" {p.S} stroke-width="5"/>')
    tk, tg, ts, tr, tn = W(c, "Keep their expensive", t0), W(c, "gamble on", t0), W(c, "or sell players", t0), W(c, "more sustainable", t0), W(c, "Neither guarantees", t0)
    sh.add(rect(950, 330, 22, 420, DARKWOOD, 5))
    c.item(sh, f'<path d="M0 -46 L-400 -46 L-460 0 L-400 46 L0 46 Z" fill="{RED}" {p.S}/>' + T("KEEP & GAMBLE", -210, 17, 46, WHITE), 950, 390, 1, tk - .1, "pop")
    c.item(sh, f'<path d="M0 -46 L400 -46 L460 0 L400 46 L0 46 Z" fill="{INK2}" {p.S}/>' + T("SELL & REBUILD", 210, 17, 46, WHITE), 972, 390, 1, ts - .1, "pop")
    c.item(sh, f'<g transform="rotate(-12)">{rect(-52, -52, 104, 104, WHITE, 6, 16)}' + "".join(f'<circle cx="{x}" cy="{y}" r="11" fill="{INK}"/>' for x, y in ((-26, -26), (26, 26), (0, 0), (-26, 26), (26, -26))) + '</g>', 330, 530, 1.15, tg - .1, "pop")
    c.item(sh, "".join(rect(-90 + (q % 2) * 30 + k * 62, -20 - q * 34, 58, 30, BRICKRED, 4) for q in range(4) for k in range(3 - (q == 3))), 1590, 560, 1, tr - .1, "pop")
    u = char(c, sh, 960, 1060, 1.1, CHIEF, 0, "rest", "flat", t0, t1, 10)
    u.look_at(tk, -.9, -.4).pose(tk, "pointL").look_at(ts, .9, -.4).pose(ts, "point").pose(tn, "shrug").feel(tn, "worried")
    label(c, sh, tn - .1, "NEITHER IS GUARANTEED", 960, 200, "card", 56)


def desperate(c, sh, t0, t1):
    """The market again. Everyone has read the sign over United's stall, and the offers come in low."""
    market(sh)
    tk, td, tn = W(c, "needed cash,", t0), W(c, "you’re desperate,", t0), W(c, "more negotiating power.", t0)
    te = W(c, "Every club in", t0)
    sh.add(rect(150, 400, 16, 460, DARKWOOD, 4) + rect(674, 400, 16, 460, DARKWOOD, 4) + awning(420, 350, 580, 80, RED) + f'<g transform="translate(420 300)">{sign("UNITED", 280, 68, RED, WHITE, 44)}</g>')
    f = char(c, sh, 330, 1050, 1.02, CFO, 1, "rest", "smile", t0, t1, 11)
    u = player(c, sh, "united", 590, 1050, 1.02, 1, "rest", "flat", 8, 1, t0, t1, 12)
    c.item(sh, f'<path d="M-74 -32 L44 -32 L80 0 L44 32 L-74 32 Z" fill="{MUSTARD}" {p.S}/><circle cx="54" cy="0" r="7" fill="{WHITE}" {p.S} stroke-width="3"/>' + T("SALE", -14, 12, 34, INK), 590, 875, 1, t0 + .9, "pop")
    c.item(sh, sign("NEEDS CASH", 300, 66, WHITE, BRICK, 44), 420, 488, 1, tk - .2, "pop", sfx="ding")
    for k, (x, lk, o) in enumerate(((1060, RIVAL, "LOW"), (1350, RIVAL2, "LOWER"), (1650, RIVAL3, "LOWEST"))):
        r = char(c, sh, x + 1020, 1050, 1.02, lk, -1, "rest", "smile", t0, t1, 13 + k)
        r.walk(te + .15 + k * .15, te + 1.5 + k * .15, x)
        r.look_at(tk + .1 + k * .1, -.9, -.4).pose(td + k * .2, "hips").feel(td + k * .2, "smug")
        c.item(sh, rect(-105, -56, 210, 112, WHITE, 5, 8) + T("OFFER", 0, -10, 34, INK) + T(o, 0, 34, 38, BRICK), x, 440, 1, td + .2 + k * .35, "pop")
    f.feel(td + .4, "worried").pose(tn, "facepalm")
    u.look_at(td + .3, .9, -.4)


def wages_heavy(c, sh, t0, t1):
    """A smaller club tries to lift the star's wages out of the boot of the car. It does not move."""
    ot_exterior(sh)
    th, tw = W(c, "hard to sell", t0), W(c, "afford their wages.", t0)
    u = player(c, sh, "united", 420, 1050, 1.25, 1, "hips", "smile", 10, 1, t0, t1, 16)
    c.item(sh, sack("WAGES", 1.75), 930, 1045, 1, t0 + .4, "drop", sfx="thud")
    r = char(c, sh, 1350, 1050, 1.25, RIVAL2, -1, "rest", "smile", t0, t1, 17)
    r.walk(t0 + 1.0, t0 + 2.0, 1200)
    r.pose(th - .1, "pointL").feel(th + .2, "worried")
    r.shake_head(th + .3)
    r.pose(tw, "shrug").feel(tw, "sad"); u.look_at(th, .9, .3).feel(tw + .2, "calm")
    c.item(sh, rect(-120, -80, 240, 160, WHITE, 5, 8) + T("OUR BUDGET", 0, -34, 32, INK) + f'<g transform="translate(0 56)">{notes_stack(1, 96)}</g>', 1500, 700, 1, tw - .2, "pop")
    r2 = char(c, sh, 1770, 1050, 1.15, RIVAL, -1, "rest", "flat", t0, t1, 18)
    r2.shake_head(tw + .2)


def leeds90(c, sh, t0, t1):
    """Leeds, 2023–24: down from the Premier League, ninety points on the board, and the door above still shut."""
    pitch(sh, False, "CHAMPIONSHIP", INK2, .92, (WHITE, "#F2C230", WHITE, "#3E63B0"), True, False, 21)
    tl, t9, tn = W(c, "Leeds United came", t0), W(c, "90 points", t0), W(c, "still didn’t go", t0)
    c.item(sh, crest("efl", 110, True), 1720, 240, 1, t0 + .3, "pop")
    c.item(sh, calendar("SEASON", "2023–24", .95, INK2), 230, 250, 1, W(c, "In the twenty", t0) + .2, "pop")
    bd = rect(-430, -130, 860, 260, BLACK, 8, 12) + f'<g transform="translate(-310 0)">{logo("leeds", 0, 0, 170)}</g>'
    c.item(sh, bd, 960, 260, 1, tl - .1, "pop")
    c.item(sh, T("LEEDS UNITED", 0, 0, 62, WHITE), 1070, 210, 1, tl + .2, "fade")
    c.item(sh, T("90 POINTS", 0, 0, 104, MUSTARD), 1070, 335, 1, t9 - .1, "pop", sfx="ding")
    for k, x in enumerate((420, 780, 1180, 1530)):
        u = player(c, sh, "leeds", x, 1020 + (k % 2) * 20, 1.15, 1 if x < 960 else -1, "rest", "smile", (4, 10, 7, 9)[k], k, t0, t1, 19 + k)
        u.pose(t9 + k * .1, "celebrate").mouth(t9 + k * .1, "grin")
        u.pose(tn + k * .08, ("hips", "facepalm", "shrug", "facepalm")[k]).feel(tn + k * .08, "sad")
    label(c, sh, tn, "STILL NOT PROMOTED", 960, 470, "red", 52)


def wembley_loss(c, sh, t0, t1):
    """The play-off final at Wembley: Southampton go up, Leeds sit on the grass."""
    wembley(sh)
    tp, ts = W(c, "play-off final", t0), W(c, "to Southampton.", t0)
    c.item(sh, sign("PLAY-OFF FINAL", 440, 76, INK, WHITE, 48), 960, 690, 1, tp - .1, "pop")
    c.item(sh, crest("leeds", 130, True), 330, 470, 1, t0 + .2, "pop")
    c.item(sh, crest("southampton", 130, True), 1590, 470, 1, ts - .1, "pop")
    for k, x in enumerate((200, 410, 620)):
        u = player(c, sh, "leeds", x, 1045, 1.02, 1, "rest", "flat", (4, 10, 7)[k], k, t0, t1, 24 + k)
        u.feel(tp + k * .1, "sad").pose(tp + .2 + k * .12, ("facepalm", "hips", "facepalm")[k])
    for k, x in enumerate((1300, 1510, 1720)):
        u = player(c, sh, "southampton", x, 1045, 1.02, -1, "rest", "smile", (8, 9, 2)[k], k + 1, t0, t1, 28 + k)
        u.pose(ts + k * .08, "celebrate").mouth(ts + k * .08, "grin").jump(ts + .3 + k * .1, 34)


def no_refund(c, sh, t0, t1):
    """A shop counter at Wembley: the chief executive pushes a long receipt across. NO REFUNDS."""
    base(sh, "#D8CDB2", "#8A6A4E", 820)
    tb, tn, tf = W(c, "buy your way", t0), W(c, "there’s no refund", t0), W(c, "finish third", t0)
    tu = W(c, "uncomfortable thing", t0)
    sh.add("".join(rect(1120 + k * 210, 330, 180, 26, DARKWOOD, 5) + rect(1140 + k * 210, 210, 60, 120, [RED, INK2, MUSTARD][k], 5, 6) + rect(1212 + k * 210, 240, 60, 90, [WHITE, MONEY, SKY][k], 5, 6) for k in range(3)))
    sh.add(f'<g transform="translate(1410 130)">{sign("PROMOTION SHOP", 560, 86, "#4B2A66", WHITE, 52)}</g>')
    k_ = char(c, sh, 1480, 1040, 1.3, dict(CLERK, hair="bun", hair_color="#22282C", skin="#B98A62"), -1, "rest", "smile", t0, t1, 32)
    sh.add(desk(1400, 800, 820))
    u = char(c, sh, 560, 1050, 1.35, CHIEF, 1, "rest", "smile", t0, t1, 33)
    c.item(sh, notes_stack(5, 140), 1160, 800, 1, tb - .1, "pop")
    c.item(sh, rect(-80, -40, 160, 330, WHITE, 5, 4) + T("RECEIPT", 0, 0, 32, INK) + "".join(rect(-56, 30 + q * 34, 112 - (q % 3) * 24, 10, "#C2CACA", 0, 4) for q in range(6)), 900, 640, 1, tb + .5, "pop")
    u.pose(tu, "present").pose(tn, "facepalm").feel(tn, "shocked")
    c.item(sh, sign("NO REFUNDS", 400, 92, BRICK, WHITE, 60), 1000, 490, 1, tn - .1, "pop", sfx="thud")
    k_.shake_head(tn + .1).pose(tn, "shrug")
    c.item(sh, chip("finished 3rd, lost at Wembley", INK, 36), 520, 290, 1, tf, "pop")
