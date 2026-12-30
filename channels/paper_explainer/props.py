"""Props and icons in the channel's line style: deep-teal outlines (6 px, round joins), flat fills from the
palette, drawn around their own origin. Each function returns an SVG fragment string."""
from __future__ import annotations

import math

INK = "#165A5C"
INK2 = "#3E7F80"
CREAM = "#FBF5E6"
PAPER = "#F2EAD3"
PAPER2 = "#E6DBBE"
MUSTARD = "#E3B14B"
MONEY = "#5C9A57"
BRICK = "#C75D4D"
SKY = "#6E9BC4"
WOOD = "#9C6B45"
BLUSH = "#E9A99A"

S = f'stroke="{INK}" stroke-width="6" stroke-linejoin="round" stroke-linecap="round"'


def _t(txt, x=0, y=0, size=48, fill=INK, w=900, anchor="middle", extra=""):
    return (f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-family="Nunito" font-weight="{w}" font-size="{size}" '
            f'fill="{fill}" {extra}>{txt}</text>')


def shadow(rx=120, ry=16, y=0):
    return f'<ellipse cx="0" cy="{y}" rx="{rx}" ry="{ry}" fill="{INK}" opacity="0.12"/>'


_BALLS = __import__("itertools").count(1)


def football(r=60):
    q = f"{r}_{next(_BALLS)}"          # every ball its own clip id: a shared id points into a hidden shot and the pattern vanishes
    # classic ball: cream with ink pentagons
    pent = []
    for k in range(5):
        a = math.radians(-90 + k * 72)
        cx, cy = r * 0.62 * math.cos(a), r * 0.62 * math.sin(a)
        pts = " ".join(f"{cx + r * .2 * math.cos(math.radians(-90 + j * 72 + k * 72 + 36)):.1f},"
                       f"{cy + r * .2 * math.sin(math.radians(-90 + j * 72 + k * 72 + 36)):.1f}" for j in range(5))
        pent.append(f'<polygon points="{pts}" fill="{INK}"/>')
    c = " ".join(f"{r * .26 * math.cos(math.radians(-90 + j * 72)):.1f},{r * .26 * math.sin(math.radians(-90 + j * 72)):.1f}" for j in range(5))
    return (f'<clipPath id="fbc{q}"><circle r="{r}"/></clipPath><circle r="{r}" fill="{CREAM}"/>'
            f'<g clip-path="url(#fbc{q})">{"".join(pent)}<polygon points="{c}" fill="{INK}"/></g>'
            f'<circle r="{r}" fill="none" {S}/>')


def bulb(glow=True):
    rays = "".join(f'<line x1="{math.cos(math.radians(a)) * 96:.0f}" y1="{math.sin(math.radians(a)) * 96 - 30:.0f}" '
                   f'x2="{math.cos(math.radians(a)) * 130:.0f}" y2="{math.sin(math.radians(a)) * 130 - 30:.0f}" {S} stroke-width="8"/>'
                   for a in (-90, -140, -40, -180, 0)) if glow else ""
    return (f'<g class="rays">{rays}</g>'
            f'<path d="M-52 -30 C-52 -96 52 -96 52 -30 C52 6 26 20 22 48 L-22 48 C-26 20 -52 6 -52 -30 Z" fill="{MUSTARD}" {S}/>'
            f'<path d="M-14 -20 q14 -20 28 0" fill="none" stroke="{CREAM}" stroke-width="7" stroke-linecap="round" opacity=".8"/>'
            f'<rect x="-24" y="48" width="48" height="16" rx="4" fill="{INK2}" {S}/>'
            f'<rect x="-20" y="64" width="40" height="14" rx="5" fill="{INK2}" {S}/>')


def calendar(top="2025", big="", w=260, h=250, tab=BRICK):
    return (f'<rect x="{-w / 2 + 10}" y="{-h / 2 + 12}" width="{w}" height="{h}" rx="22" fill="{INK}" opacity=".15"/>'
            f'<rect x="{-w / 2}" y="{-h / 2}" width="{w}" height="{h}" rx="22" fill="{CREAM}" {S}/>'
            f'<path d="M{-w / 2} {-h / 2 + 22} q0 -22 22 -22 h{w - 44} q22 0 22 22 v52 h{-w} z" fill="{tab}" {S}/>'
            + "".join(f'<rect x="{x - 7}" y="{-h / 2 - 22}" width="14" height="40" rx="7" fill="{INK}"/>' for x in (-w / 4, w / 4))
            + _t(top, 0, -h / 2 + 58, min(44, (w - 36) / (0.72 * max(1, len(top)))), CREAM)      # text fits the card
            + (_t(big, 0, h / 2 - 50, min(110 if len(big) <= 3 and big.isdigit() else 84, (w - 44) / (0.66 * max(1, len(big)) + .12 * sum(q in "MWR" for q in big)))) if big else ""))


def pin(color=BRICK, s=1.0):
    return (f'<g transform="scale({s})"><ellipse cx="0" cy="0" rx="26" ry="8" fill="{INK}" opacity=".18"/>'
            f'<path d="M0 0 C-12 -30 -46 -56 -46 -92 A46 46 0 1 1 46 -92 C46 -56 12 -30 0 0 Z" fill="{color}" {S}/>'
            f'<circle cx="0" cy="-92" r="17" fill="{CREAM}" {S} stroke-width="5"/></g>')


def car(color=MUSTARD):
    return (shadow(150, 12, 4) +
            f'<path d="M-150 -30 L-150 -70 Q-150 -84 -134 -86 L-84 -90 L-46 -138 Q-36 -150 -20 -150 L66 -150 Q84 -150 96 -136 L128 -92 '
            f'L140 -88 Q156 -84 156 -66 L156 -30 Z" fill="{color}" {S}/>'
            f'<path d="M-66 -92 L-34 -134 L12 -134 L12 -92 Z M28 -92 L28 -134 L66 -134 Q78 -134 86 -124 L108 -92 Z" fill="{CREAM}" {S} stroke-width="5"/>'
            f'<rect x="140" y="-80" width="16" height="12" rx="3" fill="{CREAM}"/>'
            + "".join(f'<g transform="translate({x} -28)"><g class="wheel"><circle r="34" fill="{INK}"/><circle r="14" fill="{CREAM}"/>'
                      f'<line x1="0" y1="-14" x2="0" y2="14" stroke="{INK}" stroke-width="4"/></g></g>' for x in (-88, 96)))


def clock(r=90):
    ticks = "".join(f'<line x1="{math.cos(math.radians(a * 30)) * r * .78:.0f}" y1="{math.sin(math.radians(a * 30)) * r * .78:.0f}" '
                    f'x2="{math.cos(math.radians(a * 30)) * r * .9:.0f}" y2="{math.sin(math.radians(a * 30)) * r * .9:.0f}" {S} stroke-width="5"/>' for a in range(12))
    return (f'<circle r="{r}" fill="{CREAM}" {S} stroke-width="8"/>{ticks}'
            f'<line class="hand-m" x1="0" y1="0" x2="0" y2="{-r * .7:.0f}" {S} stroke-width="8"/>'
            f'<line x1="0" y1="0" x2="{r * .4:.0f}" y2="0" {S} stroke-width="8"/><circle r="9" fill="{INK}"/>')


def duomo(w=340):
    # Gothic cathedral silhouette: many spires
    sp = []
    xs = [-150, -112, -76, -40, 0, 40, 76, 112, 150]
    hs = [150, 190, 170, 210, 300, 210, 170, 190, 150]
    for x, h in zip(xs, hs):
        sp.append(f'<path d="M{x - 9} -100 L{x} {-h} L{x + 9} -100 Z" fill="{CREAM}" {S} stroke-width="5"/>')
    body = (f'<path d="M-170 0 L-170 -110 L-90 -110 L-90 -150 L0 -200 L90 -150 L90 -110 L170 -110 L170 0 Z" fill="{CREAM}" {S}/>'
            f'<path d="M-24 0 L-24 -60 Q0 -90 24 -60 L24 0" fill="{INK2}" {S} stroke-width="5"/>'
            + "".join(f'<path d="M{x - 12} -40 L{x - 12} -80 Q{x} -96 {x + 12} -80 L{x + 12} -40 Z" fill="{INK2}" {S} stroke-width="4"/>'
                      for x in (-120, -64, 64, 120))
            + f'<circle cx="0" cy="-140" r="16" fill="{MUSTARD}" {S} stroke-width="4"/>')
    return f'<g transform="scale({w / 340})">{"".join(sp)}{body}<line x1="0" y1="-300" x2="0" y2="-330" {S}/>' \
           f'<circle cx="0" cy="-336" r="9" fill="{MUSTARD}" {S} stroke-width="4"/></g>'


def lake_town(w=360):
    return (f'<g transform="scale({w / 360})">'
            f'<path d="M-190 -40 L-110 -230 L-40 -120 L20 -260 L110 -100 L150 -170 L200 -40 Z" fill="{INK2}" {S}/>'
            f'<path d="M20 -260 L-4 -206 L20 -214 L40 -196 Z M-110 -230 L-128 -188 L-110 -196 L-94 -182 Z" fill="{CREAM}"/>'
            f'<path d="M-200 -40 Q0 -60 200 -40 L200 10 L-200 10 Z" fill="{SKY}" {S}/>'
            f'<path d="M-140 -16 q20 -8 40 0 M40 -22 q20 -8 40 0 M-40 -4 q20 -8 40 0" fill="none" stroke="{CREAM}" stroke-width="5" stroke-linecap="round"/>'
            + "".join(f'<g transform="translate({x} -44)"><rect x="-22" y="-56" width="44" height="56" fill="{c}" {S} stroke-width="5"/>'
                      f'<path d="M-28 -54 L0 -80 L28 -54 Z" fill="{BRICK}" {S} stroke-width="5"/>'
                      f'<rect x="-8" y="-38" width="16" height="18" fill="{INK}"/></g>'
                      for x, c in ((-150, MUSTARD), (-100, CREAM), (130, BLUSH)))
            + '</g>')


def road(path_d: str, length=2400, id_="road"):
    return (f'<path d="{path_d}" fill="none" stroke="{INK}" stroke-width="44" stroke-linecap="round" opacity=".14"/>'
            f'<path id="{id_}" d="{path_d}" fill="none" stroke="{INK}" stroke-width="10" stroke-linecap="round" '
            f'stroke-dasharray="{length}" stroke-dashoffset="0"/>')


def letter(lines=("VENUE:",), stamp_text=""):
    return (f'<rect x="-250" y="-170" width="500" height="340" rx="18" fill="{INK}" opacity=".14" transform="translate(12 14)"/>'
            f'<rect x="-250" y="-170" width="500" height="340" rx="18" fill="{CREAM}" {S}/>'
            f'<rect x="-200" y="-120" width="140" height="22" rx="11" fill="{INK2}" opacity=".5"/>'
            f'<rect x="-200" y="-82" width="260" height="14" rx="7" fill="{INK2}" opacity=".3"/>'
            f'<rect x="-200" y="-56" width="220" height="14" rx="7" fill="{INK2}" opacity=".3"/>'
            f'<g transform="translate(160 -100)"><rect x="-44" y="-50" width="88" height="100" rx="6" fill="{SKY}" {S} stroke-width="5"/>'
            f'{_t("A", 0, 22, 56, CREAM)}</g>'
            + "".join(_t(l, -200, 40 + k * 90, 74, INK, anchor="start") for k, l in enumerate(lines)))


def stamp_x(size=150, color=BRICK):
    s = size
    return (f'<g opacity=".95"><path d="M{-s} {-s} L{s} {s} M{s} {-s} L{-s} {s}" stroke="{color}" stroke-width="{s * .28:.0f}" stroke-linecap="round"/></g>')


def tick(size=120, color=MONEY):
    s = size
    return f'<path d="M{-s} 0 L{-s * .3} {s * .7} L{s} {-s * .8}" fill="none" stroke="{color}" stroke-width="{s * .28:.0f}" stroke-linecap="round" stroke-linejoin="round"/>'


def plane(color=CREAM):
    return (f'<g transform="rotate(90)"><path d="M0 -70 C10 -70 12 -50 12 -30 L70 10 L70 24 L12 8 L10 46 L30 62 L30 72 L0 64 '
            f'L-30 72 L-30 62 L-10 46 L-12 8 L-70 24 L-70 10 L-12 -30 C-12 -50 -10 -70 0 -70 Z" fill="{color}" {S} stroke-width="5"/></g>')


def stadium(w=640, roof=INK, towers=False, crowd=True, lights=True):
    """Front-on stadium bowl. towers=True adds cylindrical spiral towers and red roof girders (a San Siro-like silhouette)."""
    k = w / 640
    out = [f'<g transform="scale({k:.3f})">', shadow(330, 22, 4)]
    if towers:
        for x in (-300, -150, 150, 300):
            out.append(f'<rect x="{x - 30}" y="-250" width="60" height="250" rx="10" fill="{INK2}" {S}/>'
                       + "".join(f'<path d="M{x - 30} {-30 - j * 44} L{x + 30} {-52 - j * 44}" stroke="{CREAM}" stroke-width="6" opacity=".7"/>' for j in range(5)))
    out.append(f'<path d="M-320 0 L-320 -150 Q0 -210 320 -150 L320 0 Z" fill="{CREAM}" {S}/>')
    if crowd:
        cols = (BRICK, MUSTARD, SKY, MONEY, INK2)
        dots = []
        for row in range(3):
            for j in range(26):
                x = -280 + j * 22.4
                y = -150 + row * 26 + abs(x) * 0.06
                dots.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="8" fill="{cols[(j * 7 + row * 3) % 5]}"/>')
        out.append("".join(dots))
    out.append(f'<path d="M-320 -60 Q0 -110 320 -60" fill="none" {S} stroke-width="5"/>')
    for x in range(-280, 300, 70):
        out.append(f'<rect x="{x}" y="-48" width="34" height="48" rx="6" fill="{INK2}" opacity=".85"/>')
    out.append(f'<path d="M-340 -160 Q0 -232 340 -160 L340 -184 Q0 -258 -340 -184 Z" fill="{roof}" {S}/>')
    if towers:
        out.append(f'<path d="M-260 -215 L-170 -238 M-90 -246 L0 -252 L90 -246 M170 -238 L260 -215" stroke="{BRICK}" stroke-width="16" stroke-linecap="round"/>'
                   + "".join(f'<rect x="{x - 12}" y="-262" width="24" height="40" fill="{BRICK}" {S} stroke-width="4"/>' for x in (-200, 0, 200)))
    if lights:
        for x in (-300, 300):
            out.append(f'<line x1="{x}" y1="-190" x2="{x}" y2="-300" {S}/><rect x="{x - 30}" y="-330" width="60" height="34" rx="6" fill="{MUSTARD}" {S} stroke-width="5"/>')
    out.append("</g>")
    return "".join(out)


def firework(r=120, color=MUSTARD):
    rays = []
    for k in range(12):
        a = math.radians(k * 30)
        rays.append(f'<line x1="{math.cos(a) * r * .35:.0f}" y1="{math.sin(a) * r * .35:.0f}" x2="{math.cos(a) * r:.0f}" '
                    f'y2="{math.sin(a) * r:.0f}" stroke="{color}" stroke-width="10" stroke-linecap="round"/>'
                    f'<circle cx="{math.cos(a) * r * 1.16:.0f}" cy="{math.sin(a) * r * 1.16:.0f}" r="7" fill="{color}"/>')
    return "".join(rays)


def snowflake(r=40, color=CREAM):
    arms = "".join(f'<g transform="rotate({k * 60})"><line x1="0" y1="0" x2="0" y2="{-r}" stroke="{color}" stroke-width="7" stroke-linecap="round"/>'
                   f'<path d="M{-r * .3:.0f} {-r * .75:.0f} L0 {-r * .5:.0f} L{r * .3:.0f} {-r * .75:.0f}" fill="none" stroke="{color}" stroke-width="6" stroke-linecap="round"/></g>' for k in range(6))
    return arms


def torch():
    return (f'<path d="M-30 -40 L30 -40 L16 120 L-16 120 Z" fill="{MUSTARD}" {S}/>'
            f'<rect x="-40" y="-56" width="80" height="22" rx="8" fill="{INK2}" {S}/>'
            f'<path d="M0 -190 C40 -150 50 -110 30 -74 C24 -100 10 -104 6 -120 C0 -96 -20 -96 -24 -72 C-48 -110 -30 -150 0 -190 Z" fill="{BRICK}" {S}/>'
            f'<path d="M0 -130 C14 -112 16 -92 6 -76 C0 -88 -8 -88 -12 -76 C-20 -96 -10 -114 0 -130 Z" fill="{MUSTARD}"/>')


def tv(w=260, h=170, screen=SKY, inner=""):
    return (f'<rect x="{-w / 2 + 10}" y="{-h / 2 + 12}" width="{w}" height="{h}" rx="20" fill="{INK}" opacity=".15"/>'
            f'<rect x="{-w / 2}" y="{-h / 2}" width="{w}" height="{h}" rx="20" fill="{INK}" {S}/>'
            f'<rect x="{-w / 2 + 16}" y="{-h / 2 + 16}" width="{w - 32}" height="{h - 32}" rx="10" fill="{screen}"/>'
            f'{inner}'
            f'<path d="M-30 {h / 2} L-50 {h / 2 + 34} M30 {h / 2} L50 {h / 2 + 34}" {S}/>')


def pitch_mini(w=200, h=120):
    return (f'<rect x="{-w / 2}" y="{-h / 2}" width="{w}" height="{h}" fill="{MONEY}"/>'
            f'<rect x="{-w / 2 + 10}" y="{-h / 2 + 10}" width="{w - 20}" height="{h - 20}" fill="none" stroke="{CREAM}" stroke-width="4"/>'
            f'<line x1="0" y1="{-h / 2 + 10}" x2="0" y2="{h / 2 - 10}" stroke="{CREAM}" stroke-width="4"/>'
            f'<circle r="{h * .18:.0f}" fill="none" stroke="{CREAM}" stroke-width="4"/>')


def euro_coin(r=60):
    return (f'<circle r="{r}" fill="{MUSTARD}" {S}/><circle r="{r * .74:.0f}" fill="none" stroke="{INK}" stroke-width="4" opacity=".5"/>'
            + _t("€", 0, r * .36, r * 1.05, INK))


def cash_stack(n=5, w=240):
    out = [shadow(w * .6, 14, 4)]
    for k in range(n):
        y = -k * 30
        out.append(f'<rect x="{-w / 2}" y="{y - 30}" width="{w}" height="30" rx="6" fill="{MONEY}" {S} stroke-width="5"/>'
                   f'<rect x="{-w * .12:.0f}" y="{y - 30}" width="{w * .24:.0f}" height="30" fill="{CREAM}" opacity=".8"/>')
    return "".join(out)


def money_bag(label="€"):
    return (shadow(120, 14, 4) +
            f'<path d="M-40 -170 Q0 -150 40 -170 L24 -130 Q110 -100 110 -30 Q110 0 80 0 L-80 0 Q-110 0 -110 -30 Q-110 -100 -24 -130 Z" fill="{MONEY}" {S}/>'
            f'<path d="M-30 -132 Q0 -120 30 -132" fill="none" {S} stroke-width="8"/>' + _t(label, 0, -34, 92, CREAM))


def pie(frac=0.1, r=170, color=MUSTARD, base=INK2, slot=None):
    a = 2 * math.pi * frac
    x, y = r * math.sin(a), -r * math.cos(a)
    large = 1 if frac > .5 else 0
    return (f'<circle r="{r}" fill="{base}" {S}/>'
            f'<g class="slice"><path d="M0 0 L0 {-r} A{r} {r} 0 {large} 1 {x:.1f} {y:.1f} Z" fill="{slot or color}" {S}/></g>')


def briefcase(color=WOOD):
    return (f'<path d="M-40 -110 L-40 -136 Q-40 -150 -26 -150 L26 -150 Q40 -150 40 -136 L40 -110" fill="none" {S} stroke-width="10"/>'
            f'<rect x="-120" y="-112" width="240" height="160" rx="18" fill="{color}" {S}/>'
            f'<line x1="-120" y1="-50" x2="120" y2="-50" {S}/><rect x="-20" y="-64" width="40" height="30" rx="6" fill="{MUSTARD}" {S} stroke-width="5"/>')


def blueprint(w=720, h=440):
    grid = "".join(f'<line x1="{-w / 2 + 20}" y1="{y}" x2="{w / 2 - 20}" y2="{y}" stroke="{CREAM}" stroke-width="2" opacity=".25"/>'
                   for y in range(int(-h / 2 + 40), int(h / 2 - 20), 40))
    grid += "".join(f'<line x1="{x}" y1="{-h / 2 + 20}" x2="{x}" y2="{h / 2 - 20}" stroke="{CREAM}" stroke-width="2" opacity=".25"/>'
                    for x in range(int(-w / 2 + 40), int(w / 2 - 20), 40))
    return (f'<rect x="{-w / 2 + 12}" y="{-h / 2 + 14}" width="{w}" height="{h}" rx="10" fill="{INK}" opacity=".18"/>'
            f'<rect x="{-w / 2}" y="{-h / 2}" width="{w}" height="{h}" rx="10" fill="#3F6E96" {S}/>{grid}'
            f'<rect x="{-w / 2 - 26}" y="{-h / 2 - 6}" width="40" height="{h + 12}" rx="20" fill="#5A88B0" {S}/>'
            f'<rect x="{w / 2 - 14}" y="{-h / 2 - 6}" width="40" height="{h + 12}" rx="20" fill="#5A88B0" {S}/>')


def stadium_plan(w=520, id_="plan", L=2600):
    """White line drawing of a modern stadium (for the blueprint), drawn on with stroke-dash."""
    a, b = w / 2, w * .3
    d = (f"M{-a} 0 A{a} {b} 0 1 0 {a} 0 A{a} {b} 0 1 0 {-a} 0 "
         f"M{-a * .72:.0f} 0 A{a * .72:.0f} {b * .66:.0f} 0 1 0 {a * .72:.0f} 0 A{a * .72:.0f} {b * .66:.0f} 0 1 0 {-a * .72:.0f} 0 "
         f"M{-a * .4:.0f} {-b * .28:.0f} L{a * .4:.0f} {-b * .28:.0f} L{a * .4:.0f} {b * .28:.0f} L{-a * .4:.0f} {b * .28:.0f} Z "
         f"M0 {-b * .28:.0f} L0 {b * .28:.0f}")
    return (f'<path id="{id_}" d="{d}" fill="none" stroke="{CREAM}" stroke-width="7" stroke-linecap="round" stroke-linejoin="round" '
            f'stroke-dasharray="{L}" stroke-dashoffset="0"/>')


def magnifier(r=90):
    return (f'<line x1="{r * .7:.0f}" y1="{r * .7:.0f}" x2="{r * 1.7:.0f}" y2="{r * 1.7:.0f}" stroke="{WOOD}" stroke-width="34" stroke-linecap="round"/>'
            f'<line x1="{r * .7:.0f}" y1="{r * .7:.0f}" x2="{r * 1.7:.0f}" y2="{r * 1.7:.0f}" fill="none" {S} stroke-width="6" opacity="0"/>'
            f'<circle r="{r}" fill="{CREAM}" fill-opacity=".35" {S} stroke-width="14"/>'
            f'<path d="M{-r * .5:.0f} {-r * .2:.0f} q {r * .2:.0f} {-r * .35:.0f} {r * .5:.0f} {-r * .32:.0f}" fill="none" stroke="{CREAM}" stroke-width="10" stroke-linecap="round"/>')


def poster(title="MILAN v COMO", sub="PERTH", w=360, h=480, id_="poster"):
    """A match poster in two halves (left/right groups) so it can be torn apart."""
    body = (f'<rect x="{-w / 2 + 12}" y="{-h / 2 + 14}" width="{w}" height="{h}" rx="10" fill="{INK}" opacity=".15"/>'
            f'<rect x="{-w / 2}" y="{-h / 2}" width="{w}" height="{h}" rx="10" fill="{CREAM}" {S}/>'
            f'<rect x="{-w / 2 + 24}" y="{-h / 2 + 24}" width="{w - 48}" height="{h * .45:.0f}" rx="8" fill="{MONEY}"/>'
            f'<g transform="translate(0 {-h * .07:.0f})">{football(54)}</g>'
            + _t(title, 0, h * .18, 44) + _t(sub, 0, h * .34, 64, BRICK))
    jag = " ".join(f"{(-8 if k % 2 else 8)},{-h / 2 + k * h / 12:.0f}" for k in range(13))
    left_clip = f'<clipPath id="{id_}-l"><polygon points="{-w / 2 - 20},{-h / 2 - 20} {jag} {-w / 2 - 20},{h / 2 + 20}"/></clipPath>'
    right_clip = f'<clipPath id="{id_}-r"><polygon points="{w / 2 + 20},{-h / 2 - 20} {jag} {w / 2 + 20},{h / 2 + 20}"/></clipPath>'
    return (f'{left_clip}{right_clip}'
            f'<g id="{id_}-L" transform="translate(0 0) rotate(0)"><g clip-path="url(#{id_}-l)">{body}</g></g>'
            f'<g id="{id_}-R" transform="translate(0 0) rotate(0)"><g clip-path="url(#{id_}-r)">{body}</g></g>')


def table(rows, hl=None, w=620):
    h = 70 + len(rows) * 64
    out = [f'<rect x="{-w / 2 + 12}" y="{-h / 2 + 14}" width="{w}" height="{h}" rx="20" fill="{INK}" opacity=".15"/>',
           f'<rect x="{-w / 2}" y="{-h / 2}" width="{w}" height="{h}" rx="20" fill="{CREAM}" {S}/>',
           f'<path d="M{-w / 2} {-h / 2 + 20} q0 -20 20 -20 h{w - 40} q20 0 20 20 v44 h{-w} z" fill="{INK}"/>',
           _t("TEAM", -w / 2 + 110, -h / 2 + 46, 30, CREAM, anchor="middle"), _t("PTS", w / 2 - 70, -h / 2 + 46, 30, CREAM)]
    for k, (pos, team, pts, col) in enumerate(rows):
        y = -h / 2 + 64 + k * 64
        if hl is not None and k in hl:
            out.append(f'<rect x="{-w / 2 + 8}" y="{y + 4}" width="{w - 16}" height="56" rx="10" fill="{MUSTARD}" opacity=".55"/>')
        out.append(_t(pos, -w / 2 + 40, y + 46, 34, INK2) + f'<rect x="{-w / 2 + 76}" y="{y + 16}" width="30" height="34" rx="6" fill="{col}" {S} stroke-width="4"/>'
                   + _t(team, -w / 2 + 126, y + 46, 38, INK, anchor="start") + _t(pts, w / 2 - 70, y + 46, 38))
    return "".join(out)


def bolt(color=MUSTARD, s=1.0):
    return f'<path transform="scale({s})" d="M20 -120 L-50 10 L-4 10 L-24 120 L52 -20 L6 -20 Z" fill="{color}" {S}/>'


def vs_badge(r=80):
    return f'<circle r="{r}" fill="{INK}" {S}/>' + _t("VS", 0, r * .36, r, CREAM)


def flag_it(w=150, h=100):
    return (f'<rect x="{-w / 2}" y="{-h / 2}" width="{w / 3:.1f}" height="{h}" fill="{MONEY}"/>'
            f'<rect x="{-w / 6:.1f}" y="{-h / 2}" width="{w / 3:.1f}" height="{h}" fill="{CREAM}"/>'
            f'<rect x="{w / 6:.1f}" y="{-h / 2}" width="{w / 3:.1f}" height="{h}" fill="{BRICK}"/>'
            f'<rect x="{-w / 2}" y="{-h / 2}" width="{w}" height="{h}" fill="none" {S} stroke-width="5"/>')


def question(size=160, color=MUSTARD):
    return _t("?", 0, size * .36, size, color, extra=f'stroke="{INK}" stroke-width="6" paint-order="stroke"')


def sparkle_star(r=30, color=MUSTARD):
    return f'<path d="M0 {-r} Q{r * .15:.1f} {-r * .15:.1f} {r} 0 Q{r * .15:.1f} {r * .15:.1f} 0 {r} Q{-r * .15:.1f} {r * .15:.1f} {-r} 0 Q{-r * .15:.1f} {-r * .15:.1f} 0 {-r} Z" fill="{color}"/>'


def handshake_burst():
    return "".join(f'<line x1="{math.cos(math.radians(a)) * 70:.0f}" y1="{math.sin(math.radians(a)) * 70:.0f}" '
                   f'x2="{math.cos(math.radians(a)) * 104:.0f}" y2="{math.sin(math.radians(a)) * 104:.0f}" stroke="{MUSTARD}" stroke-width="9" stroke-linecap="round"/>'
                   for a in (-150, -120, -90, -60, -30))


def reject_chip(r=30):
    """A small red ✕ chip: says 'not this one' without covering the picture (owner, 2026-12-16)."""
    return (f'<circle r="{r}" fill="{BRICK}" {S} stroke-width="5"/>'
            f'<path d="M{-r * .38:.1f} {-r * .38:.1f} L{r * .38:.1f} {r * .38:.1f} M{r * .38:.1f} {-r * .38:.1f} L{-r * .38:.1f} {r * .38:.1f}" '
            f'stroke="{CREAM}" stroke-width="{r * .22:.1f}" stroke-linecap="round"/>')


def tick_chip(r=30):
    return (f'<circle r="{r}" fill="{MONEY}" {S} stroke-width="5"/>'
            f'<path d="M{-r * .42:.1f} 0 L{-r * .1:.1f} {r * .32:.1f} L{r * .45:.1f} {-r * .35:.1f}" fill="none" '
            f'stroke="{CREAM}" stroke-width="{r * .22:.1f}" stroke-linecap="round" stroke-linejoin="round"/>')


def tower(floors=10, w=260, fh=46, hl_id=None, logo_svg=""):
    """A company as a ten-storey building; the top floor is a separate group (hl_id) so it can light up."""
    out = [shadow(w * .75, 14, 4), f'<rect x="{-w / 2}" y="{-floors * fh - 20}" width="{w}" height="{floors * fh + 20}" rx="6" fill="{CREAM}" {S}/>']
    for k in range(floors):
        y = -(k + 1) * fh
        g = "".join(f'<rect x="{-w / 2 + 18 + j * (w - 36) / 4:.0f}" y="{y + 10}" width="{(w - 36) / 4 - 12:.0f}" height="{fh - 20}" rx="3" fill="{SKY}"/>' for j in range(4))
        out.append(g)
        if k == floors - 1 and hl_id:
            lit = "".join(f'<rect x="{-w / 2 + 18 + j * (w - 36) / 4:.0f}" y="{y + 10}" width="{(w - 36) / 4 - 12:.0f}" height="{fh - 20}" rx="3" fill="{MUSTARD}"/>' for j in range(4))
            out.append(f'<g id="{hl_id}" opacity="0"><rect x="{-w / 2 + 4}" y="{y + 2}" width="{w - 8}" height="{fh - 4}" rx="4" fill="#F3DE8A"/>{lit}</g>')
        out.append(f'<line x1="{-w / 2}" y1="{y}" x2="{w / 2}" y2="{y}" stroke="{INK}" stroke-width="2.5" opacity=".5"/>')
    out.append(f'<rect x="-34" y="-58" width="68" height="58" fill="{INK2}" {S} stroke-width="4"/>')
    out.append(f'<path d="M{-w / 2 - 14} {-floors * fh - 20} L{w / 2 + 14} {-floors * fh - 20} L{w / 2} {-floors * fh - 44} L{-w / 2} {-floors * fh - 44} Z" fill="{INK2}" {S} stroke-width="5"/>')
    out.append(logo_svg)
    return "".join(out)


def podium_steps(labels=("2", "1", "3"), heights=(220, 320, 150), w=300):
    out = []
    for k, (lb, h) in enumerate(zip(labels, heights)):
        x = (k - 1) * w
        out.append(f'<rect x="{x - w / 2}" y="{-h}" width="{w}" height="{h}" fill="{CREAM if k != 1 else MUSTARD}" {S}/>'
                   + _t(lb, x, -h + 90, 90, INK))
    return "".join(out)


def flag(colors, w=120, h=80, vertical=True):
    n = len(colors)
    if vertical:
        bars = "".join(f'<rect x="{-w / 2 + k * w / n:.1f}" y="{-h / 2}" width="{w / n + .5:.1f}" height="{h}" fill="{c}"/>' for k, c in enumerate(colors))
    else:
        bars = "".join(f'<rect x="{-w / 2}" y="{-h / 2 + k * h / n:.1f}" width="{w}" height="{h / n + .5:.1f}" fill="{c}"/>' for k, c in enumerate(colors))
    return bars + f'<rect x="{-w / 2}" y="{-h / 2}" width="{w}" height="{h}" fill="none" {S} stroke-width="4"/>'
