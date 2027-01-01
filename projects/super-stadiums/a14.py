"""Part 14: the surprise: even in silence, the Bernabéu earns more than twice what it did."""
from stadia import *


# "And yet, here’s the surprising part."
def surprise(c, sh, t0, t1):
    bg(sh, "wall")
    sh.add(rect(0, 860, 1920, 220, WHITE, 5) + "".join(line(x, 870, x - 30, 1080, INK, 3, .12) for x in range(100, 1920, 220)))
    a = char(c, sh, 420, 1000, 1.35, REX, 1, "point", "smile", t0, t1, 3)
    sh.add(rect(0, 860, 1920, 220, WHITE, 0) + line(0, 860, 1920, 860, INK, 5))
    sh.add(g(rect(-330, -26, 660, 34, WHITE, 6, 14), 1160, 900))
    c.item(sh, g(bernabeu(.38), 0, 0), 1160, 876, 1, None)
    i = c.item(sh, path("M-290 0 A290 260 0 0 1 290 0 Z", STEEL, 7) + path("M-210 -60 A220 190 0 0 1 -60 -200", stroke=WHITE, sw=10) + f'<circle cy="-284" r="26" fill="{STEEL2}" {p.S}/>', 1160, 876, 1, None, bleed=True)
    slide(c, i, W(c, "surprising", t0) - .1, .9, 0, 0, 0, -1000, ease="power2.in")


# "Even without its concerts, the Bernabéu generated €363 million in stadium revenue in the 2025–26 season." / "Before the rebuild, it generated €175 million." / "Stadium revenue had more than doubled."
def doubled(c, sh, t0, t1):
    bg(sh)
    t3, ts, tb, t1_, td = W(c, "€363", t0), W(c, "twenty twenty-five", t0), W(c, "Before the", t0), W(c, "€175", t0), W(c, "more than doubled", t0)
    sh.add(rect(330, 900, 1260, 14, INK, 0, 7))
    c.item(sh, badge("realmadrid", 130), 200, 170, 1, None)
    solid(c, sh, 1300, 900, 320, 363 * 1.55, "#6C5A93", t3 - .3)
    pen(c, sh, t3 - .1, "€363m", 1300, 240, 160, INK, sfx="scribble")
    printed(c, sh, ts - .1, "2025–26", 1300, 975, 48, "tag")
    solid(c, sh, 660, 900, 320, 175 * 1.55, "#B9AECB", t1_ - .3)
    printed(c, sh, tb + .1, "BEFORE", 660, 975, 48, "tag")
    printed(c, sh, t1_ - .1, "€175m", 660, 760, 60, "card")
    c.item(sh, f'<path d="M830 629 H1140" fill="none" stroke="{INK}" stroke-width="7" stroke-dasharray="16 12"/>', 0, 0, 1, td - .2, "fade")
    pen(c, sh, td, "×2", 980, 480, 190, BRICK, sfx="scribble")


# "So concerts were never the whole business."
def whole(c, sh, t0, t1):
    bg(sh, "desk")
    tn = W(c, "never", t0)
    o = f'<circle r="330" fill="{WHITE}" {p.S}/>' + wedge(286, .84, "#F0D9A8", -90 + 360 * .16)
    c.item(sh, o, 960, 540, 1, None)
    i = c.item(sh, wedge(286, .16, BRICK, -90) + g(guitar(.3, GOLD), 92, -150, 1, 29), 960, 540, 1, None)
    slide(c, i, tn - .1, .8, 0, 0, 100, -165)


# "Even with its concert programme suspended, the rest of the stadium business was generating substantially more revenue than before the renovation."
def rest_biz(c, sh, t0, t1):
    bg(sh, "wall")
    tr = W(c, "the rest", t0)
    sh.add(rect(90, 860, 1740, 30, DARKWOOD, 5, 6))
    L_ = (("TOURS", glass_case(250, 330, g(Y.trophy("big"), 0, -66, .62))), ("DINING", g(dinner(0, 0, 1.45), -30, 0)), ("SHOP", g(shirt(WHITE, logo("realmadrid", 0, 10, 80), 1.35, "#6C5A93"), 0, -140)), ("BOXES", vseat("#6C5A93", 1.2)))
    for k, (lab, svg) in enumerate(L_):
        c.item(sh, svg, 330 + k * 420, 858, 1, None if k == 0 and tr < t0 + .3 else tr - .2 + k * .4, "drop")
        printed(c, sh, tr - .1 + k * .4, lab, 330 + k * 420, 965, 44, "tag")
    c.item(sh, up(MONEY, 1.5), 960, 330, 1, W(c, "more revenue", t0) - .2, "up")


def quiet_stage(c, sh, t0, t1):
    """The stage in the dark, one broom, one spotlight."""
    f = concert(sh, crowd=False, beams=False)
    a = char(c, sh, 960, 850, .95, CLEANER, 1, "hold", "flat", t0, t1, 3)
    b = c.item(sh, broom(.85), 990, 850, 1, None, rot=8)
    c.tween(b, t0 + .2, .55, "translate(0 0) scale(1)", "translate(40 0) scale(1)", "sine.inOut", repeat=5, yoyo=True)
