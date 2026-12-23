"""Part 9: the spending rule, the second season, the stadium, the owners."""
from common import *  # noqa: F401,F403
from places import *  # noqa: F401,F403


def two_columns(c, sh, x, base_, h0, h1, t, d, share0=.85):
    level(c, sh, x, base_, 230, h0, h1, t, d, MONEY)
    level(c, sh, x + 330, base_, 230, h0 * share0, h1 * share0, t, d, "#D98E5F")


def rule85(c, sh, t0, t1):
    """The Championship's own official draws the line: squad spending up to 85% of the club's income."""
    meeting_room(sh)
    ty, tl, t8, ta, tf = W(c, "From the twenty", t0), W(c, "linking squad spending", t0), W(c, "85% of", t0), W(c, "with adjustments", t0), W(c, "limited additional", t0)
    sh.add(rect(610, 130, 780, 760, WHITE, 7, 10) + f'<line x1="660" y1="790" x2="1340" y2="790" {p.S} stroke-width="7"/>')
    for x, h, n, col, t in ((840, 500, "INCOME", MONEY, tl - .4), (1160, 425, "SQUAD COST", "#D98E5F", tl)):
        c.item(sh, rect(-105, -h, 210, h, col, 6, 4), x, 790, 1, t, "grow")
        sh.add(T(n, x, 846, 36, INK))
    c.item(sh, f'<line x1="670" y1="365" x2="1330" y2="365" stroke="{BRICK}" stroke-width="8" stroke-dasharray="20 14"/>', 0, 0, 1, t8 - .2, "fade")
    label(c, sh, t8 - .1, "85% LIMIT", 1160, 300, "red", 58, sfx="ding")
    o = char(c, sh, 380, 1050, 1.25, OFFICIAL, 1, "rest", "flat", t0, t1, 1)
    f = char(c, sh, 1620, 1050, 1.25, CFO, -1, "rest", "flat", t0, t1, 2)
    c.item(sh, sign("CHAMPIONSHIP RULES 2026–27", 640, 66, INK2, WHITE, 40), 1000, 80, 1, ty - .1, "pop")
    o.pose(tl, "point"); f.look_at(t8, -.8, -.6).feel(t8, "worried")
    c.item(sh, chip("± transfers", INK, 30), 310, 250, 1, ta, "pop")
    c.item(sh, chip("+ limited owner funding", INK, 30), 310, 335, 1, tf, "pop")
    o.pose(ta, "present")


def cap_falls(c, sh, t0, t1):
    """Income goes down, and the ceiling over the squad comes down with it."""
    dressing_room(sh)
    tf, tk, tw = W(c, "income falls,", t0), W(c, "ability to keep", t0), W(c, "fall with it.", t0)
    for k, x in enumerate((640, 860, 1080, 1300)):
        u = player(c, sh, "united", x, 1050, 1.02, 0, "rest", "smile", (4, 8, 9, 10)[k], k, t0, t1, 3 + k)
        u.look_at(tk, 0, -1).feel(tk + .1, "worried")
        u.pose(tw - .1 + k * .06, "celebrate").mouth(tw, "o")
    i = c.item(sh, f'<line x1="-300" y1="-900" x2="-300" y2="0" {p.S} stroke-width="8"/><line x1="300" y1="-900" x2="300" y2="0" {p.S} stroke-width="8"/>' + rect(-500, -50, 1000, 100, BRICK, 7, 8) + T("SPENDING LIMIT", 0, 20, 62, WHITE), 970, 170, 1, None, bleed=True)
    c.tween(i, tk - .3, max(1.2, tw - tk + .5), "translate(0 0)", "translate(0 395)", "power1.inOut")
    c.mark(tk)
    sh.add(rect(110, 540, 270, 470, WHITE, 6, 8) + T("INCOME", 245, 600, 44, INK))
    level(c, sh, 245, 990, 150, 340, 180, tf - .3, 1.3, MONEY)
    f = char(c, sh, 1640, 1050, 1.2, CFO, -1, "rest", "flat", t0, t1, 8)
    f.look_at(tf, -.9, -.2).feel(tf + .3, "worried").pose(tw, "facepalm")


def two_inspectors(c, sh, t0, t1):
    """The same sack of transfer profit in front of two inspectors: football's nods, the lender's shakes a head."""
    base(sh, "#D9CFB4", "#4F6B73", 820)
    ts, tp, tl = W(c, "player sales can", t0), W(c, "even though the", t0), W(c, "the lenders’ test.", t0)
    sh.add(f'<line x1="960" y1="140" x2="960" y2="820" {p.S} stroke-width="6" stroke-dasharray="22 18" opacity=".5"/>')
    for x, n, col, lk, ok, t in ((480, "FOOTBALL’S RULES", INK2, OFFICIAL, True, ts), (1440, "LENDERS’ TEST", INK, BANKER, False, tl)):
        sh.add(f'<g transform="translate({x} 180)">{sign(n, 480, 80, col, WHITE, 46)}</g>')
        o = char(c, sh, x - 100, 1040, 1.2, lk, 1, "rest", "flat", t0, t1, 9 + int(x > 960))
        sh.add(desk(x, 820, 660))
        c.item(sh, sack("£", .95) + "", x + 170, 822, 1, ts - .3 if ok else tp, "pop")
        c.item(sh, (p.tick_chip if ok else p.reject_chip)(48), x + 260, 560, 1, t + (.6 if ok else .1), "pop", sfx="ding" if ok else None)
        if ok:
            o.nod(t + .6).feel(t + .6, "pleased")
        else:
            o.shake_head(t + .1).pose(t, "cross")
        o.look_at(t, .8, .4)
    label(c, sh, ts, "PLAYER SALES", 960, 330, "pill", 50)


def second_season(c, sh, t0, t1):
    """The second season: four things that hung on the wall last year shrink, drop, leave or stay locked."""
    office(sh, night=True, win=False, cabinets=False, planner=False)
    t2, tp, tl, ta, te = W(c, "second season.", t0), W(c, "The parachute shrinks.", t0), W(c, "The spending limit", t0), W(c, "Adidas could", t0), W(c, "lending exemption", t0)
    c.item(sh, sign("SECOND SEASON", 460, 84, BRICK, WHITE, 54), 960, 90, 1, t2 - .1, "pop", sfx="thud")
    X = (270, 730, 1190, 1650)
    sh.add("".join(rect(x - 190, 190, 380, 360, "#5C7078", 6, 10) for x in X))
    chute = '<path d="M-150 20 Q-140 -110 0 -114 Q140 -110 150 20 Q100 0 50 18 Q0 0 -50 18 Q-100 0 -150 20 Z" fill="#8A62AE" %s/><line x1="-148" y1="20" x2="0" y2="140" %s stroke-width="4"/><line x1="148" y1="20" x2="0" y2="140" %s stroke-width="4"/>' % (p.S, p.S, p.S)
    a = c.item(sh, chute, X[0], 350, 1, None)
    c.tween(a, tp + .1, .9, "translate(0 0) scale(1)", "translate(0 0) scale(.5)", "power2.inOut")
    b = c.item(sh, rect(-150, -40, 300, 80, "#D98E5F", 6, 8) + T("LIMIT", 0, 18, 50, INK), X[1], 260, 1, None)
    c.tween(b, tl + .3, 1.0, "translate(0 0)", "translate(0 180)", "power2.inOut")
    sh.add(f'<g transform="translate({X[2]} 370)">{crest("adidas", 130, True)}</g>')
    c.item(sh, rect(-110, -70, 220, 140, WHITE, 5, 6) + f'<path d="M-110 -70 L0 14 L110 -70" fill="none" {p.S} stroke-width="5"/>' + T("NOTICE", 0, 52, 38, BRICK), X[2] + 60, 460, 1, ta + .5, "drop")
    c.item(sh, f'<g transform="scale(.9)"><path d="M-170 -80 L170 -80 L170 -26 Q140 0 170 26 L170 80 L-170 80 L-170 26 Q-140 0 -170 -26 Z" fill="{MUSTARD}" {p.S}/>{T("EXEMPTION", 0, 16, 46, INK)}</g>', X[3], 370, 1, None)
    c.item(sh, p.reject_chip(48), X[3] + 120, 470, 1, te + .4, "pop")
    for x, n, t in zip(X, ("PARACHUTE", "SPENDING LIMIT", "ADIDAS", "LENDERS"), (tp, tl, ta, te)):
        sh.add(f'<g transform="translate({x} 590)">{sign(n, 320, 58, INK, WHITE, 36)}</g>')
    f = char(c, sh, 500, 1060, .95, CFO, 1, "rest", "flat", t0, t1, 12)
    u = char(c, sh, 1420, 1060, .95, CHIEF, -1, "rest", "flat", t0, t1, 13)
    label(c, sh, W(c, "years running", te) - .3, "NEVER TWO YEARS RUNNING", 960, 720, "red", 44)
    f.look_at(tp, -.8, -.8).look_at(tl, 0, -.9).feel(tl, "worried").look_at(ta, .8, -.8).pose(te, "facepalm")
    u.look_at(tp, -.9, -.7).feel(tp + .3, "worried").look_at(ta, 0, -.9).look_at(te, .8, -.8).pose(te + .2, "shrug")


def smaller_goal(c, sh, t0, t1):
    """The first shot goes wide. For the second attempt somebody has brought a smaller goal."""
    pitch(sh, False, "CHAMPIONSHIP", INK2, .8, None, True, False, 31)
    tf, tn, ts = W(c, "first attempt,", t0), W(c, "get another one", t0), W(c, "same financial conditions.", t0)
    g1 = c.item(sh, goal(0, 0, 1.45), 1370, 860, 1, None)
    g2 = c.item(sh, goal(0, 0, .62), 1370, 860, 1, tn + .3, "pop")
    c.hide(g1, tn + .2)
    u = player(c, sh, "united", 480, 1040, 1.25, 1, "rest", "smile", 9, 1, t0, t1, 14)
    b = c.uid("sb")
    sh.add(f'<g id="{b}" transform="translate(640 1020)">{p.football(30)}</g>')
    c.tw(f'tl.fromTo("#{b}",{{attr:{{transform:"translate(640 1020)"}}}},{{attr:{{transform:"translate(1800 420)"}},duration:.7,ease:"power1.out",immediateRender:false}},{tf - .1:.3f});'
         f'tl.set("#{b}",{{attr:{{transform:"translate(640 1020)"}}}},{tn:.3f});')
    c.mark(tf)
    u.pose(tf - .2, None, .2, legR=-34, lean=-4)
    u.pose(tf + .3, None, .3, legR=3, lean=0)
    u.feel(tf + .5, "sad").pose(tf + .7, "facepalm").pose(tn + .4, "hips").feel(tn + .5, "shocked")
    label(c, sh, tf - .1, "FIRST ATTEMPT", 480, 180, "tag", 50)
    label(c, sh, ts - .2, "NOT THE SAME CONDITIONS", 960, 330, "red", 50)
    label(c, sh, tn, "SECOND ATTEMPT", 1400, 180, "tag", 50)


def stadium_plan(c, sh, t0, t1):
    """The model of the new ground on the table: a hundred thousand seats, about two billion pounds."""
    meeting_room(sh)
    ts, t1_, t2, tp = W(c, "a new 100,000-seat", t0), W(c, "100,000-seat", t0), W(c, "£2 billion", t0), W(c, "privately financed.", t0)
    a = char(c, sh, 330, 1050, 1.25, CHIEF, 1, "rest", "smile", t0, t1, 15)
    b = char(c, sh, 1600, 1050, 1.25, dict(hair="long", hair_color="#22282C", skin="#C99A74", **C.executive("grey", tie=None, pocket=MUSTARD)), -1, "rest", "smile", t0, t1, 16)
    sh.add(rect(520, 870, 880, 40, DARKWOOD, 6, 6) + rect(580, 910, 24, 170, DARKWOOD, 4) + rect(1316, 910, 24, 170, DARKWOOD, 4))
    c.item(sh, f'<g transform="translate(0 0) scale(.86)">{p.stadium(860, roof=RED)}<path d="M-330 -210 L-330 -400 M0 -250 L0 -480 M330 -210 L330 -400" {p.S} stroke-width="14"/><path d="M-430 -190 L0 -480 L430 -190" fill="none" {p.S} stroke-width="8"/></g>', 960, 868, 1, ts - .4, "pop")
    q = c.item(sh, f'<path d="M-400 0 Q-390 -250 -250 -300 Q0 -390 250 -300 Q390 -250 400 0 Z" fill="{WHITE}" {p.S}/><path d="M-250 -300 Q-230 -150 -290 0 M250 -300 Q230 -150 290 0 M-60 -340 Q-40 -170 -90 0 M90 -338 Q70 -170 110 0" fill="none" stroke="#C2CACA" stroke-width="7"/>', 960, 868, 1, None, bleed=True)
    c.tween(q, ts - .5, .8, "translate(0 0)", "translate(0 -1000)", "power2.in")
    label(c, sh, t1_ - .1, "100,000 SEATS", 960, 170, "pill", 72, sfx="ding")
    label(c, sh, t2 - .1, "≈ £2 BILLION", 960, 290, "card", 60)
    c.item(sh, chip("privately financed", INK, 36), 960, 380, 1, tp - .1, "pop")
    a.pose(ts, "present"); b.pose(t2, "pointL").nod(tp)


def land_funding(c, sh, t0, t1):
    """The plot is fenced and mostly theirs. The crane is waiting; the box marked funding is empty."""
    building_site(sh)
    tl, tf, tr = W(c, "most of the land,", t0), W(c, "the funding", t0), W(c, "automatically cancel", t0)
    sh.add(f'<g fill="{MUSTARD}" {p.S} stroke-width="6"><path d="M1700 870 L1700 330 L1740 330 L1740 870 Z"/><path d="M1180 330 L1840 330 L1840 366 L1180 366 Z"/><path d="M1700 330 L1720 270 L1740 330 Z"/></g><path d="M1700 420 L1740 480 L1700 540 L1740 600 L1700 660 L1740 720 L1700 780 L1740 840" fill="none" {p.S} stroke-width="5"/><line x1="1240" y1="366" x2="1240" y2="520" {p.S} stroke-width="5"/><path d="M1222 520 h36 v26 h-36 z" fill="{GREY}" {p.S} stroke-width="5"/>')
    c.item(sh, sign("LAND: MOSTLY SECURED", 600, 84, MONEY, WHITE, 46, 0), 480, 180, 1, tl - .1, "pop")
    c.item(sh, p.tick_chip(40), 790, 145, 1, tl + .3, "pop")
    c.item(sh, sign("FUNDING: NOT YET", 480, 84, BRICK, WHITE, 46), 1380, 180, 1, tf - .1, "pop", sfx="ding")
    sh.add(rect(1240, 850, 300, 170, "#C9A46A", 6, 4) + rect(1262, 850, 256, 44, "#4A3B2C", 4) + T("FUNDING", 1390, 972, 50, INK))
    w = char(c, sh, 520, 1050, 1.25, BUILDER, 1, "rest", "smile", t0, t1, 17)
    u = char(c, sh, 1060, 1050, 1.25, CHIEF, 1, "rest", "flat", t0, t1, 18)
    w.pose(tl, "present").pose(tf + .3, "hips").look_at(tf + .2, .9, .2)
    u.look_at(tf, .8, .6).pose(tf + .1, "point").feel(tf + .3, "worried")
    u.pose(tr, "rest").shake_head(tr)
    label(c, sh, tr, "NOT CANCELLED", 880, 330, "card", 48)


def raise_billions(c, sh, t0, t1):
    """The same pitch to the same investors; then the picture behind the presenter changes to a Championship ground."""
    base(sh, "#C7D2CE", "#6E767A", 820)
    tr, tv, tc = W(c, "raising billions", t0), W(c, "very different", t0), W(c, "earns Championship", t0)
    scr = lambda inner, col: rect(-360, -225, 720, 450, BLACK, 8, 12) + rect(-342, -207, 684, 414, col, 0, 4) + inner
    a = c.item(sh, scr(f'<g transform="translate(0 150) scale(.62)">{p.stadium(860, roof=RED)}</g>' + T("PREMIER LEAGUE", 0, -140, 54, WHITE), "#4B2A66"), 1000, 330, 1, None)
    c.item(sh, scr(f'<g transform="translate(0 150) scale(.38)">{p.stadium(860, roof=GREY)}</g>' + T("CHAMPIONSHIP", 0, -140, 54, WHITE), INK2), 1000, 330, 1, tc - .3, "fade", d=.25)
    u = char(c, sh, 430, 1050, 1.25, CHIEF, 1, "rest", "smile", t0, t1, 19)
    u.pose(tr, "present").feel(tc, "worried")
    sh.add(rect(840, 860, 860, 36, DARKWOOD, 6, 6))
    for k, (x, lk) in enumerate(((960, BANKER), (1270, BANKER2), (1580, dict(ADI2, hair_color="#22282C", skin="#C99A74")))):
        i = char(c, sh, x, 1120, 1.05, lk, -1, "rest", "smile", t0, t1, 20 + k)
        i.feel(tc + .1 + k * .12, ("worried", "calm", "worried")[k]).pose(tc + .2 + k * .12, ("think", "cross", "facepalm")[k])
    sh.add(rect(820, 960, 900, 40, DARKWOOD, 6, 6) + rect(840, 1000, 860, 90, "#8E6A48", 6))
    c.item(sh, chip("raising billions", INK, 38), 340, 330, 1, tr, "pop")


def owners(c, sh, t0, t1):
    """Who holds the club: the Glazer family in control; Sir Jim Ratcliffe's INEOS with about 29%, running the football."""
    boardroom(sh, crest_wall=False)
    tg, tr, t2, tf = W(c, "The Glazer family", t0), W(c, "Sir Jim Ratcliffe’s", t0), W(c, "around 29%", t0), W(c, "runs the football", t0)
    if PH("glazer2") or PH("glazer"):
        pic(c, sh, tg - .1, "glazer2" if PH("glazer2") else "glazer", "The Glazer family", 400, 420, 430, 380, -3)
    else:
        c.item(sh, rect(-215, -150, 430, 300, CREAM, 7, 8) + T("THE GLAZER", 0, -20, 58, INK) + T("FAMILY", 0, 50, 58, INK), 400, 400, 1, tg - .1, "pop")
    if PH("ratcliffe"):
        pic(c, sh, tr - .1, "ratcliffe", "Sir Jim Ratcliffe", 1510, 420, 430, 380, 3)
    else:
        c.item(sh, rect(-215, -150, 430, 300, CREAM, 7, 8) + T("SIR JIM", 0, -20, 58, INK) + T("RATCLIFFE", 0, 50, 58, INK), 1510, 400, 1, tr - .1, "pop")
    r, a = 170, 2 * math.pi * .29
    pie = f'<circle r="{r}" fill="{RED}" {p.S} stroke-width="7"/>'
    c.item(sh, pie + T("CLUB", -40, 40, 44, WHITE), 960, 420, 1, t0 + .4, "pop")
    c.item(sh, f'<path d="M0 0 L0 {-r} A{r} {r} 0 0 1 {r * math.sin(a):.1f} {-r * math.cos(a):.1f} Z" fill="{MUSTARD}" {p.S} stroke-width="7"/>' + T("29%", 74, -52, 44, INK), 960, 420, 1, t2 - .1, "pop", sfx="ding")
    c.item(sh, chip("CONTROL", RED, 42), 400, 700, 1, W(c, "still control", t0), "pop")
    c.item(sh, chip("RUNS THE FOOTBALL", INK, 42), 1510, 700, 1, tf, "pop")
    ch, cf = char(c, sh, 700, 1070, 1.0, CHIEF, -1, "rest", "flat", t0, t1, 27), char(c, sh, 1130, 1070, 1.0, CFO, 1, "rest", "flat", t0, t1, 28)
    ch.look_at(tg, -.9, -.6).look_at(tr, .9, -.6).nod(t2); cf.look_at(tg, -.9, -.6).look_at(tr, .9, -.6).pose(tf - .1, "point")
    sh.add(table(960, 850, 1300))


def three_doors(c, sh, t0, t1):
    """Three ways out for the owners, and a price tag on every handle."""
    corridor(sh, "#D9B98C")
    ti, tn, tp, tc = W(c, "Fresh investment,", t0), W(c, "new borrowing", t0), W(c, "a change in", t0), W(c, "cost someone", t0)
    for k, (x, n, col, t) in enumerate(((390, "FRESH INVESTMENT", "#4E8A5A", ti), (960, "NEW BORROWING", INK2, tn), (1530, "NEW PRIORITIES", "#6A3F8F", tp))):
        sh.add(door(x, 830, 270, 470, col))
        c.item(sh, sign(n, 440, 70, INK, WHITE, 40), x, 250, 1, t - .1, "pop")
        c.item(sh, f'<path d="M-20 -70 Q0 -110 20 -70" fill="none" {p.S} stroke-width="5"/><path d="M-50 -66 L50 -66 L50 60 L-50 60 Z" fill="{MUSTARD}" {p.S}/>' + T("£", 0, 26, 84, INK), x + 104, 660, 1, tc - .1 + k * .2, "pop", sfx="ding" if k == 0 else None)
    u = char(c, sh, 690, 1050, 1.2, CHIEF, 1, "rest", "flat", t0, t1, 25)
    o = char(c, sh, 1240, 1050, 1.2, dict(hair="slick", hair_color="#8A7A66", **C.executive("camel", tie=RED, pocket=WHITE)), -1, "rest", "flat", t0, t1, 26)
    u.look_at(ti, -.8, 0).look_at(tn, .8, 0).pose(tc, "shrug").feel(tc, "worried")
    o.pose(ti, "think").look_at(tp, .8, 0).feel(tc, "worried")
