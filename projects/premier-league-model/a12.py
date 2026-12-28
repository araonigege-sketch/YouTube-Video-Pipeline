"""Part 12: why nobody can simply copy it, and the different game."""
from bench import *
import places as PL
import a8
import a9


def _copier(sh):
    sh.add(rect(560, 560, 800, 520, "#D9D5C6", 7, 16) + rect(600, 700, 720, 60, "#B9B4A2", 5, 8) + rect(620, 850, 680, 90, "#C9C4B3", 5, 8) + rect(620, 960, 680, 90, "#C9C4B3", 5, 8)
           + rect(530, 500, 860, 70, INK2, 7, 14) + rect(1170, 585, 140, 90, INK, 5, 8) + f'<circle cx="1210" cy="630" r="16" fill="{MONEY}"/>' + rect(1240, 616, 50, 26, SOFT_BLUE, 3, 4))


def _page(w=300, h=200, inner=""):
    return rect(-w / 2, -h / 2, w, h, WHITE, 5, 6) + inner


# "So, why can’t other leagues simply copy it?"
def copy_it(c, sh, t0, t1):
    bg(sh, "wall")
    tc = W(c, "copy", t0)
    a = char(c, sh, 300, 1000, 1.35, ABROAD, 1, "rest", "flat", t0, t1, 1)
    _copier(sh)
    i = c.item(sh, _page(420, 230, pl_badge(150, False)), 900, 380, 1, None)
    a.pose(tc - .2, "present")
    c.item(sh, rect(680, 700, 560, 20, INK, 0, 8), 0, 0, 1, None)
    j = c.item(sh, _page(420, 230), 960, 830, 1, tc - .1, "down")


# "In many ways, they already have."
def already_have(c, sh, t0, t1):
    g = eu_map(c, sh, {n: "#C9D9C0" for n in ("Spain", "Germany", "Italy", "France")}, [], ((-9.5, 36.2), (30.0, 55.0)))
    for k, (n, city, dy) in enumerate((("laliga", "madrid", 0), ("bundesliga", "frankfurt" if "frankfurt" in g["points"] else "munich", 0), ("seriea", "rome", 0), ("ligue1", "paris", 60))):
        x, y = g["points"][city]
        c.item(sh, badge(n, 120), x, y + dy, 1, None if k == 0 else t0 + .15 + k * .25, "pop")


# "They sell their rights collectively. They’ve changed how they share the money. Some have built their own studios and streaming services."
def checklist(c, sh, t0, t1):
    bg(sh)
    ts, tc, tb = t0, W(c, "changed", t0), W(c, "studios", t0)
    pc = f'<circle r="120" fill="{EURO}" {p.S} stroke-width="7"/>' + wedge(120, .5, MUSTARD, -90) + wedge(120, .25, "#8FB0D0", 90)
    for k, (s_, t, tx) in enumerate(((folder("TV RIGHTS", MUSTARD, 310, 220), None, "SELLING TOGETHER"), (pc, tc - .15, "SHARING THE MONEY"), (telly(320, 190) , tb - .15, "OWN STUDIOS"))):
        x = 400 + k * 560
        c.item(sh, s_, x, 460, 1, t, "pop")
        printed(c, sh, (t or t0) + .2, tx, x, 690, 40, "tag")
        c.item(sh, p.tick(100), x, 830, 1, (t or t0) + .6, "pop")


# "What they can’t simply copy is everything those decisions have already produced."
def cant_copy(c, sh, t0, t1):
    bg(sh, "wall")
    te = W(c, "everything", t0)
    sh.add(rect(660, 800, 600, 300, DARKWOOD, 7, 6) + rect(630, 770, 660, 40, DARKWOOD, 6, 8))
    c.item(sh, f'<g transform="translate(0 0)">{Y.trophy("big")}</g>', 960, 768, 1.05, None)
    c.item(sh, bundle(5, 130), 790, 768, 1, te - .1, "up")
    c.item(sh, stad(170), 1125, 768, 1, te + .3, "up")
    sh.add(f'<path d="M680 770 V430 Q680 220 960 220 Q1240 220 1240 430 V770 Z" fill="{WHITE}" fill-opacity=".28" {p.S} stroke-width="7"/><path d="M722 700 V440 Q726 320 800 280" fill="none" stroke="{WHITE}" stroke-width="12" stroke-linecap="round" opacity=".8"/>')
    a = char(c, sh, 330, 1000, 1.35, ABROAD, 1, "think", "flat", t0, t1, 1)
    b = char(c, sh, 1600, 1000, 1.35, TVEXEC2, -1, "rest", "flat", t0, t1, 2)


# "Three decades of television money funding better football."
def decades(c, sh, t0, t1):
    bg(sh)
    sh.add(rect(250, 900, 1420, 14, INK, 0, 7))
    c.item(sh, Y.tv90s(f'<g transform="scale(1.25 1.7)">{p.pitch_mini(200, 120)}</g>'), 420, 898, .8, None)
    c.item(sh, telly(330, 200), 870, 900 - 145, 1, t0 + .9, "up")
    c.item(sh, telly(520, 310), 1390, 900 - 210, 1, t0 + 1.9, "up")
    pen(c, sh, W(c, "decades", t0) - .2, "three decades", 960, 310, 160, INK, sfx="scribble")


# "Better football attracting bigger audiences around the world."
def audiences(c, sh, t0, t1):
    g = world_map(c, sh, None, [("london", d) for d in ("new_york", "sao", "lagos", "mumbai", "tokyo", "jakarta", "cairo", "buenos", "sydney")], ((-125, 60), (165, -40)))
    x, y = g["points"]["london"]
    c.item(sh, pl_badge(60), x, y, 1, None)
    cols = ((RED, None), (GOLD, "#DDB592"), ("#2F5D9E", "#8A5A3A"), (CLARET, "#B98A62"), ("#6E9C74", None))
    n = 0
    for k, d in enumerate(("new_york", "cairo", "mumbai", "lagos", "tokyo", "sao", "jakarta", "sydney")):
        u, v = g["points"][d]
        for j in range(3):
            c.item(sh, person_bg(0, 40, .8, *cols[(k + j) % 5]), u + (-46, 46, 0)[j], v + (0, 0, 34)[j], 1, t0 + .15 + k * .16 + j * .35, "pop")


# "Bigger audiences generating even more television money."
def more_money(c, sh, t0, t1):
    bg(sh)
    sh.add(rect(250, 940, 1420, 14, INK, 0, 7))
    c.item(sh, telly(560, 330), 620, 940 - 222, 1, None)
    for k, n in enumerate((8, 14, 22)):
        c.item(sh, bundle(n, 200), 1100 + k * 230, 940, 1, t0 + .3 + k * .55, "up")


# "And talent that keeps arriving because the money is already there."
def talent(c, sh, t0, t1):
    bg(sh, "wall")
    tm = W(c, "money", t0)
    c.item(sh, pl_badge(170), 1480, 260, 1, None)
    for k, n in enumerate((9, 15, 9)):
        c.item(sh, bundle(n, 180), 1290 + k * 195, 1000, 1, None if k == 1 else tm - .3 + k * .3, "up")
    for k, kt in enumerate(("must", "teal", "brick")):
        q = player(c, sh, kt, 300 + (2 - k) * 280 - 560, 1000, 1.25, 1, "rest", "smile", (10, 7, 9)[k], k, t0, t1, k)
        q.walk(t0 + .05 + k * .35, max(tm, t0 + 2.4) + k * .5 - .6, 300 + (2 - k) * 280)


# "The Premier League hasn’t figured out how to stop its clubs from losing money."
def still_leaks(c, sh, t0, t1):
    bg(sh)
    body = "M640 380 L720 900 H1200 L1280 380 Z"
    k = c.uid("bk")
    sh.add(f'<clipPath id="{k}"><path d="{body}"/></clipPath><path d="{body}" fill="{WHITE}"/><g clip-path="url(#{k})">')
    level(c, sh, 960, 900, 660, 420, 170, t0 + .2, t1 - t0 - .4, MUSTARD)
    sh.add(f'</g><path d="{body}" fill="none" {p.S} stroke-width="8"/><path d="M640 380 Q960 60 1280 380" fill="none" {p.S} stroke-width="12"/><g transform="translate(960 640)">{pl_badge(120)}</g>')
    for q, (x, y, x1) in enumerate(((730, 830, 560), (1190, 830, 1360))):
        sh.add(f'<circle cx="{x}" cy="{y}" r="22" fill="{INK}"/>')
        stroke(c, sh, t0 + .05 + q * .1, f"M{x} {y} Q{x1} {y - 30} {x1} 1000", .3, MUSTARD, 26, 700)
        c.item(sh, f'<ellipse rx="130" ry="20" fill="{MUSTARD}"/>', x1, 1004, 1, t0 + .3 + q * .1, "grow")
    c.item(sh, T("?", 0, 60, 190, BRICK), 1500, 420, 1, W(c, "figured", t0) - .1, "pop")


# "It hasn’t even figured out how to stop some of them from making terrible financial decisions."
def bad_decisions(c, sh, t0, t1):
    bg(sh, "wall")
    tm = W(c, "making", t0)
    a = char(c, sh, 520, 1000, 1.45, SMALL2, 1, "present", "smile", t0, t1, 1)
    bin_ = f'<path d="M-150 -330 H150 L120 0 H-120 Z" fill="#8E999C" {p.S} stroke-width="7"/>' + "".join(f'<line x1="{x}" y1="-300" x2="{x * .82:.0f}" y2="-26" {p.S} stroke-width="5"/>' for x in (-80, 0, 80))
    for k in range(5):
        t = t0 + .4 + k * .8
        i = c.item(sh, bundle(2, 150), 1250, 860, 1, t, "fade", d=.05)
        c.tween(i, t, .4, "translate(-440 -170)", "translate(-120 -430)", "power1.out")
        c.tween(i, t + .4, .4, "translate(-120 -430)", "translate(0 0)", "power1.in")
    sh.add(f'<g transform="translate(1250 1000)">{bin_}{rect(-170, -352, 340, 34, "#8E999C", 6, 10)}</g>')


# "What it has built is a collective business capable of giving its clubs advantages"
def collective_ring(c, sh, t0, t1):
    bg(sh)
    c.item(sh, pl_badge(180), 960, 540, 1, None)
    pts, L_ = [], [0.0]                          # twenty places equally far apart along the oval
    for q in range(721):
        a = math.radians(q / 2) - math.pi / 2
        pts.append((a, 700 * math.cos(a), 400 * math.sin(a)))
        if q:
            L_.append(L_[-1] + math.hypot(pts[-1][1] - pts[-2][1], pts[-1][2] - pts[-2][2]))
    arc = [next(p_[0] for p_, l in zip(pts, L_) if l >= L_[-1] * k / 20 - 1e-6) for k in range(20)]
    for k, n in enumerate(PL20):
        a = arc[k]
        c.item(sh, disc(n, 104), 960 + 700 * math.cos(a), 540 + 400 * math.sin(a), 1, t0 + .1 + k * .09, "pop")


# "their competitors elsewhere can only dream of."
def dream(c, sh, t0, t1):
    bg(sh, "wall")
    a = char(c, sh, 560, 1000, 1.5, ABROAD, 1, "think", "flat", t0, t1, 1)
    a.look_at(t0 + .2, .5, -.8)
    cl = f'<path d="M-330 90 Q-460 70 -430 -50 Q-430 -160 -300 -160 Q-240 -270 -90 -235 Q30 -310 150 -230 Q310 -260 350 -140 Q460 -110 430 10 Q430 110 310 110 Q200 190 60 130 Q-60 190 -170 125 Q-260 150 -330 90 Z" fill="{WHITE}" {p.S} stroke-width="7"/>'
    c.item(sh, cl, 1310, 370, 1, None)
    for x, y, r_ in ((860, 560, 30), (790, 620, 19)):
        sh.add(f'<circle cx="{x}" cy="{y}" r="{r_}" fill="{WHITE}" {p.S} stroke-width="6"/>')
    c.item(sh, pl_badge(130, False), 1310, 260, 1, t0 + .25, "pop")
    for k in range(3):
        c.item(sh, bundle(4, 150), 1130 + k * 180, 460, 1, t0 + .6 + k * .2, "up")


# "And that is why finishing last in England can still be worth £117 million."
def last117(c, sh, t0, t1):
    bg(sh, "desk")
    tl, tw = W(c, "last", t0), W(c, "£117", t0)
    rows = "".join(rect(-250, -330 + k * 92, 500, 74, "#EFEBDD" if k < 7 else MUSTARD, 4, 8) + T(str(13 + k), -205, -278 + k * 92, 44, INK, "middle") + (rect(-140, -302 + k * 92, 220 - (k * 37) % 80, 16, INK2, 0, 8, .35) if k < 7 else "") for k in range(8))
    c.item(sh, rect(-300, -400, 600, 850, INK, 0, 10, .14) + rect(-312, -412, 600, 850, WHITE, 6, 10) + f'<g transform="translate(-12 0)">{rows}</g>', 560, 540, 1, None)
    c.item(sh, disc("wolves", 84), 520, 540 - 330 + 7 * 92 + 37, 1, tl - .1, "pop")
    c.item(sh, X.cheque("WOLVES", 1000, 440, "", "PREMIER LEAGUE", cur="£"), 1370, 500, .88, W(c, "still", t0) - .1, "up")
    c.item(sh, T("£117 MILLION", 0, 0, 60), 1390, 538, 1, tw - .1, "stamp")


# "Because while the clubs are trying to beat each other,"
def beat_each(c, sh, t0, t1):
    PL.pitch(sh, False, "", INK2, 1.0, seed=4)
    a = player(c, sh, "ars", 640, 1010, 1.4, 1, "rest", "flat", 7, 0, t0, t1, 1)
    b = player(c, sh, "wol", 1280, 1010, 1.4, -1, "rest", "flat", 9, 1, t0, t1, 2)
    a.walk(t0 + .02, t0 + 1.1, 800)
    b.walk(t0 + .02, t0 + 1.1, 1120)
    a.feel(t0 + 1.1, "angry")
    b.feel(t0 + 1.2, "angry")
    c.item(sh, p.football(46), 960, 965, 1, None)


# "the Premier League is playing an entirely different game."
def other_game(c, sh, t0, t1):
    bg(sh, "wall")
    te = W(c, "entirely", t0)
    a = char(c, sh, 960, 1000, 1.4, PLM, 0, "rest", "smile", t0, t1, 1)
    q = lambda k: (420 + k * 135)
    sh.add(rect(250, 800, 1420, 40, DARKWOOD, 7, 8) + rect(300, 840, 1320, 260, "#8E6A48", 6))
    sh.add("".join(rect(420 + k * 135, 770, 135, 32, CREAM if k % 2 else INK2, 4) for k in range(8)))
    pawn = lambda col: f'<path d="M-40 0 H40 L26 -26 L16 -78 H-16 L-26 -26 Z" fill="{col}" {p.S}/><circle cy="-98" r="28" fill="{col}" {p.S}/>'
    king = lambda col: f'<path d="M-50 0 H50 L32 -30 L24 -120 L46 -176 L18 -150 L0 -190 L-18 -150 L-46 -176 L-24 -120 L-32 -30 Z" fill="{col}" {p.S}/>' + f'<circle cy="-206" r="13" fill="{MUSTARD}" {p.S} stroke-width="4"/>'
    for k in (0, 1):
        c.item(sh, pawn(WHITE), 487 + k * 135, 770, 1, None)
        c.item(sh, pawn(BRICK), 1432 - k * 135, 770, 1, None)
    i = c.item(sh, king(PURPLE), 1162, 770, 1, None)
    c.tween(i, te - .1, .7, "translate(-405 0)", "translate(0 0)", "power2.inOut")
    a.pose(te - .2, "point").feel(te + .5, "pleased")
    c.item(sh, pl_badge(130), 960, 180, 1, None)
