"""Part 4: the sponsor's side, Lagos, and what the first season would add up to."""
from bench import *
from places import umbrella_stall, danfo


# "And then there’s commercial income, which takes us back to Adidas."
def back_adidas(c, sh, t0, t1):
    bg(sh)
    ta = W(c, "back to", t0)
    c.item(sh, shirt(RED, f'<g transform="translate(-24 -34)">{X.logo(L("adidas"), 0, 0, 26)}</g><g transform="translate(26 -34)">{crest("manutd", 36)}</g>', 3.6), 640, 560, 1, t0 + .1, "pop")
    c.item(sh, crest("adidas", 230, True), 1350, 430, 1, ta, "pop")
    pen(c, sh, W(c, "commercial", t0), "commercial", 1350, 860, 160)


# "On paper, that deal averages £90 million a year."
def ninety_avg(c, sh, t0, t1):
    bg(sh, "desk")
    cheque(c, sh, t0 + .1, "MAN UNITED", "90 million", 960, 470, 1.25, "average, per year", "ADIDAS", W(c, "£90", t0) - .1, how="up")
    pen(c, sh, W(c, "On paper,", t0) + .1, "on paper", 960, 940, 130, CREAM)


# "But on Quinn’s reading of the club’s filings," / "£90 million in a Champions League season" / "£80 million without one." / "Outside the Premier League … £40 million."
def three_bars(c, sh, t0, t1):
    bg(sh)
    sh.add(rect(260, 850, 1400, 12, INK, 0, 6))
    vals = (("£90", 90, "ucl", SKY), ("£80", 80, "premierleague", MUSTARD), ("£40", 40, "efl", BRICK))
    pen(c, sh, t0 + .3, "Quinn’s reading", 960, 150, 110)
    for k, (w, v, lg, col) in enumerate(vals):
        x = 480 + k * 480
        tv_ = W(c, w, t0)
        c.item(sh, badge(lg, 96), x, 950, 1, t0 + .8 + k * .15, "pop")
        c.item(sh, rect(-130, -v * 5.4, 260, v * 5.4, col, 6, 6), x, 850, 1, tv_ - .35, "up")
        pen(c, sh, tv_ - .1, f"£{v}m", x, 850 - v * 5.4 - 40, 150, RED if k == 2 else INK, sfx="scribble" if k != 1 else None)


# "Here’s the thing about sponsors."
def about_sponsors(c, sh, t0, t1):
    bg(sh, "wall")
    h = char(c, sh, 620, 1000, 1.45, HOST, 1, "rest", "smile", t0, t1, 1)
    ts = W(c, "sponsors.", t0)
    a = char(c, sh, 1330, 1000, 1.45, ADI, -1, "hips", "flat", t0, t1, 2)
    h.pose(t0 + .2, "present").look_at(ts - .3, .8, 0)
    a.pose(ts - .2, "rest").feel(ts, "smirk") if False else a.nod(ts, 1)
    c.item(sh, crest("adidas", 170, True), 975, 270, 1, ts - .1, "pop")


# "A United supporter in Lagos" : the map, a dotted line Manchester → Lagos
def lagos_map(c, sh, t0, t1):
    g = world_map(c, sh, {"United Kingdom": RED, "Nigeria": MONEY}, [("manchester", "lagos")], box=((-42, 64), (50, -3)), rotate=0, pad=30)
    tl = W(c, "Lagos", t0)
    x, y = g["points"]["manchester"]
    c.item(sh, crest("manutd", 110, True), x, y, 1, None)
    route(c, sh, g, "manchester-lagos", t0 + .15, max(.4, tl - t0 - .1), RED, 10)
    lx, ly = pin(c, sh, g, "lagos", tl - .45)
    pen(c, sh, tl - .1, "Lagos", lx - 330, ly + 90, 170)


# "probably isn’t going to throw away his United shirt because the club got relegated."
def lagos(c, sh, t0, t1):
    """The one bright street of the film: kept to a yellow bus, an umbrella stall and the supporter."""
    sh.surface = "#F3D9A4"
    sh.add(Y.sky_ground(sky="#F3D9A4", ground="#D9A86C", horizon=800))
    sh.add('<circle cx="1700" cy="230" r="96" fill="#F7E7BC"/>')
    sh.add(f'<g transform="translate(420 830)">{danfo(1.2)}</g>')
    sh.add(f'<g transform="translate(1530 960)">{umbrella_stall(RED, MUSTARD)}</g>')
    tt, tc = W(c, "throw away", t0), W(c, "because", t0)
    f = char(c, sh, 960, 1010, 1.5, LAGOS_FAN, 0, "rest", "smile", t0, t1, 3)
    f.shake_head(tt - .1).pose(tc - .5, "celebrate").feel(tc - .5, "happy")
    c.item(sh, crest("manutd", 46), 988, 700, 1, None) if False else None
    pen(c, sh, tt - .2, "keeps the shirt", 900, 240, 150)


# "But a sponsor is buying something very different from what that supporter is buying."
def two_buyers(c, sh, t0, t1):
    bg(sh)
    td, ts = W(c, "very different", t0), W(c, "that supporter", t0)
    sh.add(f'<line x1="960" y1="150" x2="960" y2="930" stroke="{INK}" stroke-width="6" stroke-dasharray="4 20" stroke-linecap="round"/>')
    c.item(sh, crest("adidas", 130, True), 480, 220, 1, t0 + .1, "pop")
    c.item(sh, person_bg(0, 0, 1.7, RED, "#8A5A3A", "#22282C"), 1440, 370, 1, ts - .2, "pop")
    c.item(sh, f'<g transform="scale(1.25)">{tv(300, 190, "".join(person_bg(x, 84, .62, col, sk, hr) for x, col, sk, hr in ((-90, RED, None, "#5A4632"), (0, INK2, "#B98A62", "#22282C"), (90, MUSTARD, None, "#8A6A3A"))))}</g>', 480, 600, 1, td - .1, "pop")
    c.item(sh, shirt(RED, f'<g transform="translate(26 -34)">{crest("manutd", 36)}</g>', 1.5), 1440, 610, 1, ts + .15, "pop")
    pen(c, sh, td + .3, "eyes on it", 480, 960, 130)
    pen(c, sh, ts + .5, "a shirt", 1440, 900, 130)


# "A sponsor is buying exposure."
def exposure_map(c, sh, t0, t1):
    cs = ("new_york", "la", "sao", "lagos", "mumbai", "tokyo", "singapore", "sydney")
    g = world_map(c, sh, {"United Kingdom": RED}, ())
    te = W(c, "exposure.", t0)
    for k, ct in enumerate(cs):
        x, y = g["points"][ct]
        c.item(sh, f'<g transform="scale(.3)">{tv(420, 250, f"<g transform=\"scale(2.2)\">{X.logo(L("adidas"), 0, 0, 80)}</g>", WHITE)}</g>', max(110, min(1810, x)), min(960, max(110, y)), 1, t0 + .1 + k * .07, "pop")
    pen(c, sh, te - .15, "exposure", 1370, 940, 130, INK, sfx="scribble")


# "And exposure on a Champions League night at Old Trafford is worth a lot more"
def big_night(c, sh, t0, t1):
    bg(sh, "night")
    sh.add(rect(0, 880, 1920, 200, "#3F6E57", 0))
    sh.add(f'<g transform="translate(960 880)">{stadium_ot(1000)}</g>')
    c.item(sh, badge("ucl", 150), 330, 270, 1, W(c, "Champions", t0) - .1, "pop")
    pen(c, sh, W(c, "a lot more", t0), "worth more", 1420, 240, 150, CREAM)


# "than exposure on a wet Saturday in the Championship."
def wet_saturday(c, sh, t0, t1):
    bg(sh, "grey")
    tw = W(c, "wet", t0)
    sh.add(f'<g transform="translate(960 860)">{rect(-420, -150, 840, 150, "#D9D3BF", 6)}<path d="M-460 -150 L-420 -250 L420 -250 L460 -150 Z" fill="#7F8F90" {p.S}/>' + "".join(rect(-380 + k * 130, -110, 70, 110, "#A9B0A4", 4) for k in range(6)) + "</g>")
    for x, col in ((560, "#4A5A6A"), (980, RED), (1310, "#6B7A5E")):
        sh.add(person_bg(x, 1000, 1.0, col) + f'<path d="M{x - 130} 850 Q{x} 720 {x + 130} 850 Z" fill="{col}" {p.S}/>')
    c.item(sh, badge("efl", 170), 330, 270, 1, t0 + .1, "pop")
    rain(c, sh, t0, t1, 34)
    pen(c, sh, tw, "worth less", 1420, 280, 150, RED)


# "So what does it all add up to?"
def add_up(c, sh, t0, t1):
    bg(sh)
    for k, (svg, x) in enumerate(((f'<g transform="scale(.62)">{tv(420, 250, pitch_tv(420, 250))}</g>', 330), (ticket("", 280, 150, MUSTARD, f'<g transform="translate(-30 0)">{crest("manutd", 74)}</g>'), 840), (shirt(RED, "", 1.2), 1330))):
        c.item(sh, svg, x, 470, 1, t0 + .05 + k * .15, "pop")
    pen(c, sh, t0 + .2, "+", 590, 510, 190)
    pen(c, sh, t0 + .4, "+", 1090, 510, 190, pencil=False)
    pen(c, sh, W(c, "add up", t0), "= ?", 1650, 520, 210, RED)


# "In Quinn’s model of a hypothetical first season in the Championship," / "United’s revenue falls to around £392 million."
def rev_fall(c, sh, t0, t1):
    bg(sh)
    tf, t3 = W(c, "falls to", t0), W(c, "£392", t0)
    sh.add(rect(330, 880, 1260, 12, INK, 0, 6))
    c.item(sh, crest("manutd", 130, True), 220, 200, 1, None)
    c.item(sh, rect(-170, -610, 340, 610, MONEY, 6, 6), 660, 880, 1, t0 + .15, "up")
    pen(c, sh, t0 + .7, "£677.6m", 660, 235, 130)
    c.item(sh, badge("efl", 150), 1240, 330, 1, W(c, "Championship,", t0) - .3, "pop")
    c.item(sh, rect(-170, -353, 340, 353, BRICK, 6, 6), 1240, 880, 1, tf, "up")
    pen(c, sh, t3 - .1, "£392m", 1620, 660, 180, RED, sfx="scribble")
    pen(c, sh, W(c, "first season", t0), "first season down", 1300, 1000, 110)


# "That’s a scenario, not a forecast."
def scenario(c, sh, t0, t1):
    bg(sh, "wall")
    h = char(c, sh, 520, 1000, 1.45, HOST, 1, "rest", "smile", t0, t1, 4)
    tn = W(c, "not a forecast.", t0)
    h.pose(t0 + .2, "holdup").feel(tn, "flat") if False else h.pose(t0 + .2, "holdup")
    pen(c, sh, t0 + .1, "a scenario,", 1280, 420, 170)
    pen(c, sh, tn - .1, "not a forecast", 1280, 620, 170, RED)


# "But it’s roughly £286 million less than the club earned in the year to June 2026."
def minus286(c, sh, t0, t1):
    bg(sh, "desk")
    t2 = W(c, "£286", t0)
    ids = []
    for k in range(12):
        ids.append(c.item(sh, notes_stack(5, 190), 390 + (k % 4) * 260, 420 + (k // 4) * 200, 1, None))
    for q, k in enumerate((11, 10, 9, 8, 7)):
        a = t2 - .3 + q * .12
        c.tween(ids[k], a, .5, "translate(0 0) scale(1)", "translate(1900 -80) scale(1)", "power2.in")
    c.sfx_at(t2 - .2, "whoosh")
    pen(c, sh, t2 + .3, "−£286m", 1520, 760, 200, CREAM, sfx="scribble")
    c.item(sh, p.calendar("JUNE 2026", "", 300, 270, RED) + f'<g transform="translate(0 34)">{crest("manutd", 110)}</g>', 1640, 380, 1, W(c, "earned", t0), "drop")


# "Now, losing nearly £300 million would be bad enough."
def bad_enough(c, sh, t0, t1):
    bg(sh, "wall")
    u = char(c, sh, 520, 1000, 1.45, CHIEF, 1, "rest", "worried" if False else "flat", t0, t1, 5)
    b = char(c, sh, 1400, 1000, 1.45, CFO, -1, "rest", "flat", t0, t1, 6)
    tb = W(c, "bad enough.", t0)
    sh.add(desk(960, 740, 420, DARKWOOD, "#A97F55"))
    for k in range(3):
        c.item(sh, coin(34), 880 + k * 80, 706, 1, None)
    u.look_at(t0, .7, .5).feel(t0 + .3, "sad").pose(tb - .2, "facepalm")
    b.look_at(t0, .7, .5).feel(t0 + .5, "sad").pose(tb, "shrug")


# "But most businesses facing a drop like that would do the obvious thing," / "which is cut their costs."
def cut_costs(c, sh, t0, t1):
    bg(sh, "desk")
    tc = W(c, "cut their", t0)
    s_, ys = big_sheet(460, 820, 9, "COSTS")
    a = c.uid("cx")
    halves_y = 40
    k = c.uid("cy")
    sh.defs.append(f'<clipPath id="{k}a"><rect x="-300" y="-500" width="600" height="{500 + halves_y}"/></clipPath><clipPath id="{k}b"><rect x="-300" y="{halves_y}" width="600" height="600"/></clipPath>')
    sh.add(f'<g transform="translate(700 520)"><g clip-path="url(#{k}a)">{s_}</g><g id="{a}" data-bleed="1" transform="translate(0 0) rotate(0)"><g clip-path="url(#{k}b)">{s_}</g></g></g>')
    c.tw(f'tl.fromTo("#{a}",{{attr:{{transform:"translate(0 0) rotate(0)"}}}},{{attr:{{transform:"translate(40 760) rotate(10)"}},duration:.8,ease:"power2.in",immediateRender:false}},{tc + .4:.3f});')
    s = c.item(sh, scissors(1.6), 270, 560, 1, W(c, "obvious", t0) - .3, "left")
    c.tween(s, tc - .1, .5, "translate(0 0) scale(1)", "translate(420 0) scale(1)")
    c.sfx_at(tc + .1, "whoosh")
    c.mark(tc)
    c.hide(s, tc + .55, .25)
    c.item(sh, rect(-230, -3, 460, 6, INK, 0), 700, 560, 1, tc + .4, "fade")
    pen(c, sh, tc, "cut costs", 1370, 500, 190, CREAM)


# "And that’s where United’s problem gets a lot more interesting."
def chained(c, sh, t0, t1):
    bg(sh, "desk")
    tp, ti = W(c, "problem", t0), W(c, "interesting.", t0)
    s_, _ = big_sheet(460, 820, 9, "CONTRACTS")
    c.item(sh, s_, 700, 520, 1, None)
    for k, y in enumerate((-60, 120)):
        c.item(sh, "".join(f'<ellipse cx="{x}" cy="{(q % 2) * 6}" rx="34" ry="{20 if q % 2 else 13}" fill="none" stroke="#66757A" stroke-width="13"/>' for q, x in enumerate(range(-250, 251, 50))), 700, 520 + y, 1, tp - .2 + k * .15, "left")
    c.item(sh, rect(-62, -44, 124, 104, MUSTARD, 6, 12) + f'<path d="M-36 -44 V-80 Q0 -124 36 -80 V-44" fill="none" stroke="#66757A" stroke-width="16"/><circle r="13" cy="4" fill="{INK}"/>', 700, 560, 1, tp + .2, "drop")
    s = c.item(sh, scissors(1.6), 270, 560, 1, None)
    c.tween(s, t0 + .2, .35, "translate(0 0) scale(1)", "translate(60 0) scale(1)")
    c.tween(s, tp + .2, .5, "translate(60 0) scale(1)", "translate(-90 60) scale(1)")
    pen(c, sh, ti - .5, "can’t cut these", 1440, 480, 124, CREAM)
