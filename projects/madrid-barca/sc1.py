"""Part 1–2 — the hook (two businesses, €624m vs −€168m, one American investor) and the shared foundations:
the 1990 sports law, socios, presidents, Messi out / Mbappé in, the weaker balance sheet winning the league."""
import math
import random

from common import *  # noqa: F401,F403


def shopfront(c, sh, t, club, x, y=900, s=1.0, how="up", crest_t=None, product=True):
    """A club's head office; with product=True a football sits in the window. Crest appears at crest_t."""
    i = c.item(sh, hq(club if crest_t is not None else "plain"), x, y, s, t, how)
    if product:
        c.item(sh, p.football(34), x - 150 * s, y - 105 * s, s, None if t is None else t + 0.2, "pop")
        c.item(sh, p.football(34), x + 150 * s, y - 105 * s, s, None if t is None else t + 0.25, "pop")
    if crest_t is not None:
        c.item(sh, hq_crest(club, 100), x, y, s, crest_t, "pop")
    return i


# ================================================================ 0.0 "Imagine two businesses that sell essentially the same product."
def two_shops(c, sh, t0, t1):
    bg(sh, "sky")
    shopfront(c, sh, t0 + 0.05, "plain", 560, 900, 1.0)
    shopfront(c, sh, t0 + 0.3, "plain", 1360, 900, 1.0)
    for k, x in enumerate((560, 1360)):
        c.item(sh, f'<rect x="-110" y="-65" width="220" height="130" rx="18" fill="{WHITE}" {p.S} stroke-width="5"/>' + p._t("?", 0, 26, 80, INK2),
               x, 900 - 440 - 85, 1, t0 + 0.5 + k * 0.15, "pop")
    tp = W(c, "same product.", t0) - 0.3
    c.item(sh, p.football(70), 960, 360, 1, tp, "drop")
    label(c, sh, tp + 0.2, "SAME PRODUCT", 960, 220, "pill", 46)


# 4.2 "They operate in the same country and compete in the same market."
def same_country(c, sh, t0, t1):
    pts = es_map(c, sh, None, box=[[-9.6, 35.8], [4.4, 43.9]])
    for k, key in enumerate(("madrid", "barcelona")):
        x, y = pts[key]
        c.item(sh, pin(INK2), x, y, 1, t0 + 0.4 + k * 0.3, "drop")
    tm = W(c, "same market.", t0) - 0.3
    label(c, sh, W(c, "same country", t0), "SAME COUNTRY", 520, 150, "tag", 44)
    label(c, sh, tm, "SAME MARKET", 1420, 930, "pill", 44)


# 8.1 "They have hundreds of millions of fans around the world, and both now bring in more than €1 billion a year."
def fans_world(c, sh, t0, t1):
    bg(sh, "paper")
    globe = (f'<circle r="300" fill="#CFE0DC" {p.S} stroke-width="7"/>'
             f'<path d="M-200 -150 q 60 -60 130 -20 q 40 60 -20 110 q -80 20 -110 -30 Z M40 -200 q 90 -20 150 40 q 30 70 -30 110 q -60 -10 -80 -60 Z '
             f'M-120 60 q 80 -10 120 50 q 10 90 -70 110 q -70 -40 -50 -160 Z M80 80 q 80 -20 120 40 q -20 70 -90 60 Z" fill="#E4D8B8" {p.S} stroke-width="4"/>')
    c.item(sh, globe, 620, 560, 1, t0 + 0.05, "pop")
    r = random.Random(4)
    for k in range(14):
        a = r.random() * 2 * math.pi
        rr = 330 + r.random() * 90
        c.item(sh, f'<circle r="20" fill="{FACE}" {p.S} stroke-width="4"/><rect x="-22" y="18" width="44" height="22" rx="8" fill="{[MAD, BAR_R, BAR_B, MADP][k % 4]}" {p.S} stroke-width="4"/>',
               620 + rr * math.cos(a), 560 + rr * math.sin(a) * 0.85, 1, t0 + 0.3 + k * 0.06, "pop")
    label(c, sh, W(c, "hundreds of millions", t0), "HUNDREDS OF MILLIONS OF FANS", 620, 110, "tag", 40)
    tb = W(c, "more than €1 billion", t0) - 0.2
    for k, x in enumerate((1290, 1650)):
        c.item(sh, f'<rect x="-150" y="-110" width="300" height="220" rx="20" fill="{CREAM}" {p.S}/>'
               f'<rect x="-150" y="-110" width="300" height="60" rx="20" fill="{[INK2, INK2][k]}" {p.S}/>', x, 600, 1, tb - 0.2 + k * 0.1, "pop")
        big_number(c, sh, tb + 0.2 + k * 0.5, "€1bn+", x, 640, 74)
    label(c, sh, W(c, "a year.", t0) - 0.2, "A YEAR · EACH", 1470, 820, "pill", 40)


# 15.8 "Neither has a billionaire owner."
def no_billionaire(c, sh, t0, t1):
    bg(sh, "wall")
    b = char(c, sh, 960, 1010, 1.35, BILLIONAIRE, face=1, pose="present", mouth="grin", t0=t0, t1=t1, seed=1)
    c.item(sh, money_pile(5), 1400, 780, 0.9, t0 + 0.1, "pop")
    ts = W(c, "billionaire owner.", t0) - 0.1
    x = (f'<circle r="300" fill="none" stroke="{BRICK}" stroke-width="26"/>'
         f'<line x1="-212" y1="212" x2="212" y2="-212" stroke="{BRICK}" stroke-width="26"/>')
    c.item(sh, x, 1080, 640, 1, ts, "stamp", sfx="stamp")
    label(c, sh, ts + 0.2, "NO BILLIONAIRE OWNER", 960, 140, "red", 46)


# 17.9 "Yet according to the accounts both published for the year to June 2026, one has €624 million in net assets."
def accounts_two(c, sh, t0, t1):
    bg(sh, "desk")
    sh.surface = "wood"
    c.item(sh, ledger_card("ACCOUNTS", 3, 560, MAD), 540, 560, 1, t0 + 0.05, "up")
    c.item(sh, ledger_card("ACCOUNTS", 3, 560, "#E9D9C9"), 1380, 560, 1, t0 + 0.2, "up")
    cal(c, sh, W(c, "June 2026,", t0) - 0.2, "YEAR TO JUNE", "2026", 960, 190, 0.8, tab=INK2)
    tn = W(c, "€624 million", t0) - 0.1
    c.handwrite(sh, tn, "+€624m", 540, 600, 96, MONEY, anchor="middle", surface="cream")
    label(c, sh, W(c, "net assets.", t0) - 0.2, "NET ASSETS", 540, 860, "pill", 40)


# 27.0 "The other has €168 million more in liabilities than it owns in assets."
def liabilities(c, sh, t0, t1):
    bg(sh, "desk")
    sh.surface = "wood"
    c.item(sh, ledger_card("ACCOUNTS", 3, 560, MAD), 540, 560, 1, None)
    c.handwrite(sh, t0 - 5, "+€624m", 540, 600, 96, MONEY, anchor="middle", surface="cream")
    c.item(sh, ledger_card("ACCOUNTS", 3, 560, "#E9D9C9"), 1380, 560, 1, None)
    tn = W(c, "€168 million", t0) - 0.1
    c.handwrite(sh, tn, "−€168m", 1380, 600, 96, BRICK, anchor="middle", surface="cream")
    label(c, sh, W(c, "liabilities", t0) - 0.1, "MORE OWED THAN OWNED", 1380, 860, "red", 36)


# 34.1 "That's a difference of almost €800 million."
def gap_800(c, sh, t0, t1):
    bg(sh, "paper")
    base = 640
    c.item(sh, f'<rect x="-130" y="-340" width="260" height="340" fill="{MONEY}" {p.S}/>', 700, base, 1, t0 + 0.05, "grow")
    c.item(sh, f'<rect x="-130" y="0" width="260" height="92" fill="{BRICK}" {p.S}/>', 1220, base, 1, t0 + 0.2, "grow")
    sh.add(f'<line x1="420" y1="{base}" x2="1500" y2="{base}" {p.S} stroke-width="6"/>')
    label(c, sh, t0 + 0.1, "+€624m", 700, base - 400, "plain", 52, color=MONEY)
    label(c, sh, t0 + 0.3, "−€168m", 1220, base + 160, "plain", 52, color=BRICK)
    ta = W(c, "almost €800 million.", t0) - 0.4
    arrow = (f'<line x1="0" y1="-340" x2="0" y2="92" stroke="{INK}" stroke-width="8" stroke-dasharray="18 14"/>'
             f'<path d="M-24 -310 L0 -350 L24 -310 Z M-24 62 L0 102 L24 62 Z" fill="{INK}"/>')
    c.item(sh, arrow, 1520, base, 1, ta, "grow")
    big_number(c, sh, ta + 0.3, "≈ €800m", 1720, base - 120, 96)


# 37.8 "And here's where it gets interesting."
def interesting(c, sh, t0, t1):
    bg(sh, "wall")
    h = char(c, sh, 760, 1010, 1.45, HOST, face=1, pose="point", mouth="grin", t0=t0, t1=t1, seed=2)
    c.item(sh, p.bulb(), 1260, 400, 1, t0 + 0.3, "pop")
    c.item(sh, p.sparkle_star(40), 1380, 300, 1, t0 + 0.6, "pop")


# 39.5 "In 2022, both businesses went to the exact same American investment firm for hundreds of millions of euros."
def same_firm(c, sh, t0, t1):
    bg(sh, "sky")
    c.item(sh, door(320, 560, "#22282C", "INVESTMENT FIRM"), 1460, 900, 1, t0 + 0.05, "up")
    c.item(sh, Y.flag_us(150, 100), 1460, 230, 1, W(c, "American", t0), "pop")
    cal(c, sh, t0 + 0.2, "", "2022", 260, 220, 0.75, tab=INK2)
    a = char(c, sh, 420, 1000, 1.0, MAD_EXEC, face=1, pose="hold", t0=t0, t1=t1, seed=3)
    b = char(c, sh, 640, 1000, 1.0, BAR_EXEC, face=1, pose="hold", t0=t0, t1=t1, seed=4)
    tw = W(c, "went to", t0)
    a.walk(tw, tw + 2.2, 1060)
    b.walk(tw + 0.2, tw + 2.4, 1240)
    tm = W(c, "hundreds of millions", t0) - 0.1
    c.item(sh, money_pile(6), 900, 600, 0.9, tm, "drop")
    label(c, sh, tm + 0.3, "€ HUNDREDS OF MILLIONS", 900, 300, "pill", 40)


# 47.5 "But what each of them handed over in return tells you almost everything you need to know about how differently they operate."
def handed_over(c, sh, t0, t1):
    bg(sh, "wall")
    s6 = char(c, sh, 960, 1010, 1.2, SIXTH, face=0, pose="hold", t0=t0, t1=t1, seed=5)
    a = char(c, sh, 420, 1010, 1.15, MAD_EXEC, face=1, pose="present", t0=t0, t1=t1, seed=6)
    b = char(c, sh, 1500, 1010, 1.15, BAR_EXEC, face=-1, pose="present", t0=t0, t1=t1, seed=7)
    th = W(c, "handed over", t0) - 0.1
    env = f'<rect x="-90" y="-60" width="180" height="120" rx="8" fill="{CREAM}" {p.S}/><path d="M-90 -60 L0 10 L90 -60" fill="none" {p.S}/>'
    for k, (x0, col) in enumerate(((560, MADG), (1360, BAR_R))):
        i = c.item(sh, env + f'<circle cx="0" cy="22" r="22" fill="{col}" {p.S} stroke-width="4"/>', x0, 560, 1, th + k * 0.2, "pop")
        c.tween(i, th + 0.5 + k * 0.2, 0.7, "translate(0 0) scale(1)", f"translate({(960 - x0) * 0.7:.0f} -60) scale(0.8)", "power2.inOut")
        c.item(sh, p.question(70), x0, 400, 1, th + 0.2 + k * 0.2, "pop")
    label(c, sh, W(c, "how differently", t0) - 0.2, "TWO VERY DIFFERENT DEALS", 960, 150, "tag", 44)


# 55.1 "These two businesses are Real Madrid and Barcelona."
def reveal_clubs(c, sh, t0, t1):
    bg(sh, "sky")
    shopfront(c, sh, None, "mad", 560, 900, 1.0, crest_t=W(c, "Real Madrid", t0) - 0.1)
    shopfront(c, sh, None, "bar", 1360, 900, 1.0, crest_t=W(c, "Barcelona.", t0) - 0.1)
    label(c, sh, W(c, "Real Madrid", t0), "REAL MADRID", 560, 980, "tag", 40)
    label(c, sh, W(c, "Barcelona.", t0), "FC BARCELONA", 1360, 980, "tag", 40)


# 58.6 "And their greatest rivalry might not be the one we watch on the pitch."
def rivalry_pitch(c, sh, t0, t1):
    bg(sh, "paper")
    c.item(sh, p.pitch_mini(1200, 620), 960, 600, 1, None)
    a = player(c, sh, "realmadrid_c", 760, 860, 1.0, face=1, pose="point", number="10", t0=t0, t1=t1, seed=8)
    b = player(c, sh, "barcelona", 1160, 860, 1.0, face=-1, pose="point", number="10", t0=t0, t1=t1, seed=9)
    c.item(sh, p.vs_badge(90), 960, 520, 1, t0 + 0.2, "pop")
    tn = W(c, "might not be", t0) - 0.1
    label(c, sh, tn, "THE REAL RIVALRY?", 960, 130, "red", 50)


# 63.7 "Now, what makes this comparison so interesting is that these two clubs are built on the same foundations."
def same_foundations(c, sh, t0, t1):
    bg(sh, "sky")
    slab = f'<rect x="-760" y="0" width="1520" height="90" fill="#9AA3A8" {p.S}/>' + "".join(
        f'<line x1="{x}" y1="0" x2="{x + 40}" y2="90" stroke="{INK2}" stroke-width="4" opacity=".5"/>' for x in range(-720, 760, 80))
    c.item(sh, slab, 960, 900, 1, None, bleed=True)
    shopfront(c, sh, t0 + 0.05, "mad", 560, 900, 0.95, crest_t=t0 + 0.05, product=False)
    shopfront(c, sh, t0 + 0.2, "bar", 1360, 900, 0.95, crest_t=t0 + 0.2, product=False)
    label(c, sh, W(c, "same foundations.", t0) - 0.3, "SAME FOUNDATIONS", 960, 960, "pill", 44)


# 70.3 "In 1990, Spain passed a new sports law."
def law_1990(c, sh, t0, t1):
    bg(sh, "desk")
    sh.surface = "wood"
    doc = (f'<rect x="-280" y="-360" width="560" height="720" rx="14" fill="{WHITE}" {p.S}/>'
           f'<rect x="-280" y="-360" width="560" height="110" rx="14" fill="#C8202F" {p.S}/><rect x="-280" y="-290" width="560" height="40" fill="#F2C511"/>'
           + p._t("SPORTS LAW", 0, -150, 52, INK) + p._t("1990", 0, -80, 44, INK2)
           + "".join(f'<line x1="-210" y1="{-10 + k * 52}" x2="{210 - (k % 3) * 50}" y2="{-10 + k * 52}" stroke="{INK2}" stroke-width="5" opacity=".4"/>' for k in range(7)))
    c.item(sh, doc, 1150, 560, 1, t0 + 0.05, "drop")
    cal(c, sh, t0 + 0.1, "", "1990", 460, 380, 1.0, tab="#C8202F")
    c.item(sh, Y.flag_es(220, 146), 460, 760, 1, W(c, "Spain", t0), "pop")


# 73.8 "Most professional clubs were required to become sporting limited companies, with shareholders rather than members."
def become_sad(c, sh, t0, t1):
    bg(sh, "paper")
    mach = (f'<rect x="-230" y="-200" width="460" height="400" rx="30" fill="#9AA3A8" {p.S}/>'
            f'<rect x="-170" y="-140" width="340" height="120" rx="14" fill="{CREAM}" {p.S} stroke-width="5"/>'
            + p._t("LIMITED", 0, -95, 40, INK) + p._t("COMPANY", 0, -50, 40, INK)
            + f'<circle cx="-90" cy="90" r="40" fill="{BRICK}" {p.S}/><circle cx="90" cy="90" r="40" fill="{MUSTARD}" {p.S}/>')
    c.item(sh, mach, 960, 560, 1, t0 + 0.05, "pop")
    tc = W(c, "required to become", t0) - 0.2
    cols = ["#2F7D4A", "#C8202F", "#2F5D9E", "#E3B14B", "#7A3E8E"]
    for k in range(5):
        i = c.item(sh, shield(cols[k], 90), 260, 300 + k * 120, 1, t0 + 0.1 + k * 0.08, "pop")
        c.tween(i, tc + k * 0.35, 0.6, "translate(0 0) scale(1)", f"translate(700 {260 - k * 120}) scale(0.2)", "power2.in")
    ts = W(c, "with shareholders", t0) - 0.1
    cert = (f'<rect x="-120" y="-80" width="240" height="160" rx="10" fill="{CREAM}" {p.S}/>'
            f'<circle cx="0" cy="-10" r="34" fill="none" stroke="{MONEY}" stroke-width="8"/>' + p._t("SHARES", 0, 60, 30, INK))
    for k in range(3):
        c.item(sh, cert, 1500 + (k - 1) * 70, 420 + k * 110, 1, ts + k * 0.15, "right")
    label(c, sh, ts + 0.4, "SHAREHOLDERS, NOT MEMBERS", 1460, 880, "tag", 36)


# 80.9 "Only four clubs with healthy enough finances were allowed to stay as members' associations."
def only_four(c, sh, t0, t1):
    bg(sh, "paper")
    cols = ["#2F7D4A", "#C8202F", "#2F5D9E", "#E3B14B", "#7A3E8E", "#5C9A57", "#B23A3A", "#22385E"]
    for k in range(16):
        x, y = 360 + (k % 8) * 170, 360 + (k // 8) * 220
        c.item(sh, shield(cols[k % 8], 100), x, y, 1, t0 + 0.04 * k, "pop")
    tf = W(c, "Only four clubs", t0) + 0.4
    for k in (2, 5, 9, 14):
        x, y = 360 + (k % 8) * 170, 360 + (k // 8) * 220
        c.item(sh, f'<circle r="76" fill="none" stroke="{MONEY}" stroke-width="12"/>', x, y, 1, tf + 0.1 * (k % 4), "pop")
    label(c, sh, W(c, "members’ associations.", t0) - 0.4, "MEMBERS’ ASSOCIATIONS", 960, 860, "pill", 46)


# 86.7 "Athletic Club, Osasuna, Barcelona and Real Madrid."
def four_map(c, sh, t0, t1):
    pts = es_map(c, sh, None)
    for k, (key, cr, word, fb) in enumerate((("bilbao", "athletic", "Athletic", "ATH"), ("pamplona", "osasuna", "Osasuna,", "OSA"),
                                             ("barcelona", "barcelona", "Barcelona", "FCB"), ("madrid", "realmadrid", "Real Madrid.", "RMA"))):
        x, y = pts[key]
        tk = W(c, word, t0) - 0.1
        c.item(sh, pin(BRICK, 20), x, y, 1, tk, "drop")
        dx = {"bilbao": -230, "pamplona": 230, "barcelona": 130, "madrid": -150}[key]
        dy = {"bilbao": 60, "pamplona": 0, "barcelona": -120, "madrid": -60}[key]
        c.item(sh, f'<rect x="-75" y="-75" width="150" height="150" rx="20" fill="{WHITE}" {p.S} stroke-width="5"/>' + crest(cr, 110, fb),
               x + dx, y + dy, 1, tk + 0.1, "pop")


# 91.3 "So both giants still belong to their members, the socios."
def socios(c, sh, t0, t1):
    bg(sh, "sky")
    looks = [SOCIO_M, SOCIO_B, SOCIO_M2, SOCIO_B2, SOCIO_M, SOCIO_B]
    for k in range(6):
        f = char(c, sh, 330 + k * 250, 1010, 0.95, looks[k], face=[1, -1][k % 2], pose="holdup", mouth="grin", t0=t0, t1=t1, seed=10 + k)
        f.enter(t0 + 0.05 + k * 0.08, "up", 0.45, dist=500)
        card = (f'<rect x="-60" y="-40" width="120" height="80" rx="10" fill="{[MAD, BAR_R][k % 2]}" {p.S} stroke-width="4"/>'
                f'<rect x="-40" y="-20" width="50" height="10" fill="{INK}"/>')
        c.item(sh, card, 330 + k * 250 + 70 * [1, -1][k % 2], 600, 0.9, t0 + 0.4 + k * 0.08, "pop")
    label(c, sh, W(c, "the socios.", t0) - 0.1, "SOCIOS (MEMBERS)", 960, 170, "pill", 52)


# 95.7 "Members elect the president, and the president runs the club."
def elect_president(c, sh, t0, t1):
    bg(sh, "wall")
    box = (f'<rect x="-150" y="-120" width="300" height="240" rx="14" fill="{WHITE}" {p.S}/>'
           f'<rect x="-80" y="-130" width="160" height="18" rx="6" fill="{INK}"/>' + p._t("VOTE", 0, 30, 54, INK))
    c.item(sh, box, 600, 720, 1, t0 + 0.05, "pop")
    for k in range(3):
        i = c.item(sh, f'<rect x="-40" y="-56" width="80" height="112" rx="6" fill="{CREAM}" {p.S} stroke-width="4"/><path d="M-18 0 L-4 14 L20 -18" fill="none" stroke="{MONEY}" stroke-width="8"/>',
                   420 + k * 180, 330, 0.8, t0 + 0.2 + k * 0.15, "pop")
        c.tween(i, t0 + 0.6 + k * 0.25, 0.5, "translate(0 0) scale(0.8)", f"translate({180 - k * 180} 260) scale(0.3)", "power2.in")
    tp = W(c, "and the president", t0) - 0.1
    pr = char(c, sh, 1360, 1010, 1.3, MAD_EXEC, face=-1, pose="present", mouth="grin", t0=t0, t1=t1, seed=20)
    pr.enter(W(c, "elect the president,", t0) - 0.3, "right", 0.5, dist=800)
    c.item(sh, Y.trophy("small"), 1620, 860, 0.7, tp + 0.2, "pop")
    label(c, sh, tp, "THE PRESIDENT RUNS THE CLUB", 1300, 190, "tag", 38)


# 99.7 "That arrangement has one big practical consequence."
def consequence(c, sh, t0, t1):
    bg(sh, "wall")
    h = char(c, sh, 620, 1010, 1.4, HOST, face=1, pose="holdup", t0=t0, t1=t1, seed=21)
    c.item(sh, f'<circle r="140" fill="{BRICK}" {p.S} stroke-width="8"/>' + p._t("1", 0, 70, 200, WHITE), 1260, 480, 1, W(c, "one big", t0), "pop")
    label(c, sh, W(c, "consequence.", t0) - 0.3, "ONE BIG CONSEQUENCE", 1260, 760, "pill", 44)


# 103.1 "There's no billionaire owner who can simply inject fresh capital when things go wrong."
def no_injection(c, sh, t0, t1):
    bg(sh, "sky")
    shopfront(c, sh, None, "mad", 1100, 900, 0.85, crest_t=t0, product=False)
    shopfront(c, sh, None, "bar", 1640, 900, 0.85, crest_t=t0, product=False)
    b = char(c, sh, 360, 1010, 1.2, BILLIONAIRE, face=1, pose="hold", t0=t0, t1=t1, seed=22)
    c.item(sh, money_pile(4), 560, 760, 0.8, t0 + 0.2, "pop")
    ti = W(c, "inject fresh capital", t0)
    x = f'<circle r="190" fill="none" stroke="{BRICK}" stroke-width="22"/><line x1="-134" y1="134" x2="134" y2="-134" stroke="{BRICK}" stroke-width="22"/>'
    c.item(sh, x, 470, 700, 1, ti, "stamp", sfx="stamp")
    tw = W(c, "things go wrong.", t0) - 0.3
    cloud = (f'<path d="M-180 40 q -40 -90 60 -110 q 30 -80 130 -50 q 90 -50 140 40 q 80 10 50 120 Z" fill="#9AA3A8" {p.S}/>'
             f'<path d="M-20 60 L-60 160 L0 140 L-30 240" fill="none" stroke="{MUSTARD}" stroke-width="12"/>')
    c.item(sh, cloud, 1370, 260, 1, tw, "drop")


# 108.7 "Whatever either club spends, it has to finance through its own income, borrowing, restructuring or selling assets."
def four_ways(c, sh, t0, t1):
    bg(sh, "paper")
    items = (("own income,", "OWN INCOME", MONEY), ("borrowing,", "BORROWING", SKY), ("restructuring", "RESTRUCTURING", MUSTARD), ("selling assets.", "SELLING ASSETS", BRICK))
    for k, (w, txt, col) in enumerate(items):
        tk = W(c, w, t0) - 0.1
        x = 300 + k * 440
        icon = [p.cash_stack(4, 160), p.money_bag("€"), Y.puzzle_piece(MUSTARD, ""), price_tag("SOLD", 200, BRICK, WHITE)][k]
        c.item(sh, f'<rect x="-190" y="-190" width="380" height="380" rx="30" fill="{CREAM}" {p.S}/>', x, 540, 1, tk, "pop")
        c.item(sh, icon, x, 510, 1, tk + 0.1, "pop")
        label(c, sh, tk + 0.15, txt, x, 680, "plain", 36)
    label(c, sh, t0 + 0.1, "HOW EVERY EURO GETS PAID FOR", 960, 160, "tag", 42)


# 116.9 "That makes every financial decision matter."
def every_decision(c, sh, t0, t1):
    bg(sh, "wall")
    e = char(c, sh, 560, 1010, 1.3, MAD_EXEC, face=1, pose="think", t0=t0, t1=t1, seed=23)
    c.item(sh, Y.scale(p.cash_stack(3, 120), f'<g transform="translate(0 -40)">{p.football(50)}</g>', -6), 1320, 860, 0.9, t0 + 0.1, "pop")
    label(c, sh, W(c, "decision matter.", t0) - 0.3, "EVERY DECISION MATTERS", 960, 140, "pill", 46)


# 120.0 "And for most of this story, those decisions were made under two very different leadership structures."
def two_structures(c, sh, t0, t1):
    bg(sh, "wall")
    for k, (x, club) in enumerate(((560, "mad"), (1360, "bar"))):
        chair = (f'<rect x="-120" y="-360" width="240" height="300" rx="30" fill="{[MADP, BAR_R][k]}" {p.S}/>'
                 f'<rect x="-150" y="-80" width="300" height="70" rx="20" fill="{[MADP, BAR_R][k]}" {p.S}/>'
                 f'<rect x="-20" y="-10" width="40" height="160" fill="{INK}"/><rect x="-120" y="140" width="240" height="20" rx="8" fill="{INK}"/>')
        c.item(sh, chair, x, 800, 1, t0 + 0.1 + k * 0.25, "up")
        c.item(sh, mad_crest(90) if club == "mad" else bar_crest(90), x, 300, 1, t0 + 0.3 + k * 0.25, "pop")
    label(c, sh, W(c, "two very different", t0) - 0.2, "TWO VERY DIFFERENT LEADERSHIPS", 960, 140, "tag", 40)


# 126.4 "Florentino Pérez was first elected Madrid president in 2000, and he returned in 2009."
def perez_intro(c, sh, t0, t1):
    bg(sh, "paper")
    if not ph(c, sh, t0 + 0.05, "perez", "Florentino Pérez", 560, 470, 560, rot=-3, pick=0, frac=0.32):
        char(c, sh, 560, 1000, 1.3, PEREZ, face=1, t0=t0, t1=t1, seed=24)
    X_ = timeline(c, sh, None, (1998, 2026), 1010, 1840, 900,
                  marks=((2000, "ELECTED", MADP, W(c, "in 2000,", t0) - 0.1), (2009, "RETURNED", MADP, W(c, "in 2009.", t0) - 0.1)))
    c.item(sh, mad_crest(110), 1420, 260, 1, t0 + 0.3, "pop")


# 133.3 "He has remained in charge ever since, giving Madrid unusual continuity for projects that take a decade to pay off."
def perez_continuity(c, sh, t0, t1):
    bg(sh, "paper")
    X_ = timeline(c, sh, None, (1998, 2026), 260, 1660, 800, marks=((2000, "ELECTED", MADP, None), (2009, "RETURNED", MADP, None)))
    i = c.item(sh, f'<rect x="0" y="-18" width="{X_(2026) - X_(2009):.0f}" height="36" rx="16" fill="{MADG}" {p.S} stroke-width="4"/>',
               X_(2009), 800, 1, None)
    c.tween(i, t0 + 0.1, 1.2, "translate(0 0) scale(0.001 1)", "translate(0 0) scale(1 1)", "power1.inOut")
    label(c, sh, W(c, "ever since,", t0) - 0.2, "IN CHARGE EVER SINCE", 1300, 640, "pill", 40)
    tp = W(c, "projects that take", t0) - 0.1
    c.item(sh, X.crane(420), 360, 560, 0.8, tp, "up")
    c.item(sh, Y.stopwatch(100), 900, 360, 1, tp + 0.3, "pop")
    label(c, sh, W(c, "a decade", t0), "A DECADE TO PAY OFF", 900, 180, "tag", 40)


# 141.1 "Barcelona had a very different decade."
def barca_decade(c, sh, t0, t1):
    bg(sh, "paper")
    X_ = timeline(c, sh, None, (2012, 2024), 260, 1660, 800)
    c.item(sh, bar_crest(140), 960, 380, 1, t0 + 0.05, "pop")
    for k, yr in enumerate((2014, 2017, 2020, 2021)):
        c.item(sh, f'<path d="M-30 -60 L30 -60 L0 0 Z" fill="{BRICK}" {p.S} stroke-width="4"/>', X_(yr), 760, 1, t0 + 0.3 + k * 0.15, "drop")
    label(c, sh, W(c, "very different decade.", t0) - 0.3, "A VERY DIFFERENT DECADE", 960, 160, "red", 44)


# 144.0 "Josep Maria Bartomeu ran the club from 2014 until he resigned in 2020."
def bartomeu(c, sh, t0, t1):
    bg(sh, "paper")
    if not ph(c, sh, t0 + 0.05, "bartomeu", "Josep Maria Bartomeu", 560, 450, 540, rot=-2, pick=0):
        char(c, sh, 560, 1000, 1.3, BARTOMEU, face=1, t0=t0, t1=t1, seed=25)
    X_ = timeline(c, sh, None, (2012, 2024), 1010, 1840, 900, marks=((2014, "PRESIDENT", BAR_B, W(c, "from 2014", t0) - 0.1),
                                                                     (2020, "RESIGNED", BRICK, W(c, "resigned", t0) - 0.1)))
    c.item(sh, bar_crest(110), 1420, 260, 1, t0 + 0.3, "pop")


# 150.2 "Joan Laporta came back as president in 2021 and inherited the bill."
def laporta_bill(c, sh, t0, t1):
    bg(sh, "paper")
    if not ph(c, sh, t0 + 0.05, "laporta", "Joan Laporta", 560, 450, 540, rot=2, pick=1, frac=0.2):
        char(c, sh, 560, 1000, 1.3, LAPORTA, face=1, t0=t0, t1=t1, seed=26)
    cal(c, sh, W(c, "in 2021", t0) - 0.2, "BACK AS PRESIDENT", "2021", 1180, 300, 0.85, tab=BAR_B)
    tb = W(c, "inherited the bill.", t0) - 0.4
    bill = (f'<rect x="-200" y="-260" width="400" height="520" fill="{WHITE}" {p.S}/>' + p._t("THE BILL", 0, -190, 48, BRICK)
            + "".join(f'<line x1="-150" y1="{-110 + k * 60}" x2="150" y2="{-110 + k * 60}" stroke="{INK2}" stroke-width="5" opacity=".4"/>' for k in range(5))
            + f'<path d="M-200 260 l 40 -24 l 40 24 l 40 -24 l 40 24 l 40 -24 l 40 24 l 40 -24 l 40 24 l 40 -24 l 40 24" fill="none" {p.S}/>')
    c.item(sh, bill, 1560, 640, 0.9, tb, "drop", rot=6, sfx="thud")


# 155.7 "Both clubs face the same pressure."
def same_pressure(c, sh, t0, t1):
    bg(sh, "paper")
    gauge = (f'<path d="M-260 0 A260 260 0 0 1 260 0 Z" fill="{CREAM}" {p.S}/>'
             f'<path d="M-260 0 A260 260 0 0 1 -130 -225" fill="none" stroke="{MONEY}" stroke-width="40"/>'
             f'<path d="M-130 -225 A260 260 0 0 1 130 -225" fill="none" stroke="{MUSTARD}" stroke-width="40"/>'
             f'<path d="M130 -225 A260 260 0 0 1 260 0" fill="none" stroke="{BRICK}" stroke-width="40"/>')
    for k, x in enumerate((560, 1360)):
        c.item(sh, gauge, x, 700, 1, t0 + 0.05 + k * 0.15, "pop")
        n = c.item(sh, f'<rect x="-10" y="-220" width="20" height="220" rx="10" fill="{INK}"/><circle r="28" fill="{INK}"/>', x, 700, 1, None)
        c.tween(n, t0 + 0.4 + k * 0.15, 0.8, "translate(0 0) rotate(-70)", "translate(0 0) rotate(58)", "back.out(1.5)")
        c.item(sh, mad_crest(90) if k == 0 else bar_crest(90), x, 820, 1, t0 + 0.2 + k * 0.15, "pop")
    label(c, sh, W(c, "same pressure.", t0) - 0.3, "THE SAME PRESSURE", 960, 170, "red", 50)


# 158.0 "Their members expect trophies, and they can vote out leaders who don't deliver."
def vote_out(c, sh, t0, t1):
    bg(sh, "wall")
    for k in range(3):
        f = char(c, sh, 300 + k * 210, 1010, 0.95, [SOCIO_M, SOCIO_B, SOCIO_M2][k], face=1, pose="point" if k == 1 else "cross",
                 mouth="frown", t0=t0, t1=t1, seed=30 + k)
    c.item(sh, Y.trophy("big"), 760, 380, 0.8, W(c, "expect trophies,", t0) - 0.3, "pop")
    ex = char(c, sh, 1480, 1010, 1.2, BAR_EXEC, face=-1, pose="shrug", mouth="o", t0=t0, t1=t1, seed=33)
    tv = W(c, "vote out", t0) - 0.1
    c.item(sh, f'<rect x="-150" y="-60" width="300" height="120" rx="14" fill="{CREAM}"/><rect x="-140" y="-50" width="280" height="100" rx="12" fill="none" stroke="{BRICK}" stroke-width="10"/>'
           + p._t("VOTED OUT", 0, 16, 44, BRICK), 1480, 290, 1, tv + 0.2, "stamp", rot=-8, sfx="stamp")
    ex.move(tv + 1.0, 0.7, x=2300)


# 163.0 "Both compete with clubs owned by billionaires and states."
def rivals_owned(c, sh, t0, t1):
    bg(sh, "sky")
    shopfront(c, sh, None, "mad", 360, 900, 0.7, crest_t=t0, product=False)
    shopfront(c, sh, None, "bar", 800, 900, 0.7, crest_t=t0, product=False)
    tb = W(c, "billionaires", t0) - 0.2
    c.item(sh, f'<rect x="-200" y="-520" width="400" height="520" fill="#22282C" {p.S}/>'
           + "".join(f'<rect x="{-160 + (k % 3) * 110}" y="{-480 + (k // 3) * 110}" width="80" height="70" fill="{MUSTARD}" opacity=".8"/>' for k in range(12)),
           1300, 900, 1, tb, "up")
    char(c, sh, 1300, 1000, 0.9, BILLIONAIRE, face=-1, pose="cross", mouth="grin", t0=t0, t1=t1, seed=34)
    ts = W(c, "and states.", t0) - 0.2
    flagpole = f'<line x1="0" y1="0" x2="0" y2="-420" {p.S} stroke-width="10"/><rect x="0" y="-420" width="200" height="130" fill="#2F7D4A" {p.S}/><circle cx="70" cy="-355" r="30" fill="{WHITE}"/>'
    c.item(sh, flagpole, 1660, 900, 1, ts, "up")
    label(c, sh, ts + 0.2, "BILLIONAIRES & STATES", 1460, 160, "tag", 40)


# 166.8 "And both have to obey LaLiga's spending rules."
def laliga_rules(c, sh, t0, t1):
    bg(sh, "desk")
    sh.surface = "wood"
    book = (f'<rect x="-300" y="-380" width="600" height="760" rx="16" fill="#E0533D" {p.S}/><rect x="-260" y="-340" width="520" height="680" rx="10" fill="{WHITE}" {p.S} stroke-width="5"/>'
            + p._t("SPENDING", 0, -140, 56, INK) + p._t("RULES", 0, -70, 56, INK))
    c.item(sh, book, 960, 560, 0.9, t0 + 0.05, "drop")
    c.item(sh, badge("laliga", 110, "LALIGA"), 960, 700, 1, W(c, "LaLiga’s", t0) - 0.1, "pop")
    c.item(sh, mad_crest(110), 400, 500, 1, t0 + 0.2, "pop")
    c.item(sh, bar_crest(110), 1520, 500, 1, t0 + 0.3, "pop")


# 170.6 "Yet the same structure has produced very different results."
def different_results(c, sh, t0, t1):
    bg(sh, "paper")
    for k, x in enumerate((560, 1360)):
        c.item(sh, p.blueprint(420, 300), x, 420, 1, t0 + 0.05 + k * 0.15, "pop")
        c.item(sh, mad_crest(80) if k == 0 else bar_crest(80), x, 220, 1, t0 + 0.2 + k * 0.15, "pop")
    tr = W(c, "very different results.", t0) - 0.3
    c.item(sh, f'<path d="M-60 0 L0 -80 L60 0 Z" fill="{MONEY}" {p.S}/><rect x="-24" y="0" width="48" height="90" fill="{MONEY}" {p.S}/>', 560, 760, 1.2, tr, "pop")
    c.item(sh, f'<path d="M-60 0 L0 80 L60 0 Z" fill="{BRICK}" {p.S}/><rect x="-24" y="-90" width="48" height="90" fill="{BRICK}" {p.S}/>', 1360, 760, 1.2, tr + 0.2, "pop")
    label(c, sh, t0 + 0.2, "SAME STRUCTURE", 960, 110, "tag", 44)


# 174.7 "One club couldn't keep Lionel Messi in 2021, while the other made room for Kylian Mbappé three years later."
def messi_mbappe(c, sh, t0, t1):
    bg(sh, "paper")
    tm = W(c, "Lionel Messi", t0) - 0.3
    if not ph(c, sh, tm, "messi", "Lionel Messi", 540, 470, 520, rot=-3, head=(709, 80)):
        stand_in(c, sh, "barcelona", "Lionel Messi", 540, 760, 1.0, face=1, number="10", t0=t0, t1=t1, seed=35, t=tm)
    c.item(sh, bar_crest(80), 540, 860, 1, tm + 0.2, "pop")
    label(c, sh, W(c, "couldn’t keep", t0), "COULDN’T KEEP · 2021", 540, 960, "red", 34)
    tk = W(c, "Kylian Mbappé", t0) - 0.3
    if not ph(c, sh, tk, "mbappe", "Kylian Mbappé", 1380, 470, 520, rot=3):
        stand_in(c, sh, "realmadrid_c", "Kylian Mbappé", 1380, 760, 1.0, face=-1, number="9", t0=t0, t1=t1, seed=36, t=tk)
    c.item(sh, mad_crest(80), 1380, 860, 1, tk + 0.2, "pop")
    label(c, sh, W(c, "made room", t0), "MADE ROOM · 2024", 1380, 960, "tag", 34)


# 182.4 "But here's the twist."
def twist(c, sh, t0, t1):
    bg(sh, "wall")
    h = char(c, sh, 620, 1010, 1.4, HOST, face=1, pose="holdup", mouth="o", t0=t0, t1=t1, seed=37)
    arrow = f'<path d="M-160 80 C -160 -120 160 -120 160 20" fill="none" stroke="{BRICK}" stroke-width="26" stroke-linecap="round"/><path d="M120 0 L165 60 L205 0 Z" fill="{BRICK}"/>'
    c.item(sh, arrow, 1260, 520, 1, t0 + 0.2, "pop")
    label(c, sh, t0 + 0.3, "THE TWIST", 1260, 760, "red", 56)


# 184.0 "It was the club with the weaker balance sheet that won the Spanish title in 2025, and again in 2026."
def weaker_wins(c, sh, t0, t1):
    bg(sh, "paper")
    c.item(sh, ledger_card("BALANCE SHEET", 2, 480, "#E9D9C9"), 460, 560, 1, t0 + 0.05, "pop")
    c.handwrite(sh, t0 + 0.4, "weaker", 460, 600, 80, BRICK, anchor="middle", surface="cream")
    c.item(sh, bar_crest(100), 460, 290, 1, t0 + 0.2, "pop")
    for k, (w, yr) in enumerate((("in 2025,", "2025"), ("in 2026.", "2026"))):
        tk = W(c, w, t0) - 0.2
        x = 1180 + k * 420
        c.item(sh, Y.trophy("big"), x, 560, 0.75, tk, "drop")
        label(c, sh, tk + 0.3, f"CHAMPIONS {yr}", x, 830, "pill", 36)
    label(c, sh, W(c, "won the Spanish title", t0), "SPANISH TITLE", 1390, 180, "tag", 44)


# 192.3 "So if ownership doesn't explain the difference, we have to look somewhere else."
def look_elsewhere(c, sh, t0, t1):
    bg(sh, "paper")
    c.item(sh, Y.signboard("OWNERSHIP", 380, WHITE, INK, 54), 640, 420, 1, t0 + 0.05, "pop")
    c.strike(sh, W(c, "doesn’t explain", t0) + 0.2, 640, 420, 380)
    tl_ = W(c, "somewhere else.", t0) - 0.4
    i = c.item(sh, p.magnifier(160), 1300, 600, 1, tl_, "pop")
    c.tween(i, tl_ + 0.4, 1.2, "translate(0 0) scale(1)", "translate(120 -80) scale(1)", "sine.inOut", repeat=1, yoyo=True)


# 197.0 "And one of the clearest places to start is the moment both clubs were hit by the same financial disaster."
def disaster(c, sh, t0, t1):
    bg(sh, "sky")
    shopfront(c, sh, None, "mad", 560, 900, 0.95, crest_t=t0, product=False)
    shopfront(c, sh, None, "bar", 1360, 900, 0.95, crest_t=t0, product=False)
    tw = W(c, "same financial disaster.", t0) - 0.5
    cloud = (f'<path d="M-520 80 q -60 -140 100 -170 q 60 -130 220 -80 q 150 -90 260 40 q 140 -40 200 80 q 120 20 60 170 Z" fill="#6E7A80" {p.S}/>'
             f'<path d="M-260 100 L-320 230 L-240 210 L-290 340" fill="none" stroke="{MUSTARD}" stroke-width="16"/>'
             f'<path d="M260 100 L200 230 L280 210 L230 340" fill="none" stroke="{MUSTARD}" stroke-width="16"/>')
    c.item(sh, cloud, 960, 240, 1, tw, "drop", sfx="thud")
    label(c, sh, tw + 0.4, "SAME DISASTER", 960, 1010, "red", 40)
