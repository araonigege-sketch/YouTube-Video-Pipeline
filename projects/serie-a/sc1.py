"""Serie A pilot v2: staged as a short animated film. Every beat happens somewhere (a boardroom, a Milan street,
a Perth pitch, a living room in Tokyo) and someone does something, so the story reads with the sound off.

Each `name(c, sh, t0, t1)` draws one shot; anchors are narration words (already in video time)."""
import math
import random

from channels.paper_explainer import cast as C
from channels.paper_explainer import props as p
from channels.paper_explainer import sets as X
from channels.paper_explainer.geo import project
from channels.paper_explainer.rig import Char

INK, INK2, CREAM, MUSTARD, MONEY, BRICK, SKY, WOOD = p.INK, p.INK2, p.CREAM, p.MUSTARD, p.MONEY, p.BRICK, p.SKY, p.WOOD
WHITE = X.WHITE
LOGO = {k: C.crest(k) for k in ("milan", "inter", "como", "seriea")}
from common import PRESIDENT as _P  # noqa

# recurring cast
PRESIDENT = dict(hair="bald", hair_color=INK2, glasses=True, mustache=True, **C.executive("charcoal", tie=MONEY, pin="#3D6C9A"))
BOARD_A = dict(hair="side", **C.executive("navy", tie=BRICK))
BOARD_B = dict(hair="long", hair_color="#5A4632", **C.executive("grey", tie=None, pocket=None))
HOST = C.host()


def W(c, phrase, t0, end=False):
    return c.T(phrase, after=max(0, t0 - 0.05), end=end)


def label(c, sh, t, txt, x, y, style="tag", size=54, **kw):
    return c.text(sh, t, txt, x, y, size, style=style, **kw)


def seated(c, sh, x, look, face=0, s=1.12, y=990, pose="rest", mouth="smile", t0=0, t1=0, seed=0):
    ch = Char(c, x, y, s, face=face, pose=pose, mouth=mouth, **look)
    sh.add(X.chair_back(x, y - 470 * s, "#5B4636"))
    sh.add(ch.svg())
    ch.alive(t0, t1, seed)
    return ch


def board_room(c, sh, t0, t1, screen="", seats=True, president_seated=True):
    back, front = X.boardroom(screen)
    sh.add(back)
    cast = {}
    if seats:
        cast["a"] = seated(c, sh, 560, BOARD_A, face=1, t0=t0, t1=t1, seed=1)
        cast["b"] = seated(c, sh, 1360, BOARD_B, face=-1, t0=t0, t1=t1, seed=2)
    if president_seated:
        cast["p"] = seated(c, sh, 960, PRESIDENT, face=0, s=1.2, t0=t0, t1=t1, seed=3)
    return cast, front


# ================================================================ 0.0 "In 2025, Italian football"
def boardroom_open(c, sh, t0, t1):
    screen = X.logo(LOGO["seriea"], 0, 0, 230)
    cast, front = board_room(c, sh, t0, t1, screen)
    sh.add(front + X.paper_stack(700, 712) + X.paper_stack(1240, 712))
    c.handwrite(sh, t0 + 0.35, "Milan, 2025", 130, 96, 78, INK, sfx=None)
    label(c, sh, W(c, "Italian", t0), "LEGA SERIE A", 1320, 545, "tag", 40)


# ================================================================ 2.5 "came up with a rather unusual idea"
def unusual_idea(c, sh, t0, t1):
    screen = X.logo(LOGO["seriea"], 0, 0, 230)
    cast, front = board_room(c, sh, t0, t1, screen, president_seated=False)
    pres = Char(c, 960, 990, 1.2, face=0, pose="rest", mouth="flat", **PRESIDENT)
    sh.add(X.chair_back(960, 990 - 470 * 1.2, "#5B4636"))
    sh.add(pres.svg())
    pres.alive(t0, t1, 4)
    sh.add(front + X.paper_stack(700, 712))
    # he rises from his chair, finger up
    pres.move(t0 + 0.1, 0.45, y=880, ease="power2.out")
    ti = W(c, "idea", t0)
    pres.pose(ti - 0.25, "fistup").mouth(ti - 0.25, "grin")
    c.item(sh, p.bulb(), 1080, 300, 0.62, ti - 0.1, "pop", sfx="ding")
    # the board turn to him, eyebrows up
    tu = W(c, "unusual", t0)
    for ch in (cast["a"], cast["b"]):
        ch.mouth(tu, "o")
        ch.nod(tu, 1, 5)


# ================================================================ 4.8 "for a match between AC Milan and Como"
def fixture_screen(c, sh, t0, t1):
    # closer on the wall screen: the fixture card
    sh.add(f'<rect x="0" y="0" width="1920" height="1080" fill="{X.WALL}"/>'
           f'<rect x="250" y="110" width="1420" height="800" rx="26" fill="#22282C" {p.S}/>'
           f'<rect x="280" y="140" width="1360" height="740" rx="14" fill="{CREAM}"/>')
    c.item(sh, X.logo(LOGO["seriea"], 0, 0, 120), 960, 250, 1, t0 + 0.05, "fade")
    label(c, sh, t0 + 0.2, "MATCHDAY", 960, 360, "plain", 44, color=INK2)
    tm = W(c, "AC Milan", t0)
    c.item(sh, X.logo(LOGO["milan"], 0, 0, 300), 620, 600, 1, tm - 0.15, "pop")
    label(c, sh, tm, "AC MILAN", 620, 810, "plain", 56)
    c.item(sh, p.vs_badge(64), 960, 600, 1, tm + 0.25, "pop")
    tc = W(c, "Como.", t0)
    c.item(sh, X.logo(LOGO["como"], 0, 0, 290), 1300, 600, 1, tc - 0.15, "pop")
    label(c, sh, tc, "COMO", 1300, 810, "plain", 56)
    # the president's pointing hand enters from the left edge
    sh.add(f'<rect x="0" y="930" width="1920" height="150" fill="{X.FLOOR}"/>')
    pres = Char(c, 150, 1050, 0.95, face=1, pose="point", mouth="grin", **PRESIDENT)
    sh.add(pres.svg())
    pres.enter(t0 + 0.15, "left", 0.5, dist=500)


# ================================================================ 7.9 "Milan and Como are separated by less than an hour's drive"
def hour_drive(c, sh, t0, t1):
    road = "M330 780 C520 640 600 900 820 800 S1150 560 1300 690 S1500 720 1560 600"
    L = 1700
    sh.add(p.road(road, L, "rd"))
    c.draw_on("#rd", t0 + 0.1, 1.4, L)
    c.item(sh, p.duomo(330), 330, 720, 1, t0 + 0.02, "pop")
    label(c, sh, W(c, "Milan", t0) + 0.05, "MILAN", 330, 840, "plain", 52)
    c.item(sh, X.logo(LOGO["milan"], 0, 0, 90), 150, 560, 1, W(c, "Milan", t0) + 0.1, "pop")
    tc = W(c, "Como", t0)
    c.item(sh, p.lake_town(380), 1560, 580, 1, tc, "pop")
    label(c, sh, tc + 0.1, "COMO", 1560, 680, "plain", 52)
    c.item(sh, X.logo(LOGO["como"], 0, 0, 90), 1760, 380, 1, tc + 0.15, "pop")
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
    c.item(sh, p.clock(70), 820, 330, 1, th - 0.1, "pop")
    c.handwrite(sh, th + 0.1, "< 1 hour", 920, 360, 100, BRICK, d=0.7)


# ================================================================ 12.3 "so you'd imagine finding somewhere to play"
def signposts(c, sh, t0, t1):
    sh.add(X.street())
    host = Char(c, -200, 1000, 1.3, face=1, pose="rest", mouth="smile", **HOST)
    sh.add(host.svg())
    host.walk(t0 + 0.02, t0 + 0.9, 560)
    host.alive(t0, t1, 5)
    arrows = X.signpost(1180, 1000, [("SAN SIRO", 1, "#2E4766"), ("STADIO SINIGAGLIA", -1, "#3D6C9A"), ("COMO  45 KM", 1, MONEY)])
    sh.add(f'<rect x="1171" y="440" width="18" height="560" rx="6" fill="{INK2}" {p.S}/>')
    ts = W(c, "somewhere", t0)
    for k, a in enumerate(arrows[1:]):
        c.item(sh, a, 0, 0, 1, ts - 0.35 + k * 0.22, "fade", d=0.2)
    host.pose(ts - 0.2, "think").mouth(ts - 0.2, "flat")


# ================================================================ 14.7 "wouldn't be particularly difficult"
def host_shrug(c, sh, t0, t1):
    sh.add(X.street())
    h = Char(c, 960, 1300, 2.5, face=0, pose="rest", mouth="smile", brows="up", **HOST)
    sh.add(h.svg())
    h.alive(t0, t1, 6)
    tp = W(c, "particularly", t0)
    h.pose(tp - 0.2, "shrug", 0.35).mouth(tp - 0.2, "grin")
    label(c, sh, tp + 0.15, "EASY, RIGHT?", 1500, 300, "card", 64, rot=3)


# ================================================================ 17.4 "The venue Serie A proposed was in Perth."
def perth_reveal(c, sh, t0, t1):
    venue = (p._t("VENUE", 0, -40, 44, INK2) + f'<g id="pv" opacity="0">{p._t("PERTH", 0, 60, 120, BRICK)}</g>')
    cast, front = board_room(c, sh, t0, t1, venue, president_seated=False)
    pres = Char(c, 1720, 990, 1.2, face=-1, pose="present", mouth="grin", **PRESIDENT)
    sh.add(pres.svg())
    pres.alive(t0, t1, 7)
    sh.add(front)
    pres.pose(W(c, "proposed", t0) - 0.1, "pointL").mouth(W(c, "proposed", t0), "smile")
    tp = W(c, "Perth.", t0)
    c.show("pv", tp - 0.05, 0.12)
    c.sfx_at(tp, "pop")
    for ch in (cast["a"], cast["b"]):
        ch.mouth(tp + 0.15, "o").pose(tp + 0.15, "rest", armL=(25, -20), armR=(25, -20))
        ch.jump(tp + 0.15, 18)


# ================================================================ 20.8 "Not Perth in Scotland."
def perth_scotland(c, sh, t0, t1):
    g = project({"projection": "mercator", "fit": {"countries": ["United Kingdom"], "pad": 90, "dx": -260},
                 "countries": ["United Kingdom", "Ireland"], "points": {"perth": [-3.43, 56.395]}})
    sh.add(f'<path d="{g["paths"]["Ireland"]}" fill="#E4D8B8" stroke="{INK2}" stroke-width="4" stroke-linejoin="round"/>'
           f'<path d="{g["paths"]["United Kingdom"]}" fill="#E4D8B8" {p.S} stroke-width="5"/>')
    x, y = g["points"]["perth"]
    pid = c.item(sh, p.pin(SKY), x, y, 0.85, t0 + 0.12, "pop")
    ts = W(c, "Scotland.", t0)
    label(c, sh, ts - 0.1, "PERTH, SCOTLAND", 1330, 420, "card", 60)
    # a small, tidy "not this one": a thin strike, a red chip, and the pin goes grey
    c.strike(sh, ts + 0.35, 1330, 422, 470)
    c.item(sh, p.reject_chip(34), 1600, 360, 1, ts + 0.4, "pop")
    c.tw(f'tl.to("#{pid}",{{opacity:0.35,duration:0.3}},{ts + 0.45:.3f});')


# ================================================================ 22.5 "Perth in Australia."
def perth_australia(c, sh, t0, t1):
    g = project({"projection": "naturalEarth", "rotate": [-60, 0], "fit": {"points": [[-12, 62], [158, -45]], "pad": 70},
                 "land": True, "countries": ["Italy", "Australia"],
                 "points": {"milan": [9.19, 45.464], "perth": [115.86, -31.95]},
                 "arcs": {"mp": [[9.19, 45.464], [115.86, -31.95]]}})
    sh.add(f'<path d="{g["paths"]["__land"]}" fill="#E4D8B8" stroke="{INK2}" stroke-width="2.5" stroke-linejoin="round"/>'
           f'<path d="{g["paths"]["Italy"]}" fill="{MONEY}" {p.S} stroke-width="3"/>'
           f'<path d="{g["paths"]["Australia"]}" fill="{MUSTARD}" {p.S} stroke-width="3"/>')
    L = 2600
    sh.add(f'<mask id="arcm" maskUnits="userSpaceOnUse" x="0" y="0" width="1920" height="1080">'
           f'<path id="arc1m" d="{g["lines"]["mp"]}" fill="none" stroke="white" stroke-width="24" stroke-dasharray="{L}" stroke-dashoffset="{L}"/></mask>'
           f'<path d="{g["lines"]["mp"]}" fill="none" stroke="{BRICK}" stroke-width="9" stroke-linecap="round" stroke-dasharray="1 22" mask="url(#arcm)"/>')
    ta = t0 + 0.05
    da = W(c, "Australia.", t0) - ta + 0.1
    c.draw_on("#arc1m", ta, da, L, sfx="whoosh")
    mx, my = g["points"]["milan"]
    c.item(sh, p.pin(BRICK, 0.6), mx, my, 1, t0 + 0.02, "pop")
    pts = g["samples"]["mp"]
    pl = c.uid("pl")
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
    label(c, sh, tA - 0.1, "PERTH, AUSTRALIA", 1500, 140, "card", 56)
    c.handwrite(sh, t0 + 0.55, f"{round(g['km']['mp'], -2):,.0f} km", 1180, 470, 84, BRICK, d=0.6, rot=-4, sfx=None)


# ================================================================ 24.2 "And this wasn't supposed to be a friendly."
def _perth_pitch(c, sh, t0, t1, board_lines):
    sh.add(X.pitch_scene(banner=f'<g transform="translate(1620 560)">{p._t("PERTH", 0, 0, 40, WHITE)}</g>'))
    bid = c.item(sh, X.scoreboard(board_lines), 960, 240, 1, None)
    return bid


def friendly_board(c, sh, t0, t1):
    _perth_pitch(c, sh, t0, t1, ["FRIENDLY", "MILAN v COMO"])
    m = Char(c, 520, 1000, 1.25, face=1, pose="rest", mouth="smile", hair="short", **C.player("milan", "9"))
    k = Char(c, 1400, 1000, 1.25, face=-1, pose="rest", mouth="smile", hair="curly", **C.player("como", "10"))
    sh.add(m.svg()).add(k.svg())
    m.alive(t0, t1, 8)
    k.alive(t0, t1, 9)
    m.pose(t0 + 0.2, "wave").wave(t0 + 0.5, 2)
    k.pose(t0 + 0.3, "wave", armR=(150, 28)).wave(t0 + 0.6, 2)
    tf = W(c, "friendly.", t0)
    c.strike(sh, tf + 0.1, 960, 228, 380, color=BRICK, width=8)


def points_board(c, sh, t0, t1):
    _perth_pitch(c, sh, t0, t1, ["MILAN  0 – 0  COMO", "SERIE A · 3 POINTS"])
    m = Char(c, 520, 1000, 1.25, face=1, pose="hips", mouth="flat", brows="angry", hair="short", **C.player("milan", "9"))
    k = Char(c, 1400, 1000, 1.25, face=-1, pose="hips", mouth="flat", brows="angry", hair="curly", **C.player("como", "10"))
    sh.add(m.svg()).add(k.svg())
    m.alive(t0, t1, 10)
    k.alive(t0, t1, 11)
    c.item(sh, X.logo(LOGO["seriea"], 0, 0, 120), 960, 450, 1, t0 + 0.1, "pop")
    tp = W(c, "points", t0)
    c.item(sh, X.logo(LOGO["milan"], 0, 0, 110), 470, 230, 1, t0 + 0.2, "pop")
    c.item(sh, X.logo(LOGO["como"], 0, 0, 110), 1450, 230, 1, t0 + 0.3, "pop")
    # at "points" both step up, game faces on
    m.move(tp - 0.1, 0.4, x=620, ease="power2.out")
    k.move(tp - 0.1, 0.4, x=1300, ease="power2.out")
    c.text(sh, tp + 0.1, "3 POINTS AT STAKE", 960, 660, 42, style="pill")


# ================================================================ 29.7 "Partly, that was because San Siro was hosting the 2026"
def san_siro_build(c, sh, t0, t1):
    sh.add(f'<rect x="0" y="0" width="1920" height="1080" fill="#CFE0DC"/>' + X.milan_skyline(-40, 860, 2000, "#B5CBC6")
           + f'<rect x="0" y="860" width="1920" height="220" fill="#BDB08E"/>')
    c.item(sh, p.stadium(1150, roof=INK, towers=True), 900, 900, 1, None)
    c.item(sh, X.crane(640), 1520, 900, 0.78, t0 + 0.3, "up")
    label(c, sh, W(c, "San Siro", t0), "SAN SIRO", 900, 150, "tag", 72)
    th = W(c, "hosting", t0)
    banner = (f'<rect x="-330" y="-46" width="660" height="92" rx="10" fill="{WHITE}" {p.S}/>'
              + p._t("MILANO CORTINA 2026", 0, 18, 50, "#2E4766"))
    c.item(sh, banner, 900, 470, 1, th + 0.1, "down")


# ================================================================ 33.0 "Winter Olympics opening ceremony that weekend."
def ceremony_night(c, sh, t0, t1):
    sh.add(f'<rect x="0" y="0" width="1920" height="1080" fill="{X.NIGHT}"/>' + X.milan_skyline(-40, 860, 2000, "#3E6070")
           + f'<rect x="0" y="860" width="1920" height="220" fill="#5D5A48"/>')
    c.item(sh, p.stadium(1000, roof=INK, towers=True, lights=False), 760, 930, 1, None)
    r = random.Random(5)
    for k in range(18):
        x, y0 = r.uniform(80, 1840), r.uniform(-200, 300)
        i = c.uid("sn")
        s = r.uniform(.3, .6)
        sh.add(f'<g id="{i}" transform="translate({x:.0f} {y0:.0f}) rotate(0) scale({s:.2f})">{p.snowflake(40, CREAM)}</g>')
        c.tw(f'tl.fromTo("#{i}",{{attr:{{transform:"translate({x:.0f} {y0:.0f}) rotate(0) scale({s:.2f})"}}}},'
             f'{{attr:{{transform:"translate({x + r.uniform(-60, 60):.0f} {y0 + 700:.0f}) rotate(120) scale({s:.2f})"}},duration:{t1 - t0:.2f},ease:"none",immediateRender:false}},{t0:.3f});')
    label(c, sh, t0 + 0.05, "WINTER OLYMPICS · OPENING CEREMONY", 960, 110, "card", 46)
    tc = W(c, "ceremony", t0)
    for k, (x, y, col) in enumerate(((560, 330, MUSTARD), (900, 280, BRICK), (740, 420, SKY), (1100, 380, MONEY))):
        c.item(sh, p.firework(105, col), x, y, 1, tc - 0.3 + k * 0.16, "pop", sfx="pop" if k == 0 else None)
    # the gate: no football this weekend
    tw = W(c, "weekend.", t0)
    c.item(sh, X.gate("CLOSED", "ceremony weekend"), 1560, 1000, 0.62, tw - 0.45, "up")
    pl = Char(c, 1260, 1010, 0.9, face=1, pose="rest", mouth="flat", hair="short", **C.player("milan", "9"))
    sh.add(pl.svg())
    pl.alive(t0, t1, 12)
    pl.pose(tw + 0.05, "shrug").mouth(tw + 0.05, "frown")


# ================================================================ 36.9 "But it also suited a league"
def president_window(c, sh, t0, t1):
    back, front = X.boardroom(X.logo(LOGO["seriea"], 0, 0, 230))
    sh.add(back)
    pres = Char(c, 520, 1010, 1.55, face=-1, pose="hips", mouth="smile", **PRESIDENT)
    sh.add(pres.svg())
    pres.alive(t0, t1, 13)
    ts = W(c, "suited", t0)
    pres.mouth(ts, "grin").nod(ts, 1, 4)
    c.item(sh, p.sparkle_star(26), 300, 220, 1, ts + 0.1, "pop")
    c.item(sh, p.sparkle_star(18), 760, 180, 1, ts + 0.25, "pop")


# ================================================================ 39.1 "badly wanted to be seen around the world."
def world_living_rooms(c, sh, t0, t1):
    tv = X.logo(LOGO["seriea"], 0, 0, 80)
    rooms = [("NEW YORK", 210, 30, "#D9CBAA", "seen", False), ("TOKYO", 990, 30, "#CBD6C4", "around", True),
             ("LAGOS", 210, 548, "#E2C8B0", "world.", False), ("SYDNEY", 990, 548, "#C9D3DA", "world.", True)]
    looks = [C.casual("#7FA6A0", "#4A5A6A", hair="short"), C.casual(MUSTARD, "#3B4650", hair="bun", hair_color="#22282C"),
             C.fan("milan", hair="curly"), C.casual("#C9A2A0", "#4A5A6A", hair="long", hair_color="#8A6A3A")]
    for k, (city, x, y, wall, word, night) in enumerate(rooms):
        back, front, deco = X.living_room(city, wall, tv, night)
        t = W(c, word, t0) + (0.25 if k == 3 else 0) - 0.15
        g = c.uid("room")
        viewer = Char(c, 170, 440, 0.7, face=1, pose="relaxed", mouth="smile", **looks[k])
        body = back + viewer.svg() + front + deco
        sh.add(f'<g transform="translate({x} {y}) scale(1.19)"><g id="{g}" transform="translate(0 0) scale(1)">{body}</g></g>')
        c.tw(f'tl.set("#{g}",{{opacity:0}},{sh.t0:.3f});tl.fromTo("#{g}",{{opacity:0}},{{opacity:1,duration:0.25,immediateRender:false}},{t:.3f});')
        c.mark(t)
        viewer.alive(t, t1, 20 + k)
        viewer.pose(t + 0.35, "celebrate").mouth(t + 0.35, "grin")


# ================================================================ 41.8 "The match fell through in December 2025."
def poster_tear(c, sh, t0, t1):
    sh.add(X.brick_wall())
    sh.add(f'<rect x="0" y="930" width="1920" height="150" fill="#9C9078"/><line x1="0" y1="930" x2="1920" y2="930" {p.S} stroke-width="5"/>')
    poster = p.poster("MILAN v COMO", "PERTH", id_="pst")
    c.item(sh, poster, 860, 500, 1.3, t0 + 0.05, "pop")
    sh.add(f'<g transform="translate(860 500) scale(1.3)">'
           f'<g transform="translate(-80 -170)">{X.logo(LOGO["milan"], 0, 0, 70)}</g><g transform="translate(80 -170)">{X.logo(LOGO["como"], 0, 0, 70)}</g></g>')
    tf = W(c, "fell", t0)
    c.tw(f'tl.fromTo("#pst-L",{{attr:{{transform:"translate(0 0) rotate(0)"}}}},{{attr:{{transform:"translate(-90 140) rotate(-14)"}},duration:0.5,ease:"power2.out",immediateRender:false}},{tf:.3f});'
         f'tl.fromTo("#pst-R",{{attr:{{transform:"translate(0 0) rotate(0)"}}}},{{attr:{{transform:"translate(90 160) rotate(12)"}},duration:0.5,ease:"power2.out",immediateRender:false}},{tf:.3f});')
    c.sfx_at(tf, "tear")
    note = f'<rect x="-170" y="-110" width="340" height="220" fill="#F3DE8A" {p.S} stroke-width="4"/><circle cx="0" cy="-92" r="10" fill="{BRICK}" {p.S} stroke-width="3"/>'
    td = W(c, "December", t0)
    c.item(sh, note, 1480, 420, 1, td - 0.4, "pop", rot=4)
    c.handwrite(sh, td - 0.1, "Dec 2025", 1355, 455, 84, INK, d=0.6, rot=4, sfx=None)
    label(c, sh, td + 0.6, "CALLED OFF", 860, 160, "red", 56, rot=-4)


# ================================================================ 44.9 "But the following year, an American investment firm reportedly offered"
def investor_arrives(c, sh, t0, t1):
    cal = (f'<rect x="-80" y="-90" width="160" height="170" rx="10" fill="{CREAM}" {p.S} stroke-width="5"/>'
           f'<rect x="-80" y="-90" width="160" height="46" rx="10" fill="{BRICK}" {p.S} stroke-width="5"/>')
    back, front = X.boardroom(X.logo(LOGO["seriea"], 0, 0, 230))
    sh.add(back)
    c.item(sh, cal + p._t("2025", 0, 40, 52), 960, 260, 1, None, id_="calA")
    cB = c.item(sh, cal.replace(BRICK, MONEY) + p._t("2026", 0, 40, 52), 960, 260, 1, None)
    ty = W(c, "following", t0)
    c.show(cB, ty + 0.1, 0.1)
    c.sfx_at(ty + 0.1, "click")
    a = seated(c, sh, 560, BOARD_A, face=1, t0=t0, t1=t1, seed=14)
    pres = seated(c, sh, 960, PRESIDENT, face=1, s=1.2, t0=t0, t1=t1, seed=15)
    sh.add(front)
    inv = Char(c, 2250, 1000, 1.3, face=-1, pose="rest", mouth="grin", **C.investor())
    sh.add(inv.svg())
    ta = W(c, "an American", t0)
    inv.walk(ta - 0.2, ta + 1.0, 1450)
    inv.alive(ta, t1, 16)
    label(c, sh, W(c, "investment", t0), "US INVESTMENT FIRM", 500, 80, "tag", 46)
    for ch in (a, pres):
        ch.mouth(ta + 0.3, "o")
    to = W(c, "offered", t0)
    inv.pose(to - 0.15, "present")
    c.item(sh, p.briefcase(WOOD), 1640, 980, 0.55, to - 0.1, "up")


# ================================================================ 49.2 "€320 million"
def cheque_amount(c, sh, t0, t1):
    sh.add(f'<rect x="0" y="0" width="1920" height="1080" fill="#B5845A"/>'
           + "".join(f'<path d="M0 {y} Q960 {y + 30} 1920 {y}" fill="none" stroke="#A3744E" stroke-width="6"/>' for y in range(60, 1080, 110)))
    c.item(sh, X.cheque(), 960, 540, 1.25, t0 + 0.02, "up", d=0.4)
    # the pencil fills the amount box and the words line
    c.handwrite(sh, t0 + 0.3, "320,000,000", 1290, 466, 64, INK, d=0.9)
    c.handwrite(sh, t0 + 1.2, "three hundred and twenty million euros", 490, 598, 46, INK2, d=1.0, pencil=False, sfx=None)


# ================================================================ 51.6 "for roughly a tenth of a new company"
def tenth_tower(c, sh, t0, t1):
    sh.add(f'<rect x="0" y="0" width="1920" height="1080" fill="#CFE0DC"/>' + X.milan_skyline(-40, 900, 2000, "#B5CBC6")
           + f'<rect x="0" y="900" width="1920" height="180" fill="#BDB08E"/>')
    tw = c.item(sh, p.tower(10, 300, 58, hl_id="topfl", logo_svg=X.logo(LOGO["seriea"], 0, -330, 90)), 900, 910, 1, t0 + 0.05, "up")
    tn = W(c, "new company", t0)
    label(c, sh, tn, "A NEW COMPANY", 900, 140, "tag", 50)
    tt = W(c, "tenth", t0)
    c.show("topfl", tt, 0.2)
    c.sfx_at(tt, "pop")
    c.handwrite(sh, tt + 0.1, "~10%", 1130, 360, 110, BRICK, d=0.5)
    inv = Char(c, 1500, 1000, 1.1, face=-1, pose="point", mouth="grin", **C.investor())
    sh.add(inv.svg())
    inv.alive(t0, t1, 17)


# ================================================================ 54.2 "built around Serie A's international rights."
def broadcast_truck(c, sh, t0, t1):
    sh.add(f'<rect x="0" y="0" width="1920" height="1080" fill="#CFE0DC"/><rect x="0" y="860" width="1920" height="220" fill="#BDB08E"/>')
    c.item(sh, X.satellite_truck(), 420, 900, 1.2, t0 + 0.02, "left")
    sh.add(f'<g transform="translate(420 900) scale(1.2)"><g transform="translate(80 -150)">{X.logo(LOGO["seriea"], 0, 0, 70)}</g></g>')
    ti = W(c, "international", t0)
    tv = X.logo(LOGO["seriea"], 0, 0, 70)
    spots = [(1000, 250, "USA"), (1400, 200, "JAPAN"), (1720, 420, "BRAZIL"), (1150, 600, "NIGERIA"), (1580, 760, "AUSTRALIA")]
    for k, (x, y, cty) in enumerate(spots):
        t = ti - 0.3 + k * 0.16
        c.item(sh, p.tv(200, 130, CREAM, tv) + p._t(cty, 0, 120, 28, INK), x, y, 0.9, t, "pop", rot=(-4 + 3 * k) % 9 - 4)
    # signal rings pulse from the dish
    for k in range(3):
        i = c.uid("ring")
        sh.add(f'<g transform="translate(372 552)"><g id="{i}" transform="scale(0.2)" opacity="0">'
               f'<circle r="120" fill="none" stroke="{MUSTARD}" stroke-width="18"/></g></g>')
        c.tw(f'tl.fromTo("#{i}",{{attr:{{transform:"scale(0.2)"}},opacity:0.9}},{{attr:{{transform:"scale(3.2)"}},opacity:0,duration:1.2,ease:"power1.out",repeat:2,immediateRender:false}},{t0 + 0.4 + k * 0.4:.3f});')
    c.mark(t0 + 0.4)
    label(c, sh, W(c, "rights.", t0), "INTERNATIONAL RIGHTS", 960, 1000, "pill", 54)


# ================================================================ 57.5 "And two of Italy's fiercest rivals"
def derby_rivals(c, sh, t0, t1):
    sh.add(f'<rect x="0" y="0" width="960" height="1080" fill="#C0453C"/>'
           + "".join(f'<rect x="{x}" y="0" width="60" height="1080" fill="#22282C" opacity=".85"/>' for x in range(60, 960, 160))
           + f'<rect x="960" y="0" width="960" height="1080" fill="#2F5D9E"/>'
           + "".join(f'<rect x="{x}" y="0" width="60" height="1080" fill="#22282C" opacity=".85"/>' for x in range(1020, 1920, 160))
           + f'<rect x="0" y="0" width="1920" height="1080" fill="{CREAM}" opacity=".55"/>')
    m = Char(c, 600, 1010, 1.35, face=1, pose="rest", mouth="smile", brows="angry", **C.fan("milan", hair="short"))
    i = Char(c, 1320, 1010, 1.35, face=-1, pose="rest", mouth="smile", brows="angry", **C.fan("inter", hair="side"))
    sh.add(m.svg()).add(i.svg())
    m.enter(t0 + 0.02, "left", 0.4)
    i.enter(t0 + 0.08, "right", 0.4)
    m.alive(t0, t1, 18)
    i.alive(t0, t1, 19)
    c.item(sh, X.logo(LOGO["milan"], 0, 0, 160), 330, 250, 1, t0 + 0.3, "pop")
    c.item(sh, X.logo(LOGO["inter"], 0, 0, 160), 1590, 250, 1, t0 + 0.4, "pop")
    tf = W(c, "fiercest", t0)
    for ch in (m, i):
        ch.pose(tf, "fistup").mouth(tf, "open")
    label(c, sh, W(c, "rivals", t0), "THE MILAN DERBY", 960, 150, "card", 56)


# ================================================================ 60.2 "unveiled plans to build an enormous"
def press_unveil(c, sh, t0, t1):
    sh.add(X.press_wall([LOGO["milan"], LOGO["inter"]]))
    sh.add(f'<rect x="0" y="700" width="1920" height="380" fill="{X.FLOOR}"/>')
    # easel with the plan under a cloth
    sh.add(f'<g transform="translate(960 420)">{X.easel_legs(420)}{p.blueprint(640, 420)}'
           f'<g transform="translate(0 0)">{p.stadium_plan(460, "plan2", 6000)}</g></g>')
    c.tw('tl.set("#plan2",{attr:{"stroke-dashoffset":6000}},0);')
    tp = W(c, "plans", t0)
    cov = c.uid("cov")
    sh.add(f'<g transform="translate(960 420)"><g id="{cov}" transform="translate(0 0) rotate(0)">{X.easel_cover()}</g></g>')
    c.tween(cov, tp, 0.5, "translate(0 0) rotate(0)", "translate(700 900) rotate(40)", "power2.in")
    c.sfx_at(tp, "whoosh")
    c.draw_on("#plan2", tp + 0.35, 1.2, 6000)
    em = Char(c, 470, 1010, 1.2, face=1, pose="rest", mouth="smile", hair="side", **C.executive("black", tie="#C0453C", pin="#C0453C"))
    ei = Char(c, 1450, 1010, 1.2, face=-1, pose="rest", mouth="smile", hair="slick", **C.executive("navy", tie="#2F5D9E", pin="#2F5D9E"))
    sh.add(em.svg()).add(ei.svg())
    em.alive(t0, t1, 21)
    ei.alive(t0, t1, 22)
    em.pose(tp - 0.1, "present").mouth(tp, "grin")
    ei.pose(tp - 0.1, "present", armR=(10, -6), armL=(55, 40)).mouth(tp, "grin")
    sh.add(X.camera_crowd(4, 260, 470, 1150))
    c.tw(f'var fl=document.querySelectorAll("#{sh.id} .flash");')
    for k, t in enumerate((tp + 0.2, tp + 0.55, tp + 0.9, tp + 1.3)):
        c.tw(f'tl.fromTo(fl[{k % 4}],{{opacity:0}},{{opacity:1,duration:0.05,yoyo:true,repeat:1,immediateRender:false}},{t:.3f});')
    label(c, sh, W(c, "enormous", t0), "ENORMOUS", 960, 130, "tag", 60)


# ================================================================ 62.5 "new stadium together."
def stadium_together(c, sh, t0, t1):
    sh.add(f'<rect x="0" y="0" width="1920" height="1080" fill="#CFE0DC"/>' + X.milan_skyline(-40, 860, 2000, "#B5CBC6")
           + f'<rect x="0" y="860" width="1920" height="220" fill="#BDB08E"/>')
    c.item(sh, p.stadium(1100, roof="#2E4766", towers=False), 960, 800, 1, t0 + 0.02, "grow")
    c.item(sh, X.logo(LOGO["milan"], 0, 0, 80), 790, 380, 1, t0 + 0.3, "pop")
    c.item(sh, X.logo(LOGO["inter"], 0, 0, 80), 1130, 380, 1, t0 + 0.4, "pop")
    em = Char(c, 820, 1030, 1.0, face=1, pose="rest", mouth="smile", hair="side", **C.executive("black", tie="#C0453C", pin="#C0453C"))
    ei = Char(c, 1100, 1030, 1.0, face=-1, pose="rest", mouth="smile", hair="slick", **C.executive("navy", tie="#2F5D9E", pin="#2F5D9E"))
    sh.add(em.svg()).add(ei.svg())
    em.alive(t0, t1, 23)
    ei.alive(t0, t1, 24)
    tt = W(c, "together.", t0)
    em.pose(tt - 0.1, "shake").mouth(tt, "grin")
    ei.pose(tt - 0.1, "shakeL").mouth(tt, "grin")
    c.item(sh, p.handshake_burst(), 960, 700, 1, tt + 0.1, "pop", sfx="sparkle")
    label(c, sh, tt, "TOGETHER", 960, 150, "card", 72)


# ================================================================ 64.5 "Something rather interesting is happening in Italian football."
def something_interesting(c, sh, t0, t1):
    g = project({"projection": "mercator", "fit": {"countries": ["Italy"], "pad": 60, "dx": 330},
                 "countries": ["Italy"], "points": {"milan": [9.19, 45.464], "rome": [12.5, 41.9]}})
    c.item(sh, f'<path d="{g["paths"]["Italy"]}" fill="{MONEY}" {p.S} stroke-width="5"/>', 0, 0, 1, t0 + 0.05, "fade", d=0.3)
    h = Char(c, 520, 1000, 1.45, face=1, pose="rest", mouth="smile", **HOST)
    sh.add(h.svg())
    h.enter(t0 + 0.05, "left", 0.45)
    h.alive(t0, t1, 25)
    ti = W(c, "interesting", t0)
    h.pose(ti - 0.1, "point").mouth(ti - 0.1, "o")
    mx, my = g["points"]["milan"]
    mg = c.item(sh, p.magnifier(110), mx - 40, my + 80, 1, ti, "pop")
    th = W(c, "happening", t0)
    c.tween(mg, th, 1.3, "translate(0 0) scale(1)", f"translate({g['points']['rome'][0] - mx + 40:.0f} {g['points']['rome'][1] - my:.0f}) scale(1)", "power2.inOut")
    tf = W(c, "football.", t0)
    c.item(sh, p.question(170), 1720, 240, 1, tf - 0.2, "pop")
    h.pose(tf, "think").mouth(tf, "smile")


# ================================================================ after the intro: "Because there was a time when the rest of the world came to Italy"
def world_to_italy(c, sh, t0, t1):
    g = project({"projection": "naturalEarth", "rotate": [-10, 0], "fit": {"points": [[-120, 62], [150, -40]], "pad": 40},
                 "land": True, "countries": ["Italy"],
                 "points": {"it": [12.5, 42.5]},
                 "arcs": {"uk": [[-0.1, 51.5], [9.19, 45.46]], "br": [[-46.6, -23.5], [9.19, 45.46]], "us": [[-74, 40.7], [9.19, 45.46]],
                          "jp": [[139.7, 35.7], [9.19, 45.46]], "ng": [[3.4, 6.5], [9.19, 45.46]], "ar": [[-58.4, -34.6], [9.19, 45.46]]}})
    sh.add(f'<path d="{g["paths"]["__land"]}" fill="#E4D8B8" stroke="{INK2}" stroke-width="2.5" stroke-linejoin="round"/>'
           f'<path d="{g["paths"]["Italy"]}" fill="{MONEY}" {p.S} stroke-width="3"/>')
    c.handwrite(sh, t0 + 0.2, "the 1990s", 90, 1000, 90, INK, d=0.6, sfx=None)
    tw = W(c, "rest of the world", t0)
    for k, key in enumerate(("uk", "us", "br", "jp", "ar", "ng")):
        L = 4000
        i = c.uid("fl")
        sh.add(f'<path id="{i}" d="{g["lines"][key]}" fill="none" stroke="{BRICK}" stroke-width="7" stroke-linecap="round" '
               f'stroke-dasharray="{L}" stroke-dashoffset="{L}" opacity=".85"/>')
        c.draw_on(f"#{i}", tw - 0.2 + k * 0.12, 1.1, L)
    x, y = g["points"]["it"]
    ti = W(c, "Italy", t0)
    c.item(sh, p.pin(BRICK, 0.8), x, y - 10, 1, ti - 0.1, "pop", sfx="pop")
    label(c, sh, ti, "ITALY", x + 150, y - 120, "card", 56)


# ================================================================ "to watch the best footballers on earth."
def golden_era(c, sh, t0, t1):
    flags = "".join(f'<g transform="translate({x} {y}) rotate({r})">{p.flag(cs, 90, 60, v)}</g>'
                    for x, y, r, cs, v in ((180, 360, -6, ("#FFFFFF", "#C8102E", "#FFFFFF"), False), (520, 320, 4, ("#BC002D", "#FFFFFF", "#BC002D"), True),
                                           (1380, 330, -4, ("#009C3B", "#FFDF00", "#009C3B"), False), (1720, 360, 6, ("#008751", "#FFFFFF", "#008751"), True)))
    sh.add(X.pitch_scene(banner=f'<g opacity=".95">{flags}</g>'))
    # 1990s: no modern crests (Inter's dates from 2021) and no Como (not a top-flight club then); kits alone say who
    stars = [("milan", "short", 560), ("inter", "curly", 960), ("juve", "side", 1360)]
    tb = W(c, "best", t0)
    for k, (kit, hair, x) in enumerate(stars):
        kitd = C.player(kit, str(10 - k), crest=None) if kit != "juve" else C.player("milan", str(10 - k), crest=None, shirt=WHITE, pattern_color="#22282C", legwear_color=WHITE, socks=WHITE)
        pl = Char(c, x, 1000, 1.25, face=0, pose="rest", mouth="grin", hair=hair, **kitd)
        sh.add(pl.svg())
        pl.enter(t0 + 0.05 + k * 0.12, "pop", 0.45)
        pl.alive(t0, t1, 26 + k)
        pl.pose(tb + k * 0.1, "celebrate")
        c.item(sh, p.sparkle_star(28), x + 110, 470, 1, tb + 0.1 + k * 0.1, "pop")
    label(c, sh, W(c, "footballers", t0), "THE BEST ON EARTH", 960, 140, "card", 60)


# ================================================================ "Now, Italy is trying to find its way back to the top."
def back_to_top(c, sh, t0, t1):
    sh.add(f'<rect x="0" y="0" width="1920" height="1080" fill="#CFE0DC"/><rect x="0" y="900" width="1920" height="180" fill="#BDB08E"/>')
    c.item(sh, p.podium_steps(("2", "1", "3"), (240, 340, 160), 340), 1180, 900, 1, None)
    # the Premier League's lion is not ours to draw: England stands on top as a flag
    c.item(sh, f'<line x1="0" y1="0" x2="0" y2="-220" {p.S} stroke-width="8"/><g transform="translate(60 -180)">{p.flag(("#FFFFFF",), 120, 80)}'
           f'<rect x="-8" y="-40" width="16" height="80" fill="#C8102E"/><rect x="-60" y="-8" width="120" height="16" fill="#C8102E"/></g>', 1180, 560, 1, t0 + 0.2, "pop")
    label(c, sh, t0 + 0.3, "THE TOP", 1180, 200, "tag", 54)
    pres = Char(c, 260, 1000, 1.35, face=1, pose="rest", mouth="smile", **PRESIDENT)
    sh.add(pres.svg())
    pres.alive(t0, t1, 29)
    tw = W(c, "way back", t0)
    pres.walk(t0 + 0.4, tw, 640)
    pres.pose(tw + 0.05, "fistup").mouth(tw + 0.05, "grin")
    c.item(sh, X.logo(LOGO["seriea"], 0, 0, 90), 640, 380, 1, t0 + 0.6, "pop")
    tt = W(c, "top.", t0)
    path = "M700 760 C780 520 900 420 1080 360"
    L = 900
    sh.add(f'<path id="up1" d="{path}" fill="none" stroke="{BRICK}" stroke-width="9" stroke-linecap="round" stroke-dasharray="{L}" stroke-dashoffset="{L}"/>'
           f'<path d="M1046 340 L1086 356 L1062 392" fill="none" stroke="{BRICK}" stroke-width="9" stroke-linecap="round" stroke-linejoin="round" id="up1h" opacity="0"/>')
    c.draw_on("#up1", tt - 0.5, 0.6, L)
    c.show("up1h", tt + 0.08, 0.1)


# ================================================================ "And the way it intends to do that is considerably more interesting than simply buying better footballers."
def not_shopping(c, sh, t0, t1):
    from channels.paper_explainer import story as Y
    sh.add(Y.sky_ground(skyline="milan"))
    cards = "".join(f'<g transform="translate({x} -310)">{Y.card_player(col)}<g transform="translate(0 130)">{Y.price_tag(tag)}</g></g>'
                    for x, col, tag in ((-300, "#C0453C", "€€€"), (0, "#2F5D9E", "€€€"), (300, "#FFFDF7", "€€€")))
    c.item(sh, Y.shopwindow(cards), 640, 880, 1, None)
    door = (f'<rect x="-170" y="-520" width="340" height="520" rx="10" fill="{CREAM}" {p.S}/>'
            f'<rect x="-120" y="-470" width="240" height="420" rx="8" fill="#F3DE8A" {p.S} stroke-width="4"/>'
            + p._t("BUSINESS", 0, -560, 44, INK))
    c.item(sh, door, 1560, 880, 1, None)
    pres = Char(c, 200, 960, 1.15, face=1, pose="rest", mouth="smile", **PRESIDENT)
    sh.add(pres.svg())
    pres.alive(t0, t1, 30)
    tb = W(c, "buying", t0)
    pres.walk(t0 + 0.2, tb - 0.1, 700)
    pres.pose(tb, "pointL").shake_head(tb + 0.1, 2)
    ti = W(c, "interesting", t0)
    c.item(sh, p.reject_chip(30), 640, 300, 1, tb + 0.3, "pop")
    pres.walk(tb + 0.8, t1 - 0.2, 1400)
    pres.pose(tb + 0.8, "rest")
    for k, ic in enumerate((p.tv(160, 100, SKY, p.pitch_mini(120, 70)), p.stadium(260, lights=False), p.euro_coin(40))):
        c.item(sh, ic, 1560 + (k - 1) * 130, 190 - (k % 2) * 30, 0.8, ti + 0.2 + k * 0.2, "pop")


# ================================================================ "To understand why, go back to a night in Manchester."
def rewind_2003(c, sh, t0, t1):
    from channels.paper_explainer import story as Y
    cal = (f'<rect x="-160" y="-170" width="320" height="320" rx="18" fill="{CREAM}" {p.S}/>'
           f'<rect x="-160" y="-170" width="320" height="80" rx="18" fill="{BRICK}" {p.S}/>')
    c.item(sh, cal, 960, 520, 1.2, t0 + 0.02, "pop")
    years = list(range(2026, 2002, -1))
    tg = W(c, "go back", t0)
    span = (W(c, "Manchester.", t0) - 0.2) - tg
    for k, yv in enumerate(years):
        i = c.uid("yr")
        sh.add(f'<g transform="translate(960 560)"><g id="{i}" opacity="0">{p._t(str(yv), 0, 60, 150, INK)}</g></g>')
        ta = tg + span * k / len(years)
        c.tw(f'tl.set("#{i}",{{opacity:1}},{ta:.3f});' + (f'tl.set("#{i}",{{opacity:0}},{ta + span / len(years):.3f});' if k < len(years) - 1 else ""))
    c.mark(tg)
    c.sfx_at(tg, "whoosh")
    tm = W(c, "Manchester.", t0)
    c.handwrite(sh, tm - 0.1, "Manchester, May 2003", 600, 900, 80, INK, d=0.8, sfx=None)
