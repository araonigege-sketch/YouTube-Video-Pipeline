"""Ep. 10 kit: the Serie A / Bundesliga benchmark (clean frames, printed text, the pencil on the key word, real maps)."""
import re
from common import *  # noqa: F401,F403
from channels.paper_explainer.geo import project

LAND, SEA_LINE = "#E4D8B8", INK2
UK_FILL, TR_FILL, SOFT_BLUE = "#B9A3C9", "#D98A7C", "#BFD6DA"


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
    txt = re.sub(r"(?<=\d)(m|bn)\b", r'<span style="text-transform:none">\1</span>', txt)      # £15m, not £15M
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
def cheque(c, sh, t, payee, amount, x=960, y=500, s=1.05, memo="", header="", write_t=None, how="up", col=INK, cur="£", words=""):
    """A cheque on the table: the pencil writes the amount into the upper box, then the same amount in words fills the
    AMOUNT line (owner, 2026-12-30: both, on every cheque with an amount)."""
    c.item(sh, X.cheque(payee, 1100, 440, memo, header, cur=cur), x, y, s, t, how)
    bx = (x + 262 * s, y - 118 * s, x + 496 * s, y - 42 * s)
    if write_t is not None:
        pen(c, sh, write_t, amount, bx[0], y - 60 * s, 62 * s, col, anchor="start", box=bx, surface="cream", d=.8, sfx="scribble")
        if words:
            c.handwrite(sh, write_t + .9, words, x - 370 * s, y + 46 * s, min(46, 820 / (.43 * len(words))) * s, INK2, d=.9, pencil=False, sfx=None, surface="cream", box=(x - 372 * s, y - 14 * s, x + 500 * s, y + 66 * s))


def note(w=640, h=290, inner="", col=None, cur="£"):
    """One big banknote (€ green, ₺ brick)."""
    col = col or (LIRA if cur == "₺" else EURO)
    return (rect(-w / 2 + 12, -h / 2 + 14, w, h, INK, 0, 14, .14) + rect(-w / 2, -h / 2, w, h, col, 6, 14) + f'<rect x="{-w / 2 + 20}" y="{-h / 2 + 20}" width="{w - 40}" height="{h - 40}" rx="8" fill="none" stroke="{CREAM}" stroke-width="4"/>'
            + f'<circle r="{h * .33:.0f}" fill="{CREAM}" {p.S} stroke-width="5"/>' + (inner or T(cur, 0, h * .15, h * .42)) + T(cur, -w / 2 + 62, -h / 2 + 78, 50, CREAM) + T(cur, w / 2 - 62, h / 2 - 40, 50, CREAM))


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


def missing(name):
    """A placeholder while logos are still being collected (never in a render)."""
    import os
    if not os.environ.get("DRAFT"):
        raise FileNotFoundError(f"logo {name}")
    return sign("?" + name, 260, 90, GREY)


def badge(name, h=110):
    f = L(name)
    if f is None:
        return missing(name)
    a = X._aspect(f)
    hh = min(h, h * 2.4 / a)
    w = a * hh + 50
    return rect(-w / 2, -h / 2 - 14, w, h + 28, WHITE, 5, 16) + X.logo(f, 0, 0, hh)


def mast(name, w=420):
    """A newspaper's masthead on a white strip, sized by its width (mastheads are far too wide for badge())."""
    f = L(name)
    if f is None:
        return missing(name)
    h = w / X._aspect(f)
    return rect(-w / 2 - 30, -max(h, 40) / 2 - 24, w + 60, max(h, 40) + 48, WHITE, 5, 14) + X.logo(f, 0, 0, h)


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


def house(s=1.0, col="#DABBA3", door_=RED):
    return f'<g transform="scale({s})">' + rect(-110, -210, 220, 210, col, 5) + f'<path d="M-130 -210 L0 -300 L130 -210 Z" fill="#8A7A6E" {p.S} stroke-width="5"/>' + rect(-84, -170, 60, 66, SOFT_BLUE, 4) + rect(24, -170, 60, 66, SOFT_BLUE, 4) + rect(-26, -92, 52, 92, door_, 4) + "</g>"


# ---------------------------------------------------------------- maps (geo.py: real coastlines)
CITY = {"manchester": (-2.29, 53.46), "london": (-0.11, 51.55), "wembley": (-0.28, 51.556), "leeds": (-1.55, 53.80), "southampton": (-1.40, 50.91), "birmingham": (-1.87, 52.48),
        "norwich": (1.30, 52.63), "liverpool": (-2.96, 53.43), "newcastle": (-1.62, 54.97), "bristol": (-2.6, 51.45), "madrid": (-3.7, 40.42), "barcelona": (2.12, 41.38), "paris": (2.25, 48.84), "munich": (11.62, 48.22),
        "milan": (9.12, 45.48), "turin": (7.64, 45.11), "lisbon": (-9.18, 38.75), "amsterdam": (4.94, 52.31), "dortmund": (7.45, 51.49), "rome": (12.45, 41.93), "naples": (14.19, 40.83), "lyon": (4.98, 45.77), "marseille": (5.4, 43.27),
        "copenhagen": (12.57, 55.70), "vienna": (16.4, 48.2), "brussels": (4.33, 50.83), "lagos": (3.38, 6.52), "new_york": (-74.0, 40.7), "florida": (-82.5, 27.98), "la": (-118.2, 34.05), "tokyo": (139.7, 35.7), "sydney": (151.2, -33.9),
        "mumbai": (72.9, 19.1), "singapore": (103.8, 1.35), "dubai": (55.3, 25.2), "shanghai": (121.5, 31.2), "sao": (-46.6, -23.5), "cape": (18.4, -33.9), "laspalmas": (-15.45, 28.10), "nottingham": (-1.13, 52.94), "wolverhampton": (-2.13, 52.59), "leicester": (-1.14, 52.62), "brighton": (-0.08, 50.86), "sunderland": (-1.39, 54.91), "burnley": (-2.23, 53.79), "bournemouth": (-1.84, 50.74), "jakarta": (106.8, -6.2), "cairo": (31.2, 30.0), "buenos": (-58.4, -34.6), "accra": (-0.19, 5.6), "oslo": (10.75, 59.91), "seoul": (127.0, 37.55), "nairobi": (36.8, -1.3), "mexico": (-99.1, 19.4), "toronto": (-79.4, 43.7), "dublin": (-6.26, 53.35), "bangkok": (100.5, 13.75), "istanbul": (28.98, 41.03), "ankara": (32.85, 39.93), "trabzon": (39.72, 40.98), "ljubljana": (14.51, 46.05), "zurich": (8.55, 47.38), "riyadh": (46.7, 24.7)}
EUROPE = ["United Kingdom", "Ireland", "France", "Spain", "Portugal", "Italy", "Germany", "Netherlands", "Belgium", "Luxembourg", "Switzerland", "Austria", "Poland", "Czechia", "Denmark", "Slovakia", "Hungary", "Slovenia", "Croatia",
          "Bosnia and Herz.", "Serbia", "Montenegro", "Albania", "Greece", "Macedonia", "Bulgaria", "Romania", "Norway", "Sweden", "Kosovo", "Moldova", "Ukraine", "Belarus", "Lithuania", "Latvia", "Estonia", "Finland", "Morocco", "Algeria", "Tunisia", "Turkey", "Cyprus", "N. Cyprus", "Syria", "Lebanon", "Israel", "Georgia", "Armenia", "Azerbaijan", "Iraq", "Iran", "Russia", "Libya", "Egypt", "Jordan"]


def _arcs(pairs):
    return {f"{a}-{b}": [list(CITY[a]), list(CITY[b])] for a, b in pairs}


def eu_map(c, sh, hl=None, pairs=(), box=((-9.5, 35.2), (42.0, 55.5)), dx=0, pad=50):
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


# ---------------------------------------------------------------- ep. 8 props
def bundle(n=5, w=150, cur="£"):
    return notes_stack(n, w, LIRA if cur == "₺" else EURO)


def stad(w=640, col=RED):
    return p.stadium(w, roof=col)


def whistle(s=1.0, col=MUSTARD):
    return (f'<g transform="scale({s})"><path d="M-20 -46 H120 V-10 H46 A52 52 0 1 1 -20 -46 Z" fill="{col}" {p.S}/><circle cx="-4" cy="8" r="20" fill="{CREAM}" {p.S} stroke-width="5"/><rect x="20" y="-58" width="30" height="14" fill="{INK}"/>'
            f'<path d="M-52 -14 Q-110 -60 -150 -10" fill="none" {p.S} stroke-width="6"/></g>')


def phone(inner="", s=1.0, col=MONEY):
    """A phone with a betting account on it: a coin over a ball."""
    return (f'<g transform="scale({s})">' + rect(-62, -118, 124, 236, BLACK, 5, 20) + rect(-50, -96, 100, 188, col, 0, 6) + (inner or f'<g transform="translate(0 -34) scale(.55)">{p.football(52)}</g><g transform="translate(0 46)">{coin(26)}</g>') + "</g>")


def slip(s=1.0, n=3):
    """A betting slip."""
    return (f'<g transform="scale({s})"><path d="M-80 -120 H80 V110 l-20 -14 l-20 14 l-20 -14 l-20 14 l-20 -14 l-20 14 l-20 -14 l-20 14 Z" fill="{WHITE}" {p.S} stroke-width="5"/>'
            + "".join(f'<g transform="translate(-48 {-80 + k * 50}) scale(.26)">{p.football(60)}</g>' + rect(-20, -88 + k * 50, 78, 14, INK2, 0, 7, .4) for k in range(n)) + "</g>")


def ballot(s=1.0, inner=""):
    return (f'<g transform="scale({s})">' + rect(-150, -210, 300, 210, "#D9C79C", 6, 8) + rect(-166, -236, 332, 34, DARKWOOD, 6, 8) + rect(-60, -226, 120, 12, BLACK, 0, 6) + inner + "</g>")


def chain(x0, y0, x1, y1, n=None, col="#4E5D62"):
    d = math.hypot(x1 - x0, y1 - y0)
    n = n or max(2, int(d / 42))
    a = math.degrees(math.atan2(y1 - y0, x1 - x0))
    return "".join(f'<ellipse transform="translate({x0 + (x1 - x0) * (k + .5) / n:.0f} {y0 + (y1 - y0) * (k + .5) / n:.0f}) rotate({a:.0f})" rx="{d / n * .62:.0f}" ry="{15 if k % 2 else 8}" fill="none" stroke="{col}" stroke-width="10"/>' for k in range(n))


def padlock(s=1.0, col=MUSTARD):
    return f'<g transform="scale({s})"><path d="M-34 -20 V-54 A34 34 0 0 1 34 -54 V-20" fill="none" stroke="#4E5D62" stroke-width="15"/>' + rect(-56, -24, 112, 88, col, 6, 12) + f'<circle cy="12" r="11" fill="{INK}"/><rect x="-5" y="14" width="10" height="26" fill="{INK}"/></g>'


def armchair(col=INK2, s=1.0):
    """The empty chair of an office (origin = floor)."""
    return (f'<g transform="scale({s})">' + rect(-90, -330, 180, 220, col, 6, 30) + rect(-120, -150, 240, 66, col, 6, 20) + rect(-140, -210, 44, 120, col, 6, 16) + rect(96, -210, 44, 120, col, 6, 16) + rect(-12, -86, 24, 60, BLACK, 5) + f'<path d="M-90 0 Q0 -44 90 0" fill="none" {p.S} stroke-width="14"/></g>')


def folder(txt="", col=MUSTARD, w=300, h=220, inner=""):
    return (f'<path d="M{-w / 2} {-h / 2} h{w * .34} l22 26 H{w / 2} V{h / 2} H{-w / 2} Z" fill="{col}" {p.S}/>' + rect(-w / 2, -h / 2 + 44, w, h - 44, col, 5, 6) + inner
            + (T(txt, 0, 44, min(40, (w - 40) / (.68 * max(1, len(txt))))) if txt else ""))


def envelope_logo(name, w=360, h=230, lh=70):
    return envelope(w, h, f'<g transform="translate(0 {h * .2:.0f})">{logo(name, 0, 0, lh)}</g>')


def dark_badge(name, h=110):
    """A logo with white parts on a dark card."""
    f = L(name)
    if f is None:
        return missing(name)
    w = X._aspect(f) * h + 50
    return rect(-w / 2, -h / 2 - 14, w, h + 28, NAVY, 5, 16) + X.logo(f, 0, 0, h)


def turnstile_gate(s=1.0, col=INK2):
    return f'<g transform="scale({s})">' + rect(-110, -300, 34, 300, col, 5, 6) + rect(76, -300, 34, 300, col, 5, 6) + rect(-130, -330, 260, 44, WHITE, 5, 8) + "".join(f'<path d="M-76 {y} H40" {p.S} stroke-width="11" stroke-linecap="round"/>' for y in (-190, -130, -70)) + "</g>"


def gavel(s=1.0):
    return (f'<g transform="scale({s})"><g transform="rotate(-28)">' + rect(-16, -14, 230, 28, WOOD, 5, 12) + rect(-90, -66, 84, 132, DARKWOOD, 6, 12) + rect(-98, -80, 100, 24, WOOD, 5, 6) + rect(-98, 56, 100, 24, WOOD, 5, 6) + "</g></g>")


def paddle(txt="", col=MUSTARD, w=170):
    """An auction paddle held in the hand (origin = the grip)."""
    return rect(-9, -90, 18, 110, DARKWOOD, 5, 6) + rect(-w / 2, -210, w, 124, col, 6, 22) + (T(txt, 0, -132, min(54, (w - 20) / (.64 * len(txt)))) if txt else "")


def bar(c, sh, x, base, w, h, col, t, d=.6):
    """A plain chart bar that grows at t."""
    return level(c, sh, x, base, w, 0, h, t, d, col) if t is not None else sh.add(rect(x - w / 2, base - h, w, h, col, 0))


def outline(x, base, w, h):
    return f'<rect x="{x - w / 2}" y="{base - h}" width="{w}" height="{h}" fill="none" {p.S}/>'


def refs(c, sh, xs, y, s, t0, t1, seed=0, mouth="flat", pose="rest"):
    return [player(c, sh, "ref", x, y, s, 0, pose, mouth, None, k, t0, t1, seed + k) for k, x in enumerate(xs)]


def down(col=RED, s=1.0):
    return f'<g transform="scale({s})"><path d="M0 -60 V52 M-44 12 L0 58 L44 12" fill="none" stroke="{col}" stroke-width="24" stroke-linecap="round" stroke-linejoin="round"/></g>'


def up(col=MONEY, s=1.0):
    return f'<g transform="scale({s})"><path d="M0 60 V-52 M-44 -12 L0 -58 L44 -12" fill="none" stroke="{col}" stroke-width="24" stroke-linecap="round" stroke-linejoin="round"/></g>'


# ---------------------------------------------------------------- ep. 9
def mini(name, h=90):
    """A club badge at small size."""
    return logo("m_" + name if L("m_" + name) else name, 0, 0, h)


def disc(name, h=96):
    """A club badge on a small white disc."""
    return f'<circle r="{h * .68:.0f}" fill="{WHITE}" {p.S} stroke-width="4"/>' + logo("m_" + name if L("m_" + name) else name, 0, 0, h * .84, h * .84)


def pl_badge(h=150, card=True):
    """The Premier League lion."""
    f = L("premierleague"); w = X._aspect(f) * h
    return (rect(-w / 2 - 34, -h / 2 - 26, w + 68, h + 52, WHITE, 5, 18) if card else "") + X.logo(f, 0, 0, h)


def grid(c, sh, names, x0, y0, cols, dx, dy, t=None, gap=.03, draw=None, how="pop"):
    """Badges in rows; returns the item ids."""
    draw = draw or (lambda n: disc(n, 96))
    return [c.item(sh, draw(n), x0 + (k % cols) * dx, y0 + (k // cols) * dy, 1, None if t is None else t + k * gap, how) for k, n in enumerate(names)]


def gshield(col=INK2, w=90):
    """A club with no name: one plain shield."""
    return shield(col, w) + f'<circle cy="2" r="{w * .17:.0f}" fill="{CREAM}" {p.S} stroke-width="3"/>'


GCOLS = ("#B8333B", "#2F5D9E", MUSTARD, "#5C9A57", "#7A2A45", "#6FA7A0", "#3B4650", "#D98A5C")


def cert(txt="ONE SHARE", w=520, h=340, col=CREAM, seal=PURPLE, inner=""):
    """A share certificate."""
    return (rect(-w / 2 + 10, -h / 2 + 12, w, h, INK, 0, 10, .14) + rect(-w / 2, -h / 2, w, h, col, 6, 10) + rect(-w / 2 + 20, -h / 2 + 20, w - 40, h - 40, "none", 4, 6)
            + T(txt, 0, -h * .1, min(58, (w - 90) / (.68 * len(txt)))) + rect(-w * .28, h * .06, w * .4, 12, INK2, 0, 6, .4) + rect(-w * .28, h * .16, w * .28, 12, INK2, 0, 6, .4)
            + f'<circle cx="{w * .29:.0f}" cy="{h * .2:.0f}" r="{h * .12:.0f}" fill="{seal}" {p.S} stroke-width="5"/>' + inner)


def vote(s=1.0, mark=True):
    """A ballot paper with its cross box ticked."""
    return f'<g transform="scale({s})">' + rect(-80, -105, 160, 210, WHITE, 5, 8) + rect(-52, -78, 104, 14, INK2, 0, 7, .4) + rect(-36, -30, 72, 72, CREAM, 5, 6) + (f'<g transform="translate(0 6)">{p.tick(72)}</g>' if mark else "") + "</g>"


def bars2(c, sh, xs, base, w, hs, cols, ts, d=.6, floor=(330, 1260)):
    """Plain bars on one floor line."""
    for x, h, col, t in zip(xs, hs, cols, ts):
        level(c, sh, x, base, w, 0, h, t, d, col)
        o = c.uid("ob")
        if t is None:
            sh.add(outline(x, base, w, h))
    sh.add(rect(floor[0], base, floor[1], 14, INK, 0, 7))


def solid(c, sh, x, base, w, h, col, t=None, how="up", inner=""):
    """A chart bar with its outline, standing on `base`."""
    return c.item(sh, rect(-w / 2, -h, w, h, col, 6, 4) + inner, x, base, 1, t, how)


def telly(w=460, h=270, name=None, lh=None, stand=True, screen=None):
    """A TV showing a pitch or a broadcaster's logo on a white panel."""
    inner = pitch_tv(w, h)
    if name and L(name):
        a = X._aspect(L(name)); hh = min(lh or h * .5, w * .72 / a)
        inner += rect(-a * hh / 2 - 26, -hh / 2 - 22, a * hh + 52, hh + 44, WHITE, 0, 12) + logo(name, 0, 0, hh)
    elif name:
        fs = min(h * .3, w * .8 / (.66 * len(name)))
        inner += rect(-len(name) * fs * .36 - 24, -fs * .8, len(name) * fs * .72 + 48, fs * 1.6, WHITE, 0, 12) + T(name, 0, fs * .36, fs)
    return tv(w, h, screen or inner, stand=stand)


def parachute(s=1.0, cols=(RED, WHITE), load=""):
    """A parachute; its load hangs at (0, 0)."""
    g = "".join(f'<path d="M{-240 + k * 120} -300 Q{-180 + k * 120} -340 {-120 + k * 120} -300 L{-60 + k * 60 - 60 + 60 * (k > 1) * 0} -300" fill="none"/>' for k in range(0))
    seg = "".join(f'<path d="M0 -520 Q{-300 + k * 120} -500 {-240 + k * 120} -300 Q{-180 + k * 120} -345 {-120 + k * 120} -300 Q{-180 + k * 120} -500 0 -520 Z" fill="{cols[k % 2]}" {p.S}/>' for k in range(4))
    dome = f'<path d="M-240 -300 Q-240 -520 0 -520 Q240 -520 240 -300 Q180 -345 120 -300 Q60 -345 0 -300 Q-60 -345 -120 -300 Q-180 -345 -240 -300 Z" fill="{cols[0]}" {p.S}/>'
    dome += f'<path d="M-120 -300 Q-120 -470 0 -520 Q0 -400 0 -300 Q-60 -345 -120 -300 Z M120 -300 Q120 -470 0 -520 Q210 -500 240 -300 Q180 -345 120 -300 Z" fill="{cols[1]}" {p.S}/>'
    ropes = "".join(f'<line x1="{x}" y1="-300" x2="0" y2="-60" {p.S} stroke-width="4"/>' for x in (-240, -120, 0, 120, 240))
    return f'<g transform="scale({s})">{ropes}{dome}{load}</g>'


def flag_gb(w=180, h=120):
    """The Union Jack on a 60 x 30 grid, drawn as plain shapes (offset red diagonals)."""
    q = lambda pts, col: f'<polygon points="{pts}" fill="{col}"/>'
    R_ = "#C8102E"
    return (f'<g transform="translate({-w / 2} {-h / 2}) scale({w / 60} {h / 30})">' + q("0,0 60,0 60,30 0,30", "#1F3A7A")
            + q("0,0 6.7,0 60,26.65 60,30 53.3,30 0,3.35", "#fff") + q("60,0 53.3,0 0,26.65 0,30 6.7,30 60,3.35", "#fff")
            + q("30,15 60,30 60,27.76 34.47,15", R_) + q("30,15 0,0 0,2.24 25.53,15", R_)
            + q("30,15 0,30 4.47,30 30,17.24", R_) + q("30,15 60,0 55.53,0 30,12.76", R_)
            + q("25,0 35,0 35,10 60,10 60,20 35,20 35,30 25,30 25,20 0,20 0,10 25,10", "#fff")
            + q("27,0 33,0 33,12 60,12 60,18 33,18 33,30 27,30 27,18 0,18 0,12 27,12", R_)
            + f'</g><path d="M{-w / 2} {-h / 2} h{w} v{h} h{-w} Z" fill="none" {p.S} stroke-width="5"/>')


def flag_sg(w=180, h=120):
    st = "".join(f'<circle cx="{-w * .22 + h * .13 * math.cos(a):.1f}" cy="{-h * .24 + h * .13 * math.sin(a):.1f}" r="{h * .035:.1f}" fill="{WHITE}"/>' for a in [math.radians(-90 + 72 * k) for k in range(5)])
    return rect(-w / 2, -h / 2, w, h, WHITE, 0) + rect(-w / 2, -h / 2, w, h / 2, "#D8232F", 0) + f'<circle cx="{-w * .33:.0f}" cy="{-h * .24:.0f}" r="{h * .19:.0f}" fill="{WHITE}"/><circle cx="{-w * .29:.0f}" cy="{-h * .24:.0f}" r="{h * .19:.0f}" fill="#D8232F"/>{st}' + rect(-w / 2, -h / 2, w, h, "none", 4)


def food_pie(r=200, frac=1.0, off=0):
    """A baked pie from above, or one slice of it (frac), pulled out by `off`."""
    a0, a1 = -math.pi / 2, -math.pi / 2 + frac * 2 * math.pi
    if frac >= .999:
        return f'<circle r="{r}" fill="#D9A25A" {p.S} stroke-width="7"/><circle r="{r * .82:.0f}" fill="#E8BE7C" {p.S} stroke-width="4"/>' + "".join(f'<line x1="0" y1="0" x2="{r * .8 * math.cos(q):.0f}" y2="{r * .8 * math.sin(q):.0f}" stroke="#B97F3C" stroke-width="5"/>' for q in [k * math.pi / 4 for k in range(8)])
    d = lambda R: f"M0 0 L{R * math.cos(a0):.1f} {R * math.sin(a0):.1f} A{R} {R} 0 {int(frac > .5)} 1 {R * math.cos(a1):.1f} {R * math.sin(a1):.1f} Z"
    m = (a0 + a1) / 2
    return f'<g transform="translate({off * math.cos(m):.0f} {off * math.sin(m):.0f})"><path d="{d(r)}" fill="#D9A25A" {p.S} stroke-width="7"/><path d="{d(r * .82)}" fill="#E8BE7C" {p.S} stroke-width="4"/></g>'


def wedge(r, frac, col, a0=-90.0, off=0):
    """One pie slice, starting at angle a0 (degrees), pulled out by off."""
    a, b = math.radians(a0), math.radians(a0 + frac * 360)
    m = (a + b) / 2
    return f'<path transform="translate({off * math.cos(m):.0f} {off * math.sin(m):.0f})" d="M0 0 L{r * math.cos(a):.1f} {r * math.sin(a):.1f} A{r} {r} 0 {int(frac > .5)} 1 {r * math.cos(b):.1f} {r * math.sin(b):.1f} Z" fill="{col}" {p.S} stroke-width="6"/>'


def plus(s=60, col=MONEY):
    return f'<path d="M0 {-s / 2} V{s / 2} M{-s / 2} 0 H{s / 2}" stroke="{col}" stroke-width="{s * .3:.0f}" stroke-linecap="round"/>'


def shop(s=1.0, name="SHOP", col=BRICK):
    """A small shop front (origin = pavement)."""
    aw = "".join(f'<path d="M{-220 + k * 55} -270 h55 v52 q-27 26 -55 0 Z" fill="{(col, WHITE)[k % 2]}" {p.S} stroke-width="4"/>' for k in range(8))
    return f'<g transform="scale({s})">' + rect(-220, -380, 440, 380, "#E6D3B4", 6) + rect(-200, -364, 400, 74, WHITE, 5, 8) + T(name, 0, -310, 46) + rect(-190, -200, 220, 150, SOFT_BLUE, 5) + rect(70, -200, 110, 200, DARKWOOD, 5) + aw + "</g>"


def sofa_fan(c, sh, look, x, y, s, t0, t1, seed=1, face=1, pose="rest", mouth="smile"):
    ch = char(c, sh, x, y, s, look, face, pose, mouth, t0, t1, seed)
    return ch


def podium_row(xs, base, w, hs, col=CREAM):
    return "".join(rect(x - w / 2, base - h, w, h, col, 6) for x, h in zip(xs, hs))


# ---------------------------------------------------------------- ep. 10: flags, the World Cup, small sets
def _fl(w, h, inner):
    return inner + rect(-w / 2, -h / 2, w, h, "none", 5)


def star5(x, y, r, col=WHITE):
    q = [(x + (r if k % 2 == 0 else r * .4) * math.cos(math.radians(-90 + 36 * k)), y + (r if k % 2 == 0 else r * .4) * math.sin(math.radians(-90 + 36 * k))) for k in range(10)]
    return f'<polygon points="{" ".join(f"{a:.1f},{b_:.1f}" for a, b_ in q)}" fill="{col}"/>'


def bandsh(w, h, cols, fr=None):
    fr = fr or [1 / len(cols)] * len(cols)
    o, y = "", -h / 2
    for col, f in zip(cols, fr):
        o += rect(-w / 2, y, w, h * f + .6, col, 0)
        y += h * f
    return o


def bandsv(w, h, cols, fr=None):
    fr = fr or [1 / len(cols)] * len(cols)
    o, x = "", -w / 2
    for col, f in zip(cols, fr):
        o += rect(x, -h / 2, w * f + .6, h, col, 0)
        x += w * f
    return o


LEAF = "m-90 2030 45-863a95 95 0 0 0-111-98l-859 151 116-320a65 65 0 0 0-20-73l-941-762 212-99a65 65 0 0 0 34-79l-186-572 542 115a65 65 0 0 0 73-38l105-247 423 454a65 65 0 0 0 111-57l-204-1052 327 189a65 65 0 0 0 91-27l332-652 332 652a65 65 0 0 0 91 27l327-189-204 1052a65 65 0 0 0 111 57l423-454 105 247a65 65 0 0 0 73 38l542-115-186 572a65 65 0 0 0 34 79l212 99-941 762a65 65 0 0 0-20 73l116 320-859-151a95 95 0 0 0-111 98l45 863z"


def flag(code, w=180, h=120):
    """A national flag, centred on (0, 0)."""
    if code in ("es", "fr", "it", "de", "us", "en", "sa"):
        return getattr(Y, "flag_" + code)(w, h)
    if code == "gb":
        return flag_gb(w, h)
    if code == "sg":
        return flag_sg(w, h)
    if code == "ch":
        return _fl(w, h, rect(-w / 2, -h / 2, w, h, "#D52B1E", 0) + rect(-h * .1, -h * .32, h * .2, h * .64, WHITE, 0) + rect(-h * .32, -h * .1, h * .64, h * .2, WHITE, 0))
    if code == "br":
        return _fl(w, h, rect(-w / 2, -h / 2, w, h, "#1E9A4B", 0) + f'<polygon points="{-w * .42},0 0,{-h * .4} {w * .42},0 0,{h * .4}" fill="#F7D417"/><circle r="{h * .24}" fill="#1F3C88"/>'
                   f'<path d="M{-h * .235} {-h * .05} Q0 {-h * .12} {h * .225} {h * .08}" fill="none" stroke="{WHITE}" stroke-width="{h * .05}"/>')
    if code == "ca":
        return _fl(w, h, bandsv(w, h, ("#D52B1E", WHITE, "#D52B1E"), (.25, .5, .25)) + f'<path transform="scale({h / 4800:.5f}) translate(0 100)" d="{LEAF}" fill="#D52B1E"/>')
    if code == "mx":
        return _fl(w, h, bandsv(w, h, ("#0B7A4B", WHITE, "#CE1126")) + f'<circle r="{h * .13}" fill="none" stroke="#6E8B3D" stroke-width="{h * .05}"/><path d="M{-h * .07} {h * .05} Q0 {-h * .16} {h * .08} {-h * .02}" fill="none" stroke="#8A5A2B" stroke-width="{h * .06}" stroke-linecap="round"/>')
    if code == "ng":
        return _fl(w, h, bandsv(w, h, ("#0B8751", WHITE, "#0B8751")))
    if code == "jp":
        return _fl(w, h, rect(-w / 2, -h / 2, w, h, WHITE, 0) + f'<circle r="{h * .3}" fill="#BC002D"/>')
    if code == "ma":
        return _fl(w, h, rect(-w / 2, -h / 2, w, h, "#C1272D", 0) + star5(0, 0, h * .26, "#0B6A3C"))
    if code == "qa":
        return _fl(w, h, rect(-w / 2, -h / 2, w, h, "#8A1538", 0) + rect(-w / 2, -h / 2, w * .28, h, WHITE, 0) + "".join(f'<polygon points="{-w * .22 - .5},{-h / 2 + k * h / 9} {-w * .12},{-h / 2 + (k + .5) * h / 9} {-w * .22 - .5},{-h / 2 + (k + 1) * h / 9}" fill="{WHITE}"/>' for k in range(9)))
    if code == "cv":
        a = "".join(star5(-w * .125 + h * .22 * math.cos(math.radians(-90 + 36 * k)), h * .12 + h * .22 * math.sin(math.radians(-90 + 36 * k)), h * .055, "#F7D116") for k in range(10))
        return _fl(w, h, bandsh(w, h, ("#003893", WHITE, "#CF2027", WHITE, "#003893"), (.5, 1 / 12, 1 / 12, 1 / 12, .25)) + a)
    if code == "cw":
        return _fl(w, h, bandsh(w, h, ("#1D3F8F", "#F9E814", "#1D3F8F"), (.625, .125, .25)) + star5(-w * .38, -h * .32, h * .08) + star5(-w * .26, -h * .16, h * .115))
    if code == "jo":
        return _fl(w, h, bandsh(w, h, ("#22282C", WHITE, "#0B7A3E")) + f'<polygon points="{-w / 2},{-h / 2} 0,0 {-w / 2},{h / 2}" fill="#CE1126"/>' + star5(-w * .34, 0, h * .1))
    if code == "uz":
        st = "".join(star5(-w * .26 + k * w * .055 + (2 - r_) * 0, -h * .41 + r_ * h * .09, h * .032) for r_, n in enumerate((3, 4, 5)) for k in range(5 - n, 5))
        return _fl(w, h, bandsh(w, h, ("#1EB1E0", "#CE1126", WHITE, "#CE1126", "#1E9A4B"), (.32, .02, .32, .02, .32)) + f'<circle cx="{-w * .37}" cy="{-h * .33}" r="{h * .12}" fill="{WHITE}"/><circle cx="{-w * .345}" cy="{-h * .33}" r="{h * .11}" fill="#1EB1E0"/>' + st)
    raise KeyError(code)


def wcup(s=1.0):
    """A golden world trophy (generic: a globe held up on a twisted stem); origin = its foot."""
    return (f'<g transform="scale({s})"><path d="M-46 -150 Q-70 -70 -34 -34 L34 -34 Q70 -70 46 -150 Z" fill="{GOLD}" {p.S}/><path d="M-26 -140 Q-6 -90 -20 -38 M26 -140 Q6 -90 20 -38" fill="none" stroke="{BRASS}" stroke-width="7"/>'
            f'<circle cy="-196" r="62" fill="{GOLD}" {p.S}/><path d="M-58 -210 Q0 -236 58 -210 M-62 -190 Q0 -170 62 -190 M0 -258 Q-34 -196 0 -134 M0 -258 Q34 -196 0 -134" fill="none" stroke="{BRASS}" stroke-width="5"/>'
            + rect(-50, -36, 100, 20, "#3E8E5A", 5, 4) + rect(-58, -18, 116, 20, GOLD, 5, 4) + "</g>")


def bin_(s=1.0):
    """An office paper bin (origin = floor)."""
    return f'<g transform="scale({s})"><path d="M-90 -210 H90 L70 0 H-70 Z" fill="#AEB9BC" {p.S}/>' + "".join(f'<line x1="{-60 + k * 40}" y1="-180" x2="{-48 + k * 32}" y2="-20" stroke="{INK2}" stroke-width="5" opacity=".5"/>' for k in range(4)) + rect(-100, -226, 200, 26, "#C6CFD1", 5, 8) + "</g>"


def receipt(s=1.0, lines=7, total="", w=190):
    """A long till receipt hanging from its top edge (origin = top centre)."""
    h = 70 + lines * 42 + (70 if total else 0)
    z = "".join(f"l{w / 10:.0f} {14 if k % 2 else -14} " for k in range(10))
    return (f'<g transform="scale({s})"><path d="M{-w / 2} 0 H{w / 2} V{h} ' + "".join(f"l{-w / 10:.1f} {-14 if k % 2 == 0 else 14} " for k in range(10)) + f'Z" fill="{WHITE}" {p.S} stroke-width="5"/>'
            + "".join(rect(-w * .38, 34 + k * 42, w * (.46 if k % 2 else .36), 11, INK2, 0, 5, .4) + rect(w * .2, 34 + k * 42, w * .18, 11, INK2, 0, 5, .55) for k in range(lines)) + (T(total, 0, h - 40, 34) if total else "") + "</g>")


def seat(col=RED, s=1.0):
    return f'<g transform="scale({s})">' + rect(-54, -120, 108, 92, col, 5, 16) + rect(-60, -40, 120, 34, col, 5, 12) + rect(-46, -8, 14, 48, INK, 0, 3) + rect(32, -8, 14, 48, INK, 0, 3) + "</g>"


def tower_block(name_svg="", s=1.0, col=WHITE, k_=4, r_=3):
    """A company headquarters with its logo on the roof line (origin = pavement)."""
    win = "".join(rect(-190 + k * 104, -470 + r * 110, 66, 70, SOFT_BLUE, 4, 4) for r in range(r_) for k in range(k_))
    return f'<g transform="scale({s})">' + rect(-240, -720, 480, 720, col, 6, 6) + win + rect(-50, -130, 100, 130, DARKWOOD, 5) + f'<g transform="translate(0 -600)">{name_svg}</g></g>'


def court(s=1.0, sign_="COURT"):
    """A courthouse (origin = pavement)."""
    return bank_front(s, sign_)


def lake(sh, town=True):
    """Thun: a lake, the Alps behind, the old town and its castle on the shore."""
    sh.surface = "sky"
    sh.add(rect(0, 0, 1920, 1080, "#CFE0DC", 0) + f'<path d="M-40 620 L240 330 L420 500 L690 210 L900 440 L1130 250 L1400 500 L1640 300 L1960 600 V760 H-40 Z" fill="#B5C6CF" {p.S} stroke-width="4"/>'
           f'<path d="M690 210 L610 296 L668 310 L700 276 L742 318 L772 292 Z M1130 250 L1056 306 L1110 330 L1146 300 L1196 316 Z M240 330 L186 386 L238 398 L290 378 Z" fill="{WHITE}"/>'
           f'<path d="M-40 640 Q400 560 960 620 T1960 590 V780 H-40 Z" fill="#9DB88E" {p.S} stroke-width="4"/>' + rect(0, 760, 1920, 320, "#7FAFC4", 0) + f'<line x1="0" y1="760" x2="1920" y2="760" {p.S} stroke-width="4"/>'
           + "".join(f'<path d="M{x} {y} q30 -10 60 0 t60 0" fill="none" stroke="{WHITE}" stroke-width="4" opacity=".6"/>' for x, y in ((180, 860), (700, 940), (1240, 850), (1560, 980), (420, 1020), (980, 1030))))
    if town:
        sh.add(f'<g transform="translate(1440 700)">' + rect(-70, -250, 140, 200, WHITE, 5) + "".join(f'<path d="M{x - 26} -250 L{x} -330 L{x + 26} -250 Z" fill="#9A5A44" {p.S} stroke-width="4"/>' for x in (-62, 62)) + f'<path d="M-46 -250 L0 -340 L46 -250 Z" fill="#9A5A44" {p.S} stroke-width="4"/>' + rect(-14, -190, 28, 46, INK2, 3) + "</g>"
               + "".join(f'<g transform="translate({x} 762) scale({s})">{house(1, col, "#8A5A3A")}</g>' for x, s, col in ((1190, .5, "#E6D3B4"), (1290, .56, "#DABBA3"), (1400, .52, "#E9DFC4"), (1510, .58, "#D2A99A"), (1620, .5, "#E6D3B4"), (1716, .54, "#CDBE98"))))


def thumb_tv(k=0):
    return telly(300, 180, None)


def pocket(c, sh, x, y, w, h, base_col, frac, col, t=None, d=.8):
    """A glass jar on the table that holds coins to `frac` of its height."""
    return level(c, sh, x, y - 8, w - 24, 0 if t is not None else h * .8 * frac, h * .8 * frac, t, d, col)


def flag_eu(w=180, h=120):
    return _fl(w, h, rect(-w / 2, -h / 2, w, h, "#1F3C88", 0) + "".join(star5(h * .33 * math.cos(math.radians(30 * k)), h * .33 * math.sin(math.radians(30 * k)), h * .06, "#F7D417") for k in range(12)))


def wheel(s=1.0, col=DARKWOOD):
    """A steering wheel, centred on (0, 0)."""
    return (f'<g transform="scale({s})"><circle r="120" fill="none" {p.S} stroke-width="40"/><circle r="120" fill="none" stroke="{col}" stroke-width="28"/>'
            + "".join(f'<rect x="-13" y="0" width="26" height="110" fill="{col}" {p.S} stroke-width="5" transform="rotate({a})"/>' for a in (90, 270, 180)) + f'<circle r="36" fill="{MUSTARD}" {p.S}/></g>')


def glass_case(w=420, h=520, inner="", base_=DARKWOOD):
    """A museum case (origin = floor)."""
    return rect(-w / 2 - 20, -90, w + 40, 90, base_, 6, 6) + inner + rect(-w / 2, -90 - h, w, h, WHITE, 6, 8, .22) + f'<path d="M{-w / 2} {-90 - h} h{w} v{h} h{-w} Z" fill="none" {p.S}/><path d="M{-w / 2 + 30} {-130 - h * .5} L{-w / 2 + 110} {-h - 40}" stroke="{WHITE}" stroke-width="12" opacity=".7" stroke-linecap="round"/>'


def jar(w=300, h=380):
    return rect(-w / 2, -h, w, h, WHITE, 6, 26, .24) + f'<path d="M{-w / 2} {-h + 40} Q{-w / 2} {-h} {-w / 2 + 36} {-h} H{w / 2 - 36} Q{w / 2} {-h} {w / 2} {-h + 40} V-26 Q{w / 2} 0 {w / 2 - 26} 0 H{-w / 2 + 26} Q{-w / 2} 0 {-w / 2} -26 Z" fill="none" {p.S}/>'


def lid(w=300):
    return rect(-w / 2 - 16, -20, w + 32, 40, INK2, 6, 10) + rect(-26, -48, 52, 30, INK2, 6, 10)


def nequal(s=1.0, col=INK):
    return f'<g transform="scale({s})"><path d="M-60 -24 H60 M-60 24 H60 M30 -66 L-30 66" fill="none" stroke="{col}" stroke-width="18" stroke-linecap="round"/></g>'


def tagged_(svg, txt="£", dx=80, dy=70, s=.5):
    return svg + f'<g transform="translate({dx} {dy}) scale({s})">{Y.price_tag(txt)}</g>'


def mini_bracket(s=1.0):
    """A knockout bracket, centred (about 560 x 440)."""
    o = ""
    for sg in (-1, 1):
        for y in (-190, -70, 70, 190):
            o += rect(sg * 270 - 46, y - 26, 92, 52, WHITE, 5, 6)
        for y in (-130, 130):
            o += f'<path d="M{sg * 224} {y - 60} H{sg * 190} V{y + 60} H{sg * 224} M{sg * 190} {y} H{sg * 150}" fill="none" {p.S} stroke-width="5"/>' + rect(sg * 110 - 42, y - 26, 84, 52, WHITE, 5, 6)
        o += f'<path d="M{sg * 110} -104 V104 M{sg * 110} 0 H{sg * 56}" fill="none" {p.S} stroke-width="5"/>'
    return f'<g transform="scale({s})">{o}<circle r="52" fill="{MUSTARD}" {p.S}/>' + p.football(30) + "</g>"


def open_hand(col="#22282C", sleeve=400):
    """A sleeve and an open hand reaching up from below (origin = middle of the palm)."""
    f = "".join(f'<rect x="{x}" y="{y}" width="25" height="{h}" rx="12" fill="#FBF5E6" {p.S} stroke-width="5"/>' for x, y, h in ((-52, -92, 110), (-26, -112, 130), (0, -108, 126), (26, -84, 102)))
    return (rect(-52, 100, 104, sleeve, col, 6, 8) + f + f'<path d="M-52 0 H51 Q56 60 38 86 H-38 Q-54 60 -52 0 Z" fill="#FBF5E6" {p.S}/><path d="M-46 62 Q-90 40 -98 -6 Q-92 -26 -76 -14 Q-68 14 -46 22" fill="#FBF5E6" {p.S} stroke-width="5"/>'
            + f'<rect x="-50" y="2" width="99" height="20" fill="#FBF5E6"/>' + rect(-60, 80, 120, 42, WHITE, 6, 8))


def peg_room(sh, cols=(("#C0202E", GOLD), ("#24408E", WHITE), (WHITE, INK), ("#2F6FB5", WHITE), ("#E0702A", WHITE), ("#A5202C", "#2F9A5A"))):
    """A dressing room with one national shirt on each peg and nobody in it."""
    import places as PL
    PL.base(sh, "#D8CDB2", "#8FA0A0", 830)
    sh.add("".join(rect(60 + k * 304, 120, 280, 560, "#C9A878", 5, 6) + rect(60 + k * 304, 660, 280, 40, DARKWOOD, 5, 4) + f'<line x1="{120 + k * 304}" y1="190" x2="{280 + k * 304}" y2="190" {p.S} stroke-width="6"/>'
                   + f'<g transform="translate({200 + k * 304} 320)">{shirt(col, "", 1.25, tr)}</g>' for k, (col, tr) in enumerate(cols)))


CITY.update({"rio": (-43.2, -22.9), "thun": (7.63, 46.75), "riyadh": (46.7, 24.7), "singapore": (103.8, 1.35), "dunfermline": (-3.4, 56.13), "rabat": (-6.84, 34.02), "nyc": (-74.0, 40.7)})


def poster(w, h, inner, col=WHITE):
    """A pinned card on the corkboard."""
    return rect(-w / 2 + 8, -h / 2 + 10, w, h, INK, 0, 8, .16) + rect(-w / 2, -h / 2, w, h, col, 5, 8) + inner + f'<circle cx="0" cy="{-h / 2 + 22}" r="13" fill="{RED}" {p.S} stroke-width="4"/>'


def keys(s=1.0, col=MUSTARD):
    """A set of keys on a ring, centred on the ring."""
    k = lambda a: f'<g transform="rotate({a})"><rect x="-12" y="40" width="24" height="150" fill="{col}" {p.S} stroke-width="5"/><path d="M12 150 h26 v16 h-14 v14 h-12 Z" fill="{col}" {p.S} stroke-width="5"/><circle cy="70" r="34" fill="{col}" {p.S} stroke-width="5"/><circle cy="62" r="10" fill="{CREAM}" {p.S} stroke-width="4"/></g>'
    return f'<g transform="scale({s})"><circle r="44" fill="none" {p.S} stroke-width="20"/><circle r="44" fill="none" stroke="#AEB9BC" stroke-width="10"/>{k(24)}{k(-20)}</g>'


def hourglass(s=1.0):
    return (f'<g transform="scale({s})">' + rect(-90, -170, 180, 26, DARKWOOD, 5, 6) + rect(-90, 144, 180, 26, DARKWOOD, 5, 6)
            + f'<path d="M-68 -144 H68 Q66 -40 12 0 Q66 40 68 144 H-68 Q-66 40 -12 0 Q-66 -40 -68 -144 Z" fill="{WHITE}" {p.S}/><path d="M-44 -80 H44 Q34 -34 0 -8 Q-34 -34 -44 -80 Z M-58 138 Q-50 84 0 74 Q50 84 58 138 Z" fill="{MUSTARD}"/></g>')


def tap(s=1.0, col="#9FB0B6"):
    return f'<g transform="scale({s})"><path d="M-200 -36 H40 Q92 -36 92 20 V56 H34 V26 Q34 18 24 18 H-200 Z" fill="{col}" {p.S}/><rect x="-86" y="-86" width="30" height="50" fill="{col}" {p.S}/><rect x="-134" y="-112" width="126" height="30" rx="14" fill="{RED}" {p.S}/></g>'


def goalframe(w=420, h=230):
    return "".join(f'<line x1="{-w / 2 + k * w / 10}" y1="{-h}" x2="{-w / 2 + k * w / 10}" y2="0" stroke="{WHITE}" stroke-width="3" opacity=".7"/>' for k in range(1, 10)) + "".join(f'<line x1="{-w / 2}" y1="{-h + k * h / 6}" x2="{w / 2}" y2="{-h + k * h / 6}" stroke="{WHITE}" stroke-width="3" opacity=".7"/>' for k in range(1, 6)) + f'<path d="M{-w / 2} 0 V{-h} H{w / 2} V0" fill="none" {p.S} stroke-width="20"/><path d="M{-w / 2} 0 V{-h} H{w / 2} V0" fill="none" stroke="{WHITE}" stroke-width="10"/>'


def hotel(s=1.0, col="#D9B98C", txt="HOTEL"):
    """A hotel front (origin = pavement)."""
    return (f'<g transform="scale({s})">' + rect(-170, -520, 340, 520, col, 6, 6) + rect(-130, -590, 260, 72, INK, 6, 8) + T(txt, 0, -536, 52, MUSTARD)
            + "".join(rect(-136 + c_ * 100, -480 + r_ * 104, 72, 70, SOFT_BLUE, 5) for r_ in range(3) for c_ in range(3)) + rect(-50, -140, 100, 140, DARKWOOD, 5) + f'<path d="M-100 -150 H100 L120 -112 H-120 Z" fill="{RED}" {p.S} stroke-width="5"/></g>')


def split_floor(sh, col0="#E9DFC4", col1="#DCE6E4", x=960):
    """Two halves of a plain wall, for a comparison."""
    sh.surface = "cream"
    sh.add(rect(-20, -20, x + 20, 1120, col0, 0) + rect(x, -20, 1960 - x, 1120, col1, 0) + f'<line x1="{x}" y1="0" x2="{x}" y2="1080" {p.S}/>')


def shake_hands(s=1.0):
    """Two sleeves meeting in a handshake, centred."""
    return (f'<g transform="scale({s})">' + rect(-250, -44, 130, 88, "#22385E", 6, 6) + rect(120, -44, 130, 88, "#22282C", 6, 6) + rect(-130, -36, 26, 72, WHITE, 5) + rect(104, -36, 26, 72, WHITE, 5)
            + f'<path d="M-104 -28 H-20 Q30 -44 60 -10 L104 -28 V28 H40 Q-10 58 -50 26 H-104 Z" fill="#FBF5E6" {p.S}/><path d="M-20 -28 Q-46 6 -14 10 Q16 6 26 -12" fill="#FBF5E6" {p.S} stroke-width="6"/></g>')


def person_card(look, w=420, h=540):
    """A drawn stand-in on a card for somebody without a usable photo."""
    return rect(-w / 2, -h / 2, w, h, CREAM, 6, 6) + rect(-w / 2 + 20, -h / 2 + 20, w - 40, h - 110, "#C7D2CE", 0, 4) + person_bg(0, h / 2 - 90, 2.6, "#22385E", look.get("skin"), look.get("hair_color"))


def headgear(s=1.0):
    """A colliery winding tower (origin = ground)."""
    return (f'<g transform="scale({s})"><path d="M-110 0 L-40 -430 H40 L110 0 M-92 -110 H92 M-74 -220 H74 M-56 -330 H56 M-92 -110 L74 -220 M92 -110 L-74 -220" fill="none" {p.S} stroke-width="14"/><path d="M40 -400 L230 0" {p.S} stroke-width="14"/>'
            f'<circle cy="-460" r="66" fill="{CREAM}" {p.S} stroke-width="10"/><path d="M-66 -460 H66 M0 -526 V-394 M-46 -506 L46 -414 M46 -506 L-46 -414" {p.S} stroke-width="5"/><circle cy="-460" r="12" fill="{INK}"/></g>')


def heart(s=1.0, col=RED):
    return f'<g transform="scale({s})"><path d="M0 60 C-90 0 -70 -70 -30 -66 Q-8 -62 0 -38 Q8 -62 30 -66 C70 -70 90 0 0 60 Z" fill="{col}" {p.S}/></g>'


def globe(r=160, sea="#A9CBD3", land_=MONEY):
    """A plain desk globe seen front-on."""
    k = r / 100
    return (f'<circle r="{r}" fill="{sea}" {p.S}/><g transform="scale({k:.2f})" fill="{land_}" stroke="none"><path d="M-62 -60 Q-30 -88 -4 -78 Q-10 -56 -26 -44 Q-30 -24 -44 -22 Q-66 -34 -78 -30 Q-76 -48 -62 -60 Z M-40 -8 Q-14 -6 -12 14 Q-22 48 -34 62 Q-46 38 -48 14 Z M18 -66 Q52 -72 74 -42 Q88 -20 84 4 Q66 0 58 -14 Q40 -20 24 -34 Z M20 -16 Q46 -18 54 4 Q48 44 34 54 Q22 30 12 6 Z"/></g>'
            f'<circle r="{r}" fill="none" {p.S}/><ellipse rx="{r * .45:.0f}" ry="{r}" fill="none" stroke="{INK}" stroke-width="3" opacity=".4"/><path d="M{-r} 0 H{r}" stroke="{INK}" stroke-width="3" opacity=".4"/>')


def server(on=True):
    return "".join(rect(-90, -260 + k * 86, 180, 74, "#3B4650", 5, 8) + "".join(f'<circle cx="{-60 + q * 26}" cy="{-223 + k * 86}" r="7" fill="{(MONEY if on else RED) if q < 2 else GREY}"/>' for q in range(4)) + rect(30, -232 + k * 86, 44, 14, GREY, 0, 5) for k in range(3))


def subscribe_button(w=560, h=150):
    return rect(-w / 2 + 8, -h / 2 + 12, w, h, INK, 0, 26, .18) + rect(-w / 2, -h / 2, w, h, "#C22A2E", 6, 26) + T("SUBSCRIBE", 0, 26, 74, WHITE)


def notes_paper(n=5):
    """A pile of papers (origin = the desk)."""
    return "".join(rect(-90 + (k * 37) % 13 - 6, -16 - k * 13, 180, 14, WHITE, 3.5, 2) for k in range(n * 2))


def safe_box(s=1.0):
    """A closed safe (origin = floor)."""
    return (f'<g transform="scale({s})">' + rect(-170, -340, 340, 320, "#6E7F86", 6, 10) + rect(-140, -310, 280, 260, "#8E9FA5", 6, 8) + f'<circle cy="-180" r="62" fill="#C6CFD1" {p.S}/>' + "".join(f'<rect x="-7" y="-58" width="14" height="116" rx="6" fill="{INK}" transform="translate(0 -180) rotate({a})"/>' for a in (0, 60, 120))
            + f'<circle cy="-180" r="16" fill="{MUSTARD}" {p.S} stroke-width="4"/>' + rect(-150, -20, 50, 20, INK, 0) + rect(100, -20, 50, 20, INK, 0) + '</g>')


def weight(txt="RISK", s=1.0):
    """An iron weight with a word on it (origin = floor)."""
    return f'<g transform="scale({s})"><path d="M-40 -210 Q-40 -260 0 -260 Q40 -260 40 -210" fill="none" {p.S} stroke-width="22"/><path d="M-90 -210 H90 L130 0 H-130 Z" fill="#4E5D62" {p.S}/>' + T(txt, 0, -76, 62, WHITE) + '</g>'


def bulb(s=1.0):
    return f'<g transform="scale({s})"><path d="M-46 -10 A50 50 0 1 1 46 -10 Q30 14 28 34 H-28 Q-30 14 -46 -10 Z" fill="{MUSTARD}" {p.S}/>' + rect(-26, 36, 52, 34, GREY, 5, 6) + '</g>'


def findings_book():
    return book("FINDINGS", 620, 760, "#38003C", f'<g transform="translate(16 -230)">{rect(-150, -66, 300, 132, WHITE, 0, 10)}{pl_badge(100, False)}</g>')


def flag_uae(w=180, h=120):
    return _fl(w, h, rect(-w / 2, -h / 2, w, h / 3, "#1F7A4A", 0) + rect(-w / 2, -h / 6, w, h / 3, WHITE, 0) + rect(-w / 2, h / 6, w, h / 3, BLACK, 0) + rect(-w / 2, -h / 2, w * .26, h, "#C8202F", 0))


def gov_building(inner=""):
    """A government building with a dome (origin = ground)."""
    return (rect(-250, -300, 500, 300, "#EFE6D2", 6) + f'<path d="M-90 -300 Q-90 -420 0 -430 Q90 -420 90 -300 Z" fill="#DCE6E4" {p.S}/>' + "".join(rect(-222 + k * 88, -250, 40, 250, WHITE, 5) for k in (0, 1, 4, 5)) + rect(-50, -130, 100, 130, DARKWOOD, 5) + rect(-7, -560, 14, 134, DARKWOOD, 0) + f'<g transform="translate(76 -510)">{inner}</g>')


def skyline_ad():
    """Towers by the Gulf: a generic Abu Dhabi skyline (origin = ground)."""
    o = ""
    for x, w, h, col in ((-560, 120, 300, "#DCE6E4"), (-420, 110, 430, "#C9D6DC"), (-290, 130, 360, "#EFE6D2"), (190, 120, 390, "#C9D6DC"), (330, 130, 300, "#EFE6D2"), (480, 110, 450, "#DCE6E4")):
        o += rect(x, -h, w, h, col, 5, 4) + "".join(rect(x + 18 + c_ * (w - 36) / 3, -h + 30 + r_ * 56, (w - 36) / 3 - 10, 32, "#8FB8C4", 0, 3) for r_ in range(int((h - 60) / 56)) for c_ in range(3))
    o += f'<path d="M-60 0 Q-150 -250 -10 -560 Q60 -300 40 0 Z" fill="#A9CBD3" {p.S}/><path d="M60 0 Q20 -240 120 -470 Q190 -220 150 0 Z" fill="#8FB8C4" {p.S}/>'
    return o


def plane():
    return f'<path d="M-150 0 Q-130 -34 -60 -34 H90 Q150 -30 164 0 Q150 22 90 22 H-120 Z" fill="{WHITE}" {p.S}/><path d="M-140 -20 L-176 -92 H-136 L-92 -34 Z" fill="{RED}" {p.S}/><path d="M-10 0 L-70 84 H-26 L60 6 Z" fill="#C9D6DC" {p.S}/>' + "".join(f'<circle cx="{-50 + k * 34}" cy="-12" r="7" fill="{INK}"/>' for k in range(5))


def medal(s=1.0):
    return f'<g transform="scale({s})"><path d="M-44 -150 L-10 -40 M44 -150 L10 -40" stroke="{RED}" stroke-width="30"/><circle r="66" fill="{GOLD}" {p.S}/><circle r="46" fill="none" {p.S} stroke-width="4"/>' + star5(0, 0, 32, INK) + "</g>"


def magnifier(s=1.0):
    return f'<g transform="scale({s})"><rect x="-13" y="96" width="26" height="150" rx="10" fill="{DARKWOOD}" {p.S} transform="rotate(-38)"/><circle r="100" fill="{WHITE}" opacity=".35"/><circle r="100" fill="none" {p.S} stroke-width="22"/><circle r="100" fill="none" stroke="#AEB9BC" stroke-width="10"/></g>'


def gauge(v=.85, r=420):
    """A dial from 0 to 100% with its needle at v (origin = the pivot)."""
    pt = lambda f, q: (q * math.cos(math.radians(180 + 180 * f)), q * math.sin(math.radians(180 + 180 * f)))
    seg = lambda a, b, col: (lambda A_, B_: f'<path d="M{A_[0]:.1f} {A_[1]:.1f} A{r} {r} 0 0 1 {B_[0]:.1f} {B_[1]:.1f}" fill="none" stroke="{col}" stroke-width="92"/>')(pt(a, r), pt(b, r))
    x, y = pt(v, r - 70)
    o = f'<path d="M{-r - 52} 0 A{r + 52} {r + 52} 0 0 1 {r + 52} 0 H{r - 52} A{r - 52} {r - 52} 0 0 0 {-r + 52} 0 Z" fill="none" {p.S} stroke-width="12"/>'
    return o + seg(0, v, MONEY) + seg(v, 1, RED) + f'<path d="M0 0 L{x:.1f} {y:.1f}" stroke="{INK}" stroke-width="18" stroke-linecap="round"/><circle r="36" fill="{MUSTARD}" {p.S}/>'


def bill(txt="", w=300, h=120, col=WHITE):
    return rect(-w / 2, -h / 2, w, h, col, 5, 6) + T(txt, 0, 16, min(46, w * .15))


def fence(w=1300, gap=300, h=420):
    """A board fence with a gap in the middle (origin = ground)."""
    o = ""
    for sg in (-1, 1):
        n = int((w - gap) / 2 / 62)
        for k in range(n):
            x = sg * (gap / 2 + 31 + k * 62)
            o += rect(x - 28, -h, 56, h, WOOD if k % 2 else "#BE9566", 5, 6)
        x0 = gap / 2 if sg > 0 else -w / 2
        o += "".join(rect(x0, -h + dy, (w - gap) / 2, 24, DARKWOOD, 5) for dy in (90, 300))
    return o


def fence_gap():
    return ""


def planks():
    """Two boards nailed across a gap."""
    n = "".join(f'<circle cx="{sx * 190}" cy="{y}" r="7" fill="{INK}"/>' for sx in (-1, 1) for y in (-90, 90))
    return rect(-230, -128, 460, 76, "#D9A25A", 6, 8) + rect(-230, 52, 460, 76, "#D9A25A", 6, 8) + n


def team_card(s=1.0):
    """A women's team photo in a frame."""
    w, h = 460, 330
    return f'<g transform="scale({s})">' + rect(-w / 2, -h / 2, w, h, CREAM, 6, 6) + rect(-w / 2 + 18, -h / 2 + 18, w - 36, h - 36, "#7FB07A", 4) + "".join(f'<g transform="translate({-140 + k * 70} {h / 2 - 20 - (k % 2) * 0}) scale(.95)">' + _woman(("#4F86C6"), SKINS[k % 5], ("#22282C", "#5A4632", "#8A6A3A")[k % 3], k) + "</g>" for k in range(5)) + "</g>"


def _woman(col, sk, hc, k=0):
    """A small bust with long hair or a bun (origin = its lower edge)."""
    back = f'<path d="M-30 -96 Q-34 -40 -26 -30 H26 Q34 -40 30 -96 Z" fill="{hc}" {p.S} stroke-width="4"/>' if k % 2 == 0 else f'<circle cy="-140" r="14" fill="{hc}" {p.S} stroke-width="4"/>'
    return back + person_bg(0, 0, 1.0, col, sk, hc)


def calculator(s=1.0):
    return f'<g transform="scale({s})">' + rect(-150, -230, 300, 460, "#3B4650", 6, 18) + rect(-120, -200, 240, 92, "#CFE0DC", 5, 8) + "".join(rect(-120 + c_ * 64, -80 + r_ * 72, 50, 54, RED if (c_, r_) == (3, 3) else CREAM, 4, 8) for r_ in range(4) for c_ in range(4)) + "</g>"


def dog(s=1.0, col="#C9A46A"):
    """A watchdog sitting, facing right (origin = ground)."""
    d = "#8A6A3A"
    return (f'<g transform="scale({s})"><path d="M-120 0 Q-150 -120 -70 -190 L20 -190 Q60 -90 56 0 Z" fill="{col}" {p.S}/><path d="M-120 -20 Q-190 -30 -190 -100" fill="none" {p.S} stroke-width="26" stroke-linecap="round"/><path d="M-120 -20 Q-190 -30 -190 -100" fill="none" stroke="{col}" stroke-width="13" stroke-linecap="round"/>'
            + rect(-4, -120, 34, 120, col, 6, 10) + rect(36, -120, 34, 120, col, 6, 10)
            + f'<path d="M-30 -330 Q20 -372 78 -336 L150 -300 Q164 -276 140 -262 L70 -240 Q30 -170 -30 -196 Q-66 -260 -30 -330 Z" fill="{col}" {p.S}/><path d="M-22 -334 Q-70 -330 -66 -246 Q-30 -240 -6 -290 Z" fill="{d}" {p.S}/><circle cx="62" cy="-300" r="8" fill="{INK}"/><circle cx="148" cy="-288" r="13" fill="{INK}"/><path d="M84 -258 Q110 -256 126 -266" fill="none" {p.S} stroke-width="5"/>'
            + rect(-44, -212, 104, 26, RED, 5, 10) + f'<circle cx="20" cy="-176" r="16" fill="{MUSTARD}" {p.S} stroke-width="4"/></g>')


def die(n=5, s=1.0):
    q = {5: ((-1, -1), (1, -1), (0, 0), (-1, 1), (1, 1)), 6: ((-1, -1), (1, -1), (-1, 0), (1, 0), (-1, 1), (1, 1))}[n]
    return f'<g transform="scale({s})">' + rect(-140, -140, 280, 280, WHITE, 7, 34) + "".join(f'<circle cx="{x * 74}" cy="{y * 74}" r="24" fill="{INK}"/>' for x, y in q) + "</g>"


def cup(s=1.0, kind="big"):
    return f'<g transform="scale({s})">{Y.trophy(kind)}</g>'


def result(c, sh, a, b, sa, sb, t=None, ts=None, y=520, h=230):
    """A result: two badges and the score between them (ts = when the score lands)."""
    sh.add(rect(330, y - 210, 1260, 420, CREAM, 6, 20))
    c.item(sh, badge(a, h) if isinstance(a, str) and a[0] != "<" else a, 560, y, 1, t)
    c.item(sh, badge(b, h) if isinstance(b, str) and b[0] != "<" else b, 1360, y, 1, t)
    c.item(sh, T(f"{sa}–{sb}", 0, 56, 170), 960, y, 1, ts, "pop")


def bell(s=1.0, col=MUSTARD):
    """An alarm bell on a wall (origin = its centre)."""
    return f'<g transform="scale({s})">' + rect(-120, -30, 240, 60, INK2, 6, 14) + f'<circle r="130" fill="{col}" {p.S}/><circle r="86" fill="none" {p.S} stroke-width="4"/><circle r="26" fill="{INK}"/>' + "</g>"


def umbrella(s=1.0, col=RED):
    return (f'<g transform="scale({s})"><path d="M0 -10 V300 q0 40 36 40 q34 0 34 -36" fill="none" stroke="{INK}" stroke-width="14" stroke-linecap="round"/>'
            f'<path d="M-330 0 A330 270 0 0 1 330 0 Q275 -46 220 0 Q165 -46 110 0 Q55 -46 0 0 Q-55 -46 -110 0 Q-165 -46 -220 0 Q-275 -46 -330 0 Z" fill="{col}" {p.S}/><path d="M-110 0 Q-90 -190 0 -270 Q90 -190 110 0" fill="none" {p.S} stroke-width="5"/></g>')


def table_rows(rows, w=1100, h=84, mark=None, col="#F0C9BF"):
    """League-table rows: (position, svg or name, points)."""
    o = ""
    for k, (n, inner, pts) in enumerate(rows):
        y = k * h
        o += rect(-w / 2, y - h / 2, w, h - 8, col if n == mark else CREAM, 5, 6) + T(str(n), -w / 2 + 70, y + 12, 48) + f'<g transform="translate({-w / 2 + 180} {y - 4})">{inner}</g>' + rect(-w / 2 + 250, y - 14, 420, 18, INK2, 0, 8, .25) + (T(str(pts), w / 2 - 80, y + 12, 48) if pts != "" else "")
    return o


def bridge(s=1.0, col=BRICK):
    """A small arched bridge (origin = middle of its deck)."""
    return f'<g transform="scale({s})"><path d="M-420 60 Q0 -150 420 60 V110 H330 Q0 -60 -330 110 H-420 Z" fill="{col}" {p.S}/>' + "".join(f'<path d="M{x} {-46 + abs(x) ** 2 * .00062:.0f} V{-104 + abs(x) ** 2 * .00062:.0f}" stroke="{INK}" stroke-width="10"/>' for x in (-300, -200, -100, 0, 100, 200, 300)) + f'<path d="M-340 -36 Q0 -172 340 -36" fill="none" stroke="{INK}" stroke-width="10"/></g>'


def sun(r=110):
    return f'<circle r="{r}" fill="{GOLD}" {p.S}/>'


def clock(s=1.0, h=10, m=10):
    a = lambda d, l: f'<path d="M0 0 L{l * math.sin(math.radians(d)):.0f} {-l * math.cos(math.radians(d)):.0f}" stroke="{INK}" stroke-width="16" stroke-linecap="round"/>'
    return f'<g transform="scale({s})"><circle r="200" fill="{WHITE}" {p.S}/>' + "".join(f'<path d="M0 -176 V-150" stroke="{INK}" stroke-width="10" transform="rotate({k * 30})"/>' for k in range(12)) + a(h * 30 + m / 2, 95) + a(m * 6, 140) + f'<circle r="16" fill="{RED}"/></g>'


def ball_(r=100, inner=""):
    return p.football(r) + inner


def sapling(s=1.0):
    return f'<g transform="scale({s})"><path d="M0 0 V-150" stroke="{INK}" stroke-width="12"/><path d="M0 -90 Q-90 -100 -100 -180 Q-20 -180 0 -90 Z" fill="{MONEY}" {p.S}/><path d="M0 -130 Q80 -140 96 -220 Q10 -220 0 -130 Z" fill="{MONEY}" {p.S}/></g>'


def tree(s=1.0):
    crown = [(-90, -250, 105), (90, -250, 105), (0, -360, 130)]       # outline first, then the green: one clean silhouette
    return (f'<g transform="scale({s})">' + rect(-26, -190, 52, 190, DARKWOOD, 5) + "".join(f'<circle cx="{x}" cy="{y}" r="{r + 4}" fill="{INK}"/>' for x, y, r in crown)
            + "".join(f'<circle cx="{x}" cy="{y}" r="{r - 1}" fill="{MONEY}"/>' for x, y, r in crown) + "</g>")


def cloche(s=1.0):
    """A silver dome on a plate (hospitality); origin = the plate's foot."""
    return f'<g transform="scale({s})"><path d="M-120 -26 A120 120 0 0 1 120 -26 Z" fill="#C9D3D6" {p.S}/><circle cy="-158" r="14" fill="#C9D3D6" {p.S}/><path d="M-78 -60 A84 84 0 0 1 -30 -114" fill="none" stroke="{WHITE}" stroke-width="10" stroke-linecap="round"/>' + rect(-150, -26, 300, 22, WHITE, 6, 11) + "</g>"
