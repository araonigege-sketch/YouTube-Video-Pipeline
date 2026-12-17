"""Part 1–2 — the hook (four wishes, Bayern's eleven titles, 21 million tickets) and how 50+1 works."""
import math
import random

from common import (AUDITOR, BANKER, BVB_FAN, BVB_FAN2, CHILD, CLUB_PRES, DFL_EXEC, DFL_EXEC2, FACE, HOST, INVESTOR, MEMBER, MEMBER2,
                    MEMBER3, NAVY, PE_INVESTOR, C, Char, K, L, PH, W, X, Y, badge, bg, cal, char, cheque_eur, crest, de_map, door,
                    label, logo, money_pile, p, pie_slices, player, price_tag, shield, terrace, ticket, tv_screen,
                    INK, INK2, CREAM, MUSTARD, MONEY, BRICK, SKY, WOOD, WHITE)

BAY = "#C8202F"
BVB = "#F2C511"


def clubhouse(w=620, h=460, sign="e.V.", col=WHITE, roof=BRICK):
    return (f'<rect x="{-w / 2}" y="{-h}" width="{w}" height="{h}" fill="{col}" {p.S}/>'
            f'<path d="M{-w / 2 - 40} {-h} L0 {-h - 200} L{w / 2 + 40} {-h} Z" fill="{roof}" {p.S}/>'
            f'<rect x="-70" y="-200" width="140" height="200" fill="{WOOD}" {p.S} stroke-width="5"/>'
            + "".join(f'<rect x="{x - 60}" y="{-h + 70}" width="120" height="100" rx="8" fill="{SKY}" {p.S} stroke-width="5"/>' for x in (-w / 3, w / 3))
            + f'<rect x="-150" y="{-h - 110}" width="300" height="70" rx="10" fill="{CREAM}" {p.S} stroke-width="5"/>' + p._t(sign, 0, -h - 62, 40, INK))


def office(w=520, h=560, sign="GmbH", col="#9AA3A8"):
    return (f'<rect x="{-w / 2}" y="{-h}" width="{w}" height="{h}" fill="{col}" {p.S}/>'
            + "".join(f'<rect x="{-w / 2 + 50 + (k % 3) * 150}" y="{-h + 60 + (k // 3) * 130}" width="110" height="90" rx="6" fill="{SKY}" {p.S} stroke-width="4"/>' for k in range(9))
            + f'<rect x="{-max(140, len(sign) * 14 + 30)}" y="{-h - 60}" width="{2 * max(140, len(sign) * 14 + 30)}" height="70" rx="10" fill="{WHITE}" {p.S} stroke-width="5"/>' + p._t(sign, 0, -h - 12, 38, INK))


def wheel(r=90, col=INK):
    return (f'<circle r="{r}" fill="none" stroke="{col}" stroke-width="18"/><circle r="{r * 0.22:.0f}" fill="{col}"/>'
            + "".join(f'<line x1="0" y1="0" x2="{r * math.cos(a):.0f}" y2="{r * math.sin(a):.0f}" stroke="{col}" stroke-width="12"/>' for a in (math.pi / 2, math.pi * 7 / 6, -math.pi / 6)))


def ballot_box():
    return (f'<rect x="-120" y="-160" width="240" height="160" rx="10" fill="{CREAM}" {p.S}/>'
            f'<rect x="-60" y="-170" width="120" height="20" rx="6" fill="{INK}"/>' + p._t("VOTE", 0, -60, 40, INK))


# ================================================================ 0.0 "Imagine designing a football league from scratch."
def design_desk(c, sh, t0, t1):
    bg(sh, "wall")
    c.item(sh, p.blueprint(820, 480), 1160, 480, 1, t0 + 0.05, "pop")
    host = char(c, sh, 520, 1010, 1.35, HOST, face=1, t0=t0, t1=t1, seed=1)
    host.pose(W(c, "designing", t0), "point").mouth(W(c, "designing", t0), "grin")
    c.handwrite(sh, W(c, "football league", t0), "MY LEAGUE", 880, 380, 84, CREAM, d=0.6, box=(760, 250, 1560, 700), surface="#2E5E8A")
    c.item(sh, p.pin(BRICK, 0.6), 1160, 560, 1, W(c, "scratch.", t0) - 0.2, "pop")


# 3.3 "You want to keep tickets affordable, prevent billionaires ... produce world-class footballers and build a business worth billions"
def wishlist(c, sh, t0, t1):
    bg(sh, "paper")
    wishes = [("tickets affordable", "AFFORDABLE TICKETS", ticket("", "€", 200, 110, MUSTARD, stub=False)),
              ("prevent billionaires", "NO BILLIONAIRE TAKEOVERS", f'<circle r="54" fill="none" stroke="{BRICK}" stroke-width="10"/>'
               f'<line x1="-38" y1="38" x2="38" y2="-38" stroke="{BRICK}" stroke-width="10"/>' + p._t("$", 0, 16, 50, INK)),
              ("world-class footballers", "WORLD-CLASS PLAYERS", p.sparkle_star(46)),
              ("billions of euros.", "A BUSINESS WORTH BILLIONS", money_pile(3))]
    for k, (w, txt, icon) in enumerate(wishes):
        tw = W(c, w, t0) - 0.2
        y = 250 + k * 190
        c.item(sh, f'<rect x="-34" y="-34" width="68" height="68" rx="10" fill="{WHITE}" {p.S}/>', 360, y, 1, tw, "pop")
        c.item(sh, icon, 560, y, 0.8 if k < 3 else 0.5, tw + 0.05, "pop")
        label(c, sh, tw + 0.1, txt, 1100, y, "plain", 52)


# 13.9 "Germany has managed to do all four."
def all_four(c, sh, t0, t1):
    bg(sh, "paper")
    for k in range(4):
        y = 250 + k * 190
        c.item(sh, f'<rect x="-34" y="-34" width="68" height="68" rx="10" fill="{WHITE}" {p.S}/>', 360, y, 1, None)
        c.item(sh, p.tick(70), 368, y - 8, 1, t0 + 0.3 + k * 0.15, "stamp", sfx="ding" if k == 0 else None)
    for k, txt in enumerate(("AFFORDABLE TICKETS", "NO BILLIONAIRE TAKEOVERS", "WORLD-CLASS PLAYERS", "A BUSINESS WORTH BILLIONS")):
        label(c, sh, t0, txt, 1000, 250 + k * 190, "plain", 52)
    c.item(sh, Y.flag_de(220, 146), 1620, 200, 1, t0 + 0.05, "pop")


# 16.6 "But it has also created a league where one club won the championship 11 years in a row."
def eleven_titles(c, sh, t0, t1):
    bg(sh, "wall")
    c.item(sh, f'<rect x="-880" y="0" width="1760" height="40" fill="{WOOD}" {p.S}/>', 960, 720, 1, None)
    t11 = W(c, "championship", t0) - 0.3
    for k in range(11):
        c.item(sh, Y.trophy("slim"), 200 + k * 152, 720, 0.55, t11 + k * 0.08, "drop" if k == 0 else "pop")
    c.item(sh, badge("bayern", 140, "FCB"), 960, 230, 1, W(c, "one club", t0) - 0.2, "pop")
    c.handwrite(sh, W(c, "11 years", t0), "11 in a row", 700, 930, 100, INK, d=0.6)


# 23.0 "And somehow, the fans kept coming."
def fans_coming(c, sh, t0, t1):
    bg(sh, "sky", skyline="generic")
    c.item(sh, p.stadium(900), 1300, 860, 1, None)
    for k in range(7):
        look = [MEMBER, BVB_FAN, MEMBER2, BVB_FAN2, MEMBER3, MEMBER, BVB_FAN][k]
        f = char(c, sh, -150 - k * 180, 1010, 0.85, look, face=1, t0=t0, t1=t1, seed=2 + k)
        f.walk(t0 + 0.05 + k * 0.1, t1 + 0.3, 980 - k * 110, step=0.22)
    label(c, sh, W(c, "kept coming.", t0) - 0.2, "THE FANS KEPT COMING", 700, 200, "pill", 50)


# 25.6 "In fact, during the twenty twenty-five to twenty-six season, more than 21 million tickets were distributed..."
def tickets_21m(c, sh, t0, t1):
    bg(sh, "paper")
    c.item(sh, badge("bundesliga", 100, "BUNDESLIGA"), 520, 200, 1, t0 + 0.05, "pop")
    c.item(sh, Y.flag_de(160, 106), 1600, 400, 1, W(c, "season,", t0) - 0.3, "pop")
    c.item(sh, badge("bundesliga2", 100, "2. BUNDESLIGA"), 820, 200, 1, W(c, "top two", t0) - 0.2, "pop")
    tt = W(c, "21 million", t0) - 0.6
    r = random.Random(4)
    for k in range(18):
        c.item(sh, ticket("", "", 180, 90, [MUSTARD, CREAM, SKY][k % 3], stub=True), 360 + (k % 6) * 230 + r.uniform(-20, 20),
               460 + (k // 6) * 130, 1, tt + k * 0.04, "drop", rot=r.uniform(-12, 12))
    c.handwrite(sh, tt + 0.6, "21 million+ tickets", 300, 960, 96, INK, d=0.9)
    label(c, sh, W(c, "national record.", t0) - 0.3, "NATIONAL RECORD", 1560, 760, "red", 46)
    label(c, sh, t0 + 1.6, "2025–26", 1600, 200, "tag", 44)


# 37.0 "So what exactly has Germany figured out that the rest of football hasn't?"
def figured_out(c, sh, t0, t1):
    pts = de_map(c, sh, None, dx=300)
    host = char(c, sh, 380, 1010, 1.3, HOST, face=1, t0=t0, t1=t1, seed=10)
    host.pose(t0 + 0.2, "think")
    c.item(sh, p.question(200), 1260, 560, 1, W(c, "figured out", t0), "pop")


# 41.6 "To understand that, we need to look beyond the football pitch."
def beyond_pitch(c, sh, t0, t1):
    sh.add(X.pitch_scene(stands=True))
    sh.surface = "busy"
    c.item(sh, p.magnifier(140), 960, 640, 1, t0 + 0.1, "pop")
    label(c, sh, W(c, "beyond", t0), "BEYOND THE PITCH", 960, 180, "pill", 52)


# 45.4 "Because the Bundesliga operates on a fundamentally different idea of what a football club is supposed to be."
def club_idea(c, sh, t0, t1):
    bg(sh, "sky", skyline="generic")
    c.item(sh, clubhouse(620, 440, "CLUB"), 960, 960, 1, t0 + 0.05, "up")
    c.item(sh, badge("bundesliga", 90, "BUNDESLIGA"), 360, 200, 1, W(c, "Bundesliga", t0) - 0.1, "pop")
    td = W(c, "different idea", t0)
    c.item(sh, p.bulb(), 1300, 300, 0.6, td, "pop", sfx="ding")
    label(c, sh, W(c, "supposed to be.", t0) - 0.3, "WHAT IS A CLUB?", 1400, 520, "card", 46)


# ================================================================ 53.1 "For most of its history, German football was built around clubs known as eingetragene Vereine,"
def vereine(c, sh, t0, t1):
    bg(sh, "sky", skyline="generic")
    c.item(sh, clubhouse(620, 440, "e.V."), 700, 960, 1, t0 + 0.05, "up")
    for k in range(4):
        m = char(c, sh, 1180 + k * 170, 1010, 0.85, [MEMBER, MEMBER2, MEMBER3, BVB_FAN][k], face=-1, t0=t0, t1=t1, seed=11 + k)
        m.enter(t0 + 0.6 + k * 0.5, "right", 0.5, dist=700)
    label(c, sh, W(c, "German football", t0), "GERMAN FOOTBALL", 330, 160, "tag", 40)
    c.handwrite(sh, W(c, "eingetragene", t0) - 0.1, "eingetragene Vereine", 980, 200, 84, INK, d=1.0)


# 58.9 "or registered associations."
def registered(c, sh, t0, t1):
    bg(sh, "desk")
    sh.surface = "wood"
    book = (f'<rect x="-420" y="-300" width="840" height="600" rx="14" fill="#7A4A2E" {p.S}/>'
            f'<rect x="-390" y="-270" width="380" height="540" rx="8" fill="{WHITE}" {p.S} stroke-width="4"/>'
            f'<rect x="10" y="-270" width="380" height="540" rx="8" fill="{WHITE}" {p.S} stroke-width="4"/>'
            + "".join(f'<line x1="-350" y1="{-190 + k * 54}" x2="-60" y2="{-190 + k * 54}" stroke="{INK2}" stroke-width="4" opacity=".45"/>'
                      f'<line x1="50" y1="{-190 + k * 54}" x2="350" y2="{-190 + k * 54}" stroke="{INK2}" stroke-width="4" opacity=".45"/>' for k in range(9)))
    c.item(sh, book, 960, 560, 1, None)
    c.item(sh, f'<circle r="100" fill="{CREAM}" stroke="{BRICK}" stroke-width="10"/>' + p._t("e.V.", 0, 18, 60, BRICK), 1180, 620, 1,
           W(c, "registered", t0), "stamp", rot=-10, sfx="stamp")
    label(c, sh, W(c, "associations.", t0) - 0.2, "REGISTERED ASSOCIATIONS", 960, 150, "tag", 48)


# 61.9 "They weren't companies with owners."
def no_owners(c, sh, t0, t1):
    bg(sh, "wall")
    o = char(c, sh, 960, 1010, 1.35, PE_INVESTOR, face=0, t0=t0, t1=t1, seed=15)
    c.item(sh, Y.signboard("OWNER", 260, WHITE, INK, 48), 960, 280, 1, t0 + 0.1, "pop")
    c.item(sh, f'<path d="M-50 -50 L50 50 M50 -50 L-50 50" stroke="{BRICK}" stroke-width="14" stroke-linecap="round"/>', 1240, 300, 0.8, t0 + 0.6, "pop")


# 63.9 "They were member organisations, run as not-for-profits, a bit like a very large sports society."
def member_hall(c, sh, t0, t1):
    bg(sh, "wall")
    for r in range(2):
        for k in range(7):
            m = char(c, sh, 250 + k * 235 + r * 115, 760 + r * 250, 0.75, [MEMBER, MEMBER2, MEMBER3, BVB_FAN, CHILD][(k + r) % 5],
                     face=0, t0=t0, t1=t1, seed=16 + k + r * 8)
            if (k + r) % 2 == 0:
                m.pose(W(c, "member", t0) + k * 0.05, "fistup")
    label(c, sh, W(c, "member organisations", t0), "MEMBERS", 960, 140, "pill", 56)
    label(c, sh, W(c, "not-for-profits", t0), "NOT-FOR-PROFIT", 520, 260, "tag", 44)
    label(c, sh, W(c, "sports society", t0) - 0.2, "A HUGE SPORTS SOCIETY", 1400, 260, "tag", 44)


# 70.8 "That worked fine until football became big business."
def big_business(c, sh, t0, t1):
    bg(sh, "sky", skyline="generic")
    c.item(sh, clubhouse(500, 360, "e.V."), 500, 960, 1, None)
    tb = W(c, "big business.", t0) - 0.5
    for k in range(5):
        c.item(sh, money_pile(8), 1260, 960 - k * 140, 1.2, tb + k * 0.1, "drop" if k else "up")
    c.item(sh, tv_screen(220, 130, ""), 1620, 300, 1, tb + 0.4, "pop")
    label(c, sh, tb + 0.3, "BIG BUSINESS", 1260, 200, "red", 50)


# 74.4 "So in 1998, the rules changed."
def rules_1998(c, sh, t0, t1):
    bg(sh, "wall")
    cal(c, sh, t0 + 0.05, "RULES", "1998", 620, 480, 1.3, tab=INK2)
    book = (f'<rect x="-200" y="-260" width="400" height="520" rx="12" fill="{NAVY}" {p.S}/>' + p._t("RULES", 0, -170, 50, WHITE)
            + f'<rect x="-150" y="-100" width="300" height="300" rx="8" fill="{WHITE}" {p.S} stroke-width="4"/>')
    c.item(sh, book, 1320, 560, 1, t0 + 0.2, "pop")
    c.handwrite(sh, W(c, "changed.", t0) - 0.3, "changed", 1200, 620, 70, BRICK, d=0.5, box=(1180, 470, 1460, 750), surface="cream")


# 77.5 "Clubs were allowed to move their professional teams into separate companies and bring in outside investors."
def separate_company(c, sh, t0, t1):
    bg(sh, "sky", skyline="generic")
    c.item(sh, clubhouse(480, 360, "CLUB e.V."), 420, 960, 1, None)
    tc = W(c, "separate companies", t0) - 0.4
    c.item(sh, office(440, 500, "COMPANY"), 1100, 960, 1, tc, "up")
    for k in range(3):
        pl = player(c, sh, "generic_a", 560 + k * 60, 1010, 0.7, face=1, t0=t0, t1=t1, seed=20 + k, crest=None)
        pl.walk(W(c, "move", t0) + k * 0.1, W(c, "move", t0) + 1.6, 1000 + k * 60, step=0.2)
    ti = W(c, "outside investors.", t0) - 0.4
    for k in range(2):
        inv = char(c, sh, 2100 + k * 200, 1010, 0.95, [INVESTOR, BANKER][k], face=-1, t0=t0, t1=t1, seed=23 + k)
        inv.walk(ti + k * 0.1, ti + 1.4, 1500 + k * 180, step=0.22)
    label(c, sh, ti + 0.2, "OUTSIDE INVESTORS", 1600, 240, "tag", 40)


# 84.2 "But there was a condition."
def condition(c, sh, t0, t1):
    bg(sh, "wall")
    host = char(c, sh, 960, 1010, 1.4, HOST, face=0, t0=t0, t1=t1, seed=25)
    host.pose(t0 + 0.1, "fistup").mouth(t0 + 0.1, "o")
    label(c, sh, t0 + 0.3, "ONE CONDITION", 1340, 360, "red", 50)


# 85.9 "The original club, owned by its members, had to keep more than half of the votes."
def half_votes(c, sh, t0, t1):
    bg(sh, "paper")
    c.item(sh, clubhouse(300, 220, "e.V."), 360, 760, 1, None)
    label(c, sh, t0, "THE MEMBERS' CLUB", 360, 860, "plain", 34)
    tv = W(c, "more than half", t0) - 0.3
    pie_slices(c, sh, 1200, 520, 300, [0.5, 0.0001, 0.4999], [BRICK, BRICK, "#CFC3A4"], tv, 0.2)
    c.item(sh, f'<path d="M0 0 L0 -300" stroke="{INK}" stroke-width="6" stroke-dasharray="14 10"/>', 1200, 520, 1, tv + 0.6, "fade")
    c.handwrite(sh, tv + 0.6, "50% + 1 vote", 1080, 960, 84, INK, d=0.6)
    label(c, sh, W(c, "votes.", t0) - 0.2, "VOTES", 1640, 280, "tag", 44)


# 91.5 "That condition became known as the 50+1 rule."
def fifty_plus_one(c, sh, t0, t1):
    bg(sh, "paper")
    stamp = (f'<rect x="-420" y="-200" width="840" height="400" rx="40" fill="none" stroke="{BRICK}" stroke-width="18"/>'
             + p._t("50+1", 0, 70, 220, BRICK))
    c.item(sh, stamp, 960, 500, 1, W(c, "50+1", t0) - 0.2, "stamp", rot=-6, sfx="stamp")
    label(c, sh, W(c, "rule.", t0) - 0.1, "THE 50+1 RULE", 960, 860, "tag", 56)


# 95.6 "The easiest way to understand it is this."
def easiest_way(c, sh, t0, t1):
    bg(sh, "wall")
    host = char(c, sh, 760, 1010, 1.4, HOST, face=1, t0=t0, t1=t1, seed=26)
    host.pose(t0 + 0.1, "present").mouth(t0 + 0.1, "grin")
    c.item(sh, p.bulb(), 1220, 380, 0.7, t0 + 0.3, "pop")


# 98.1 "Owning part of a football club and controlling it are two different things."
def own_vs_control(c, sh, t0, t1):
    bg(sh, "paper")
    cert = (f'<rect x="-230" y="-160" width="460" height="320" rx="10" fill="{CREAM}" stroke="{MONEY}" stroke-width="12"/>'
            + p._t("SHARE", 0, -60, 54, MONEY) + p._t("CERTIFICATE", 0, 0, 34, INK) + f'<circle cx="150" cy="90" r="40" fill="{BRICK}" {p.S} stroke-width="4"/>')
    to = W(c, "Owning", t0)
    c.item(sh, cert, 520, 500, 1, to, "pop", rot=-4)
    label(c, sh, to + 0.2, "OWNING", 520, 820, "tag", 52)
    tc = W(c, "controlling", t0)
    c.item(sh, wheel(150), 1400, 500, 1, tc - 0.2, "pop")
    label(c, sh, tc, "CONTROLLING", 1400, 820, "pill", 52)
    c.item(sh, p._t("≠", 0, 50, 200, BRICK), 960, 520, 1, W(c, "two different", t0), "stamp")


# 103.4 "Take Borussia Dortmund."
def take_dortmund(c, sh, t0, t1):
    bg(sh, "cork")
    ph = PH("westfalen")
    if ph:
        K.photo(c, sh, t0 + 0.05, ph, "Signal Iduna Park, Dortmund", 1180, 520, 760, rot=2, credit="westfalen")
    c.item(sh, badge("dortmund", 180, "BVB"), 420, 480, 1, t0 + 0.1, "pop")


# 105.1 "Its professional football business is listed on the stock market, so anyone can buy shares."
def stock_market(c, sh, t0, t1):
    bg(sh, "wall")
    board = (f'<rect x="-480" y="-240" width="960" height="480" rx="20" fill="#22282C" {p.S}/>'
             + p._t("STOCK EXCHANGE", 0, -170, 40, MUSTARD))
    c.item(sh, board, 960, 380, 1, None)
    i = c.uid("tk")
    sh.add(f'<path id="{i}" d="M560 480 L660 440 L760 470 L860 400 L960 420 L1060 350 L1160 380 L1260 310 L1360 330" fill="none" stroke="{MONEY}" stroke-width="10" stroke-dasharray="1200" stroke-dashoffset="1200"/>')
    c.draw_on(f"#{i}", W(c, "listed", t0) - 0.2, 1.0, 1200)
    c.item(sh, badge("dortmund", 70, "BVB"), 640, 300, 1, W(c, "listed", t0) - 0.3, "pop")
    ts = W(c, "buy shares.", t0) - 0.6
    for k in range(4):
        b = char(c, sh, 360 + k * 400, 1010, 0.85, [INVESTOR, MEMBER2, BANKER, MEMBER3][k], face=0, pose="holdup", t0=t0, t1=t1, seed=27 + k)
        b.enter(ts + k * 0.1, "up", 0.4, dist=400)
    label(c, sh, W(c, "anyone", t0), "ANYONE CAN BUY SHARES", 960, 690, "pill", 44)


# 110.9 "But the club's structure means the members' association still controls the company that runs it."
def members_control(c, sh, t0, t1):
    bg(sh, "sky", skyline="generic")
    c.item(sh, office(420, 480, "BVB COMPANY"), 1320, 960, 1, None)
    c.item(sh, clubhouse(420, 300, "MEMBERS e.V."), 460, 960, 1, None)
    tc = W(c, "still controls", t0)
    c.item(sh, wheel(80, INK), 460, 330, 1, tc - 0.3, "pop")
    i = c.uid("ar")
    sh.add(f'<path id="{i}" d="M580 330 Q900 160 1160 330" fill="none" stroke="{BRICK}" stroke-width="10" stroke-dasharray="700" stroke-dashoffset="700"/>')
    c.draw_on(f"#{i}", tc, 0.6, 700)
    c.item(sh, f'<path d="M-30 -20 L20 0 L-30 20 Z" fill="{BRICK}"/>', 1160, 330, 1, tc + 0.5, "pop", rot=40)
    label(c, sh, tc + 0.2, "CONTROLS", 880, 160, "red", 44)


# 117.0 "Or take Bayern Munich."
def take_bayern(c, sh, t0, t1):
    bg(sh, "cork")
    ph = PH("allianzarena")
    if ph:
        K.photo(c, sh, t0 + 0.05, ph, "Allianz Arena, Munich", 1180, 520, 760, rot=-2, credit="allianzarena")
    c.item(sh, badge("bayern", 180, "FCB"), 420, 480, 1, t0 + 0.1, "pop")


# 118.9 "In October 2026, Bayern announced a deal to bring in the Viessmann family's investment group for a reported €250 million."
def viessmann_deal(c, sh, t0, t1):
    bg(sh, "desk")
    sh.surface = "wood"
    cal(c, sh, t0 + 0.05, "OCTOBER", "2026", 260, 220, 0.75)
    c.item(sh, badge("bayern", 70, "FCB"), 1700, 200, 1, W(c, "Bayern announced", t0), "pop")
    c.item(sh, p.handshake_burst(), 960, 220, 1, W(c, "a deal", t0), "pop")
    cheque_eur(c, sh, W(c, "Viessmann", t0) - 0.2, "FC BAYERN MÜNCHEN AG", "250,000,000", 960, 560, memo="Investment · reported",
       header="VIESSMANN FAMILY INVESTMENT GROUP", write_t=W(c, "€250", t0))
    label(c, sh, W(c, "reported", t0) - 0.1, "REPORTED", 960, 900, "card", 40)


# 128.6 "Viessmann would join Adidas, Audi and Allianz as shareholders."
def four_shareholders(c, sh, t0, t1):
    bg(sh, "paper")
    c.item(sh, badge("bayern", 110, "FCB"), 960, 200, 1, None)
    names = [("Viessmann", "viessmann", "VIESSMANN"), ("Adidas,", "adidas", "ADIDAS"), ("Audi", "audi", "AUDI"), ("Allianz", "allianz", "ALLIANZ")]
    for k, (w, key, txt) in enumerate(names):
        tw = W(c, w, t0) - 0.15
        c.item(sh, badge(key, 110, txt), 330 + k * 420, 620, 1, tw, "pop")
    label(c, sh, W(c, "shareholders.", t0) - 0.2, "SHAREHOLDERS", 960, 880, "tag", 50)


# 133.8 "Together, those four companies would own 30% of Bayern's football business."
def pie_30(c, sh, t0, t1):
    bg(sh, "paper")
    t3 = W(c, "30%", t0) - 0.5
    pie_slices(c, sh, 760, 560, 320, [0.3, 0.7], [MUSTARD, "#E6DBBE"], t3, 0.2)
    c.handwrite(sh, t3 + 0.5, "30%", 1180, 380, 130, INK, d=0.4)
    label(c, sh, t3 + 0.2, "FOUR COMPANIES", 1400, 520, "tag", 44)
    c.item(sh, badge("bayern", 70, "FCB"), 760, 140, 1, t0 + 0.05, "pop")


# 139.1 "The members would retain 70%, the minimum required by Bayern's own rules."
def pie_70(c, sh, t0, t1):
    bg(sh, "paper")
    pie_slices(c, sh, 760, 560, 320, [0.3, 0.7], [MUSTARD, BAY], None)
    label(c, sh, t0, "COMPANIES 30%", 1460, 380, "tag", 40)
    t7 = W(c, "70%", t0) - 0.2
    label(c, sh, t7, "MEMBERS 70%", 1460, 560, "red", 48)
    c.item(sh, Y.signboard("MINIMUM", 300, MUSTARD, INK, 46), 1460, 760, 1, W(c, "minimum", t0) - 0.1, "stamp", rot=-4)
    c.item(sh, badge("bayern", 70, "FCB"), 760, 140, 1, None)


# 144.8 "Now, that doesn't mean fans vote on transfers or pick the manager."
def not_transfers(c, sh, t0, t1):
    bg(sh, "wall")
    f = char(c, sh, 520, 1010, 1.3, MEMBER, face=1, t0=t0, t1=t1, seed=31)
    for k, (w, txt) in enumerate((("transfers", "TRANSFERS"), ("manager.", "PICK THE MANAGER"))):
        tw = W(c, w, t0) - 0.2
        c.item(sh, f'<rect x="-260" y="-80" width="520" height="160" rx="16" fill="{WHITE}" {p.S}/>' + p._t(txt, 0, 14, 40, INK), 1320, 380 + k * 280, 1, tw, "pop")
        c.strike(sh, tw + 0.4, 1320, 380 + k * 280, 460)
    f.shake_head(W(c, "doesn't", t0), 3)


# 149.2 "Members elect the people who run the club, a bit like shareholders electing a board."
def elect_board(c, sh, t0, t1):
    bg(sh, "wall")
    c.item(sh, ballot_box(), 480, 960, 1, None)
    te = W(c, "elect", t0)
    for k in range(3):
        bal = f'<rect x="-40" y="-56" width="80" height="112" rx="6" fill="{WHITE}" {p.S} stroke-width="4"/>' + p._t("✓", 0, 16, 50, MONEY)
        i = c.item(sh, bal, 260 + k * 200, 380, 1, te - 0.3 + k * 0.1, "pop")
        c.tween(i, te + 0.1 + k * 0.15, 0.5, "translate(0 0) scale(1)", f"translate({220 - k * 200} 420) scale(0.4)", "power2.in")
    tb = W(c, "board.", t0) - 0.8
    for k in range(3):
        ex = char(c, sh, 1080 + k * 260, 1010, 1.0, [CLUB_PRES, DFL_EXEC2, AUDITOR][k], face=-1, t0=t0, t1=t1, seed=34 + k)
        ex.enter(tb + k * 0.12, "up", 0.4, dist=500)
    label(c, sh, tb + 0.3, "THE BOARD", 1340, 240, "tag", 48)


# 154.4 "But it does mean the people at the top ultimately answer to supporters, not to a single owner."
def answer_to(c, sh, t0, t1):
    bg(sh, "paper")
    for k in range(3):
        c.item(sh, f'<rect x="-90" y="-60" width="180" height="120" rx="14" fill="{NAVY}" {p.S}/>' + p._t("BOARD", 0, 14, 34, WHITE), 660 + k * 300, 230, 1, t0 + 0.05 + k * 0.05, "pop")
    ta = W(c, "answer to", t0)
    c.item(sh, f'<path d="M0 0 L0 260" stroke="{BRICK}" stroke-width="12"/><path d="M-30 230 L0 280 L30 230" fill="none" stroke="{BRICK}" stroke-width="12"/>', 960, 320, 1, ta - 0.1, "down")
    for k in range(9):
        c.item(sh, f'<circle cx="0" cy="-34" r="26" fill="{FACE}" {p.S} stroke-width="4"/><path d="M-40 34 Q-40 -6 0 -6 Q40 -6 40 34 Z" fill="{[BAY, BVB, SKY][k % 3]}" {p.S} stroke-width="4"/>',
               560 + k * 100, 720, 1, ta + 0.2 + k * 0.03, "pop")
    label(c, sh, ta + 0.4, "SUPPORTERS", 960, 840, "pill", 48)
    to = W(c, "single owner.", t0)
    c.item(sh, f'<circle r="60" fill="{WHITE}" {p.S}/>' + p._t("1", 0, 22, 60, INK), 1600, 520, 1, to - 0.5, "pop")
    c.item(sh, f'<path d="M-50 -50 L50 50 M50 -50 L-50 50" stroke="{BRICK}" stroke-width="12" stroke-linecap="round"/>', 1600, 520, 0.8, to, "pop")
    label(c, sh, to - 0.4, "SINGLE OWNER", 1600, 640, "plain", 34)


# 160.9 "And Bayern alone now has more than 500,000 members."
def bayern_members(c, sh, t0, t1):
    bg(sh, "paper")
    c.item(sh, badge("bayern", 120, "FCB"), 360, 260, 1, t0 + 0.05, "pop")
    r = random.Random(7)
    for k in range(24):
        card = (f'<rect x="-90" y="-56" width="180" height="112" rx="10" fill="{WHITE}" stroke="{BAY}" stroke-width="5"/>'
                f'<rect x="-90" y="-56" width="180" height="30" rx="10" fill="{BAY}"/>' + p._t("MEMBER", 0, 20, 26, INK))
        c.item(sh, card, 700 + (k % 6) * 190 + r.uniform(-20, 20), 300 + (k // 6) * 140 + r.uniform(-10, 10), 1, t0 + 0.2 + k * 0.04, "drop", rot=r.uniform(-10, 10))
    c.handwrite(sh, W(c, "500,000", t0) - 0.1, "500,000+ members", 480, 960, 96, INK, d=0.8)


# 165.9 "So German football isn't anti-investment."
def not_anti(c, sh, t0, t1):
    bg(sh, "paper")
    c.item(sh, p.money_bag("€"), 760, 620, 1.6, t0 + 0.05, "pop")
    c.item(sh, p.tick(140), 1240, 560, 1, W(c, "anti-investment.", t0) - 0.2, "stamp")
    label(c, sh, W(c, "isn't", t0), "NOT ANTI-INVESTMENT", 960, 200, "pill", 50)


# 168.9 "It simply separates the ability to finance a club from the ability to control it."
def finance_vs_control(c, sh, t0, t1):
    bg(sh, "wall")
    c.item(sh, f'<rect x="-14" y="-420" width="28" height="420" fill="{INK}"/>', 960, 860, 1, W(c, "separates", t0) - 0.2, "down")
    tf = W(c, "finance", t0)
    c.item(sh, p.money_bag("€"), 520, 620, 1.3, tf - 0.2, "pop")
    label(c, sh, tf, "FINANCE", 520, 880, "tag", 48)
    i1 = char(c, sh, 320, 1010, 0.9, INVESTOR, face=1, t0=t0, t1=t1, seed=40)
    tc = W(c, "control it.", t0)
    c.item(sh, wheel(110), 1400, 560, 1, tc - 0.4, "pop")
    label(c, sh, tc - 0.2, "CONTROL", 1400, 880, "red", 48)
    m = char(c, sh, 1640, 1010, 0.9, MEMBER, face=-1, t0=t0, t1=t1, seed=41)


# 174.3 "And once you change who a business ultimately answers to, you begin to change what that business considers a successful decision."
def success_redefined(c, sh, t0, t1):
    bg(sh, "paper")
    sb = X.scoreboard(["A SUCCESSFUL DECISION", "?"], 900, 300)
    c.item(sh, sb, 960, 300, 1, t0 + 0.05, "drop")
    tc = W(c, "successful decision.", t0) - 0.8
    for k, (txt, col) in enumerate((("FULL STADIUMS", BAY), ("FANS' TRUST", MONEY), ("LONG-TERM HEALTH", "#2F5D9E"))):
        c.item(sh, f'<rect x="-250" y="-54" width="500" height="108" rx="16" fill="{col}" {p.S}/>' + p._t(txt, 0, 14, 36, WHITE),
               420 + k * 540, 720, 1, tc + k * 0.15, "pop")
    label(c, sh, W(c, "answers to,", t0), "WHO IT ANSWERS TO", 960, 940, "tag", 40)
