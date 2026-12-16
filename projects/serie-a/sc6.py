"""Part 6: the catch — club votes, the CVC precedent, the kind of cheque, selling to grow vs selling to survive."""
from common import (HOST, INVESTOR, PRESIDENT, BOARD_A, BOARD_B, C, Char, K, L, PH, W, X, Y, bg, char, label, logo, p, project, seated,
                    INK, INK2, CREAM, MUSTARD, MONEY, BRICK, SKY, WOOD, WHITE)

AVENUE = dict(C.investor(), sunglasses=False, glasses=True, hair="side")
RIVAL = dict(C.executive("grey", tie="#22282C"), hair="slick", hair_color="#7D8A90", sunglasses=True)
CLUB_PINS = ["#C0453C", "#2F5D9E", "#22282C", "#8E2A35", "#5B3A8C", "#2B57A3", "#3D6C9A", "#B23A3A"]


# 504.8 "But there's a catch."
def the_catch(c, sh, t0, t1):
    bg(sh, "desk")
    c.item(sh, X.cheque(header="AVENUE CAPITAL"), 960, 560, 0.9, None)
    hook = (f'<line x1="0" y1="-700" x2="0" y2="-60" stroke="{INK}" stroke-width="4"/>'
            f'<path d="M0 -60 L0 0 Q0 50 40 50 Q70 50 70 20" fill="none" {p.S} stroke-width="10"/>')
    c.item(sh, hook, 1280, 520, 1, t0 + 0.1, "down", bleed=True)
    label(c, sh, W(c, "catch.", t0), "BUT…", 520, 200, "red", 60)


# 506.6 "In November 2026, Reuters reported that some clubs had doubts,"
def reuters_nov(c, sh, t0, t1):
    bg(sh, "desk")
    lg = L("reuters")
    K.news(c, sh, t0 + 0.1, "REUTERS", "Some Serie A clubs have doubts; talks on the rights deal slow",
           960, 520, 1150, date="November 2026", logo=c.asset(lg) if lg else None)


# 510.6 "and the talks slowed."
def talks_slow(c, sh, t0, t1):
    back, front = X.boardroom(p._t("THE DEAL", 0, 10, 60, INK2))
    sh.add(back)
    for k, x in enumerate((520, 960, 1400)):
        look = dict(hair=["side", "slick", "short"][k], **C.executive(["navy", "black", "grey"][k], tie=CLUB_PINS[k], pin=CLUB_PINS[k]))
        ch = seated(c, sh, x, look, face=[1, 0, -1][k], t0=t0, t1=t1, seed=k)
        ch.pose(t0 + 0.2 + k * 0.2, "cross").mouth(t0 + 0.2 + k * 0.2, "flat")
    sh.add(front)
    snail = (f'<path d="M-90 0 Q-90 -20 -60 -20 L60 -20 Q90 -20 100 0 Z" fill="#C9A2A0" {p.S} stroke-width="4"/>'
             f'<circle cx="-10" cy="-60" r="50" fill="{MUSTARD}" {p.S}/><path d="M-10 -60 m-28 0 a28 28 0 1 1 28 28" fill="none" {p.S} stroke-width="4"/>'
             f'<line x1="90" y1="-20" x2="110" y2="-60" {p.S} stroke-width="4"/>')
    sn = c.item(sh, snail, 700, 700, 1, t0 + 0.2, "pop")
    c.tween(sn, t0 + 0.4, t1 - t0 - 0.4, "translate(0 0) scale(1)", "translate(160 0) scale(1)", "none")


# 513.8 "Any deal needs 14 of the 20 clubs."
def vote_14(c, sh, t0, t1):
    bg(sh, "paper")
    grid, centres = Y.shields_grid(20, 10, lit=(), w=120, gap=30)
    c.item(sh, grid, 960, 460, 1, t0 + 0.05, "fade")
    hands = []
    t14 = W(c, "14", t0) - 0.6
    for k in range(14):
        x, y = centres[k]
        tick = f'<path d="M-40 -60 L40 -60 L40 0 Q40 40 0 54 Q-40 40 -40 0 Z" fill="{MONEY}" {p.S} stroke-width="4"/>'
        c.item(sh, tick, 960 + x, 460 + y, 1, t14 + k * 0.06, "pop")
    c.handwrite(sh, W(c, "14", t0) + 0.4, "14 of 20 must say yes", 520, 900, 84, INK, d=0.9)


# 517.1 "And in 2021, a €1.7 billion offer from a CVC-led group"
def cvc_offer(c, sh, t0, t1):
    bg(sh, "desk")
    c.handwrite(sh, t0 + 0.1, "2021", 140, 200, 110, INK, d=0.4, sfx=None)
    c.item(sh, X.cheque(header="CVC-LED GROUP", memo="for a share of Serie A's media company"), 1060, 560, 0.85, t0 + 0.5, "up")
    c.handwrite(sh, W(c, "€1.7", t0), "1,700,000,000", 1240, 462, 54, INK, d=0.8, sfx=None, surface="cream")
    lg = L("cvc")
    if lg:
        c.item(sh, X.logo(lg, 0, 0, 80), 1500, 230, 1, W(c, "CVC-led", t0), "pop")


# 521.0 "fell apart when too many clubs pulled out."
def clubs_walk_out(c, sh, t0, t1):
    back, front = X.boardroom(p._t("CVC OFFER · 2021", 0, 10, 52, INK2))
    sh.add(back)
    sh.add(front)
    tp = W(c, "pulled", t0) - 0.4
    for k in range(4):
        look = dict(hair=["side", "slick", "short", "curly"][k], **C.executive(["navy", "black", "grey", "charcoal"][k], tie=CLUB_PINS[k + 3], pin=CLUB_PINS[k + 3]))
        ch = Char(c, 700 + k * 180, 1010, 1.0, face=1, pose="cross", mouth="frown", **look)
        sh.add(ch.svg())
        ch.walk(tp + k * 0.15, tp + k * 0.15 + 1.2, 2200)
    label(c, sh, W(c, "apart", t0), "IT FELL APART", 960, 120, "red", 52)


# 526.6 "So believing in Italian football and actually signing the cheque are different things."
def believe_vs_sign(c, sh, t0, t1):
    bg(sh, "desk")
    c.item(sh, X.cheque(header="INVESTOR"), 1060, 560, 0.85, None)
    heart = f'<path d="M0 30 C-80 -30 -60 -110 0 -70 C60 -110 80 -30 0 30 Z" fill="{BRICK}" {p.S}/>'
    c.item(sh, heart, 320, 300, 1.3, W(c, "believing", t0), "pop")
    pen = f'<g transform="rotate(-40)"><rect x="-12" y="-220" width="24" height="200" rx="8" fill="#22282C" {p.S} stroke-width="4"/><path d="M-12 -20 L0 10 L12 -20 Z" fill="{MUSTARD}" {p.S} stroke-width="3"/></g>'
    pid = c.item(sh, pen, 1340, 700, 1, W(c, "signing", t0) - 0.2, "right")
    c.tween(pid, W(c, "signing", t0) + 0.3, 0.3, "translate(0 0) scale(1)", "translate(0 -40) scale(1)", "sine.inOut", repeat=3, yoyo=True)
    label(c, sh, W(c, "different", t0), "DIFFERENT THINGS", 960, 140, "card", 46)


# 532.3 "And the kind of cheque matters too."
def kind_of_cheque(c, sh, t0, t1):
    bg(sh, "desk")
    c.item(sh, X.cheque(header="OFFER A"), 520, 520, 0.6, t0 + 0.05, "left")
    c.item(sh, X.cheque(header="OFFER B"), 1400, 560, 0.6, t0 + 0.25, "right")
    c.item(sh, p.question(120), 960, 540, 1, W(c, "kind", t0), "pop")


# 534.7 "Avenue was reportedly preferred partly because its offer didn't include certain protections on future income"
def protections(c, sh, t0, t1):
    bg(sh, "sky", skyline="generic")
    a = char(c, sh, 520, 1000, 1.3, AVENUE, face=1, pose="present", mouth="grin", t0=t0, t1=t1, seed=1)
    c.item(sh, Y.signboard("AVENUE", size=34), 520, 330, 1, t0 + 0.05, "pop")
    r = char(c, sh, 1400, 1000, 1.3, RIVAL, face=-1, pose="hold", mouth="flat", t0=t0, t1=t1, seed=2)
    c.item(sh, Y.signboard("RIVAL BIDDERS", size=34), 1400, 330, 1, t0 + 0.15, "pop")
    tp = W(c, "protections", t0)
    c.item(sh, Y.umbrella(SKY), 1400, 420, 1, tp - 0.1, "down")
    c.item(sh, p.money_bag("€"), 1400, 760, 0.7, tp + 0.1, "pop")
    c.item(sh, p.tick_chip(32), 700, 300, 1, W(c, "preferred", t0), "pop")


# 540.7 "that rival investors wanted."
def rival_wanted(c, sh, t0, t1):
    bg(sh, "sky", skyline="generic")
    r = char(c, sh, 960, 1000, 1.5, RIVAL, face=0, pose="hold", mouth="smile", t0=t0, t1=t1, seed=3)
    c.item(sh, Y.umbrella(SKY), 960, 330, 1.3, None)
    for k in range(8):
        drop = f'<path d="M0 0 q 8 20 0 30 q -8 -10 0 -30" fill="{SKY}" {p.S} stroke-width="2"/>'
        c.item(sh, drop, 400 + k * 150, 80 + (k % 3) * 40, 1, t0 + k * 0.08, "drop")
    label(c, sh, t0 + 0.2, "PROTECTION ON FUTURE INCOME", 960, 1000, "card", 40)


# 544.1 "In other words, it was offering to share more of the commercial risk."
def shared_risk(c, sh, t0, t1):
    bg(sh, "sky", skyline="milan")
    a = char(c, sh, 620, 1000, 1.3, AVENUE, face=1, pose="holdup", mouth="grin", t0=t0, t1=t1, seed=4)
    pz = char(c, sh, 1300, 1000, 1.3, PRESIDENT, face=-1, pose="holdup", mouth="grin", t0=t0, t1=t1, seed=5)
    a.pose(t0 + 0.1, "rest", armR=(120, 60), armL=(10, -6))
    pz.pose(t0 + 0.1, "rest", armL=(120, 60), armR=(10, -6))
    c.item(sh, Y.box("RISK", 520, 200, WOOD), 960, 500, 1, W(c, "share", t0) - 0.2, "down", sfx="thud")
    label(c, sh, W(c, "commercial", t0), "SHARED RISK", 960, 130, "tag", 50)


# 548.3 "And if you watched our episode on French football,"
def french_episode(c, sh, t0, t1):
    bg(sh, "wall")
    inner = Y.flag_fr(260, 170) + (X.logo(L("ligue1"), 120, 50, 90) if L("ligue1") else "")
    c.item(sh, p.tv(620, 380, CREAM, inner), 960, 480, 1, t0 + 0.05, "pop")
    label(c, sh, W(c, "episode", t0), "OUR EPISODE ON FRENCH FOOTBALL", 960, 820, "card", 44)
    h = char(c, sh, 1640, 1000, 1.1, HOST, face=-1, pose="pointL", t0=t0, t1=t1, seed=6)


# 551.6 "you'll understand why that distinction matters."
def distinction(c, sh, t0, t1):
    bg(sh, "paper")
    c.item(sh, Y.puzzle_piece(SKY, "GROW"), 620, 540, 1.1, t0 + 0.05, "left")
    c.item(sh, Y.puzzle_piece(BRICK, "SURVIVE"), 1300, 540, 1.1, t0 + 0.2, "right")
    label(c, sh, W(c, "distinction", t0), "THE DISTINCTION", 960, 140, "tag", 50)


# 554.0 "There's a big difference between selling part of your business to make it bigger"
def sell_to_grow(c, sh, t0, t1):
    bg(sh, "sky", skyline="generic")
    tw = c.item(sh, p.tower(6, 240, 50), 760, 920, 1, None)
    c.tween(tw, W(c, "bigger", t0) - 0.4, 0.9, "translate(0 0) scale(1)", "translate(0 0) scale(1.45)", "back.out(1.3)")
    o = char(c, sh, 1300, 1000, 1.3, PRESIDENT, face=-1, pose="present", mouth="grin", t0=t0, t1=t1, seed=7)
    label(c, sh, t0 + 0.2, "SELL TO GROW", 960, 130, "tag", 50)
    c.item(sh, f'<path d="M0 60 L0 -60 M-30 -30 L0 -60 L30 -30" fill="none" stroke="{MONEY}" stroke-width="14" stroke-linecap="round" stroke-linejoin="round"/>', 1000, 360, 1, W(c, "bigger", t0), "pop")


# 557.6 "and selling part of it because you've run out of money."
def sell_to_survive(c, sh, t0, t1):
    bg(sh, "sky", sky="#D7DCCF", ground="#B8AC8A")
    c.item(sh, p.tower(6, 240, 50), 760, 920, 1, None)
    o = char(c, sh, 1300, 1000, 1.3, PRESIDENT, face=-1, pose="shrug", mouth="frown", brows="worry", t0=t0, t1=t1, seed=8)
    wallet = f'<rect x="-90" y="-60" width="180" height="120" rx="14" fill="{WOOD}" {p.S}/><path d="M-60 -60 L-60 -100 M60 -60 L60 -100" {p.S} stroke-width="5"/>'
    c.item(sh, wallet, 1560, 520, 1, W(c, "money.", t0) - 0.4, "pop")
    c.item(sh, p.reject_chip(28), 1630, 460, 1, W(c, "money.", t0), "pop")
    label(c, sh, t0 + 0.2, "SELL TO SURVIVE", 960, 130, "red", 50)


# 561.1 "On the day the cheque arrives, those two deals can look remarkably similar."
def twin_cheques(c, sh, t0, t1):
    bg(sh, "desk")
    c.item(sh, X.cheque(header="DEAL A"), 520, 540, 0.6, t0 + 0.05, "up")
    c.item(sh, X.cheque(header="DEAL B"), 1400, 540, 0.6, t0 + 0.15, "up")
    c.item(sh, f'<text x="0" y="40" text-anchor="middle" font-family="Nunito" font-weight="900" font-size="140" fill="{INK}">=</text>', 960, 540, 1, W(c, "similar.", t0) - 0.3, "pop")


# 565.8 "Ten years later, they might look very different indeed."
def ten_years(c, sh, t0, t1):
    bg(sh, "sky", skyline="generic")
    c.handwrite(sh, t0 + 0.05, "+10 years", 760, 160, 100, INK, d=0.5)
    c.item(sh, p.tower(12, 260, 50), 560, 960, 1, t0 + 0.4, "up")
    c.item(sh, p.tower(3, 260, 50), 1360, 960, 1, t0 + 0.6, "up")
    label(c, sh, W(c, "different", t0), "DEAL A", 560, 900, "tag", 36)
    label(c, sh, W(c, "different", t0) + 0.1, "DEAL B", 1360, 900, "red", 36)
