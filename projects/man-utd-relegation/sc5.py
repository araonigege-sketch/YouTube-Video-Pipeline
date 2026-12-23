"""Part 5: the division changes, the bills do not. Wages, the missing clause, instalments, the debt."""
from common import *  # noqa: F401,F403
from places import *  # noqa: F401,F403


def move_plate(c, sh, t0, t1):
    """Two league officials carry United's name plate out of the Premier League's door to the Championship's."""
    corridor(sh, "#D9CFB4", "#4F6B73")
    sh.add(door(430, 830, 300, 480, "#6A3F8F", "PREMIER LEAGUE", "#4B2A66") + door(1500, 830, 300, 480, INK2, "CHAMPIONSHIP", INK2))
    tm = W(c, "can move", t0)
    a = char(c, sh, 560, 1040, 1.15, OFFICIAL, 1, "present", "flat", t0, t1, 1)
    b = char(c, sh, 1090, 1040, 1.15, OFFICIAL2, -1, "pointL", "flat", t0, t1, 2)
    pl = c.item(sh, rect(-225, -46, 450, 92, RED, 6, 8) + T("MANCHESTER UNITED", 0, 13, 36, WHITE), 825, 742, 1, None)
    d = max(1.6, t1 - tm - .6)
    a.walk(tm - .2, tm - .2 + d, 910); b.walk(tm - .2, tm - .2 + d, 1440)
    c.tween(pl, tm - .2, d, "translate(0 0)", "translate(350 0)", "none")
    c.mark(tm + .8)


def cant_shrink(c, sh, t0, t1):
    """In the records room every signed contract stays exactly the size it was; the official's shrinking key does nothing."""
    archive(sh)
    tc, ts = W(c, "every contract", t0), W(c, "shrink all", t0)
    a = char(c, sh, 420, 1050, 1.3, OFFICIAL, 1, "rest", "flat", t0, t1, 3)
    l = char(c, sh, 1520, 1050, 1.3, LAWYER, -1, "rest", "flat", t0, t1, 4)
    for k, x in enumerate((760, 980, 1200)):
        c.item(sh, sheet(200, 280, "SIGNED", 4, WHITE, RED) + T("£££", 0, 56, 44, INK), x, 560, 1, tc - .5 + k * .3, "pop")
    a.pose(tc, "point").look_at(tc, .8, -.2)
    l.pose(ts - .1, "cross").shake_head(ts + .3).feel(ts, "smug")
    a.pose(ts + .5, "shrug").feel(ts + .5, "worried")
    label(c, sh, ts, "THE NUMBERS STAY THE SAME", 980, 250, "red", 48)


def payday(c, sh, t0, t1):
    """Payday at the club window: players and staff queue for envelopes; the biggest pile belongs to the players."""
    base(sh, "#C9D3C4", "#A98F66", 820)
    ts, t3, te, tp = W(c, "Start with the people.", t0), W(c, "£302 million", t0), W(c, "That covers everyone", t0), W(c, "though the players", t0)
    sh.add(rect(1180, 330, 620, 490, "#8E6A48", 7, 6) + rect(1230, 430, 520, 300, "#F3E3B4", 6, 4) + rect(1230, 350, 520, 60, INK, 5, 6) + T("WAGES", 1490, 396, 46, WHITE))
    k_ = char(c, sh, 1640, 1010, 1.05, CLERK, -1, "rest", "smile", t0, t1, 5)
    sh.add(rect(1160, 730, 660, 40, DARKWOOD, 6, 6) + rect(1180, 770, 620, 310, "#8E6A48", 6))
    for k in range(5):
        c.item(sh, notes_stack(3 + k, 86), 1250 + k * 70, 730, 1, t3 - .4 + k * .14, "pop")
    looks = [("pl", 9), ("pl", 5), (KITMAN, 0), (dict(CLERK, hair="bun", hair_color="#22282C", skin="#B98A62"), 0), (WORKER, 0)]
    for k, (lk, n) in enumerate(looks):
        x1 = 1010 - k * 190
        if lk == "pl":
            f = player(c, sh, "united", x1 - 380, 1050, 1.1, 1, "rest", "smile", n, k + 1, t0, t1, 6 + k)
        else:
            f = char(c, sh, x1 - 380, 1050, 1.05, lk, 1, "rest", "smile", t0, t1, 6 + k)
        f.walk(t0 + .05, max(t0 + 1.7, ts + 1.6), x1)
        if k < 2:
            f.pose(tp + k * .1, "celebrate").mouth(tp, "grin")
    label(c, sh, t3 - .1, "£302 MILLION", 640, 190, "pill", 84, sfx="cash")
    label(c, sh, te, "EVERYONE AT THE CLUB", 640, 320, "tag", 42)
    label(c, sh, tp, "PLAYERS: THE BIGGEST PART", 640, 400, "card", 42)


def ucl_rises(c, sh, t0, t1):
    """The annual report opened: a staircase of pay that climbs when the Champions League star lights up."""
    boardroom(sh, crest_wall=False)
    ta, tr, tc = W(c, "The club’s annual report", t0), W(c, "pay rises", t0), W(c, "Champions League.", t0)
    a = char(c, sh, 260, 1050, 1.3, CFO, 1, "rest", "smile", t0, t1, 12)
    c.item(sh, rect(-150, -200, 300, 400, RED, 6, 8) + T("ANNUAL", 0, -90, 50, WHITE) + T("REPORT", 0, -34, 50, WHITE) + f'<g transform="translate(0 80)">{logo("manutd", 0, 0, 130)}</g>', 640, 700, 1, ta - .1, "pop")
    label(c, sh, t0 + 1.4, "HOW UNITED PLANNED", 1010, 210, "card", 42)
    a.pose(ta, "present")
    sh.add("".join(rect(960 + k * 170, 940 - k * 110, 170, 140 + k * 110, "#E9DFC4" if k % 2 else CREAM, 6) for k in range(4)))
    c.item(sh, sign("CHAMPIONS LEAGUE", 440, 70, NAVY, WHITE, 38), 1520, 430, 1, tr - .4, "pop")
    u = player(c, sh, "united", 1045, 940, .95, 1, "rest", "smile", 7, 1, t0, t1, 13)
    u.walk(tr - .2, tr + .1, 1045)
    for k in range(3):
        c.item(sh, notes_stack(1 + k * 2, 110), 1215 + k * 170, 830 - k * 110, 1, tr + k * .35, "pop")
    label(c, sh, tr + .1, "PAY RISES", 1045, 400, "pill", 50)
    u.pose(tc - .1, "celebrate").mouth(tc, "grin").jump(tc, 40)


def no_clause(c, sh, t0, t1):
    """The lawyer turns the pages under the lamp: the relegation wage cut is a blank space on the page."""
    archive(sh)
    tn, ta, tu = W(c, "any relegation", t0), W(c, "reporting by Al Jazeera,", t0), W(c, "not to include", t0)
    l = char(c, sh, 380, 1050, 1.3, LAWYER, 1, "rest", "flat", t0, t1, 14)
    c.item(sh, sheet(470, 600, "PLAYER CONTRACT", 0, WHITE) + "".join(rect(-190, -190 + k * 34, 380 - (k % 3) * 60, 12, "#C2CACA", 0, 5) for k in range(5)) + "".join(rect(-190, 170 + k * 34, 380 - (k % 2) * 80, 12, "#C2CACA", 0, 5) for k in range(3)), 960, 580, 1, None)
    c.item(sh, f'<rect x="-200" y="-62" width="400" height="124" rx="8" fill="#FBF3DC" stroke="{BRICK}" stroke-width="5" stroke-dasharray="16 12"/>' + T("RELEGATION WAGE CUT", 0, -8, 31, BRICK) + T("not mentioned", 0, 32, 30, INK), 960, 640, 1, tn, "pop")
    l.pose(t0 + .3, "point").look_at(tn, .8, .1).feel(tn + .2, "shocked")
    c.item(sh, (lambda n: rect(-215, -120, 430, 240, WHITE, 6, 8) + n + T("reports: no such cuts", 0, 60, 32, INK) + T("in the contracts", 0, 96, 32, INK))(f'<g transform="translate(0 -46)">{logo("aljazeera", 0, 0, 96)}</g>' if L("aljazeera") else T("AL JAZEERA", 0, -26, 54, "#C8872A")), 1510, 430, 1, ta, "drop", rot=3)
    l.look_at(ta, 1, -.4).shake_head(tu)
    h = char(c, sh, 1640, 1060, 1.1, HOST, -1, "rest", "flat", t0, t1, 15)
    h.pose(tu, "shrug").feel(tu, "worried")


def umbrella_flood(c, sh, t0, t1):
    """They planned for drizzle: a neat umbrella marked 'no Champions League'. The water is already at the knees."""
    ot_exterior(sh, sky="#A9B7BC", wet=True)
    tp, tn = W(c, "planned carefully", t0), W(c, "never really planned", t0)
    u = char(c, sh, 960, 1040, 1.25, CHIEF, 1, "rest", "smile", t0, t1, 16)
    u.look_at(t0 + .4, 0, -1).pose(tp - .5, "holdup")
    hx, hy = hand_xy(960, 1040, 1.25, "holdup")
    um = c.item(sh, f'<rect x="-6" y="-200" width="12" height="230" fill="{DARKWOOD}" {p.S} stroke-width="4"/><path d="M-330 -170 Q-280 -370 0 -380 Q280 -370 330 -170 Q275 -206 220 -170 Q165 -206 110 -170 Q55 -206 0 -170 Q-55 -206 -110 -170 Q-165 -206 -220 -170 Q-275 -206 -330 -170 Z" fill="{NAVY}" {p.S}/>' + T("NO CHAMPIONS LEAGUE", 0, -238, 40, WHITE), hx, hy, 1, tp - .2, "pop")
    rain(c, sh, t0, t1, 60, 12)
    w = c.uid("fl")
    sh.add(f'<g id="{w}" transform="translate(0 260)" data-bleed="1"><path d="M-40 0 Q80 -30 200 0 T440 0 T680 0 T920 0 T1160 0 T1400 0 T1640 0 T1880 0 T2120 0 L2120 500 L-40 500 Z" fill="#5E8FA8" {p.S} opacity=".93"/></g>')
    c.tw(f'tl.set("#{w}",{{attr:{{transform:"translate(0 1260)"}}}},{min(sh.t0, tn - .6):.3f});tl.fromTo("#{w}",{{attr:{{transform:"translate(0 1260)"}}}},{{attr:{{transform:"translate(-60 880)"}},duration:1.6,ease:"power1.inOut",immediateRender:false}},{tn - .5:.3f});')
    c.mark(tn)
    u.feel(tn + .3, "shocked").look_at(tn + .2, 0, 1)
    c.item(sh, T("RELEGATION", 0, 0, 84, WHITE), 960, 1022, 1, tn + .7, "fade", sfx="whoosh")


def instalments(c, sh, t0, t1):
    """Three clubs hold out bills for players already playing in red: the payment dates run on a rail of their own."""
    corridor(sh, "#CBD3CF", "#6B5A48")
    tb, ti, ts, t3, t2 = W(c, "already bought.", t0), W(c, "paid in installments,", t0), W(c, "a schedule", t0), W(c, "£375 million", t0), W(c, "£218 million", t0)
    td = W(c, "within a year.", t0)
    for k, (x, n) in enumerate(((190, 7), (420, 3))):
        u = player(c, sh, "united", x, 1040, 1.12, 1, "hips", "smile", n, k + 1, t0, t1, 17 + k)
        u.look_at(ts, .8, 0)
    sh.add(f'<line x1="620" y1="610" x2="1580" y2="610" {p.S} stroke-width="10"/>')
    for k in range(5):
        near = k < 3
        c.item(sh, rect(-84, 0, 168, 180, WHITE, 5, 6) + rect(-84, 0, 168, 52, BRICK if near else INK2, 5, 6) + T("PAY", 0, 38, 34, WHITE) + T("£", 0, 138, 80, INK) + f'<line x1="0" y1="0" x2="0" y2="-26" {p.S} stroke-width="5"/>', 730 + k * 190, 634, 1, ti - .3 + k * .22, "pop")
    c.item(sh, p.clock(84), 160, 340, 1, ts - .1, "pop")
    c.item(sh, calendar("30 JUNE", "2026", .85), 420, 330, 1, W(c, "the end of June", t0) - .1, "pop")
    label(c, sh, t3 - .1, "£375 MILLION OWED", 1100, 200, "red", 72, sfx="cash")
    c.item(sh, chip("transfer fees and related costs", INK, 34), 1100, 310, 1, W(c, "transfer fees and", t3), "pop")
    label(c, sh, t2 - .1, "≈ £218M WITHIN A YEAR", 1100, 430, "card", 52)
    c.item(sh, f'<path d="M0 0 L0 24 L562 24 L562 0" fill="none" stroke="{BRICK}" stroke-width="10" stroke-linecap="round"/>', 640, 850, 1, td - .3, "fade")
    f = char(c, sh, 1730, 1050, 1.15, CFO, -1, "rest", "flat", t0, t1, 24)
    f.look_at(ti, -.6, -.8).feel(t3, "worried").pose(t2, "facepalm")


def debt(c, sh, t0, t1):
    """The debt itself: a boulder on the forecourt, and the club's people leaning against it."""
    ot_exterior(sh)
    t6 = W(c, "£689 million", t0)
    c.item(sh, f'<path d="M-340 0 Q-400 -190 -250 -330 Q-120 -450 80 -420 Q300 -390 350 -190 Q380 -60 330 0 Z" fill="#7D8A90" {p.S} stroke-width="8"/><path d="M-220 -250 l 60 50 l -20 60 M150 -340 l -30 70 l 60 40" fill="none" {p.S} stroke-width="5" opacity=".6"/>' + T("£689M", 0, -170, 130, WHITE) + T("BORROWED", 0, -90, 54, WHITE), 1080, 1040, 1, t6 - .5, "drop", sfx="thud")
    c.item(sh, calendar("30 JUNE", "2026", .8), 160, 250, 1, W(c, "at the same date.", t0) - .1, "pop")
    a = char(c, sh, 480, 1050, 1.25, CHIEF, 1, "rest", "o", t0, t1, 25)
    b = char(c, sh, 1650, 1050, 1.2, CFO, -1, "rest", "flat", t0, t1, 26)
    a.look_at(t6, .9, -.1).pose(t6 + .3, "point").feel(t6 + .2, "worried")
    b.pose(t6 + .3, "facepalm").feel(t6 + .2, "worried")


def only_united(c, sh, t0, t1):
    """The banker and the waiting clubs stay on the top floor with their bills; the lift goes down with United alone."""
    league_building(sh)
    tb, tc, tu = W(c, "So the bank", t0), W(c, "The clubs waiting", t0), W(c, "Only Manchester", t0)
    bk = char(c, sh, 300, 440, .6, BANKER, 1, "rest", "smile", t0, t1, 27, held={"R": rect(-30, -70, 60, 80, WHITE, 5, 4) + T("BILL", 0, -26, 26, BRICK)})
    bk.pose(tb + .3, "present")
    for k, (x, lk) in enumerate(((1230, RIVAL), (1440, RIVAL2), (1650, RIVAL3))):
        r = char(c, sh, x, 440, .6, lk, -1, "rest", "smile", t0, t1, 28 + k, held={"R": rect(-30, -70, 60, 80, WHITE, 5, 4) + T("BILL", 0, -26, 26, BRICK)})
        r.pose(tc + .2 + k * .15, "present")
    c.item(sh, sign("BANK", 190, 56, INK, WHITE, 36), 300, 515, 1, tb, "pop")
    c.item(sh, sign("CLUBS OWED MONEY", 420, 56, INK, WHITE, 36), 1440, 515, 1, tc, "pop")
    g = c.uid("li")
    sh.add(f'<svg x="820" y="84" width="280" height="914" viewBox="820 84 280 914"><g id="{g}" transform="translate(960 470)">' + lift_cabin(f'<g transform="translate(0 -318)">{logo("manutd", 0, 0, 54)}</g>'))
    u = char(c, sh, 0, -14, .56, CHIEF, 0, "rest", "flat", t0, t1, 31)
    sh.add("</g></svg>")
    c.tw(f'tl.fromTo("#{g}",{{attr:{{transform:"translate(960 470)"}}}},{{attr:{{transform:"translate(960 1000)"}},duration:1.5,ease:"power1.inOut",immediateRender:false}},{tu - .1:.3f});')
    c.mark(tu)
    u.feel(tu + .3, "sad")
