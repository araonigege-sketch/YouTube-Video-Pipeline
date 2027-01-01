"""Part 5: fifteen minus five is ten, eight and a half of it in permission, and a concert-goer who doesn't like football."""
from stadia import *
from a2 import person_back, till


U = 46          # one million pounds, in pixels


# "So imagine a club earns £15 million from staging concerts in a season," / "and it costs £5 million to put them on. That leaves £10 million in profit."
def sums(c, sh, t0, t1):
    bg(sh)
    t15, t5, t10 = W(c, "£15", t0), W(c, "£5 million", t0), W(c, "£10", t0)
    sh.add(rect(300, 900, 1320, 14, INK, 0, 7))
    c.item(sh, guitar(.95, BRICK), 430, 820, 1, None)
    solid(c, sh, 800, 900, 300, 15 * U, MONEY, t15 - .3)
    printed(c, sh, t15 - .1, "£15m", 800, 540, 56, "card")
    i = c.item(sh, rect(-150, -5 * U, 300, 5 * U, BRICK, 6, 4) + T("£5m", 0, -5 * U / 2 + 18, 56, CREAM), 800, 900 - 10 * U, 1, t5 - .25, "fade")
    slide(c, i, t5 + .5, .8, 0, 0, 480, 10 * U)
    pen(c, sh, t10 - .15, "£10m", 1480 if False else 1400, 420, 190, INK, sfx="scribble")


# "Under an 85% threshold, that £10 million could allow the club to spend up to £8.5 million more on its squad that year."
def allow85(c, sh, t0, t1):
    bg(sh)
    te, t8 = W(c, "85%", t0), W(c, "£8.5", t0)
    for k in range(10):
        c.item(sh, rect(-62, -62, 124, 124, MONEY, 6, 10) + T("£1m", 0, 16, 40, CREAM), 330 + k * 140, 620, 1, None)
    i = c.uid("mk")
    w = 8.5 * 140 - 16
    c.item(sh, f'<path d="M0 0 V34 H{w / 2 - 20} L{w / 2} 66 L{w / 2 + 20} 34 H{w} V0" fill="none" stroke="{INK}" stroke-width="9" stroke-linejoin="round"/>', 268, 710, 1, te, "fade")
    printed(c, sh, te, "85%", 268 + w / 2, 830, 54, "tag")
    c.item(sh, rect(0, -70, 1.5 * 140 - 8, 140, "#E9DFC4", 0, 0, .78), 268 + w + 8, 620, 1, te + .15, "fade")
    pen(c, sh, t8 - .15, "£8.5m more", 960, 330, 180, INK, sfx="scribble")
    c.item(sh, shirt(WHITE, T("10", 0, 34, 70, SPN), .95), 1620, 330, 1, W(c, "squad", t0) - .1, "pop")


# "That’s only an illustration, and the distinction matters."
def illustration(c, sh, t0, t1):
    bg(sh, "desk")
    c.item(sh, rect(-420, -330, 840, 660, CREAM, 6, 8) + "".join(f'<circle cx="{x}" cy="-330" r="13" fill="{STEEL2}" {p.S} stroke-width="5"/>' for x in range(-360, 361, 80)) + T("EXAMPLE", 0, -210, 60)
           + "".join(f'<path d="M{-300 + k * 62} 120 h50 v-50 h-50 Z" fill="none" stroke="{INK}" stroke-width="5" stroke-dasharray="{"0" if k < 8 else "9 8"}"/>' for k in range(10)), 860, 560, 1, None, rot=-2)
    c.item(sh, g(rect(-16, -250, 32, 430, MUSTARD, 5, 4) + path("M-16 180 L0 232 L16 180 Z", CREAM) + rect(-16, -280, 32, 34, "#E08A7A", 5, 6)), 1500, 560, 1, t0 + .5, "right", rot=24)


# "A higher allowance isn’t the same as having £8.5 million in the bank."
def not_bank(c, sh, t0, t1):
    bg(sh, "wall")
    th = W(c, "having", t0)
    c.item(sh, rect(-330, -210, 660, 420, WHITE, 6, 8) + T("ALLOWANCE", 0, -110, 50) + T("£8.5m", 0, 60, 150), 520, 470, 1, None, rot=-2)
    c.item(sh, empty_safe(1.25), 1380, 920, 1, th - .2, "up")
    c.item(sh, T("≠", 0, 0, 190, BRICK), 980, 560, 1, W(c, "isn’t", t0) - .1, "pop")


def empty_safe(s=1.0):
    """A safe standing open, with one moth in it."""
    o = rect(-220, -440, 440, 420, INK2, 7, 18) + rect(-170, -390, 340, 320, "#1E2F38", 5, 6) + rect(-170, -236, 340, 12, GREY, 4) + rect(-190, -22, 60, 24, BLACK, 4) + rect(130, -22, 60, 24, BLACK, 4)
    o += path("M220 -430 L400 -480 V10 L220 -30 Z", "#56837F", 6) + f'<circle cx="316" cy="-236" r="38" fill="{STEEL}" {p.S}/>'
    return g(o + path("M-20 -300 q-34 -34 -44 4 q4 26 44 -4 q34 -34 44 4 q-4 26 -44 -4", "#C9BD9A", 4), s=s)


# "It’s permission to spend, not money to spend."
def permission(c, sh, t0, t1):
    bg(sh, "wall")
    tn = W(c, "not money", t0)
    c.item(sh, traffic(1.15, 0), 560, 760, 1, None)
    i = c.item(sh, traffic(1.15, 2), 560, 760, 1, W(c, "permission", t0) - .1, "fade", .15)
    a = char(c, sh, 1250, 1000, 1.45, SPEX, 1, "rest", "smile", t0, t1, 3)
    a.pose(tn - .1, "shrug").feel(tn, "flat") if False else a.pose(tn - .1, "shrug")
    for sd in (-1, 1):
        c.item(sh, path("M-16 -10 H16 L24 46 Q0 60 -24 46 Z", WHITE, 5), 1250 + sd * 72, 800, 1, tn, "grow", rot=-sd * 24)


# "And it isn’t a loophole." / "The rules were written this way on purpose, to reward clubs that grow their own income."
def on_purpose(c, sh, t0, t1):
    bg(sh, "wall")
    tp = W(c, "on purpose", t0)
    sh.add(rect(0, 800, 1920, 280, DARKWOOD, 5))
    a = char(c, sh, 520, 1000, 1.4, PLM, 1, "rest", "smile", t0, t1, 3)
    sh.add(rect(0, 820, 1920, 260, DARKWOOD, 5))
    c.item(sh, rect(-330, -300, 660, 600, WHITE, 6, 6) + logo("premierleague", 0, -215, 96) + "".join(rect(-250, y, w, 12, INK2, 0, 6, .25) for y, w in ((-130, 500), (-90, 460), (-50, 480), (150, 500), (190, 430))) + T("STADIUM INCOME", 0, 66, 46), 1250, 450, 1, None)
    ring(c, sh, tp - .2, 1250, 500, 280, 66, MONEY, 10)


def grow(c, sh, t0, t1):
    bg(sh, "sky", horizon=800)
    tg = W(c, "grow", t0)
    sh.add(path("M700 960 Q960 840 1220 960 Z", "#8A6A48", 5))
    i = c.item(sh, g(tree(1.0), 0, 0), 960, 900, 1.5, None)
    c.tween(i, t0 + .2, max(.8, t1 - t0 - .8), "translate(0 0) scale(.5)", "translate(0 0) scale(1.5)", "sine.inOut")
    a = char(c, sh, 470, 1000, 1.25, SPEX, 1, "present", "smile", t0, t1, 3)
    hx, hy = hand_xy(470, 1000, 1.25, "present")
    c.item(sh, can(.9), hx + 50, hy + 30, 1, None, rot=16)


def can(s=1.0):
    """A watering can."""
    return g(path("M-70 -60 H50 V70 H-70 Z", INK2) + path("M50 30 L150 -70 M134 -86 L170 -52", sw=16) + path("M-70 -40 Q-150 0 -70 56", sw=14), s=s)


# "But it does create a fascinating connection."
def thread(c, sh, t0, t1):
    bg(sh, "cork")
    tc = W(c, "fascinating", t0)
    c.item(sh, ticket("LIVE TONIGHT", 520, 250, "#E9A99A", g(guitar(.48), -60, 60, 1, 50)), 480, 420, 1, None, rot=-5)
    c.item(sh, rect(-170, -200, 340, 400, WHITE, 5, 4) + g(shirt(SPN, T("10", 0, 34, 70, WHITE), 1.35), 0, 10), 1450, 620, 1, t0 + .3, "pop", rot=4)
    stroke(c, sh, tc - .5, "M262 336 Q820 900 1450 440", .9, RED, 8, 1400)
    for x, y in ((262, 336), (1450, 440)):
        c.item(sh, f'<circle r="20" fill="{RED}" {p.S}/><circle cx="-6" cy="-6" r="6" fill="{WHITE}"/>', x, y, 1, None if x < 900 else t0 + .5, "pop")


# "The person buying a ticket to see a pop star at Tottenham’s stadium might have absolutely no interest in football."
def popfan(c, sh, t0, t1):
    """A moment: a fan of the singer, at home, and a football match on TV that nobody watches."""
    PL.base(sh, "#EAD9CF", "#C9AE8C", 800, "wall")
    tn = W(c, "absolutely", t0)
    sh.add(g(rect(-170, -230, 340, 460, "#4B3A66", 6, 4) + g(guitar(.7, GOLD), 0, 90) + T("LIVE", 0, -160, 66, CREAM), 620, 380))
    sh.add(g(telly(430, 250), 1500, 560) + rect(1260, 740, 480, 30, DARKWOOD, 5, 4) + rect(1290, 770, 26, 200, DARKWOOD, 5) + rect(1684, 770, 26, 200, DARKWOOD, 5))
    sh.add(rect(190, 760, 760, 190, "#8F6C8F", 6, 40) + rect(150, 690, 110, 270, "#8F6C8F", 6, 40) + rect(890, 690, 110, 270, "#8F6C8F", 6, 40)) if False else None
    a = char(c, sh, 960, 1010, 1.4, FANC, -1, "rest", "smile", t0, t1, 3)
    a.pose(t0 + .1, "hold")
    c.item(sh, phone("", .5, "#E9A2B4"), 960, 715, 1, None)
    a.look_at(t0 + .2, -.4, .8)
    c.item(sh, ticket("", 250, 120, "#E9A99A", g(guitar(.24), -50, 30, 1, 50)), 620, 720, 1, W(c, "ticket", t0) + .3, "pop", rot=-4)
    b = c.item(sh, p.football(13), 1420, 560, 1, None)
    slide(c, b, t0 + .6, 1.6, 0, 0, 130, -40)
    slide(c, b, t0 + 2.6, 1.2, 130, -40, 240, 30)
    a.pose(tn, "shrug") if False else a.shake_head(tn)


# "Yet part of the profit from that night" / "can create room in Tottenham’s football spending allowance."
def her_night(c, sh, t0, t1):
    f = concert(sh)
    sh.add(f)
    for k, (x, lk) in enumerate(((760, FANC), (1160, FANC2))):
        a = char(c, sh, x, 1290, 1.45, lk, 0, "celebrate", "smile", t0, t1, 4 + k)
        a.jump(t0 + .5 + k * .3)


def room(c, sh, t0, t1):
    PL.base(sh, "#E9E4D4", "#B9B4A4", 800, "wall")
    tr = W(c, "room", t0)
    sh.add(rect(200, 210, 1520, 34, DARKWOOD, 5, 6) + rect(200, 740, 1520, 44, DARKWOOD, 5, 6))
    for k in range(5):
        x = 360 + k * 300
        sh.add(f'<circle cx="{x}" cy="262" r="15" fill="{BRASS}" {p.S}/>')
        if k < 4:
            c.item(sh, shirt(LILY, T(str((1, 7, 9, 10)[k]), 0, 34, 70, SPN), 1.35, SPN), x, 420, 1, None)
    c.item(sh, f'<g transform="scale(1.35)"><path d="M-50 -90 L-24 -102 Q0 -84 24 -102 L50 -90 L96 -44 L62 -14 L52 -26 L52 100 L-52 100 L-52 -26 L-62 -14 L-96 -44 Z" fill="none" stroke="{MONEY}" stroke-width="7" stroke-dasharray="16 12"/></g>' + g(plus(70), 0, 10), 1560, 420, 1, tr - .1, "pop")
