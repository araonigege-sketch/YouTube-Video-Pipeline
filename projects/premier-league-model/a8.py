"""Part 8: Premier League Plus in Singapore, and why the league can afford to experiment."""
from bench import *
import places as PL


def app(w=1.0, col=PURPLE):
    """The league’s own service on a phone: the lion and a plus."""
    f = L("premierleague")
    return (f'<g transform="scale({w})">' + rect(-150, -290, 300, 580, BLACK, 6, 40) + rect(-128, -262, 256, 524, WHITE, 0, 22) + X.logo(f, 0, -110, 88)
            + f'<circle cy="70" r="66" fill="{col}" {p.S}/>' + f'<g transform="translate(0 70)">{plus(66, WHITE)}</g>' + rect(-76, 180, 152, 22, INK2, 0, 11, .35) + "</g>")


def l1app(w=1.0):
    return (f'<g transform="scale({w})">' + rect(-150, -290, 300, 580, BLACK, 6, 40) + rect(-128, -262, 256, 524, WHITE, 0, 22) + logo("ligue1", 0, -90, 210)
            + f'<circle cy="120" r="60" fill="{NAVY}" {p.S}/>' + f'<g transform="translate(0 120)">{plus(60, WHITE)}</g>' + "</g>")


# "And on 12 August 2026, it went one step further."
def step_further(c, sh, t0, t1):
    bg(sh, "wall")
    ts = W(c, "step", t0)
    c.item(sh, calendar("12 AUGUST", "2026", 1.25), 420, 330, 1, None)
    for k in range(3):
        sh.add(rect(1000 + k * 260, 880 - k * 130, 920 - k * 260, 200 + k * 130, CREAM, 6))
    ch = char(c, sh, 1130, 880, 1.2, PLM, 1, "rest", "smile", t0, t1, 11)
    ch.move(ts - .3, .6, 1390, 750)
    ch.pose(ts + .6, "celebrate").feel(ts + .6, "happy")


# "In Singapore,"
def singapore(c, sh, t0, t1):
    g = world_map(c, sh, None, [("london", "singapore")], ((-20, 60), (150, -20)))
    x, y = g["points"]["singapore"]
    u, v = g["points"]["london"]
    route(c, sh, g, "london-singapore", t0, .8, BRICK, 10)
    c.item(sh, pl_badge(60), u, v, 1, None)
    c.item(sh, p.pin(RED), x, y, 1, t0 + .5, "grow")
    c.item(sh, flag_sg(230, 153), x, y - 230, 1, t0 + .7, "pop")
    c.item(sh, app(.95), 1690, 400, 1, W(c, "Plus,", t0) - .3, "up")


# "it launched Premier League Plus, its own streaming service, built with its local broadcast partner, StarHub."
def launch(c, sh, t0, t1):
    bg(sh)
    ts = W(c, "StarHub.", t0)
    c.item(sh, app(1.35), 640, 540, 1, t0 + .02, "up")
    printed(c, sh, W(c, "Plus,", t0) - .2, "PREMIER LEAGUE+", 1300, 370, 72, "card")
    printed(c, sh, W(c, "streaming", t0) - .1, "ITS OWN STREAMING SERVICE", 1300, 520, 44, "plain")
    if L("starhub"):
        c.item(sh, rect(-250, -84, 500, 168, WHITE, 5, 16) + X.logo(L("starhub"), -170, 0, 130) + T("STARHUB", 60, 23, 64), 1300, 740, 1, ts - .3, "pop")
    else:
        c.item(sh, rect(-230, -66, 460, 132, "#3A8F55", 6, 16) + T("STARHUB", 0, 24, 66, WHITE), 1300, 740, 1, ts - .3, "pop")


# "Fans can watch all 380 matches live, with replays, documentaries and a 24-hour channel."
def all380(c, sh, t0, t1):
    bg(sh)
    tr, td, tc = W(c, "replays,", t0), W(c, "documentaries", t0), W(c, "24-hour", t0)
    c.item(sh, telly(620, 360), 480, 400, 1, None)
    pen(c, sh, W(c, "380", t0) - .1, "380 matches", 1310, 420, 160, INK, sfx="scribble")
    ic = (f'<path d="M34 -30 A46 46 0 1 0 46 10" fill="none" {p.S} stroke-width="12"/><path d="M14 -46 L46 -30 L22 -2 Z" fill="{INK}"/>',
          rect(-56, -14, 112, 66, WHITE, 5, 4) + f'<path d="M-56 -14 L50 -44 L56 -24 L-52 6 Z" fill="{BLACK}" {p.S} stroke-width="4"/>', T("24", 0, 26, 74))
    for k, (t, s_) in enumerate(((tr, ic[0]), (td, ic[1]), (tc, ic[2]))):
        c.item(sh, f'<circle r="100" fill="{WHITE}" {p.S}/>' + s_, 640 + k * 320, 850, 1, t - .1, "pop")


# "They can pay for a single day, a month or an entire season."
def passes(c, sh, t0, t1):
    bg(sh, "desk")
    for k, (w, tx) in enumerate((("day,", "DAY"), ("month", "MONTH"), ("season.", "SEASON"))):
        s_ = ticket("", 480, 300, (MUSTARD, SKY, "#B9A3C9")[k], f'<g transform="translate(-55 -30)">{logo("premierleague", 0, -10, 76)}</g>' + T(tx, -55, 104, 62))
        c.item(sh, s_, 400 + k * 560, 540, 1, None if k == 0 else W(c, w, t0) - .2, "up", rot=(-3, 0, 3)[k])


# "For the first time, the Premier League is operating its own direct-to-fan streaming service."
def direct(c, sh, t0, t1):
    bg(sh, "wall")
    td = W(c, "direct-to-fan", t0)
    c.item(sh, pl_badge(180), 390, 480, 1, None)
    arrow(c, sh, td - .4, 700, 480, 1130, 480, BRICK, 0, 18, .5)
    v = char(c, sh, 1430, 1000, 1.45, VIEWER, -1, "rest", "smile", t0, t1, 3)
    v.pose(td, "pointL").feel(td + .2, "happy")
    c.item(sh, app(.42), 1248, 690, 1, td - .05, "pop")
    printed(c, sh, td - .1, "DIRECT TO THE FAN", 945, 390, 46, "tag")


# "That matters because, until now, broadcasters have largely managed the commercial relationship with the viewer."
def middleman(c, sh, t0, t1):
    bg(sh, "wall")
    tb, tv_ = W(c, "broadcasters", t0), W(c, "viewer.", t0)
    a = char(c, sh, 330, 1000, 1.3, PLM, 1, "rest", "flat", t0, t1, 1)
    b = char(c, sh, 1000, 1000, 1.45, TVEXEC, 1, "rest", "smile", t0, t1, 2)
    v = char(c, sh, 1330, 1000, 1.3, VIEWER, -1, "rest", "smile", t0, t1, 3)
    c.item(sh, telly(250, 146, "sky", 56), 1000, 130, 1, tb - .1, "drop")
    b.pose(W(c, "managed", t0), "shake")
    v.pose(W(c, "managed", t0), "shakeL")
    coins_fly(c, sh, W(c, "commercial", t0), 1330, 560, 1000, 560, 6, .3, .6, 32, -70)
    a.look_at(tb, .7, 0).feel(tv_ - .3, "worried")


# "They know who subscribes, how much they’ll pay, and what makes them cancel."
def they_know(c, sh, t0, t1):
    bg(sh, "desk")
    page = lambda inner: rect(-218, -288, 460, 600, INK, 0, 8, .14) + rect(-230, -300, 460, 600, WHITE, 6, 8) + inner
    face = f'<g transform="translate(0 110)">{person_bg(0, 0, 2.0, "#2F5D9E", "#8A5A3A", "#22282C")}</g>' + rect(-140, 180, 280, 22, INK2, 0, 11, .35)
    pay = f'<g transform="scale(1.9)">{Y.price_tag("£")}</g>'
    canc = rect(-160, -56, 320, 112, RED, 6, 56) + T("CANCEL", 0, 19, 54, WHITE)
    for k, (w, s_) in enumerate((("who", face), ("how much", pay), ("what makes", canc))):
        c.item(sh, page(s_), 400 + k * 560, 540, 1, None if k == 0 else W(c, w, t0) - .15, "up", rot=(-3, 1, 3)[k])


# "Running its own service gives the league a chance to learn those things for itself."
def learns(c, sh, t0, t1):
    bg(sh, "wall")
    tl = W(c, "learn", t0)
    a = char(c, sh, 600, 1000, 1.45, PLM, 1, "rest", "smile", t0, t1, 1)
    c.item(sh, app(1.05), 1250, 560, 1, None)
    a.pose(t0 + .5, "present").feel(tl, "happy")
    for k in range(5):
        c.item(sh, f'<g transform="scale(.9)">{person_bg(0, 50, 1, ("#2F5D9E", RED, GOLD, CLARET, "#6E9C74")[k], (None, "#8A5A3A", "#DDB592", None, "#B98A62")[k])}</g>', (980, 1520, 980, 1520, 1680)[k], (330, 330, 600, 600, 465)[k], 1, tl - .6 + k * .25, "pop")


# "The chief executive, Richard Masters, has said"
def masters(c, sh, t0, t1):
    bg(sh, "wall")
    sh.add(rect(0, 0, 1920, 800, WHITE, 0) + "".join(f'<g opacity=".22">{X.logo(L("premierleague"), 170 + k * 320 + (r_ % 2) * 160, 120 + r_ * 200, 90)}</g>' for r_ in range(4) for k in range(6)) + f'<line x1="0" y1="800" x2="1920" y2="800" {p.S} stroke-width="5"/>')
    tm = W(c, "Richard", t0)
    if PH("masters"):
        pic(c, sh, tm - .2, "masters", "Richard Masters", 960, 500, 560, 600, -2)
        return
    c.item(sh, X.podium() + f'<g transform="translate(0 -170) scale(.62)">{pl_badge(140)}</g>', 960, 1080, 1.35, None)
    c.item(sh, rect(-430, -120, 860, 240, PURPLE, 7, 14) + T("RICHARD MASTERS", 0, 0, 78, WHITE) + T("CHIEF EXECUTIVE", 0, 74, 44, WHITE), 960, 230, 1, tm - .25, "drop")


# "the league is looking to learn how the model might be replicated around the world."
def replicated(c, sh, t0, t1):
    dst = ("cape", "sao", "lagos", "mumbai", "tokyo", "sydney")
    g = world_map(c, sh, None, [("singapore", d) for d in dst], ((-125, 60), (165, -40)))
    tr = W(c, "replicated", t0)
    x, y = g["points"]["singapore"]
    chip_ = f'<circle r="46" fill="{PURPLE}" {p.S}/>' + plus(48, WHITE)
    for k, d in enumerate(dst):
        route(c, sh, g, f"singapore-{d}", tr - .8 + k * .15, .9, BRICK, 7)
        q = g["points"][d]
        c.item(sh, chip_, q[0], q[1], .8, tr + .1 + k * .15, "pop")
    c.item(sh, chip_, x, y, 1.3, None)


# "There’s a revealing comparison."
def comparison(c, sh, t0, t1):
    bg(sh)
    c.item(sh, app(1.2), 620, 540, 1, None)
    c.item(sh, l1app(1.2), 1300, 540, 1, t0 + .5, "up")


# "France launched its own streaming service, Ligue 1 Plus, in 2025,"
def france(c, sh, t0, t1):
    g = eu_map(c, sh, {"France": "#9FB4D9"}, [], ((-5.5, 41.8), (10.0, 51.4)), dx=-280)
    tl = W(c, "Ligue", t0)
    x, y = g["points"]["paris"]
    c.item(sh, l1app(1.1), 1420, 520, 1, tl - .4, "up")
    printed(c, sh, W(c, "2025,", t0) - .1, "2025", 1420, 930, 52, "pill")
    c.item(sh, p.pin(NAVY), x, y, 1, t0 + .3, "drop")


# "but only after its broadcasting arrangements collapsed."
def collapsed(c, sh, t0, t1):
    bg(sh, "wall")
    tc = W(c, "collapsed.", t0)
    sh.add(rect(620, 760, 680, 40, DARKWOOD, 6, 8))
    ink = f'<path d="M-40 -170 L10 -60 L-34 10 L26 170" fill="none" stroke="{INK}" stroke-width="7"/>'
    scr = tv(560, 330, "", "#3B4650") + rect(-90, -110, 180, 220, WHITE, 0, 10) + logo("ligue1", 0, 0, 180)
    i = c.item(sh, scr, 960, 540, 1, None)
    c.item(sh, ink, 960, 540, 1, tc - .35, "fade", d=.1)
    c.tw(f'tl.to("#{i}",{{attr:{{transform:"translate(0 210) scale(1)"}},duration:.45,ease:"power2.in"}},{tc:.3f});') if False else None
    for k, (x, y) in enumerate(((560, 1010), (1360, 1000), (780, 1030), (1160, 1030))):
        c.item(sh, f'<path d="M-40 10 L-6 -26 L36 -8 L20 22 Z" fill="#8E999C" {p.S} stroke-width="5"/>', x, y, 1, tc - .2 + k * .08, "drop")


# "It was a rescue."
def rescue(c, sh, t0, t1):
    bg(sh, "sky", ground="#8FB8C4", horizon=720)
    b = (f'<circle r="190" fill="none" stroke="{INK}" stroke-width="102"/><circle r="190" fill="none" stroke="{WHITE}" stroke-width="90"/>'
         + "".join(f'<path d="M{190 * math.cos(math.radians(a - 18)):.0f} {190 * math.sin(math.radians(a - 18)):.0f} A190 190 0 0 1 {190 * math.cos(math.radians(a + 18)):.0f} {190 * math.sin(math.radians(a + 18)):.0f}" fill="none" stroke="{RED}" stroke-width="90"/>' for a in (45, 135, 225, 315)))
    c.item(sh, f'<circle r="140" fill="{WHITE}"/>' + logo("ligue1", 0, 0, 220) + b, 620, 540, 1.2, None)
    pen(c, sh, W(c, "rescue", t0) - .15, "a rescue", 1390, 400, 170, INK, sfx="scribble")


# "The Premier League is experimenting while its traditional business is still strong."
def experiment(c, sh, t0, t1):
    bg(sh, "wall")
    tt = W(c, "traditional", t0)
    sh.add(desk(640, 800, 620))
    fl = f'<path d="M-24 -190 V-110 L-86 0 Q-94 16 -74 16 H74 Q94 16 86 0 L24 -110 V-190 Z" fill="{WHITE}" {p.S}/><path d="M-58 -46 L-86 0 Q-94 16 -74 16 H74 Q94 16 86 0 L58 -46 Z" fill="#B9A3C9" {p.S} stroke-width="5"/>' + rect(-34, -206, 68, 22, WHITE, 5, 8) + f'<g transform="translate(0 -14)">{plus(30, WHITE)}</g>'
    a = char(c, sh, 400, 1000, 1.3, PLM, 1, "rest", "smile", t0, t1, 1)
    c.item(sh, fl, 700, 784, 1.1, None)
    a.pose(t0 + .4, "present")
    for k, n in enumerate((10, 16, 16, 10)):
        c.item(sh, bundle(n, 180), 1130 + k * 200, 1000, 1, tt - .4 + k * .15, "up")


# "And timing matters."
def timing(c, sh, t0, t1):
    bg(sh)
    c.item(sh, p.clock(300), 960, 540, 1, None)


# "The NBC deal in the United States runs until 2028. The British deal runs until 2029."
def timeline(c, sh, t0, t1):
    bg(sh)
    tb, t8, t9 = W(c, "The British", t0), W(c, "2028.", t0), W(c, "2029.", t0)
    x = {2026: 620, 2027: 900, 2028: 1180, 2029: 1460}
    sh.add(rect(560, 860, 1000, 10, INK, 0, 5) + "".join(rect(v - 4, 844, 8, 42, INK, 0, 3) + T(str(y), v, 940, 46) for y, v in x.items()))
    for y, n, end, t, col, tt in ((360, "NBC", 1180, t0 + .02, "#8FB0D0", t8), (620, "SKY", 1460, tb, EURO, t9)):
        if n == "NBC":
            c.item(sh, (rect(-140, -70, 280, 140, WHITE, 5, 14) + (logo("nbc", 0, -22, 70, 200) + T("NBC", 0, 52, 40) if L("nbc") else T("NBC", 0, 26, 72))), 380, y, 1, None if y == 360 else t, "pop")
        else:
            c.item(sh, rect(-140, -70, 280, 140, WHITE, 5, 14) + flag_gb(160, 88), 380, y, 1, t, "pop")
        k = c.uid("tl")
        w = end - 580
        dot = lambda: c.item(sh, f'<circle r="20" fill="{RED}" {p.S} stroke-width="5"/>', end, y, 1, tt - .1, "pop")
        sh.add(f'<g transform="translate(580 {y})"><g id="{k}" transform="scale(0.001 1)">' + rect(0, -44, w, 88, col, 6, 10) + "</g></g>")
        if t + 1.6 <= sh.t0:                   # the bar is already there in the second half
            c.tw(f'tl.set("#{k}",{{opacity:1,attr:{{transform:"scale(1 1)"}}}},{sh.t0:.3f});')
            dot()
            continue
        c.tw(f'tl.set("#{k}",{{opacity:0,attr:{{transform:"scale(0.001 1)"}}}},{sh.t0:.3f});tl.set("#{k}",{{opacity:1}},{t + .4:.3f});tl.fromTo("#{k}",{{attr:{{transform:"scale(0.001 1)"}}}},{{attr:{{transform:"scale(1 1)"}},duration:1.2,ease:"power2.inOut",immediateRender:false}},{t + .4:.3f});')
        c.mark(t + .4)
        dot()


# "The clever part is that the Premier League doesn’t necessarily need to replace its broadcasters" / "for this experiment to be valuable."
def no_replace(c, sh, t0, t1):
    bg(sh, "wall")
    tr, tf = W(c, "replace", t0), W(c, "for this", t0)
    for k, n in enumerate(("sky", "TNT SPORTS", "bbc")):
        c.item(sh, telly(360, 212, n, (84, None, 56)[k]), 370 + k * 470, 250, 1, None if k == 0 else t0 + .1 + k * .2, "pop")
    a = char(c, sh, 840, 1010, 1.2, PLM, 0, "rest", "smile", t0, t1, 1)
    a.pose(tf - .1, "present")
    c.item(sh, app(.62), 1680, 270, 1, tf - .15, "pop")
    a.look_at(tr, 0, -1).look_at(tf, .8, -.6)


# "It just needs to become less dependent on having no alternative."
def alternative(c, sh, t0, t1):
    PL.corridor(sh)
    tn = W(c, "alternative.", t0)
    sh.add(PL.door(560, 830, 260, 480, DARKWOOD, "BROADCASTERS"))
    d = f'<g transform="translate(1360 0)">{PL.door(0, 830, 260, 480, DARKWOOD, "")}</g>'
    sh.add(PL.door(1360, 830, 260, 480, PURPLE, ""))
    c.item(sh, f'<g transform="translate(-1360 -830)">{PL.door(1360, 830, 260, 480, PURPLE, "OWN SERVICE", INK, 1, chr(60) + "g transform=" + chr(34) + "translate(0 -250)" + chr(34) + chr(62) + app(.5) + "</g>")}</g>', 1360, 830, 1, tn - .8, "fade", d=.25)
    a = char(c, sh, 960, 1010, 1.25, PLM, -1, "rest", "flat", t0, t1, 1)
    a.look_at(tn - .6, .8, 0).pose(tn - .4, "point").feel(tn - .3, "happy")


# "Of course, there are real risks."
def risks(c, sh, t0, t1):
    bg(sh)
    c.item(sh, f'<path d="M0 -300 L320 250 Q330 280 296 280 H-296 Q-330 280 -320 250 Z" fill="{MUSTARD}" {p.S} stroke-width="14" stroke-linejoin="round"/>' + rect(-26, -130, 52, 230, INK, 0, 22) + f'<circle cy="178" r="34" fill="{INK}"/>', 960, 540, 1, None)


# "A streaming business brings technology costs, piracy and the expense of finding subscribers."
def three_costs(c, sh, t0, t1):
    bg(sh)
    rack = "".join(rect(-90, -130 + k * 66, 180, 54, INK2, 5, 6) + f'<circle cx="-62" cy="{-103 + k * 66}" r="9" fill="{MUSTARD}"/><circle cx="-34" cy="{-103 + k * 66}" r="9" fill="{MONEY}"/>' + rect(0, -108 + k * 66, 66, 10, CREAM, 0, 5) for k in range(4))
    flag = f'<line x1="-110" y1="-130" x2="-110" y2="140" {p.S} stroke-width="14"/><path d="M-104 -124 Q-20 -160 40 -124 T150 -124 V30 Q90 60 20 30 T-104 30 Z" fill="{BLACK}" {p.S}/><circle cx="24" cy="-66" r="34" fill="{WHITE}"/>' + rect(2, -44, 44, 26, WHITE, 0, 6) + f'<circle cx="12" cy="-68" r="9" fill="{BLACK}"/><circle cx="37" cy="-68" r="9" fill="{BLACK}"/><path d="M-20 -8 L68 22 M68 -8 L-20 22" stroke="{WHITE}" stroke-width="11" stroke-linecap="round"/>'
    horn = f'<path d="M-90 -34 L60 -110 V110 L-90 34 Z" fill="{BRICK}" {p.S}/>' + rect(-124, -34, 40, 68, WHITE, 6, 8) + f'<path d="M-70 40 L-50 130 H-16 L-30 56" fill="{INK2}" {p.S}/><path d="M96 -60 L140 -88 M106 0 H160 M96 60 L140 88" {p.S} stroke-width="12"/>'
    for k, (w, s_, tx) in enumerate((("technology", rack, "TECHNOLOGY"), ("piracy", flag, "PIRACY"), ("expense", horn, "FINDING SUBSCRIBERS"))):
        t = W(c, w, t0) - .2
        x = 400 + k * 560
        c.item(sh, s_, x, 480, 1.3, None if k == 0 else t, "pop")
        printed(c, sh, t + .15, tx, x, 780, 42 if k == 2 else 46, "tag")


# "A conventional broadcast contract can provide predictable, guaranteed income."
def guaranteed(c, sh, t0, t1):
    bg(sh, "desk")
    tp = W(c, "predictable,", t0)
    s_, _ = big_sheet(560, 780, 8, "TV CONTRACT")
    c.item(sh, s_, 480, 540, 1, None, rot=-2)
    for k in range(4):
        c.item(sh, bundle(6, 190), 960 + k * 230, 700, 1, tp - .4 + k * .35, "up")
    pen(c, sh, W(c, "guaranteed", t0) - .1, "guaranteed", 1305, 380, 150, CREAM, sfx="scribble")


# "There’s no evidence yet that a global Premier League service would make more money than the deals it already has."
def no_evidence(c, sh, t0, t1):
    bg(sh)
    td = W(c, "than the deals", t0)
    c.item(sh, Y.scale(f'<g transform="translate(0 -118)">{app(.42).replace("scale(0.42)", "scale(.42)")}</g>', "", 9), 960, 960, 1.3, None)
    c.item(sh, T("?", 0, 60, 190, BRICK), 360, 330, 1, W(c, "global", t0) - .2, "pop")
    c.item(sh, bundle(9, 190), 1352, 640, 1, t0 + .35, "drop")
    c.item(sh, bundle(3, 190), 1352, 415, 1, td - .1, "drop")
