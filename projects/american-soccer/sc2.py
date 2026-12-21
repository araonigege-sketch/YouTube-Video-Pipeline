"""Part 2 — the NASL boom and bust, the 1994 condition, and the single-entity design of MLS."""
import random

from common import (BILLIONAIRE, COMMISH, COSMOS_EXEC, HOST, INVESTOR, MLS_EXEC, MLS_EXEC2, NAVY, OWNER_A, OWNER_B, C, Char, K, L,
                    PH, W, X, Y, bg, cal, char, crest, door, label, logo, money_pile, p, player, project, shield, tv_screen,
                    us_map, INK, INK2, CREAM, MUSTARD, MONEY, BRICK, SKY, WOOD, WHITE)

RETRO = "#E7D3AE"
NASL_FAN = dict(hair="long", hair_color="#5A4632", **C.casual("#C8763A", "#6B4A2E"))
NASL_FAN2 = dict(hair="curly", hair_color="#3A2A1E", **C.casual("#5C9A57", "#3B4650"))


def retro(sh):
    sh.add(f'<rect x="0" y="0" width="1920" height="1080" fill="{RETRO}"/>'
           + "".join(f'<rect x="0" y="{760 + k * 40}" width="1920" height="22" fill="{c}" opacity=".55"/>'
                     for k, c in enumerate(("#C8763A", MUSTARD, "#5C9A57"))))
    sh.surface = "paper"


# 132.8 "In the 1970s, the North American Soccer League was spectacular."
def nasl_70s(c, sh, t0, t1):
    retro(sh)
    lg = logo("nasl", 0, 0, 220)
    c.item(sh, f'<rect x="-230" y="-150" width="460" height="300" rx="24" fill="{WHITE}" {p.S}/>' + (lg or p._t("NASL", 0, 30, 90, INK)),
           960, 380, 1, t0 + 0.1, "pop")
    c.handwrite(sh, t0 + 0.3, "the 1970s", 150, 160, 100, INK, d=0.6)
    ts = W(c, "spectacular.", t0)
    for k in range(5):
        c.item(sh, p.firework(110, [MUSTARD, BRICK, SKY, MONEY, CREAM][k]), 300 + k * 330, 680 - (k % 2) * 120, 1, ts - 0.3 + k * 0.1, "grow")
    label(c, sh, ts, "SPECTACULAR", 960, 640, "pill", 60)


# 137.8 "The New York Cosmos signed Pelé,"
def cosmos_pele(c, sh, t0, t1):
    bg(sh, "wall")
    c.item(sh, crest("cosmos", 170, "NYC", "#2F7D4A"), 960, 170, 1, t0 + 0.05, "pop")
    ex = char(c, sh, 520, 1010, 1.25, COSMOS_EXEC, face=1, t0=t0, t1=t1, seed=1)
    ph = PH("pele")
    tp = W(c, "Pelé,", t0)
    if ph:
        K.photo(c, sh, tp - 0.3, ph, "Pelé", 1360, 520, 480, rot=3, credit="pele")
    else:
        pl = player(c, sh, "cosmos", 1360, 1010, 1.25, face=-1, number="10", t0=t0, t1=t1, seed=2, hair="curly", hair_color="#22282C")
        pl.enter(tp - 0.4, "right", 0.5, dist=700)
        label(c, sh, tp, "PELÉ", 1360, 300, "tag", 56)
    c.item(sh, p.letter(("CONTRACT", "COSMOS", "________")),
           930, 660, 0.7, W(c, "signed", t0) - 0.2, "pop")
    ex.pose(W(c, "signed", t0), "present").mouth(tp, "grin")


# 140.3 "then Franz Beckenbauer,"
def cosmos_beckenbauer(c, sh, t0, t1):
    bg(sh, "cork")
    pp = PH("pele")
    if pp:
        K.photo(c, sh, None, pp, "Pelé", 620, 520, 440, rot=-4, credit="pele")
    ph = PH("beckenbauer")
    tb = W(c, "Beckenbauer,", t0) - 0.4
    if ph:
        K.photo(c, sh, tb, ph, "Franz Beckenbauer", 1300, 520, 440, rot=3, credit="beckenbauer")
    else:
        for k, (x, nm, n, hair) in enumerate(((620, "PELÉ", "10", "curly"), (1300, "BECKENBAUER", "6", "side"))):
            pl = player(c, sh, "cosmos", x, 1010, 1.25, face=1 if k == 0 else -1, number=n, t0=t0, t1=t1, seed=3 + k, hair=hair,
                        hair_color="#22282C" if k == 0 else "#8A6A3A")
            if k:
                pl.enter(tb, "right", 0.5, dist=700)
            label(c, sh, tb if k else t0 + 0.05, nm, x, 300, "tag", 50)
    c.item(sh, crest("cosmos", 130, "NYC", "#2F7D4A"), 960, 150, 1, t0 + 0.05, "pop")


# 142.0 "and filled stadiums with more than 70,000 people."
def full_stadium(c, sh, t0, t1):
    sh.add(X.pitch_scene(stands=True, banner=None))
    sh.surface = "busy"
    ph = PH("giants")
    tf = W(c, "filled", t0)
    rows = "".join(f'<rect x="{-900 + k * 60}" y="-40" width="40" height="40" rx="20" fill="{[BRICK, MUSTARD, SKY, MONEY, CREAM][k % 5]}"/>' for k in range(31))
    for r in range(3):
        c.item(sh, rows, 960, 420 + r * 60, 1, tf + r * 0.12, "up")
    c.item(sh, crest("cosmos", 150, "NYC", "#2F7D4A"), 960, 760, 1, t0 + 0.05, "pop")
    c.handwrite(sh, W(c, "70,000", t0) - 0.1, "70,000+", 1300, 860, 120, INK, d=0.6, note=True)


# 145.8 "But the league grew too quickly,"
def grew_fast(c, sh, t0, t1):
    retro(sh)
    floors = 9
    ids = []
    lg = logo("nasl", 0, 0, 80)
    tg = W(c, "grew", t0)
    for k in range(floors):
        fl = f'<rect x="-170" y="-80" width="340" height="80" fill="{[WHITE, SKY, MUSTARD][k % 3]}" {p.S} stroke-width="5"/>' + \
             "".join(f'<rect x="{x}" y="-60" width="40" height="40" fill="{INK2}" opacity=".5"/>' for x in (-120, -40, 40, 120))
        ids.append(c.item(sh, fl, 960, 1000 - k * 80, 1, tg - 0.6 + k * 0.12, "drop" if k else "up"))
    if lg:
        c.item(sh, f'<rect x="-90" y="-60" width="180" height="120" rx="12" fill="{WHITE}" {p.S} stroke-width="5"/>' + lg, 960, 1000 - floors * 80 - 40, 1, tg + 0.6, "pop")
    tq = W(c, "too quickly,", t0)
    wob = c.uid("wob")
    c.tw(f'tl.to("#{ids[-1]}",{{attr:{{transform:"translate(30 0) rotate(4) scale(1)"}},duration:0.25,yoyo:true,repeat:3}},{tq:.3f});')
    c.mark(tq)
    label(c, sh, tq, "TOO FAST", 1460, 380, "red", 54)


# 148.3 "and clubs spent far more than they earned"
def overspend(c, sh, t0, t1):
    retro(sh)
    tilt = 16
    sc = Y.scale(left_svg=money_pile(6), right_svg=money_pile(2), tilt=-tilt)
    c.item(sh, sc, 960, 820, 1.1, t0 + 0.05, "pop")
    label(c, sh, W(c, "spent", t0), "SPENT", 620, 260, "red", 54)
    label(c, sh, W(c, "earned", t0), "EARNED", 1300, 260, "tag", 54)


# 150.4 "trying to keep pace with the Cosmos."
def keep_pace(c, sh, t0, t1):
    retro(sh)
    lead = player(c, sh, "cosmos", 600, 1000, 1.1, face=1, number="10", t0=t0, t1=t1, seed=5, hair="curly", hair_color="#22282C")
    lead.walk(t0 + 0.02, t1, 1900, step=0.18, swing=32)
    chasers = []
    for k, kit in enumerate(("generic_a", "generic_b", "sanjose")):
        ch = player(c, sh, kit, 120 - k * 260, 1000, 1.0, face=1, mouth="open", t0=t0, t1=t1, seed=6 + k, crest=None)
        ch.walk(t0 + 0.02, t1, 1200 - k * 260, step=0.18, swing=32)
        c.item(sh, money_pile(2), 0, 0, 0.001, None)
    lb = c.item(sh, crest("cosmos", 110, "NYC", "#2F7D4A"), 1500, 240, 1, W(c, "Cosmos.", t0) - 0.2, "pop")
    label(c, sh, W(c, "keep pace", t0) - 0.1, "KEEPING PACE", 600, 240, "tag", 46)


# 153.0 "After its 1984 season, the NASL was gone."
def nasl_gone(c, sh, t0, t1):
    retro(sh)
    cal(c, sh, t0 + 0.05, "SEASON", "1984", 380, 300, 0.9, tab=INK2)
    lg = logo("nasl", 0, 0, 200)
    sign = f'<rect x="-230" y="-150" width="460" height="300" rx="24" fill="{WHITE}" {p.S}/>' + (lg or p._t("NASL", 0, 30, 90, INK))
    i = c.item(sh, sign, 1160, 420, 1, t0 + 0.1, "pop")
    tg = W(c, "gone.", t0)
    c.tw(f'tl.to("#{i}",{{attr:{{transform:"translate(0 560) rotate(18) scale(1)"}},duration:0.5,ease:"power2.in"}},{tg - 0.35:.3f});'
         f'tl.to("#{i}",{{opacity:0,duration:0.25}},{tg + 0.1:.3f});')
    c.mark(tg - 0.35)
    c.sfx_at(tg + 0.1, "thud")
    label(c, sh, tg + 0.1, "GONE", 1160, 420, "red", 80)


# 157.4 "So when the United States was given the 1994 World Cup,"
def wc94(c, sh, t0, t1):
    pts = us_map(c, sh, None, keys=("la", "ny"))
    lg = logo("wc94", 0, 0, 300)
    tw = W(c, "1994", t0) - 0.2
    if lg:
        c.item(sh, f'<rect x="-190" y="-190" width="380" height="380" rx="24" fill="{WHITE}" {p.S}/>' + lg, 960, 500, 1, tw, "pop")
    else:
        c.item(sh, Y.trophy("slim"), 960, 620, 1.3, tw, "drop")
    c.item(sh, Y.flag_us(160, 106), 300, 220, 1, W(c, "United States", t0), "pop")
    label(c, sh, tw + 0.3, "WORLD CUP 1994", 960, 860, "tag", 54)


# 162.0 "it came with a condition."
def condition(c, sh, t0, t1):
    bg(sh, "desk")
    sh.surface = "wood"
    lt = (f'<rect x="-330" y="-400" width="660" height="800" rx="10" fill="{WHITE}" {p.S}/>'
          + p._t("HOSTING AGREEMENT", 0, -320, 40, INK)
          + "".join(f'<line x1="-260" y1="{-240 + k * 60}" x2="{260 - (k % 3) * 60}" y2="{-240 + k * 60}" stroke="{INK2}" stroke-width="5" opacity=".5"/>' for k in range(6))
          + f'<rect x="-280" y="140" width="560" height="160" rx="10" fill="#FBF5E6" stroke="{BRICK}" stroke-width="6"/>')
    c.item(sh, lt, 960, 560, 1, t0 + 0.05, "up")
    c.handwrite(sh, W(c, "condition.", t0) - 0.3, "on one condition…", 700, 760, 70, INK, d=0.7, box=(680, 700, 1240, 860), surface="cream")


# 163.1 "The country had to launch a new professional league."
def launch_league(c, sh, t0, t1):
    bg(sh, "sky")
    c.item(sh, p.blueprint(900, 520), 960, 480, 1, t0 + 0.05, "pop")
    c.handwrite(sh, t0 + 0.4, "NEW PRO LEAGUE", 620, 400, 90, CREAM, d=0.8, box=(510, 220, 1410, 740), surface="#2E5E8A")
    tr = W(c, "launch", t0)
    rk = (f'<path d="M0 -150 Q40 -100 40 0 L-40 0 Q-40 -100 0 -150 Z" fill="{WHITE}" {p.S}/>'
          f'<path d="M-40 -30 L-80 30 L-40 10 Z M40 -30 L80 30 L40 10 Z" fill="{BRICK}" {p.S} stroke-width="5"/>'
          f'<path d="M-24 10 Q0 90 24 10 Z" fill="{MUSTARD}"/>')
    i = c.item(sh, rk, 1600, 900, 1, tr - 0.3, "pop")
    c.tween(i, tr, 1.2, "translate(0 0) scale(1)", "translate(0 -700) scale(1)", "power2.in")


# 166.6 "And the people who built it had one overriding goal."
def founders(c, sh, t0, t1):
    bg(sh, "wall")
    c.item(sh, f'<rect x="-520" y="0" width="1040" height="40" fill="{WOOD}" {p.S}/><rect x="-480" y="40" width="30" height="200" fill="{WOOD}" {p.S}/>'
           f'<rect x="450" y="40" width="30" height="200" fill="{WOOD}" {p.S}/>', 960, 760, 1, None)
    for k, (x, look) in enumerate(((560, MLS_EXEC), (960, COMMISH), (1360, MLS_EXEC2))):
        ch = char(c, sh, x, 760, 1.05, look, face=[1, 0, -1][k], t0=t0, t1=t1, seed=10 + k)
        ch.nod(W(c, "goal.", t0) + k * 0.1, 1)
    c.item(sh, p.blueprint(520, 300), 960, 640, 0.6, None)
    c.item(sh, f'<circle r="80" fill="{WHITE}" {p.S}/><circle r="54" fill="{BRICK}" {p.S} stroke-width="5"/><circle r="26" fill="{WHITE}" {p.S} stroke-width="5"/>',
           960, 140, 1, W(c, "one", t0), "pop")
    label(c, sh, W(c, "goal.", t0) - 0.1, "ONE GOAL", 1500, 150, "tag", 48)


# 170.3 "Never again."
def never_again(c, sh, t0, t1):
    bg(sh, "paper")
    lg = logo("nasl", 0, 0, 150)
    if lg:
        c.item(sh, f'<rect x="-170" y="-120" width="340" height="240" rx="18" fill="{WHITE}" {p.S}/>' + lg, 960, 300, 0.9, None)
        c.strike(sh, t0 + 0.25, 960, 300, 300, color=BRICK)
    label(c, sh, t0 + 0.05, "NEVER AGAIN", 960, 640, "red", 110, sfx="stamp")


# 172.0 "That's why MLS, which kicked off in 1996, looks the way it does."
def kickoff_1996(c, sh, t0, t1):
    sh.add(X.pitch_scene(stands=True))
    sh.surface = "busy"
    cal(c, sh, t0 + 0.05, "KICK-OFF", "1996", 1640, 250, 0.85, tab=MONEY)
    # period-correct: no modern MLS crest in 1996
    c.item(sh, f'<rect x="-130" y="-70" width="260" height="140" rx="16" fill="{WHITE}" {p.S}/>' + p._t("MLS", 0, 22, 70, INK), 300, 250, 1, W(c, "MLS,", t0), "pop")
    a = player(c, sh, "sanjose", 820, 1010, 1.2, face=1, number="9", t0=t0, t1=t1, seed=12, crest=None)
    b = player(c, sh, "generic_b", 1160, 1010, 1.2, face=-1, number="10", t0=t0, t1=t1, seed=13, crest=None)
    ball = c.uid("b")
    sh.add(f'<g id="{ball}" transform="translate(990 990) scale(1)">{p.football(30)}</g>')
    tk = W(c, "kicked off", t0)
    a.pose(tk - 0.15, "rest", legR=30, d=0.15)
    c.tween(ball, tk, 0.5, "translate(990 990) scale(1)", "translate(1500 990) scale(1)", "power2.out")


# 175.0 "looks the way it does."
def looks_way(c, sh, t0, t1):
    bg(sh, "wall")
    host = char(c, sh, 560, 1010, 1.35, HOST, face=1, t0=t0, t1=t1, seed=14)
    host.pose(t0 + 0.1, "present")
    lg = logo("mls", 0, 0, 220)
    if lg:
        c.item(sh, f'<rect x="-190" y="-150" width="380" height="300" rx="22" fill="{WHITE}" {p.S}/>' + lg, 1300, 480, 1, t0 + 0.1, "pop")
    c.item(sh, p.magnifier(90), 1460, 620, 1, t0 + 0.5, "pop")


# 177.3 "In much of Europe, the clubs came first and the leagues came later."
def clubs_first(c, sh, t0, t1):
    bg(sh, "sky", skyline="milan")
    tc = W(c, "clubs came first", t0)
    for k in range(4):
        c.item(sh, Y.townhouse(), 380 + k * 390, 880, 0.7, tc - 0.2 + k * 0.15, "up")
        c.item(sh, shield([BRICK, "#2F5D9E", MONEY, MUSTARD][k], 90), 380 + k * 390, 520, 1, tc + k * 0.15, "pop")
    tl_ = W(c, "leagues came later.", t0)
    arch = (f'<path d="M-760 60 Q0 -150 760 60" fill="none" {p.S} stroke-width="40" stroke="{INK}"/>'
            f'<path d="M-760 60 Q0 -150 760 60" fill="none" stroke="{MUSTARD}" stroke-width="26"/>')
    c.item(sh, arch, 960, 330, 1, tl_ - 0.2, "down")
    label(c, sh, tl_, "THE LEAGUE", 960, 200, "tag", 48)
    c.handwrite(sh, tc - 0.2, "1st: clubs", 120, 140, 74, INK, d=0.5, sfx=None)


# 181.6 "America built both at once, as parts of the same business."
def built_once(c, sh, t0, t1):
    bg(sh, "sky", skyline="generic")
    tb = W(c, "both at once,", t0) - 0.3
    bld = (f'<rect x="-640" y="-520" width="1280" height="520" fill="{WHITE}" {p.S}/>'
           f'<path d="M-680 -520 L0 -700 L680 -520 Z" fill="#2E4766" {p.S}/>'
           + "".join(f'<rect x="{-600 + k * 300}" y="-300" width="240" height="260" rx="10" fill="{SKY}" {p.S} stroke-width="5"/>' for k in range(4)))
    c.item(sh, bld, 960, 1000, 1, tb, "up")
    lg = logo("mls", 0, 0, 120)
    c.item(sh, f'<rect x="-110" y="-80" width="220" height="160" rx="14" fill="{WHITE}" {p.S}/>' + (lg or p._t("MLS", 0, 20, 60, INK)), 960, 400, 1, tb + 0.3, "pop")
    for k in range(4):
        c.item(sh, shield([BRICK, NAVY, MONEY, MUSTARD][k], 90), 480 + k * 300, 840, 1, tb + 0.5 + k * 0.1, "pop")
    label(c, sh, W(c, "same business.", t0) - 0.2, "ONE BUSINESS", 960, 140, "pill", 54)


# 186.2 "The league owned the player contracts"
def league_contracts(c, sh, t0, t1):
    bg(sh, "wall")
    cab = (f'<rect x="-200" y="-520" width="400" height="520" rx="10" fill="#7D8A90" {p.S}/>'
           + "".join(f'<rect x="-170" y="{-490 + k * 165}" width="340" height="140" rx="8" fill="#9AA3A8" {p.S} stroke-width="5"/>'
                     f'<rect x="-40" y="{-440 + k * 165}" width="80" height="20" rx="8" fill="{INK}"/>' for k in range(3)))
    c.item(sh, cab, 1280, 1000, 1, None)
    lg = logo("mls", 0, 0, 70)
    if lg:
        c.item(sh, f'<rect x="-70" y="-50" width="140" height="100" rx="10" fill="{WHITE}" {p.S} stroke-width="5"/>' + lg, 1280, 420, 1, None)
    boss = char(c, sh, 700, 1010, 1.3, COMMISH, face=1, pose="hold", t0=t0, t1=t1, seed=15)
    to = W(c, "contracts", t0)
    for k in range(3):
        doc = (f'<rect x="-60" y="-80" width="120" height="160" rx="6" fill="{WHITE}" {p.S} stroke-width="4"/>'
               + p._t("CONTRACT", 0, -40, 16, INK) + "".join(f'<line x1="-40" y1="{-10 + j * 22}" x2="40" y2="{-10 + j * 22}" stroke="{INK2}" stroke-width="3"/>' for j in range(3)))
        i = c.item(sh, doc, 820 + k * 40, 620, 1, to - 0.5 + k * 0.1, "pop")
        c.tween(i, to + 0.1 + k * 0.15, 0.5, "translate(0 0) scale(1)", f"translate({460 - k * 40} 40) scale(0.4)", "power2.inOut")
    label(c, sh, W(c, "owned", t0), "LEAGUE-OWNED CONTRACTS", 760, 200, "tag", 44)


# 188.6 "and controlled the spending,"
def spending_valve(c, sh, t0, t1):
    bg(sh, "wall")
    pipe = (f'<rect x="-760" y="-40" width="1520" height="80" fill="#9AA3A8" {p.S}/>'
            f'<rect x="-60" y="-70" width="120" height="140" rx="12" fill="#7D8A90" {p.S}/>')
    c.item(sh, pipe, 960, 420, 1, None)
    wheel = c.uid("wh")
    sh.add(f'<g id="{wheel}" transform="translate(960 300) rotate(0)"><circle r="80" fill="none" stroke="{INK}" stroke-width="18"/>'
           f'<line x1="-80" y1="0" x2="80" y2="0" stroke="{INK}" stroke-width="12"/><line x1="0" y1="-80" x2="0" y2="80" stroke="{INK}" stroke-width="12"/><circle r="20" fill="{MUSTARD}" {p.S} stroke-width="5"/></g>')
    tc = W(c, "controlled", t0)
    c.tween(wheel, tc - 0.1, 0.8, "translate(960 300) rotate(0)", "translate(960 300) rotate(-120)", "power2.inOut")
    for k in range(5):
        c.item(sh, p.euro_coin(40).replace("€", "$"), 1500 + k * 40, 600 + (k % 2) * 30, 1, tc + 0.4 + k * 0.1, "drop")
    boss = char(c, sh, 620, 1010, 1.25, COMMISH, face=1, t0=t0, t1=t1, seed=16)
    boss.pose(tc - 0.2, "point")
    label(c, sh, W(c, "spending,", t0) - 0.2, "SPENDING CONTROLLED", 1300, 820, "tag", 44)


# 190.4 "while investors ran the individual clubs"
def investors_run(c, sh, t0, t1):
    bg(sh, "wall")
    looks = (OWNER_A, OWNER_B, INVESTOR)
    ti = W(c, "investors", t0)
    for k in range(3):
        x = 420 + k * 540
        c.item(sh, shield([BRICK, NAVY, MONEY][k], 120), x, 280, 1, ti - 0.1 + k * 0.12, "pop")
        c.item(sh, f'<rect x="-200" y="0" width="400" height="160" fill="{WOOD}" {p.S}/>', x, 860, 1, None)
        ch = char(c, sh, x, 860, 1.0, looks[k], face=0, t0=t0, t1=t1, seed=17 + k)
        ch.pose(W(c, "ran", t0) + k * 0.15, "present")
    label(c, sh, W(c, "individual clubs", t0), "INVESTORS RUN THE CLUBS", 960, 120, "tag", 44)


# 192.9 "and held a stake in the whole enterprise."
def stake_pie(c, sh, t0, t1):
    bg(sh, "paper")
    import math
    n = 10
    tw = W(c, "stake", t0)
    for k in range(n):
        a0, a1 = k / n * 2 * math.pi - math.pi / 2, (k + 1) / n * 2 * math.pi - math.pi / 2
        r = 300
        d = f"M0 0 L{r * math.cos(a0):.1f} {r * math.sin(a0):.1f} A{r} {r} 0 0 1 {r * math.cos(a1):.1f} {r * math.sin(a1):.1f} Z"
        c.item(sh, f'<path d="{d}" fill="{[NAVY, BRICK, MUSTARD, MONEY, SKY][k % 5]}" {p.S} stroke-width="5"/>', 760, 560, 1, tw - 0.3 + k * 0.05, "grow")
    lg = logo("mls", 0, 0, 90)
    c.item(sh, f'<circle r="100" fill="{WHITE}" {p.S}/>' + (lg or p._t("MLS", 0, 18, 50, INK)), 760, 560, 1, tw + 0.3, "pop")
    inv = char(c, sh, 1440, 1010, 1.3, INVESTOR, face=-1, t0=t0, t1=t1, seed=20)
    inv.pose(W(c, "whole", t0), "point").mouth(W(c, "whole", t0), "grin")
    label(c, sh, W(c, "enterprise.", t0) - 0.2, "A STAKE IN THE WHOLE LEAGUE", 760, 940, "card", 40)


# 195.8 "And just like in the NFL or the NBA,"
def nfl_nba(c, sh, t0, t1):
    bg(sh, "wall")
    for k, (key, word) in enumerate((("nfl", "NFL"), ("nba", "NBA"))):
        lg = logo(key, 0, 0, 240)
        c.item(sh, f'<rect x="-190" y="-190" width="380" height="380" rx="26" fill="{WHITE}" {p.S}/>' + (lg or p._t(word, 0, 30, 90, INK)),
               620 + k * 680, 480, 1, W(c, word, t0) - 0.2, "pop")
    c.item(sh, Y.flag_us(150, 100), 960, 820, 1, t0 + 0.1, "pop")


# 198.0 "there was no promotion or relegation."
def no_promrel(c, sh, t0, t1):
    bg(sh, "wall")
    lift = (f'<rect x="-260" y="-640" width="520" height="640" fill="#9AA3A8" {p.S}/>'
            f'<rect x="-220" y="-600" width="210" height="600" fill="#C7CED1" {p.S} stroke-width="5"/><rect x="10" y="-600" width="210" height="600" fill="#C7CED1" {p.S} stroke-width="5"/>'
            f'<rect x="-120" y="-720" width="240" height="70" rx="10" fill="#22282C" {p.S} stroke-width="5"/>')
    c.item(sh, lift, 960, 1000, 1, None)
    up = f'<circle r="50" fill="{WHITE}" {p.S}/><path d="M0 -26 L24 12 L-24 12 Z" fill="{MONEY}"/>'
    dn = f'<circle r="50" fill="{WHITE}" {p.S}/><path d="M0 26 L24 -12 L-24 -12 Z" fill="{BRICK}"/>'
    tp = W(c, "promotion", t0)
    c.item(sh, up, 1340, 520, 1, tp - 0.1, "pop")
    label(c, sh, tp, "PROMOTION", 1560, 520, "plain", 44)
    tr = W(c, "relegation.", t0)
    c.item(sh, dn, 1340, 680, 1, tr - 0.1, "pop")
    label(c, sh, tr, "RELEGATION", 1560, 680, "plain", 44)
    c.item(sh, Y.signboard("OUT OF ORDER", 420, MUSTARD, INK, 40), 960, 520, 1, W(c, "no", t0), "stamp", rot=-6, sfx="stamp")


# 201.4 "Clubs paid to join,"
def pay_to_join(c, sh, t0, t1):
    bg(sh, "wall")
    c.item(sh, door(320, 580, "#2E4766", "MEMBERS ONLY"), 1360, 800, 1, None)
    lg = logo("mls", 0, 0, 70)
    if lg:
        c.item(sh, f'<rect x="-70" y="-50" width="140" height="100" rx="10" fill="{WHITE}" {p.S} stroke-width="5"/>' + lg, 1360, 140, 1, None)
    own = char(c, sh, 700, 1010, 1.25, OWNER_A, face=1, pose="hold", t0=t0, t1=t1, seed=21)
    tp = W(c, "paid", t0)
    i = c.item(sh, money_pile(4), 700, 760, 0.6, tp - 0.3, "pop")
    c.tween(i, tp + 0.2, 0.6, "translate(0 0) scale(0.6)", "translate(500 -40) scale(0.6)", "power2.inOut")
    c.sfx_at(tp + 0.7, "coin")
    label(c, sh, W(c, "join,", t0), "ENTRY FEE", 700, 280, "tag", 48)


# 203.3 "and they couldn't lose their place simply because they had a bad season."
def safe_seat(c, sh, t0, t1):
    bg(sh, "paper")
    rows = [("1", "CLUB A", NAVY), ("2", "CLUB B", MONEY), ("…", "", WHITE), ("29", "CLUB C", MUSTARD), ("30", "YOUR CLUB", BRICK)]
    for k, (pos, nm, col) in enumerate(rows):
        row = (f'<rect x="-420" y="-44" width="840" height="88" rx="10" fill="{WHITE if k != 4 else "#F4D5CF"}" {p.S} stroke-width="5"/>'
               + p._t(pos, -360, 16, 40, INK) + (f'<rect x="-290" y="-24" width="40" height="48" rx="6" fill="{col}" {p.S} stroke-width="3"/>' if nm else "")
               + p._t(nm, -40, 16, 38, INK))
        c.item(sh, row, 760, 250 + k * 120, 1, t0 + 0.05 + k * 0.06, "left")
    tb = W(c, "bad season.", t0)
    lock = (f'<rect x="-60" y="-20" width="120" height="100" rx="12" fill="{MUSTARD}" {p.S}/>'
            f'<path d="M-36 -20 L-36 -60 A36 36 0 0 1 36 -60 L36 -20" fill="none" {p.S} stroke-width="12"/>')
    c.item(sh, lock, 1300, 740, 1, W(c, "couldn't", t0), "pop")
    label(c, sh, W(c, "lose their place", t0), "PLACE GUARANTEED", 1500, 480, "pill", 44)
    c.handwrite(sh, tb - 0.1, "still in next season", 1080, 920, 64, INK, d=0.7)


# 207.5 "To be fair, it was a design built for survival."
def built_survival(c, sh, t0, t1):
    bg(sh, "sky")
    c.item(sh, p.blueprint(820, 480), 760, 520, 1, t0 + 0.05, "pop")
    c.handwrite(sh, t0 + 0.4, "MLS · 1996", 460, 420, 74, CREAM, d=0.6, box=(370, 300, 1150, 740), surface="#2E5E8A", sfx=None)
    buoy = (f'<circle r="140" fill="{BRICK}" {p.S}/><circle r="70" fill="#CFE0DC" {p.S}/>'
            + "".join(f'<path d="M{140 * __import__("math").cos(a):.0f} {140 * __import__("math").sin(a):.0f} L{70 * __import__("math").cos(a):.0f} {70 * __import__("math").sin(a):.0f}" stroke="{WHITE}" stroke-width="40"/>'
                      for a in (0.4, 2.0, 3.6, 5.2)))
    c.item(sh, buoy, 1500, 520, 1, W(c, "survival.", t0) - 0.3, "drop")
    label(c, sh, W(c, "survival.", t0), "BUILT FOR SURVIVAL", 960, 900, "tag", 50)


# 210.9 "In 2002, MLS folded both of its Florida clubs"
def florida_folded(c, sh, t0, t1):
    pts = us_map(c, sh, None, keys=("tampa", "ftl"), fit=[[-88, 31], [-79.5, 24.5]], pad=120, canada=False)
    cal(c, sh, t0 + 0.05, "SEASON", "2002", 300, 220, 0.8, tab=INK2)
    for k, (key, cr, nm, col) in enumerate((("tampa", "mutiny", "TAMPA BAY MUTINY", "#2F5D9E"), ("ftl", "fusion", "MIAMI FUSION", BRICK))):
        x, y = pts[key]
        c.item(sh, p.pin(BRICK, 0.8), x, y, 1, t0 + 0.2 + k * 0.2, "drop")
        cx, cy = (620, 420) if k == 0 else (620, 800)
        c.item(sh, f'<line x1="0" y1="0" x2="{x - cx:.0f}" y2="{y - 40 - cy:.0f}" stroke="{INK}" stroke-width="4" stroke-dasharray="10 10"/>', cx, cy, 1, t0 + 0.4 + k * 0.2, "fade")
        i = c.item(sh, crest(cr, 170, nm[:3], col), cx, cy, 1, t0 + 0.4 + k * 0.2, "pop")
        label(c, sh, t0 + 0.5 + k * 0.2, nm, cx, cy + 140, "tag", 30)
        tf = W(c, "folded", t0)
        c.tw(f'tl.to("#{i}",{{attr:{{transform:"translate(0 0) scale(1 0.02)"}},duration:0.35,ease:"power2.in"}},{tf + k * 0.25:.3f});')
        c.item(sh, Y.signboard("FOLDED", 220, BRICK, WHITE, 40), cx, cy, 1, tf + 0.35 + k * 0.25, "stamp", rot=-8, sfx="stamp" if k == 0 else None)


# 214.6 "and shrank from 12 teams to 10."
def shrank(c, sh, t0, t1):
    bg(sh, "paper")
    ids = []
    for k in range(12):
        x, y = 560 + (k % 6) * 160, 420 + (k // 6) * 200
        ids.append(c.item(sh, shield([NAVY, BRICK, MUSTARD, MONEY, SKY, "#2F5D9E"][k % 6], 110), x, y, 1, t0 + 0.05 + k * 0.03, "pop"))
    c.handwrite(sh, W(c, "12", t0) - 0.1, "12", 260, 520, 140, INK, d=0.3, sfx=None)
    t10 = W(c, "to 10.", t0)
    for k in (5, 11):
        c.tw(f'tl.to("#{ids[k]}",{{opacity:0,attr:{{transform:"translate(0 120) scale(0.6)"}},duration:0.4}},{t10 - 0.2:.3f});')
    c.mark(t10 - 0.2)
    c.handwrite(sh, t10 + 0.1, "10", 1600, 520, 140, BRICK, d=0.3, sfx=None, pencil=False)   # one pencil at a time


# 217.8 "But it didn't collapse, and by 2025, it had 30."
def grew_30(c, sh, t0, t1):
    bg(sh, "paper")
    t30 = W(c, "30.", t0) - 0.5
    for k in range(30):
        x, y = 330 + (k % 10) * 140, 300 + (k // 10) * 170
        tk = t0 + 0.05 + k * 0.02 if k < 10 else t30 + (k - 10) * 0.025
        c.item(sh, shield([NAVY, BRICK, MUSTARD, MONEY, SKY, "#2F5D9E"][k % 6], 100), x, y, 1, tk, "pop")
    cal(c, sh, W(c, "2025,", t0) - 0.2, "BY", "2025", 1700, 860, 0.7, tab=MONEY)
    c.handwrite(sh, t30 + 0.6, "30 clubs", 760, 900, 110, INK, d=0.5)


# 222.6 "It had built something American soccer had failed to produce for decades,"
def failed_decades(c, sh, t0, t1):
    bg(sh, "paper")
    line = f'<line x1="-760" y1="0" x2="760" y2="0" {p.S} stroke-width="8"/>'
    c.item(sh, line, 960, 600, 1, t0 + 0.05, "fade")
    yrs = [("1968", -700), ("1984", -280), ("1996", 140), ("2025", 640)]
    for k, (yr, x) in enumerate(yrs):
        c.item(sh, f'<circle r="22" fill="{[BRICK, BRICK, MONEY, MONEY][k]}" {p.S} stroke-width="5"/>', 960 + x, 600, 1, t0 + 0.2 + k * 0.2, "pop")
        label(c, sh, t0 + 0.25 + k * 0.2, yr, 960 + x, 680, "plain", 44)
    for k, txt in enumerate(("NASL", "GONE")):
        label(c, sh, t0 + 0.5 + k * 0.2, txt, 960 + yrs[k][1], 520, "red" if k else "tag", 36)
    label(c, sh, W(c, "decades,", t0) - 0.2, "DECADES OF FAILURE", 470, 360, "card", 40)
    label(c, sh, W(c, "built", t0), "MLS", 960 + 140, 520, "tag", 36)


# 227.0 "a professional league that investors actually wanted to buy into."
def investors_queue(c, sh, t0, t1):
    bg(sh, "wall")
    c.item(sh, door(300, 560, "#2E4766", "MLS"), 1640, 800, 1, None)
    looks = (INVESTOR, OWNER_A, OWNER_B, BILLIONAIRE)
    tw = W(c, "investors", t0)
    for k, look in enumerate(looks):
        ch = char(c, sh, 1300 - k * 300, 1010, 1.1, look, face=1, t0=t0, t1=t1, seed=22 + k)
        ch.enter(tw - 0.2 + k * 0.12, "left", 0.5, dist=900)
        c.item(sh, p.briefcase(), 1360 - k * 300, 900, 0.6, tw + 0.2 + k * 0.12, "pop")
    label(c, sh, W(c, "wanted to buy", t0), "INVESTORS WANT IN", 760, 220, "pill", 54)
