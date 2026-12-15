"""Scenes for the Serie A pilot. Each `name(c, sh, t0, t1)` draws one shot; anchors are narration words."""
from channels.paper_explainer import props as p
from channels.paper_explainer.geo import project
from channels.paper_explainer.rig import Char

INK, INK2, CREAM, MUSTARD, MONEY, BRICK, SKY, WOOD = p.INK, p.INK2, p.CREAM, p.MUSTARD, p.MONEY, p.BRICK, p.SKY, p.WOOD
GROUND = 960

# recurring cast (looks only; each shot makes its own instance)
HOST = dict(hair="quiff", glasses=True, shirt=MUSTARD, collar=INK)
LEAGUE = dict(hair="bald", hair_color=INK2, shirt=CREAM, jacket=INK, tie=MONEY, glasses=True, mustache=True)
MILAN = dict(hair="short", shirt=BRICK, pattern="stripes", pattern_color=INK)
COMO = dict(hair="curly", shirt=SKY)
INTER = dict(hair="side", shirt=SKY, pattern="stripes", pattern_color=INK)
ANGRY = dict(brows="angry")
INVESTOR = dict(hair="slick", shirt=CREAM, jacket=INK2, tie=BRICK, sunglasses=True)


def W(c, phrase, t0, end=False):
    return c.T(phrase, after=max(0, t0 - 0.05), end=end)


def label(c, sh, t, txt, x, y, style="tag", size=58, **kw):
    return c.text(sh, t, txt, x, y, size, style=style, **kw)


# ---------------------------------------------------------------- 0.0 "In 2025, Italian football"
def year_2025(c, sh, t0, t1):
    c.item(sh, p.calendar("YEAR", "2025", 420, 400), 520, 540, 1.0, t0 + 0.05, "drop")
    ball = c.item(sh, p.football(70), 0, 0, 1, None)
    # ball rolls in from the right and stops beside the calendar with a small flag
    sh.svg[-1] = f'<g transform="translate(1180 800)"><g id="{ball}" transform="translate(900 0) rotate(0)">{p.football(70)}</g></g>'
    tb = W(c, "Italian", t0)
    c.tween(ball, tb, 0.8, "translate(900 0) rotate(0)", "translate(0 0) rotate(-720)", "power2.out")
    c.sfx_at(tb, "whoosh")
    c.item(sh, f'<line x1="0" y1="0" x2="0" y2="-150" {p.S}/><g transform="translate(78 -110)">{p.flag_it(150, 96)}</g>',
           1290, 800, 1, tb + 0.6, "pop")
    label(c, sh, tb + 0.15, "ITALIAN FOOTBALL", 1320, 400, "plain", 84)


# ---------------------------------------------------------------- 2.5 "came up with a rather unusual idea"
def league_idea(c, sh, t0, t1):
    boss = Char(c, 960, GROUND, 1.45, face=0, pose="think", mouth="flat", **LEAGUE)
    sh.add(boss.svg())
    boss.alive(t0, t1, 1)
    label(c, sh, t0 + 0.15, "SERIE A", 520, 420, "tag", 72, rot=-4)
    ti = W(c, "idea", t0)
    c.item(sh, p.bulb(), 960, 215, 0.95, ti - 0.05, "pop", sfx="ding")
    boss.pose(ti, "fistup").mouth(ti, "grin").jump(ti + 0.05, 30)
    label(c, sh, W(c, "unusual", t0), "UNUSUAL…", 1440, 520, "plain", 70, rot=-6)


# ---------------------------------------------------------------- 4.8 "for a match between AC Milan and Como"
def milan_v_como(c, sh, t0, t1):
    m = Char(c, 560, GROUND, 1.35, face=1, pose="hips", number="9", **MILAN)
    k = Char(c, 1360, GROUND, 1.35, face=-1, pose="hips", number="10", **COMO)
    sh.add(m.svg()).add(k.svg())
    m.enter(t0 + 0.02, "left", 0.45)
    k.enter(t0 + 0.12, "right", 0.45)
    m.alive(t0, t1, 2)
    k.alive(t0, t1, 3)
    c.item(sh, p.vs_badge(80), 960, 470, 1, W(c, "match", t0), "pop")
    tm = W(c, "AC Milan", t0)
    label(c, sh, tm, "AC MILAN", 560, 210, "red", 60)
    m.pose(tm, "fistup").mouth(tm, "grin")
    tc = W(c, "Como.", t0)
    label(c, sh, tc, "COMO", 1360, 210, "tag", 60)
    k.pose(tc, "fistup").mouth(tc, "grin")


# ---------------------------------------------------------------- 7.9 "Milan and Como are separated by less than an hour's drive"
def hour_drive(c, sh, t0, t1):
    road = "M330 780 C520 640 600 900 820 800 S1150 560 1300 690 S1500 720 1560 600"
    L = 1700
    sh.add(p.road(road, L, "rd"))
    c.draw_on("#rd", t0 + 0.1, 1.4, L, sfx="scribble")
    c.item(sh, p.duomo(330), 330, 720, 1, t0 + 0.02, "pop")
    label(c, sh, W(c, "Milan", t0) + 0.05, "MILAN", 330, 840, "plain", 56)
    tc = W(c, "Como", t0)
    c.item(sh, p.lake_town(380), 1560, 580, 1, tc, "pop")
    label(c, sh, tc + 0.1, "COMO", 1560, 680, "plain", 56)
    # car drives along the road (sampled points of the same curve, approximated by keyframes)
    car = c.uid("car")
    pts = [(330, 780), (520, 720), (700, 840), (900, 760), (1100, 640), (1300, 690), (1450, 690), (1560, 600)]
    sh.add(f'<g id="{car}" transform="translate(330 780) scale(0.42)">{p.car(MUSTARD)}</g>')
    td = W(c, "separated", t0)
    seg = (t1 - 0.3 - td) / (len(pts) - 1)
    for a, b in zip(pts, pts[1:]):
        c.tw(f'tl.fromTo("#{car}",{{attr:{{transform:"translate({a[0]} {a[1]}) scale(0.42)"}}}},'
             f'{{attr:{{transform:"translate({b[0]} {b[1]}) scale(0.42)"}},duration:{seg:.3f},ease:"none",immediateRender:false}},{td:.3f});')
        td += seg
    c.mark(W(c, "separated", t0))
    th = W(c, "less than", t0)
    c.item(sh, p.clock(80), 960, 330, 1, th, "pop")
    c.tween(c.uid("noop"), th, 0.1, "", "") if False else None
    label(c, sh, th + 0.25, "&lt; 1 HOUR", 960, 470, "pill", 64)


# ---------------------------------------------------------------- 12.3 "so you'd imagine finding somewhere to play"
def host_thinks(c, sh, t0, t1):
    h = Char(c, 560, GROUND, 1.5, face=1, pose="think", mouth="flat", **HOST)
    sh.add(h.svg())
    h.alive(t0, t1, 4)
    h.enter(t0 + 0.02, "pop", 0.35)
    # thought bubble with stadiums
    bub = (f'<ellipse cx="0" cy="0" rx="430" ry="230" fill="{CREAM}" {p.S} stroke-width="8"/>'
           f'<circle cx="-380" cy="230" r="34" fill="{CREAM}" {p.S}/><circle cx="-450" cy="300" r="20" fill="{CREAM}" {p.S}/>')
    c.item(sh, bub, 1220, 400, 1, t0 + 0.35, "pop")
    ts = W(c, "somewhere", t0)
    for k, (x, y) in enumerate(((1000, 440), (1230, 360), (1450, 440))):
        c.item(sh, p.stadium(640, lights=False), x, y + 60, 0.3, ts + k * 0.18, "pop")


# ---------------------------------------------------------------- 14.7 "wouldn't be particularly difficult"
def host_shrug(c, sh, t0, t1):
    h = Char(c, 960, 1240, 2.4, face=0, pose="rest", mouth="smile", brows="up", **HOST)
    sh.add(h.svg())
    h.alive(t0, t1, 5)
    tp = W(c, "particularly", t0)
    h.pose(tp - 0.2, "shrug", 0.3).mouth(tp - 0.2, "grin")
    label(c, sh, tp + 0.1, "EASY, RIGHT?", 1520, 330, "card", 72, rot=4)


# ---------------------------------------------------------------- 17.4 "The venue Serie A proposed was in Perth."
def venue_letter(c, sh, t0, t1):
    c.item(sh, p.letter(("VENUE:",)), 960, 540, 1.6, t0 + 0.05, "right")
    tp = W(c, "Perth.", t0)
    label(c, sh, tp, "PERTH", 860, 720, "plain", 150, sfx="stamp")
    c.item(sh, f'<circle r="95" fill="none" stroke="{BRICK}" stroke-width="12"/>' + p._t("SERIE A", 0, 14, 40, BRICK)
           + f'<circle r="76" fill="none" stroke="{BRICK}" stroke-width="5"/>', 1330, 690, 1, W(c, "proposed", t0), "stamp", rot=-14)


# ---------------------------------------------------------------- 20.8 "Not Perth in Scotland."
def perth_scotland(c, sh, t0, t1):
    g = project({"projection": "mercator", "fit": {"countries": ["United Kingdom"], "pad": 90, "dx": -260},
                 "countries": ["United Kingdom", "Ireland"], "points": {"perth": [-3.43, 56.395]}})
    sh.add(f'<path d="{g["paths"]["Ireland"]}" fill="#E4D8B8" stroke="{INK2}" stroke-width="4" stroke-linejoin="round"/>'
           f'<path d="{g["paths"]["United Kingdom"]}" fill="#E4D8B8" {p.S} stroke-width="5"/>')
    x, y = g["points"]["perth"]
    c.item(sh, p.pin(SKY), x, y, 0.9, t0 + 0.12, "drop")
    label(c, sh, W(c, "Scotland.", t0) - 0.1, "PERTH, SCOTLAND", 1330, 420, "card", 64)
    c.item(sh, p.stamp_x(120), x, y - 70, 1, W(c, "Scotland.", t0) + 0.35, "stamp")


# ---------------------------------------------------------------- 22.5 "Perth in Australia."
def perth_australia(c, sh, t0, t1):
    g = project({"projection": "naturalEarth", "rotate": [-60, 0], "fit": {"points": [[-12, 62], [158, -45]], "pad": 70},
                 "land": True, "countries": ["Italy", "Australia"],
                 "points": {"milan": [9.19, 45.464], "perth": [115.86, -31.95]},
                 "arcs": {"mp": [[9.19, 45.464], [115.86, -31.95]]}})
    sh.add(f'<path d="{g["paths"]["__land"]}" fill="#E4D8B8" stroke="{INK2}" stroke-width="2.5" stroke-linejoin="round"/>'
           f'<path d="{g["paths"]["Italy"]}" fill="{MONEY}" {p.S} stroke-width="3"/>'
           f'<path d="{g["paths"]["Australia"]}" fill="{MUSTARD}" {p.S} stroke-width="3"/>')
    L = 2600
    sh.add(f'<path id="arc1" d="{g["lines"]["mp"]}" fill="none" stroke="{BRICK}" stroke-width="9" stroke-linecap="round" '
           f'stroke-dasharray="14 18" />'
           f'<mask id="arcm"><path id="arc1m" d="{g["lines"]["mp"]}" fill="none" stroke="white" stroke-width="20" stroke-dasharray="{L}" stroke-dashoffset="{L}"/></mask>')
    # dashed line revealed by a mask path that draws on
    sh.svg[-1] = (f'<mask id="arcm" maskUnits="userSpaceOnUse" x="0" y="0" width="1920" height="1080">'
                  f'<path id="arc1m" d="{g["lines"]["mp"]}" fill="none" stroke="white" stroke-width="24" stroke-dasharray="{L}" stroke-dashoffset="{L}"/></mask>'
                  f'<path d="{g["lines"]["mp"]}" fill="none" stroke="{BRICK}" stroke-width="9" stroke-linecap="round" stroke-dasharray="1 22" mask="url(#arcm)"/>')
    ta = t0 + 0.05
    da = W(c, "Australia.", t0) - ta + 0.1
    c.draw_on("#arc1m", ta, da, L, sfx="whoosh")
    mx, my = g["points"]["milan"]
    c.item(sh, p.pin(BRICK, 0.6), mx, my, 1, t0 + 0.02, "pop", sfx=None)
    # plane follows the arc
    pts = g["samples"]["mp"]
    pl = c.uid("pl")
    import math
    sh.add(f'<g id="{pl}" transform="translate({pts[0][0]} {pts[0][1]}) rotate(0) scale(0.5)">{p.plane()}</g>')
    n = len(pts) - 1
    seg = da / n
    for k in range(n):
        a, b = pts[k], pts[k + 1]
        ang = math.degrees(math.atan2(b[1] - a[1], b[0] - a[0]))
        c.tw(f'tl.fromTo("#{pl}",{{attr:{{transform:"translate({a[0]} {a[1]}) rotate({ang:.1f}) scale(0.5)"}}}},'
             f'{{attr:{{transform:"translate({b[0]} {b[1]}) rotate({ang:.1f}) scale(0.5)"}},duration:{seg:.4f},ease:"none",immediateRender:false}},{ta + k * seg:.4f});')
    px, py = g["points"]["perth"]
    tA = W(c, "Australia.", t0)
    c.item(sh, p.pin(SKY, 0.8), px, py, 1, tA - 0.05, "pop")
    label(c, sh, tA - 0.1, "PERTH, AUSTRALIA", 1500, 140, "card", 60)
    label(c, sh, t0 + 0.6, f"{round(g['km']['mp'], -2):,} KM".replace(".0", ""), 1180, 300, "pill", 58, rot=-4)


# ---------------------------------------------------------------- 24.2 "And this wasn't supposed to be a friendly."
def not_friendly(c, sh, t0, t1):
    m = Char(c, 820, GROUND, 1.35, face=1, pose="rest", **MILAN)
    k = Char(c, 1100, GROUND, 1.35, face=-1, pose="rest", **COMO)
    sh.add(m.svg()).add(k.svg())
    m.alive(t0, t1, 6)
    k.alive(t0, t1, 7)
    m.pose(t0 + 0.15, "shake").mouth(t0 + 0.15, "grin")
    k.pose(t0 + 0.15, "shakeL").mouth(t0 + 0.15, "grin")
    tf = W(c, "friendly.", t0)
    label(c, sh, W(c, "supposed", t0) - 0.3, "FRIENDLY", 960, 260, "card", 96)
    c.strike(sh, tf + 0.1, 960, 262, 520)
    m.pose(tf + 0.35, "hips").mouth(tf + 0.35, "flat")
    k.pose(tf + 0.35, "hips").mouth(tf + 0.35, "flat")


# ---------------------------------------------------------------- 26.7 "There were actual Serie A points at stake."
def points(c, sh, t0, t1):
    rows = [("1", "MILAN", "?", BRICK), ("2", "COMO", "?", SKY), ("3", "…", "", CREAM)]
    c.item(sh, p.table(rows, hl=[0, 1], w=700), 800, 560, 1.25, t0 + 0.05, "up")
    tp = W(c, "points", t0)
    c.item(sh, p.euro_coin(60).replace("€", "3"), 1460, 470, 1.6, tp, "drop", sfx="coin")
    label(c, sh, tp + 0.25, "REAL POINTS", 1460, 700, "pill", 62, rot=-3)


# ---------------------------------------------------------------- 29.7 "Partly, that was because San Siro was hosting the 2026"
def san_siro(c, sh, t0, t1):
    c.item(sh, p.stadium(1100, roof=INK, towers=True), 960, 860, 1, t0 + 0.05, "grow")
    label(c, sh, W(c, "San Siro", t0), "SAN SIRO", 960, 200, "tag", 80)
    th = W(c, "hosting", t0)
    c.item(sh, p.calendar("FEB", "2026", 240, 230, MONEY), 1640, 300, 1, th + 0.3, "pop")


# ---------------------------------------------------------------- 33.0 "Winter Olympics opening ceremony that weekend."
def olympics(c, sh, t0, t1):
    c.item(sh, p.stadium(900, roof=INK, towers=True, lights=False), 960, 930, 1, None)
    # snow falling
    import random
    r = random.Random(5)
    for k in range(16):
        x = r.uniform(120, 1800)
        y0 = r.uniform(-200, 300)
        i = c.uid("sn")
        sh.add(f'<g id="{i}" transform="translate({x:.0f} {y0:.0f}) rotate(0) scale({r.uniform(.35, .7):.2f})">{p.snowflake(40, INK2)}</g>')
        s = float(sh.svg[-1].split("scale(")[1].split(")")[0])
        c.tw(f'tl.fromTo("#{i}",{{attr:{{transform:"translate({x:.0f} {y0:.0f}) rotate(0) scale({s})"}}}},'
             f'{{attr:{{transform:"translate({x + r.uniform(-60, 60):.0f} {y0 + 700:.0f}) rotate(120) scale({s})"}},duration:{t1 - t0:.2f},ease:"none",immediateRender:false}},{t0:.3f});')
    label(c, sh, t0 + 0.05, "WINTER OLYMPICS", 960, 150, "tag", 76)
    c.item(sh, p.torch(), 300, 560, 1.2, W(c, "opening", t0) - 0.1, "up")
    tc = W(c, "ceremony", t0)
    for k, (x, y, col) in enumerate(((760, 330, MUSTARD), (1180, 290, BRICK), (980, 430, SKY), (1500, 380, MONEY))):
        c.item(sh, p.firework(110, col), x, y, 1, tc + k * 0.17, "pop", sfx="pop")
    tw = W(c, "weekend.", t0)
    c.item(sh, p.football(56), 1640, 640, 1, tw - 0.35, "pop")
    c.item(sh, p.stamp_x(70), 1640, 640, 1, tw + 0.05, "stamp")


# ---------------------------------------------------------------- 36.9 "But it also suited a league"
def league_ambition(c, sh, t0, t1):
    boss = Char(c, 960, 1010, 1.75, face=0, pose="rest", mouth="smile", **LEAGUE)
    sh.add(boss.svg())
    boss.alive(t0, t1, 8)
    ts = W(c, "suited", t0)
    boss.pose(ts, "hips").mouth(ts, "grin")
    label(c, sh, t0 + 0.1, "SERIE A", 1450, 380, "tag", 72, rot=4)
    c.item(sh, p.sparkle_star(34), 700, 300, 1, ts + 0.1, "pop", sfx="sparkle")
    c.item(sh, p.sparkle_star(24), 1170, 280, 1, ts + 0.2, "pop", sfx=None)


# ---------------------------------------------------------------- 39.1 "badly wanted to be seen around the world."
def seen_world(c, sh, t0, t1):
    g = project({"projection": "orthographic", "rotate": [-20, -30], "scale": 300, "translate": [0, 0],
                 "land": True, "sphere": True, "graticule": True, "clipAngle": 90})
    globe = (f'<path d="{g["paths"]["__sphere"]}" fill="{SKY}" {p.S} stroke-width="8"/>'
             f'<path d="{g["paths"]["__grat"]}" fill="none" stroke="{CREAM}" stroke-width="2" opacity=".35"/>'
             f'<path d="{g["paths"]["__land"]}" fill="{MONEY}" stroke="{INK}" stroke-width="3" stroke-linejoin="round"/>')
    gi = c.item(sh, globe, 960, 560, 1, t0 + 0.02, "grow")
    c.tween(gi, t0 + 0.6, t1 - t0, "translate(0 0) scale(1)", "translate(0 0) scale(1.04)", "none")
    tv_inner = p.pitch_mini(196, 118)
    for k, (word, x, y, rot) in enumerate((("seen", 450, 300, -8), ("around", 1470, 300, 7), ("world.", 1500, 800, -5), ("world.", 420, 800, 6))):
        t = W(c, word, t0) + (0.2 if k == 3 else 0)
        c.item(sh, p.tv(260, 170, SKY, tv_inner), x, y, 0.95, t, "pop", rot=rot)


# ---------------------------------------------------------------- 41.8 "The match fell through in December 2025."
def fell_through(c, sh, t0, t1):
    c.item(sh, p.poster("MILAN v COMO", "PERTH", id_="pst"), 900, 540, 1.2, t0 + 0.05, "pop")
    tf = W(c, "fell", t0)
    c.tw(f'tl.fromTo("#pst-L",{{attr:{{transform:"translate(0 0) rotate(0)"}}}},{{attr:{{transform:"translate(-90 120) rotate(-14)"}},duration:0.5,ease:"power2.out",immediateRender:false}},{tf:.3f});'
         f'tl.fromTo("#pst-R",{{attr:{{transform:"translate(0 0) rotate(0)"}}}},{{attr:{{transform:"translate(90 140) rotate(12)"}},duration:0.5,ease:"power2.out",immediateRender:false}},{tf:.3f});')
    c.sfx_at(tf, "tear")
    td = W(c, "December", t0)
    c.item(sh, p.calendar("DEC", "2025", 260, 250), 1560, 360, 1, td, "pop")
    label(c, sh, td + 0.3, "CANCELLED", 960, 180, "red", 70, rot=-5, sfx="stamp")


# ---------------------------------------------------------------- 44.9 "But the following year, an American investment firm reportedly offered"
def investor(c, sh, t0, t1):
    cal = c.item(sh, p.calendar("YEAR", "2025", 300, 290), 330, 330, 1, t0 + 0.02, "pop")
    ty = W(c, "following", t0)
    cal2 = c.item(sh, p.calendar("YEAR", "2026", 300, 290, MONEY), 330, 330, 1, None)
    c.show(cal2, ty + 0.15, 0.08)
    c.sfx_at(ty + 0.15, "click")
    inv = Char(c, 2300, GROUND, 1.45, face=-1, pose="rest", mouth="grin", **INVESTOR)
    sh.add(inv.svg())
    ta = W(c, "an American", t0)
    inv.walk(ta - 0.1, ta + 1.0, 1220)
    inv.alive(ta, t1, 9)
    c.sfx_at(ta, "whoosh")
    label(c, sh, W(c, "investment", t0), "US INVESTMENT FIRM", 1220, 150, "tag", 56)
    c.item(sh, p.briefcase(WOOD), 1500, 930, 0.7, W(c, "firm", t0), "drop")
    to = W(c, "offered", t0)
    inv.pose(to - 0.1, "holdup")
    c.item(sh, p.money_bag("€"), 1440, 330, 0.75, to + 0.05, "pop", sfx="coin")


# ---------------------------------------------------------------- 49.2 "€320 million"
def big_money(c, sh, t0, t1):
    label(c, sh, t0 + 0.1, "€320 MILLION", 960, 330, "plain", 190, spacing=-0.01)
    for k, x in enumerate((420, 720, 1200, 1500)):
        c.item(sh, p.cash_stack(5 + k % 2 * 2, 240), x, 930, 1.05, t0 + 0.35 + k * 0.12, "up", sfx="pop")
    for k, x in enumerate((560, 960, 1360, 860, 1100)):
        c.item(sh, p.euro_coin(46), x, 700 - (k % 2) * 40, 1, t0 + 0.9 + k * 0.15, "drop", sfx="coin")


# ---------------------------------------------------------------- 51.6 "for roughly a tenth of a new company"
def tenth(c, sh, t0, t1):
    pid = c.item(sh, p.pie(0.1, 230, MUSTARD, INK2, slot="#E6DBBE"), 760, 560, 1, t0 + 0.05, "grow")
    tt = W(c, "tenth", t0)
    # the slice pulls out of the pie
    sl = c.uid("sl")
    import math
    a = math.radians(18)
    sh.add(f'<g transform="translate(760 560)"><g id="{sl}" transform="translate(0 0)">'
           f'<path d="M0 0 L0 -230 A230 230 0 0 1 {230 * math.sin(math.radians(36)):.1f} {-230 * math.cos(math.radians(36)):.1f} Z" fill="{MUSTARD}" {p.S}/></g></g>')
    c.tween(sl, tt, 0.4, "translate(0 0)", f"translate({math.sin(a) * 90:.0f} {-math.cos(a) * 90:.0f})", "back.out(2)")
    c.sfx_at(tt, "pop")
    label(c, sh, tt + 0.1, "10%", 1080, 230, "pill", 96)
    tn = W(c, "new company", t0)
    comp = (f'<rect x="-150" y="-220" width="300" height="220" rx="10" fill="{CREAM}" {p.S}/>'
            + "".join(f'<rect x="{x}" y="{y}" width="46" height="40" rx="6" fill="{SKY}" {p.S} stroke-width="4"/>'
                      for x in (-110, -23, 64) for y in (-190, -130)) +
            f'<rect x="-30" y="-64" width="60" height="64" fill="{INK2}" {p.S} stroke-width="4"/>')
    c.item(sh, comp, 1470, 800, 1.1, tn, "up")
    label(c, sh, tn + 0.3, "NEW COMPANY", 1470, 880, "tag", 50)


# ---------------------------------------------------------------- 54.2 "built around Serie A's international rights."
def intl_rights(c, sh, t0, t1):
    c.item(sh, p.tv(620, 400, SKY, p.pitch_mini(540, 320)), 960, 500, 1, t0 + 0.05, "pop")
    label(c, sh, W(c, "Serie A's", t0), "SERIE A", 960, 210, "tag", 56)
    ti = W(c, "international", t0)
    for k, (x, y) in enumerate(((380, 380), (1540, 380), (420, 760), (1500, 760))):
        g = project({"projection": "orthographic", "rotate": [-(k * 90 - 20), -20], "scale": 70, "translate": [0, 0],
                     "land": True, "sphere": True})
        mini = (f'<path d="{g["paths"]["__sphere"]}" fill="{SKY}" {p.S} stroke-width="5"/>'
                f'<path d="{g["paths"]["__land"]}" fill="{MONEY}" stroke="{INK}" stroke-width="2"/>')
        c.item(sh, mini, x, y, 1, ti + k * 0.12, "pop")
    label(c, sh, W(c, "rights.", t0), "INTERNATIONAL RIGHTS", 960, 880, "pill", 64)


# ---------------------------------------------------------------- 57.5 "And two of Italy's fiercest rivals"
def rivals(c, sh, t0, t1):
    m = Char(c, 620, GROUND, 1.4, face=1, pose="rest", brows="angry", **MILAN)
    i = Char(c, 1300, GROUND, 1.4, face=-1, pose="rest", brows="angry", **INTER)
    sh.add(m.svg()).add(i.svg())
    m.enter(t0 + 0.02, "left", 0.4)
    i.enter(t0 + 0.1, "right", 0.4)
    m.alive(t0, t1, 10)
    i.alive(t0, t1, 11)
    tf = W(c, "fiercest", t0)
    for ch in (m, i):
        ch.pose(tf, "angry").mouth(tf, "frown")
    c.item(sh, p.bolt(MUSTARD, 1.0), 960, 470, 1, tf + 0.1, "pop", sfx="thud")
    label(c, sh, W(c, "rivals", t0), "RIVALS", 960, 180, "red", 84)
    label(c, sh, t0 + 0.3, "MILAN", 620, 330, "plain", 46)
    label(c, sh, t0 + 0.4, "INTER", 1300, 330, "plain", 46)


# ---------------------------------------------------------------- 60.2 "unveiled plans to build an enormous"
def blueprint(c, sh, t0, t1):
    bp = c.item(sh, p.blueprint(1100, 640), 960, 540, 1, None)
    c.tween(bp, t0 + 0.02, 0.45, "translate(0 0) scale(0.001)", "translate(0 0) scale(1)", "back.out(1.4)")
    c.sfx_at(t0 + 0.05, "whoosh")
    L = 3000
    sh.add(f'<g transform="translate(960 540)">{p.stadium_plan(820, "plan1", L)}</g>')
    tb = W(c, "build", t0)
    c.draw_on("#plan1", tb - 0.3, 1.1, L, sfx="scribble")
    label(c, sh, W(c, "plans", t0), "THE PLAN", 960, 150, "tag", 60)
    label(c, sh, W(c, "enormous", t0), "ENORMOUS", 1460, 900, "pill", 70, rot=-5)


# ---------------------------------------------------------------- 62.5 "new stadium together."
def together(c, sh, t0, t1):
    c.item(sh, p.stadium(1000, roof=INK2, towers=False), 960, 720, 1, t0 + 0.02, "grow")
    m = Char(c, 820, 1010, 1.05, face=1, pose="rest", mouth="smile", **MILAN)
    i = Char(c, 1100, 1010, 1.05, face=-1, pose="rest", mouth="smile", **INTER)
    sh.add(m.svg()).add(i.svg())
    m.alive(t0, t1, 12)
    i.alive(t0, t1, 13)
    tt = W(c, "together.", t0)
    m.pose(tt, "shake").mouth(tt, "grin")
    i.pose(tt, "shakeL").mouth(tt, "grin")
    c.item(sh, p.handshake_burst(), 960, 700, 1, tt + 0.15, "pop", sfx="sparkle")
    label(c, sh, tt + 0.05, "TOGETHER", 960, 150, "card", 80)


# ---------------------------------------------------------------- 64.5 "Something rather interesting is happening in Italian football."
def something_interesting(c, sh, t0, t1):
    g = project({"projection": "mercator", "fit": {"countries": ["Italy"], "pad": 60, "dx": 330},
                 "countries": ["Italy"], "points": {"milan": [9.19, 45.464], "rome": [12.5, 41.9]}})
    it = c.item(sh, f'<path d="{g["paths"]["Italy"]}" fill="{MONEY}" {p.S} stroke-width="5"/>', 0, 0, 1, t0 + 0.05, "fade", d=0.3)
    h = Char(c, 520, GROUND, 1.55, face=1, pose="rest", mouth="smile", **HOST)
    sh.add(h.svg())
    h.enter(t0 + 0.05, "left", 0.45)
    h.alive(t0, t1, 14)
    ti = W(c, "interesting", t0)
    h.pose(ti - 0.1, "point").mouth(ti - 0.1, "o")
    mx, my = g["points"]["milan"]
    mg = c.item(sh, p.magnifier(110), mx - 40, my + 80, 1, ti, "pop")
    th = W(c, "happening", t0)
    c.tween(mg, th, 1.3, "translate(0 0) scale(1)", f"translate({g['points']['rome'][0] - mx + 40:.0f} {g['points']['rome'][1] - my:.0f}) scale(1)", "power2.inOut")
    c.sfx_at(th, "whoosh")
    tf = W(c, "football.", t0)
    c.item(sh, p.question(170), 1720, 240, 1, tf - 0.2, "pop", sfx="ding")
    h.pose(tf, "think").mouth(tf, "smile")
