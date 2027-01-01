"""The film's places, each a full 1920×1080 set (always shown whole: no zooms). Most return nothing and draw into the
shot; a few return a `front` layer to add after the characters (table tops, counters)."""
from common import *  # noqa: F401,F403

# the home crowd: soft tints on a sand stand, so the red shirts in front stay the strongest colour (owner, 2026-12-23)
CROWD = ("#D9948A", "#E8C3B6", WHITE, "#C9847C", "#B9CDD0", "#E8C3B6")
WOODWALL, CREAMWALL, BRICKRED = "#D3B78F", "#EADFC3", "#D08E78"


def rect(x, y, w, h, fill, sw=5, rx=0, op=None):
    st = f'{p.S} stroke-width="{sw}"' if sw else ""
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" {st}{f" opacity=\"{op}\"" if op else ""}/>'


def base(sh, wall=CREAMWALL, floor="#C9B994", horizon=800, surface="wall", skirt=True):
    sh.surface = surface
    sh.add(rect(0, 0, 1920, horizon, wall, 0) + rect(0, horizon, 1920, 1080 - horizon, floor, 0)
           + (rect(0, horizon - 22, 1920, 22, "#FBF5E6", 0, op=.55) if skirt else "")
           + f'<line x1="0" y1="{horizon}" x2="1920" y2="{horizon}" {p.S} stroke-width="5"/>')


def lamp(x, y=0, l=150, col=MUSTARD, glow=True):
    return (f'<line x1="{x}" y1="{y}" x2="{x}" y2="{y + l}" {p.S} stroke-width="5"/>'
            + (f'<path d="M{x - 60} {y + l + 44} L{x + 60} {y + l + 44} L{x + 220} {y + l + 520} L{x - 220} {y + l + 520} Z" fill="{MUSTARD}" opacity=".10"/>' if glow else "")
            + f'<path d="M{x - 22} {y + l} L{x + 22} {y + l} L{x + 62} {y + l + 46} L{x - 62} {y + l + 46} Z" fill="{col}" {p.S} stroke-width="5"/>')


def plant(x, y, s=1.0):
    return (f'<g transform="translate({x} {y}) scale({s})">' + "".join(f'<path d="M0 -70 Q{dx * .5} -190 {dx} {-170 - abs(dx) * .4}" fill="none" stroke="{MONEY}" stroke-width="16" stroke-linecap="round"/>' for dx in (-90, -48, 0, 48, 90))
            + f'<path d="M-46 -76 L46 -76 L34 0 L-34 0 Z" fill="{BRICK}" {p.S} stroke-width="5"/></g>')


def framed(x, y, w, h, inner="", frame_=BRASS, mat=CREAM):
    return (f'<g transform="translate({x} {y})">' + rect(-w / 2, -h / 2, w, h, frame_, 5, 4) + rect(-w / 2 + 14, -h / 2 + 14, w - 28, h - 28, mat, 3) + inner + '</g>')


def window_ot(x, y, w=520, h=360, night=False, rainy=False):
    """A tall window looking onto Old Trafford's stand and floodlights."""
    sky = NIGHT if night else "#C9DDDC"
    a, b = x - w / 2, y - h / 2
    col, col2 = ("#3B4F5E", "#53424A") if night else ("#A9BFBE", "#C98A7E")
    o = rect(a - 16, b - 16, w + 32, h + 32, DARKWOOD, 5, 4) + rect(a, b, w, h, sky, 3)
    o += (f'<path d="M{a} {b + h} L{a} {b + h * .62} L{a + w * .16} {b + h * .5} L{a + w * .84} {b + h * .5} L{a + w} {b + h * .62} L{a + w} {b + h} Z" fill="{col}"/>'
          f'<path d="M{a + w * .1} {b + h * .5} L{a + w * .22} {b + h * .3} L{a + w * .78} {b + h * .3} L{a + w * .9} {b + h * .5} Z" fill="{col2}"/>'
          + "".join(f'<line x1="{a + w * q}" y1="{b + h * .3}" x2="{a + w * (q + .05)}" y2="{b + h * .5}" stroke="{WHITE}" stroke-width="4" opacity=".5"/>' for q in (.28, .4, .52, .64))
          + "".join(f'<line x1="{a + w * q}" y1="{b + h * .5}" x2="{a + w * q}" y2="{b + h * .14}" stroke="{col}" stroke-width="8"/>{rect(a + w * q - 26, b + h * .08, 52, 26, MUSTARD if night else col, 0, 4)}' for q in (.08, .92)))
    if rainy:
        r = random.Random(4)
        o += "".join(f'<line x1="{a + 20 + r.random() * (w - 40):.0f}" y1="{(q := b + 10 + r.random() * (h - 60)):.0f}" x2="{a + 14 + r.random() * 0 + (r.random()) * (w - 40):.0f}" y2="{q + 30:.0f}" stroke="{WHITE}" stroke-width="0"/>' for _ in range(1))
        for _ in range(26):
            u, v = a + 20 + r.random() * (w - 40), b + 10 + r.random() * (h - 50)
            o += f'<line x1="{u:.0f}" y1="{v:.0f}" x2="{u - 8:.0f}" y2="{v + 28:.0f}" stroke="{WHITE}" stroke-width="3" opacity=".7"/>'
    o += rect(x - 6, b, 12, h, DARKWOOD, 0) + rect(a, y - 6, w, 12, DARKWOOD, 0) + rect(a - 34, b + h + 14, w + 68, 20, DARKWOOD, 5, 4)
    return o


def shelf_trophies(x, y, w=360, n=3):
    o = rect(x - w / 2, y, w, 16, DARKWOOD, 5, 3)
    for k in range(n):
        u = x - w / 2 + (k + .5) * w / n
        o += f'<g transform="translate({u} {y}) scale(.52)">{Y.trophy("big" if k % 2 == 0 else "small")}</g>' if False else (
            f'<g transform="translate({u} {y})"><path d="M-26 -92 L26 -92 Q24 -44 6 -38 L6 -20 L20 -20 L20 0 L-20 0 L-20 -20 L-6 -20 L-6 -38 Q-24 -44 -26 -92 Z" fill="{MUSTARD if k % 2 == 0 else "#C9D2D4"}" {p.S} stroke-width="4"/>'
            f'<path d="M-26 -84 q -22 4 -8 34 M26 -84 q 22 4 8 34" fill="none" {p.S} stroke-width="4"/></g>')
    return o


# ---------------------------------------------------------------- Old Trafford
def boardroom(sh, night=False, rainy=False, screen=None, crest_wall=True, furnish=True):
    """The boardroom at Old Trafford: panelled walls, the window on the stand, the crest, trophies, a red carpet."""
    base(sh, "#EDE3C8", "#CDB79C", 800, "wood")
    sh.add("".join(rect(20 + k * 192, 470, 168, 296, "none", 4, 6, .35) for k in range(10)) + rect(0, 440, 1920, 16, DARKWOOD, 0, 0, .55))
    if not furnish:                       # a bare wall for scenes that hang their own pictures
        return
    sh.add(window_ot(400, 250, 560, 330, night, rainy))
    if crest_wall:
        sh.add(f'<g transform="translate(960 230)">{crest("manutd", 210)}</g>')
    sh.add(shelf_trophies(1540, 330, 400, 4) if screen is None else (rect(1250, 70, 580, 350, BLACK, 6, 14) + rect(1272, 92, 536, 306, CREAM, 0, 6) + f'<g transform="translate(1540 245)">{screen}</g>'))


def table(x=960, top=770, w=1200, bottom=1080):
    return (f'<path d="M{x - w / 2 + 40} {top} L{x + w / 2 - 40} {top} L{x + w / 2} {top + 60} L{x - w / 2} {top + 60} Z" fill="#8E6A48" {p.S} stroke-width="5"/>'
            + rect(x - w / 2, top + 58, w, 34, DARKWOOD, 5, 6) + rect(x - w / 2 + 60, top + 92, w - 120, bottom - top - 92, "#8E6A48", 5)
            + "".join(rect(x - w / 2 + 90 + k * (w - 180) / 4, top + 120, (w - 180) / 4 - 24, 1080 - top - 160, "none", 4, 6, .5) for k in range(4)))


def ot_exterior(sh, night=False, sky=None, plaza=True, wet=False):
    """Old Trafford from the forecourt: the glass front, the red letters, roof steelwork."""
    sh.surface = "night" if night else "sky"
    s = sky or (NIGHT if night else "#CFE0DC")
    glass, steel, br = ("#5E7F8E", "#4A5A66", "#6B3B36") if night else ("#A9CBD3", "#DDE3E0", BRICKRED)
    o = rect(0, 0, 1920, 1080, s, 0)
    o += "".join(f'<path d="M{x} 330 L{x + 60} 130 L{x + 120} 330" fill="none" stroke="{steel}" stroke-width="16"/><line x1="{x + 60}" y1="130" x2="{x + 60}" y2="330" stroke="{steel}" stroke-width="10"/>' for x in (300, 620, 940, 1260, 1500))
    o += f'<path d="M150 330 L1770 330 L1840 420 L80 420 Z" fill="{steel}" {p.S}/>'
    o += rect(110, 420, 1700, 450, br, 6)
    o += "".join(f'<line x1="112" y1="{y}" x2="1808" y2="{y}" stroke="{WHITE}" stroke-width="2" opacity=".18"/>' for y in range(450, 870, 30))
    o += rect(420, 420, 1080, 450, glass, 6)
    o += "".join(f'<line x1="{420 + k * 108}" y1="420" x2="{420 + k * 108}" y2="870" stroke="{INK}" stroke-width="3" opacity=".55"/>' for k in range(1, 10))
    o += "".join(f'<line x1="420" y1="{y}" x2="1500" y2="{y}" stroke="{INK}" stroke-width="3" opacity=".55"/>' for y in (500, 580, 700, 780))
    o += rect(500, 436, 920, 92, RED, 5, 6) + T("MANCHESTER UNITED", 960, 501, 62, WHITE)
    o += f'<g transform="translate(960 376)">{crest("manutd", 84)}</g>'
    o += "".join(rect(x, 742, 96, 128, "#6D1F22" if not night else "#4A1D22", 5) + f'<line x1="{x + 48}" y1="742" x2="{x + 48}" y2="870" {p.S} stroke-width="4"/>' for x in (180, 300, 1524, 1644))
    o += rect(0, 868, 1920, 212, "#8FA0A0" if wet else ("#B9AD90" if not night else "#5C6660"), 0) + f'<line x1="0" y1="868" x2="1920" y2="868" {p.S} stroke-width="5"/>'
    if plaza:
        o += "".join(f'<line x1="{x}" y1="870" x2="{(x - 960) * 1.5 + 960}" y2="1080" stroke="{INK}" stroke-width="3" opacity=".16"/>' for x in range(60, 1920, 150))
    sh.add(o)


def stand(y0=250, y1=620, cols=CROWD, seed=1, night=False, density=1.0, full=1.0, rows=7):
    """A full stand of people as dots; `full` = share of seats taken."""
    r = random.Random(seed)
    o = f'<path d="M-20 {y1} L-20 {y0} Q960 {y0 - 80} 1940 {y0} L1940 {y1} Z" fill="{"#E3D6B8" if not night else "#B9B7AE"}" {p.S}/>'
    d = []
    for row in range(rows):
        for j in range(49):
            x = 10 + j * 40 + (row % 2) * 20
            y = y0 + 44 + row * (y1 - y0 - 60) / rows - 40 * math.cos((x - 960) / 1200)
            d.append(f'<circle cx="{x}" cy="{y:.0f}" r="12" fill="{cols[r.randrange(len(cols))]}"/>' if r.random() < full else f'<rect x="{x - 9}" y="{y - 7:.0f}" width="18" height="16" rx="3" fill="#CDBE9C" opacity=".9"/>')
    return o + "".join(d) + f'<path d="M-20 {y0} Q960 {y0 - 80} 1940 {y0}" fill="none" {p.S} stroke-width="9"/>'


def pitch(sh, night=True, hoard="OLD TRAFFORD", hoard_col=RED, full=1.0, cols=None, roof=True, muddy=False, seed=1, sky=None, hoard_at=(960,)):
    """A stadium from pitch level: roof, stand, hoarding, floodlights, striped grass."""
    sh.surface = "pitch"
    sh.add(rect(0, 0, 1920, 1080, sky or (NIGHT if night else "#BFD6DA"), 0))
    for lx in (150, 1770):
        sh.add(f'<line x1="{lx}" y1="300" x2="{lx}" y2="70" {p.S} stroke-width="12"/>' + rect(lx - 80, 24, 160, 64, "#F6E7B0" if night else "#D9D2B8", 5, 8)
               + (f'<path d="M{lx - 80} 88 L{lx + 80} 88 L{lx + (520 if lx < 900 else 120)} 640 L{lx - (120 if lx < 900 else 520)} 640 Z" fill="#F6E7B0" opacity=".10"/>' if night else ""))
    sh.add(stand(cols=cols or CROWD, night=night, full=full, seed=seed))
    if roof:
        sh.add(f'<path d="M-20 262 Q960 180 1940 262 L1940 216 Q960 118 -20 216 Z" fill="{"#3B4650" if night else "#DDE3E0"}" {p.S} stroke-width="6"/>')
    sh.add(rect(-20, 592, 1960, 62, hoard_col, 5) + "".join(T(hoard, x, 637, 38, WHITE) for x in hoard_at))
    g1, g2 = ("#6FA36A", "#679B62") if not muddy else ("#9DB07C", "#94A873")
    sh.add(rect(0, 654, 1920, 426, g1, 0) + "".join(rect(k * 240, 654, 120, 426, g2, 0) for k in range(9))
           + f'<path d="M0 930 Q960 892 1920 930" fill="none" stroke="{WHITE}" stroke-width="7" opacity=".8"/>')
    if muddy:
        sh.add("".join(f'<ellipse cx="{x}" cy="{y}" rx="{w}" ry="{w * .16}" fill="#A98F68" opacity=".7"/>' for x, y, w in ((300, 830, 160), (900, 1020, 230), (1500, 860, 190), (1240, 740, 90))))


def goal(x, y, s=1.0):
    """A goal frame with net, base centre at (x, y)."""
    return (f'<g transform="translate({x} {y}) scale({s})">' + "".join(f'<line x1="{-250 + k * 50}" y1="-240" x2="{-250 + k * 50}" y2="0" stroke="{WHITE}" stroke-width="3" opacity=".55"/>' for k in range(11))
            + "".join(f'<line x1="-250" y1="{-240 + k * 40}" x2="250" y2="{-240 + k * 40}" stroke="{WHITE}" stroke-width="3" opacity=".55"/>' for k in range(7))
            + f'<path d="M-250 0 L-250 -240 L250 -240 L250 0" fill="none" stroke="{INK}" stroke-width="20" stroke-linejoin="round"/><path d="M-250 0 L-250 -240 L250 -240 L250 0" fill="none" stroke="{WHITE}" stroke-width="11" stroke-linejoin="round"/></g>')


# ---------------------------------------------------------------- the league building and its lift (the film's picture of "down")
FL_TOP, FL_BOT, SHAFT = 470, 1000, 960


def league_building(sh, sky="#CFE0DC", lights=True):
    """A cut-away building: the Premier League floor (chandeliers, gold) above the Championship floor (bare bulb, a
    bucket under a leak); the lift shaft in the middle. Floors at y = 470 and 1000."""
    sh.surface = "wall"
    o = rect(0, 0, 1920, 1080, sky, 0)
    o += rect(90, 60, 1740, 960, "#8E6A48", 8)
    # upper floor
    o += rect(110, 80, 710, 390, "#F3E3B4", 5) + rect(1100, 80, 710, 390, "#F3E3B4", 5)
    o += "".join(rect(x, 80, 26, 390, "#E0C987", 3) for x in (150, 780, 1114, 1744))
    o += rect(110, 440, 710, 30, "#A8443B", 4) + rect(1100, 440, 710, 30, "#A8443B", 4)
    for x in (205, 725, 1455):
        o += (f'<line x1="{x}" y1="80" x2="{x}" y2="112" {p.S} stroke-width="5"/><path d="M{x - 66} 118 Q{x} 160 {x + 66} 118" fill="none" stroke="{BRASS}" stroke-width="8"/>'
              + "".join(f'<circle cx="{x + d}" cy="{122 + (14 if d == 0 else 0)}" r="10" fill="{MUSTARD}" {p.S} stroke-width="3"/>' for d in (-60, 0, 60)))
    o += rect(300, 98, 330, 58, "#4B2A66", 5, 8) + T("PREMIER LEAGUE", 465, 138, 32, WHITE)
    # lower floor
    o += rect(110, 560, 710, 440, "#B9B49E", 5) + rect(1100, 560, 710, 440, "#B9B49E", 5)
    o += "".join(f'<path d="M{x} 560 l 16 40 l -12 30 l 18 44" fill="none" stroke="{INK}" stroke-width="4" opacity=".5"/>' for x in (180, 700, 1230, 1690))
    o += rect(110, 974, 710, 26, "#7D7866", 4) + rect(1100, 974, 710, 26, "#7D7866", 4)
    for x in (465, 1455):
        o += f'<line x1="{x}" y1="560" x2="{x}" y2="600" {p.S} stroke-width="4"/><circle cx="{x}" cy="614" r="15" fill="{MUSTARD}" {p.S} stroke-width="4"/>'
    o += rect(250, 660, 430, 60, INK2, 5, 8) + T("CHAMPIONSHIP", 465, 703, 42, WHITE)
    # between floors
    o += rect(90, 470, 1740, 90, "#8E6A48", 5)
    # shaft
    o += rect(820, 80, 280, 920, "#2E3A42", 6) + "".join(f'<line x1="{x}" y1="84" x2="{x}" y2="996" stroke="#56646C" stroke-width="6"/>' for x in (840, 1080))
    sh.add(o)


def lift_cabin(inner="", w=236, h=360):
    """The cabin, origin at its floor centre."""
    return (f'<line x1="0" y1="{-h}" x2="0" y2="{-h - 1000}" stroke="#9AA3A8" stroke-width="7"/>' + rect(-w / 2, -h, w, h, "#E9DFC4", 6, 6)
            + rect(-w / 2 + 12, -h + 14, w - 24, h - 30, "#F6EFD9", 3, 4) + rect(-46, -h - 26, 92, 28, BRASS, 4, 6) + inner + rect(-w / 2, -14, w, 16, INK2, 4))


# ---------------------------------------------------------------- rooms
def archive(sh, lit=True):
    """The records room: shelves of numbered boxes to the ceiling, one hanging lamp."""
    base(sh, "#E9DEC2", "#C6B48F", 850, "wood", skirt=False)
    r = random.Random(8)
    for y in (60, 250, 440, 630):
        for x in range(30, 1900, 128):
            if 640 < x + 60 < 1290 and y > 40:
                continue
            col = ["#E4D6B2", "#DDBFA0", "#C3D0C8", "#E4D6B2", "#D9C8A2"][r.randrange(5)]
            sh.add(f'<rect x="{x}" y="{y + 28}" width="112" height="132" rx="4" fill="{col}" stroke="#A98F68" stroke-width="4"/>' + rect(x + 24, y + 62, 64, 36, WHITE, 0) + f'<circle cx="{x + 56}" cy="{y + 130}" r="8" fill="none" stroke="#A98F68" stroke-width="4"/>')
        sh.add(rect(0, y + 160, 660, 18, "#B89A70", 0) + rect(1290, y + 160, 640, 18, "#B89A70", 0))
    sh.add(rect(660, 0, 630, 850, "#F1E8D2", 0))
    if lit:
        sh.add(lamp(975, 0, 120))


def office(sh, night=False, win=True, cabinets=True, wall="#C9D3C4", planner=True):
    """The finance office: filing cabinets, a wall planner, a window on the stadium."""
    base(sh, wall if not night else "#C3CDD3", "#BCA784", 810, "wall")
    if win:
        sh.add(window_ot(1500, 270, 500, 320, night))
    if cabinets:
        for x in (60, 210):
            sh.add(rect(x, 420, 140, 390, "#A9B4B8", 5, 4) + "".join(rect(x + 14, 434 + k * 94, 112, 82, "#BCC6C9", 4, 4) + rect(x + 50, 466 + k * 94, 40, 12, BLACK, 0, 4) for k in range(4)))
    if planner:
        sh.add(rect(430, 110, 360, 250, WHITE, 5, 6) + rect(430, 110, 360, 44, RED, 5, 6) + "".join(rect(446 + (k % 7) * 47, 168 + (k // 7) * 44, 38, 34, "#E9DFC4", 0, 3) for k in range(28)))


def living_room(sh, xmas=True, tvx=1400):
    """A Manchester front room at Christmas: tree, stockings, sofa, snow at the window. TV content goes at (tvx, 560)."""
    base(sh, "#C9826E", "#9C7B57", 830, "brick")
    sh.add("".join(rect(k * 120, 0, 56, 808, "#BE7562", 0) for k in range(17)))
    sh.add(rect(110, 130, 330, 300, DARKWOOD, 5, 4) + rect(126, 146, 298, 268, NIGHT, 3) + rect(269, 146, 12, 268, DARKWOOD, 0) + rect(126, 274, 298, 12, DARKWOOD, 0)
           + "".join(f'<circle cx="{140 + (k * 67) % 270}" cy="{160 + (k * 41) % 240}" r="5" fill="{WHITE}"/>' for k in range(20)) + rect(96, 414, 358, 26, WHITE, 5, 10))
    sh.add(rect(0, 860, 1920, 220, "#A8443B", 0, 0, .35))
    if xmas:
        sh.add(f'<path d="M0 60 Q240 130 480 60 T960 60 T1440 60 T1920 60" fill="none" stroke="{MONEY}" stroke-width="16"/>'
               + "".join(f'<circle cx="{x}" cy="{92 + (12 if k % 2 else -14)}" r="12" fill="{[MUSTARD, WHITE, SKY][k % 3]}" {p.S} stroke-width="3"/>' for k, x in enumerate(range(80, 1900, 130))))


def xmas_tree(x, y, s=1.0):
    return (f'<g transform="translate({x} {y}) scale({s})">' + rect(-18, -60, 36, 60, WOOD, 5)
            + "".join(f'<path d="M0 {-h - 190} L{-w} {-h} L{w} {-h} Z" fill="{MONEY}" {p.S}/>' for w, h in ((170, 50), (135, 170), (95, 290)))
            + "".join(f'<circle cx="{a}" cy="{b}" r="14" fill="{cc}" {p.S} stroke-width="3"/>' for a, b, cc in ((-90, -80, RED), (20, -95, MUSTARD), (100, -78, SKY), (-50, -200, MUSTARD), (60, -215, RED), (-20, -320, SKY), (30, -380, MUSTARD)))
            + f'<path d="M0 -540 l 12 28 l 30 2 l -23 20 l 8 30 l -27 -17 l -27 17 l 8 -30 l -23 -20 l 30 -2 Z" fill="{MUSTARD}" {p.S} stroke-width="4"/></g>')


def sofa(x, y=1090, w=620, col="#4F7F86"):
    """Returns (back, front): the back goes behind the people, the front over their legs."""
    b = rect(x - w / 2, y - 330, w, 270, col, 6, 40)
    f = rect(x - w / 2 - 40, y - 170, w + 80, 170, col, 6, 30) + rect(x - w / 2 - 60, y - 250, 100, 250, col, 6, 36) + rect(x + w / 2 - 40, y - 250, 100, 250, col, 6, 36)
    return b, f


def tvset(x, y, w=460, h=280, inner="", stand_=True):
    """A flat TV on a cabinet, screen centre at (x, y)."""
    return ((rect(x - w / 2 - 30, y + h / 2 + 50, w + 60, 120, DARKWOOD, 5, 8) + rect(x - 40, y + h / 2 + 14, 80, 40, BLACK, 4) if stand_ else "")
            + rect(x - w / 2 - 14, y - h / 2 - 14, w + 28, h + 28, BLACK, 5, 10) + rect(x - w / 2, y - h / 2, w, h, "#E9F0EE", 0, 4) + f'<g transform="translate({x} {y})">{inner}</g>')


def bank_hall(sh, name="BANK"):
    """A marble banking hall: columns, a vault door, a counter position at the right."""
    base(sh, "#E2DAC6", "#B8AE98", 810)
    sh.add("".join(rect(x, 150, 70, 660, WHITE, 5) + rect(x - 16, 132, 102, 26, "#CFC7B2", 5) + rect(x - 16, 784, 102, 26, "#CFC7B2", 5) for x in (90, 600, 1250, 1760)))
    sh.add(rect(60, 50, 1800, 84, INK2, 6, 6) + T(name, 960, 112, 54, WHITE))
    sh.add(f'<circle cx="955" cy="450" r="200" fill="#9AA3A8" {p.S} stroke-width="8"/><circle cx="955" cy="450" r="150" fill="#B8C0C4" {p.S} stroke-width="5"/>'
           + "".join(f'<line x1="955" y1="450" x2="{955 + 104 * math.cos(a):.0f}" y2="{450 + 104 * math.sin(a):.0f}" {p.S} stroke-width="13"/>' for a in (0.5, 2.6, 4.7))
           + f'<circle cx="955" cy="450" r="30" fill="{BRASS}" {p.S} stroke-width="5"/>')


def press_room(sh, logos=("manutd",), n=5):
    base(sh, "#C9D3D6", "#B9A98C", 820, "wall", skirt=False)
    sh.add(rect(300, 70, 1320, 600, WHITE, 6, 8))
    for r_ in range(4):
        for k in range(7):
            sh.add(f'<g opacity=".3" transform="translate({400 + k * 187} {150 + r_ * 146})">{logo(logos[(k + r_) % len(logos)], 0, 0, 74, )}</g>')


def dressing_room(sh, shirts=6):
    base(sh, "#D8CDB2", "#8FA0A0", 830)
    sh.add("".join(rect(60 + k * 304, 120, 280, 560, WOODWALL, 5, 6) + rect(60 + k * 304, 660, 280, 40, DARKWOOD, 5, 4) + f'<line x1="{120 + k * 304}" y1="180" x2="{280 + k * 304}" y2="180" {p.S} stroke-width="6"/>'
                   + f'<g transform="translate({200 + k * 304} 200)"><path d="M-46 0 L-22 -10 L22 -10 L46 0 L82 46 L52 70 L46 54 L46 190 L-46 190 L-46 54 L-52 70 L-82 46 Z" fill="{RED}" {p.S} stroke-width="5"/><g transform="translate(22 46)">{crest("manutd", 34)}</g></g>' for k in range(shirts)))


def terrace_street(sh, night=False, wet=False, shop=None):
    """A red-brick Manchester terrace, chimneys, the stadium's roof trusses beyond."""
    sh.surface = "night" if night else "sky"
    sky, br, br2 = (NIGHT, "#5A3A38", "#4E3231") if night else ("#CFDCD8", "#E2C6AF", "#DABBA3")
    o = rect(0, 0, 1920, 1080, sky, 0)
    o += "".join(f'<path d="M{x} 300 L{x + 70} 110 L{x + 140} 300" fill="none" stroke="{"#43535C" if night else "#A9BFBE"}" stroke-width="14"/>' for x in (560, 760, 960, 1160)) + f'<path d="M420 300 L1460 300 L1520 360 L360 360 Z" fill="{"#43535C" if night else "#A9BFBE"}"/>'
    for k in range(6):
        x = -30 + k * 330
        o += f'<path d="M{x} 400 L{x + 165} 310 L{x + 330} 400 Z" fill="{"#3E4A52" if night else "#7D8A90"}" {p.S} stroke-width="5"/>' + rect(x + 40, 296, 46, 74, br2, 4) + rect(x, 400, 330, 470, br if k % 2 else br2, 5)
        lit = MUSTARD if night and k % 2 else ("#2E3F4A" if night else "#BFD6DA")
        o += rect(x + 40, 450, 100, 120, lit, 5) + rect(x + 190, 450, 100, 120, lit, 5) + rect(x + 190, 640, 100, 120, lit, 5) + rect(x + 46, 640, 92, 230, [INK2, RED, NAVY, MONEY][k % 4], 5) + f'<circle cx="{x + 124}" cy="760" r="6" fill="{BRASS}"/>'
    o += rect(0, 868, 1920, 212, "#8C9A9A" if wet else ("#5C6660" if night else "#B3AA95"), 0) + rect(0, 868, 1920, 30, "#A39C8A", 5)
    sh.add(o)


def lagos_street(sh):
    """A busy Lagos street: yellow danfo bus, market umbrellas, low painted shops, palm trees."""
    sh.surface = "sky"
    o = rect(0, 0, 1920, 1080, "#F3DDA8", 0) + f'<circle cx="1640" cy="170" r="92" fill="#F0B94E"/>'
    for x, h, cc in ((0, 300, "#D98E5F"), (290, 360, "#7FB3A6"), (590, 280, "#E3C46B"), (1180, 340, "#C9776A"), (1490, 300, "#8FB7CF"), (1780, 360, "#D9A15F")):
        o += rect(x, 820 - h, 300, h, cc, 5) + rect(x - 8, 800 - h, 316, 28, "#8A6A4E", 5) + rect(x + 36, 820 - h + 60, 84, 78, "#F6EFD9", 4) + rect(x + 176, 820 - h + 60, 84, 78, "#F6EFD9", 4) + rect(x + 110, 700, 84, 120, "#6B4A36", 4)
    for x in (560, 1130):
        o += f'<path d="M{x} 820 Q{x + 16} 620 {x - 6} 430" fill="none" stroke="#8A6A4E" stroke-width="22"/>' + "".join(f'<path d="M{x - 6} 430 Q{x - 6 + dx * .6} {430 - 70} {x - 6 + dx} {430 + dy}" fill="none" stroke="{MONEY}" stroke-width="20" stroke-linecap="round"/>' for dx, dy in ((-150, 40), (-100, -50), (0, -90), (100, -50), (150, 40)))
    o += rect(0, 820, 1920, 260, "#CDA774", 0) + f'<line x1="0" y1="820" x2="1920" y2="820" {p.S} stroke-width="5"/>'
    sh.add(o)


def danfo(s=1.0):
    """The yellow Lagos minibus, origin at its wheels' centre line."""
    return (f'<g transform="scale({s})"><path d="M-260 -40 L-260 -210 Q-256 -240 -220 -240 L170 -240 Q210 -238 236 -160 L262 -120 L262 -40 Z" fill="#F0B92E" {p.S}/>'
            f'<rect x="-262" y="-130" width="522" height="14" fill="{BLACK}"/><rect x="-262" y="-104" width="522" height="10" fill="{BLACK}"/>'
            + "".join(rect(x, -214, 92, 66, "#CFE0DC", 4, 6) for x in (-236, -132, -28)) + f'<path d="M80 -214 L160 -214 Q190 -200 206 -148 L80 -148 Z" fill="#CFE0DC" {p.S} stroke-width="4"/>'
            + "".join(f'<circle cx="{x}" cy="-34" r="42" fill="{BLACK}" {p.S} stroke-width="5"/><circle cx="{x}" cy="-34" r="17" fill="#9AA3A8"/>' for x in (-160, 160)) + '</g>')


def umbrella_stall(col=RED, goods=MUSTARD):
    return (f'<rect x="-6" y="-330" width="12" height="330" fill="{DARKWOOD}" {p.S} stroke-width="3"/><path d="M-170 -300 Q0 -430 170 -300 Q128 -322 85 -300 Q42 -322 0 -300 Q-42 -322 -85 -300 Q-128 -322 -170 -300 Z" fill="{col}" {p.S}/>'
            + rect(-140, -120, 280, 30, WOOD, 5, 4) + rect(-126, -90, 14, 90, DARKWOOD, 4) + rect(112, -90, 14, 90, DARKWOOD, 4)
            + "".join(f'<circle cx="{-104 + k * 34}" cy="-136" r="17" fill="{goods if k % 2 else MONEY}" {p.S} stroke-width="3"/>' for k in range(7)))


def wembley(sh, night=False):
    """Wembley from Olympic Way: the arch, the bowl."""
    sh.surface = "night" if night else "sky"
    sh.add(rect(0, 0, 1920, 1080, NIGHT if night else "#CFE0DC", 0)
           + f'<path d="M260 640 Q960 -330 1660 640" fill="none" stroke="{INK}" stroke-width="30"/><path d="M260 640 Q960 -330 1660 640" fill="none" stroke="{WHITE}" stroke-width="20"/>'
           + "".join(f'<line x1="{x}" y1="{y}" x2="{960 + (x - 960) * .62}" y2="470" stroke="{WHITE}" stroke-width="3" opacity=".8"/>' for x, y in ((420, 440), (560, 310), (740, 200), (960, 155), (1180, 200), (1360, 310), (1500, 440)))
           + f'<path d="M150 480 Q960 380 1770 480 L1830 860 L90 860 Z" fill="#DDE3E0" {p.S}/><path d="M150 480 Q960 380 1770 480 L1780 540 Q960 440 140 540 Z" fill="#B8C0C4" {p.S} stroke-width="5"/>'
           + "".join(rect(200 + k * 128, 600, 84, 170, "#8FB0B8", 4, 6) for k in range(12)) + rect(700, 500, 520, 76, NAVY, 5, 6) + T("WEMBLEY STADIUM", 960, 554, 46, WHITE)
           + rect(0, 860, 1920, 220, "#B9AD90", 0) + f'<line x1="0" y1="860" x2="1920" y2="860" {p.S} stroke-width="5"/>')


def small_ground(sh, wet=True, name="AWAY END", night=False):
    """A modest Championship away day: one low stand, a tea hut, a puddled pitch."""
    sh.surface = "sky"
    r = random.Random(6)
    sh.add(rect(0, 0, 1920, 1080, "#AEBFC2" if wet else "#CFE0DC", 0))
    for x in (120, 1780):
        sh.add(f'<line x1="{x}" y1="640" x2="{x}" y2="150" {p.S} stroke-width="9"/>' + rect(x - 46, 110, 92, 46, "#D9D2B8", 4, 5))
    sh.add(f'<path d="M260 380 L1660 380 L1710 330 L210 330 Z" fill="#7D8A90" {p.S}/>' + rect(260, 380, 1400, 260, "#E3D6B8", 5)
           + "".join(rect(x, 380, 16, 260, "#CDBE9C", 0) for x in (430, 760, 1090, 1420)))
    for row in range(4):
        for j in range(33):
            if r.random() < .55:
                sh.add(f'<circle cx="{290 + j * 42 + (row % 2) * 20}" cy="{430 + row * 52}" r="12" fill="{CROWD[r.randrange(5)]}"/>')
    sh.add(rect(-10, 640, 1940, 50, INK2, 5) + rect(0, 690, 1920, 390, "#9DB07C", 0) + "".join(rect(k * 240, 690, 120, 390, "#94A873", 0) for k in range(9)))
    if wet:
        sh.add("".join(f'<ellipse cx="{x}" cy="{y}" rx="{w}" ry="{w * .15}" fill="#A9BFC2" stroke="{INK2}" stroke-width="3" opacity=".9"/>' for x, y, w in ((280, 800, 130), (1580, 830, 170), (960, 1040, 260), (640, 730, 70))))


def workshop(sh):
    """A test laboratory: a gauge wall, pipes, a warning lamp."""
    base(sh, "#CBD6CF", "#BDB08E", 810)
    sh.add("".join(rect(0, y, 1920, 26, "#AEB9BC", 4) for y in (60, 120)) + "".join(rect(x, 60, 30, 170, "#AEB9BC", 4) for x in (220, 1000, 1640))
           + "".join(f'<circle cx="{x}" cy="250" r="46" fill="{WHITE}" {p.S} stroke-width="5"/><line x1="{x}" y1="250" x2="{x + 24}" y2="226" stroke="{BRICK}" stroke-width="6" stroke-linecap="round"/>' for x in (235, 1655)))


def counting_room(sh):
    """The counting room: brick vault, brass pipes from above, a wooden bench."""
    sh.surface = "brick"
    o = rect(0, 0, 1920, 1080, "#E9DDC2", 0)
    for r_ in range(14):
        o += f'<line x1="0" y1="{r_ * 60}" x2="1920" y2="{r_ * 60}" stroke="#DCCBA8" stroke-width="4"/>' + "".join(f'<line x1="{x + (r_ % 2) * 80}" y1="{r_ * 60}" x2="{x + (r_ % 2) * 80}" y2="{r_ * 60 + 60}" stroke="#DCCBA8" stroke-width="4"/>' for x in range(0, 1920, 160))
    o += rect(0, 840, 1920, 240, "#C4AF89", 0) + f'<line x1="0" y1="840" x2="1920" y2="840" {p.S} stroke-width="5"/>'
    sh.add(o)


def glass_jar(x, base_, w, h, name="", col=INK):
    """Outline of a tall jar standing at base_ (draw after its level)."""
    return (f'<path d="M{x - w / 2} {base_ - h} L{x - w / 2} {base_ - 20} Q{x - w / 2} {base_} {x - w / 2 + 24} {base_} L{x + w / 2 - 24} {base_} Q{x + w / 2} {base_} {x + w / 2} {base_ - 20} L{x + w / 2} {base_ - h}" fill="{WHITE}" fill-opacity=".16" {p.S} stroke-width="7"/>'
            f'<ellipse cx="{x}" cy="{base_ - h}" rx="{w / 2}" ry="16" fill="{WHITE}" fill-opacity=".35" {p.S} stroke-width="6"/><path d="M{x - w / 2 + 24} {base_ - h + 40} L{x - w / 2 + 24} {base_ - 60}" stroke="{WHITE}" stroke-width="10" stroke-linecap="round" opacity=".6"/>')


def corridor(sh, wall="#D8CDB2", carpet="#C4AF89", lamps=True):
    base(sh, wall, carpet, 830)
    sh.add(rect(0, 0, 1920, 60, "#C9BC9C", 5) + ("".join(lamp(x, 60, 30, BRASS, False) for x in (330, 960, 1590)) if lamps else ""))


def door(x, y=830, w=250, h=470, col=DARKWOOD, plate_txt="", plate_col=INK, open_=0, inner=None):
    """A door in its frame, standing on y. `inner` = what is seen behind when open_ is 1."""
    o = rect(x - w / 2 - 20, y - h - 20, w + 40, h + 20, "#EFE6CC", 5)
    if open_:
        o += rect(x - w / 2, y - h, w, h, "#F6E7B0", 4) + (f'<g transform="translate({x} {y})">{inner}</g>' if inner else "")
    else:
        o += rect(x - w / 2, y - h, w, h, col, 5) + rect(x - w / 2 + 28, y - h + 40, w - 56, h * .36, "none", 4, 4, .5) + rect(x - w / 2 + 28, y - h * .46, w - 56, h * .36, "none", 4, 4, .5) + f'<circle cx="{x + w / 2 - 30}" cy="{y - h * .5}" r="11" fill="{BRASS}" {p.S} stroke-width="4"/>'
    if plate_txt:
        o += f'<g transform="translate({x} {y - h - 66})">{sign(plate_txt, None, 62, plate_col, WHITE, 30)}</g>'
    return o


def market(sh):
    """A covered market square: awnings, bunting."""
    sh.surface = "sky"
    o = rect(0, 0, 1920, 1080, "#D8E4DC", 0)
    for k, x in enumerate(range(-40, 1920, 330)):
        o += rect(x, 240, 310, 600, ["#D9C79C", "#C9B08A", "#CDBE98"][k % 3], 5) + "".join(rect(x + 40 + q * 130, 300, 90, 120, "#BFD6DA", 4) for q in range(2))
    o += rect(0, 830, 1920, 250, "#BDB08E", 0) + f'<line x1="0" y1="830" x2="1920" y2="830" {p.S} stroke-width="5"/>'
    o += f'<path d="M0 60 Q480 190 960 70 T1920 60" fill="none" {p.S} stroke-width="4"/>' + "".join(f'<path d="M{x} {y} l 40 0 l -20 44 Z" fill="{[RED, MUSTARD, INK2][k % 3]}" {p.S} stroke-width="3"/>' for k, (x, y) in enumerate([(40, 76), (150, 100), (260, 118), (370, 126), (480, 124), (590, 116), (700, 102), (810, 86), (920, 74), (1030, 62), (1140, 52), (1250, 46), (1360, 42), (1470, 42), (1580, 46), (1690, 52), (1800, 58)]))
    sh.add(o)


def awning(x, y, w=420, h=70, col=RED):
    n = int(w / 60)
    return "".join(f'<path d="M{x - w / 2 + k * w / n} {y} L{x - w / 2 + (k + 1) * w / n} {y} L{x - w / 2 + (k + 1) * w / n} {y + h} Q{x - w / 2 + (k + .5) * w / n} {y + h + 26} {x - w / 2 + k * w / n} {y + h} Z" fill="{col if k % 2 == 0 else WHITE}" {p.S} stroke-width="4"/>' for k in range(n))


def tv_gallery(sh, lit=True):
    """A broadcaster's control room: a wall of screens, a console."""
    sh.surface = "wall"
    sh.add(rect(0, 0, 1920, 1080, "#C9D3D6", 0) + rect(0, 860, 1920, 220, "#AFB9BB", 0) + f'<line x1="0" y1="860" x2="1920" y2="860" {p.S} stroke-width="5"/>')
    for r_ in range(2):
        for k in (0, 1, 2, 3, 4, 5):
            sh.add(rect(110 + k * 290, 60 + r_ * 190, 260, 160, BLACK, 5, 8) + (rect(122 + k * 290, 72 + r_ * 190, 236, 136, "#6FA36A", 0, 4) + f'<line x1="{240 + k * 290}" y1="{72 + r_ * 190}" x2="{240 + k * 290}" y2="{208 + r_ * 190}" stroke="{WHITE}" stroke-width="3" opacity=".7"/><circle cx="{240 + k * 290}" cy="{140 + r_ * 190}" r="22" fill="none" stroke="{WHITE}" stroke-width="3" opacity=".7"/>' if lit else ""))


def building_site(sh):
    sh.surface = "sky"
    sh.add(rect(0, 0, 1920, 1080, "#CFE0DC", 0) + "".join(rect(x, 700 - h, 150, h + 160, "#B5CBC6", 0) for x, h in ((0, 180), (170, 260), (360, 120), (1420, 200), (1600, 300), (1770, 160)))
           + rect(0, 850, 1920, 230, "#C2A878", 0) + f'<path d="M0 850 Q300 820 620 850 T1300 846 T1920 850" fill="none" {p.S} stroke-width="5"/>'
           + "".join(f'<path d="M{x} 1010 q 40 -30 90 0" fill="none" stroke="#A98D5E" stroke-width="6"/>' for x in (120, 620, 1240, 1680)))


def crane(x, y, h=640, face=1):
    f = face
    return (f'<g transform="translate({x} {y}) scale({f} 1)">' + rect(-16, -h, 32, h, MUSTARD, 5) + "".join(f'<path d="M-16 {-h + k * 50} L16 {-h + 50 + k * 50}" {p.S} stroke-width="4"/>' for k in range(int(h / 50)))
            + rect(-150, -h - 20, 640, 28, MUSTARD, 5) + rect(-150, -h - 4, 70, 60, GREY, 5) + rect(-36, -h - 6, 66, 60, WHITE, 5, 6) + f'<path d="M-140 {-h - 20} L0 {-h - 90} L470 {-h - 20}" fill="none" {p.S} stroke-width="5"/></g>')


def meeting_room(sh, wall="#C7D2CE", chart=None, chart_x=960):
    """A modern glass-walled meeting room in the city."""
    base(sh, wall, "#A08E72", 810)
    sh.add(rect(120, 90, 1680, 420, "#BFD6DA", 6) + "".join(rect(150 + k * 118, 510 - h, 92, h, "#A3BDBC", 0) for k, h in enumerate((180, 260, 140, 300, 220, 170, 330, 210, 280, 150, 240, 190, 260, 160)))
           + "".join(rect(120 + k * 336, 90, 12, 420, DARKWOOD, 0) for k in range(1, 5)) + rect(120, 90, 1680, 420, "none", 8))
