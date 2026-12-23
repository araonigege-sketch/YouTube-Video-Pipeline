"""Part 3: television money and the parachute, The Esk's stress test, matchday money at Old Trafford."""
from common import *  # noqa: F401,F403
from places import *  # noqa: F401,F403


def tv_tiny(c, sh, t0, t1):
    """Two shop-window televisions: a wall-sized Premier League set and a tiny Championship one."""
    base(sh, "#D9C9A8", "#A98F66", 820)
    tt = W(c, "Championship TV money", t0)
    ty = W(c, "is tiny.", t0)
    sh.add(rect(150, 640, 900, 180, DARKWOOD, 6, 8) + rect(190, 180, 820, 460, BLACK, 8, 14) + rect(212, 202, 776, 416, "#6FA36A", 0, 4)
           + f'<line x1="600" y1="202" x2="600" y2="618" stroke="{WHITE}" stroke-width="7"/><circle cx="600" cy="410" r="90" fill="none" stroke="{WHITE}" stroke-width="7"/>' + rect(230, 218, 170, 74, WHITE, 0, 6) + f'<g transform="translate(315 255)">{logo("premierleague", 0, 0, 58)}</g>')
    for k in range(4):
        c.item(sh, notes_stack(7, 170), 290 + k * 210, 820, 1, t0 + .15 + k * .12, "pop")
    sh.add(rect(1350, 700, 260, 120, DARKWOOD, 5, 6))
    c.item(sh, rect(-90, -120, 180, 116, BLACK, 5, 8) + rect(-80, -110, 160, 96, "#7F9A6C", 0, 4) + f'<line x1="0" y1="-110" x2="0" y2="-14" stroke="{WHITE}" stroke-width="3"/><circle cx="0" cy="-62" r="20" fill="none" stroke="{WHITE}" stroke-width="3"/>', 1480, 700, 1, tt - .2, "pop")
    c.item(sh, sign("CHAMPIONSHIP", 270, 56, INK2, WHITE, 32), 1480, 530, 1, tt, "pop")
    c.item(sh, notes_stack(1, 120), 1480, 812, 1, ty - .1, "pop")
    h = char(c, sh, 1210, 1050, 1.25, HOST, -1, "present", "smile", t0, t1, 1)
    h.pose(tt - .1, "rest").look_at(t0 + .1, -.7, -.5).look_at(tt, .8, .2).feel(ty, "shocked")


def parachute(c, sh, t0, t1):
    """A club director drops out of the sky; the parachute opens over them."""
    sh.surface = "sky"
    sh.add(rect(0, 0, 1920, 1080, "#BFD9E2", 0) + "".join(f'<path transform="translate({x} {y}) scale({s})" d="M-120 30 q-40 -60 30 -66 q20 -60 90 -30 q60 -30 80 24 q60 6 36 72 Z" fill="{WHITE}" opacity=".85"/>' for x, y, s in ((260, 300, 1.2), (1650, 240, 1.4), (1500, 820, 1.1), (330, 860, 1.5))))
    tp = W(c, "parachute payments.", t0)
    g = c.uid("pc")
    sh.add(f'<g id="{g}" transform="translate(0 -90)">')
    can = ('<path d="M-430 60 Q-400 -300 0 -310 Q400 -300 430 60 Q358 0 287 56 Q215 0 143 56 Q72 0 0 56 Q-72 0 -143 56 Q-215 0 -287 56 Q-358 0 -430 60 Z" fill="%s" %s/>' % ("#6A3F8F", p.S)
           + f'<path d="M-143 56 Q-130 -250 0 -310 Q130 -250 143 56 Q72 0 0 56 Q-72 0 -143 56 Z" fill="{WHITE}" {p.S}/>' + T("TV", 0, -90, 88, "#6A3F8F")
           + "".join(f'<line x1="{x}" y1="56" x2="{x * .09:.0f}" y2="330" {p.S} stroke-width="4"/>' for x in (-430, -287, -143, 143, 287, 430)))
    c.item(sh, can, 960, 380, 1, tp - .5, "grow", d=.6)
    d = char(c, sh, 960, 1030, .95, dict(RIVAL2), 0, "shrug", "o", t0, t1, 2)
    sh.add("</g>")
    c.tw(f'tl.fromTo("#{g}",{{attr:{{transform:"translate(0 -90)"}}}},{{attr:{{transform:"translate(0 0)"}},duration:{t1 - t0:.2f},ease:"none",immediateRender:false}},{t0:.3f});')
    d.feel(t0 + .1, "shocked")
    d.pose(tp, "celebrate").feel(tp + .4, "pleased")
    label(c, sh, tp + .1, "PARACHUTE PAYMENTS", 330, 560, "tag", 44, sfx="whoosh")


def decisions(c, sh, t0, t1):
    """Yesterday's Premier League signings keep sending bills, faster than the desk can clear them."""
    office(sh, planner=False, cabinets=False)
    td, tu = W(c, "still paying", t0), W(c, "undo those", t0)
    sh.add(rect(470, 90, 620, 330, CREAM, 6, 8) + T("SIGNED IN THE PREMIER LEAGUE", 780, 146, 32, INK))
    for k in range(3):
        c.item(sh, sheet(130, 170, "DEAL", 4, WHITE, RED), 600 + k * 180, 300, 1, t0 + .4 + k * .5, "pop")
    b = char(c, sh, 960, 1050, 1.3, dict(RIVAL2), 0, "rest", "flat", t0, t1, 3)
    sh.add(desk(960, 830, 1100))
    for k, (x, r) in enumerate(((560, -6), (720, 4), (1220, -4), (1370, 6))):
        c.item(sh, rect(-85, -62, 170, 124, WHITE, 5, 6) + T("BILL", 0, 0, 40, BRICK) + rect(-55, 18, 110, 10, "#B9C4C4", 0, 4), x, 766, 1, td + k * .4, "drop", rot=r)
    b.look_at(t0 + .3, -.3, -.8).look_at(td + .2, .7, .5).feel(td + .3, "worried")
    b.pose(tu - .1, "facepalm").shake_head(tu + .5)


def news_card(headline, src, w=760, h=470):
    return (f'<rect x="{-w / 2 + 10}" y="{-h / 2 + 12}" width="{w}" height="{h}" rx="8" fill="{INK}" opacity=".18"/>' + rect(-w / 2, -h / 2, w, h, WHITE, 6, 8) + rect(-w / 2, -h / 2, w, 84, INK, 6, 8) + T(src, 0, -h / 2 + 58, 46, WHITE)
            + "".join(T(l, 0, -h / 2 + 156 + k * 58, 46, INK) for k, l in enumerate(headline)) + "".join(rect(-w / 2 + 50, -h / 2 + 156 + len(headline) * 58 + k * 34 - 20, w - 100 - (k % 3) * 60, 12, "#C9CFCF", 0, 5) for k in range(4)))


def stress_test(c, sh, t0, t1):
    """The Esk's paper lands, then the laboratory: the analyst straps a United model to the rig and turns the wheel."""
    workshop(sh)
    te, tq, tm = W(c, "published by", t0), W(c, "Paul Quinn", t0), W(c, "models United’s", t0)
    a = char(c, sh, 1420, 1050, 1.3, dict(hair="side", hair_color="#8A7A66", glasses=True, **C.casual("#F3F0E4", "#4A5A6A", collar=INK2)), -1, "rest", "flat", t0, t1, 4)
    i = c.item(sh, news_card(["RELEGATION", "STRESS TEST"], "THE ESK"), 560, 420, 1, te - .5, "drop", rot=-3)
    c.item(sh, chip("1 NOVEMBER 2026", BRICK, 34), 560, 690, 1, W(c, "1 November", t0), "pop")
    a.pose(t0 + .2, "think").look_at(te, -.8, -.4)
    c.item(sh, sign("BY PAUL QUINN", 330, 60, RED, WHITE, 36), 560, 590, 1, tq - .1, "pop")
    a.pose(tq, "wave").pose(tq + 1, "pointL").mouth(tq, "smile")


def dial_fall(c, sh, t0, t1):
    """The tank of broadcasting money drains from the £200m line to the £57m line; the little parachute holds the rest up."""
    workshop(sh)
    tf, ta, tb, tp = W(c, "broadcasting income", t0), W(c, "more than £200", t0), W(c, "around £57", t0), W(c, "parachute included.", t0)
    X0, B, WID = 760, 960, 440
    level(c, sh, X0, B - 6, WID - 14, 600, 171, tb - .9, 1.3, "#8A62AE")
    sh.add(glass_jar(X0, B, WID, 700) + rect(X0 - 260, B, 520, 30, DARKWOOD, 5, 6) + f'<g transform="translate({X0} 1036)">{sign("BROADCASTING INCOME", 470, 60, "#6A3F8F", WHITE, 36)}</g>')
    for v, y, t, tx in ((200, B - 606, ta, "MORE THAN £200M"), (57, B - 177, tb, "AROUND £57M")):
        c.item(sh, f'<line x1="{-WID / 2}" y1="0" x2="{WID / 2 + 40}" y2="0" stroke="{BRICK if v == 57 else INK}" stroke-width="7" stroke-dasharray="18 12"/>', X0, y, 1, t - .1, "fade")
        label(c, sh, t, tx, 1230, y, "red" if v == 57 else "card", 48, sfx="ding" if v == 57 else None)
    a = char(c, sh, 1640, 1050, 1.25, dict(hair="side", hair_color="#8A7A66", glasses=True, **C.casual("#F3F0E4", "#4A5A6A", collar=INK2)), -1, "rest", "flat", t0, t1, 5)
    a.look_at(ta, -.8, -.6).pose(tb - .9, "pointL").look_at(tb, -.8, .3).feel(tb + .2, "worried")
    k = c.item(sh, f'<path d="M-110 20 Q-100 -76 0 -78 Q100 -76 110 20 Q55 0 0 18 Q-55 0 -110 20 Z" fill="{WHITE}" {p.S}/><line x1="-108" y1="20" x2="0" y2="116" {p.S} stroke-width="4"/><line x1="108" y1="20" x2="0" y2="116" {p.S} stroke-width="4"/>', X0, B - 300, 1, tp - .1, "pop")
    h = char(c, sh, 280, 1050, 1.2, CFO, 1, "rest", "flat", t0, t1, 6)
    h.look_at(ta, .8, -.6).feel(tb, "shocked").pose(tb + .2, "facepalm").look_at(tb + .2, .8, .3)


def slow_fall(c, sh, t0, t1):
    """The parachute slows the fall, and the feet still reach the mud of a Championship pitch."""
    pitch(sh, False, "CHAMPIONSHIP", INK2, .5, (SKY, WHITE, MUSTARD, GREY), False, True, 9)
    ts, tk = W(c, "slow your fall.", t0), W(c, "keep you in the air.", t0)
    g = c.uid("pf")
    sh.add(f'<g id="{g}" transform="translate(0 -420)" data-bleed="1">')
    sh.add('<g transform="translate(960 430) scale(.9)">' + '<path d="M-430 60 Q-400 -300 0 -310 Q400 -300 430 60 Q358 0 287 56 Q215 0 143 56 Q72 0 0 56 Q-72 0 -143 56 Q-215 0 -287 56 Q-358 0 -430 60 Z" fill="%s" %s/>' % ("#6A3F8F", p.S)
           + f'<path d="M-143 56 Q-130 -250 0 -310 Q130 -250 143 56 Q72 0 0 56 Q-72 0 -143 56 Z" fill="{WHITE}" {p.S}/>' + "".join(f'<line x1="{x}" y1="56" x2="{x * .09:.0f}" y2="330" {p.S} stroke-width="4"/>' for x in (-430, -287, -143, 143, 287, 430)) + "</g>")
    u = char(c, sh, 960, 1010, .95, CHIEF, 0, "celebrate", "flat", t0, t1, 7)
    sh.add("</g>")
    c.tw(f'tl.fromTo("#{g}",{{attr:{{transform:"translate(0 -420)"}}}},{{attr:{{transform:"translate(0 0)"}},duration:{tk - t0:.2f},ease:"power1.out",immediateRender:false}},{t0:.3f});')
    c.mark(tk)
    u.look_at(t0 + .3, 0, 1).feel(ts, "calm").feel(tk, "worried").pose(tk + .3, "shrug")
    for k, (x, lk) in enumerate(((620, FAN_B), (1300, FAN_D))):
        f = char(c, sh, x, 1040, 1.05, lk, 1 if x < 960 else -1, "rest", "o", t0, t1, 8 + k)
        f.look_at(t0 + .2, .6 if x < 960 else -.6, -.9).look_at(tk, .8 if x < 960 else -.8, 0)


def matchday(c, sh, t0, t1):
    """Outside Old Trafford on a match day: supporters, scarves, a programme stall. The host leans in."""
    ot_exterior(sh)
    tm, tb = W(c, "matchday income.", t0), W(c, "push back", t0)
    sh.add(f'<g transform="translate(1560 1010)">{umbrella_stall(RED, WHITE)}</g>')
    for k, (x, lk, y) in enumerate(((560, KID, 1030), (740, MUM, 1020), (1180, GRANDAD, 1010), (1380, FAN_A, 1020), (1790, FAN_D, 1030))):
        f = char(c, sh, x, y, (.92 if lk is not KID else .68), lk, 1 if x < 960 else -1, "rest", "smile", t0, t1, 10 + k)
        if k in (0, 3):
            f.pose(t0 + .5 + k * .2, "wave").wave(t0 + .8 + k * .2, 3)
    label(c, sh, tm - .1, "MATCHDAY INCOME", 960, 130, "pill", 60)
    h = char(c, sh, 260, 1055, 1.25, HOST, 1, "rest", "smile", t0, t1, 20)
    h.pose(tm, "present").pose(tb - .2, "hips").feel(tb, "smug")


def extra_games(c, sh, t0, t1):
    """The ground stays put; a Championship fixture board with 24 rows, four extra home dates flip over in red."""
    ot_exterior(sh)
    ta, t24, t4 = W(c, "isn’t going anywhere,", t0), W(c, "24 teams,", t0), W(c, "four extra", t0)
    tw = W(c, "Surely that", t0)
    h = char(c, sh, 330, 1050, 1.3, dict(FAN_C), 1, "rest", "smile", t0, t1, 21)
    h.pose(ta - .1, "present").mouth(ta, "grin")
    bd = rect(-560, -250, 1120, 500, CREAM, 7, 10) + rect(-560, -250, 1120, 80, INK2, 7, 10) + T("CHAMPIONSHIP: 24 TEAMS", 0, -194, 46, WHITE)
    c.item(sh, bd, 1240, 810, 1, t24 - .4, "up")
    for k in range(24):
        c.item(sh, rect(-60, -34, 120, 68, "#C9D8D2", 4, 6) + f'<circle cx="0" cy="0" r="17" fill="{[SKY, MUSTARD, MONEY, "#8FB7CF", GREY, "#C9776A"][k % 6]}" {p.S} stroke-width="3"/>', 772 + (k % 8) * 134, 692 + (k // 8) * 80, 1, t24 - .1 + k * .025, "pop")
    for k in range(4):
        c.item(sh, rect(-86, -52, 172, 104, RED, 5, 6) + T("HOME", 0, -6, 36, WHITE) + T("+1", 0, 34, 36, WHITE), 892 + k * 232, 982, 1, t4 + k * .3, "pop", sfx="pop" if k == 0 else None)
    h.pose(t4, "fistup").pose(tw, "shrug").feel(tw, "calm")


def fans_coming(c, sh, t0, t1):
    """Rain or not, the turnstiles keep turning: the line of supporters does not get shorter."""
    ot_exterior(sh, wet=True)
    tk = W(c, "keep coming.", t0)
    sh.add(rect(1290, 560, 420, 480, "#A8443B", 6, 6) + rect(1330, 640, 150, 400, BLACK, 5, 4) + rect(1530, 640, 150, 400, BLACK, 5, 4) + rect(1310, 580, 380, 52, WHITE, 5, 6) + T("TURNSTILES", 1500, 619, 38, INK))
    looks = [FAN_A, FAN_B, GRANDAD, FAN_C, MUM, FAN_D]
    for k, lk in enumerate(looks):
        x1 = 1130 - k * 185
        f = char(c, sh, x1 - 420, 1040, 1.0, lk, 1, "rest", "smile", t0, t1, 30 + k)
        f.walk(t0 + .05, max(t0 + 1.6, min(tk + .5, t1 - .2)), x1)
    rain(c, sh, t0, t1, 30)
    label(c, sh, tk - .1, "STILL COMING", 960, 130, "tag", 54)


def each_match(c, sh, t0, t1):
    """The corporate box: champagne, a premium seat, visitors with suitcases; the price tag hangs on the badge of the division."""
    base(sh, "#D8CDB2", "#6E4A3A", 830)
    ti, tb, ts, tv, tp, tw = W(c, "The issue is", t0), W(c, "The corporate boxes,", t0), W(c, "the premium seats,", t0), W(c, "the visitors", t0), W(c, "all of that", t0), W(c, "best teams", t0)
    sh.add(rect(90, 90, 1740, 520, "#BFD6DA", 8, 8) + f'<svg x="94" y="94" width="1732" height="512" viewBox="94 190 1732 512">' + stand(250, 560, seed=4) + rect(0, 540, 1920, 200, "#6FA36A", 0) + "</svg>" + "".join(rect(x, 90, 14, 520, "#EFE6CC", 5) for x in (520, 960, 1400)))
    c.item(sh, sign("CORPORATE BOX", 330, 62, INK, WHITE, 36), 310, 160, 1, tb - .1, "pop")
    fl = f'<path d="M-15 -62 L15 -62 L9 -20 L-9 -20 Z" fill="#F0D98A" {p.S} stroke-width="4"/><line x1="0" y1="-20" x2="0" y2="12" {p.S} stroke-width="5"/><line x1="-14" y1="12" x2="14" y2="12" {p.S} stroke-width="5"/>'
    a = char(c, sh, 210, 1050, 1.2, RIVAL3, 1, "rest", "smile", t0, t1, 40, held={"R": fl})
    b = char(c, sh, 670, 1050, 1.2, dict(MUM, **C.executive(MONEY, tie=None, pocket=WHITE)), -1, "rest", "grin", t0, t1, 41, held={"L": fl})
    a.pose(tb, "present"); b.pose(tb, "pointL")
    c.item(sh, rect(-100, -170, 200, 130, RED, 6, 18) + rect(-110, -50, 220, 56, "#9A2730", 6, 10) + rect(-130, -100, 30, 100, DARKWOOD, 5, 6) + rect(100, -100, 30, 100, DARKWOOD, 5, 6) + rect(-90, 6, 24, 50, BLACK, 4) + rect(66, 6, 24, 50, BLACK, 4), 1000, 990, 1.1, ts - .1, "up")
    c.item(sh, sign("PREMIUM SEATS", 320, 58, INK, WHITE, 34), 1000, 745, 1, ts, "pop")
    v1 = char(c, sh, 2100, 1050, 1.2, dict(hair="quiff", hair_color="#22282C", skin="#E3B98E", **C.casual(MUSTARD, "#4A5A6A", scarf=RED)), -1, "rest", "grin", t0, t1, 42)
    v2 = char(c, sh, 2330, 1050, 1.15, dict(hair="long", hair_color="#22282C", skin="#8E5E3E", **C.casual("#5E8FC0", "#22385E", scarf=RED)), -1, "rest", "grin", t0, t1, 43)
    v1.walk(tv - .3, tv + 1.3, 1340); v2.walk(tv - .3, tv + 1.4, 1580)
    c.item(sh, rect(-60, -130, 120, 130, "#3E78A8", 6, 10) + rect(-26, -170, 52, 42, "none", 6, 8) + "".join(f'<circle cx="{x}" cy="6" r="10" fill="{BLACK}"/>' for x in (-40, 40)) + rect(-40, -100, 80, 30, WHITE, 3, 4), 1760, 1042, 1, tv + .4, "right")
    c.item(sh, sign("FROM ABROAD", 290, 58, INK, WHITE, 34), 1640, 160, 1, tv + .2, "pop")
    label(c, sh, tw - .2, "ONE OF THE BEST TEAMS IN THE WORLD", 960, 360, "pill", 46)


def same_stadium(c, sh, t0, t1):
    """Same ground, same crowd, twice: only the price board over the gate is different."""
    sh.surface = "wall"
    tp, tc, ts, tf, tv = W(c, "Premier League home game", t0), W(c, "A Championship one,", t0), W(c, "Same stadium,", t0), W(c, "same fans,", t0), W(c, "very different", t0)
    t77, t45 = W(c, "£7.7 million", t0), W(c, "£4.5 million.", t0)
    for k, x in enumerate((0, 960)):
        sh.add(f'<svg x="{x}" y="0" width="960" height="1080" viewBox="0 0 960 1080">' + rect(0, 0, 960, 1080, "#BFD9E2" if k == 0 else "#B4BEC0", 0) + rect(0, 860, 960, 220, "#B9AD90", 0)
               + f'<g transform="translate(480 860) scale(1.02)">{p.stadium(860, roof=RED)}</g>' + rect(-10, 855, 980, 8, INK, 0) + "</svg>")
    sh.add(rect(952, 0, 16, 1080, INK, 0))
    c.item(sh, sign("PREMIER LEAGUE", 440, 74, "#4B2A66", WHITE, 46), 480, 90, 1, tp - .1, "pop")
    c.item(sh, sign("CHAMPIONSHIP", 400, 74, INK2, WHITE, 46), 1440, 90, 1, tc - .1, "pop")
    fans = (FAN_A, MUM, GRANDAD, FAN_C)
    for k, x in enumerate((0, 960)):
        for q, lk in enumerate(fans):
            f = char(c, sh, x + 150 + q * 220, 1040, .86, lk, 0, "rest", "smile", t0, t1, 50 + q)
            f.pose(tf + q * .08, "wave")
    label(c, sh, t77 - .1, "£7.7 MILLION", 480, 300, "pill", 78, sfx="cash")
    label(c, sh, t45 - .1, "£4.5 MILLION", 1440, 300, "red", 78, sfx="ding")
    c.item(sh, chip("a game", INK, 34), 480, 390, 1, t77 + .1, "pop")
    c.item(sh, chip("a game", INK, 34), 1440, 390, 1, t45 + .1, "pop")
