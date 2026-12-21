"""Part 2: Manchester 2003 → the golden era → the decline → the numbers."""
from common import *  # noqa: F401,F403
from common import (BOARD_A, ENGLISH_EXEC, HOST, INVESTOR, JUVE_EXEC, PRESIDENT, C, Char, K, L, PH, W, X, Y, bg, char, label,
                    logo, p, project, INK, INK2, CREAM, MUSTARD, MONEY, BRICK, SKY, WOOD, WHITE)


# 89.3 "In May 2003, the Champions League final was played at Old Trafford."
def old_trafford(c, sh, t0, t1):
    bg(sh, "cork")
    if PH("oldtrafford"):
        K.photo(c, sh, t0 + 0.1, PH("oldtrafford"), "Old Trafford · Manchester", 760, 520, 760, rot=-3, credit="oldtrafford")
    c.item(sh, logo("ucl", 0, 0, 220), 1460, 380, 1, W(c, "Champions League", t0), "pop")
    c.handwrite(sh, W(c, "May", t0), "28 May 2003", 1300, 760, 90, INK, d=0.7)


# 94.5 "And neither team was English."
def neither_english(c, sh, t0, t1):
    sh.add(X.pitch_scene(banner=f'<g transform="translate(960 560)">{p._t("OLD TRAFFORD · MANCHESTER", 0, 0, 38, WHITE)}</g>'))
    a = char(c, sh, 620, 1000, 1.2, C.player("milan03", "3", crest=None), face=1, hair="short", t0=t0, t1=t1, seed=1)
    b = char(c, sh, 1300, 1000, 1.2, C.player("juve03", "21", crest=None), face=-1, hair="side", t0=t0, t1=t1, seed=2)
    a.enter(t0 + 0.05, "left", 0.45)
    b.enter(t0 + 0.12, "right", 0.45)
    te = W(c, "English.", t0)
    c.item(sh, Y.flag_en(150, 100), 960, 300, 1, te - 0.2, "pop")
    c.item(sh, p.reject_chip(30), 1050, 255, 1, te + 0.15, "pop")


# 96.75 "AC Milan played Juventus,"
def milan_v_juve(c, sh, t0, t1):
    bg(sh, "paper")
    label(c, sh, t0 + 0.05, "2003 CHAMPIONS LEAGUE FINAL", 960, 120, "tag", 50)
    a = char(c, sh, 620, 980, 1.35, C.player("milan03", "3", crest=None), face=1, hair="short", pose="hips", t0=t0, t1=t1, seed=3)
    b = char(c, sh, 1300, 980, 1.35, C.player("juve03", "21", crest=None), face=-1, hair="side", pose="hips", t0=t0, t1=t1, seed=4)
    label(c, sh, W(c, "Milan", t0), "AC MILAN", 620, 300, "red", 50)
    label(c, sh, W(c, "Juventus,", t0), "JUVENTUS", 1300, 300, "plain", 50)
    c.item(sh, p.vs_badge(60), 960, 560, 1, W(c, "played", t0), "pop")


# 98.9 "and Milan won on penalties."
def penalty(c, sh, t0, t1):
    sh.add(X.pitch_scene(stands=True, night=True))
    c.item(sh, Y.goal(820, 320), 960, 700, 1, None)
    keeper = char(c, sh, 960, 700, 0.95, C.player("keeper", "1", crest=None), face=0, hair="short", t0=t0, t1=t1, seed=5)
    taker = char(c, sh, 620, 1060, 1.3, C.player("milan03", "7", crest=None), face=1, hair="short", t0=t0, t1=t1, seed=6)
    ball = c.uid("ball")
    sh.add(f'<g id="{ball}" transform="translate(760 1000) scale(1)">{p.football(34)}</g>')
    tk = W(c, "won", t0) - 0.3
    taker.pose(tk - 0.2, "rest", legR=-30).pose(tk, "rest", legR=25, d=0.15)
    c.tween(ball, tk + 0.05, 0.4, "translate(760 1000) scale(1)", "translate(1180 600) scale(0.6)", "power2.out")
    keeper.move(tk + 0.1, 0.35, x=740, y=690, ease="power2.out").pose(tk + 0.1, "celebrate", d=0.2)
    c.sfx_at(tk + 0.45, "thud")
    tp = W(c, "penalties.", t0)
    taker.pose(tp, "celebrate").mouth(tp, "grin").jump(tp + 0.05, 40)
    label(c, sh, tp, "MILAN WIN ON PENALTIES", 960, 140, "red", 50)


# 101.5 "In the semi-finals that season, three of the last four clubs in Europe were Italian."
def semis_board(c, sh, t0, t1):
    bg(sh, "wall")
    board, pos = Y.bracket([])
    c.item(sh, board, 960, 500, 1, t0 + 0.02, "pop")
    teams = [("MILAN", "#C0453C"), ("INTER", "#2F5D9E"), ("JUVENTUS", "#22282C"), ("REAL MADRID", "#D9CBAA")]
    tt = W(c, "three", t0)
    for k, ((x, y), (nm, col)) in enumerate(zip(pos, teams)):
        tag = (f'<rect x="-150" y="-44" width="300" height="88" rx="12" fill="{col}" {p.S} stroke-width="5"/>'
               + p._t(nm, 0, 14, 36, WHITE if k < 3 else INK))
        c.item(sh, tag, 960 + x, 500 + y, 1, t0 + 0.4 + k * 0.25, "pop")
        if k < 3:
            c.item(sh, Y.flag_it(60, 40), 960 + x + (190 if x > 0 else -190), 500 + y, 1, tt + 0.2 + k * 0.2, "pop")
    c.handwrite(sh, W(c, "Italian.", t0) - 0.2, "3 of 4 Italian", 760, 980, 84, BRICK, d=0.7, sfx=None)


# 106.7 "Milan, Inter and Juventus."
def three_clubs(c, sh, t0, t1):
    bg(sh, "paper")
    for k, (kit, hair, word) in enumerate((("milan03", "short", "Milan,"), ("inter", "curly", "Inter"), ("juve03", "side", "Juventus."))):
        x = 520 + k * 440
        look = C.player(kit, None, crest=None) if kit != "inter" else C.player("inter", None, crest=None)
        if kit == "milan03":
            look = C.player("milan", None, crest=None)
        ch = char(c, sh, x, 980, 1.3, look, face=0, hair=hair, t0=t0, t1=t1, seed=7 + k)
        tw = W(c, word, t0)
        ch.enter(tw - 0.15, "pop", 0.4)
        ch.pose(tw + 0.3, "celebrate").mouth(tw + 0.3, "grin")
        label(c, sh, tw, ["AC MILAN", "INTER", "JUVENTUS"][k], x, 340, "card", 46)


# 109.7 "There's something quietly ironic about two Italian clubs travelling to England"
def travel_to_england(c, sh, t0, t1):
    g = project({"projection": "mercator", "fit": {"points": [[-11, 58], [20, 37]], "pad": 60}, "land": True,
                 "countries": ["Italy", "United Kingdom"],
                 "points": {"mi": [9.19, 45.46], "to": [7.68, 45.07], "man": [-2.24, 53.48]},
                 "arcs": {"a": [[9.19, 45.46], [-2.24, 53.48]], "b": [[7.68, 45.07], [-2.24, 53.48]]}})
    sh.add(f'<path d="{g["paths"]["__land"]}" fill="#E4D8B8" stroke="{INK2}" stroke-width="2.5"/>'
           f'<path d="{g["paths"]["Italy"]}" fill="{MONEY}" {p.S} stroke-width="3"/>'
           f'<path d="{g["paths"]["United Kingdom"]}" fill="#F0E2BE" {p.S} stroke-width="3"/>')
    for k, (key, col) in enumerate((("a", "#C0453C"), ("b", "#22282C"))):
        L_ = 3000
        i = c.uid("fl")
        sh.add(f'<path id="{i}" d="{g["lines"][key]}" fill="none" stroke="{col}" stroke-width="8" stroke-dasharray="{L_}" stroke-dashoffset="{L_}" stroke-linecap="round"/>')
        c.draw_on(f"#{i}", W(c, "travelling", t0) - 0.3 + k * 0.2, 1.2, L_)
    x, y = g["points"]["man"]
    c.item(sh, p.pin(SKY, 0.7), x, y, 1, W(c, "England", t0) - 0.1, "pop")
    label(c, sh, W(c, "England", t0), "MANCHESTER", x + 240, y - 40, "card", 44)
    label(c, sh, t0 + 0.2, "MILAN", g["points"]["mi"][0] + 150, g["points"]["mi"][1] - 30, "red", 34)
    c.handwrite(sh, W(c, "ironic", t0), "quietly ironic", 1180, 1000, 74, BRICK, d=0.7, sfx=None)
    label(c, sh, t0 + 0.35, "TURIN", g["points"]["to"][0] - 150, g["points"]["to"][1] + 40, "tag", 34)


# 113.6 "to decide who was best in Europe."
def ironic_host(c, sh, t0, t1):
    bg(sh, "sky", skyline="generic")
    h = char(c, sh, 760, 1180, 2.2, HOST, face=1, mouth="smile", brows="up", t0=t0, t1=t1, seed=10)
    tb = W(c, "best", t0)
    h.pose(tb - 0.2, "present").mouth(tb, "grin")
    c.item(sh, Y.trophy("big"), 1400, 800, 1.3, tb - 0.1, "up")
    label(c, sh, W(c, "Europe.", t0), "BEST IN EUROPE?", 1400, 330, "card", 48)


# 117.5 "Back then, Italy was football's centre of gravity."
def gravity(c, sh, t0, t1):
    g = project({"projection": "mercator", "fit": {"points": [[-11, 60], [30, 35]], "pad": 40}, "land": True,
                 "countries": ["Italy"], "points": {"it": [12.5, 42.5]}})
    sh.add(f'<path d="{g["paths"]["__land"]}" fill="#E4D8B8" stroke="{INK2}" stroke-width="2.5"/>')
    c.item(sh, f'<path d="{g["paths"]["Italy"]}" fill="{MONEY}" {p.S} stroke-width="4"/>', 0, 0, 1, None)
    x, y = g["points"]["it"]
    for k in range(3):
        i = c.uid("rg")
        sh.add(f'<g transform="translate({x} {y})"><g id="{i}" transform="scale(4)" opacity="0"><circle r="120" fill="none" stroke="{MUSTARD}" stroke-width="6"/></g></g>')
        c.tw(f'tl.fromTo("#{i}",{{attr:{{transform:"scale(4)"}},opacity:0}},{{attr:{{transform:"scale(0.3)"}},opacity:0.9,duration:1.4,ease:"power2.in",repeat:1,immediateRender:false}},{t0 + 0.2 + k * 0.45:.3f});')
    c.mark(t0 + 0.2)
    label(c, sh, W(c, "centre", t0), "THE CENTRE OF GRAVITY", 960, 120, "card", 50)


# 121.3 "Ronaldo had played for Inter, Zidane for Juventus,"
def stars_board(c, sh, t0, t1):
    bg(sh, "cork")
    if PH("ronaldo"):
        K.photo(c, sh, W(c, "Ronaldo", t0) - 0.1, PH("ronaldo"), "Ronaldo · Inter (1997–2002)", 620, 500, 560, h=560, rot=-4, focus="50% 25%", credit="ronaldo")
    c.item(sh, logo("inter", 0, 0, 110), 860, 260, 1, W(c, "Inter,", t0), "pop")
    if PH("zidane"):
        K.photo(c, sh, W(c, "Zidane", t0) - 0.1, PH("zidane"), "Zidane · Juventus (1996–2001)", 1320, 520, 560, h=560, rot=3, focus="50% 25%", credit="zidane")
    c.item(sh, logo("juventus", 0, 0, 110), 1560, 270, 1, W(c, "Juventus,", t0), "pop")


# 125.0 "and Maldini seemed to have been at Milan forever."
def maldini_forever(c, sh, t0, t1):
    bg(sh, "cork")
    if PH("maldini"):
        K.photo(c, sh, t0 + 0.05, PH("maldini"), "Maldini · AC Milan", 700, 520, 620, h=600, rot=-2, focus="50% 25%", credit="maldini")
    c.item(sh, logo("milan", 0, 0, 120), 980, 260, 1, W(c, "Milan", t0), "pop")
    t1w = W(c, "seemed", t0)
    tf = max(W(c, "forever.", t0), t1w + 1.75)   # one pencil at a time (it is on screen from t − 0.42 to t + d + 0.6)
    c.handwrite(sh, t1w, "1985 – 2009", 1180, 560, 100, INK, d=0.7)
    c.handwrite(sh, tf, "25 seasons", 1240, 700, 80, BRICK, d=0.6, sfx=None, pencil=False)   # short scene: one pencil


# 128.4 "For a while, Italian football had something every entertainment business dreams of."
def box_office(c, sh, t0, t1):
    bg(sh, "night")
    sh.add(f'<rect x="0" y="880" width="1920" height="200" fill="#5D5A48"/>')
    c.item(sh, Y.marquee("SERIE A", "NOW SHOWING · EVERY SUNDAY"), 960, 760, 1.1, t0 + 0.05, "pop")
    looks = [C.casual("#7FA6A0", hair="short"), C.fan("milan", hair="curly"), C.casual(MUSTARD, hair="bun", hair_color="#22282C"),
             C.fan("inter", hair="side"), C.casual("#C9A2A0", hair="long", hair_color="#8A6A3A")]
    for k, lk in enumerate(looks):
        ch = Char(c, -150 - k * 170, 1040, 0.8, face=1, pose="rest", mouth="smile", **lk)
        sh.add(ch.svg())
        ch.walk(t0 + 0.2 + k * 0.15, t1 - 0.1, 300 + k * 150)
    c.handwrite(sh, W(c, "dreams", t0), "the hottest ticket", 1180, 300, 74, MUSTARD, d=0.8, sfx=None)


# 133.7 "If you wanted to watch the biggest stars, you more or less had to watch its product."
def watch_italy(c, sh, t0, t1):
    sh.add(f'<rect x="0" y="0" width="1920" height="1080" fill="#D9CBAA"/><rect x="0" y="780" width="1920" height="300" fill="#BBA97F"/>'
           f'<rect x="200" y="160" width="300" height="300" rx="8" fill="#2C4A5A" {p.S}/>')
    c.item(sh, Y.tv90s(p.pitch_mini(260, 160) + p._t("CALCIO", 0, -70, 30, WHITE)), 1340, 820, 1.25, None)
    viewer = char(c, sh, 620, 1000, 1.3, C.casual("#B23A3A", "#3B4650", hair="short"), face=1, t0=t0, t1=t1, seed=11)
    sh.add(f'<rect x="380" y="760" width="520" height="160" rx="40" fill="#6E8B5B" {p.S}/><rect x="380" y="840" width="520" height="80" rx="30" fill="#5E7A4D" {p.S}/>')
    tb = W(c, "biggest", t0)
    viewer.pose(tb, "celebrate").mouth(tb, "grin")
    label(c, sh, W(c, "product.", t0), "ALL EYES ON ITALY", 960, 110, "card", 52)
    c.handwrite(sh, t0 + 0.3, "1990s, abroad", 140, 560, 64, INK, d=0.6, sfx=None)


# 139.3 "That was built on wealthy families funding their clubs"
def wealthy_families(c, sh, t0, t1):
    sh.add(Y.sky_ground(sky="#E8D9BD", ground="#BFA77F", skyline=None))
    c.item(sh, Y.palazzo(tired=False), 960, 880, 0.75, None)
    patr = char(c, sh, 700, 1000, 1.35, dict(hair="bald", hair_color="#A9B0B5", mustache=True, **C.executive("camel", tie=BRICK)), face=1, t0=t0, t1=t1, seed=12)
    ts = W(c, "funding", t0)
    patr.pose(ts - 0.2, "present").mouth(ts, "grin")
    c.item(sh, p.money_bag("€"), 1220, 880, 0.9, ts, "right")
    c.item(sh, logo("milan", 0, 0, 90), 1150, 520, 1, ts + 0.2, "pop")
    c.item(sh, logo("juventus", 0, 0, 90), 1290, 520, 1, ts + 0.35, "pop")
    label(c, sh, W(c, "families", t0), "FAMILY OWNERS", 960, 110, "tag", 52)


# 142.9 "and valuable TV deals."
def tv_deals(c, sh, t0, t1):
    bg(sh, "desk")
    contract = (f'<rect x="-300" y="-380" width="600" height="760" rx="12" fill="{WHITE}" {p.S}/>'
                + p._t("TV RIGHTS AGREEMENT", 0, -300, 40, INK)
                + "".join(f'<rect x="-240" y="{y}" width="{480 - (y % 3) * 40}" height="14" rx="7" fill="{INK2}" opacity=".3"/>' for y in range(-230, 200, 44)))
    c.item(sh, contract, 760, 560, 1, t0 + 0.02, "up")
    c.item(sh, Y.tv90s(p.pitch_mini(260, 160)), 1420, 760, 0.9, t0 + 0.25, "pop")
    c.handwrite(sh, t0 + 0.6, "€€€", 640, 870, 110, MONEY, d=0.5, surface="cream")


# 145.0 "But while Italian clubs were spending extraordinary amounts of money assembling football teams,"
def italy_spends(c, sh, t0, t1):
    bg(sh, "sky", skyline="milan")
    ex = char(c, sh, 560, 1000, 1.35, PRESIDENT, face=1, t0=t0, t1=t1, seed=13)
    for k, (col, n) in enumerate((("#C0453C", "10"), ("#2F5D9E", "9"), ("#FFFDF7", "21"))):
        pl = char(c, sh, 1060 + k * 240, 1000, 1.05, C.player(["milan", "inter", "juventus"][k], n, crest=None), face=-1,
                  hair=["short", "curly", "side"][k], t0=t0, t1=t1, seed=14 + k)
        pl.enter(W(c, "assembling", t0) - 0.3 + k * 0.2, "pop", 0.4)
    tsp = W(c, "spending", t0)
    ex.pose(tsp, "present").mouth(tsp, "grin")
    for k, (x, y0, s) in enumerate(Y.euro_sign_rain(10, 3)):
        c.item(sh, p.euro_coin(30), x, 300 + (k % 3) * 60, s, tsp + k * 0.08, "drop")
    label(c, sh, W(c, "assembling", t0), "ASSEMBLING TEAMS", 1300, 140, "red", 48)


# 150.0 "English football was getting very good at assembling a business."
def england_builds(c, sh, t0, t1):
    bg(sh, "sky", skyline="generic")
    ex = char(c, sh, 420, 1000, 1.3, ENGLISH_EXEC, face=1, t0=t0, t1=t1, seed=17)
    blocks = [(p.tv(170, 110, SKY, p.pitch_mini(130, 80)), "TV"), (p.stadium(300, lights=False), "STADIUM"),
              (p.euro_coin(46), "SPONSORS"), (Y.signboard("GLOBAL FANS", size=30), "")]
    ta = W(c, "assembling", t0)
    for k, (svg, lb) in enumerate(blocks):
        x, y = 1000 + (k % 2) * 380, 840 - (k // 2) * 260
        blk = f'<rect x="-170" y="-110" width="340" height="220" rx="14" fill="{CREAM}" {p.S}/><g transform="translate(0 -10)">{svg}</g>' + (p._t(lb, 0, 92, 28, INK) if lb else "")
        c.item(sh, blk, x, y, 1, ta - 0.3 + k * 0.3, "down")
    ex.pose(ta, "present").mouth(ta, "grin")
    c.item(sh, Y.flag_en(110, 74), 420, 330, 1, t0 + 0.2, "pop")
    label(c, sh, W(c, "business.", t0), "ASSEMBLING A BUSINESS", 1200, 120, "tag", 48)


# 154.8 "Italy, meanwhile, saw big clubs run into financial trouble"
def money_trouble(c, sh, t0, t1):
    bg(sh, "wall")
    pres = char(c, sh, 760, 1000, 1.45, PRESIDENT, face=1, mouth="frown", brows="worry", t0=t0, t1=t1, seed=18)
    tt = W(c, "trouble", t0)
    pres.pose(tt - 0.3, "facepalm")
    for k in range(5):
        bill = f'<rect x="-90" y="-60" width="180" height="120" rx="6" fill="{WHITE}" {p.S} stroke-width="4"/>' + p._t("DUE", 0, 14, 36, BRICK)
        c.item(sh, bill, 1200 + (k % 3) * 160, 320 + (k // 3) * 200, 1, W(c, "financial", t0) - 0.2 + k * 0.12, "pop", rot=(-8 + k * 5))
    label(c, sh, W(c, "financial", t0), "FINANCIAL TROUBLE", 760, 140, "red", 50)


# 158.4 "while its stadiums aged."
def stadiums_aged(c, sh, t0, t1):
    bg(sh, "sky", sky="#D7DCCF", ground="#B8AC8A")
    c.item(sh, p.stadium(1100, roof="#7D8A90", towers=False, lights=False), 960, 880, 1, None)
    old = c.item(sh, Y.old_stadium(1100), 960, 880, 1, None)
    c.show(old, W(c, "aged.", t0) - 0.2, 0.6)
    c.handwrite(sh, W(c, "aged.", t0), "older every year", 1250, 250, 70, INK, d=0.7, sfx=None)


# 160.9 "Then, in 2006, the Calciopoli scandal"
def calciopoli(c, sh, t0, t1):
    bg(sh, "desk")
    K.news(c, sh, t0 + 0.1, "SPORTS PAGES · 2006", "CALCIOPOLI: the match-fixing scandal that shook Serie A", 960, 520, 1100, date="Summer 2006")


# 163.4 "sent Juventus down to Serie B."
def juve_relegated(c, sh, t0, t1):
    bg(sh, "sky", skyline="generic")
    stairs = "".join(f'<rect x="{-500 + k * 200}" y="{-k * 0}" width="200" height="{(5 - k) * 110}" fill="{CREAM}" {p.S}/>' for k in range(5))
    sh.add(f'<g transform="translate(860 990) scale(1 -1)">{stairs}</g>')
    c.item(sh, Y.signboard("SERIE A", 260, "#22385E", WHITE, 40), 470, 360, 1, None)
    c.item(sh, Y.signboard("SERIE B", 260, BRICK, WHITE, 40), 1390, 820, 1, W(c, "Serie B.", t0) - 0.2, "pop")
    pl = Char(c, 420, 990 - 550, 1.0, face=1, pose="rest", mouth="frown", hair="side", **C.player("juve03", "10", crest=None))
    sh.add(pl.svg())
    td = W(c, "down", t0)
    pl.move(td - 0.2, 0.9, x=1200, y=990 - 110, ease="power1.in")
    pl.pose(td, "shrug")
    c.item(sh, logo("juventus", 0, 0, 90), 300, 200, 1, t0 + 0.1, "pop")


# 166.6 "But that only accelerated a decline that had already started."
def decline_line(c, sh, t0, t1):
    bg(sh, "paper")
    sh.add(f'<line x1="260" y1="880" x2="1700" y2="880" {p.S}/><line x1="260" y1="880" x2="260" y2="200" {p.S}/>')
    for k, yr in enumerate(("1990s", "2000", "2006", "2010s")):
        sh.add(p._t(yr, 400 + k * 380, 940, 36, INK2))
    L_ = 2400
    sh.add(f'<path id="dl1" d="M300 300 C700 320 900 420 1160 520 C1350 620 1500 760 1680 820" fill="none" stroke="{BRICK}" stroke-width="12" '
           f'stroke-linecap="round" stroke-dasharray="{L_}" stroke-dashoffset="{L_}"/>')
    c.draw_on("#dl1", t0 + 0.1, 2.0, L_)
    c.item(sh, Y.signboard("CALCIOPOLI", 300, WHITE, BRICK, 34), 1160, 400, 1, W(c, "accelerated", t0), "pop")
    c.handwrite(sh, W(c, "already", t0), "already falling", 520, 220, 64, INK, d=0.6, sfx=None)


# 171.0 "You can see the result in the numbers."
def host_numbers(c, sh, t0, t1):
    bg(sh, "wall")
    h = char(c, sh, 700, 1000, 1.5, HOST, face=1, t0=t0, t1=t1, seed=19)
    rep = (f'<rect x="-210" y="-280" width="420" height="560" rx="12" fill="{WHITE}" {p.S}/>'
           f'<rect x="-210" y="-280" width="420" height="110" rx="12" fill="#86BC25" {p.S}/>' + p._t("FOOTBALL FINANCE", 0, -212, 30, WHITE)
           + "".join(f'<rect x="{-150 + k * 70}" y="{120 - k * 50}" width="50" height="{80 + k * 50}" fill="{SKY}" {p.S} stroke-width="3"/>' for k in range(4)))
    c.item(sh, rep, 1260, 560, 1, W(c, "numbers.", t0) - 0.4, "up")
    h.pose(W(c, "numbers.", t0) - 0.2, "point").mouth(W(c, "numbers.", t0), "o")


# 173.3 "In the 2024-25 season, according to Deloitte,"
def deloitte_card(c, sh, t0, t1):
    bg(sh, "desk")
    lg = L("deloitte")
    K.news(c, sh, W(c, "Deloitte,", t0) - 0.4, "Deloitte", "Annual Review of Football Finance: club revenue, 2024–25", 960, 520, 1100,
           date="2024–25 season", logo=c.asset(lg) if lg else None)


def _revenue_chart(c, sh, t0, t1, show):
    """PL €8.1bn vs Serie A €3bn: show = 'pl' (PL grows) | 'sa' (PL present, Serie A grows) | 'grow' (+4%)."""
    bg(sh, "paper")
    pl_t = W(c, "Premier League", t0) if show == "pl" else t0 - 5
    sa_t = W(c, "Serie A", t0) if show == "sa" else (t0 - 5 if show == "grow" else 999)
    items = [("PREMIER LEAGUE", 8.1, "#3D195B", L("premierleague"), pl_t, "€8.1bn")]
    if show != "pl":
        items.append(("SERIE A", 3.0, "#2F6DB5", L("seriea"), sa_t, "€3bn"))
    K.bars(c, sh, t0, items, x0=620, bw=260, gap=200, hmax=560, vmax=8.1, write=True)
    label(c, sh, t0 + 0.05, "CLUB REVENUE · 2024–25", 960, 110, "tag", 46)
    return items


# 176.4 "Premier League clubs brought in around €8.1 billion."
def revenue_pl(c, sh, t0, t1):
    _revenue_chart(c, sh, t0, t1, "pl")
    tb = W(c, "billion.", t0)
    c.item(sh, f'<ellipse rx="150" ry="70" fill="none" stroke="{BRICK}" stroke-width="7"/>', 750, 270, 1, tb - 0.2, "pop")
    label(c, sh, tb + 0.3, "PREMIER LEAGUE CLUBS", 1300, 500, "tag", 40)


# 181.9 "Serie A brought in €3 billion."
def revenue_sa(c, sh, t0, t1):
    _revenue_chart(c, sh, t0, t1, "sa")


# 185.0 "And Serie A isn't even shrinking financially." / 188.5 "Its revenue grew 4% that season."
def revenue_grew(c, sh, t0, t1):
    _revenue_chart(c, sh, t0, t1, "grow")
    tg = W(c, "grew", t0)
    arrow = f'<path d="M0 60 L0 -60 M-30 -30 L0 -60 L30 -30" fill="none" stroke="{MONEY}" stroke-width="14" stroke-linecap="round" stroke-linejoin="round"/>'
    c.item(sh, arrow, 1350, 470, 1, tg, "pop")
    c.handwrite(sh, tg + 0.1, "+4%", 1420, 500, 110, MONEY, d=0.5)


# 185.0 "And Serie A isn't even shrinking financially."
def not_shrinking(c, sh, t0, t1):
    _revenue_chart(c, sh, t0, t1, "grow")
    ts = W(c, "shrinking", t0)
    c.item(sh, p.magnifier(90), 1380, 640, 1, t0 + 0.2, "pop")
    label(c, sh, ts, "NOT SHRINKING", 1380, 330, "card", 46)


# 191.2 "Its rivals have simply grown much faster."
def the_race(c, sh, t0, t1):
    sh.add(Y.sky_ground(sky="#CFE0DC", ground="#C9714F", horizon=760))
    sh.add("".join(f'<line x1="0" y1="{y}" x2="1920" y2="{y}" stroke="{WHITE}" stroke-width="5"/>' for y in (820, 900, 980)))
    runners = [(C.player("italy", "A", crest=None), "SERIE A", 760, 0.9), (C.player("england", "PL", crest=None), "PREMIER LEAGUE", 860, 1.0),
               (C.player("spain", "LL", crest=None), "LALIGA", 940, 1.05)]
    tf = W(c, "faster.", t0)
    for k, (look, nm, y, s) in enumerate(runners):
        ch = Char(c, 200, y + 60, s, face=1, pose="rest", mouth="grin" if k else "o", hair=["quiff", "short", "side"][k], **look)
        sh.add(ch.svg())
        xe = 700 if k == 0 else 1500 + k * 120
        ch.walk(t0 + 0.05, t1, xe, step=0.22 if k else 0.3, swing=24)
        label(c, sh, tf - 0.2 + k * 0.1, nm, xe, y - 470 * s + 60, "tag" if k else "red", 28)


SHOTS = [o for n, o in dict(globals()).items() if callable(o) and not n.startswith("_")]
