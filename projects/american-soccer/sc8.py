"""Part 8 — 2029, the two ideas side by side, and the closing question."""
import math

from common import (BANKER, COMMISH, EURO_FAN, HOST, INVESTOR, MLS_EXEC, NAVY, OWNER_A, US_FAN, USL_EXEC, C, Char, K, L, PH, W, X, Y,
                    bg, cal, char, crest, door, label, logo, money_pile, p, player, shield, tv_screen, us_map,
                    INK, INK2, CREAM, MUSTARD, MONEY, BRICK, SKY, WOOD, WHITE)
from sc3 import mls_badge, shop
from sc4 import messi, PINK
from sc5 import apple_badge
from sc6 import GROUP_COLS
from sc7 import USL_GREEN, arrows_updown, levels, usl_badge

SUPPORTER = dict(hair="curly", hair_color="#3A2A1E", **C.fan("sacramento"))


def bowl(label_txt, col):
    return (f'<path d="M-200 -40 L200 -40 Q190 140 0 150 Q-190 140 -200 -40 Z" fill="{col}" {p.S}/>'
            f'<ellipse cx="0" cy="-40" rx="200" ry="34" fill="{CREAM}" {p.S} stroke-width="5"/>' + p._t(label_txt, 0, 70, 40, WHITE))


# 902.0 "Maybe neither side thinks the other is entirely wrong."
def neither_wrong(c, sh, t0, t1):
    bg(sh, "wall")
    a = char(c, sh, 560, 1010, 1.3, COMMISH, face=1, t0=t0, t1=t1, seed=1)
    b = char(c, sh, 1360, 1010, 1.3, USL_EXEC, face=-1, t0=t0, t1=t1, seed=2)
    c.item(sh, mls_badge(70), 560, 300, 1, t0 + 0.05, "pop")
    c.item(sh, usl_badge(h=60), 1360, 300, 1, t0 + 0.1, "pop")
    tw = W(c, "wrong.", t0)
    a.pose(tw - 0.6, "shrug").mouth(tw - 0.6, "smile")
    b.pose(tw - 0.4, "shrug").mouth(tw - 0.4, "smile")
    a.nod(tw, 1)
    b.nod(tw + 0.1, 1)


# 905.8 "And within a few years, American soccer may finally find out which mix works best."
def which_mix(c, sh, t0, t1):
    bg(sh, "wall")
    c.item(sh, f'<rect x="-760" y="0" width="1520" height="40" fill="{WOOD}" {p.S}/>', 960, 860, 1, None)
    c.item(sh, bowl("MLS", "#2F5D9E"), 560, 790, 1, t0 + 0.05, "pop")
    c.item(sh, bowl("USL", USL_GREEN), 1360, 790, 1, t0 + 0.1, "pop")
    c.item(sh, Y.flag_us(120, 80), 960, 300, 1, W(c, "American soccer", t0), "pop")
    c.item(sh, p.clock(60), 1640, 300, 1, W(c, "few years,", t0) - 0.2, "pop")
    tm = W(c, "mix", t0)
    for k, (lbl, col, x) in enumerate((("STARS", MUSTARD, 500), ("CLOSED", NAVY, 620), ("PYRAMID", SKY, 1300), ("SHARED $", MONEY, 1420))):
        tag = f'<rect x="-80" y="-30" width="160" height="60" rx="12" fill="{col}" {p.S} stroke-width="4"/>' + p._t(lbl, 0, 10, 26, WHITE)
        i = c.item(sh, tag, x, 380, 1, tm - 0.6 + k * 0.1, "pop")
        c.tween(i, tm + k * 0.1, 0.5, "translate(0 0) scale(1)", "translate(0 330) scale(0.6)", "power2.in")
    label(c, sh, W(c, "works best.", t0) - 0.2, "WHICH MIX WORKS BEST?", 960, 160, "card", 46)


# 912.1 "If the plans hold, by the summer of 2029,"
def summer_2029(c, sh, t0, t1):
    bg(sh, "sky", sky="#F4E3B5", ground="#8FB27A", horizon=860)
    c.item(sh, f'<circle r="110" fill="{MUSTARD}" {p.S}/>', 1560, 230, 1, t0 + 0.1, "grow")
    cal(c, sh, W(c, "2029,", t0) - 0.4, "SUMMER", "2029", 900, 520, 1.5, tab=MONEY)
    label(c, sh, W(c, "plans hold,", t0) - 0.2, "IF THE PLANS HOLD", 900, 140, "tag", 46)


# 915.4 "MLS will have played two full seasons under its new calendar and its new format."
def two_seasons(c, sh, t0, t1):
    bg(sh, "paper")
    c.item(sh, mls_badge(80), 260, 180, 1, t0 + 0.05, "pop")
    for k, (txt, yr) in enumerate((("SEASON 1", "2027–28"), ("SEASON 2", "2028–29"))):
        card = (f'<rect x="-280" y="-160" width="560" height="320" rx="20" fill="{WHITE}" {p.S}/>' + p._t(txt, 0, -60, 54, INK) + p._t(yr, 0, 20, 44, INK2))
        c.item(sh, card, 640 + k * 640, 520, 1, W(c, "two full", t0) - 0.2 + k * 0.2, "pop")
        c.item(sh, p.tick(90), 640 + k * 640 + 200, 640, 1, W(c, "seasons", t0) + k * 0.2, "stamp")
    label(c, sh, W(c, "new calendar", t0), "NEW CALENDAR", 640, 860, "tag", 40)
    label(c, sh, W(c, "new format.", t0) - 0.1, "NEW FORMAT", 1280, 860, "tag", 40)


# 920.7 "Its revised Apple deal will be ending,"
def apple_ending(c, sh, t0, t1):
    bg(sh, "wall")
    hg = (f'<path d="M-120 -220 L120 -220 L120 -190 Q120 -60 20 0 Q120 60 120 190 L120 220 L-120 220 L-120 190 Q-120 60 -20 0 Q-120 -60 -120 -190 L-120 -220 Z" fill="#E4EEF0" {p.S}/>'
          f'<path d="M-90 190 Q0 90 90 190 Z" fill="{MUSTARD}"/>')
    c.item(sh, hg, 1360, 560, 1, t0 + 0.05, "pop")
    c.item(sh, apple_badge(100), 600, 440, 1, t0 + 0.1, "pop")
    label(c, sh, W(c, "ending,", t0) - 0.2, "DEAL ENDING", 600, 700, "red", 50)


# 923.0 "and the league will be back in the broadcasting market."
def back_market(c, sh, t0, t1):
    bg(sh, "sky", skyline="generic")
    c.item(sh, shop(640, 520, "MEDIA RIGHTS", "#2F5D9E"), 760, 960, 1, None)
    c.item(sh, mls_badge(80), 760, 560, 1, t0 + 0.05, "pop")
    c.item(sh, Y.signboard("FOR SALE", 300, MUSTARD, INK, 48), 760, 280, 1, W(c, "market.", t0) - 0.4, "drop", rot=-4)
    for k in range(3):
        ch = char(c, sh, 2100 + k * 200, 1010, 0.95, [BANKER, OWNER_A, MLS_EXEC][k], face=-1, t0=t0, t1=t1, seed=3 + k)
        ch.walk(W(c, "broadcasting", t0) - 0.3 + k * 0.1, t1 + 0.2, 1300 + k * 200 - 900, step=0.22)
    label(c, sh, W(c, "broadcasting", t0), "BROADCASTERS", 1560, 200, "tag", 40)


# 926.1 "If it launches on schedule, USL Premier will have finished its first season."
def usl_first(c, sh, t0, t1):
    bg(sh, "wall")
    banner = (f'<path d="M-520 -100 L520 -100 L480 0 L520 100 L-520 100 L-480 0 Z" fill="{USL_GREEN}" {p.S}/>' + p._t("USL PREMIER", 0, 30, 90, WHITE))
    c.item(sh, banner, 960, 360, 1, t0 + 0.05, "drop")
    label(c, sh, W(c, "on schedule,", t0) - 0.2, "IF IT LAUNCHES ON SCHEDULE", 960, 560, "card", 40)
    card = (f'<rect x="-260" y="-110" width="520" height="220" rx="20" fill="{WHITE}" {p.S}/>' + p._t("FIRST SEASON", 0, 20, 54, INK))
    tf = W(c, "first season.", t0)
    c.item(sh, card, 960, 800, 1, tf - 0.5, "pop")
    c.item(sh, p.tick(90), 1300, 760, 1, tf, "stamp")


# 930.8 "And Messi's current contract runs through 2028."
def messi_2028(c, sh, t0, t1):
    bg(sh, "wall")
    m = messi(c, sh, 620, 1010, 1.3, face=1, t0=t0, t1=t1, seed=6)
    doc = (f'<rect x="-260" y="-320" width="520" height="640" rx="10" fill="{WHITE}" {p.S}/>' + p._t("CONTRACT", 0, -240, 44, INK)
           + "".join(f'<line x1="-190" y1="{-150 + k * 60}" x2="190" y2="{-150 + k * 60}" stroke="{INK2}" stroke-width="5" opacity=".45"/>' for k in range(5)))
    c.item(sh, doc, 1300, 540, 1, t0 + 0.05, "up")
    c.item(sh, f'<circle r="70" fill="{WHITE}" {p.S}/>' + logo("intermiami", 0, 0, 100), 1660, 260, 1, t0 + 0.2, "pop")
    c.handwrite(sh, W(c, "2028.", t0) - 0.3, "through 2028", 1080, 700, 70, INK, d=0.7, box=(1050, 600, 1550, 840), surface="cream")


# 934.5 "The question for MLS is whether stars, a new calendar and easier access"
def q_mls(c, sh, t0, t1):
    bg(sh, "paper")
    c.item(sh, mls_badge(90), 960, 180, 1, t0 + 0.05, "pop")
    label(c, sh, t0 + 0.1, "THE QUESTION FOR MLS", 960, 320, "tag", 44)
    items = (("stars,", p.sparkle_star(90), "STARS"), ("new calendar", p.calendar("NEW", "", 220, 200, BRICK), "NEW CALENDAR"),
             ("easier access", tv_screen(220, 130, ""), "EASIER ACCESS"))
    for k, (w, svg, txt) in enumerate(items):
        tw = W(c, w, t0)
        c.item(sh, svg, 460 + k * 500, 620, 1, tw - 0.2, "pop")
        label(c, sh, tw, txt, 460 + k * 500, 830, "plain", 40)


# 938.6 "can turn into lasting demand once the World Cup has gone."
def lasting_demand(c, sh, t0, t1):
    sh.add(X.pitch_scene(stands=True))
    sh.surface = "busy"
    tr = c.item(sh, Y.trophy("slim"), 1560, 820, 1.0, None)
    tg = W(c, "has gone.", t0)
    c.tw(f'tl.to("#{tr}",{{attr:{{transform:"translate(500 -200) scale(1)"}},duration:0.7,ease:"power2.in"}},{tg - 0.5:.3f});')
    c.mark(tg - 0.5)
    label(c, sh, W(c, "World Cup", t0) - 0.1, "AFTER THE WORLD CUP", 1400, 160, "tag", 40)
    for k in range(4):
        f = char(c, sh, 320 + k * 220, 1010, 0.95, dict(hair=["short", "long", "curly", "short"][k], **C.fan(["galaxy", "intermiami", "sanjose", "lafc"][k])),
                 face=1, pose="celebrate", mouth="grin", t0=t0, t1=t1, seed=7 + k)
    label(c, sh, W(c, "lasting demand", t0), "LASTING DEMAND?", 640, 300, "pill", 48)


# 944.1 "The question for USL is whether promotion and relegation can create enough excitement"
def q_usl(c, sh, t0, t1):
    bg(sh, "paper")
    c.item(sh, usl_badge(h=70), 960, 160, 1, t0 + 0.05, "pop")
    label(c, sh, t0 + 0.1, "THE QUESTION FOR USL", 960, 300, "tag", 44)
    ys = levels(c, sh, None, ("USL PREMIER", "CHAMPIONSHIP", "LEAGUE ONE"), x=700, y0=500, gap=190, w0=420, cols=(USL_GREEN, SKY, "#E6DBBE"))
    c.item(sh, arrows_updown(0, 0, 110), 1080, 600, 1, W(c, "promotion", t0), "pop")
    meter = (f'<rect x="-60" y="-300" width="120" height="600" rx="60" fill="{WHITE}" {p.S}/>')
    c.item(sh, meter, 1500, 700, 1, None)
    fill = c.uid("mt")
    sh.add(f'<g transform="translate(1500 990)"><g id="{fill}" transform="translate(0 0) scale(1 0.05)"><rect x="-44" y="-560" width="88" height="560" rx="44" fill="{BRICK}"/></g></g>')
    te = W(c, "excitement", t0)
    c.tween(fill, te - 0.3, 1.0, "translate(0 0) scale(1 0.05)", "translate(0 0) scale(1 0.85)", "power2.out")
    label(c, sh, te, "EXCITEMENT", 1500, 360, "plain", 40)


# 948.6 "to justify the risk."
def justify_risk(c, sh, t0, t1):
    bg(sh, "paper")
    sc = Y.scale(left_svg=f'<rect x="-120" y="-90" width="240" height="90" rx="12" fill="{BRICK}" {p.S}/>' + p._t("EXCITEMENT", 0, -34, 30, WHITE),
                 right_svg=f'<rect x="-120" y="-90" width="240" height="90" rx="12" fill="{INK2}" {p.S}/>' + p._t("RISK", 0, -34, 34, WHITE), tilt=0)
    c.item(sh, sc, 960, 820, 1.2, t0 + 0.05, "pop")
    c.item(sh, p.question(140), 960, 250, 1, W(c, "risk.", t0) - 0.2, "pop")


# 951.6 "America will have an opportunity to compare the two ideas side by side."
def side_by_side(c, sh, t0, t1):
    bg(sh, "paper")
    c.item(sh, f'<rect x="-330" y="-300" width="660" height="600" rx="30" fill="#DDE7EF" stroke="#2F5D9E" stroke-width="8"/>', 560, 560, 1, t0 + 0.05, "pop")
    c.item(sh, mls_badge(100), 560, 440, 1, t0 + 0.1, "pop")
    label(c, sh, t0 + 0.2, "ONE BIG CLOSED LEAGUE", 560, 640, "plain", 32)
    c.item(sh, f'<rect x="-330" y="-300" width="660" height="600" rx="30" fill="#DCEBE2" stroke="{USL_GREEN}" stroke-width="8"/>', 1360, 560, 1, t0 + 0.15, "pop")
    c.item(sh, usl_badge(h=70), 1360, 420, 1, t0 + 0.2, "pop")
    c.item(sh, arrows_updown(0, 0, 110), 1360, 620, 1, t0 + 0.3, "pop")
    tc = W(c, "compare", t0)
    mg = c.item(sh, p.magnifier(110), 560, 900, 1, tc - 0.2, "pop")
    c.tween(mg, tc + 0.1, 1.2, "translate(0 0) scale(1)", "translate(800 0) scale(1)", "sine.inOut")
    label(c, sh, W(c, "side by side.", t0) - 0.2, "SIDE BY SIDE", 960, 140, "pill", 48)


# 956.7 "Thirty years ago, American soccer had a fairly simple ambition."
def thirty_years_ago(c, sh, t0, t1):
    sh.add('<rect x="0" y="0" width="1920" height="1080" fill="#E7D3AE"/>')
    sh.surface = "paper"
    frame = f'<rect x="-340" y="-240" width="680" height="480" rx="10" fill="{CREAM}" stroke="{WOOD}" stroke-width="26"/>'
    c.item(sh, frame, 760, 520, 1, t0 + 0.05, "pop")
    c.item(sh, p.calendar("KICK-OFF", "1996", 300, 280, MONEY), 760, 520, 0.9, t0 + 0.2, "pop")
    c.handwrite(sh, W(c, "Thirty years ago,", t0) + 0.6, "30 years ago", 1200, 330, 80, INK, d=0.6)
    label(c, sh, W(c, "simple ambition.", t0) - 0.3, "A SIMPLE AMBITION", 1440, 760, "tag", 44)


# 961.1 "It wanted to build a professional league that would still exist 10 years later."
def ten_years_later(c, sh, t0, t1):
    bg(sh, "sky", skyline="generic")
    c.item(sh, p.stadium(620), 760, 880, 1, t0 + 0.05, "up")
    c.item(sh, mls_badge(80), 760, 480, 1, t0 + 0.3, "pop")
    c.item(sh, Y.stopwatch(120), 1460, 460, 1, W(c, "still exist", t0) - 0.2, "pop")
    label(c, sh, W(c, "10 years later.", t0) - 0.2, "10 YEARS LATER?", 1460, 700, "tag", 44)


# 965.9 "It succeeded."
def succeeded(c, sh, t0, t1):
    bg(sh, "sky", skyline="generic")
    c.item(sh, p.stadium(620), 760, 880, 1, None)
    c.item(sh, mls_badge(80), 760, 480, 1, None)
    c.item(sh, p.tick(200), 1400, 520, 1, t0 + 0.05, "stamp", sfx="ding")


# 967.1 "Now it has a far more complicated problem."
def complicated(c, sh, t0, t1):
    bg(sh, "paper")
    knot = (f'<path d="M-400 0 C-200 -300 0 300 200 -100 S 400 200 100 200 S -300 -200 -100 -250 S 300 -300 400 0" fill="none" stroke="{INK}" stroke-width="16" stroke-linecap="round" stroke-dasharray="3000" stroke-dashoffset="3000" id="knot"/>')
    i = c.uid("kn")
    sh.add(f'<path id="{i}" transform="translate(960 540)" d="M-400 0 C-200 -300 0 300 200 -100 S 400 200 100 200 S -300 -200 -100 -250 S 300 -300 400 0" fill="none" stroke="{INK}" stroke-width="16" stroke-linecap="round" stroke-dasharray="3200" stroke-dashoffset="3200"/>')
    c.draw_on(f"#{i}", t0 + 0.1, 1.4, 3200)
    label(c, sh, W(c, "complicated", t0), "A FAR MORE COMPLICATED PROBLEM", 960, 900, "red", 44)


# 970.2 "The things that make a football club attractive to an investor"
def attractive_investor(c, sh, t0, t1):
    bg(sh, "wall")
    inv = char(c, sh, 560, 1010, 1.3, INVESTOR, face=1, t0=t0, t1=t1, seed=11)
    c.item(sh, shield(NAVY, 220), 1320, 500, 1, t0 + 0.05, "pop")
    ta = W(c, "attractive", t0)
    for k in range(4):
        c.item(sh, p._t("$", 0, 20, 70, MONEY), 1320 + 180 * math.cos(k * 1.57 + 0.6), 500 + 180 * math.sin(k * 1.57 + 0.6), 1, ta + k * 0.08, "pop")
    inv.pose(ta, "point").mouth(ta, "grin")
    label(c, sh, W(c, "investor", t0), "WHAT INVESTORS LIKE", 960, 160, "tag", 44)


# 973.6 "aren't always the things that make football irresistible to a supporter."
def irresistible(c, sh, t0, t1):
    sh.add(X.pitch_scene(stands=True))
    sh.surface = "busy"
    f = char(c, sh, 960, 1010, 1.35, SUPPORTER, face=0, pose="celebrate", mouth="grin", t0=t0, t1=t1, seed=12)
    heart = f'<path d="M0 60 C-120 -20 -80 -120 0 -60 C80 -120 120 -20 0 60 Z" fill="{BRICK}" {p.S}/>'
    ti = W(c, "irresistible", t0)
    for k in range(3):
        c.item(sh, heart, 700 + k * 260, 300 - (k % 2) * 60, 0.8 + (k % 2) * 0.3, ti - 0.2 + k * 0.1, "pop")
    label(c, sh, W(c, "supporter.", t0) - 0.2, "WHAT SUPPORTERS LOVE", 960, 140, "pill", 44)


# 978.3 "Investors want certainty."
def want_certainty(c, sh, t0, t1):
    bg(sh, "paper")
    inv = char(c, sh, 520, 1010, 1.3, INVESTOR, face=1, t0=t0, t1=t1, seed=13)
    i = c.uid("ln")
    sh.add(f'<path id="{i}" d="M900 760 L1700 380" fill="none" stroke="{MONEY}" stroke-width="16" stroke-linecap="round" stroke-dasharray="1000" stroke-dashoffset="1000"/>')
    c.draw_on(f"#{i}", t0 + 0.2, 0.8, 1000)
    lock = (f'<rect x="-60" y="-20" width="120" height="100" rx="12" fill="{MUSTARD}" {p.S}/>'
            f'<path d="M-36 -20 L-36 -60 A36 36 0 0 1 36 -60 L36 -20" fill="none" {p.S} stroke-width="12"/>')
    c.item(sh, lock, 1300, 300, 1, t0 + 0.6, "pop")
    label(c, sh, t0 + 0.4, "CERTAINTY", 1300, 860, "tag", 52)


# 980.4 "Supporters want a competition where anything can happen."
def anything_happen(c, sh, t0, t1):
    bg(sh, "paper")
    f = char(c, sh, 520, 1010, 1.3, SUPPORTER, face=1, t0=t0, t1=t1, seed=14)
    i = c.uid("zz")
    sh.add(f'<path id="{i}" d="M900 600 L1020 380 L1140 820 L1260 300 L1380 760 L1500 420 L1700 560" fill="none" stroke="{BRICK}" stroke-width="14" '
           f'stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="2200" stroke-dashoffset="2200"/>')
    ta = W(c, "anything", t0)
    c.draw_on(f"#{i}", ta - 0.4, 0.9, 2200)
    f.pose(ta, "celebrate").mouth(ta, "grin")
    label(c, sh, W(c, "can happen.", t0) - 0.2, "ANYTHING CAN HAPPEN", 1300, 160, "pill", 48)
    c.item(sh, crest("sacramento", 110, "SAC", "#B8333B"), 1700, 560, 1, ta + 0.6, "pop")


# 984.1 "American soccer is trying to find room for both."
def room_for_both(c, sh, t0, t1):
    bg(sh, "sky", skyline="generic")
    c.item(sh, Y.bench(2, 620), 960, 930, 1, None)
    a = char(c, sh, 800, 900, 1.05, INVESTOR, face=1, t0=t0, t1=t1, seed=15)
    b = char(c, sh, 1120, 900, 1.05, SUPPORTER, face=-1, t0=t0, t1=t1, seed=16)
    tb = W(c, "both.", t0)
    a.pose(tb - 0.4, "shake").mouth(tb - 0.4, "grin")
    b.pose(tb - 0.4, "shakeL").mouth(tb - 0.4, "grin")
    c.item(sh, mls_badge(60), 620, 260, 1, t0 + 0.1, "pop")
    c.item(sh, usl_badge(h=50), 1300, 260, 1, t0 + 0.2, "pop")
    label(c, sh, W(c, "room", t0), "ROOM FOR BOTH", 960, 140, "tag", 48)


# 987.5 "And the biggest question facing the sport in America is no longer whether it can build a successful football business."
def successful_business(c, sh, t0, t1):
    bg(sh, "sky", skyline="generic")
    bld = (f'<rect x="-300" y="-620" width="600" height="620" fill="{WHITE}" {p.S}/>'
           + "".join(f'<rect x="{-250 + (k % 4) * 130}" y="{-570 + (k // 4) * 120}" width="90" height="80" rx="6" fill="{SKY}" {p.S} stroke-width="4"/>' for k in range(16)))
    c.item(sh, bld, 760, 1000, 1, t0 + 0.05, "up")
    c.item(sh, mls_badge(70), 760, 330, 1, t0 + 0.4, "pop")
    tb = W(c, "successful football business.", t0)
    c.item(sh, p.tick(140), 1500, 600, 1, tb - 0.2, "stamp")
    label(c, sh, W(c, "no longer", t0), "A SUCCESSFUL BUSINESS", 1360, 200, "tag", 44)


# 994.3 "It's whether that business can build the kind of football people fall in love with."
def fall_in_love(c, sh, t0, t1):
    sh.add(X.pitch_scene(stands=True, night=True))
    sh.surface = "busy"
    for k in range(5):
        look = dict(hair=["short", "long", "curly", "short", "long"][k], **C.fan(["sacramento", "galaxy", "intermiami", "sandiego", "sanjose"][k]))
        f = char(c, sh, 360 + k * 300, 1010, 1.0, look, face=0, pose="celebrate", mouth="grin", t0=t0, t1=t1, seed=17 + k)
        f.jump(W(c, "fall in love", t0) + k * 0.06, 40)
    heart = f'<path d="M0 90 C-180 -30 -120 -180 0 -90 C120 -180 180 -30 0 90 Z" fill="{BRICK}" {p.S}/>'
    c.item(sh, heart, 960, 330, 1.3, W(c, "love", t0) - 0.2, "pop", sfx="sparkle")
    label(c, sh, W(c, "kind of football", t0), "FOOTBALL PEOPLE LOVE", 960, 110, "pill", 50)
