"""Part 2: the projector winds back to April 1974 (mud, the backheel, the radio, the parade), the bare office of a club
with nothing to lose, then today: the counting room where the club's money comes in."""
from common import *  # noqa: F401,F403
from places import *  # noqa: F401,F403


def projector(c, sh, t0, t1):
    """The host threads a projector; the screen on the wall lights up with the year."""
    sh.surface = "wall"
    sh.add(rect(0, 0, 1920, 1080, "#A9BAC0", 0) + rect(0, 850, 1920, 230, "#B09A78", 0) + f'<line x1="0" y1="850" x2="1920" y2="850" {p.S} stroke-width="5"/>' + rect(760, 90, 960, 600, BLACK, 6, 8))
    on = c.item(sh, rect(784, 114, 912, 552, "#F3E6C4", 0, 4), 0, 0, 1, t0 + .5, "fade")
    beam = c.item(sh, f'<path d="M600 742 L784 114 L784 666 Z" fill="#F6E7B0" opacity=".22"/>', 0, 0, 1, t0 + .5, "fade")
    h = char(c, sh, 300, 1030, 1.35, HOST, 1, "rest", "smile", t0, t1, 1)
    sh.add(rect(450, 830, 260, 24, DARKWOOD, 5, 4) + rect(480, 854, 18, 200, DARKWOOD, 4) + rect(662, 854, 18, 200, DARKWOOD, 4)
           + rect(490, 700, 150, 130, INK2, 6, 8) + rect(640, 726, 44, 36, GREY, 5, 4))
    for x in (510, 620):
        i = c.uid("rl")
        sh.add(f'<g transform="translate({x} 650)"><g id="{i}" transform="rotate(0)"><circle r="54" fill="{BLACK}" {p.S} stroke-width="5"/>' + "".join(f'<circle cx="{32 * math.cos(a):.0f}" cy="{32 * math.sin(a):.0f}" r="12" fill="#5E6C72"/>' for a in (0, 1.257, 2.513, 3.77, 5.027)) + '</g></g>')
        c.tw(f'tl.fromTo("#{i}",{{attr:{{transform:"rotate(0)"}}}},{{attr:{{transform:"rotate(-720)"}},duration:{t1 - t0:.2f},ease:"none",immediateRender:false}},{t0:.3f});')
    h.pose(t0 + .2, "shake").look_at(t0 + .6, .8, -.5)
    tl = W(c, "the last time", t0)
    ys = ["2026", "2006", "1986", "1974"]
    for k, y in enumerate(ys):
        a = t0 + .6 + k * max(.3, (tl - t0 - .5) / 3)
        i = c.item(sh, T(y, 0, 80, 230, INK if k < 3 else BRICK), 1240, 390, 1, a, "fade", d=.08)
        if k < 3:
            c.hide(i, t0 + .6 + (k + 1) * max(.3, (tl - t0 - .5) / 3) - .05, .05)
    h.feel(tl, "shocked")


def rel74(c, sh, t0, t1):
    """April 1974, a muddy Old Trafford: the name plate drops off the First Division board."""
    pitch(sh, False, "OLD TRAFFORD", "#7A4A34", 1, None, True, True, 3)
    ta, tr = W(c, "April 1974,", t0), W(c, "were relegated", t0)
    c.item(sh, calendar("APRIL", "1974", .95), 230, 330, 1, ta - .2, "pop")
    sh.add(rect(620, 90, 680, 420, "#2F5A3E", 8, 8) + rect(620, 90, 680, 74, "#234630", 6, 8) + T("FIRST DIVISION", 960, 144, 46, CREAM)
           + "".join(rect(660, 184 + k * 60, 600, 48, "#E9DFC4", 4, 4) + rect(690, 198 + k * 60, 260 + (k * 61) % 160, 20, "#B9AD90", 0, 4) for k in range(4)))
    i = c.item(sh, rect(-300, -26, 600, 54, RED, 4, 4) + T("MANCHESTER UNITED", 0, 14, 38, WHITE), 960, 452, 1, None)
    c.tween(i, tr - .05, .3, "translate(0 0) rotate(0)", "translate(0 6) rotate(9)", "power2.in")
    c.tween(i, tr + .4, .6, "translate(0 6) rotate(9)", "translate(60 420) rotate(24)", "power2.in")
    c.sfx_at(tr + .9, "thud")
    for k, (x, y, s) in enumerate(((330, 1000, 1.05), (640, 960, .95), (1440, 960, .98), (1700, 1010, 1.06))):
        u = player(c, sh, "united74", x, y, s, 1 if x < 960 else -1, "rest", "flat", None, [0, 1, 2, 3][k], t0, t1, 10 + k, skin=None, hair=("long", "side", "long", "curly")[k])
        u.look_at(ta + .2, .6 if x < 960 else -.6, -.7)
        u.feel(tr + .3, "sad").pose(tr + .4 + k * .12, ("hips", "facepalm", "facepalm", "hips")[k])


def backheel(c, sh, t0, t1):
    """The moment people remember: a City player, back to goal, backheels it in; Denis Law's photograph lands."""
    pitch(sh, False, "OLD TRAFFORD", "#7A4A34", 1, None, True, True, 4, hoard_at=(330,))
    tl, tb, tc = W(c, "Denis Law,", t0), W(c, "backheeling", t0), W(c, "Manchester City", t0)
    sh.add(goal(1430, 800, 1.35))
    k_ = player(c, sh, "united74", 1590, 830, .92, -1, "rest", "o", None, 0, t0, t1, 20, hair="side", shirt="#5C9A57", skin=None)
    d = player(c, sh, "united74", 720, 930, 1.0, 1, "rest", "flat", None, 0, t0, t1, 21, hair="long", skin=None)
    s = player(c, sh, "city74", 1010, 1000, 1.2, -1, "rest", "flat", None, 0, t0, t1, 22, hair="side", skin=None, hair_color="#C9A15E")
    ball = c.uid("bl")
    sh.add(f'<g id="{ball}" transform="translate(560 1000)">{p.football(30)}</g>')
    c.tw(f'tl.fromTo("#{ball}",{{attr:{{transform:"translate(560 1000)"}}}},{{attr:{{transform:"translate(985 1000)"}},duration:.8,ease:"power1.out",immediateRender:false}},{tb - 1.0:.3f});'
         f'tl.fromTo("#{ball}",{{attr:{{transform:"translate(985 1000)"}}}},{{attr:{{transform:"translate(1440 760)"}},duration:.55,ease:"power1.out",immediateRender:false}},{tb + .1:.3f});')
    c.mark(tb)
    s.look_at(tb - .8, -.8, .8)
    s.pose(tb - .1, None, .2, legR=38, lean=-6)
    s.pose(tb + .35, None, .3, legR=3, lean=0)
    k_.pose(tb + .2, "celebrate", .25).feel(tb + .3, "sad")
    k_.pose(tb + .9, "facepalm")
    d.pose(tb + .5, "facepalm").feel(tb + .5, "sad")
    s.pose(tc + .1, "facepalm").feel(tc, "sad")
    pic(c, sh, tl - .15, "law", "Denis Law, 2011", 300, 330, 400, 400, -4)


def elsewhere(c, sh, t0, t1):
    """Around a transistor radio on the terrace: the other scores come in; they were going down regardless."""
    terrace_street(sh)
    tr, tg = W(c, "results elsewhere", t0), W(c, "going down", t0)
    sh.add(rect(800, 860, 320, 24, DARKWOOD, 5, 4) + rect(830, 884, 18, 150, DARKWOOD, 4) + rect(1072, 884, 18, 150, DARKWOOD, 4))
    sh.add(rect(850, 730, 220, 130, "#A8443B", 6, 12) + f'<circle cx="910" cy="796" r="42" fill="{BLACK}" {p.S} stroke-width="5"/>' + "".join(f'<circle cx="{910 + dx}" cy="{796 + dy}" r="4" fill="{GREY}"/>' for dx in (-18, 0, 18) for dy in (-18, 0, 18)) + rect(970, 756, 84, 26, CREAM, 4, 3) + f'<circle cx="1012" cy="820" r="18" fill="{BRASS}" {p.S} stroke-width="4"/><line x1="1050" y1="730" x2="1110" y2="610" {p.S} stroke-width="5"/>')
    arcs = c.item(sh, "".join(f'<path d="M{-20 - k * 26} {-20 - k * 26} A{30 + k * 36} {30 + k * 36} 0 0 1 {20 + k * 26} {-20 - k * 26}" fill="none" stroke="{MUSTARD}" stroke-width="8" stroke-linecap="round"/>' for k in range(3)), 960, 712, 1, tr - .3, "fade")
    looks = [dict(FAN_C, hair="long", scarf=RED), dict(GRANDAD, hair="side", glasses=False), dict(FAN_D, scarf=RED), dict(FAN_B)]
    for k, (x, lk) in enumerate(zip((330, 590, 1330, 1600), looks)):
        f = char(c, sh, x, 1030, 1.25, lk, 1 if x < 960 else -1, "rest", "flat", t0, t1, 30 + k)
        f.look_at(t0 + .1, .8 if x < 960 else -.8, .6)
        f.feel(tr + .2 + k * .1, "worried")
        f.pose(tg + k * .1, ("facepalm", "shrug", "facepalm", "hips")[k]).feel(tg, "sad")


def parade75(c, sh, t0, t1):
    """Straight back up: Tommy Docherty's side ride the terrace streets with the Second Division trophy."""
    terrace_street(sh)
    td, ts, tb = W(c, "Tommy Docherty,", t0), W(c, "Second Division", t0), W(c, "came straight", t0)
    g = c.uid("bus")
    sh.add(f'<g id="{g}" data-bleed="1" transform="translate(-1500 0)">')
    for k, x in enumerate((760, 960, 1160, 1360)):
        u = player(c, sh, "united74", x, 860, .85, 1, "celebrate" if k in (0, 3) else "rest", "grin", None, k, t0, t1, 40 + k, skin=None, hair=("long", "curly", "side", "long")[k])
        if k == 1:
            u.pose(t0 + .1, "holdup")
        u.jump(ts + k * .12, 26).jump(tb + k * .12, 26)
    hx, hy = hand_xy(960, 860, .85, "holdup")
    sh.add(f'<g transform="translate({hx:.0f} {hy:.0f}) scale(.5)">{Y.trophy("big", "#C9D2D4")}</g>')
    sh.add(f'<path d="M620 690 L1500 690 L1500 960 L620 960 Z" fill="{RED}" {p.S}/>' + rect(620, 676, 880, 20, WHITE, 5, 6) + rect(640, 800, 840, 70, WHITE, 5, 4) + T("SECOND DIVISION CHAMPIONS", 1060, 848, 42, RED)
           + "".join(rect(660 + k * 136, 716, 116, 66, "#CFE0DC", 4, 6) for k in range(6)) + "".join(f'<circle cx="{x}" cy="966" r="54" fill="{BLACK}" {p.S}/><circle cx="{x}" cy="966" r="22" fill="{GREY}"/>' for x in (790, 1330)) + '</g>')
    c.tw(f'tl.fromTo("#{g}",{{attr:{{transform:"translate(-1500 0)"}}}},{{attr:{{transform:"translate(0 0)"}},duration:2.2,ease:"power2.out",immediateRender:false}},{t0 + .05:.3f});')
    for k, (x, lk) in enumerate(((1610, FAN_B), (1770, dict(KID, scarf=RED)))):
        f = char(c, sh, x, 1050, 1.05 if k == 0 else .8, lk, -1, "rest", "grin", t0, t1, 46 + k)
        f.pose(t0 + 1.6 + k * .2, "wave").wave(t0 + 1.9 + k * .2, 4)
    for q in range(3):
        c.item(sh, "".join(f'<rect x="{(k * 97 + q * 53) % 860 - 430}" y="{(k * 61 + q * 37) % 230 - 115}" width="16" height="10" rx="3" transform="rotate({k * 37} {(k * 97 + q * 53) % 860 - 430} {(k * 61 + q * 37) % 230 - 115})" fill="{[RED, WHITE, MUSTARD][k % 3]}"/>' for k in range(12)), 1060, 380, 1, (ts + .3, tb - .1, tb + .4)[q], "drop")
    pic(c, sh, td - .1, "docherty", "Tommy Docherty, 2017", 290, 330, 400, 380, -4)


def office_scene(c, sh, then: bool):
    """The same club office, then and now: only what hangs on the wall changes."""
    base(sh, "#EDE3C8" if then else "#C9D3D6", "#C2AA84" if then else "#AFB9BB", 810, "wood" if then else "wall")
    if then:
        sh.add("".join(f'<path d="M{x} 0 L{x} 788" stroke="#DCCDA6" stroke-width="30" opacity=".5"/>' for x in range(40, 1920, 120)))


def nothing_to_lose(c, sh, t0, t1):
    """1974: a kettle, a typewriter and three empty hooks: no television deal, no Champions League, no sponsors."""
    office_scene(c, sh, True)
    sh.add(sign("1974", 190, 76, INK2, WHITE, 46).join(('<g transform="translate(190 100)">', "</g>")))
    tt = [W(c, "Premier League television", t0), W(c, "Champions League", t0), W(c, "global sponsorship", t0)]
    for k, (x, n, a) in enumerate(((480, "TV DEAL", tt[0]), (960, "CHAMPIONS LEAGUE", tt[1]), (1440, "GLOBAL SPONSORS", tt[2]))):
        sh.add(f'<rect x="{x - 200}" y="200" width="400" height="230" rx="10" fill="#F8F2E2" stroke="{INK}" stroke-width="5" stroke-dasharray="16 14"/><circle cx="{x}" cy="184" r="9" fill="{BRASS}" {p.S} stroke-width="3"/>')
        c.item(sh, T("NO", 0, -20, 60, BRICK) + T(n, 0, 44, 36 if len(n) < 10 else 32, INK), x, 310, 1, a - .15, "pop")
    m = char(c, sh, 700, 1050, 1.3, dict(hair="side", hair_color="#5A4632", **C.executive("camel", tie=RED, pocket=None)), 1, "rest", "flat", t0, t1, 50)
    s = char(c, sh, 1240, 1050, 1.3, dict(CLERK, glasses=True), -1, "rest", "smile", t0, t1, 51)
    sh.add(desk(960, 830, 1000))
    c.item(sh, rect(-65, 0, 130, 90, WHITE, 4) + "".join(rect(-45, 14 + q * 16, 90 - q * 14, 6, "#C2CACA", 0, 3) for q in range(2)), 1165, 690, 1, t0 + .7, "up")
    c.item(sh, "".join(f'<path d="M{x} 0 q -14 -20 0 -40 q 14 -20 0 -40" fill="none" stroke="{WHITE}" stroke-width="8" stroke-linecap="round"/>' for x in (-16, 14)), 662, 750, 1, t0 + 1.9, "fade")
    sh.add(rect(1080, 750, 170, 80, INK2, 5, 8) + rect(620, 772, 80, 58, "#C9D2D4", 5, 10) + f'<path d="M700 790 q 30 -4 26 -30 M640 772 q 20 -30 40 0" fill="none" {p.S} stroke-width="6"/>')
    for k, a in enumerate(tt):
        m.look_at(a - .1, (-.6, .4, .9)[k], -.9)
    m.pose(tt[0], "shrug").pose(tt[1] + .3, "rest").pose(tt[2] + .3, "shrug")
    s.pose(tt[1], "think").pose(tt[2], "shrug").mouth(tt[2], "grin")


def all_three(c, sh, t0, t1):
    """2026: the same room, the same three places on the wall, all filled."""
    office_scene(c, sh, False)
    sh.add(sign("2026", 190, 76, RED, WHITE, 46).join(('<g transform="translate(190 100)">', "</g>")))
    ta = W(c, "all three.", t0)
    pics = [rect(-190, -115, 380, 230, BLACK, 6, 10) + rect(-176, -101, 352, 202, "#6FA36A", 0, 4) + f'<line x1="0" y1="-101" x2="0" y2="101" stroke="{WHITE}" stroke-width="5"/><circle r="44" fill="none" stroke="{WHITE}" stroke-width="5"/>' + f'<g transform="translate(-120 -66)">{logo("premierleague", 0, 0, 44)}</g>',
            rect(-200, -115, 400, 230, NAVY, 6, 10) + "".join(f'<path transform="translate({130 * math.cos(q):.0f} {78 * math.sin(q):.0f}) scale(.5)" d="M0 -30 l 9 20 l 22 2 l -17 14 l 6 22 l -20 -12 l -20 12 l 6 -22 l -17 -14 l 22 -2 Z" fill="{WHITE}"/>' for q in [z * math.pi / 4 for z in range(8)]) + T("CHAMPIONS", 0, -4, 36, WHITE) + T("LEAGUE", 0, 34, 36, WHITE),
            rect(-200, -115, 400, 230, WHITE, 6, 10) + f'<g transform="translate(-90 0)">{crest("adidas", 84)}</g>' + T("SPONSORS", 84, 14, 34, INK)]
    for k, x in enumerate((480, 960, 1440)):
        c.item(sh, pics[k], x, 315, 1, t0 + .3 + k * max(.35, (ta - t0 - .5) / 3), "pop")
    m = char(c, sh, 700, 1050, 1.3, CHIEF, 1, "rest", "smile", t0, t1, 52)
    s = char(c, sh, 1240, 1050, 1.3, CFO, -1, "rest", "flat", t0, t1, 53)
    sh.add(desk(960, 830, 1000) + rect(1090, 730, 150, 96, BLACK, 5, 8) + rect(620, 740, 130, 84, BLACK, 5, 8))
    m.pose(ta - .2, "present").look_at(t0 + .5, .5, -.9)
    s.feel(ta + .2, "worried").look_at(ta, -.6, -.7)


# ---------------------------------------------------------------- the counting room: three pipes, three jars
JARS = ((470, "COMMERCIAL", 317.3, RED), (960, "BROADCASTING", 206.8, "#4B2A66"), (1450, "MATCHDAY", 153.5, MONEY))
BASE_, JH, JW = 850, 470, 290


def jars(c, sh, fills, labels=(1, 1, 1), t_labels=None):
    """fills = [(h0, h1, t, d)] in £m; the glass is drawn over the coins."""
    counting_room(sh)
    for (x, n, v, col), (h0, h1, t, d) in zip(JARS, fills):
        sh.add(rect(x - 42, 0, 84, 200, BRASS, 6) + rect(x - 60, 190, 120, 34, BRASS, 6, 6))
    for k, ((x, n, v, col), (h0, h1, t, d)) in enumerate(zip(JARS, fills)):
        level(c, sh, x, BASE_ - 6, JW - 14, h0 * 1.22, h1 * 1.22, t, d, MUSTARD)
        sh.add(glass_jar(x, BASE_, JW, JH) + rect(x - 200, 850, 400, 26, DARKWOOD, 5, 4))
        sh.add(f'<g transform="translate({x} 925)">{sign(n, 316, 60, col, WHITE, 34)}</g>')


def count_enter(c, sh, t0, t1):
    """The host carries a lamp down into the counting room: this is where the money comes in."""
    jars(c, sh, [(v * .16, v * .16, t0, .1) for *_, v, _ in JARS])
    th = W(c, "how the club", t0)
    h = char(c, sh, -160, 1060, 1.2, HOST, 1, "rest", "smile", t0, t1, 60)
    h.walk(t0 + .05, t0 + 2.0, 715)
    h.pose(th - .1, "present").look_at(th, .6, -.6)
    h.nod(W(c, "makes its", t0)).feel(W(c, "makes its", t0), "happy")
    for k, (x, *_r) in enumerate(JARS):             # a first coin drops from each pipe while he walks in
        coins_fly(c, sh, t0 + .7 + k * .7, x, 210, x, 780, 1, .16, .5, 20, 0)
        c.mark(t0 + .7 + k * .7)
    for k, (x, *_r) in enumerate(JARS):
        coins_fly(c, sh, th + k * .8, x, 210, x, 780, 4, .16, .5, 20, 0)


def total_677(c, sh, t0, t1):
    """The year's takings weighed: £677.6 million, with the European nights switched off."""
    office(sh, win=False, cabinets=False, planner=False)
    tm, te = W(c, "£677.6 million,", t0), W(c, "without their", t0)
    ty = W(c, "30 June 2026,", t0)
    c.item(sh, calendar("30 JUNE", "2026", .95), 230, 260, 1, ty - .2, "pop")
    sh.add(rect(1290, 90, 520, 340, BLACK, 8, 10))
    a = c.item(sh, rect(1306, 106, 488, 308, NIGHT, 0, 4) + f'<g transform="translate(1550 404) scale(.5)">{p.stadium(860, crowd=False)}</g>', 0, 0, 1, None)
    c.item(sh, sign("NO EUROPE", 360, 74, BRICK, WHITE, 42), 1550, 176, 1, te + .4, "pop")
    f = char(c, sh, 1330, 1050, 1.3, CFO, -1, "rest", "smile", t0, t1, 61)
    k_ = char(c, sh, 440, 1050, 1.3, CLERK, 1, "rest", "smile", t0, t1, 62)
    sh.add(rect(560, 960, 640, 40, INK2, 6, 8) + rect(620, 1000, 520, 80, "#5E6C72", 6, 8) + rect(780, 1008, 200, 56, BLACK, 4, 6))
    for k in range(3):
        c.item(sh, notes_stack(9 + (k == 1) * 3, 180), 680 + k * 200, 958, 1, t0 + .5 + k * .7, "drop")
    label(c, sh, tm - .1, "£677.6 MILLION", 880, 480, "pill", 70, sfx="cash")
    k_.look_at(t0 + .4, .8, .3).pose(tm, "celebrate").mouth(tm, "grin")
    f.pose(tm, "hips")
    f.look_at(te + .3, .8, -.9).feel(te + .5, "calm")
    k_.pose(te + .3, "rest")


def jars_fill(c, sh, t0, t1):
    """The jars fill to scale. The surprise: it is not television that fills highest."""
    tn, tc, a1, a2, a3 = W(c, "didn’t come from", t0), W(c, "commercial deals:", t0), W(c, "£317.3", t0), W(c, "£206.8", t0), W(c, "£153.5", t0)
    q = .12
    jars(c, sh, [(317.3 * q, 317.3, tc - .1, 1.3), (206.8 * q, 206.8, a2 - .5, 1.0), (153.5 * q, 153.5, a3 - .5, 1.0)])
    coins_fly(c, sh, tc - .2, 470, 210, 470, 700, 7, .15, .45, 20, 0)
    coins_fly(c, sh, a2 - .6, 960, 210, 960, 720, 5, .15, .45, 20, 0)
    coins_fly(c, sh, a3 - .6, 1450, 210, 1450, 740, 4, .15, .45, 20, 0)
    i = c.item(sh, p.tv(240, 160, "#6FA36A", f'<line x1="0" y1="-60" x2="0" y2="60" stroke="{WHITE}" stroke-width="4"/>'), 960, 600, 1, t0 + .4, "pop")
    r = c.item(sh, p.reject_chip(34), 1080, 520, 1, tn + .2, "pop")
    c.hide(i, tc - .1)
    c.hide(r, tc - .1)
    label(c, sh, a1 - .1, "£317.3M", 470, 300, "pill", 60, sfx="cash")
    label(c, sh, a2 - .1, "£206.8M", 960, 300, "card", 54)
    label(c, sh, a3 - .1, "£153.5M", 1450, 300, "card", 54)
    k_ = char(c, sh, 715, 1050, 1.0, CLERK, 0, "rest", "smile", t0, t1, 63)
    f = char(c, sh, 1205, 1050, 1.0, HOST, -1, "rest", "smile", t0, t1, 64)
    f.pose(W(c, "from matchdays", a3) - .1, "present").nod(W(c, "from matchdays", a3) + .4)
    k_.pose(t0 + .4, "think").feel(tn + .2, "shocked").look_at(tn + .2, .6, -.5)
    k_.pose(tc, "pointL").look_at(tc, -.8, -.4).mouth(a1, "grin")
    f.pose(tc + .4, "shrug").pose(a2 - .2, "rest").look_at(tc, -.8, -.4).look_at(a2, -.6, -.4).look_at(a3, .7, -.4)
    k_.look_at(a2, .8, -.4)


def cushion(c, sh, t0, t1):
    """Two clubs fall: one has only its television money under it; United land on a fat commercial cushion."""
    sh.surface = "sky"
    sh.add(rect(0, 0, 1920, 1080, "#CFE0DC", 0) + rect(0, 850, 1920, 230, "#BDB08E", 0) + f'<line x1="0" y1="850" x2="1920" y2="850" {p.S} stroke-width="5"/>'
           + "".join(rect(x, 850 - h, 120, h, "#B5CBC6", 0) for x, h in ((40, 160), (190, 240), (840, 180), (980, 260), (1720, 200))))
    tl, tc = W(c, "live off", t0), W(c, "United have a", t0)
    sh.add(f'<path d="M0 250 L700 250 L700 290 L0 290 Z" fill="{DARKWOOD}" {p.S}/>' + f'<path d="M1220 250 L1920 250 L1920 290 L1220 290 Z" fill="{DARKWOOD}" {p.S}/>')
    sh.add(sign("MOST CLUBS", 330, 64, INK2, WHITE, 38).join(('<g transform="translate(240 170)">', "</g>")) + sign("UNITED", 260, 64, RED, WHITE, 38).join(('<g transform="translate(1710 170)">', "</g>")))
    # left: a thin mat named TV money
    sh.add(rect(250, 930, 460, 34, "#6A3F8F", 5, 10))
    c.item(sh, sign("TV MONEY", 280, 60, "#6A3F8F", WHITE, 36), 480, 1010, 1, tl - .2, "pop")
    a = char(c, sh, 480, 930, 1.05, dict(hair="bald", hair_color="#5A4632", **C.executive("grey", tie=SKY)), 1, "rest", "o", t0, t1, 65)
    a.look_at(t0 + .2, 0, 1).feel(tl, "worried").pose(tl, "hips")
    # right: the cushion
    cu = f'<path d="M-330 0 Q-370 -110 -300 -190 Q0 -230 300 -190 Q370 -110 330 0 Q0 34 -330 0 Z" fill="{RED}" {p.S}/><path d="M-250 -160 Q0 -196 250 -160" fill="none" stroke="{WHITE}" stroke-width="7" stroke-dasharray="18 14"/>' + T("COMMERCIAL MONEY", 0, -70, 44, WHITE)
    c.item(sh, cu, 1420, 1000, 1, tc - .5, "grow", d=.6)
    b = char(c, sh, 1420, 840, 1.05, CHIEF, -1, "rest", "o", t0, t1, 66)
    b.enter(tc + .15, "drop", .5)
    b.pose(tc + .9, "relaxed").feel(tc + .9, "happy")
    a.look_at(tc + .9, 1, -.2)


def pipes_crack(c, sh, t0, t1):
    """But every stream can still take a hit: the pipes shake and spit; the host starts with television."""
    th, tt = W(c, "take a hit,", t0), W(c, "starting with", t0)
    jars(c, sh, [(v, v * .9, th, .8) for *_, v, _ in JARS])
    for k, (x, *_r) in enumerate(JARS):
        c.item(sh, f'<path d="M-30 -60 l 22 34 l -16 22 l 30 36" fill="none" stroke="{BLACK}" stroke-width="8" stroke-linecap="round"/>', x, 110, 1, th - .3 + k * .22, "pop")
        i = c.item(sh, "".join(f'<circle cx="{dx}" cy="{dy}" r="9" fill="{MUSTARD}" {p.S} stroke-width="3"/>' for dx, dy in ((58, -14), (76, 20), (62, 54))), x, 110, 1, th - .1 + k * .22, "pop")
    h = char(c, sh, 715, 1060, 1.15, HOST, 1, "rest", "o", t0, t1, 67)
    h.look_at(th - .2, -.4, -.9).feel(th, "worried")
    h.pose(tt - .1, "point").look_at(tt - .1, .9, -.3).mouth(tt, "smile")
