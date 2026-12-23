"""Part 10: rivals cheer and then count; 1974 again; the business built for one division; the table does not care."""
from common import *  # noqa: F401,F403
from places import *  # noqa: F401,F403


def rivals_party(c, sh, t0, t1):
    """Rival directors toast United's relegation, until one of them picks up the television contract."""
    base(sh, "#E9DCD6", "#C2A79C", 820, "wall")
    ts, tc, tl = W(c, "Some Premier League", t0), W(c, "celebrating a United", t0), W(c, "less enthusiastic.", t0)
    sh.add(rect(640, 90, 640, 360, BLACK, 8, 12) + rect(660, 110, 600, 320, WHITE, 0, 4) + rect(660, 110, 600, 60, "#4B2A66", 0) + T("PREMIER LEAGUE", 960, 154, 38, WHITE)
           + "".join(rect(690, 188 + k * 42, 540, 30, "#E3E8E6", 0, 4) for k in range(4)))
    i = c.item(sh, rect(-280, -24, 560, 48, RED, 4, 4) + T("MANCHESTER UNITED", 0, 13, 34, WHITE), 960, 392, 1, None, bleed=True)
    c.tween(i, tc - .1, .7, "translate(0 0) rotate(0)", "translate(40 900) rotate(14)", "power2.in")
    c.mark(tc)
    fl = f'<path d="M-15 -62 L15 -62 L9 -20 L-9 -20 Z" fill="#F0D98A" {p.S} stroke-width="4"/><line x1="0" y1="-20" x2="0" y2="12" {p.S} stroke-width="5"/>'
    R = []
    for k, (x, lk) in enumerate(((330, RIVAL), (760, RIVAL3), (1180, dict(ADI2, hair_color="#8A4A2E")), (1590, RIVAL2))):
        r = char(c, sh, x, 1050, 1.25, lk, 1 if x < 960 else -1, "rest", "smile", t0, t1, 1 + k, held={"R": fl})
        r.pose(ts + .2 + k * .12, "holdup").mouth(ts + .3 + k * .1, "grin").jump(tc + .5 + k * .08, 24)
        R.append(r)
    R[3].let_go(tl - 1.0).pose(tl - .9, "present").feel(tl - .3, "worried")
    c.item(sh, sheet(150, 200, "TV DEAL", 4, WHITE, "#6A3F8F"), 1810, 740, 1, tl - .8, "pop")
    for k in range(3):
        R[k].look_at(tl + .1 + k * .1, .9, 0).feel(tl + .2 + k * .1, "shocked")


def broadcasters(c, sh, t0, t1):
    """In the broadcaster's gallery the league is sold as a box. Take the red shirt out and the box looks different."""
    tv_gallery(sh)
    tb, tp, tu, tr = W(c, "When broadcasters negotiate", t0), W(c, "part of the product,", t0), W(c, "and United are", t0), W(c, "most recognisable brands.", t0)
    e = char(c, sh, 330, 1050, 1.25, TVEXEC, 1, "rest", "smile", t0, t1, 6)
    o = char(c, sh, 1600, 1050, 1.25, OFFICIAL, -1, "rest", "smile", t0, t1, 7)
    shirt = lambda col, lg="": f'<path d="M-62 10 L-20 0 Q0 16 20 0 L62 10 L82 74 L52 86 L48 56 L48 190 L-48 190 L-48 56 L-52 86 L-82 74 Z" fill="{col}" {p.S}/>{lg}'
    for k, (x, col) in enumerate(((730, SKY), (1190, MUSTARD), (850, WHITE), (1080, "#3E63B0"))):
        c.item(sh, shirt(col), x, 640 if k < 2 else 610, 1, t0 + .4 + k * .12, "pop")
    s = c.item(sh, shirt(RED, logo("manutd", 0, 96, 66)), 965, 570, 1.15, t0 + .3, "pop")
    sh.add(rect(620, 780, 690, 270, "#4B2A66", 7, 8) + T("PREMIER LEAGUE", 965, 900, 60, WHITE) + T("TV PACKAGE", 965, 976, 48, WHITE))
    e.pose(tb + .2, "present").nod(tp); o.pose(tb + .5, "pointL")
    c.tween(s, tu + .1, .8, "translate(0 0) scale(1.15)", "translate(0 -330) scale(1.15)", "power2.inOut")
    e.look_at(tu + .2, .8, -.7).feel(tu + .6, "worried"); o.look_at(tu + .2, -.8, -.7).feel(tr, "worried").pose(tr, "facepalm")


def windfall(c, sh, t0, t1):
    """A modest ground downstairs: the camera trucks arrive, and the terraces fill."""
    small_ground(sh, wet=False, name="CHAMPIONSHIP")
    ta, tw = W(c, "huge new audience,", t0), W(c, "windfall.", t0)
    van = rect(-240, -200, 480, 170, WHITE, 6, 12) + rect(150, -170, 70, 70, "#BFD6DA", 5, 6) + T("LIVE TV", -50, -96, 62, RED) + "".join(f'<circle cx="{x}" cy="-26" r="38" fill="{BLACK}" {p.S}/>' for x in (-140, 140)) + f'<path d="M-140 -200 L-140 -236 M-190 -270 Q-140 -210 -90 -270 Z" fill="#9AA3A8" {p.S} stroke-width="6"/>'
    c.item(sh, van, 430, 1040, 1.1, ta - 1.0, "left", d=.8)
    k_ = char(c, sh, 860, 1050, 1.2, dict(hair="bald", hair_color="#8A7A66", beard=True, **C.executive(INK2, tie=MUSTARD)), 0, "rest", "flat", t0, t1, 8)
    for k, (x, lk) in enumerate(((1110, FAN_B), (1320, FAN_A), (1530, MUM), (1740, FAN_D))):
        f = char(c, sh, x + 800, 1050, 1.05, lk, -1, "rest", "smile", t0, t1, 9 + k)
        f.walk(ta - .5 + k * .1, ta + 1.0 + k * .1, x)
        f.pose(tw + k * .07, "celebrate" if k % 2 else "wave").mouth(tw, "grin")
    k_.feel(ta, "shocked").pose(tw - .1, "celebrate").mouth(tw - .1, "grin")
    coins_fly(c, sh, tw - .1, 430, 720, 900, 640, 6, .1, .6, 24, -160)


def not_bankrupt(c, sh, t0, t1):
    """Old Trafford still stands: the cups, the supporters, the badge."""
    ot_exterior(sh)
    tb, th, ts, tr = W(c, "automatically bankrupt", t0), W(c, "its history,", t0), W(c, "its supporters", t0), W(c, "recognisable brands in", t0)
    c.item(sh, rect(-150, -30, 300, 60, DARKWOOD, 6, 6) + "".join(f'<g transform="translate({x} -32) scale(1.5)"><path d="M-26 -92 L26 -92 Q24 -44 6 -38 L6 -20 L20 -20 L20 0 L-20 0 L-20 -20 L-6 -20 L-6 -38 Q-24 -44 -26 -92 Z" fill="{cc}" {p.S} stroke-width="4"/></g>' for x, cc in ((-92, MUSTARD), (0, "#C9D2D4"), (92, MUSTARD))) + T("HISTORY", 0, 14, 38, WHITE), 260, 1010, 1, th - .1, "pop")
    cl = c.item(sh, sign("CLOSED", 420, 110, INK, WHITE, 72), 960, 690, 1, t0 + .4, "drop")
    c.tween(cl, tb - .1, .8, "translate(0 0) rotate(0)", "translate(60 700) rotate(22)", "power2.in")
    c.mark(tb)
    for k, (x, lk) in enumerate(((560, GRANDAD), (740, KID), (930, FAN_A), (1130, MUM), (1330, FAN_C))):
        f = char(c, sh, x + (-1100 if k < 3 else 1100), 1050, 1.0 if lk is not KID else .72, lk, 0, "rest", "smile", t0, t1, 13 + k)
        f.walk(tb + .3 + k * .1, tb + 2.0 + k * .1, x)
        c.mark(tb + 1.6)
        f.pose(ts + k * .08, "celebrate" if k % 2 else "fistup").mouth(ts, "grin")
    c.item(sh, crest("manutd", 190, True), 1640, 850, 1, tr - .3, "pop", sfx="ding")


def survive_escape(c, sh, t0, t1):
    """In the basement they have light, chairs and tea. The ladder to the floor above stops halfway."""
    league_building(sh)
    ts, te, tt = W(c, "surviving relegation", t0), W(c, "escaping it", t0), W(c, "very different things.", t0)
    sh.add(rect(330, 850, 280, 24, DARKWOOD, 5, 4) + rect(350, 874, 16, 100, DARKWOOD, 4) + rect(574, 874, 16, 100, DARKWOOD, 4) + rect(440, 800, 62, 50, WHITE, 5, 8))
    a = char(c, sh, 178, 976, .8, CFO, 1, "rest", "smile", t0, t1, 19)
    k_ = char(c, sh, 756, 976, .8, KITMAN, -1, "rest", "smile", t0, t1, 20)
    a.pose(ts, "relaxed"); k_.pose(ts, "hold")
    lad = "".join(f'<line x1="{x}" y1="0" x2="{x}" y2="-230" stroke="{BRASS}" stroke-width="14"/>' for x in (-44, 44)) + "".join(f'<line x1="-44" y1="{-30 - q * 50}" x2="44" y2="{-30 - q * 50}" stroke="{BRASS}" stroke-width="10"/>' for q in range(4))
    c.item(sh, lad, 1560, 976, 1, te - .4, "pop")
    u = player(c, sh, "united", 1360, 976, .82, 1, "rest", "flat", 7, 1, t0, t1, 21)
    u.look_at(te, .5, -1).pose(te, "holdup").feel(tt, "worried")
    c.item(sh, sign("SURVIVING", 270, 60, MONEY, WHITE, 40), 465, 515, 1, ts - .1, "pop")
    c.item(sh, sign("ESCAPING", 270, 60, BRICK, WHITE, 40), 1455, 515, 1, te - .1, "pop")
    sh.add(f'<svg x="820" y="84" width="280" height="914" viewBox="820 84 280 914"><g transform="translate(960 470)">' + lift_cabin() + "</g></svg>")


def back74(c, sh, t0, t1):
    """1974 again. The name plate goes back up on the First Division board a year later."""
    pitch(sh, False, "OLD TRAFFORD", "#7A4A34", 1, None, True, True, 3)
    t7, tb, ty = W(c, "in 1974,", t0), W(c, "back into the First", t0), W(c, "in a year.", t0)
    c.item(sh, calendar("DOWN", "1974", .95), 230, 330, 1, t7 - .1, "pop")
    sh.add(rect(620, 90, 680, 420, "#2F5A3E", 8, 8) + rect(620, 90, 680, 74, "#234630", 6, 8) + T("FIRST DIVISION", 960, 144, 46, CREAM)
           + "".join(rect(660, 184 + k * 60, 600, 48, "#E9DFC4", 4, 4) + rect(690, 198 + k * 60, 260 + (k * 61) % 160, 20, "#B9AD90", 0, 4) for k in range(4)))
    i = c.item(sh, rect(-300, -26, 600, 54, RED, 4, 4) + T("MANCHESTER UNITED", 0, 14, 38, WHITE), 960, 452, 1, None)
    c.tw(f'tl.set("#{i}",{{attr:{{transform:"translate(0 480) rotate(4)"}}}},{min(sh.t0, tb - .8):.3f});')
    c.tween(i, tb - .3, .9, "translate(0 480) rotate(4)", "translate(0 0) rotate(0)", "power2.out")
    c.mark(tb)
    c.item(sh, calendar("UP", "1975", .95, MONEY), 1690, 330, 1, ty - .1, "pop", sfx="ding")
    for k, (x, y, s) in enumerate(((330, 1000, 1.05), (545, 960, .95), (1385, 960, .98), (1600, 1010, 1.06))):
        u = player(c, sh, "united74", x, y, s, 1 if x < 960 else -1, "rest", "flat", None, k, t0, t1, 22 + k, skin=None, hair=("long", "side", "long", "curly")[k])
        u.look_at(tb, .6 if x < 960 else -.6, -.7).pose(ty + k * .08, "celebrate").mouth(ty, "grin").jump(ty + .3 + k * .1, 30)


def different(c, sh, t0, t1):
    """Then the picture turns modern: the ball is the small part; behind it stands the pile of commitments."""
    ot_exterior(sh)
    td = W(c, "rather different challenge.", t0)
    u = player(c, sh, "united", 340, 1050, 1.15, 1, "rest", "flat", 7, 1, t0, t1, 27)
    sh.add(f'<g transform="translate(540 1022)">{p.football(32)}</g>')
    for k, (n, y, w, col) in enumerate((("DEBT", 1050, 620, "#7D8A90"), ("WAGES", 930, 560, RED), ("TRANSFER FEES", 810, 500, INK2), ("LENDERS’ TEST", 690, 440, BRICK))):
        c.item(sh, rect(-w / 2, -116, w, 112, col, 6, 8) + T(n, 0, -42, 46, WHITE), 1290, y, 1, t0 + .5 + k * .35, "drop")
    u.look_at(t0 + 1.0, .9, -.5).feel(td, "shocked").pose(td, "facepalm")


def rebuild_pay(c, sh, t0, t1):
    """Two jobs at once: laying the bricks of the finances with one hand, paying the team with the other."""
    building_site(sh)
    tr, tp, tc = W(c, "rebuild its finances", t0), W(c, "paying for a team", t0), W(c, "getting it back", t0)
    for r_ in range(4):
        for k in range(4 - r_ % 2):
            c.item(sh, rect(-62, -56, 124, 54, BRICKRED, 5, 3), 330 + k * 130 + (r_ % 2) * 65, 1040 - r_ * 56, 1, tr - .2 + r_ * .3 + k * .05, "drop")
    c.item(sh, sign("FINANCES", 330, 72, INK, WHITE, 46), 520, 480, 1, tr - .1, "pop")
    u = char(c, sh, 960, 1050, 1.3, CHIEF, 0, "rest", "flat", t0, t1, 28)
    for k, x in enumerate((1370, 1575, 1780)):
        q = player(c, sh, "united", x, 1050, .98, -1, "rest", "smile", (9, 7, 4)[k], k, t0, t1, 29 + k)
        q.pose(tp + .3 + k * .1, "hold").look_at(tp, -.8, 0)
        q.pose(tc + k * .08, "hips").nod(tc + .3 + k * .1)
    c.item(sh, sign("THE TEAM", 330, 72, RED, WHITE, 46), 1590, 480, 1, tp - .1, "pop")
    coins_fly(c, sh, tp, 1060, 760, 1370, 800, 8, .22, .5, 24, -110)
    td = W(c, "designed to be.", t0)
    for k in range(4):
        c.item(sh, rect(-62, -56, 124, 54, BRICKRED, 5, 3), 330 + k * 130, 816, 1, td - 1.3 + k * .4, "pop")
    u.pose(tr, "pointL").look_at(tr, -.8, .2).pose(tp, "point").look_at(tp, .8, 0).feel(tc, "worried")


def built_for_pl(c, sh, t0, t1):
    """A grand tower, decades of floors, and one foundation stone: the Premier League."""
    sh.surface = "sky"
    td, tb, tp = W(c, "spent decades", t0), W(c, "building a business", t0), W(c, "belongs in the", t0)
    sh.add(rect(0, 0, 1920, 1080, "#CFE0DC", 0) + "".join(rect(x, 850 - h, 130, h, "#B5CBC6", 0) for x, h in ((60, 230), (230, 330), (430, 190), (1380, 260), (1560, 350), (1740, 210))) + rect(0, 850, 1920, 230, "#B9AD90", 0) + f'<line x1="0" y1="850" x2="1920" y2="850" {p.S} stroke-width="5"/>')
    for k in range(5):
        w = 520 - k * 34
        c.item(sh, rect(-w / 2, -120, w, 120, RED if k % 2 == 0 else "#A8443B", 6, 4) + "".join(rect(-w / 2 + 26 + q * (w - 52) / 6, -92, (w - 52) / 6 - 14, 60, "#F3E3B4", 4, 3) for q in range(6)), 960, 850 - k * 122, 1, t0 + .2 + k * .4, "drop")
    c.item(sh, crest("manutd", 130), 960, 172, 1, t0 + 2.3, "pop")
    c.item(sh, rect(-330, 0, 660, 110, "#4B2A66", 7, 6) + T("PREMIER LEAGUE", 0, 74, 62, WHITE), 960, 852, 1, tp - .1, "pop", sfx="thud")
    a = char(c, sh, 440, 1050, 1.15, CHIEF, 1, "rest", "smile", t0, t1, 33)
    b = char(c, sh, 1500, 1050, 1.15, CFO, -1, "rest", "smile", t0, t1, 34)
    a.look_at(tb, .6, -.8).pose(tb, "present"); b.look_at(tb, -.6, -.8).pose(tp, "hips")


def table_dont_care(c, sh, t0, t1):
    """The front room again. The family, the tree, the table. The host says goodnight from the doorway."""
    living_room(sh, True, 1480)
    tl, th, tt = W(c, "the league table", t0), W(c, "how big your", t0), W(c, "Thanks for watching.", t0)
    sh.add(tvset(1480, 420, 720, 460, rect(-360, -230, 720, 60, "#4B2A66", 0) + T("PREMIER LEAGUE", 0, -186, 38, WHITE) + "".join(rect(-336, -156 + k * 56, 672, 44, "#E3E8E6", 0, 4) + rect(-270, -144 + k * 56, 180 + (k * 47) % 120, 20, "#B4BDBB", 0, 4) for k in range(5))))
    c.item(sh, rect(-340, -30, 680, 62, RED, 4, 5) + T("20", -298, 14, 40, WHITE) + f'<g transform="translate(-220 1)">{logo("manutd", 0, 0, 52)}</g>' + T("MAN UNITED", 40, 16, 44, WHITE), 1480, 610, 1, tl, "pop", sfx="thud")
    bk, fr = sofa(500, 1090, 720)
    sh.add(bk)
    g = char(c, sh, 290, 1090, 1.15, GRANDAD, 1, "rest", "flat", t0, t1, 35)
    d = char(c, sh, 500, 1090, 1.2, DAD, 1, "rest", "flat", t0, t1, 36)
    k_ = char(c, sh, 700, 1065, .85, KID, 1, "rest", "flat", t0, t1, 37)
    sh.add(fr)
    for q in (g, d, k_):
        q.look_at(t0 + .3, .9, -.3)
    d.feel(tl, "worried"); g.feel(tl + .1, "sad").shake_head(th); k_.feel(th, "sad")
    h = char(c, sh, 1000, 1060, 1.1, HOST, 0, "rest", "smile", t0, t1, 38)
    h.enter(tt - .5, "right", .5, 1000)
    h.pose(tt + .1, "wave").wave(tt + .3, 4).mouth(tt, "grin")
