"""Ep. 7 v3: the Serie A / Bundesliga benchmark kit (owner, 2026-12-24). Clean backgrounds with one idea on them, the
pencil writing on the narrator's word, real maps. Every scene module starts with `from bench import *`."""
from common import *  # noqa: F401,F403
from channels.paper_explainer.geo import project

LAND, SEA_LINE = "#E4D8B8", INK2
UK_FILL, SOFT_BLUE = MONEY, "#BFD6DA"


def rect(x, y, w, h, fill, sw=5, rx=0, op=None):
    st = f'{p.S} stroke-width="{sw}"' if sw else ""
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" {st}{f" opacity=\"{op}\"" if op else ""}/>'


def bg(sh, kind="paper", **kw):
    """One quiet surface: paper | desk | cork | wall | sky | night | grey (a wet afternoon) | grass (sky over a plain pitch)."""
    sh.surface = {"sky": "sky", "paper": "paper", "wall": "wall", "desk": "wood", "cork": "cork", "night": "night", "grey": "#B9C4C4", "grass": "sky"}[kind]
    if kind == "sky":
        sh.add(Y.sky_ground(**kw))
    elif kind == "wall":
        sh.add(f'<rect x="0" y="0" width="1920" height="1080" fill="{X.WALL}"/><rect x="0" y="800" width="1920" height="280" fill="{X.FLOOR}"/>'
               f'<line x1="0" y1="800" x2="1920" y2="800" {p.S} stroke-width="5"/>')
    elif kind == "desk":
        sh.add(Y.desk_top())
    elif kind == "cork":
        sh.add(Y.cork_board())
    elif kind == "night":
        sh.add(Y.night_sky())
    elif kind == "grey":
        sh.add(Y.sky_ground(sky="#B9C4C4", ground="#8FA07C", horizon=860))
    elif kind == "grass":
        sh.add(Y.sky_ground(ground="#8DB183", horizon=kw.get("horizon", 760)))


def pen(c, sh, t, txt, x, y, size=100, col=INK, anchor="middle", sfx=None, **kw):
    """The red-blue pencil writes `txt` around (x, y) on the narrator's word."""
    return c.handwrite(sh, t, txt, x, y, size, col, anchor=anchor, sfx=sfx, **kw)


def printed(c, sh, t, txt, x, y, size=44, style="tag", col=INK, rot=0):
    """PRINTED text, the channel's normal lettering: a name, a place, a chart heading, a term, a qualifier, or what a
    pencilled figure means. style: tag (teal) | card (white) | pill (mustard) | red | plain. (x, y) = centre."""
    return c.text(sh, t, txt, x, y, size, col, style, rot=rot)


def stroke(c, sh, t, d, dur=.5, col=BRICK, w=9, L=2600, op=None):
    """A pencil line that draws itself (rings, arrows, brackets)."""
    i = c.uid("st")
    sh.add(f'<path id="{i}" d="{d}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="{L}" stroke-dashoffset="{L}"'
           + (f' opacity="{op}"' if op else "") + "/>")
    if t <= sh.t0 + .02:
        c.tw(f'tl.set("#{i}",{{attr:{{"stroke-dashoffset":0}}}},{sh.t0:.3f});')
    else:
        c.draw_on(f"#{i}", t, dur, L)
    return i


def ring(c, sh, t, x, y, rx, ry, col=BRICK, w=9, dur=.55):
    d = f"M{x - rx * .8:.0f} {y - ry * .72:.0f} C{x - rx * .1:.0f} {y - ry * 1.35:.0f} {x + rx * 1.15:.0f} {y - ry * 1.0:.0f} {x + rx:.0f} {y + ry * .1:.0f} C{x + rx * .85:.0f} {y + ry * 1.2:.0f} {x - rx * .95:.0f} {y + ry * 1.25:.0f} {x - rx:.0f} {y:.0f} C{x - rx * 1.02:.0f} {y - ry * .6:.0f} {x - rx * .4:.0f} {y - ry * 1.05:.0f} {x + rx * .15:.0f} {y - ry * 1.12:.0f}"
    return stroke(c, sh, t, d, dur, col, w, 2 * math.pi * max(rx, ry) * 1.3)


def arrow(c, sh, t, x0, y0, x1, y1, col=INK, bend=0, w=10, dur=.45):
    a = math.atan2(y1 - y0, x1 - x0)
    mx, my = (x0 + x1) / 2 - bend * math.sin(a), (y0 + y1) / 2 + bend * math.cos(a)
    b = math.atan2(y1 - my, x1 - mx)
    L_ = math.hypot(x1 - x0, y1 - y0) * 1.3 + abs(bend)
    stroke(c, sh, t, f"M{x0:.0f} {y0:.0f} Q{mx:.0f} {my:.0f} {x1:.0f} {y1:.0f}", dur, col, w, L_)
    h = 34
    stroke(c, sh, t + dur * .85, "M" + " L".join(f"{x1 - h * math.cos(b + k):.0f} {y1 - h * math.sin(b + k):.0f}" if k else f"{x1:.0f} {y1:.0f}" for k in (.55, 0, -.55)), .15, col, w, 90)


# ---------------------------------------------------------------- props (origin = centre unless noted)
def cheque(c, sh, t, payee, amount, x=960, y=500, s=1.05, memo="", header="", write_t=None, how="up", col=INK):
    """A cheque on the table; the pencil writes the amount into its box."""
    c.item(sh, X.cheque(payee, 1100, 440, memo, header, cur="£"), x, y, s, t, how)
    bx = (x + 262 * s, y - 118 * s, x + 496 * s, y - 42 * s)
    if write_t is not None:
        pen(c, sh, write_t, amount, bx[0], y - 60 * s, 62 * s, col, anchor="start", box=bx, surface="cream", d=.8, sfx="scribble")


def note(w=640, h=290, inner="", col="#86B07F"):
    """One big banknote."""
    return (rect(-w / 2 + 12, -h / 2 + 14, w, h, INK, 0, 14, .14) + rect(-w / 2, -h / 2, w, h, col, 6, 14) + f'<rect x="{-w / 2 + 20}" y="{-h / 2 + 20}" width="{w - 40}" height="{h - 40}" rx="8" fill="none" stroke="{CREAM}" stroke-width="4"/>'
            + f'<circle r="{h * .33:.0f}" fill="{CREAM}" {p.S} stroke-width="5"/>' + (inner or T("£", 0, h * .15, h * .42)) + T("£", -w / 2 + 62, -h / 2 + 78, 50, CREAM) + T("£", w / 2 - 62, h / 2 - 40, 50, CREAM))


def halves(c, sh, x, y, w, h, svg, t, gap=70, drop=900, d=.7, rot=14):
    """Cut a picture down the middle at t: the right half falls out of the frame."""
    a, b, k = c.uid("ha"), c.uid("hb"), c.uid("hc")
    sh.defs.append(f'<clipPath id="{k}l"><rect x="{-w}" y="{-h}" width="{w}" height="{2 * h}"/></clipPath><clipPath id="{k}r"><rect x="0" y="{-h}" width="{w}" height="{2 * h}"/></clipPath>')
    sh.add(f'<g transform="translate({x} {y})"><g id="{a}" transform="translate(0 0) scale(1)"><g clip-path="url(#{k}l)">{svg}</g><line x1="0" y1="{-h / 2}" x2="0" y2="{h / 2}" {p.S}/></g><g id="{b}" data-bleed="1" transform="translate(0 0) rotate(0)"><g clip-path="url(#{k}r)">{svg}</g></g></g>')
    c.tw(f'tl.fromTo("#{b}",{{attr:{{transform:"translate(0 0) rotate(0)"}}}},{{attr:{{transform:"translate({gap} {drop}) rotate({rot})"}},duration:{d},ease:"power2.in",immediateRender:false}},{t:.3f});')
    c.mark(t)
    return a, b


def scissors(s=1.0):
    return (f'<g transform="scale({s})"><path d="M-10 0 L150 -44 L168 -30 L20 14 Z" fill="#AEB9BC" {p.S} stroke-width="5"/><path d="M-10 0 L150 44 L168 30 L20 -14 Z" fill="#C6CFD1" {p.S} stroke-width="5"/>'
            f'<circle cx="-46" cy="34" r="32" fill="none" stroke="{RED}" stroke-width="17"/><circle cx="-46" cy="-34" r="32" fill="none" stroke="{RED}" stroke-width="17"/><circle r="8" fill="{INK}"/></g>')


def envelope(w=360, h=230, inner="", col=WHITE, flap=True):
    return (rect(-w / 2, -h / 2, w, h, col, 6, 8) + (f'<path d="M{-w / 2} {-h / 2 + 4} L0 {h * .1} L{w / 2} {-h / 2 + 4}" fill="none" {p.S} stroke-width="5"/>' if flap else "") + inner)


def stamp(txt, col=BRICK, size=64):
    w = len(txt) * size * .7 + 60
    return (f'<g opacity=".92"><rect x="{-w / 2:.0f}" y="{-size * .85:.0f}" width="{w:.0f}" height="{size * 1.7:.0f}" rx="14" fill="none" stroke="{col}" stroke-width="10"/>' + T(txt, 0, size * .36, size, col) + "</g>")


def shield(col, w=130):
    return (f'<path d="M{-w / 2} {-w / 2} L{w / 2} {-w / 2} L{w / 2} 0 Q{w / 2} {w * .45} 0 {w * .6} Q{-w / 2} {w * .45} {-w / 2} 0 Z" fill="{col}" {p.S} stroke-width="5"/>')


def badge(name, h=110):
    f = L(name)
    a = X._aspect(f)
    hh = min(h, h * 2.4 / a)
    w = a * hh + 50
    return rect(-w / 2, -h / 2 - 14, w, h + 28, WHITE, 5, 16) + X.logo(f, 0, 0, hh)


def ticket(top, w=520, h=240, col=MUSTARD, inner=""):
    return (rect(-w / 2 + 10, -h / 2 + 12, w, h, INK, 0, 18, .13) + rect(-w / 2, -h / 2, w, h, col, 6, 18)
            + f'<line x1="{w / 2 - min(110, w * .24):.0f}" y1="{-h / 2}" x2="{w / 2 - min(110, w * .24):.0f}" y2="{h / 2}" stroke="{INK}" stroke-width="5" stroke-dasharray="14 12"/>'
            + (T(top, -55, -h / 2 + 58, min(38, (w - 170) / (.68 * len(top)))) if top else "") + inner)


def pie(c, sh, x, y, r, fracs, cols, times, sep=None):
    """A pie whose slices arrive one by one. Returns the item ids."""
    a, ids = -math.pi / 2, []
    for k, (f, col) in enumerate(zip(fracs, cols)):
        b = a + f * 2 * math.pi
        d = f"M0 0 L{r * math.cos(a):.1f} {r * math.sin(a):.1f} A{r} {r} 0 {int(f > .5)} 1 {r * math.cos(b):.1f} {r * math.sin(b):.1f} Z"
        ids.append(c.item(sh, f'<path d="{d}" fill="{col}" {p.S} stroke-width="6"/>', x, y, 1, times[k], "grow"))
        a = b
    return ids


def tv(w=460, h=270, inner="", screen="#CFE0DC", stand=True):
    return ((f'<path d="M-60 {h / 2 + 14} L-84 {h / 2 + 56} L84 {h / 2 + 56} L60 {h / 2 + 14} Z" fill="{BLACK}" {p.S} stroke-width="5"/>' if stand else "")
            + rect(-w / 2 - 16, -h / 2 - 16, w + 32, h + 32, BLACK, 6, 14) + rect(-w / 2, -h / 2, w, h, screen, 0, 6) + inner)


def pitch_tv(w=460, h=270):
    return (rect(-w / 2, -h / 2, w, h, "#7FB07A", 0, 6) + f'<line x1="0" y1="{-h / 2}" x2="0" y2="{h / 2}" stroke="{WHITE}" stroke-width="5"/><circle r="{h * .2:.0f}" fill="none" stroke="{WHITE}" stroke-width="5"/>')


def shirt(col=RED, inner="", s=1.0, trim=WHITE):
    return (f'<g transform="scale({s})"><path d="M-50 -90 L-24 -102 Q0 -84 24 -102 L50 -90 L96 -44 L62 -14 L52 -26 L52 100 L-52 100 L-52 -26 L-62 -14 L-96 -44 Z" fill="{col}" {p.S}/>'
            f'<path d="M-24 -102 Q0 -84 24 -102 Q0 -72 -24 -102 Z" fill="{trim}" {p.S} stroke-width="4"/>{inner}</g>')


def book(title="", w=420, h=520, col=INK2, logo_=""):
    return rect(-w / 2 + 14, -h / 2 + 16, w, h, INK, 0, 12, .15) + rect(-w / 2, -h / 2, w, h, col, 6, 12) + rect(-w / 2, -h / 2, 40, h, INK, 0, 12, .25) + (logo_ or "") + (T(title, 14, h * .32, min(46, (w - 90) / (.68 * max(1, len(title)))), WHITE) if title else "")


def big_sheet(w=620, h=760, lines=9, title="", foot=""):
    """A contract page on the desk; returns (svg, [y of each line])."""
    top = -h / 2 + (150 if title else 80)
    ys = [top + k * (h - (230 if title else 150) - (90 if foot else 0)) / max(1, lines - 1) for k in range(lines)]
    o = rect(-w / 2 + 14, -h / 2 + 16, w, h, INK, 0, 10, .15) + rect(-w / 2, -h / 2, w, h, WHITE, 6, 10) + (T(title, 0, -h / 2 + 84, min(48, (w - 90) / (.68 * len(title)))) if title else "") + (T(foot, 0, h / 2 - 50, 50) if foot else "")
    o += "".join(rect(-w * .4, y - 8, w * (.8 if k % 3 < 2 else .5), 16, INK2, 0, 8, .32) for k, y in enumerate(ys))
    return o, ys


def step(x, top, w, h, col=CREAM, txt="", size=40):
    return rect(x - w / 2, top, w, h, col, 6) + (T(txt, x, top + 66, size) if txt else "")


def bank_front(s=1.0, name="BANK"):
    return (f'<g transform="scale({s})">' + f'<path d="M-250 -300 L0 -420 L250 -300 Z" fill="{WHITE}" {p.S}/>' + rect(-250, -300, 500, 54, WHITE, 6) + T(name, 0, -258, 40)
            + "".join(rect(x, -246, 46, 206, CREAM, 5) for x in (-220, -110, 0 - 23, 64, 174)) + rect(-270, -40, 540, 40, WHITE, 6) + "</g>")


def stadium_ot(w=760):
    """The home ground in the channel's line style, red roof."""
    return p.stadium(w, roof=RED)


def house(s=1.0, col="#DABBA3", door_=RED):
    return f'<g transform="scale({s})">' + rect(-110, -210, 220, 210, col, 5) + f'<path d="M-130 -210 L0 -300 L130 -210 Z" fill="#8A7A6E" {p.S} stroke-width="5"/>' + rect(-84, -170, 60, 66, SOFT_BLUE, 4) + rect(24, -170, 60, 66, SOFT_BLUE, 4) + rect(-26, -92, 52, 92, door_, 4) + "</g>"


# ---------------------------------------------------------------- maps (geo.py: real coastlines)
CITY = {"manchester": (-2.29, 53.46), "london": (-0.11, 51.55), "wembley": (-0.28, 51.556), "leeds": (-1.55, 53.80), "southampton": (-1.40, 50.91), "birmingham": (-1.87, 52.48),
        "norwich": (1.30, 52.63), "liverpool": (-2.96, 53.43), "newcastle": (-1.62, 54.97), "bristol": (-2.6, 51.45), "madrid": (-3.7, 40.42), "barcelona": (2.12, 41.38), "paris": (2.25, 48.84), "munich": (11.62, 48.22),
        "milan": (9.12, 45.48), "turin": (7.64, 45.11), "lisbon": (-9.18, 38.75), "amsterdam": (4.94, 52.31), "dortmund": (7.45, 51.49), "rome": (12.45, 41.93), "naples": (14.19, 40.83), "lyon": (4.98, 45.77), "marseille": (5.4, 43.27),
        "copenhagen": (12.57, 55.70), "vienna": (16.4, 48.2), "brussels": (4.33, 50.83), "lagos": (3.38, 6.52), "new_york": (-74.0, 40.7), "florida": (-82.5, 27.98), "la": (-118.2, 34.05), "tokyo": (139.7, 35.7), "sydney": (151.2, -33.9),
        "mumbai": (72.9, 19.1), "singapore": (103.8, 1.35), "dubai": (55.3, 25.2), "shanghai": (121.5, 31.2), "sao": (-46.6, -23.5), "cape": (18.4, -33.9), "oslo": (10.75, 59.91), "seoul": (127.0, 37.55), "nairobi": (36.8, -1.3), "mexico": (-99.1, 19.4), "toronto": (-79.4, 43.7), "dublin": (-6.26, 53.35), "bangkok": (100.5, 13.75)}
EUROPE = ["United Kingdom", "Ireland", "France", "Spain", "Portugal", "Italy", "Germany", "Netherlands", "Belgium", "Luxembourg", "Switzerland", "Austria", "Poland", "Czechia", "Denmark", "Slovakia", "Hungary", "Slovenia", "Croatia",
          "Bosnia and Herz.", "Serbia", "Montenegro", "Albania", "Greece", "Macedonia", "Bulgaria", "Romania", "Norway", "Sweden", "Kosovo", "Moldova", "Ukraine", "Belarus", "Lithuania", "Latvia", "Estonia", "Finland", "Morocco", "Algeria", "Tunisia"]


def _arcs(pairs):
    return {f"{a}-{b}": [list(CITY[a]), list(CITY[b])] for a, b in pairs}


def uk_map(c, sh, pairs=(), dx=-190, pad=60, box=((-5.8, 50.0), (1.9, 55.3)), fill=UK_FILL):
    """Great Britain cropped by the frame, Ireland in sand; the sea to the east stays empty for the pencil."""
    sh.surface = "paper"
    g = project({"projection": "mercator", "fit": {"points": [list(q) for q in box], "pad": pad, "dx": dx}, "countries": ["United Kingdom", "Ireland"],
                 "points": {k: list(v) for k, v in CITY.items()}, "arcs": _arcs(pairs)})
    sh.add("".join(f'<path d="{g["paths"][n]}" fill="{LAND}" stroke="{SEA_LINE}" stroke-width="3" stroke-linejoin="round" data-bleed="1"/>' for n in ("Ireland",) if n in g["paths"])
           + f'<path d="{g["paths"]["United Kingdom"]}" fill="{fill}" {p.S} stroke-width="5" data-bleed="1"/>')
    return g


def eu_map(c, sh, hl=None, pairs=(), box=((-10.5, 36.2), (20.0, 58.5)), dx=0, pad=50):
    """Western Europe; hl = {country: colour}."""
    sh.surface = "paper"
    hl = hl or {"United Kingdom": UK_FILL}
    g = project({"projection": "mercator", "fit": {"points": [list(q) for q in box], "pad": pad, "dx": dx}, "countries": EUROPE, "points": {k: list(v) for k, v in CITY.items()}, "arcs": _arcs(pairs)})
    sh.add("".join(f'<path d="{d}" fill="{hl.get(n, LAND)}" stroke="{INK if n in hl else SEA_LINE}" stroke-width="{4 if n in hl else 2.5}" stroke-linejoin="round" data-bleed="1"/>' for n, d in sorted(g["paths"].items(), key=lambda q: q[0] in hl)))
    return g


def world_map(c, sh, hl=None, pairs=(), box=((-125, 60), (150, -40)), pad=40, rotate=-10):
    sh.surface = "paper"
    hl = hl or {"United Kingdom": UK_FILL}
    g = project({"projection": "naturalEarth", "rotate": [rotate, 0], "fit": {"points": [list(q) for q in box], "pad": pad}, "land": True, "countries": list(hl), "points": {k: list(v) for k, v in CITY.items()}, "arcs": _arcs(pairs)})
    sh.add(f'<path d="{g["paths"]["__land"]}" fill="{LAND}" stroke="{SEA_LINE}" stroke-width="2.5" stroke-linejoin="round" data-bleed="1"/>'
           + "".join(f'<path d="{g["paths"][n]}" fill="{col}" {p.S} stroke-width="3"/>' for n, col in hl.items()))
    return g


def route(c, sh, g, key, t, d=.9, col=BRICK, w=9):
    """A dotted route that draws itself along a great circle."""
    m, L_ = c.uid("rm"), 4200
    sh.add(f'<mask id="{m}k" maskUnits="userSpaceOnUse" x="0" y="0" width="1920" height="1080"><path id="{m}" d="{g["lines"][key]}" fill="none" stroke="white" stroke-width="26" stroke-dasharray="{L_}" stroke-dashoffset="{L_}"/></mask>'
           f'<path d="{g["lines"][key]}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round" stroke-dasharray="1 {w * 2.3:.0f}" mask="url(#{m}k)"/>')
    # the mask's dash is far longer than the line: reveal only the line's own length, at an even pace
    pts = g["samples"][key]
    ln = sum(math.dist(pts[k], pts[k + 1]) for k in range(len(pts) - 1)) + 20
    if t <= sh.t0 + .02 or t + d <= sh.t0:
        c.tw(f'tl.set("#{m}",{{attr:{{"stroke-dashoffset":0}}}},{sh.t0:.3f});')
        return
    c.tw(f'tl.set("#{m}",{{attr:{{"stroke-dashoffset":{L_}}}}},0);tl.fromTo("#{m}",{{attr:{{"stroke-dashoffset":{L_}}}}},{{attr:{{"stroke-dashoffset":{L_ - ln:.0f}}},duration:{d:.3f},ease:"none",immediateRender:false}},{t:.3f});')
    c.mark(t)


def fly(c, sh, g, key, t, d, svg, s=.5, turn=False, every=4, back=False, keep=True):
    """Something travels along a route (a plane, a bag of money, a ball)."""
    pts = g["samples"][key][::every]
    if back:
        pts = pts[::-1]
    i = c.uid("fy")
    f = lambda q, a: f"translate({q[0]} {q[1]}) rotate({a:.1f}) scale({s})"
    ang = [math.degrees(math.atan2(b[1] - a[1], b[0] - a[0])) if turn else 0 for a, b in zip(pts, pts[1:])]
    if t + d <= sh.t0:
        if keep:
            sh.add(f'<g id="{i}" transform="{f(pts[-1], ang[-1])}">{svg}</g>')
        return i
    sh.add(f'<g id="{i}" transform="{f(pts[0], ang[0])}">{svg}</g>')
    seg = d / len(ang)
    c.tw(f'tl.set("#{i}",{{opacity:0}},{sh.t0:.3f});tl.set("#{i}",{{opacity:1}},{max(t, sh.t0):.3f});')
    for k, a in enumerate(ang):
        c.tw(f'tl.fromTo("#{i}",{{attr:{{transform:"{f(pts[k], a)}"}}}},{{attr:{{transform:"{f(pts[k + 1], a)}"}},duration:{seg:.4f},ease:"none",immediateRender:false}},{t + k * seg:.4f});')
    if not keep:
        c.tw(f'tl.set("#{i}",{{opacity:0}},{t + d:.3f});')
    c.mark(t)
    return i


def pin(c, sh, g, city, t, col=BRICK, s=.7, how="drop"):
    x, y = g["points"][city]
    c.item(sh, p.pin(col), x, y, s, t, how)
    return x, y


def tag_note(txt, size=34):
    return chip(txt, INK, size)


def move(c, i, t, d, x0, y0, x1, y1, s0=1.0, s1=None, ease="power2.inOut"):
    slide(c, i, t, d, x0, y0, x1, y1, s0, s1, ease)


def cross(s=60, col=RED):
    """A small red cross, partner of p.tick()."""
    k = s * .42
    return f'<path d="M{-k} {-k} L{k} {k} M{k} {-k} L{-k} {k}" fill="none" stroke="{col}" stroke-width="{s * .24:.0f}" stroke-linecap="round"/>'
