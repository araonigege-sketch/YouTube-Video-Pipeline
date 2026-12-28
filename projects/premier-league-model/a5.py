"""Part 5: what the matches are worth at home, and why they travel."""
from bench import *
import places as PL


# "At home, the current deal with Sky, TNT Sports and the BBC"
def home_deal(c, sh, t0, t1):
    bg(sh)
    for k, (n, w, lh) in enumerate((("sky", "Sky,", 110), ("TNT SPORTS", "TNT", None), ("bbc", "BBC", 72))):
        c.item(sh, telly(440, 260, n, lh), 400 + k * 560, 520, 1, t0 + .02 if k == 0 else W(c, w, t0) - .2, "pop")


# "is worth £6.7 billion over four seasons."
def deal67(c, sh, t0, t1):
    bg(sh)
    sh.add(rect(420, 880, 1080, 14, INK, 0, 7))
    for k in range(4):
        c.item(sh, bundle(8, 210), 555 + k * 270, 880, 1, None if k == 0 else t0 + .1 + k * .14, "up")
    pen(c, sh, W(c, "£6.7", t0) - .1, "£6.7 billion", 960, 420, 170, INK, sfx="scribble")
    printed(c, sh, W(c, "four", t0) - .05, "FOUR SEASONS", 960, 970, 46, "pill")


# "That’s about £1.7 billion a year."
def yearly17(c, sh, t0, t1):
    bg(sh)
    sh.add(rect(420, 880, 1080, 14, INK, 0, 7))
    for k in range(4):
        i = c.item(sh, bundle(8, 210), 555 + k * 270, 880, 1, None)
        if k:
            c.tw(f'tl.to("#{i}",{{opacity:0.22,duration:.3}},{t0 + .1:.3f});')
    printed(c, sh, W(c, "£1.7", t0) - .1, "£1.7 BILLION A YEAR", 960, 420, 64, "card")


# "The reason broadcasters pay that much is simple."
def reason(c, sh, t0, t1):
    bg(sh, "wall")
    a = char(c, sh, 620, 1000, 1.45, TVEXEC, 1, "rest", "flat", t0, t1, 1)
    c.item(sh, sack("£", 1.5), 880, 1000, 1, None)
    c.item(sh, telly(620, 360), 1400, 480, 1, t0 + .15, "pop")
    a.pose(t0 + .8, "present").feel(W(c, "simple.", t0) - .2, "pleased")


# "A film or a series might be watched over a weekend."
def weekend(c, sh, t0, t1):
    PL.living_room(sh, xmas=False)
    film = rect(-230, -140, 460, 280, "#34434B", 0, 4) + rect(-110, -40, 220, 130, WHITE, 5, 6) + f'<path d="M-110 -44 L104 -92 L110 -62 L-104 -14 Z" fill="{BLACK}" {p.S} stroke-width="4"/>' + "".join(f'<path d="M{-80 + k * 52} -52 l 24 -6 l 8 28 l -24 6 Z" fill="{WHITE}"/>' for k in range(4))
    sh.add(PL.tvset(1430, 500, 460, 280, film))
    b, f = PL.sofa(720)
    sh.add(b)
    v = char(c, sh, 720, 1090, 1.2, VIEWER, 1, "rest", "smile", t0, t1, 2)
    sh.add(f)
    tw = W(c, "weekend.", t0)
    for k, d in enumerate(("SAT", "SUN")):
        c.item(sh, calendar(d, "", .62), 640 + k * 190, 180, 1, tw - .5 + k * .3, "drop")


# "Football creates appointments, every week, for nine months of the year."
def nine_months(c, sh, t0, t1):
    bg(sh)
    tn = W(c, "every week,", t0)
    pg = p.calendar("", "", 210, 210, RED) + f'<g transform="translate(0 26)">{p.football(52)}</g>'
    for k in range(9):
        c.item(sh, pg, 420 + (k % 5) * 270 + (135 if k > 4 else 0), 370 + (k // 5) * 330, 1, None if k == 0 else t0 + .3 + k * .28, "pop")


# "A supporter has a reason to keep paying their subscription all season long."
def keeps_paying(c, sh, t0, t1):
    bg(sh, "wall")
    v = char(c, sh, 430, 1000, 1.45, VIEWER, 1, "present", "smile", t0, t1, 3)
    c.item(sh, telly(560, 330, "sky", 120), 1400, 480, 1, None)
    tk = W(c, "keep", t0)
    coins_fly(c, sh, tk - .3, 620, 690, 1400, 480, 8, .32, .7, 40, -120)
    v.feel(tk + .4, "happy")


# "For a broadcaster, few things are better at winning customers and keeping them."
def customers(c, sh, t0, t1):
    bg(sh, "wall")
    sh.add(rect(660, 700, 600, 34, DARKWOOD, 6, 8))
    c.item(sh, telly(520, 300, "sky", 110), 960, 480, 1, None)
    tw = W(c, "winning", t0)
    for k, lk in enumerate((FAN_AR, FAN_GO, FAN_LI, FAN_GR)):
        left = k < 2
        ch = char(c, sh, (-160 - k * 170) if left else (2080 + (k - 2) * 170), 1000, 1.25, lk, 1 if left else -1, "rest", "smile", t0, t1, 4 + k)
        ch.walk(t0 + .15 + k * .1, tw + .5 + k * .1, (470, 230, 1450, 1690)[k])
        c.item(sh, coin(38), (470, 230, 1450, 1690)[k], 330, 1, W(c, "keeping", t0) - .1 + k * .14, "drop")


# "But the real transformation has happened overseas."
def overseas(c, sh, t0, t1):
    g = world_map(c, sh, None, [("london", "singapore"), ("london", "new_york")], ((-125, 60), (165, -40)))
    x, y = g["points"]["london"]
    for k, d in enumerate(("new_york", "singapore")):
        route(c, sh, g, f"london-{d}", t0 + .1, 1.6, BRICK, 8)
        fly(c, sh, g, f"london-{d}", t0 + .1, 1.7, p.football(60), .8)
    c.item(sh, pl_badge(56), x, y, 1, None)


# "The Premier League’s international rights are now worth more than its domestic rights," / "estimated at more than £2 billion a year."
def intl_more(c, sh, t0, t1):
    bg(sh)
    tm, te = W(c, "more than its", t0), W(c, "£2", t0)
    sh.add(rect(330, 880, 1260, 14, INK, 0, 7))
    c.item(sh, bundle(14, 280), 640, 880, 1, None)
    printed(c, sh, W(c, "domestic", t0) - .1, "AT HOME", 640, 955, 46, "tag")
    c.item(sh, bundle(17, 280), 1280, 880, 1, W(c, "international", t0) - .1, "up")
    printed(c, sh, W(c, "international", t0) + .2, "OVERSEAS", 1280, 955, 46, "tag")
    pen(c, sh, te - .15, "over £2 billion", 1190, 340, 140, INK, sfx="scribble")


# "There are several reasons English football travels so well."
def travels(c, sh, t0, t1):
    bg(sh, "sky")
    case_ = f'<path d="M-90 -330 Q0 -420 90 -330" fill="none" {p.S} stroke-width="22"/>' + rect(-330, -330, 660, 430, "#A8703F", 8, 34) + rect(-230, -330, 40, 430, DARKWOOD, 5) + rect(190, -330, 40, 430, DARKWOOD, 5) + f'<g transform="translate(0 -115) scale(1.5)">{p.football(66)}</g>'
    i = c.item(sh, case_, 960, 860, 1, None)
    for k, (n, x, y, r_) in enumerate((("manutd", -120, 0, 0), ("liverpool", 0, 0, 0), ("arsenal", 0, 0, 0))):
        c.item(sh, disc(n, 88), (705, 1215, 705)[k], (610, 610, 880)[k], 1, t0 + .5 + k * .45, "pop")


# "English is one of the world’s most widely understood languages."
def language(c, sh, t0, t1):
    bg(sh, "wall")
    tw = W(c, "widely", t0)
    bub = f'<path d="M-130 -90 H130 Q160 -90 160 -60 V40 Q160 70 130 70 H-20 L-60 120 L-60 70 H-130 Q-160 70 -160 40 V-60 Q-160 -90 -130 -90 Z" fill="{WHITE}" {p.S}/><g transform="translate(0 -10)">{Y.flag_en(150, 94)}</g>'
    for k, lk in enumerate((FAN_AR, FAN_BL, FAN_LI, SMALL2)):
        x = 330 + k * 420
        ch = char(c, sh, x, 1010, 1.25, lk, 0, "rest", "smile", t0, t1, k)
        ch.mouth(t0 + .15 + k * .5, "open")
        c.item(sh, bub, x + 60, 290, 1, t0 + .02 + k * .5, "pop")


# "Its clubs built international fan bases decades ago."
def fan_bases(c, sh, t0, t1):
    bg(sh, "wall")
    c.item(sh, crest("manutd", 210, True), 700, 270, 1, None)
    c.item(sh, crest("liverpool", 210, True), 1220, 270, 1, t0 + .25, "pop")
    for k, lk in enumerate((FAN_LI, FAN_BL, FAN_AR, FAN_GR, FAN_CL)):
        ch = char(c, sh, 260 + k * 350, 1010, 1.15, {**lk, **C.casual(RED, "#3B4650", scarf=WHITE)}, 0, "rest", "smile", t0, t1, k)
        ch.pose(t0 + .7 + k * .2, "celebrate")


# "Its kick-off times can reach audiences across several continents."
def kick_off(c, sh, t0, t1):
    bg(sh, "wall")
    def dial(h, r=150):
        a = math.radians(h % 12 * 30 - 90)
        return (f'<circle r="{r}" fill="{WHITE}" {p.S} stroke-width="10"/>' + "".join(f'<line x1="{math.cos(math.radians(q * 30)) * r * .8:.0f}" y1="{math.sin(math.radians(q * 30)) * r * .8:.0f}" x2="{math.cos(math.radians(q * 30)) * r * .9:.0f}" y2="{math.sin(math.radians(q * 30)) * r * .9:.0f}" {p.S} stroke-width="6"/>' for q in range(12))
                + f'<line x1="0" y1="0" x2="0" y2="{-r * .72:.0f}" {p.S} stroke-width="9"/><line x1="0" y1="0" x2="{math.cos(a) * r * .48:.0f}" y2="{math.sin(a) * r * .48:.0f}" {p.S} stroke-width="13"/><circle r="11" fill="{INK}"/>')
    for k, (n, h) in enumerate((("NEW YORK", 10), ("LONDON", 15), ("LAGOS", 16), ("SINGAPORE", 23))):
        x = 330 + k * 420
        c.item(sh, dial(h), x, 430, 1, None if k == 1 else t0 + .2 + k * .35, "pop")
        printed(c, sh, t0 + .1 if k == 1 else t0 + .4 + k * .35, n, x, 670, 42, "tag")


# "Its players come from all over the world," / "which brings fans from their home countries with them."
def players_world(c, sh, t0, t1):
    src = ("new_york", "sao", "lagos", "accra", "cairo", "tokyo", "buenos")
    g = world_map(c, sh, None, [(d, "london") for d in src], ((-125, 60), (165, -40)))
    x, y = g["points"]["london"]
    cols = (NAVY, MUSTARD, MONEY, RED, BLACK, "#2F5D9E", SKY)
    for k, d in enumerate(src):
        route(c, sh, g, f"{d}-london", t0, .9, BRICK, 6)
        fly(c, sh, g, f"{d}-london", t0 + .2 + k * .18, 1.7, shirt(cols[k]), .42, keep=False)
        q = g["points"][d]
        c.item(sh, person_bg(0, 0, .5, cols[k], (None, "#B98A62", "#8A5A3A", "#8A5A3A", "#C99A74", None, None)[k]), q[0], q[1] + 30, 1, W(c, "which", t0) + k * .13, "pop")
    c.item(sh, pl_badge(56), x, y, 1, None)


# "And the league has spent years investing in how its football is produced and distributed."
def produced(c, sh, t0, t1):
    PL.tv_gallery(sh)
    sh.add(f'<path d="M160 800 L1760 800 L1840 900 L80 900 Z" fill="#7F8D92" {p.S}/>' + rect(80, 900, 1760, 180, "#5E6D73", 6))
    a = char(c, sh, 620, 1000, 1.2, TVEXEC2, 1, "rest", "smile", t0, t1, 5)
    b = char(c, sh, 1300, 1000, 1.2, PLM, -1, "rest", "smile", t0, t1, 6)
    a.pose(t0 + .5, "point")
    b.look_at(t0 + .8, -.3, -1).pose(W(c, "produced", t0), "present")


# "None of those reasons explains it alone." / "Together, they reinforce each other."
def reinforce(c, sh, t0, t1):
    bg(sh)
    tt = W(c, "Together,", t0)
    icons = (Y.flag_en(120, 76), f'<g transform="scale(.62)">{shirt(RED)}</g>', f'<g transform="scale(.58)">{p.clock(100)}</g>',
             f'<g transform="scale(.75)">{p.football(66)}</g>', tv(110, 66, pitch_tv(110, 66), stand=False))
    pts = [(960 + 360 * math.cos(math.radians(-90 + 72 * k)), 560 + 340 * math.sin(math.radians(-90 + 72 * k))) for k in range(5)]
    for k in range(5):
        a, b = pts[k], pts[(k + 1) % 5]
        ux, uy = (b[0] - a[0]), (b[1] - a[1])
        arrow(c, sh, tt - .1 + k * .16, a[0] + ux * .3, a[1] + uy * .3, a[0] + ux * .7, a[1] + uy * .7, BRICK, -18, 11, .3)
    for k, (x, y) in enumerate(pts):
        c.item(sh, f'<circle r="104" fill="{WHITE}" {p.S}/>' + icons[k], x, y, 1, t0 + .02 + k * .3, "pop")
