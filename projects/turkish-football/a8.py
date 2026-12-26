"""Part 8: who controls the referee's decisions."""
from bench import *
import places as PL

AGB, AGY = "#2B4C8C", "#F2C53D"          # Ankaragücü


# "When winning carries that much financial and political weight,"
def weight(c, sh, t0, t1):
    bg(sh)
    tw = W(c, "weight,", t0)
    a, b = f'<g transform="translate(0 0) scale(.55)">{Y.trophy("big")}</g>', f'<g transform="translate(0 -40) scale(.62)">{whistle()}</g>'
    sh.add(f'<rect x="942" y="330" width="36" height="560" fill="{INK2}" {p.S}/><path d="M800 900 H1120 L1070 840 H850 Z" fill="{INK2}" {p.S}/>')
    beam = c.uid("bm")
    pan = lambda: f'<path d="M-150 170 H150 L104 224 H-104 Z" fill="{MUSTARD}" {p.S}/><path d="M-138 170 L0 0 L138 170" fill="none" {p.S} stroke-width="4"/>'
    for k, (sx, inner) in enumerate(((-1, f'<g transform="translate(-52 168) scale(.62)">{Y.trophy("big")}</g><g transform="translate(66 168) scale(.8)">{sack("€")}</g>'), (1, f'<g transform="translate(0 120)">{whistle(.8)}</g>'))):
        j = c.item(sh, pan() + inner, 960 + sx * 430, 330, 1, None)
        c.tween(j, tw - .9, 1.0, "translate(0 0) scale(1)", f"translate(0 {110 if k == 0 else -110}) scale(1)", "power2.inOut")
    sh.add(f'<g transform="translate(960 330)"><g id="{beam}" transform="rotate(0)"><path d="M-430 0 H430" {p.S} stroke-width="20" stroke-linecap="round"/></g></g><circle cx="960" cy="330" r="26" fill="{MUSTARD}" {p.S}/>')
    c.tween(beam, tw - .9, 1.0, "rotate(0)", "rotate(-14.4)", "power2.inOut")


# "every refereeing decision becomes something more than a decision about football."
def decision(c, sh, t0, t1):
    bg(sh, "grass", horizon=700)
    tb = W(c, "becomes", t0)
    r = player(c, sh, "ref", 960, 1000, 1.5, 0, "rest", "flat", None, 0, t0, t1, 1)
    r.pose(t0 + .4, "holdup")
    hx, hy = hand_xy(960, 1000, 1.5, "holdup")
    c.item(sh, rect(-30, -44, 60, 88, MUSTARD, 5, 6), hx, hy - 40, 1, t0 + .5, "pop")
    for k, (lk, x, f) in enumerate(((GSP, 260, 1), (BJP, 560, 1), (FBP, 1380, -1), (TSP, 1680, -1))):
        q = char(c, sh, x, 1000, 1.2, lk, f, "rest", "flat", t0, t1, 5 + k)
        q.pose(tb - .2 + k * .15, "point" if f > 0 else "pointL").feel(tb - .2 + k * .15, "angry")


# "And in Turkey, the argument over who controls those decisions" / "has become almost as important as the competition itself."
def tug(c, sh, t0, t1):
    bg(sh, "wall")
    ta = W(c, "controls", t0)
    a = char(c, sh, 420, 1000, 1.45, GSP, 1, "point", "frown", t0, t1, 1)
    b = char(c, sh, 1500, 1000, 1.45, FBP, -1, "pointL", "frown", t0, t1, 2)
    a.feel(t0 + .2, "angry"); b.feel(t0 + .3, "angry")
    y = hand_xy(420, 1000, 1.45, "point")[1]
    x0 = hand_xy(420, 1000, 1.45, "point")[0]
    sh.add(f'<path d="M{x0} {y} H{1920 - x0}" stroke="{DARKWOOD}" stroke-width="16" stroke-linecap="round"/>')
    i = c.item(sh, f'<g transform="translate(-40 66)">{whistle(1.6)}</g>', 960, y, 1, None)
    for k in range(5):
        x = (-90, 90, -110, 70, 0)[k]
        px = (0, -90, 90, -110, 70)[k]
        move(c, i, ta - .4 + k * .75, .6, px, 0, x, 0)


# "The warning signs were there for years."
def warnings(c, sh, t0, t1):
    bg(sh)
    tw = W(c, "warning", t0)
    for k in range(3):
        s_ = f'<path d="M0 -190 L200 150 H-200 Z" fill="{MUSTARD}" {p.S} stroke-width="12" stroke-linejoin="round"/><g transform="translate(-6 60) scale(.72)">{whistle(1, WHITE)}</g>'
        c.item(sh, s_, 440 + k * 520, 560, 1, tw - .1 + k * .32, "drop")


# "In December 2023, Ankaragücü’s president, Faruk Koca,"
def ankara(c, sh, t0, t1):
    g = tr_map(c, sh)
    ta, tk = W(c, "Ankaragücü’s", t0), W(c, "Faruk", t0)
    x, y = g["points"]["ankara"]
    pin(c, sh, g, "ankara", ta - .1, RED, 1.2)
    printed(c, sh, t0 + .1, "DECEMBER 2023", 1560, 120, 46, "pill")
    printed(c, sh, ta + .1, "ANKARAGÜCÜ", x, y + 70, 54, "card")
    if PH("koca"):
        pic(c, sh, tk - .2, "koca", "Faruk Koca", 1540, 560, 400, 440, 3)
    else:
        printed(c, sh, tk - .1, "PRESIDENT: FARUK KOCA", x, y + 160, 42, "tag")


# "ran onto the pitch after a draw"
def onto_pitch(c, sh, t0, t1):
    PL.pitch(sh, True, "ANKARAGÜCÜ", AGB, cols=(AGB, AGY, WHITE, "#8FA6CE", "#E8D9A0"), hoard_at=(300, 1680))
    r = player(c, sh, "ref", 1330, 980, 1.35, -1, "rest", "flat", None, 0, t0, t1, 1)
    m = char(c, sh, 60, 1000, 1.35, dict(hair="side", hair_color="#5E5A55", **C.executive("navy", tie=AGY)), 1, "angry", "frown", t0, t1, 2)
    m.walk(t0 + .05, t1 - .15, 860)
    r.look_at(t0 + .5, -1, 0)
    r.feel(t0 + 1.2, "shocked")


# "and punched the referee, Halil Umut Meler."
def meler(c, sh, t0, t1):
    bg(sh, "cork")
    th = W(c, "Halil", t0)
    c.item(sh, rect(-330, -240, 660, 480, "#6FA36A", 6, 10) + f'<path d="M-330 110 H330" stroke="{WHITE}" stroke-width="10" opacity=".8"/><g transform="translate(30 20) rotate(24)">{whistle(1.5)}</g>', 520, 540, 1, None, rot=-3)
    pic(c, sh, th - .3, "meler", "Halil Umut Meler", 1330, 520, 540, 580, 3)


# "The federation suspended league football."
def suspended(c, sh, t0, t1):
    bg(sh)
    ts = W(c, "suspended", t0)
    c.item(sh, badge("superlig", 230), 960, 480, 1, None)
    c.item(sh, chain(480, 760, 1440, 760, 22) , 0, 0, 1, ts - .1, "fade")
    c.item(sh, padlock(1.5), 960, 760, 1, ts + .15, "drop", sfx="thud")
    printed(c, sh, ts + .4, "SUSPENDED", 960, 220, 56, "red")


# "Koca was later sentenced to three years and seven months in prison."
def sentenced(c, sh, t0, t1):
    bg(sh, "desk")
    ts, t3 = W(c, "sentenced", t0), W(c, "three", t0)
    sh.add(rect(330, 700, 420, 70, DARKWOOD, 6, 14))
    i = c.item(sh, gavel(1.6), 560, 610, 1, None)
    c.tween(i, ts - .3, .22, "translate(0 0) rotate(0)", "translate(0 -90) rotate(-14)", "power2.out")
    c.tween(i, ts - .05, .14, "translate(0 -90) rotate(-14)", "translate(0 0) rotate(0)", "power3.in")
    c.item(sh, rect(-400, -210, 800, 420, WHITE, 6, 8), 1370, 540, 1, t0 + .1, "pop", rot=2)
    pen(c, sh, t3 - .05, "3 years", 1370, 500, 150, RED, sfx="scribble", surface="cream")
    pen(c, sh, t3 + .75, "7 months", 1370, 660, 150, RED, surface="cream")


def _supercup(c, sh, t0, t1, walk=False):
    PL.pitch(sh, True, "SUPER CUP", RED, cols=(GSR, GSY, FBN, FBY, WHITE), hoard_at=(985,))
    fs = [player(c, sh, "fb", 190 + k * 185, 1000, .92, 1, "rest", "flat", str(k + 7), k, t0, t1, k) for k in range(4)]
    gs = [player(c, sh, "gs", 1290 + k * 215, 1000, 1.35, -1, "rest", "flat", str((9, 10, 4)[k]), k + 2, t0, t1, 9 + k) for k in range(3)]
    return fs, gs


# "In April 2024, Fenerbahçe fielded its under-19 side against Galatasaray in the Super Cup,"
def under19(c, sh, t0, t1):
    fs, gs = _supercup(c, sh, t0, t1)
    tu = W(c, "under-19", t0)
    printed(c, sh, tu, "UNDER-19 TEAM", 467, 500, 50, "pill")
    for k, f in enumerate(fs):
        f.look_at(tu + .1 * k, 1, -.5)
    gs[0].look_at(tu + .5, -1, .5); gs[1].look_at(tu + .6, -1, .5); gs[2].look_at(tu + .7, -1, .5)
    printed(c, sh, t0 + .2, "APRIL 2024", 960, 90, 44, "card")


# "then walked off shortly after kick-off in protest at the federation."
def walked_off(c, sh, t0, t1):
    fs, gs = _supercup(c, sh, t0, t1)
    for k, f in enumerate(fs):
        f.walk(t0 + .15 + k * .1, t1 - .2 + k * .05, -900 + k * 210)
    for k, q in enumerate(gs):
        q.pose(t0 + 1.7 + k * .2, "shrug").feel(t0 + 1.7 + k * .2, "worried")
    c.item(sh, p.football(34), 900, 960, 1, None)


# "And in February 2025, Galatasaray and Fenerbahçe, two clubs that agree on almost nothing,"
def backs(c, sh, t0, t1):
    bg(sh, "wall")
    ta = W(c, "agree", t0)
    a = char(c, sh, 720, 1000, 1.5, GSP, -1, "rest", "flat", t0, t1, 1)
    b = char(c, sh, 1200, 1000, 1.5, FBP, 1, "rest", "flat", t0, t1, 2)
    c.item(sh, crest("galatasaray", 170, True), 330, 380, 1, W(c, "Galatasaray", t0) - .1, "pop")
    c.item(sh, crest("fenerbahce", 170, True), 1590, 380, 1, W(c, "Fenerbahçe,", t0) - .1, "pop")
    a.pose(ta - .2, "cross").feel(ta - .2, "angry").look_at(ta, -1, 0)
    b.pose(ta - .1, "cross").feel(ta - .1, "angry").look_at(ta, 1, 0)


# "both asked for a foreign referee for their derby."
def both_ask(c, sh, t0, t1):
    bg(sh, "wall")
    tf = W(c, "foreign", t0)
    a = char(c, sh, 420, 1000, 1.45, GSP, 1, "rest", "flat", t0, t1, 1)
    b = char(c, sh, 1500, 1000, 1.45, FBP, -1, "rest", "flat", t0, t1, 2)
    c.item(sh, crest("tff", 250), 960, 330, 1, None)
    a.pose(t0 + .2, "point"); b.pose(t0 + .3, "pointL")
    for k, x in enumerate((760, 1160)):
        c.item(sh, envelope(240, 156, f'<g transform="translate(8 34) scale(.5)">{whistle()}</g>'), x, 640, 1, tf - .3 + k * .2, "pop", rot=(-4, 4)[k])


# "The federation brought in Slovenia’s Slavko Vinčić,"
def vincic(c, sh, t0, t1):
    g = eu_map(c, sh, {"Turkey": TR_FILL, "Slovenia": "#9DB07C"}, [("ljubljana", "istanbul")], ((0, 33.5), (44, 50)))
    route(c, sh, g, "ljubljana-istanbul", W(c, "Slovenia’s", t0) - .1, 1.2)
    x, y = g["points"]["ljubljana"]
    c.item(sh, f'<circle r="16" fill="{INK}"/>', x, y, 1, None)
    fly(c, sh, g, "ljubljana-istanbul", W(c, "Slovenia’s", t0) + .1, 1.4, whistle(1), .55)
    pic(c, sh, W(c, "Slavko", t0) - .25, "vincic", "Slavko Vinčić", 360, 660, 460, 460, -3)


# "who had refereed the previous season’s Champions League final."
def ucl_final(c, sh, t0, t1):
    bg(sh, "cork")
    pic(c, sh, t0, "vincic", "Slavko Vinčić", 620, 540, 640, 600, -3)
    c.item(sh, badge("ucl", 230), 1390, 460, 1, W(c, "Champions", t0) - .2, "pop")
    printed(c, sh, W(c, "final.", t0) - .3, "THE FINAL", 1390, 690, 56, "tag")


def _belt(sh):
    bg(sh, "wall")
    sh.add(rect(-20, 900, 1960, 60, "#4E5D62", 6) + "".join(f'<circle cx="{60 + k * 150}" cy="930" r="18" fill="{WHITE}" {p.S} stroke-width="4"/>' for k in range(13)) + rect(-20, 960, 1960, 130, "#7F8D92", 5))
    sh.add(rect(660, 110, 600, 120, INK, 6, 12) + T("ARRIVALS", 960, 192, 66, MUSTARD))


# "Turkish football had grown used to importing footballers and managers."
def importing(c, sh, t0, t1):
    _belt(sh)
    items = [player(c, sh, "plain", 0, 900, 1.15, 1, "rest", "smile", "9", 1, t0, t1, 1), char(c, sh, 0, 900, 1.15, dict(hair="side", hair_color="#B9B4A8", **C.executive("black", tie=None)), 1, "rest", "smile", t0, t1, 2),
             player(c, sh, "plain", 0, 900, 1.15, 1, "rest", "smile", "10", 2, t0, t1, 3)]
    for k, ch in enumerate(items):
        ch.st["pos"] = (-160 - k * 420, 900, 1.15)
        ch.move(t0, t1 - t0 - .1, x=1520 - k * 480, ease="none")


# "Now its two biggest rivals agreed it should import the referee as well."
def import_ref(c, sh, t0, t1):
    _belt(sh)
    r = player(c, sh, "ref", 0, 900, 1.3, 1, "rest", "smile", None, 0, t0, t1, 5)
    r.st["pos"] = (-160, 900, 1.3)
    r.move(t0, 2.2, x=960, ease="power1.out")
    for k, (n, x) in enumerate((("galatasaray", 390), ("fenerbahce", 1530))):
        c.item(sh, crest(n, 200, True), x, 480, 1, W(c, "rivals", t0) - .2 + k * .2, "pop")
    r.pose(W(c, "referee", t0) - .2, "wave").wave(W(c, "referee", t0), 3)
