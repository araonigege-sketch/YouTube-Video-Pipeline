"""Part 1 — the hook: Sacramento's cup run, the expansion place that vanished, San Diego's $500m door, the question."""
from common import (BILLIONAIRE, COMMISH, EURO_FAN, HOST, MLS_EXEC, MLS_EXEC2, NAVY, OWNER_A, OWNER_B, US_FAN, C, Char, K, L,
                    PH, W, X, Y, bg, cal, char, cheque_usd, crest, door, label, logo, money_pile, p, player, shield, tv_screen,
                    us_map, INK, INK2, CREAM, MUSTARD, MONEY, BRICK, SKY, WOOD, WHITE)


def tower_bridge(w=900):
    """Sacramento's gold lift bridge, simplified."""
    h = w * 0.42
    out = [f'<rect x="{-w / 2}" y="-60" width="{w}" height="34" fill="{MUSTARD}" {p.S} stroke-width="5"/>']
    for sx in (-w * 0.32, w * 0.32):
        out.append(f'<rect x="{sx - 50}" y="{-h}" width="100" height="{h - 26}" fill="{MUSTARD}" {p.S} stroke-width="5"/>'
                   f'<rect x="{sx - 60}" y="{-h - 24}" width="120" height="30" fill="{MUSTARD}" {p.S} stroke-width="5"/>'
                   + "".join(f'<line x1="{sx - 50}" y1="{-h + k * 60}" x2="{sx + 50}" y2="{-h + k * 60 + 60}" {p.S} stroke-width="4"/>' for k in range(5)))
    out.append(f'<rect x="{-w * 0.32 + 50}" y="{-h + 20}" width="{w * 0.64 - 100}" height="26" fill="{MUSTARD}" {p.S} stroke-width="5"/>')
    return "".join(out)


# 0.0 "In the summer of 2022,"
def summer_2022(c, sh, t0, t1):
    bg(sh, "sky", sky="#F4E3B5", ground="#8FB27A", horizon=820, skyline="generic", skyline_color="#E2C98F")
    c.item(sh, f'<circle r="110" fill="{MUSTARD}" {p.S}/>', 1560, 230, 1, t0 + 0.1, "grow")
    c.item(sh, f'<rect x="-960" y="0" width="1920" height="70" fill="#7FA9B8"/>', 960, 760, 1, None)
    c.item(sh, tower_bridge(980), 960, 790, 1, t0 + 0.05, "up")
    c.handwrite(sh, t0 + 0.5, "Sacramento, summer 2022", 140, 150, 84, INK, d=1.2)


# 2.5 "a second-division football club from Sacramento"
def republic_team(c, sh, t0, t1):
    sh.add(X.pitch_scene(stands=True))
    sh.surface = "busy"
    for k in range(5):
        x = 420 + k * 270
        pl = player(c, sh, "sacramento", x, 1010, 1.05, face=0, number=str([1, 4, 8, 9, 10][k]), t0=t0, t1=t1, seed=k,
                    hair=["short", "curly", "side", "quiff", "short"][k])
        pl.enter(t0 + 0.05 + k * 0.08, "up", 0.45, dist=500)
    lg = crest("sacramento", 190, "SAC", "#B8333B")
    c.item(sh, lg, 960, 170, 1, W(c, "Sacramento", t0) - 0.2, "pop")
    label(c, sh, W(c, "second-division", t0), "SECOND DIVISION", 960, 330, "tag", 46)


# 6.3 "went on a remarkable run"
def the_run(c, sh, t0, t1):
    sh.add(X.pitch_scene(stands=True))
    sh.surface = "busy"
    pl = player(c, sh, "sacramento", -150, 1010, 1.15, face=1, number="9", t0=t0, t1=t1, seed=3)
    pl.walk(t0 + 0.05, t1 + 0.2, 1500, step=0.2, swing=30)
    ball = c.uid("b")
    sh.add(f'<g id="{ball}" transform="translate(-60 990) scale(1)">{p.football(30)}</g>')
    c.tween(ball, t0 + 0.05, t1 - t0 + 0.15, "translate(-60 990) rotate(0)", "translate(1620 990) rotate(720)", "none")
    label(c, sh, W(c, "remarkable", t0), "A REMARKABLE RUN", 960, 200, "pill", 56)


# 8.9 "in America's national cup competition, the U.S. Open Cup."
def open_cup(c, sh, t0, t1):
    bg(sh, "wall")
    c.item(sh, f'<rect x="-180" y="-40" width="360" height="240" rx="10" fill="{WOOD}" {p.S}/>', 960, 840, 1, None)
    c.item(sh, Y.trophy("big"), 960, 800, 1.35, t0 + 0.1, "drop", sfx="ding")
    lg = logo("opencup", 0, 0, 170)
    tu = W(c, "U.S. Open", t0) - 0.2
    if lg:
        c.item(sh, lg, 1500, 420, 1, tu, "pop")
    label(c, sh, tu + 0.1, "U.S. OPEN CUP", 960, 160, "tag", 60)
    c.item(sh, Y.flag_us(170, 112), 420, 420, 1, W(c, "national", t0), "pop")


# 11.0 "It knocked out the San Jose Earthquakes, then the LA Galaxy, and then Sporting Kansas City"
def knockout(c, sh, t0, t1):
    sh.add(X.pitch_scene(stands=True))
    sh.surface = "busy"
    targets = [("sanjose", "San Jose", 760, "#2F5FA6"), ("galaxy", "LA Galaxy", 1180, NAVY), ("skc", "Sporting", 1600, "#93B1D7")]
    kicker = player(c, sh, "sacramento", 280, 1010, 1.15, face=1, number="9", t0=t0, t1=t1, seed=4)
    ids = []
    for k, (key, word, x, col) in enumerate(targets):
        tw = W(c, word, t0)
        post = f'<rect x="-8" y="0" width="16" height="190" fill="{WHITE}" {p.S} stroke-width="4"/>'
        c.item(sh, post, x, 700, 1, None)
        i = c.item(sh, crest(key, 170, key[:3].upper(), col), x, 640, 1, tw - 0.35, "pop")
        ids.append((i, tw, x))
    for k, (i, tw, x) in enumerate(ids):
        tk = min(tw + 0.45, t1 - 0.9)          # the last kick lands before the cut (Joe reads faster)
        kicker.pose(tk - 0.25, "rest", legR=-30).pose(tk - 0.08, "rest", legR=30, d=0.12).pose(tk + 0.2, "rest", d=0.2)
        b = c.uid("b")
        sh.add(f'<g id="{b}" transform="translate(360 990) scale(0)">{p.football(30)}</g>')
        c.tween(b, tk - 0.08, 0.35, "translate(360 990) scale(1)", f"translate({x} 650) scale(0.8)", "power2.out")
        c.tw(f'tl.to("#{b}",{{opacity:0,duration:0.1}},{tk + 0.3:.3f});')
        c.tw(f'tl.to("#{i}",{{attr:{{transform:"translate(260 -260) rotate(120) scale(0.6)"}},duration:0.45,ease:"power2.out"}},{tk + 0.25:.3f});'
             f'tl.to("#{i}",{{opacity:0,duration:0.2}},{tk + 0.5:.3f});')
        c.item(sh, f'<path d="M-40 -40 L40 40 M40 -40 L-40 40" stroke="{BRICK}" stroke-width="10" stroke-linecap="round"/>', x, 640, 0.7, tk + 0.5, "pop")
        c.mark(tk + 0.25)
        if k == 0:
            c.sfx_at(tk + 0.25, "thud")


# 16.4 "on penalties."
def penalty_skc(c, sh, t0, t1):
    sh.add(X.pitch_scene(stands=True, night=True))
    sh.surface = "busy"
    c.item(sh, Y.goal(820, 320), 960, 700, 1, None)
    keeper = player(c, sh, "keeper", 960, 700, 0.95, number="1", t0=t0, t1=t1, seed=5, crest=None)
    taker = player(c, sh, "sacramento", 620, 1060, 1.3, face=1, number="10", t0=t0, t1=t1, seed=6)
    ball = c.uid("ball")
    sh.add(f'<g id="{ball}" transform="translate(760 1000) scale(1)">{p.football(34)}</g>')
    tk = t0 + 0.45
    taker.pose(tk - 0.2, "rest", legR=-30).pose(tk, "rest", legR=25, d=0.15)
    c.tween(ball, tk + 0.05, 0.4, "translate(760 1000) scale(1)", "translate(1180 600) scale(0.6)", "power2.out")
    keeper.move(tk + 0.1, 0.35, x=740, y=690, ease="power2.out").pose(tk + 0.1, "celebrate", d=0.2)
    tp = W(c, "penalties.", t0)
    taker.pose(tp + 0.1, "celebrate").mouth(tp, "grin").jump(tp + 0.15, 40)
    label(c, sh, tp, "WON ON PENALTIES", 960, 140, "red", 50)


# 18.6 "All three were Major League Soccer clubs,"
def three_mls(c, sh, t0, t1):
    bg(sh, "wall")
    shelf = f'<rect x="-620" y="0" width="1240" height="34" fill="{WOOD}" {p.S}/>'
    c.item(sh, shelf, 960, 640, 1, None)
    for k, (key, col) in enumerate((("sanjose", "#2F5FA6"), ("galaxy", NAVY), ("skc", "#93B1D7"))):
        c.item(sh, crest(key, 220, key[:3].upper(), col), 560 + k * 400, 510, 1, t0 + 0.1 + k * 0.15, "pop")
    tm = W(c, "Major League Soccer", t0) - 0.2
    lg = logo("mls", 0, 0, 200)
    if lg:
        c.item(sh, f'<rect x="-150" y="-130" width="300" height="260" rx="20" fill="{WHITE}" {p.S}/>' + lg, 960, 220, 1, tm, "drop")
    label(c, sh, tm + 0.3, "MAJOR LEAGUE SOCCER", 960, 800, "tag", 50)


# 21.6 "and Sacramento Republic became the first team from outside MLS"
def outside_mls(c, sh, t0, t1):
    bg(sh, "sky")
    fence = "".join(f'<rect x="{x - 9}" y="-220" width="18" height="220" fill="{WHITE}" {p.S} stroke-width="4"/>' for x in range(-560, 580, 70))
    fence += f'<rect x="-580" y="-180" width="1160" height="22" fill="{WHITE}" {p.S} stroke-width="4"/><rect x="-580" y="-80" width="1160" height="22" fill="{WHITE}" {p.S} stroke-width="4"/>'
    c.item(sh, fence, 1260, 880, 1, None)
    lg = logo("mls", 0, 0, 110)
    c.item(sh, f'<rect x="-110" y="-80" width="220" height="160" rx="16" fill="{WHITE}" {p.S}/>' + lg if lg else
           Y.signboard("MLS", 260), 1260, 450, 1, t0 + 0.05, "pop")
    for k in range(3):
        player(c, sh, ["sanjose", "galaxy", "skc"][k], 1050 + k * 210, 850, 0.8, face=-1, t0=t0, t1=t1, seed=k + 10)
    pl = player(c, sh, "sacramento", -200, 1010, 1.2, face=1, number="9", t0=t0, t1=t1, seed=7)
    pl.walk(t0 + 0.05, t0 + 1.0, 430)
    c.item(sh, crest("sacramento", 120, "SAC", "#B8333B"), 430, 360, 1, W(c, "Republic", t0), "pop")
    to = W(c, "outside", t0)
    label(c, sh, to, "OUTSIDE MLS", 430, 210, "red", 46)
    pl.pose(to + 0.2, "fistup").mouth(to + 0.2, "grin")


# 26.0 "to reach the final since 2008."
def final_2008(c, sh, t0, t1):
    bg(sh, "cork")
    tk = (f'<rect x="-340" y="-170" width="680" height="340" rx="18" fill="{CREAM}" {p.S}/>'
          f'<line x1="180" y1="-170" x2="180" y2="170" stroke="{INK}" stroke-width="5" stroke-dasharray="14 12"/>'
          + p._t("U.S. OPEN CUP", -80, -90, 40, INK2) + p._t("FINAL", -80, 20, 110, BRICK) + p._t("2022", 260, 20, 54, INK))
    c.item(sh, tk, 760, 500, 1, t0 + 0.05, "drop", rot=-4)
    c.item(sh, p.calendar("SINCE", "2008", 300, 280, MONEY), 1480, 470, 1, W(c, "since", t0) - 0.1, "pop")
    c.handwrite(sh, W(c, "since", t0) + 0.2, "first non-MLS finalist since 2008", 300, 900, 66, INK, d=1.0)


# 28.8 "Now, if you grew up watching European football,"
def euro_host(c, sh, t0, t1):
    bg(sh, "wall")
    host = char(c, sh, 520, 1010, 1.35, HOST, face=1, t0=t0, t1=t1, seed=1)
    host.enter(t0 + 0.02, "left", 0.5, dist=700)
    g = (f'<circle r="230" fill="{WHITE}" {p.S}/>'
         + "".join(f'<path d="M{-150 + k * 30} {120 - k * 70} l60 0 l-30 -52 z" fill="{["#2F5D9E", BRICK, MONEY, MUSTARD, NAVY][k]}" {p.S} stroke-width="4"/>' for k in range(5)))
    pyr = Y.pyramid(("PREMIER LEAGUE", "CHAMPIONSHIP", "LEAGUE ONE"))
    c.item(sh, f'<circle r="260" fill="{WHITE}" {p.S}/><g transform="scale(0.55) translate(0 60)">{pyr}</g>', 1320, 420, 1, W(c, "European", t0) - 0.2, "pop")
    for k in range(3):
        c.item(sh, f'<circle r="{18 - k * 4}" fill="{WHITE}" {p.S} stroke-width="4"/>', 760 + k * 90, 700 - k * 70, 1, W(c, "European", t0) - 0.4 + k * 0.06, "pop")
    host.pose(W(c, "European", t0), "think")


# 32.4 "you might expect a club like that to get a shot at the top division one day."
def ladder_climb(c, sh, t0, t1):
    bg(sh, "paper")
    pyr = Y.pyramid(("TOP DIVISION", "SECOND DIVISION", "THIRD DIVISION"))
    c.item(sh, pyr, 860, 620, 1.15, None)
    badge = crest("sacramento", 120, "SAC", "#B8333B")
    i = c.item(sh, badge, 1340, 534, 1, t0 + 0.05, "pop")
    ts = W(c, "shot", t0)
    c.tween(i, ts - 0.2, 1.1, "translate(0 0) scale(1)", "translate(-120 -345) scale(1)", "power2.inOut")
    c.item(sh, p.sparkle_star(34), 1360, 150, 1, W(c, "top", t0), "pop")
    c.item(sh, p.question(120), 1560, 300, 1, W(c, "one day.", t0) - 0.1, "pop")


# 36.2 "And in a way, Sacramento already had one."
def already_had(c, sh, t0, t1):
    bg(sh, "wall")
    host = char(c, sh, 1360, 1010, 1.35, HOST, face=-1, t0=t0, t1=t1, seed=2)
    tw = W(c, "already", t0)
    host.pose(tw - 0.2, "fistup").mouth(tw - 0.2, "o")
    env = (f'<rect x="-260" y="-170" width="520" height="340" rx="14" fill="{WHITE}" {p.S}/>'
           f'<path d="M-260 -170 L0 20 L260 -170" fill="none" {p.S}/>')
    c.item(sh, env, 640, 520, 1, t0 + 0.1, "drop", rot=-5)
    c.item(sh, crest("sacramento", 110, "SAC", "#B8333B"), 640, 610, 1, W(c, "Sacramento", t0), "pop")


# 39.5 "In October 2019, MLS had awarded Sacramento an expansion place."
def expansion_award(c, sh, t0, t1):
    bg(sh, "wall")
    cal(c, sh, t0 + 0.05, "OCTOBER", "2019", 260, 250, 0.9)
    lg = logo("mls", 0, 0, 120)
    if lg:
        c.item(sh, f'<rect x="-120" y="-90" width="240" height="180" rx="16" fill="{WHITE}" {p.S}/>' + lg, 960, 200, 1, None)
    boss = char(c, sh, 760, 1010, 1.25, COMMISH, face=1, t0=t0, t1=t1, seed=3)
    sac = char(c, sh, 1300, 1010, 1.25, dict(hair="side", **C.executive("charcoal", tie="#B8333B", pin="#B8333B")), face=-1, t0=t0, t1=t1, seed=4)
    ta = W(c, "awarded", t0)
    gold = (f'<rect x="-150" y="-80" width="300" height="160" rx="14" fill="{MUSTARD}" {p.S}/>'
            + p._t("MLS", 0, -14, 40, INK) + p._t("EXPANSION PLACE", 0, 40, 26, INK))
    i = c.item(sh, gold, 900, 640, 1, ta - 0.2, "pop")
    boss.pose(ta - 0.2, "present")
    c.tween(i, ta + 0.3, 0.6, "translate(0 0) scale(1)", "translate(250 0) scale(1)", "power2.inOut")
    sac.pose(ta + 0.6, "celebrate").mouth(ta + 0.6, "grin")
    c.item(sh, crest("sacramento", 110, "SAC", "#B8333B"), 1640, 520, 1, W(c, "Sacramento", t0), "pop")


# 45.2 "Then, in February 2021, the club's lead investor,"
def feb_2021(c, sh, t0, t1):
    bg(sh, "wall")
    cal(c, sh, t0 + 0.05, "FEBRUARY", "2021", 300, 280, 1.0, tab=INK2)
    host_t = W(c, "investor,", t0)
    inv = char(c, sh, 1280, 1010, 1.35, BILLIONAIRE, face=-1, t0=t0, t1=t1, seed=5)
    inv.enter(t0 + 0.4, "right", 0.6, dist=700)
    label(c, sh, host_t - 0.1, "LEAD INVESTOR", 1280, 270, "tag", 44)
    c.item(sh, crest("sacramento", 110, "SAC", "#B8333B"), 1600, 520, 1, W(c, "club's", t0), "pop")


# 49.3 "the billionaire Ron Burkle,"
def burkle(c, sh, t0, t1):
    bg(sh, "cork")
    ph = PH("burkle")
    tb = W(c, "billionaire", t0)
    if ph:
        K.photo(c, sh, t0 + 0.05, ph, "Ron Burkle", 760, 520, 560, rot=-3, credit="burkle")
    else:
        inv = char(c, sh, 760, 1010, 1.45, BILLIONAIRE, face=1, t0=t0, t1=t1, seed=6)
        label(c, sh, W(c, "Ron", t0), "RON BURKLE", 760, 220, "tag", 54)
    c.item(sh, money_pile(7), 1420, 760, 1, tb - 0.1, "up")
    c.handwrite(sh, tb + 0.1, "billionaire", 1220, 420, 90, INK, d=0.6)


# 51.0 "pulled out, and the plan collapsed."
def pulled_out(c, sh, t0, t1):
    bg(sh, "wall")
    c.item(sh, door(280, 540, NAVY, "EXIT"), 1660, 800, 1, None)
    inv = char(c, sh, 1080, 1010, 1.25, BILLIONAIRE, face=1, t0=t0, t1=t1, seed=7)
    inv.walk(t0 + 0.05, t0 + 1.2, 1700, step=0.22)
    c.tw(f'tl.to("#{inv.id}",{{opacity:0,duration:0.2}},{t0 + 1.2:.3f});')
    lay = [(-180, 0), (-60, 0), (60, 0), (180, 0), (-120, -110), (0, -110), (120, -110), (-60, -220), (60, -220), (0, -330)]
    ids = []
    for k, (x, y) in enumerate(lay):
        b = (f'<rect x="-58" y="-50" width="116" height="100" rx="8" fill="{[MUSTARD, "#B8333B", SKY, WHITE][k % 4]}" {p.S} stroke-width="5"/>')
        ids.append(c.item(sh, b, 440 + x, 950 + y, 1, None))
    c.item(sh, crest("sacramento", 110, "SAC", "#B8333B"), 440, 520, 1, None)
    label(c, sh, t0 + 0.1, "THE MLS PLAN", 440, 380, "tag", 40)
    tc = W(c, "collapsed.", t0) - 0.3
    import random
    r = random.Random(3)
    for k, i in enumerate(reversed(ids)):
        y = lay[len(lay) - 1 - k][1]
        c.tw(f'tl.to("#{i}",{{attr:{{transform:"translate({r.uniform(-220, 260):.0f} {-y + r.uniform(0, 30):.0f}) rotate({r.uniform(-80, 80):.0f}) scale(1)"}},duration:0.55,ease:"bounce.out"}},{tc + k * 0.04:.3f});')
    c.mark(tc)
    c.sfx_at(tc + 0.3, "thud")
    label(c, sh, tc + 0.4, "COLLAPSED", 440, 230, "red", 46)


# 53.9 "In May 2023, MLS awarded its 30th expansion place to San Diego."
def san_diego_map(c, sh, t0, t1):
    pts = us_map(c, sh, None, keys=("sd",))
    cal(c, sh, t0 + 0.05, "MAY", "2023", 1640, 230, 0.85)
    x, y = pts["sd"]
    ts = W(c, "San Diego.", t0)
    c.item(sh, p.pin(BRICK, 0.9), x, y, 1, ts - 0.3, "drop")
    c.item(sh, crest("sandiego", 150, "SD", "#24324F"), x + 260, y - 150, 1, ts - 0.1, "pop")
    c.item(sh, f'<circle r="90" fill="{MUSTARD}" {p.S}/>' + p._t("30th", 0, 18, 60, INK), x + 120, y - 330, 1, W(c, "30th", t0) - 0.1, "pop")


# 60.1 "Its owners paid a $500 million expansion fee,"
def sd_cheque(c, sh, t0, t1):
    bg(sh, "desk")
    sh.surface = "wood"
    cheque_usd(c, sh, t0 + 0.05, "MAJOR LEAGUE SOCCER", "500,000,000", 960, 470, memo="Expansion fee · San Diego",
               header="SAN DIEGO FC OWNERS", write_t=W(c, "$500", t0))
    label(c, sh, W(c, "expansion fee,", t0), "EXPANSION FEE", 960, 880, "tag", 48)


# 63.5 "and in 2025, a club that had never played a single competitive match"
def zero_matches(c, sh, t0, t1):
    sh.add(X.pitch_scene(stands=True))
    sh.surface = "busy"
    sb = X.scoreboard(["MATCHES PLAYED", "0"], 720, 300)
    c.item(sh, sb, 960, 300, 1, W(c, "never", t0) - 0.2, "drop")
    c.item(sh, crest("sandiego", 160, "SD", "#24324F"), 340, 260, 1, t0 + 0.1, "pop")
    cal(c, sh, t0 + 0.1, "SEASON", "2025", 1600, 280, 0.8)
    tw = c.uid("tw")
    sh.add(f'<g id="{tw}" transform="translate(-100 990) rotate(0)">{p.football(28)}</g>')
    c.tween(tw, W(c, "single", t0), 2.6, "translate(-100 990) rotate(0)", "translate(900 990) rotate(540)", "power1.out")


# 68.9 "walked straight into America's top division."
def walk_in(c, sh, t0, t1):
    bg(sh, "wall")
    lg = logo("mls", 0, 0, 70)
    c.item(sh, door(340, 600, "#2F5D9E", "TOP DIVISION"), 1300, 800, 1, None)
    if lg:
        c.item(sh, f'<rect x="-70" y="-55" width="140" height="110" rx="12" fill="{WHITE}" {p.S} stroke-width="5"/>' + lg, 1300, 140, 1, None)
    pl = player(c, sh, "sandiego", -200, 1010, 1.25, face=1, number="10", t0=t0, t1=t1, seed=8)
    pl.walk(t0 + 0.05, t1 - 0.2, 1290, step=0.24)
    c.item(sh, crest("sandiego", 120, "SD", "#24324F"), 360, 300, 1, t0 + 0.1, "pop")


# 72.7 "If you grew up with European football, that probably sounds strange."
def euro_fan_strange(c, sh, t0, t1):
    bg(sh, "sky", skyline="milan")
    fan = char(c, sh, 760, 1010, 1.4, EURO_FAN, face=1, t0=t0, t1=t1, seed=9)
    ts = W(c, "strange.", t0)
    fan.pose(ts - 0.3, "think").mouth(ts - 0.3, "frown")
    for k in range(3):
        c.item(sh, p.question(80 + k * 20), 1080 + k * 150, 380 - k * 60, 1, ts - 0.2 + k * 0.12, "pop")
    c.item(sh, Y.flag_en(130, 86), 300, 260, 1, t0 + 0.1, "pop")
    c.item(sh, Y.flag_it(130, 86), 300, 400, 1, t0 + 0.2, "pop")
    label(c, sh, ts, "STRANGE", 1300, 760, "red", 56)


# 77.1 "If you grew up with American sport, it sounds completely normal."
def us_fan_normal(c, sh, t0, t1):
    bg(sh, "sky")
    fan = char(c, sh, 1160, 1010, 1.4, US_FAN, face=-1, t0=t0, t1=t1, seed=10)
    tn = W(c, "normal.", t0)
    fan.pose(tn - 0.3, "shrug").mouth(tn - 0.3, "smile")
    fan.nod(tn, 2)
    for k, key in enumerate(("nfl", "nba", "mlb")):
        lg = logo(key, 0, 0, 120)
        c.item(sh, f'<rect x="-90" y="-90" width="180" height="180" rx="16" fill="{WHITE}" {p.S}/>' + lg, 340 + k * 230, 330, 1,
               W(c, "American", t0) + k * 0.12, "pop")
    c.item(sh, Y.flag_us(150, 100), 1640, 240, 1, t0 + 0.1, "pop")
    label(c, sh, tn, "NORMAL", 560, 640, "pill", 56)


# 81.2 "And American soccer is now trying to win over both of those audiences at the same time."
def both_audiences(c, sh, t0, t1):
    bg(sh, "wall")
    ef = char(c, sh, 380, 1010, 1.15, EURO_FAN, face=1, t0=t0, t1=t1, seed=11)
    uf = char(c, sh, 1540, 1010, 1.15, US_FAN, face=-1, t0=t0, t1=t1, seed=12)
    boss = char(c, sh, 960, 1010, 1.3, MLS_EXEC, face=0, t0=t0, t1=t1, seed=13)
    tb = W(c, "both", t0)
    boss.pose(tb - 0.3, "present").pose(tb + 0.4, "shake").pose(tb + 1.1, "shakeL")
    lg = logo("mls", 0, 0, 90)
    if lg:
        c.item(sh, f'<rect x="-90" y="-70" width="180" height="140" rx="14" fill="{WHITE}" {p.S}/>' + lg, 960, 230, 1, t0 + 0.1, "pop")
    ef.mouth(tb + 0.5, "grin")
    uf.mouth(tb + 1.2, "grin")
    label(c, sh, W(c, "same time.", t0) - 0.1, "AT THE SAME TIME", 960, 420, "tag", 46)


# 87.0 "That's the heart of a much bigger question."
def big_question(c, sh, t0, t1):
    bg(sh, "paper")
    c.item(sh, p.question(380), 960, 560, 1, t0 + 0.15, "drop", sfx="whoosh")
    host = char(c, sh, 1500, 1010, 1.2, HOST, face=-1, t0=t0, t1=t1, seed=14)
    host.pose(W(c, "bigger", t0), "point")


# 89.9 "Is Major League Soccer a football league?"
def q_football(c, sh, t0, t1):
    bg(sh, "wall")
    lg = logo("mls", 0, 0, 150)
    c.item(sh, f'<rect x="-140" y="-110" width="280" height="220" rx="18" fill="{WHITE}" {p.S}/>' + lg if lg else Y.signboard("MLS"),
           960, 260, 1, t0 + 0.05, "pop")
    c.item(sh, p.football(90), 560, 640, 1, W(c, "football", t0) - 0.1, "pop")
    c.item(sh, Y.pyramid(("TOP", "2ND", "3RD")), 1380, 760, 0.6, W(c, "football", t0) + 0.1, "pop")
    label(c, sh, W(c, "league?", t0) - 0.2, "A FOOTBALL LEAGUE?", 960, 920, "card", 56)


# 92.5 "Or is it an American sports league that happens to play football?"
def q_american(c, sh, t0, t1):
    bg(sh, "wall")
    for k, key in enumerate(("nfl", "nba", "mlb")):
        lg = logo(key, 0, 0, 120)
        c.item(sh, f'<rect x="-100" y="-100" width="200" height="200" rx="18" fill="{WHITE}" {p.S}/>' + lg, 560 + k * 400, 330, 1,
               W(c, "American", t0) - 0.1 + k * 0.12, "pop")
    tp = W(c, "play football?", t0)
    c.item(sh, p.football(80), 960, 640, 1, tp - 0.2, "drop")
    label(c, sh, W(c, "sports league", t0), "AN AMERICAN SPORTS LEAGUE?", 960, 900, "card", 54)


# 97.0 "For 30 years, it has been trying to be both."
def splits(c, sh, t0, t1):
    bg(sh, "paper")
    l = (f'<rect x="-330" y="0" width="660" height="150" rx="14" fill="#2F5D9E" {p.S}/>' + p._t("FOOTBALL LEAGUE", 0, 92, 44, WHITE))
    r = (f'<rect x="-330" y="0" width="660" height="150" rx="14" fill="{BRICK}" {p.S}/>' + p._t("AMERICAN SPORTS LEAGUE", 0, 92, 38, WHITE))
    a = c.item(sh, l, 600, 880, 1, None)
    b = c.item(sh, r, 1320, 880, 1, None)
    c.item(sh, p.football(46), 600, 820, 1, None)
    for k, key in enumerate(("nfl", "nba")):
        lg = logo(key, 0, 0, 70)
        if lg:
            c.item(sh, lg, 1250 + k * 140, 820, 1, None)
    ex = char(c, sh, 960, 880, 1.3, MLS_EXEC, face=0, mouth="o", t0=t0, t1=t1, seed=15)
    ex.pose(t0 + 0.05, "celebrate", legL=30, legR=30)
    tb = W(c, "both.", t0)
    c.tween(a, tb - 0.5, 1.2, "translate(0 0) scale(1)", "translate(-70 0) scale(1)", "sine.inOut")
    c.tween(b, tb - 0.5, 1.2, "translate(0 0) scale(1)", "translate(70 0) scale(1)", "sine.inOut")
    ex.pose(tb - 0.5, "celebrate", legL=44, legR=44, d=1.2, ease="sine.inOut").mouth(tb, "frown")
    lg = logo("mls", 0, 0, 90)
    if lg:
        c.item(sh, f'<rect x="-80" y="-60" width="160" height="120" rx="12" fill="{WHITE}" {p.S} stroke-width="5"/>' + lg, 1560, 240, 1, t0 + 0.1, "pop")
    c.handwrite(sh, W(c, "30 years,", t0) - 0.1, "30 years", 300, 240, 110, INK, d=0.6)


# 100.1 "And here's what makes the timing so interesting."
def timing_clock(c, sh, t0, t1):
    bg(sh, "wall")
    host = char(c, sh, 560, 1010, 1.35, HOST, face=1, t0=t0, t1=t1, seed=16)
    c.item(sh, p.clock(170), 1320, 460, 1, t0 + 0.1, "pop")
    host.pose(W(c, "timing", t0), "point").mouth(W(c, "interesting.", t0), "grin")


# 103.0 "MLS is no longer fighting to survive."
def no_longer_survive(c, sh, t0, t1):
    bg(sh, "sky", skyline=None)
    lg = logo("mls", 0, 0, 130)
    tower = Y.new_stadium(1000, "#2E4766", "MLS")
    c.item(sh, tower, 960, 880, 1, t0 + 0.05, "up")
    if lg:
        c.item(sh, f'<rect x="-120" y="-90" width="240" height="180" rx="16" fill="{WHITE}" {p.S}/>' + lg, 420, 260, 1, t0 + 0.3, "pop")
    ts = W(c, "survive.", t0)
    c.item(sh, Y.signboard("FIGHTING TO SURVIVE", 620, WHITE, INK, 44), 1480, 420, 1, W(c, "fighting", t0) - 0.2, "pop", rot=-3)
    c.strike(sh, ts - 0.1, 1480, 420, 600)


# 106.3 "Its 30 clubs and their related businesses are worth an estimated $23 billion."
def worth_23bn(c, sh, t0, t1):
    bg(sh, "paper")
    grid, centres = Y.shields_grid(30, 10, lit=tuple(range(30)), colors=[[NAVY, BRICK, MUSTARD, MONEY, SKY, "#2F5D9E"][k % 6] for k in range(30)], w=110, gap=34)
    t30 = W(c, "30 clubs", t0) - 0.2
    for k, (x, y) in enumerate(centres):
        c.item(sh, shield([NAVY, BRICK, MUSTARD, MONEY, SKY, "#2F5D9E"][k % 6], 110), 960 + x, 380 + y, 1, t30 + k * 0.025, "pop")
    tb = W(c, "$23 billion.", t0)
    c.item(sh, money_pile(8), 760, 960, 1, tb - 0.6, "up")
    c.handwrite(sh, tb - 0.1, "$23 billion", 1260, 900, 104, INK, d=0.8)
    label(c, sh, W(c, "estimated", t0), "ESTIMATED VALUE", 1500, 740, "tag", 40)


# 112.8 "Yet in the space of about a year, it has torn up its calendar, its competition format and its broadcasting model."
def torn_up(c, sh, t0, t1):
    bg(sh, "wall")
    boss = char(c, sh, 960, 1010, 1.25, COMMISH, face=0, pose="hold", t0=t0, t1=t1, seed=17)
    items = [("calendar,", p.calendar("SEASON", "MAR–DEC", 300, 280, BRICK), 420),
             ("format", f'<rect x="-160" y="-140" width="320" height="280" rx="16" fill="{WHITE}" {p.S}/>' + p._t("EAST", -75, -70, 34, INK)
              + p._t("WEST", 75, -70, 34, INK) + f'<line x1="0" y1="-120" x2="0" y2="120" {p.S} stroke-width="4"/>'
              + p._t("CONFERENCES", 0, 90, 26, INK2), 960),
             ("broadcasting", tv_screen(300, 190, p._t("TV DEAL", 0, 14, 40, INK)), 1500)]
    for k, (word, svg, x) in enumerate(items):
        tw = W(c, word, t0)
        y = 430
        for side, (cx, rot, fx) in enumerate(((-200, -28, -70), (0, 24, 70))):
            cid = c.uid("cl")
            half = (f'<clipPath id="{cid}"><path d="M{cx} -260 L{cx + 200} -260 L{cx + 200 - 10} -60 L{cx + 200 + 14} 20 L{cx + 200 - 8} 260 L{cx} 260 Z"/></clipPath>'
                    f'<g clip-path="url(#{cid})">{svg}</g>')
            i = c.item(sh, half, x, y, 1, tw - 0.55, "pop")
            c.tw(f'tl.to("#{i}",{{attr:{{transform:"translate({fx} {960 - y - 150}) rotate({rot}) scale(0.75)"}},duration:0.55,ease:"bounce.out"}},{tw + 0.15:.3f});')
        c.mark(tw + 0.15)
        boss.pose(tw - 0.1, "shake" if x > 960 else "shakeL" if x < 960 else "hold")
        if k == 0:
            c.sfx_at(tw + 0.1, "tear")
    label(c, sh, W(c, "about a year,", t0) - 0.2, "IN ABOUT A YEAR", 960, 140, "tag", 46)


# 120.3 "And one year in particular, 2029,"
def year_2029(c, sh, t0, t1):
    bg(sh, "wall")
    i = cal(c, sh, t0 + 0.1, "THE YEAR", "2029", 960, 500, 1.5, tab=MONEY)
    t29 = W(c, "2029,", t0)
    L_ = 1400
    ring = c.uid("ring")
    sh.top.append(f'<svg class="stage" viewBox="0 0 1920 1080"><ellipse id="{ring}" cx="960" cy="560" rx="300" ry="190" fill="none" stroke="{BRICK}" stroke-width="10" '
                  f'stroke-dasharray="{L_}" stroke-dashoffset="{L_}" transform="rotate(-6 960 560)"/></svg>')
    c.draw_on(f"#{ring}", t29 - 0.1, 0.6, L_)


# 123.0 "could start to tell us whether any of it works."
def does_it_work(c, sh, t0, t1):
    bg(sh, "paper")
    host = char(c, sh, 1440, 1010, 1.3, HOST, face=-1, t0=t0, t1=t1, seed=18)
    host.pose(t0 + 0.2, "think")
    boxes = ["NEW CALENDAR", "NEW FORMAT", "NEW TV DEAL"]
    for k, b in enumerate(boxes):
        c.item(sh, f'<rect x="-34" y="-34" width="68" height="68" rx="8" fill="{WHITE}" {p.S}/>', 380, 360 + k * 170, 1, t0 + 0.1 + k * 0.12, "pop")
        label(c, sh, t0 + 0.15 + k * 0.12, b, 680, 360 + k * 170, "plain", 54)
        c.item(sh, p.question(60), 380, 365 + k * 170, 1, W(c, "works.", t0) - 0.2 + k * 0.1, "pop")


# 126.6 "To understand why, you have to go back to the moment American soccer almost disappeared."
def rewind_70s(c, sh, t0, t1):
    sh.add('<rect x="0" y="0" width="1920" height="1080" fill="#E7D3AE"/>')
    sh.surface = "paper"
    tv = Y.tv90s(p._t("1984", 0, 20, 90, CREAM))
    c.item(sh, tv, 960, 900, 1.5, t0 + 0.1, "up")
    tb = W(c, "go back", t0)
    arrows = "".join(f'<path d="M{k * 70} 0 l-50 -40 l0 80 z" fill="{BRICK}" {p.S} stroke-width="4"/>' for k in range(3))
    c.item(sh, arrows, 300, 420, 1, tb, "pop")
    lg = logo("nasl", 0, 0, 150)
    if lg:
        c.item(sh, f'<rect x="-150" y="-110" width="300" height="220" rx="16" fill="{WHITE}" {p.S}/>' + lg, 1500, 260, 1, W(c, "almost", t0) - 0.2, "pop")
    c.handwrite(sh, W(c, "disappeared.", t0) - 0.3, "almost disappeared", 560, 190, 80, INK, d=0.8)
