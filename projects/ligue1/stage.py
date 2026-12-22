"""Ep. 6 v2 sets: the places the story happens, drawn once and reused so each scene can be covered from several
framings (wide / medium / close, `frame:` in edit.yaml). Every set returns SVG for the whole 1920×1080 stage.

Owner 2026-12-22: "like a perfectly staged and acted out film … diverse camera angles, illustration of concepts" —
a viewer with the sound off must follow the story."""
import math
import random

from common import *  # noqa: F401,F403

WALL2, FLOOR2 = "#E9DFC4", "#CDBE9A"
CARPET = "#B4574A"
DARKWOOD = "#7A5434"


def hand_xy(x, y, s, pose="rest", side="R"):
    """Where a character's hand is in stage coordinates (for props held or handed over)."""
    from channels.paper_explainer.rig import POSES, SHOULDER_X, SHOULDER_Y, UPPER, FORE
    sh, el = POSES[pose]["arm" + side]
    sx = -SHOULDER_X if side == "L" else SHOULDER_X
    sg = 1 if side == "L" else -1
    a1 = math.radians(sg * sh)
    a2 = math.radians(sg * (sh + el))
    ex, ey = sx - UPPER * math.sin(a1), SHOULDER_Y + UPPER * math.cos(a1)
    hx, hy = ex - (FORE + 7) * math.sin(a2), ey + (FORE + 7) * math.cos(a2)
    return x + hx * s, y + hy * s


def face_xy(x, y, s):
    return x, y - 368 * s


# ---------------------------------------------------------------- rooms
def room(sh, wall=WALL2, floor=FLOOR2, horizon=820, skirting=True):
    sh.surface = "wall"
    out = (f'<rect x="0" y="0" width="1920" height="{horizon}" fill="{wall}"/>'
           f'<rect x="0" y="{horizon}" width="1920" height="{1080 - horizon}" fill="{floor}"/>'
           f'<line x1="0" y1="{horizon}" x2="1920" y2="{horizon}" {p.S} stroke-width="5"/>')
    if skirting:
        out += f'<rect x="0" y="{horizon - 18}" width="1920" height="18" fill="#D9CBAA" opacity=".8"/>'
    sh.add(out)


def window(x, y, w=420, h=320, sky="#BFD6DA", skyline=True, night=False, snow=False):
    sky = "#2C4A5A" if night else sky
    out = f'<rect x="{x - w / 2 - 16}" y="{y - h / 2 - 16}" width="{w + 32}" height="{h + 32}" fill="{WOOD}" {p.S}/>'
    out += f'<rect x="{x - w / 2}" y="{y - h / 2}" width="{w}" height="{h}" fill="{sky}"/>'
    if skyline:
        r = random.Random(int(x))
        for k in range(7):
            bw, bh = w / 7, r.randint(int(h * .2), int(h * .6))
            out += f'<rect x="{x - w / 2 + k * bw:.0f}" y="{y + h / 2 - bh}" width="{bw - 4:.0f}" height="{bh}" fill="{"#3E5866" if night else "#A9C3BF"}"/>'
        out += f'<path d="M{x - 20} {y + h / 2 - 10} L{x} {y - h * 0.28} L{x + 20} {y + h / 2 - 10} Z" fill="{"#3E5866" if night else "#94B2AD"}"/>'   # a tower in the distance
    if snow:
        r = random.Random(7)
        out += "".join(f'<circle cx="{x - w / 2 + r.random() * w:.0f}" cy="{y - h / 2 + r.random() * h:.0f}" r="5" fill="{WHITE}"/>' for _ in range(26))
    out += (f'<line x1="{x}" y1="{y - h / 2}" x2="{x}" y2="{y + h / 2}" stroke="{WOOD}" stroke-width="12"/>'
            f'<line x1="{x - w / 2}" y1="{y}" x2="{x + w / 2}" y2="{y}" stroke="{WOOD}" stroke-width="12"/>')
    return out


def wall_plaque(svg_logo, x, y, w=300, h=150):
    return (f'<rect x="{x - w / 2}" y="{y - h / 2}" width="{w}" height="{h}" rx="14" fill="{WHITE}" {p.S} stroke-width="5"/>'
            f'<g transform="translate({x} {y})">{svg_logo}</g>')


def wall_calendar(top, big, x, y, s=0.6, tab=BRICK):
    return f'<g transform="translate({x} {y}) scale({s})">{p.calendar(top, big, 300, 280, tab)}</g>'


def desk(x, y=900, w=760, col=DARKWOOD, front=True):
    """An office desk seen from the front: top edge at y-150, panel below."""
    return (f'<rect x="{x - w / 2}" y="{y - 170}" width="{w}" height="34" rx="6" fill="{col}" {p.S}/>'
            + (f'<rect x="{x - w / 2 + 20}" y="{y - 136}" width="{w - 40}" height="{1080 - y + 136}" fill="#8E6A48" {p.S}/>' if front else ""))


def office(sh, logo_key=None, cal=None, night=False, win_x=1500, plaque_x=420, wall=WALL2):
    """An executive's office: back wall with a window onto the city, a logo plaque, an optional wall calendar."""
    room(sh, wall=wall)
    sh.add(window(win_x, 360, 460, 330, night=night))
    if logo_key:
        sh.add(wall_plaque(plate(logo_key, 70), plaque_x, 300, 340, 160))
    if cal:
        sh.add(wall_calendar(cal[0], cal[1], 820, 300, 0.55, cal[2] if len(cal) > 2 else BRICK))


def nameplate(txt, x, y, col=INK, w=None):
    w = w or max(200, len(txt) * 22 + 60)
    return (f'<path d="M{x - w / 2} {y} L{x + w / 2} {y} L{x + w / 2 - 14} {y - 56} L{x - w / 2 + 14} {y - 56} Z" fill="{col}" {p.S} stroke-width="4"/>'
            + p._t(txt, x, y - 18, min(30, (w - 40) / (0.66 * max(1, len(txt)))), WHITE))


def auction_hall(sh, banner="LIGUE 1 TV RIGHTS · 2018", year=None, rows=True):
    """The auction room: a stage with the auctioneer's lectern, a banner, a price board, rows of chairs."""
    room(sh, wall="#E4D3B0", floor=CARPET, horizon=760)
    sh.add(f'<rect x="560" y="80" width="800" height="110" rx="12" fill="{LFP_B}" {p.S}/>' + p._t(banner, 960, 152, 44, WHITE))
    sh.add(f'<rect x="1420" y="230" width="380" height="300" rx="14" fill="#22282C" {p.S}/>'
           f'<rect x="1440" y="250" width="340" height="260" rx="8" fill="#2E4A3E"/>')          # the price board (chalk on it)
    sh.add(f'<path d="M0 760 L560 700 L1360 700 L1920 760 Z" fill="#C99A62" {p.S} stroke-width="4"/>')   # the stage
    if year:
        sh.add(wall_calendar(year[0], year[1], 300, 300, 0.55, year[2] if len(year) > 2 else LFP_B))


def lectern(sh):
    """The auctioneer's lectern (drawn after the auctioneer, in front of him)."""
    sh.add(f'<path d="M860 700 L1060 700 L1040 470 L880 470 Z" fill="{DARKWOOD}" {p.S}/>'
           f'<rect x="850" y="450" width="220" height="30" rx="6" fill="#8E6A48" {p.S} stroke-width="4"/>'
           f'<g transform="translate(960 600)">{plate("lfp", 46)}</g>')


def chairs_row(y, xs, col="#3B4650", s=1.0):
    return "".join(f'<g transform="translate({x} {y}) scale({s})"><rect x="-60" y="-150" width="120" height="150" rx="22" fill="{col}" {p.S}/>'
                   f'<rect x="-66" y="-10" width="132" height="26" rx="8" fill="#2E3740" {p.S} stroke-width="4"/></g>' for x in xs)


def paddle(txt, col=MUSTARD, ink=INK, r=74):
    return (f'<line x1="0" y1="0" x2="0" y2="150" {p.S} stroke-width="12"/><circle cy="-30" r="{r}" fill="{col}" {p.S} stroke-width="6"/>'
            + p._t(txt, 0, -30 + r * 0.22, r * 0.62 if len(txt) < 4 else r * 0.44, ink))


def chalk(c, sh, t, txt, x, y, size=70):
    """Chalk writing on the auction price board (cream ink on dark green)."""
    return c.handwrite(sh, t, txt, x, y, size, "#FBF5E6", anchor="middle", surface="dark")


def senate(sh, screen=""):
    """The Senate hearing room: a raised curved bench of senators behind name cards, the witness table and its
    microphone in front, a screen on the back wall (content centred at 960,250)."""
    room(sh, wall="#D9C7A4", floor="#9E4B3F", horizon=780)
    sh.add(f'<rect x="700" y="50" width="520" height="250" rx="12" fill="#22282C" {p.S}/><rect x="720" y="70" width="480" height="210" rx="6" fill="#E9F0EE"/>'
           f'<g transform="translate(960 175) scale(0.85)">{screen}</g>')


def senators(c, sh, t0, t1, n=7, seed=500):
    out = []
    for k in range(n):
        x = 240 + k * (1440 / (n - 1))
        y = 690 - 90 * math.sin(math.pi * k / (n - 1))
        out.append(char(c, sh, x, y, 0.55, [SENATOR, CLUB_PRES2, SENATOR, LEAGUE_EXEC][k % 4], face=0 if abs(k - n // 2) < 1 else (1 if k < n // 2 else -1),
                        pose="rest", mouth="flat", t0=t0, t1=t1, seed=seed + k))
    sh.add(f'<path d="M80 560 Q960 380 1840 560 L1840 760 Q960 580 80 760 Z" fill="{DARKWOOD}" {p.S}/>'   # the bench, over their legs
           + p._t("SÉNAT", 960, 640, 34, CREAM))
    return out


def witness_table(sh, x=960, y=1000, name=""):
    sh.add(f'<rect x="{x - 360}" y="{y - 120}" width="720" height="40" rx="8" fill="{DARKWOOD}" {p.S}/>'
           f'<rect x="{x - 330}" y="{y - 80}" width="660" height="200" fill="#8E6A48" {p.S}/>'
           f'<path d="M{x + 120} {y - 120} q 10 -60 -20 -110" fill="none" {p.S} stroke-width="6"/><circle cx="{x + 100}" cy="{y - 236}" r="16" fill="#22282C"/>')
    if name:
        sh.add(nameplate(name, x - 140, y - 120, INK2))


def courtroom(sh):
    """The competition authority's hearing: a raised bench with a seal, two counsel tables, a gallery rail."""
    room(sh, wall="#DCCBA8", floor="#A8835A", horizon=760)
    sh.add(f'<rect x="660" y="330" width="600" height="430" fill="{DARKWOOD}" {p.S}/>'
           f'<rect x="640" y="310" width="640" height="40" rx="6" fill="#8E6A48" {p.S}/>'
           f'<circle cx="960" cy="180" r="90" fill="{MUSTARD}" {p.S} stroke-width="6"/>' + p._t("AUTORITÉ", 960, 172, 26, INK) + p._t("DE LA CONCURRENCE", 960, 204, 18, INK))
    for x in (380, 1540):
        sh.add(f'<rect x="{x - 220}" y="850" width="440" height="34" rx="6" fill="{DARKWOOD}" {p.S}/><rect x="{x - 200}" y="884" width="400" height="200" fill="#8E6A48" {p.S}/>')


def apartment(sh, studio_x=520, pent_x=1380):
    """A cut-away apartment block: a cramped studio (left) and a penthouse (right) on the top floor, next door."""
    sh.surface = "sky"
    sh.add('<rect x="0" y="0" width="1920" height="1080" fill="#CFE0DC"/><rect x="0" y="960" width="1920" height="120" fill="#BDB08E"/>')
    sh.add(f'<rect x="120" y="140" width="1680" height="820" fill="#D9CBAA" {p.S}/>'
           f'<line x1="120" y1="560" x2="1800" y2="560" {p.S} stroke-width="8"/><line x1="900" y1="140" x2="900" y2="560" {p.S} stroke-width="8"/>')
    # studio: small, bare: bed, one window
    sh.add(f'<rect x="140" y="160" width="740" height="390" fill="#E4D8B8"/>'
           f'<rect x="200" y="460" width="240" height="80" rx="10" fill="#7FA6A0" {p.S} stroke-width="4"/><rect x="200" y="430" width="70" height="40" rx="8" fill="{WHITE}" {p.S} stroke-width="4"/>'
           f'<rect x="560" y="220" width="160" height="140" fill="#BFD6DA" {p.S} stroke-width="5"/><line x1="640" y1="220" x2="640" y2="360" {p.S} stroke-width="4"/>')
    # penthouse: wide glass, plants, sofa, chandelier
    sh.add(f'<rect x="920" y="160" width="860" height="390" fill="#F2EAD3"/>'
           f'<rect x="980" y="200" width="740" height="220" fill="#BFD6DA" {p.S} stroke-width="5"/>'
           + "".join(f'<line x1="{980 + k * 148}" y1="200" x2="{980 + k * 148}" y2="420" {p.S} stroke-width="4"/>' for k in range(1, 5))
           + f'<rect x="1300" y="470" width="300" height="70" rx="20" fill="{MUSTARD}" {p.S} stroke-width="4"/>'
           + "".join(f'<g transform="translate({x} 540)"><rect x="-26" y="-50" width="52" height="50" fill="{BRICK}" {p.S} stroke-width="4"/>'
                     f'<circle cx="0" cy="-80" r="40" fill="{MONEY}" {p.S} stroke-width="4"/></g>' for x in (1000, 1720))
           + f'<line x1="1350" y1="160" x2="1350" y2="200" {p.S} stroke-width="4"/><circle cx="1350" cy="210" r="16" fill="{MUSTARD}" {p.S} stroke-width="4"/>')
    # lower floors: windows
    for k in range(8):
        sh.add(f'<rect x="{200 + k * 200}" y="640" width="120" height="120" fill="#BFD6DA" {p.S} stroke-width="5"/>'
               f'<rect x="{200 + k * 200}" y="810" width="120" height="120" fill="#BFD6DA" {p.S} stroke-width="5"/>')
    sh.add(f'<rect x="860" y="860" width="200" height="100" fill="{BRICK}" {p.S}/>')


def tv_studio(sh, logo_key="telefoot", lit=True, desk_x=960):
    """A TV studio: lighting rig, a big logo wall, a presenters' desk, studio cameras on the floor."""
    room(sh, wall="#2A3B44" if not lit else "#3B4F5C", floor="#22282C", horizon=820, skirting=False)
    sh.surface = "dark"
    sh.add(f'<rect x="0" y="40" width="1920" height="26" fill="#22282C"/>'
           + "".join(f'<g transform="translate({x} 66)"><rect x="-26" y="0" width="52" height="60" rx="8" fill="#22282C" {p.S} stroke-width="3"/>'
                     f'<path d="M-30 60 L30 60 L80 {500 if lit else 60} L-80 {500 if lit else 60} Z" fill="{MUSTARD}" opacity="{.16 if lit else 0}"/></g>' for x in (420, 960, 1500)))
    sh.add(f'<rect x="560" y="180" width="800" height="380" rx="16" fill="#1E2F5C" {p.S}/>'
           f'<g transform="translate(960 370)">{plate(logo_key, 110)}</g>')
    sh.add(f'<path d="M{desk_x - 420} 820 L{desk_x + 420} 820 L{desk_x + 360} 640 L{desk_x - 360} 640 Z" fill="#E9DFC4" {p.S}/>'
           f'<rect x="{desk_x - 380}" y="620" width="760" height="30" rx="6" fill="{CREAM}" {p.S} stroke-width="4"/>')


def studio_camera(x, y=1080, s=1.0, face=1):
    f = face
    return (f'<g transform="translate({x} {y}) scale({s * f} {s})"><rect x="-20" y="-300" width="40" height="300" fill="#22282C" {p.S} stroke-width="4"/>'
            f'<rect x="-120" y="-420" width="220" height="130" rx="16" fill="#3B4650" {p.S}/><rect x="100" y="-400" width="60" height="90" rx="10" fill="#22282C" {p.S} stroke-width="4"/>'
            f'<circle cx="150" cy="-355" r="22" fill="#7FB3D5" {p.S} stroke-width="4"/></g>')


def bank(sh):
    room(sh, wall="#E4D8B8", floor="#B8AE98", horizon=800)
    sh.add("".join(f'<rect x="{x}" y="120" width="60" height="680" fill="{WHITE}" {p.S} stroke-width="5"/>' for x in (180, 1680)))
    sh.add(f'<rect x="300" y="110" width="1320" height="100" rx="10" fill="#7FA6A0" {p.S}/>' + p._t("BANK", 960, 178, 56, WHITE))
    sh.add(f'<circle cx="1500" cy="480" r="170" fill="#9AA3A8" {p.S} stroke-width="8"/><circle cx="1500" cy="480" r="120" fill="#B8C0C4" {p.S} stroke-width="6"/>'
           + "".join(f'<line x1="1500" y1="480" x2="{1500 + 110 * math.cos(a):.0f}" y2="{480 + 110 * math.sin(a):.0f}" {p.S} stroke-width="8"/>' for a in (0, 2.1, 4.2)))


def corkboard(sh):
    sh.add(Y.cork_board())
    sh.surface = "cork"


def thread(x0, y0, x1, y1):
    return f'<path d="M{x0} {y0} Q{(x0 + x1) / 2} {max(y0, y1) + 60} {x1} {y1}" fill="none" stroke="{BRICK}" stroke-width="5"/>'


def stadium_ext(sh, name="", gates_locked=False, night=False):
    """A stadium from the street: the bowl, floodlights, the gates."""
    sky = "#2C4A5A" if night else "#CFE0DC"
    sh.surface = "night" if night else "sky"
    sh.add(f'<rect x="0" y="0" width="1920" height="1080" fill="{sky}"/><rect x="0" y="860" width="1920" height="220" fill="#BDB08E"/>')
    sh.add(f'<g transform="translate(960 870)">{p.stadium(1500, crowd=not gates_locked)}</g>')
    if gates_locked:
        sh.add(f'<rect x="760" y="700" width="400" height="170" fill="#22282C" {p.S}/>'
               + "".join(f'<line x1="{780 + k * 40}" y1="700" x2="{780 + k * 40}" y2="870" stroke="#9AA3A8" stroke-width="8"/>' for k in range(10)))


def rain(c, sh, t0, n=40, seed=3, col="#7FA6A0"):
    r = random.Random(seed)
    for k in range(n):
        x, y = r.randint(0, 1920), r.randint(-200, 900)
        i = c.item(sh, f'<line x1="0" y1="0" x2="-14" y2="44" stroke="{col}" stroke-width="5" stroke-linecap="round"/>', x, y, 1, None)
        c.tween(i, t0, 1.2 + r.random(), "translate(0 0) scale(1)", "translate(-80 260) scale(1)", "none", repeat=6)


def apt_windows_night(c, sh, t0, cols=8, rows=4, lit=(), seed=9, t_lit=None, fans=True):
    """An apartment block at night: a grid of windows; the ones in `lit` glow, each with a fan watching football."""
    sh.surface = "night"
    sh.add('<rect x="0" y="0" width="1920" height="1080" fill="#22344A"/><rect x="160" y="80" width="1600" height="1000" fill="#3E4F5E"/>')
    r = random.Random(seed)
    out = []
    for k in range(cols * rows):
        cx, cy = 240 + (k % cols) * 196, 160 + (k // cols) * 230
        sh.add(f'<rect x="{cx}" y="{cy}" width="150" height="170" fill="#2A3442" {p.S} stroke-width="4"/>')
        if k in lit:
            g = (f'<rect x="0" y="0" width="150" height="170" fill="#F2D88A"/>'
                 f'<rect x="78" y="40" width="58" height="40" rx="4" fill="#6FA36A" {p.S} stroke-width="3"/>'
                 f'<circle cx="44" cy="96" r="20" fill="{FACE}" {p.S} stroke-width="3"/><path d="M14 170 Q44 104 74 170 Z" fill="{[BRICK, "#1E2F5C", SKY, MONEY][k % 4]}" {p.S} stroke-width="3"/>')
            tt = (t_lit or {}).get(k)
            out.append(c.item(sh, g, cx, cy, 1, tt, "fade" if tt is not None else "pop"))
    return out


def paris_street(night=False):
    """A Paris street: Haussmann façades, the Eiffel Tower in the distance (not Milan's skyline)."""
    sky = "#CFE0DC" if not night else "#2C4A5A"
    tower = (f'<g transform="translate(1560 860)"><path d="M-110 0 Q-40 -200 -14 -520 L14 -520 Q40 -200 110 0 L70 0 Q20 -150 0 -160 Q-20 -150 -70 0 Z" fill="#94B2AD"/>'
             f'<rect x="-70" y="-250" width="140" height="18" fill="#94B2AD"/><rect x="-40" y="-400" width="80" height="14" fill="#94B2AD"/>'
             f'<line x1="0" y1="-520" x2="0" y2="-580" stroke="#94B2AD" stroke-width="8"/></g>')
    fac = ""
    for k in range(5):
        x = -40 + k * 300
        h = 380 + (k % 2) * 40
        fac += (f'<rect x="{x}" y="{860 - h}" width="280" height="{h}" fill="#E4D8B8" stroke="#B5A684" stroke-width="4"/>'
                f'<path d="M{x - 10} {860 - h} L{x + 140} {860 - h - 70} L{x + 290} {860 - h} Z" fill="#8EA4A8" stroke="#B5A684" stroke-width="4"/>'
                + "".join(f'<rect x="{x + 30 + c * 80}" y="{860 - h + 50 + r * 100}" width="50" height="70" fill="#BFD6DA" stroke="#B5A684" stroke-width="3"/>'
                          for r in range(int((h - 100) / 100)) for c in range(3)))
    return (f'<rect x="0" y="0" width="1920" height="1080" fill="{sky}"/>' + tower + fac
            + '<rect x="0" y="860" width="1920" height="220" fill="#BDB08E"/><line x1="0" y1="860" x2="1920" y2="860" stroke="#165A5C" stroke-width="5"/>')
