"""Part 12: Everton's expensive waiting room, and Real Madrid's American partner."""
from stadia import *


# "That isn’t just a theoretical problem. Everton built its new waterfront stadium"
def waterfront(c, sh, t0, t1):
    """A moment: the Mersey ferry goes by, gulls over the dock."""
    mersey(sh, x=1060, s=.9)
    i = c.item(sh, ferry(1.15), 0, 1010, 1, None, bleed=True)
    slide(c, i, t0 - .1, t1 - t0 + .3, 180, 0, 760, 0, ease="none")
    for k, (x, y, d) in enumerate(((360, 260, 200), (620, 180, 260), (1500, 230, -220))):
        q = c.item(sh, gull(1.0 - k * .12), x, y, 1, None)
        slide(c, q, t0 - .1, t1 - t0 + .3, 0, 0, d, -40 + k * 30, ease="none")


# "during a period of rising interest rates,"
def rising(c, sh, t0, t1):
    bg(sh, "wall")
    for k in range(6):
        solid(c, sh, 470 + k * 200, 900, 170, 90 + k * 110, ("#E9C3B8", "#E3AFA2", "#DB998A", "#D28374", "#CB6E5E", BRICK)[k], None if k == 0 else t0 + .1 + k * .16)
    c.item(sh, badge("everton", 170), 260, 300, 1, None)
    printed(c, sh, W(c, "interest", t0) - .1, "INTEREST RATES", 800, 200, 50, "tag")


# "and for a time relied on expensive short-term borrowing to finish it."
def short_term(c, sh, t0, t1):
    bg(sh, "sky", horizon=860)
    c.item(sh, everton(.72), 1330, 870, 1, None)
    a = char(c, sh, 380, 1020, 1.4, EVEX, 1, "present", "flat", t0, t1, 3)
    c.item(sh, park_meter(1.15), 760, 1010, 1, None)
    hx, hy = hand_xy(380, 1020, 1.4, "present")
    for k in range(4):
        j = c.item(sh, coin(34), hx, hy - 10, 1, t0 + .2 + k * .8, "pop")
        slide(c, j, t0 + .4 + k * .8, .4, 0, 0, 760 - hx, 1010 - 1.15 * 424 - hy + 10, 1, .6)
        c.hide(j, t0 + .8 + k * .8, .1)


# "In March 2025, under new ownership," / "it agreed a £350 million long-term refinancing with a group of institutional lenders."
def ev_photo(c, sh, t0, t1):
    bg(sh, "cork")
    pic(c, sh, t0, "ev_ext", "Everton’s new stadium", 840, 510, 960, 720, -2)
    printed(c, sh, t0 + .3, "MARCH 2025", 1620, 200, 54, "pill")


def cheque350(c, sh, t0, t1):
    bg(sh, "desk")
    cheque(c, sh, None, "Everton FC", "350m", 960, 560, 1.3, write_t=W(c, "£350", t0) - .15, cur="£", words="Three hundred and fifty million pounds")


# "Contemporary reports suggested the new arrangement could save the club tens of millions of pounds a year."
def save_(c, sh, t0, t1):
    bg(sh, "wall")
    ts = W(c, "save", t0)
    c.item(sh, newspaper("REPORTS", .95, pic_=g(everton(.3), 0, 0)), 520, 520, 1, None, rot=-4)
    c.item(sh, pig(1.6), 1330, 880, 1, t0 + .9, "up")
    for k in range(4):
        j = c.item(sh, coin(42), 1320, 250, 1, ts - .1 + k * .45, "pop")
        slide(c, j, ts + .1 + k * .45, .45, 0, 0, 0, 290, ease="power2.in")
        c.hide(j, ts + .55 + k * .45, .08)


def pig(s=1.0):
    """A piggy bank (origin = ground)."""
    return g("".join(rect(x, -50, 34, 50, "#E4A1A0", 5, 6) for x in (-90, -40, 30, 76)) + f'<ellipse cy="-110" rx="150" ry="98" fill="#E9AFAC" {p.S}/>' + path("M84 -190 L106 -236 L134 -176 Z", "#E4A1A0") + f'<ellipse cx="150" cy="-112" rx="30" ry="36" fill="#E4A1A0" {p.S}/><circle cx="142" cy="-116" r="5" fill="{INK}"/><circle cx="158" cy="-116" r="5" fill="{INK}"/><circle cx="92" cy="-146" r="8" fill="{INK}"/>' + rect(-40, -214, 80, 12, INK, 0, 6) + path("M-148 -120 q-40 -10 -30 -40 q20 -16 26 10", sw=7), s=s)


# "The building hadn’t changed." / "Only the cost of paying for it had."
def unchanged(c, sh, t0, t1):
    bg(sh, "sky", horizon=860)
    to = W(c, "Only the", t0)
    c.item(sh, everton(1.0), 960, 870, 1, None)
    a = c.item(sh, price_tag("£££", 1.5, BRICK, 320), 960, 260, 1, None, rot=-5)
    c.hide(a, to, .2)
    c.item(sh, price_tag("£", 1.1, MONEY, 220), 960, 260, 1, to + .2, "pop", rot=-5)


# "There’s another way of raising the money, too." / "In 2022, while the Bernabéu was being rebuilt,"
def another(c, sh, t0, t1):
    bg(sh, "sky", horizon=860)
    clouds(c, sh, t0, t1, (760, 160, .7), (1180, 300, .6))
    bernabeu_works(sh, 960, 890, .92)
    printed(c, sh, W(c, "2022", t0) - .1, "2022", 960, 130, 64, "pill")


# "Real Madrid agreed a partnership with the American investment firm Sixth Street" / "and the stadium entertainment specialist Legends."
def partners(c, sh, t0, t1):
    g_ = world_map(c, sh, {"Spain": "#E3B8A8", "United States of America": "#8FB3D9"}, [("new_york", "madrid")], box=((-120, 58), (30, 16)), rotate=0)
    x, y = g_["points"]["madrid"]
    c.item(sh, badge("realmadrid", 130), x, y, 1, None)
    ts, tl = W(c, "Sixth", t0), W(c, "Legends", t0)
    c.item(sh, name_card("SIXTH STREET", 420), 400, 250, 1, ts - .15, "drop", rot=-3)
    route(c, sh, g_, "new_york-madrid", ts + .3, 1.3)
    c.item(sh, name_card("LEGENDS", 420), 430, 830, 1, tl - .15, "drop", rot=2)


# "Real Madrid would receive around €360 million."
def rm360(c, sh, t0, t1):
    bg(sh, "wall")
    c.item(sh, badge("realmadrid", 300), 480, 540, 1, None)
    pen(c, sh, W(c, "€360", t0) - .15, "€360m", 1240, 560, 230, INK, sfx="scribble")


# "In return, Sixth Street acquired the right to participate in certain new businesses at the stadium for 20 years."
def cake(frac=.3, out=0):
    """A round cake from above with the stadium's new businesses; the slice pulled out by `out`."""
    f = food_pie if False else None
    o = f'<circle r="290" fill="{WHITE}" {p.S}/>'
    o += wedge(250, 1 - frac, "#F0D9A8", -90 + 360 * frac)
    a = math.radians(-90 + 180 * frac)
    return o, g(wedge(250, frac, BRICK, -90), out * math.cos(a), out * math.sin(a))


def right_to(c, sh, t0, t1):
    bg(sh, "desk")
    tr, t20 = W(c, "participate", t0), W(c, "20 years", t0)
    o, s_ = cake()
    c.item(sh, o, 860, 560, 1, None)
    i = c.item(sh, s_, 860, 560, 1, None)
    slide(c, i, tr, .8, 0, 0, 74, -66)
    for k, (an, svg) in enumerate(((82, g(guitar(.42), 0, 40)), (130, g(helmet(.5), 0, 0)), (200, g(burger(.62), 0, 30)))):
        c.item(sh, svg, 860 + 150 * math.cos(math.radians(an)), 560 + 150 * math.sin(math.radians(an)), 1, None)
    c.item(sh, name_card("SIXTH STREET", 380), 1440, 330, 1, tr + .5, "drop", rot=3)
    printed(c, sh, t20 - .1, "20 YEARS", 1440, 560, 62, "pill")


# "Unlike a conventional loan, that money doesn’t have to be repaid in the usual way."
def no_loan(c, sh, t0, t1):
    bg(sh, "wall")
    tn = W(c, "doesn’t", t0)
    i = c.item(sh, sheet(360, 470, "LOAN", 7, seal=RED), 960, 480, 1, None)
    k = c.item(sh, "".join(f'<ellipse cx="{x}" cy="0" rx="30" ry="18" fill="none" stroke="#4E5D62" stroke-width="12"/>' for x in range(-230, 231, 46)), 960, 480, 1, t0 + .2, "left", rot=14)
    c.hide(k, tn + .1, .2)
    c.item(sh, T("REPAY BY…", 0, 0, 40, BRICK), 960, 560, 1, None) if False else None
    c.item(sh, p.tick(130), 1290, 480, 1, tn + .3, "pop")


# "But it does mean Real Madrid doesn’t keep all the economic benefits those businesses generate."
def not_all_12(c, sh, t0, t1):
    bg(sh, "wall")
    sh.add(rect(240, 800, 1480, 40, DARKWOOD, 5, 6) + rect(310, 840, 34, 240, DARKWOOD, 5) + rect(1616, 840, 34, 240, DARKWOOD, 5))
    a = char(c, sh, 440, 1000, 1.4, REX, 1, "rest", "flat", t0, t1, 3)
    b = char(c, sh, 1530, 1000, 1.4, INV, -1, "rest", "smile", t0, t1, 4)
    sh.add(rect(240, 800, 1480, 40, DARKWOOD, 5, 6))
    c.item(sh, side_cake(False), 860, 800, 1, None)
    i = c.item(sh, side_cake(True), 860, 800, 1, None)
    slide(c, i, W(c, "keep", t0), .9, 0, 0, 270, 0)


def side_cake(slice_):
    """A cake on its plate, seen from the side: the whole with a gap, or the slice that leaves."""
    lay = lambda x, w: rect(x, -210, w, 190, "#F0D9A8", 6, 4) + rect(x, -130, w, 24, "#D98A7A", 4) + rect(x, -236, w, 44, WHITE, 6, 14)
    if slice_:
        return rect(70, -20, 170, 16, WHITE, 5, 6) + lay(90, 120) + f'<circle cx="150" cy="-256" r="22" fill="{RED}" {p.S}/>'
    return rect(-270, -16, 540, 18, WHITE, 5, 8) + lay(-230, 314) + "".join(f'<circle cx="{x}" cy="-256" r="22" fill="{RED}" {p.S}/>' for x in (-180, -90, 0))


# "And just because the people financing your stadium aren’t football supporters" / "doesn’t mean they won’t take a very close interest in what happens there."
def watching(c, sh, t0, t1):
    """The people with the money walk right up to the wall."""
    bg(sh, "sky", horizon=880)
    clouds(c, sh, t0, t1, (420, 220, .9), (1300, 300, .7))
    td = W(c, "doesn’t", t0)
    c.item(sh, bernabeu(.72), 1330, 890, 1, None)
    a = char(c, sh, 250, 1030, 1.35, INV, 1, "rest", "flat", t0, t1, 3)
    b = char(c, sh, 520, 1030, 1.35, INV2, 1, "rest", "flat", t0, t1, 4)
    b.walk(td, td + 1.9, 800)
    a.walk(td + .2, td + 2.0, 500)
    b.pose(td + 2.1, "think")
