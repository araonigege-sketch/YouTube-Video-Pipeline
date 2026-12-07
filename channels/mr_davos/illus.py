"""Mr. Davos illustrations, drawn in code (CineCode dark-keynote grammar, multi-colour per the owner).

Each function draws one full-frame illustration page on the composition `c` between t0 and t1
(composition seconds). Illustrations play through uninterrupted: every beat is anchored to the
narration with `c.t("phrase", t0)`, so something new appears every few seconds without cutting away.

Grammar: near-black stage + hairline grid; line work draws on (stroke-dash), surfaces fill with a
soft tint of their colour; each concept keeps one colour through the episode (captain = accent gold,
first officer = c1 sky, pilot flying = c3 mint, pilot monitoring = c2 violet, warnings = c4 coral).
"""
from __future__ import annotations

import sys
import html

from channels.mr_davos.typo import esc


def _svg(inner: str) -> str:
    return (f'<svg viewBox="0 0 1920 1080" width="1920" height="1080" style="position:absolute;inset:0" '
            f'fill="none" stroke-linecap="round" stroke-linejoin="round">{inner}</svg>')


def _line(id_, d, color, w=3, op=1.0):
    return (f'<path id="{id_}" d="{d}" stroke="{color}" stroke-width="{w}" stroke-opacity="{op}" '
            f'pathLength="1" stroke-dasharray="1" stroke-dashoffset="1"/>')


def _cockpit_shell(g: str, p: dict, drawn: bool) -> tuple[str, list[str]]:
    """Top-down cockpit: nose shell, windshield, panel, centre pedestal, two seats. Returns svg + ids to draw."""
    W = "rgba(244,242,238,.55)"
    parts = [
        (f"{g}sh", "M560 930 L560 450 Q560 170 960 140 Q1360 170 1360 450 L1360 930", W, 3),
        (f"{g}ws", "M650 420 Q675 245 960 222 Q1245 245 1270 420", p["c1"], 3),
        (f"{g}wd1", "M800 262 L815 410", p["c1"], 2),
        (f"{g}wd2", "M1120 262 L1105 410", p["c1"], 2),
        (f"{g}pn", "M660 450 L1260 450 Q1280 450 1280 470 L1280 505 Q1280 525 1260 525 L660 525 Q640 525 640 505 "
                   "L640 470 Q640 450 660 450 Z", W, 2.5),
        (f"{g}pd", "M915 545 L1005 545 Q1020 545 1020 560 L1020 800 Q1020 815 1005 815 L915 815 Q900 815 900 800 "
                   "L900 560 Q900 545 915 545 Z", W, 2.5),
    ]
    out, ids = [], []
    for id_, d, col, w in parts:
        if drawn:
            out.append(f'<path id="{id_}" d="{d}" stroke="{col}" stroke-width="{w}"/>')
        else:
            out.append(_line(id_, d, col, w))
            ids.append(id_)
    # instrument screens on the panel (small rounded rects)
    for k, x in enumerate((690, 800, 1010, 1120)):
        out.append(f'<rect class="{g}scr" x="{x}" y="465" width="90" height="45" rx="7" fill="{p["c1"]}" fill-opacity=".14" '
                   f'stroke="{p["c1"]}" stroke-opacity=".5" stroke-width="1.5"/>')
    # seats
    for side, x in (("L", 700), ("R", 1050)):
        out.append(f'<g id="{g}seat{side}"><rect x="{x}" y="575" width="170" height="215" rx="44" '
                   f'fill="rgba(255,255,255,.03)" stroke="{W}" stroke-width="2.5"/>'
                   f'<rect x="{x + 30}" y="805" width="110" height="46" rx="20" fill="rgba(255,255,255,.03)" stroke="{W}" stroke-width="2.5"/></g>')
    return "".join(out), ids


def _stripes(n: int, color: str) -> str:
    return "".join(f'<span style="display:inline-block;width:46px;height:9px;border-radius:3px;background:{color};'
                   f'margin-right:10px"></span>' for _ in range(n))


def _seat_label(gid, side, name, sub, stripes, color):
    pos = "right:1440px;text-align:right" if side == "L" else "left:1440px"
    return (f'<div id="{gid}lab{side}" style="position:absolute;{pos};top:575px;width:520px;opacity:0">'
            f'<div style="font-family:\'Inter Display\';font-weight:800;font-size:54px;letter-spacing:.06em;color:{color}">{esc(name)}</div>'
            f'<div style="margin:16px 0 18px">{_stripes(stripes, color)}</div>'
            f'<div style="font-weight:600;font-size:26px;letter-spacing:.18em;text-transform:uppercase;color:#C9CCD1;white-space:nowrap">{esc(sub)}</div></div>')


def _light_seat(c, gid, side, color, t):
    sel = f"#{gid}seat{side} rect"
    c.tw(f'tl.to("{sel}",{{attr:{{stroke:"{color}"}},fill:"{color}",fillOpacity:0.2,duration:0.5,ease:"power2.out"}},{t:.3f});')
    c.tw(f'tl.fromTo("#{gid}glow{side}",{{opacity:0,scale:0.6}},{{opacity:1,scale:1,duration:0.8,ease:"power2.out"}},{t:.3f});')


def cockpit(c, s, t0, t1):
    """Who sits where. phase: seats (captain, first officer, coffee gag) | swap (pilot flying / monitoring trade places)."""
    p = c.p
    gid = c.nid("ck")
    phase = s.get("phase", "seats")
    drawn = phase != "seats"
    shell, ids = _cockpit_shell(gid, p, drawn)
    glows = "".join(f'<div id="{gid}glow{side}" style="position:absolute;left:{x - 140}px;top:540px;width:450px;height:450px;'
                    f'border-radius:50%;background:radial-gradient(circle,{col}33 0%,transparent 62%);opacity:0"></div>'
                    for side, x, col in (("L", 700, p["accent"]), ("R", 1050, p["c1"])))
    labels = (_seat_label(gid, "L", "CAPTAIN", s.get("cap_sub", "In command · final call"), 4, p["accent"])
              + _seat_label(gid, "R", "FIRST OFFICER", s.get("fo_sub", "The co-pilot"), 3, p["c1"]))
    extra = ""
    if phase == "seats":
        # coffee cup by the right seat, struck out in coral
        extra = (f'<g transform="translate(1270 600)"><g id="{gid}cup" opacity="0">'
                 f'<path d="M0 0 L70 0 L62 78 Q60 90 48 90 L22 90 Q10 90 8 78 Z" fill="rgba(255,255,255,.06)" stroke="#E9E4DA" stroke-width="3"/>'
                 f'<path d="M70 18 Q100 18 98 42 Q96 62 66 60" stroke="#E9E4DA" stroke-width="3"/>'
                 f'<path d="M22 -18 Q14 -32 24 -44 M44 -18 Q36 -32 46 -44" stroke="#E9E4DA" stroke-width="2.5" stroke-opacity=".7"/></g></g>'
                 + _line(f"{gid}x1", "M1250 585 L1385 705", p["c4"], 7) + _line(f"{gid}x2", "M1385 585 L1250 705", p["c4"], 7))
    badges = ""
    if phase == "swap":
        badges = "".join(
            f'<div style="position:absolute;left:{x}px;top:885px;width:0;display:flex;justify-content:center">'
            f'<div id="{gid}b{k}" style="opacity:0;padding:14px 28px;border-radius:999px;background:{col}26;border:2px solid {col};'
            f'color:{col};font-weight:700;font-size:25px;letter-spacing:.16em;white-space:nowrap">{txt}</div></div>'
            for k, (x, col, txt) in enumerate(((785, p["c3"], "PILOT FLYING"), (1135, p["c2"], "PILOT MONITORING"))))
        badges += (f'<div id="{gid}nf" style="position:absolute;left:0;right:0;top:70px;text-align:center;opacity:0;'
                   f'font-weight:600;font-size:28px;letter-spacing:.3em;color:#C9CCD1">NEXT FLIGHT</div>')
    inner = c.stage() + glows + _svg(shell + extra) + labels + badges
    c.add(gid, t0, t1, inner, z=10, cls="page")

    if phase == "seats":
        for k, id_ in enumerate(ids):
            c.draw(f"#{id_}", t0 + 0.05 + 0.12 * k, 0.9, 1)
        c.tw(f'tl.fromTo("#{gid} .{gid}scr",{{opacity:0}},{{opacity:1,duration:0.4,stagger:0.08}},{t0 + 0.6:.3f});')
        c.tw(f'tl.fromTo("#{gid}seatL,#{gid}seatR",{{opacity:0,y:20}},{{opacity:1,y:0,duration:0.5,stagger:0.1}},{t0 + 0.5:.3f});')
        tc = c.t(s.get("cap_at", "captain"), t0, 0.1)
        _light_seat(c, gid, "L", p["accent"], tc)
        c.rise(f"#{gid}labL", tc, 0.6, 18, 0.1)
        tf = c.t(s.get("fo_at", "first officer"), t0, 0.1)
        _light_seat(c, gid, "R", p["c1"], tf)
        c.rise(f"#{gid}labR", tf, 0.6, 18, 0.1)
        tcf = c.t(s.get("cup_at", "hold the coffee"), t0, 0.1)
        c.tw(f'tl.fromTo("#{gid}cup",{{opacity:0,y:20}},{{opacity:1,y:0,duration:0.45,ease:"power2.out"}},{tcf:.3f});')
        tx = c.t(s.get("x_at", "coffee"), tcf, 0.0) + 0.35
        c.draw(f"#{gid}x1", tx, 0.25, 1)
        c.draw(f"#{gid}x2", tx + 0.2, 0.25, 1)
    else:
        c.tw(f'tl.fromTo("#{gid} svg",{{opacity:0}},{{opacity:1,duration:0.45}},{t0:.3f});')
        _light_seat(c, gid, "L", p["accent"], t0)
        _light_seat(c, gid, "R", p["c1"], t0)
        c.tw(f'tl.fromTo("#{gid}labL,#{gid}labR",{{opacity:0}},{{opacity:0.55,duration:0.5}},{t0:.3f});')
        ta = c.t(s.get("fly_at", "One flies"), t0 - 0.5, 0.1)
        tb = c.t(s.get("mon_at", "monitors"), ta, 0.1)
        tn = c.t(s.get("next_at", "next flight"), tb, 0.1)
        tsw = c.t(s.get("swap_at", "swap"), tn, 0.15)
        c.tw(f'tl.fromTo("#{gid}b0",{{opacity:0,y:20}},{{opacity:1,y:0,duration:0.5,ease:"power3.out"}},{ta:.3f});')
        c.tw(f'tl.fromTo("#{gid}b1",{{opacity:0,y:20}},{{opacity:1,y:0,duration:0.5,ease:"power3.out"}},{tb:.3f});')
        c.rise(f"#{gid}nf", tn, 0.5, 10)
        # the badges trade seats along an arc
        c.tw(f'tl.to("#{gid}b0",{{keyframes:[{{x:175,y:-70,duration:0.45,ease:"power2.out"}},{{x:350,y:0,duration:0.45,ease:"power2.in"}}]}},{tsw:.3f});')
        c.tw(f'tl.to("#{gid}b1",{{keyframes:[{{x:-175,y:70,duration:0.45,ease:"power2.out"}},{{x:-350,y:0,duration:0.45,ease:"power2.in"}}]}},{tsw:.3f});')


def ladder(c, s, t0, t1):
    """The licence ladder: rungs light bottom-up as each is named.
    s.rungs: [{t: "Private pilot", sub: "40 h minimum", a: "phrase", color: c3}, ...] (bottom first);
    s.lit: index of a rung already lit when the page opens (re-entering the ladder later in the episode)."""
    p = c.p
    gid = c.nid("ld")
    rungs = s["rungs"]
    n = len(rungs)
    top, bot, x0, x1 = 170, 900, 640, 1280
    step = (bot - top) / max(1, n - 1)
    rails = _line(f"{gid}r1", f"M{x0} {bot + 60} L{x0} {top - 50}", "rgba(244,242,238,.45)", 3) + \
        _line(f"{gid}r2", f"M{x1} {bot + 60} L{x1} {top - 50}", "rgba(244,242,238,.45)", 3)
    bars, labs = [], []
    for k, r in enumerate(rungs):
        y = bot - k * step
        col = p.get(r.get("color", "c1"), r.get("color", p["c1"]))
        bars.append(f'<rect id="{gid}b{k}" x="{x0}" y="{y - 9}" width="{x1 - x0}" height="18" rx="9" '
                    f'fill="rgba(255,255,255,.06)" stroke="rgba(255,255,255,.18)" stroke-width="1.5"/>')
        labs.append(f'<div id="{gid}l{k}" style="position:absolute;left:{x1 + 60}px;top:{y - 44}px;opacity:0">'
                    f'<div style="font-family:\'Inter Display\';font-weight:800;font-size:46px;color:{col}">{esc(r["t"])}</div>'
                    f'<div style="font-weight:600;font-size:24px;letter-spacing:.16em;text-transform:uppercase;color:#C9CCD1;margin-top:6px">'
                    f'{esc(r.get("sub", ""))}</div></div>'
                    f'<div id="{gid}n{k}" style="position:absolute;right:{1920 - x0 + 50}px;top:{y - 26}px;opacity:0;'
                    f'font-family:\'Inter Display\';font-weight:800;font-size:44px;color:{col}">{k + 1:02d}</div>')
    title = (f'<div style="position:absolute;left:0;right:0;top:64px;text-align:center;font-weight:600;font-size:28px;'
             f'letter-spacing:.3em;text-transform:uppercase;color:#C9CCD1">{esc(s.get("title", "THE LADDER"))}</div>')
    c.add(gid, t0, t1, c.stage() + _svg(rails + "".join(bars)) + "".join(labs) + title, z=10, cls="page")
    c.draw(f"#{gid}r1", t0 + 0.05, 0.8, 1)
    c.draw(f"#{gid}r2", t0 + 0.15, 0.8, 1)
    c.tw(f'tl.fromTo("#{gid} rect",{{opacity:0,scaleX:0.6,transformOrigin:"50% 50%"}},'
         f'{{opacity:1,scaleX:1,duration:0.45,stagger:0.08,ease:"power2.out"}},{t0 + 0.4:.3f});')
    prev = None
    for k, r in enumerate(rungs):
        col = p.get(r.get("color", "c1"), r.get("color", p["c1"]))
        if k <= s.get("lit", -1):
            ta = t0 + 0.6
        elif "a" in r:
            ta = c.t(r["a"], t0, 0.1)
        else:
            continue                      # not reached yet in this appearance: stays unlit
        c.tw(f'tl.to("#{gid}b{k}",{{attr:{{fill:"{col}",stroke:"{col}"}},fillOpacity:0.85,duration:0.45}},{ta:.3f});')
        c.rise(f"#{gid}l{k}", ta, 0.5, 14)
        c.rise(f"#{gid}n{k}", ta, 0.5, 14)
        if prev is not None:
            c.tw(f'tl.to("#{gid}l{prev}",{{opacity:0.45,duration:0.4}},{ta:.3f});')
        prev = k


def hours(c, s, t0, t1):
    """The 1,500-hour wall. A track from 0 to s.need (1500); Jake's hours (s.have, 250) fill in mint; the gap glows coral
    with its size; optional s.months: the gap then fills month by month (s.per_month hours each) from s.fill_at."""
    p = c.p
    gid = c.nid("hr")
    need, have = s.get("need", 1500), s.get("have", 250)
    X0, X1, Y = 200, 1720, 560
    W = X1 - X0
    xh = X0 + W * have / need
    track = (f'<rect x="{X0}" y="{Y - 26}" width="{W}" height="52" rx="26" fill="rgba(255,255,255,.05)" stroke="rgba(255,255,255,.16)"/>'
             f'<rect id="{gid}have" x="{X0}" y="{Y - 26}" width="{xh - X0}" height="52" rx="26" fill="{p["c3"]}" transform-origin="{X0} {Y}"/>'
             f'<rect id="{gid}gap" x="{xh + 6}" y="{Y - 26}" width="{X1 - xh - 6}" height="52" rx="26" fill="{p["c4"]}" fill-opacity=".22" '
             f'stroke="{p["c4"]}" stroke-width="2" stroke-dasharray="10 8"/>')
    months = ""
    if s.get("months"):
        m = s["months"]
        per = s.get("per_month", 80)
        for k in range(m):
            xa = xh + 6 + (X1 - xh - 6) * k / m
            wa = (X1 - xh - 6) / m - 4
            months += f'<rect class="{gid}m" x="{xa:.1f}" y="{Y - 22}" width="{wa:.1f}" height="44" rx="8" fill="{p["c1"]}" opacity="0"/>'
    ticks = "".join(f'<text x="{X0 + W * v / need:.0f}" y="{Y + 84}" fill="#9AA0A6" font-family="Inter" font-weight="600" font-size="26" '
                    f'text-anchor="middle">{v:,}</text>' for v in (0, 500, 1000, 1500))
    lab_have = (f'<div id="{gid}lh" style="position:absolute;left:{xh - 200}px;width:400px;top:{Y - 170}px;text-align:center;opacity:0">'
                f'<div style="font-family:\'Inter Display\';font-weight:900;font-size:78px;color:{p["c3"]}">{have:,}</div>'
                f'<div style="font-weight:600;font-size:24px;letter-spacing:.18em;color:#C9CCD1">HOURS NOW</div></div>')
    lab_need = (f'<div id="{gid}ln" style="position:absolute;left:{X1 - 300}px;width:400px;top:{Y - 170}px;text-align:center;opacity:0">'
                f'<div style="font-family:\'Inter Display\';font-weight:900;font-size:78px;color:{p["accent"]}">{need:,}</div>'
                f'<div style="font-weight:600;font-size:24px;letter-spacing:.18em;color:#C9CCD1">HOURS NEEDED</div></div>')
    gap = need - have
    lab_gap = (f'<div id="{gid}lg" style="position:absolute;left:{(xh + X1) / 2 - 300}px;width:600px;top:{Y + 120}px;text-align:center;opacity:0">'
               f'<div style="font-family:\'Inter Display\';font-weight:900;font-size:96px;color:{p["c4"]}">{gap:,}</div>'
               f'<div style="font-weight:600;font-size:26px;letter-spacing:.18em;color:#C9CCD1">{esc(s.get("gap_label", "HOURS STILL TO GO"))}</div></div>')
    lab_m = ""
    if s.get("months"):
        lab_m = (f'<div id="{gid}lm" style="position:absolute;left:0;right:0;top:{Y + 300}px;text-align:center;opacity:0;'
                 f'font-weight:700;font-size:40px;color:{p["c1"]}">{s.get("per_month", 80)} hours a month · {s["months"]} months</div>')
    c.add(gid, t0, t1, c.stage() + _svg(track + months + ticks) + lab_have + lab_need + lab_gap + lab_m, z=10, cls="page")
    c.tw(f'tl.fromTo("#{gid} svg",{{opacity:0}},{{opacity:1,duration:0.4}},{t0:.3f});')
    th = _at(c, s["have_at"], t0) if "have_at" in s else t0 + 0.3
    c.tw(f'tl.fromTo("#{gid}have",{{scaleX:0}},{{scaleX:1,duration:0.8,ease:"power3.out"}},{th:.3f});')
    c.rise(f"#{gid}lh", th, 0.5, 14, 0.3)
    tn = _at(c, s["need_at"], t0) if "need_at" in s else th + 1.2
    c.rise(f"#{gid}ln", tn, 0.5, 14)
    c.tw(f'tl.fromTo("#{gid}gap",{{opacity:0}},{{opacity:1,duration:0.5}},{tn:.3f});')
    tg = _at(c, s["gap_at"], t0) if "gap_at" in s else tn + 1.2
    c.rise(f"#{gid}lg", tg, 0.6, 18)
    if s.get("months"):
        tf = _at(c, s["fill_at"], t0) if "fill_at" in s else tg + 1.5
        dur = max(1.0, (c.t(s["fill_end"], tf, 0.0) - tf) if "fill_end" in s else 3.0)
        c.tw(f'tl.to("#{gid} .{gid}m",{{opacity:0.9,duration:0.12,stagger:{dur / s["months"]:.3f}}},{tf:.3f});')
        c.rise(f"#{gid}lm", tf, 0.5, 12)


def _at(c, x, base):
    """Anchor: number = seconds after base; "phrase" = when it is spoken (searching from base)."""
    return base + float(x) if isinstance(x, (int, float)) else c.t(x, base, 0.1)


def bars(c, s, t0, t1):
    """Vertical bar chart drawn bar by bar. s.items: [{label, value, text, a, color}], s.max, s.title, s.note."""
    p = c.p
    gid = c.nid("bc")
    items = s["items"]
    n = len(items)
    vmax = s.get("max") or max(it["value"] for it in items) * 1.15
    X0, X1, Y0, Y1 = 360, 1560, 860, 250
    slot = (X1 - X0) / n
    bw = min(220, slot * 0.56)
    base = f'<line x1="{X0 - 40}" y1="{Y0}" x2="{X1 + 40}" y2="{Y0}" stroke="rgba(244,242,238,.35)" stroke-width="2"/>'
    rects, labs = [], []
    for k, it in enumerate(items):
        col = p.get(it.get("color", "c1"), it.get("color", p["c1"]))
        h = (Y0 - Y1) * it["value"] / vmax
        x = X0 + slot * k + (slot - bw) / 2
        rects.append(f'<rect id="{gid}r{k}" x="{x:.0f}" y="{Y0 - h:.0f}" width="{bw:.0f}" height="{h:.0f}" rx="14" '
                     f'fill="{col}" fill-opacity=".88" style="transform-origin:{x + bw / 2:.0f}px {Y0}px"/>')
        labs.append(f'<div id="{gid}v{k}" style="position:absolute;left:{x - 60:.0f}px;width:{bw + 120:.0f}px;top:{Y0 - h - 92:.0f}px;'
                    f'text-align:center;opacity:0;font-family:\'Inter Display\';font-weight:900;font-size:60px;color:{col}">'
                    f'{esc(it.get("text", str(it["value"])))}</div>'
                    f'<div id="{gid}l{k}" style="position:absolute;left:{x - 80:.0f}px;width:{bw + 160:.0f}px;top:{Y0 + 22}px;'
                    f'text-align:center;opacity:0;font-weight:600;font-size:30px;letter-spacing:.08em;color:#C9CCD1">'
                    f'{esc(it["label"])}</div>')
    title = (f'<div id="{gid}t" style="position:absolute;left:0;right:0;top:90px;text-align:center;font-weight:600;font-size:30px;'
             f'letter-spacing:.24em;text-transform:uppercase;color:#C9CCD1;opacity:0">{esc(s.get("title", ""))}</div>')
    note = (f'<div id="{gid}n" style="position:absolute;left:0;right:0;top:965px;text-align:center;font-weight:500;font-size:24px;'
            f'letter-spacing:.12em;color:#8A9096;opacity:0">{esc(s.get("note", ""))}</div>')
    c.add(gid, t0, t1, c.stage() + _svg(base + "".join(rects)) + "".join(labs) + title + note, z=10, cls="page")
    c.rise(f"#{gid}t", t0, 0.5, 10, 0.1)
    c.tw(f'tl.fromTo("#{gid} line",{{opacity:0}},{{opacity:1,duration:0.4}},{t0:.3f});')
    for k, it in enumerate(items):
        ta = _at(c, it["a"], t0) if "a" in it else t0 + 0.5 + 0.7 * k
        c.tw(f'tl.fromTo("#{gid}r{k}",{{scaleY:0}},{{scaleY:1,duration:0.8,ease:"power3.out"}},{ta:.3f});')
        c.rise(f"#{gid}v{k}", ta, 0.5, 14, 0.45)
        c.rise(f"#{gid}l{k}", ta, 0.4, 8)
    for k, it in enumerate(items):
        if "dim_at" in it:
            c.tw(f'tl.to("#{gid}r{k},#{gid}v{k}",{{opacity:0.35,duration:0.4}},{_at(c, it["dim_at"], t0):.3f});')
    if s.get("note"):
        c.rise(f"#{gid}n", _at(c, s.get("note_at", 1.0), t0), 0.5, 8)


def timeline(c, s, t0, t1):
    """Horizontal timeline; points light left to right. s.points: [{t, sub, a, color}], s.title, s.total {t, sub, a}."""
    p = c.p
    gid = c.nid("tl")
    pts = s["points"]
    n = len(pts)
    X0, X1, Y = 230, 1690, 520
    xs = [X0 + (X1 - X0) * k / max(1, n - 1) for k in range(n)]
    track = f'<line x1="{X0}" y1="{Y}" x2="{X1}" y2="{Y}" stroke="rgba(244,242,238,.16)" stroke-width="6" stroke-linecap="round"/>'
    segs = "".join(_line(f"{gid}s{k}", f"M{xs[k]} {Y} L{xs[k + 1]} {Y}", p.get(pts[k + 1].get("color", "c1"), p["c1"]), 6)
                   for k in range(n - 1))
    dots = "".join(f'<circle id="{gid}d{k}" cx="{xs[k]:.0f}" cy="{Y}" r="18" fill="{p.get(pt.get("color", "c1"), p["c1"])}" '
                   f'style="transform-origin:{xs[k]:.0f}px {Y}px" opacity="0"/>' for k, pt in enumerate(pts))
    labs = "".join(
        f'<div id="{gid}l{k}" style="position:absolute;left:{xs[k] - 210:.0f}px;width:420px;bottom:{1080 - Y + 44}px;text-align:center;opacity:0">'
        f'<div style="font-family:\'Inter Display\';font-weight:900;font-size:66px;line-height:1.04;color:{p.get(pt.get("color", "c1"), p["c1"])}">{esc(pt["t"])}</div></div>'
        f'<div id="{gid}u{k}" style="position:absolute;left:{xs[k] - 190:.0f}px;width:380px;top:{Y + 46}px;text-align:center;opacity:0;'
        f'font-weight:600;font-size:26px;line-height:1.3;letter-spacing:.06em;color:#C9CCD1">{esc(pt.get("sub", ""))}</div>'
        for k, pt in enumerate(pts))
    title = (f'<div id="{gid}t" style="position:absolute;left:0;right:0;top:110px;text-align:center;font-weight:600;font-size:30px;'
             f'letter-spacing:.24em;text-transform:uppercase;color:#C9CCD1;opacity:0">{esc(s.get("title", ""))}</div>')
    total = ""
    if s.get("total"):
        tt = s["total"]
        total = (f'<div id="{gid}T" style="position:absolute;left:0;right:0;top:770px;text-align:center;opacity:0">'
                 f'<div style="font-family:\'Inter Display\';font-weight:900;font-size:110px;color:{p["accent"]}">{esc(tt["t"])}</div>'
                 f'<div style="font-weight:600;font-size:28px;letter-spacing:.22em;text-transform:uppercase;color:#E8E6E1;margin-top:8px">'
                 f'{esc(tt.get("sub", ""))}</div></div>')
    c.add(gid, t0, t1, c.stage() + _svg(track + segs + dots) + labs + title + total, z=10, cls="page")
    c.rise(f"#{gid}t", t0, 0.5, 10, 0.1)
    c.tw(f'tl.fromTo("#{gid} line",{{opacity:0}},{{opacity:1,duration:0.4}},{t0:.3f});')
    prev_t = t0
    for k, pt in enumerate(pts):
        ta = _at(c, pt["a"], prev_t - 0.5) if "a" in pt else t0 + 0.4 + 0.9 * k
        if k:
            c.draw(f"#{gid}s{k - 1}", ta - 0.35, 0.45, 1)
        c.tw(f'tl.fromTo("#{gid}d{k}",{{opacity:0,scale:0.2}},{{opacity:1,scale:1,duration:0.45,ease:"back.out(2)"}},{ta:.3f});')
        c.rise(f"#{gid}l{k}", ta, 0.5, 14)
        c.rise(f"#{gid}u{k}", ta, 0.5, 10, 0.15)
        prev_t = ta
    if s.get("total"):
        c.rise(f"#{gid}T", _at(c, s["total"]["a"], prev_t - 0.5) if "a" in s["total"] else prev_t + 1.0, 0.7, 20)


def loop(c, s, t0, t1):
    """A catch-22 drawn as two nodes chasing each other round a loop.
    s.a / s.b: {t, sub, at, color}; s.title; arrows draw a→b then b→a (s.close_at), the loop then keeps turning."""
    p = c.p
    gid = c.nid("lp")
    A, B = s["a"], s["b"]
    ca, cb = p.get(A.get("color", "c1"), p["c1"]), p.get(B.get("color", "c4"), p["c4"])
    xa, xb, y = 640, 1280, 540
    node = lambda id_, x, col, n: (f'<div id="{gid}{id_}" style="position:absolute;left:{x - 190}px;top:{y - 190}px;width:380px;height:380px;'
                                   f'border-radius:50%;border:3px solid {col};background:radial-gradient(circle,{col}26,{col}0d 70%);'
                                   f'display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;opacity:0">'
                                   f'<div style="font-family:\'Inter Display\';font-weight:800;font-size:54px;color:{col}">{esc(n["t"])}</div>'
                                   f'<div style="font-weight:600;font-size:24px;letter-spacing:.14em;text-transform:uppercase;color:#C9CCD1;'
                                   f'margin-top:12px;max-width:280px">{esc(n.get("sub", ""))}</div></div>')
    arcs = (_line(f"{gid}ab", f"M{xa + 60} {y - 200} C {xa + 220} {y - 330}, {xb - 220} {y - 330}, {xb - 60} {y - 200}", ca, 6)
            + _line(f"{gid}ba", f"M{xb - 60} {y + 200} C {xb - 220} {y + 330}, {xa + 220} {y + 330}, {xa + 60} {y + 200}", cb, 6)
            + f'<path id="{gid}h1" d="M{xb - 92} {y - 222} L{xb - 58} {y - 198} L{xb - 98} {y - 186}" stroke="{ca}" stroke-width="6" opacity="0"/>'
            + f'<path id="{gid}h2" d="M{xa + 92} {y + 222} L{xa + 58} {y + 198} L{xa + 98} {y + 186}" stroke="{cb}" stroke-width="6" opacity="0"/>')
    title = (f'<div id="{gid}t" style="position:absolute;left:0;right:0;top:70px;text-align:center;font-weight:600;font-size:30px;'
             f'letter-spacing:.26em;text-transform:uppercase;color:#C9CCD1;opacity:0">{esc(s.get("title", ""))}</div>')
    c.add(gid, t0, t1, c.stage() + _svg(arcs) + node("A", xa, ca, A) + node("B", xb, cb, B) + title, z=10, cls="page")
    c.rise(f"#{gid}t", t0, 0.5, 10, 0.1)
    ta = _at(c, A.get("at", 0.3), t0)
    c.tw(f'tl.fromTo("#{gid}A",{{opacity:0,scale:0.7}},{{opacity:1,scale:1,duration:0.6,ease:"back.out(1.6)"}},{ta:.3f});')
    tb = _at(c, B.get("at", 1.2), t0)
    c.draw(f"#{gid}ab", tb - 0.5, 0.6, 1)
    c.tw(f'tl.to("#{gid}h1",{{opacity:1,duration:0.2}},{tb + 0.05:.3f});')
    c.tw(f'tl.fromTo("#{gid}B",{{opacity:0,scale:0.7}},{{opacity:1,scale:1,duration:0.6,ease:"back.out(1.6)"}},{tb:.3f});')
    tc = _at(c, s.get("close_at", 2.4), t0)
    c.draw(f"#{gid}ba", tc, 0.7, 1)
    c.tw(f'tl.to("#{gid}h2",{{opacity:1,duration:0.2}},{tc + 0.6:.3f});')
    # the trap keeps turning: nodes pulse in turn until the page ends
    k, t = 0, tc + 1.0
    while t < t1 - 0.6:
        c.tw(f'tl.fromTo("#{gid}{"A" if k % 2 == 0 else "B"}",{{scale:1}},{{scale:1.06,duration:0.45,yoyo:true,repeat:1,ease:"sine.inOut"}},{t:.3f});')
        k += 1
        t += 1.1


def waterfall(c, s, t0, t1):
    """Crew-share waterfall: the gross bar, deductions peeling off, then the remainder split into crew shares.
    s.gross {text, at}; s.steps [{t, frac, at, color}] (fractions of gross removed); s.shares {at, split [weights], labels}; s.note."""
    p = c.p
    gid = c.nid("wf")
    X0, Y0, H = 260, 790, 520           # baseline and full-bar height
    bw, gap = 230, 70
    cols = [s["gross"]] + s["steps"] + [{"t": s["shares"].get("t", "Crew shares")}]
    xs = [X0 + k * (bw + gap) for k in range(len(cols))]
    rects, labs = [], []
    top = Y0 - H
    rects.append(f'<rect id="{gid}g" x="{xs[0]}" y="{top}" width="{bw}" height="{H}" rx="12" fill="{p["accent"]}" fill-opacity=".9" '
                 f'style="transform-origin:{xs[0] + bw / 2}px {Y0}px"/>')
    labs.append(f'<div id="{gid}lg" style="position:absolute;left:{xs[0] - 40}px;width:{bw + 80}px;top:{top - 86}px;text-align:center;opacity:0;'
                f'font-family:\'Inter Display\';font-weight:900;font-size:56px;color:{p["accent"]}">{esc(s["gross"]["text"])}</div>'
                f'<div id="{gid}ng" style="position:absolute;left:{xs[0] - 50}px;width:{bw + 100}px;top:{Y0 + 22}px;text-align:center;opacity:0;'
                f'font-weight:600;font-size:26px;color:#C9CCD1">{esc(s["gross"].get("t", "Catch sold"))}</div>')
    level = top
    for k, st in enumerate(s["steps"], start=1):
        h = H * st["frac"]
        col = p.get(st.get("color", "c4"), p["c4"])
        rects.append(f'<rect id="{gid}s{k}" x="{xs[k]}" y="{level}" width="{bw}" height="{h}" rx="10" fill="{col}" fill-opacity=".85"/>')
        rects.append(f'<line id="{gid}c{k}" x1="{xs[k - 1] + bw}" y1="{level}" x2="{xs[k]}" y2="{level}" stroke="rgba(244,242,238,.35)" '
                     f'stroke-width="2" stroke-dasharray="6 6" opacity="0"/>')
        labs.append(f'<div id="{gid}n{k}" style="position:absolute;left:{xs[k] - 50}px;width:{bw + 100}px;top:{Y0 + 22}px;text-align:center;opacity:0;'
                    f'font-weight:600;font-size:26px;line-height:1.25;color:#C9CCD1">{esc(st["t"])}</div>')
        level += h
    last = len(cols) - 1
    rem = Y0 - level
    split = s["shares"].get("split", [1.5, 1.2, 1, 1, 0.7])
    tot = sum(split)
    yy = level
    for j, wgt in enumerate(split):
        hh = rem * wgt / tot
        rects.append(f'<rect class="{gid}sh" x="{xs[last]}" y="{yy:.1f}" width="{bw}" height="{hh - 4:.1f}" rx="8" '
                     f'fill="{p["c3"] if j < len(split) - 1 else p["c1"]}" fill-opacity="{0.9 - 0.1 * j:.2f}" opacity="0"/>')
        yy += hh
    rects.append(f'<line id="{gid}c{last}" x1="{xs[last - 1] + bw}" y1="{level}" x2="{xs[last]}" y2="{level}" stroke="rgba(244,242,238,.35)" '
                 f'stroke-width="2" stroke-dasharray="6 6" opacity="0"/>')
    labs.append(f'<div id="{gid}n{last}" style="position:absolute;left:{xs[last] - 50}px;width:{bw + 100}px;top:{Y0 + 22}px;text-align:center;opacity:0;'
                f'font-weight:600;font-size:26px;line-height:1.25;color:#C9CCD1">{esc(cols[last]["t"])}</div>')
    if s["shares"].get("labels"):
        hi, lo = s["shares"]["labels"]
        labs.append(f'<div id="{gid}hl" style="position:absolute;left:{xs[last] + bw + 24}px;top:{level - 6}px;opacity:0;font-weight:700;font-size:24px;color:{p["c3"]}">{esc(hi)}</div>'
                    f'<div id="{gid}ll" style="position:absolute;left:{xs[last] + bw + 24}px;top:{Y0 - 40}px;opacity:0;font-weight:700;font-size:24px;color:{p["c1"]}">{esc(lo)}</div>')
    base = f'<line x1="{X0 - 40}" y1="{Y0}" x2="{xs[last] + bw + 40}" y2="{Y0}" stroke="rgba(244,242,238,.35)" stroke-width="2"/>'
    note = (f'<div id="{gid}nt" style="position:absolute;left:0;right:0;top:960px;text-align:center;font-weight:500;font-size:24px;'
            f'letter-spacing:.1em;color:#8A9096;opacity:0">{esc(s.get("note", ""))}</div>')
    title = (f'<div id="{gid}t" style="position:absolute;left:0;right:0;top:70px;text-align:center;font-weight:600;font-size:30px;'
             f'letter-spacing:.26em;text-transform:uppercase;color:#C9CCD1;opacity:0">{esc(s.get("title", ""))}</div>')
    c.add(gid, t0, t1, c.stage() + _svg(base + "".join(rects)) + "".join(labs) + note + title, z=10, cls="page")
    c.rise(f"#{gid}t", t0, 0.5, 10, 0.1)
    tg = _at(c, s["gross"].get("at", 0.3), t0)
    c.tw(f'tl.fromTo("#{gid}g",{{scaleY:0}},{{scaleY:1,duration:0.8,ease:"power3.out"}},{tg:.3f});')
    c.rise(f"#{gid}lg", tg, 0.5, 14, 0.4)
    c.rise(f"#{gid}ng", tg, 0.4, 8)
    for k, st in enumerate(s["steps"], start=1):
        ts = _at(c, st["at"], t0)
        c.tw(f'tl.to("#{gid}c{k}",{{opacity:1,duration:0.3}},{ts:.3f});')
        c.tw(f'tl.fromTo("#{gid}s{k}",{{opacity:0,x:-{bw + gap}}},{{opacity:1,x:0,duration:0.7,ease:"power2.inOut"}},{ts:.3f});')
        c.rise(f"#{gid}n{k}", ts, 0.4, 8, 0.2)
    tsh = _at(c, s["shares"]["at"], t0)
    c.tw(f'tl.to("#{gid}c{last}",{{opacity:1,duration:0.3}},{tsh:.3f});')
    c.tw(f'tl.fromTo("#{gid} .{gid}sh",{{opacity:0,x:-40}},{{opacity:1,x:0,duration:0.4,stagger:0.18}},{tsh:.3f});')
    c.rise(f"#{gid}n{last}", tsh, 0.4, 8, 0.2)
    if s["shares"].get("labels"):
        tl_ = _at(c, s["shares"].get("labels_at", 1.2), tsh)
        c.rise(f"#{gid}hl", tl_, 0.4, 8)
        c.rise(f"#{gid}ll", tl_, 0.4, 8, 0.3)
    if s.get("note"):
        c.rise(f"#{gid}nt", _at(c, s.get("note_at", 2.0), t0), 0.5, 8)


_GEAR = {
    # 400x300 icon boxes, drawn on by stroke
    "trawl": [("M40 80 L130 80 L150 60 L160 80 L190 80 L180 100 L50 100 Z", 4),            # boat
              ("M180 95 L260 150 M180 95 L250 200", 3),                                       # warps
              ("M250 150 L370 120 L370 230 L250 200 Z M370 120 L395 175 L370 230", 3),       # net
              ("M265 160 L360 135 M265 185 L360 200 M300 145 L300 205 M335 137 L335 215", 2)],  # mesh
    "longline": [("M30 70 L120 70 L140 50 L150 70 L170 70 L160 90 L40 90 Z", 4),
                 ("M160 85 Q240 110 390 110", 3),
                 ("M200 98 L200 150 M200 150 q0 14 -10 14 M250 104 L250 160 M250 160 q0 14 -10 14 "
                  "M300 108 L300 165 M300 165 q0 14 -10 14 M350 110 L350 170 M350 170 q0 14 -10 14", 3)],
    "pot": [("M20 70 Q200 40 380 70", 2),                                                    # sea surface
            ("M200 70 L200 150", 2),                                                           # buoy line
            ("M120 160 L280 160 L280 260 L120 260 Z M120 160 L160 135 L320 135 L280 160 M320 135 L320 235 L280 260", 3),
            ("M140 180 L260 180 M140 210 L260 210 M140 240 L260 240 M160 160 L160 260 M200 160 L200 260 M240 160 L240 260", 1.5),
            ("M10 275 L390 275", 2)],
}


def gear(c, s, t0, t1):
    """Three ways to fish, drawn as each is named. s.items: [{kind: trawl|longline|pot, t, sub, a, color}]."""
    p = c.p
    gid = c.nid("gr")
    items = s["items"]
    cards = []
    for k, it in enumerate(items):
        col = p.get(it.get("color", "c1"), p["c1"])
        x = 130 + k * 570
        paths = "".join(_line(f"{gid}p{k}_{j}", d, col, w) for j, (d, w) in enumerate(_GEAR[it["kind"]]))
        cards.append(
            f'<div id="{gid}c{k}" style="position:absolute;left:{x}px;top:250px;width:520px;height:600px;border-radius:24px;opacity:0;'
            f'background:linear-gradient(180deg,rgba(255,255,255,.045),rgba(255,255,255,.012));border:1px solid rgba(255,255,255,.09)">'
            f'<svg viewBox="0 0 400 300" width="440" height="330" style="position:absolute;left:40px;top:40px" fill="none" '
            f'stroke-linecap="round" stroke-linejoin="round">{paths}</svg>'
            f'<div style="position:absolute;left:44px;right:30px;top:410px;font-family:\'Inter Display\';font-weight:800;font-size:54px;color:{col}">'
            f'{esc(it["t"])}</div>'
            f'<div style="position:absolute;left:44px;right:30px;top:485px;font-weight:600;font-size:27px;line-height:1.3;color:#C9CCD1">'
            f'{esc(it.get("sub", ""))}</div></div>')
    title = (f'<div id="{gid}t" style="position:absolute;left:0;right:0;top:110px;text-align:center;font-weight:600;font-size:30px;'
             f'letter-spacing:.26em;text-transform:uppercase;color:#C9CCD1;opacity:0">{esc(s.get("title", ""))}</div>')
    c.add(gid, t0, t1, c.stage() + "".join(cards) + title, z=10, cls="page")
    c.rise(f"#{gid}t", t0, 0.5, 10, 0.1)
    prev = None
    for k, it in enumerate(items):
        ta = _at(c, it.get("a", 0.4 + 1.0 * k), t0)
        c.rise(f"#{gid}c{k}", ta, 0.5, 24)
        for j in range(len(_GEAR[it["kind"]])):
            c.draw(f"#{gid}p{k}_{j}", ta + 0.2 + 0.25 * j, 0.7, 1)
        if prev is not None:
            c.tw(f'tl.to("#{gid}c{prev}",{{opacity:0.45,duration:0.4}},{ta:.3f});')
        prev = k


def org(c, s, t0, t1):
    """Who-does-what chart: a parent agency with child boxes drawn in as each is named, plus an optional separate box.
    s.root {t, sub, at, color}; s.kids [{t, sub, at, color}] (2–3); s.aside {t, sub, at, color} (a separate agency, drawn
    apart with a dashed outline); s.title. Lines draw from the root to each child as it appears."""
    p = c.p
    gid = c.nid("og")
    R, kids, aside = s["root"], s["kids"], s.get("aside")
    col = lambda n, d: p.get(n.get("color", d), p[d])
    W = 1920 if not aside else 1460                     # width the tree uses; the aside sits in the right-hand column
    rx, ry, rw, rh = W // 2, 300, 760, 170
    n = len(kids)
    kw, kh, ky = 460, 230, 690
    step = W * (0.46 if n == 2 else 0.31)
    xs = [int(W / 2 + (k - (n - 1) / 2) * step) for k in range(n)]

    def box(id_, cx, cy, w, h, node, color, dashed=False):
        bd = f"3px {'dashed' if dashed else 'solid'} {color}"
        return (f'<div id="{gid}{id_}" style="position:absolute;left:{cx - w // 2}px;top:{cy - h // 2}px;width:{w}px;height:{h}px;'
                f'border-radius:22px;border:{bd};background:linear-gradient(180deg,{color}22,{color}08);opacity:0;'
                f'display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;padding:0 26px;box-sizing:border-box">'
                f'<div style="font-family:\'Inter Display\';font-weight:800;font-size:46px;line-height:1.1;color:{color}">{esc(node["t"])}</div>'
                f'<div style="font-weight:600;font-size:24px;letter-spacing:.12em;text-transform:uppercase;color:#C9CCD1;margin-top:12px;line-height:1.35">'
                f'{esc(node.get("sub", ""))}</div></div>')

    lines = "".join(_line(f"{gid}l{k}", f"M{rx} {ry + rh // 2} C {rx} {ry + rh // 2 + 120}, {x} {ky - kh // 2 - 120}, {x} {ky - kh // 2}",
                          col(kd, "c1"), 4) for k, (x, kd) in enumerate(zip(xs, kids)))
    html_ = c.stage() + _svg(lines) + box("r", rx, ry, rw, rh, R, col(R, "accent"))
    html_ += "".join(box(f"k{k}", x, ky, kw, kh, kd, col(kd, "c1")) for k, (x, kd) in enumerate(zip(xs, kids)))
    if aside:
        html_ += (f'<div id="{gid}sep" style="position:absolute;left:{W}px;top:200px;width:2px;height:680px;opacity:0;'
                  f'background:linear-gradient(180deg,transparent,#ffffff30,transparent)"></div>')
        html_ += box("a", W + (1920 - W) // 2, 540, 380, 300, aside, col(aside, "c4"), dashed=True)
    html_ += (f'<div id="{gid}t" style="position:absolute;left:0;right:0;top:70px;text-align:center;font-weight:600;font-size:30px;'
              f'letter-spacing:.26em;text-transform:uppercase;color:#C9CCD1;opacity:0">{esc(s.get("title", ""))}</div>')
    c.add(gid, t0, t1, html_, z=10, cls="page")
    c.rise(f"#{gid}t", t0, 0.5, 10, 0.1)
    c.tw(f'tl.fromTo("#{gid}r",{{opacity:0,y:-20}},{{opacity:1,y:0,duration:0.6,ease:"power3.out"}},{_at(c, R.get("at", 0.3), t0):.3f});')
    for k, kd in enumerate(kids):
        ta = _at(c, kd.get("at", 1.0 + 0.8 * k), t0)
        c.draw(f"#{gid}l{k}", ta - 0.4, 0.6, 1)
        c.tw(f'tl.fromTo("#{gid}k{k}",{{opacity:0,y:24}},{{opacity:1,y:0,duration:0.55,ease:"power3.out"}},{ta:.3f});')
    if aside:
        ta = _at(c, aside.get("at", 3.0), t0)
        c.tw(f'tl.to("#{gid}sep",{{opacity:1,duration:0.5}},{ta - 0.2:.3f});')
        c.tw(f'tl.fromTo("#{gid}a",{{opacity:0,x:30}},{{opacity:1,x:0,duration:0.6,ease:"power3.out"}},{ta:.3f});')
    for hl in s.get("highlight", []):           # {kid: index, at}: the others step back
        th = _at(c, hl["at"], t0)
        for k in range(n):
            if k != hl["kid"]:
                c.tw(f'tl.to("#{gid}k{k}",{{opacity:0.35,duration:0.4}},{th:.3f});')
        c.tw(f'tl.to("#{gid}k{hl["kid"]}",{{scale:1.06,duration:0.5,ease:"power2.out"}},{th:.3f});')


def doors(c, s, t0, t1):
    """Three ways to the top, drawn as three arched doors. s.doors: [{t, sub, at, color}] (left to right);
    s.open: {door: k, at}: that door swings open (light spills out) and the others step back;
    s.opened: indices already open when the page appears (re-entering the doors later); s.title;
    s.stat: {door: k, t: "≈60%", sub: "...", at}: a figure rising above an open door."""
    p = c.p
    gid = c.nid("dr")
    D = s["doors"]
    n = len(D)
    dw, dh, top = 300, 480, 300
    xs = [960 + (k - (n - 1) / 2) * 500 for k in range(n)]
    col = lambda d: p.get(d.get("color", "c1"), d.get("color", p["c1"]))
    floor = _line(f"{gid}f", f"M{xs[0] - 330:.0f} {top + dh} L{xs[-1] + 330:.0f} {top + dh}", "rgba(244,242,238,.35)", 2)
    frames, labs = [], []
    for k, d in enumerate(D):
        x, cl = xs[k], col(d)
        L, R, T, B = x - dw / 2, x + dw / 2, top, top + dh
        frames.append(_line(f"{gid}d{k}", f"M{L:.0f} {B} L{L:.0f} {T + dw / 2:.0f} A{dw / 2:.0f} {dw / 2:.0f} 0 0 1 {R:.0f} "
                                          f"{T + dw / 2:.0f} L{R:.0f} {B}", cl, 5))
        # the light behind the door, and the leaf that swings open from its left hinge
        labs.append(f'<div id="{gid}g{k}" style="position:absolute;left:{L + 4:.0f}px;top:{T + 4}px;width:{dw - 8}px;height:{dh - 6}px;'
                    f'border-radius:{dw / 2:.0f}px {dw / 2:.0f}px 0 0;opacity:0;'
                    f'background:radial-gradient(120% 90% at 50% 70%,{cl}EE,{cl}55 55%,{cl}10)"></div>'
                    f'<div id="{gid}s{k}" style="position:absolute;left:{x - 420:.0f}px;width:840px;top:{B - 6}px;height:300px;opacity:0;'
                    f'background:radial-gradient(40% 60% at 50% 0%,{cl}66,transparent);transform-origin:50% 0"></div>'
                    f'<div id="{gid}l{k}" style="position:absolute;left:{L + 4:.0f}px;top:{T + 4}px;width:{dw - 8}px;height:{dh - 6}px;'
                    f'border-radius:{dw / 2:.0f}px {dw / 2:.0f}px 0 0;opacity:0;transform-origin:0 50%;'
                    f'background:linear-gradient(90deg,#15171B,#1E2126);box-shadow:inset 0 0 0 2px {cl}40">'
                    f'<div style="position:absolute;right:34px;top:{dh / 2 + 10:.0f}px;width:14px;height:14px;border-radius:7px;background:{cl}"></div></div>'
                    f'<div id="{gid}n{k}" style="position:absolute;left:{x - 150:.0f}px;width:300px;top:{T + dw / 2 - 40:.0f}px;text-align:center;'
                    f'opacity:0;font-family:\'Inter Display\';font-weight:900;font-size:76px;color:{cl}">{k + 1:02d}</div>'
                    f'<div id="{gid}t{k}" style="position:absolute;left:{x - 240:.0f}px;width:480px;top:{B + 34}px;text-align:center;opacity:0">'
                    f'<div style="font-family:\'Inter Display\';font-weight:800;font-size:46px;color:{cl}">{esc(d["t"])}</div>'
                    f'<div style="font-weight:600;font-size:24px;letter-spacing:.16em;text-transform:uppercase;color:#C9CCD1;margin-top:8px">'
                    f'{esc(d.get("sub", ""))}</div></div>')
    title = (f'<div id="{gid}T" style="position:absolute;left:0;right:0;top:90px;text-align:center;font-weight:600;font-size:30px;'
             f'letter-spacing:.3em;text-transform:uppercase;color:#C9CCD1;opacity:0">{esc(s.get("title", "THREE DOORS"))}</div>')
    stat = ""
    if s.get("stat"):
        st = s["stat"]
        x, cl = xs[st["door"]], col(D[st["door"]])
        stat = (f'<div id="{gid}S" style="position:absolute;left:{x - 260:.0f}px;width:520px;top:150px;text-align:center;opacity:0">'
                f'<div style="font-family:\'Inter Display\';font-weight:900;font-size:64px;color:{p["accent"]}">{esc(st["t"])}</div>'
                f'<div style="font-weight:600;font-size:22px;letter-spacing:.16em;text-transform:uppercase;color:#E8E6E1">{esc(st.get("sub", ""))}</div></div>')
    c.add(gid, t0, t1, c.stage() + _svg(floor + "".join(frames)) + "".join(labs) + title + stat, z=10, cls="page")
    c.rise(f"#{gid}T", t0, 0.5, 10, 0.1)
    c.draw(f"#{gid}f", t0, 0.7, 1)
    opened = set(s.get("opened", []))
    for k, d in enumerate(D):
        ta = t0 + 0.3 + 0.25 * k if (k in opened or "at" not in d) else _at(c, d["at"], t0)
        if ta > t0 + 1.2:                 # named later: its outline waits faintly so the page is never empty
            c.draw(f"#{gid}d{k}", t0 + 0.3 + 0.2 * k, 0.8, 1)
            c.tw(f'tl.fromTo("#{gid}d{k}",{{opacity:0.22}},{{opacity:1,duration:0.4}},{ta:.3f});')
        else:
            c.draw(f"#{gid}d{k}", ta, 0.8, 1)
        c.tw(f'tl.fromTo("#{gid}l{k}",{{opacity:0}},{{opacity:1,duration:0.5}},{ta + 0.3:.3f});')
        c.tw(f'tl.fromTo("#{gid}n{k}",{{opacity:0,scale:0.8}},{{opacity:1,scale:1,duration:0.5,ease:"back.out(2)"}},{ta + 0.45:.3f});')
        c.rise(f"#{gid}t{k}", ta + 0.3, 0.5, 12)

    def swing(k, ta):
        c.tw(f'tl.to("#{gid}l{k}",{{rotationY:-72,transformPerspective:1400,duration:1.0,ease:"power2.inOut"}},{ta:.3f});')
        c.tw(f'tl.to("#{gid}n{k}",{{opacity:0,duration:0.3}},{ta:.3f});')
        c.tw(f'tl.to("#{gid}g{k}",{{opacity:1,duration:0.9}},{ta + 0.2:.3f});')
        c.tw(f'tl.to("#{gid}s{k}",{{opacity:1,duration:0.9}},{ta + 0.3:.3f});')

    for k in opened:
        swing(k, t0 + 0.9)
    if s.get("open"):
        o = s["open"]
        ta = _at(c, o["at"], t0)
        swing(o["door"], ta)
        for k in range(n):
            if k != o["door"]:
                c.tw(f'tl.to("#{gid}d{k},#{gid}l{k},#{gid}n{k},#{gid}t{k}",{{opacity:0.3,duration:0.5}},{ta:.3f});')
    if stat:
        c.rise(f"#{gid}S", _at(c, s["stat"]["at"], t0), 0.6, 16)


def dots(c, s, t0, t1):
    """'Picture forty people … thirty-nine won't get it … only one chair.' s.n people (40) in a grid draw in;
    at s.dim_at all but one fade; the chosen one glows gold; s.left {t, sub, at} and s.right {t, sub, at} figures."""
    p = c.p
    gid = c.nid("dt")
    n, cols = s.get("n", 40), s.get("cols", 10)
    rows = (n + cols - 1) // cols
    pick = s.get("pick", 23)
    gx, gy = 118, 132
    x0 = 960 - (cols - 1) * gx / 2
    y0 = 330 if rows <= 4 else 300
    people = []
    for i in range(n):
        x, y = x0 + (i % cols) * gx, y0 + (i // cols) * gy
        people.append(f'<g id="{gid}p{i}" fill="{p["c1"]}" opacity="0" style="transform-origin:{x:.0f}px {y:.0f}px">'
                      f'<circle cx="{x:.0f}" cy="{y - 30:.0f}" r="17"/>'
                      f'<path d="M{x - 28:.0f} {y + 36:.0f} Q{x - 28:.0f} {y - 6:.0f} {x:.0f} {y - 6:.0f} Q{x + 28:.0f} {y - 6:.0f} '
                      f'{x + 28:.0f} {y + 36:.0f} Z"/></g>')
    title = (f'<div id="{gid}T" style="position:absolute;left:0;right:0;top:90px;text-align:center;font-weight:600;font-size:30px;'
             f'letter-spacing:.28em;text-transform:uppercase;color:#C9CCD1;opacity:0">{esc(s.get("title", ""))}</div>')
    yb = y0 + (rows - 1) * gy + 110

    def fig(id_, d, color, left):
        side = "left:180px;text-align:left" if left else "right:180px;text-align:right"
        return (f'<div id="{gid}{id_}" style="position:absolute;{side};top:{yb}px;opacity:0">'
                f'<div style="font-family:\'Inter Display\';font-weight:900;font-size:96px;line-height:1;color:{color}">{esc(d["t"])}</div>'
                f'<div style="font-weight:600;font-size:26px;letter-spacing:.18em;text-transform:uppercase;color:#E8E6E1;margin-top:10px">'
                f'{esc(d.get("sub", ""))}</div></div>')
    figs = (fig("L", s["left"], p["c4"], True) if s.get("left") else "") + (fig("R", s["right"], p["accent"], False) if s.get("right") else "")
    c.add(gid, t0, t1, c.stage() + _svg("".join(people)) + title + figs, z=10, cls="page")
    c.rise(f"#{gid}T", t0, 0.5, 10, 0.1)
    c.tw(f'tl.fromTo("#{gid} g",{{opacity:0,scale:0.4,transformOrigin:"50% 50%"}},{{opacity:1,scale:1,duration:0.35,ease:"back.out(2)",'
         f'stagger:{{each:0.035,from:"random"}}}},{t0 + 0.3:.3f});')
    if s.get("dim_at") is not None:
        td = _at(c, s["dim_at"], t0)
        others = ",".join(f"#{gid}p{i}" for i in range(n) if i != pick)
        c.tw(f'tl.to("{others}",{{attr:{{fill:"#4A4F57"}},opacity:0.45,duration:0.8,stagger:{{each:0.012,from:"random"}}}},{td:.3f});')
        c.tw(f'tl.to("#{gid}p{pick}",{{attr:{{fill:"{p["accent"]}"}},scale:1.35,transformOrigin:"50% 50%",duration:0.7,ease:"back.out(2)"}},{td + 0.3:.3f});')
    if s.get("left"):
        c.rise(f"#{gid}L", _at(c, s["left"].get("at", s.get("dim_at", 1.0)), t0), 0.6, 16)
    if s.get("right"):
        c.rise(f"#{gid}R", _at(c, s["right"]["at"], t0), 0.6, 16)


def versus(c, s, t0, t1):
    """Two candidates face to face. s.a / s.b: {t, role, lines: [...], at, color, reveal: {name, sub, img, pos, at}};
    s.q: {t, at}: the question between them; each reveal drops a real photo + name into its card."""
    p = c.p
    gid = c.nid("vs")
    cw, ch_, top = 620, 640, 200
    xs = (560, 1360)
    parts = []
    for k, (key, x) in enumerate(zip(("a", "b"), xs)):
        d = s[key]
        cl = p.get(d.get("color", "c1"), d.get("color", p["c1"]))
        lines = "".join(f'<div style="margin-top:12px">{esc(l)}</div>' for l in d.get("lines", []))
        rv = d.get("reveal")
        photo = ""
        if rv:
            img = c.asset(c.proj / "media" / rv["img"]) if rv.get("img") else ""
            ph = (f'<div style="width:220px;height:220px;border-radius:110px;margin:0 auto;overflow:hidden;border:4px solid {cl};'
                  f'box-shadow:0 0 50px {cl}55"><img src="{img}" style="width:100%;height:100%;object-fit:cover;'
                  f'object-position:{rv.get("pos", "50% 30%")}"/></div>') if img else ""
            cr = c.archive_credit(rv["img"]) if rv.get("img") else ""
            photo = (f'<div id="{gid}r{k}" style="position:absolute;inset:0;padding-top:70px;text-align:center;opacity:0;'
                     f'background:linear-gradient(180deg,#121418,#0D0F12);border-radius:28px">{ph}'
                     f'<div style="font-family:\'Inter Display\';font-weight:900;font-size:62px;color:{cl};margin-top:34px">{esc(rv["name"])}</div>'
                     f'<div style="font-weight:600;font-size:26px;letter-spacing:.18em;text-transform:uppercase;color:#E8E6E1;margin-top:12px">'
                     f'{esc(rv.get("sub", ""))}</div>'
                     f'<div style="position:absolute;left:0;right:0;bottom:22px;font-size:17px;color:#9AA0A6;opacity:.85">'
                     f'{esc(cr)}</div></div>')
        parts.append(
            f'<div id="{gid}c{k}" style="position:absolute;left:{x - cw // 2}px;top:{top}px;width:{cw}px;height:{ch_}px;border-radius:28px;'
            f'border:3px solid {cl};background:linear-gradient(180deg,{cl}1F,{cl}06);opacity:0;box-sizing:border-box;overflow:hidden">'
            f'<div style="position:absolute;inset:0;padding:70px 56px;text-align:center">'
            f'<div style="font-weight:700;font-size:26px;letter-spacing:.3em;text-transform:uppercase;color:{cl}">{esc(d["t"])}</div>'
            f'<div style="font-family:\'Inter Display\';font-weight:900;font-size:78px;line-height:1.05;color:#F4F2EE;margin-top:40px">{esc(d["role"])}</div>'
            f'<div style="width:90px;height:4px;border-radius:2px;background:{cl};margin:40px auto 10px"></div>'
            f'<div style="font-weight:600;font-size:30px;line-height:1.35;color:#C9CCD1">{lines}</div></div>{photo}</div>')
    vs = (f'<div id="{gid}v" style="position:absolute;left:860px;width:200px;top:{top + ch_ // 2 - 60}px;text-align:center;opacity:0;'
          f'font-family:\'Inter Display\';font-weight:900;font-size:96px;color:{p["accent"]}">VS</div>')
    q = ""
    if s.get("q"):
        q = (f'<div id="{gid}q" style="position:absolute;left:0;right:0;top:96px;text-align:center;opacity:0;font-family:\'Inter Display\';'
             f'font-weight:800;font-size:56px;color:#F4F2EE">{esc(s["q"]["t"])}</div>')
    title = (f'<div id="{gid}T" style="position:absolute;left:0;right:0;top:100px;text-align:center;font-weight:600;font-size:30px;'
             f'letter-spacing:.28em;text-transform:uppercase;color:#C9CCD1;opacity:0">{esc(s.get("title", ""))}</div>')
    c.add(gid, t0, t1, c.stage() + "".join(parts) + vs + title + q, z=10, cls="page")
    c.rise(f"#{gid}T", t0, 0.5, 10, 0.1)
    for k, key in enumerate(("a", "b")):
        d = s[key]
        ta = _at(c, d.get("at", 0.3 + 0.8 * k), t0)
        c.tw(f'tl.fromTo("#{gid}c{k}",{{opacity:0,x:{-40 if k == 0 else 40}}},{{opacity:1,x:0,duration:0.7,ease:"power3.out"}},{ta:.3f});')
        if k == 1:
            c.tw(f'tl.fromTo("#{gid}v",{{opacity:0,scale:0.6}},{{opacity:1,scale:1,duration:0.5,ease:"back.out(2)"}},{ta + 0.3:.3f});')
    if q:
        tq = _at(c, s["q"]["at"], t0)
        c.tw(f'tl.to("#{gid}T",{{opacity:0,duration:0.3}},{tq - 0.3:.3f});')
        c.rise(f"#{gid}q", tq, 0.5, 14)
    for k, key in enumerate(("a", "b")):
        rv = s[key].get("reveal")
        if rv:
            tr = _at(c, rv["at"], t0)
            c.tw(f'tl.fromTo("#{gid}r{k}",{{opacity:0,y:30}},{{opacity:1,y:0,duration:0.7,ease:"power3.out"}},{tr:.3f});')
            if q:
                c.tw(f'tl.to("#{gid}q",{{opacity:0,duration:0.4}},{tr:.3f});')


def funnel(c, s, t0, t1):
    """A selection countdown: each stage is a bar that shrinks (log scale) as the numbers fall.
    s.stages: [{n: "12,000+", v: 12000, sub: "applied", a: "phrase", color: c1}], s.title; the last stage glows gold."""
    import math
    p = c.p
    gid = c.nid("fn")
    st = s["stages"]
    k = len(st)
    vmax, vmin = max(x["v"] for x in st), min(x["v"] for x in st)
    top = 230 if k > 4 else 280
    step = min(150, (880 - top) / max(1, k - 1))
    bx, bw_max, bh = 660, 1120, 92
    rows = []
    for i, x in enumerate(st):
        f = 0.06 + 0.94 * (math.log(x["v"]) - math.log(vmin)) / max(1e-9, math.log(vmax) - math.log(vmin))
        w = bw_max * f
        y = top + i * step
        last = i == k - 1
        col = p["accent"] if last else p.get(x.get("color", "c1"), p["c1"])
        rows.append(
            f'<div id="{gid}r{i}" style="position:absolute;left:0;top:{y - bh / 2:.0f}px;width:1920px;height:{bh}px;opacity:0">'
            f'<div style="position:absolute;right:{1920 - 600}px;top:0;height:{bh}px;display:flex;flex-direction:column;'
            f'justify-content:center;text-align:right">'
            f'<div style="font-family:\'Inter Display\';font-weight:900;font-size:{64 if last else 56}px;line-height:1;color:{col}">'
            f'{esc(x["n"])}</div>'
            f'<div style="font-weight:600;font-size:22px;letter-spacing:.16em;text-transform:uppercase;color:#C9CCD1;margin-top:8px">'
            f'{esc(x.get("sub", ""))}</div></div>'
            f'<div class="fnbar" style="position:absolute;left:{bx}px;top:{bh * 0.18:.0f}px;width:{w:.0f}px;height:{bh * 0.64:.0f}px;'
            f'border-radius:10px;background:{col};opacity:{1 if last else 0.85};transform-origin:0 50%;'
            f'box-shadow:0 0 {40 if last else 0}px {col}"></div></div>')
    title = (f'<div id="{gid}T" style="position:absolute;left:0;right:0;top:100px;text-align:center;font-weight:600;font-size:30px;'
             f'letter-spacing:.28em;text-transform:uppercase;color:#C9CCD1;opacity:0">{esc(s.get("title", ""))}</div>')
    c.add(gid, t0, t1, c.stage() + title + "".join(rows), z=10, cls="page")
    c.rise(f"#{gid}T", t0, 0.5, 10, 0.1)
    for i, x in enumerate(st):
        ta = _at(c, x["a"], t0) if "a" in x else t0 + 0.4 + 0.8 * i
        c.tw(f'tl.to("#{gid}r{i}",{{opacity:1,duration:0.3}},{ta:.3f});')
        c.tw(f'tl.fromTo("#{gid}r{i} .fnbar",{{scaleX:0}},{{scaleX:1,duration:0.8,ease:"power3.out"}},{ta:.3f});')
        if i == k - 1 and i:   # the earlier stages step back when the final one lands
            c.tw(f'tl.to("{",".join(f"#{gid}r{j}" for j in range(k - 1))}",{{opacity:0.45,duration:0.6}},{ta + 0.2:.3f});')


def tries(c, s, t0, t1):
    """Application attempts: n numbered tiles; failures get a coral cross as they are spoken, the last one turns gold.
    s.n (12), s.fail: [{a: phrase, upto: k}] (cross tiles up to k, staggered), s.win_at, s.title, s.note {t, sub, at}."""
    p = c.p
    gid = c.nid("tr")
    n = s.get("n", 12)
    cols = 6 if n > 8 else n
    tw, th, gx, gy = 190, 190, 232, 250
    rows = (n + cols - 1) // cols
    x0 = 960 - ((cols - 1) * gx) / 2 - tw / 2
    y0 = 260 if rows > 1 else 380
    tiles = []
    for i in range(n):
        x, y = x0 + (i % cols) * gx, y0 + (i // cols) * gy
        tiles.append(
            f'<div id="{gid}t{i}" style="position:absolute;left:{x:.0f}px;top:{y:.0f}px;width:{tw}px;height:{th}px;border-radius:18px;'
            f'border:3px solid rgba(244,242,238,.35);background:rgba(244,242,238,.04);opacity:0">'
            f'<div style="position:absolute;left:18px;top:12px;font-weight:700;font-size:26px;color:#C9CCD1">{i + 1:02d}</div>'
            f'<svg class="x" viewBox="0 0 100 100" style="position:absolute;left:45px;top:45px;width:100px;height:100px;opacity:0">'
            f'<path d="M18 18 L82 82 M82 18 L18 82" stroke="{p["c4"]}" stroke-width="12" stroke-linecap="round"/></svg>'
            f'<svg class="ok" viewBox="0 0 100 100" style="position:absolute;left:45px;top:45px;width:100px;height:100px;opacity:0">'
            f'<path d="M16 54 L40 78 L86 24" stroke="#0B0D10" stroke-width="13" stroke-linecap="round" stroke-linejoin="round" fill="none"/></svg>'
            f'</div>')
    title = (f'<div id="{gid}T" style="position:absolute;left:0;right:0;top:110px;text-align:center;font-weight:600;font-size:30px;'
             f'letter-spacing:.28em;text-transform:uppercase;color:#C9CCD1;opacity:0">{esc(s.get("title", ""))}</div>')
    note = ""
    if s.get("note"):
        nd = s["note"]
        note = (f'<div id="{gid}N" style="position:absolute;left:0;right:0;top:{y0 + rows * gy + 10}px;text-align:center;opacity:0">'
                f'<span style="font-family:\'Inter Display\';font-weight:900;font-size:64px;color:{p["accent"]}">{esc(nd["t"])}</span>'
                f'<span style="font-weight:600;font-size:26px;letter-spacing:.16em;text-transform:uppercase;color:#E8E6E1;margin-left:24px">'
                f'{esc(nd.get("sub", ""))}</span></div>')
    c.add(gid, t0, t1, c.stage() + title + "".join(tiles) + note, z=10, cls="page")
    c.rise(f"#{gid}T", t0, 0.5, 10, 0.1)
    c.tw(f'tl.fromTo("#{gid} [id^={gid}t]",{{opacity:0,y:14}},{{opacity:1,y:0,duration:0.4,ease:"power3.out",stagger:0.04}},{t0 + 0.2:.3f});')
    done = 0
    for f in s.get("fail", []):
        ta = _at(c, f["a"], t0)
        upto = min(f["upto"], n - 1)
        ids = [f"#{gid}t{i}" for i in range(done, upto)]
        if ids:
            each = 0.12 if len(ids) > 2 else 0.0
            c.tw(f'tl.to("{",".join(i + " .x" for i in ids)}",{{opacity:1,duration:0.25,stagger:{each}}},{ta:.3f});')
            c.tw(f'tl.to("{",".join(ids)}",{{borderColor:"{p["c4"]}",backgroundColor:"rgba(255,107,107,.08)",duration:0.25,stagger:{each}}},{ta:.3f});')
            c.tw(f'tl.to("{",".join(ids)}",{{opacity:0.55,duration:0.5}},{ta + 0.4 + each * len(ids):.3f});')
        done = upto
    if s.get("win_at"):
        tw_ = _at(c, s["win_at"], t0)
        c.tw(f'tl.to("#{gid}t{n - 1}",{{backgroundColor:"{p["accent"]}",borderColor:"{p["accent"]}",scale:1.12,'
             f'boxShadow:"0 0 60px {p["accent"]}",duration:0.6,ease:"back.out(2)"}},{tw_:.3f});')
        c.tw(f'tl.to("#{gid}t{n - 1} .ok",{{opacity:1,duration:0.3}},{tw_ + 0.2:.3f});')
        c.tw(f'tl.to("#{gid}t{n - 1} div",{{color:"#0B0D10",duration:0.3}},{tw_:.3f});')
    if s.get("note"):
        c.rise(f"#{gid}N", _at(c, s["note"]["at"], t0), 0.6, 14)


# ---------------------------------------------------------------- ep6: air traffic control
def _mk(text, color):
    import re
    return re.sub(r"\*(.+?)\*", lambda m: f'<span style="color:{color}">{m.group(1)}</span>', esc(text))



def _blip_rects(b, R):
    """Radius-unit boxes (x0, y0, x1, y1) a scope blip covers with its symbol and data tag, at its start and end positions."""
    sm = b.get("small")
    fs = 22 if sm else 30
    w = max(len(str(b.get("cs", ""))), 3) * fs * .62 / R
    top, bot, off = (2.3 * fs + 26) / R, 22 / R, 40 / R
    left = b.get("side", "right") == "left"
    pts = [(b["x"], b["y"])]
    if b.get("drift"):
        pts.append((b["x"] + b["drift"][0], b["y"] + b["drift"][1]))
    if b.get("to"):
        pts.append((b["to"]["x"], b["to"]["y"]))
    out = []
    for x, y in pts:
        out.append((x - 20 / R, y - 20 / R, x + 20 / R, y + 20 / R))
        out.append((x - off - w, y - top, x - off, y - bot) if left else (x + off, y - top, x + off + w, y - bot))
    if b.get("chip"):
        cw = (len(b["chip"]["t"]) * 17 + 32) / R
        ct, cb = (150 if not sm else 110) / R, (103 if not sm else 63) / R
        for x, y in pts:
            out.append((x - off - cw, y - ct, x - off, y - cb) if left else (x + off, y - ct, x + off + cw, y - cb))
    if len(pts) > 1:  # the path between, as one loose box
        xs, ys = [q[0] for q in pts], [q[1] for q in pts]
        out.append((min(xs) - 20 / R, min(ys) - 20 / R, max(xs) + 20 / R, max(ys) + 20 / R))
    return out


def _hit(a, b, pad=.03):
    return a[0] < b[2] + pad and b[0] < a[2] + pad and a[1] < b[3] + pad and b[1] < a[3] + pad

def scope(c, s, t0, t1):
    """A radar scope seen the way a controller sees it: a sweep, range rings, blips with data tags.
    s.blips: [{x, y (-1..1 of the radius), cs, alt, color, at, side: left|right, drift: [dx, dy] (over the page),
               to: {x, y, at, d}, alt_to: [{t, at, color}], chip: {t, at, color}, ring: {r, t, at, color},
               hl: [phrase, ...], out: phrase, small: bool}]
    s.storms: [{x, y, rx, ry, at}]; s.paths: [{from: [x, y], to: [x, y], at, color, label}] (prediction lines);
    s.swarm: {n, at, seed, stagger, change: [phrase|secs, ...]} (extra traffic with changing altitudes);
    s.notes: [{t, sub, at, side, y, color}] callouts beside the scope; s.ask: {t, at}; s.title; s.dim: {at, keep: [k]}.
    s.clock / s.clock_to (phrase or seconds): run this page on a longer clock, so one scope can be cut up between
    footage and pick up where it was: every anchor and motion is timed from `clock` to `clock_to`, not from this page."""
    import math
    import random
    p = c.p
    gid = c.nid("sc")
    cx, cy, R = 960, 540, s.get("r", 400)
    X = lambda v: cx + float(v) * R
    Y = lambda v: cy + float(v) * R
    col = lambda k, d="c3": p.get(k or d, k or p[d])
    T0 = _at(c, s["clock"], 0.0) if s.get("clock") is not None else t0   # the scope's own clock (see s.clock)
    T1 = _at(c, s["clock_to"], T0) if s.get("clock_to") is not None else t1
    dur = max(0.5, T1 - T0)
    # --- scope body
    ang = math.radians(38)
    wedge = (f'M{cx} {cy} L{cx} {cy - R} A{R} {R} 0 0 1 {cx + R * math.sin(ang):.1f} {cy - R * math.cos(ang):.1f} Z')
    rings = "".join(f'<circle cx="{cx}" cy="{cy}" r="{R * f:.0f}" stroke="{p["c3"]}" stroke-opacity="{o}" stroke-width="2"'
                    f'{" stroke-dasharray=\"6 10\"" if f < 1 else ""} fill="none"/>' for f, o in ((1 / 3, .16), (2 / 3, .16), (1, .45)))
    ticks = "".join(f'<path d="M{cx + (R - 14) * math.sin(math.radians(a)):.1f} {cy - (R - 14) * math.cos(math.radians(a)):.1f} '
                    f'L{cx + R * math.sin(math.radians(a)):.1f} {cy - R * math.cos(math.radians(a)):.1f}" stroke="{p["c3"]}" '
                    f'stroke-opacity=".5" stroke-width="2"/>' for a in range(0, 360, 10))
    body = (f'<svg id="{gid}S" viewBox="0 0 1920 1080" width="1920" height="1080" style="position:absolute;inset:0;opacity:0">'
            f'<defs><radialGradient id="{gid}g" cx="50%" cy="50%" r="50%"><stop offset="0" stop-color="{p["c3"]}" stop-opacity=".10"/>'
            f'<stop offset="1" stop-color="{p["c3"]}" stop-opacity=".02"/></radialGradient>'
            f'<linearGradient id="{gid}w" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{p["c3"]}" stop-opacity=".0"/>'
            f'<stop offset="1" stop-color="{p["c3"]}" stop-opacity=".22"/></linearGradient></defs>'
            f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="url(#{gid}g)"/>{rings}{ticks}'
            f'<path d="M{cx - R} {cy} L{cx + R} {cy} M{cx} {cy - R} L{cx} {cy + R}" stroke="{p["c3"]}" stroke-opacity=".10" stroke-width="2"/>'
            f'<g id="{gid}sw" style="transform-origin:{cx}px {cy}px"><path d="{wedge}" fill="url(#{gid}w)" transform="rotate(-38 {cx} {cy})"/>'
            f'<path d="M{cx} {cy} L{cx} {cy - R}" stroke="{p["c3"]}" stroke-opacity=".7" stroke-width="3"/></g></svg>')
    storms = ""
    for k, st in enumerate(s.get("storms", [])):
        rx, ry = st.get("rx", .22) * R, st.get("ry", .14) * R
        storms += (f'<div id="{gid}st{k}" style="position:absolute;left:{X(st["x"]) - rx:.0f}px;top:{Y(st["y"]) - ry:.0f}px;'
                   f'width:{2 * rx:.0f}px;height:{2 * ry:.0f}px;border-radius:50%;opacity:0;filter:blur(10px);transform:rotate({st.get("rot", -18)}deg);'
                   f'background:radial-gradient(closest-side,{p["c4"]}cc,{p["c5"]}66 55%,transparent)"></div>')
    paths = ""
    for k, pa in enumerate(s.get("paths", [])):
        (x0, y0), (x1, y1) = pa["from"], pa["to"]
        cc = col(pa.get("color"), "c4")
        paths += (f'<svg id="{gid}p{k}" viewBox="0 0 1920 1080" width="1920" height="1080" style="position:absolute;inset:0;opacity:0">'
                  f'<path d="M{X(x0):.0f} {Y(y0):.0f} L{X(x1):.0f} {Y(y1):.0f}" stroke="{cc}" stroke-width="4" stroke-dasharray="14 12"/>'
                  + (f'<circle cx="{X(x1):.0f}" cy="{Y(y1):.0f}" r="26" stroke="{cc}" stroke-width="4" fill="none"/>' if pa.get("mark", True) else "")
                  + '</svg>')
        if pa.get("label"):
            paths += (f'<div id="{gid}pl{k}" style="position:absolute;left:{X(x1) + 38:.0f}px;top:{Y(y1) - 24:.0f}px;opacity:0;'
                      f'font-family:\'Inter Display\';font-weight:900;font-size:40px;color:{cc};white-space:nowrap">{esc(pa["label"])}</div>')
    # --- blips
    blips = list(s.get("blips", []))
    sw = s.get("swarm")
    if sw:
        rnd = random.Random(sw.get("seed", 7))
        taken = [r for b in blips for r in _blip_rects(b, R)] + [
            (st["x"] - st["rx"], st["y"] - st["ry"], st["x"] + st["rx"], st["y"] + st["ry"]) for st in s.get("storms", [])]
        n = sw.get("n", 12)
        k = tries = 0
        while k < n and tries < 20000:
            tries += 1
            x, y = rnd.uniform(-.85, .85), rnd.uniform(-.85, .8)
            cand = {"x": x, "y": y, "cs": "XX000", "small": True, "side": "right"}
            for side in ("right", "left"):
                cand["side"] = side
                if not any(_hit(a, b2) for a in _blip_rects(cand, R) for b2 in taken):
                    break
            else:
                continue
            if x * x + y * y > .76:
                continue
            taken += _blip_rects(cand, R)
            alts = [f"{rnd.randint(8, 39) * 10:03d}" for _ in range(1 + len(sw.get("change", [])))]
            blips.append({"x": x, "y": y, "cs": f"{rnd.choice('ADJSU')}{rnd.choice('ALKWX')}{rnd.randint(11, 989)}",
                          "alt": alts[0], "alts": alts[1:], "color": sw.get("color", "c3"), "small": True,
                          "at": sw["at"], "lag": k * sw.get("stagger", 0.12), "side": cand["side"],
                          "drift": [rnd.uniform(-.06, .06), rnd.uniform(-.06, .06)], "_sw": True})
            k += 1
        if k < n:
            print(f"scope swarm: only {k} of {n} extra blips fit; raise r, move blips or change seed", file=sys.stderr)
    html_b = []
    for k, b in enumerate(blips):
        cc = col(b.get("color"))
        sm = b.get("small")
        fs, sz = (22, 14) if sm else (30, 22)
        left = b.get("side", "right") == "left"
        lx = -44 if left else 44
        tag_pos = (f'right:{44}px;text-align:right' if left else f'left:{44}px')
        leader = (f'<svg viewBox="-60 -60 120 120" width="120" height="120" style="position:absolute;left:-60px;top:-60px;overflow:visible">'
                  f'<path d="M{-12 if left else 12} -12 L{lx * .8:.0f} {-34 if not sm else -26}" stroke="{cc}" stroke-width="2"/></svg>')
        alts = "".join(f'<div class="a a{j + 1}" style="position:absolute;left:0;right:0;top:0;opacity:0">{esc(a)}</div>'
                       for j, a in enumerate(b.get("alts", [])))
        alt_to = "".join(f'<div class="t t{j}" style="position:absolute;{"right:0" if left else "left:0"};top:0;opacity:0;white-space:nowrap;'
                         f'color:{col(a.get("color"), "accent")}">{_mk(a["t"], p["accent"])}</div>'
                         for j, a in enumerate(b.get("alt_to", [])))
        ring = ""
        if b.get("ring"):
            rg = b["ring"]
            rr = rg["r"] * R
            rc = col(rg.get("color"), "c1")
            ring = (f'<svg class="ring" viewBox="0 0 10 10" style="position:absolute;left:{-rr:.0f}px;top:{-rr:.0f}px;width:{2 * rr:.0f}px;'
                    f'height:{2 * rr:.0f}px;overflow:visible;opacity:0"><circle cx="5" cy="5" r="5" stroke="{rc}" stroke-width=".08" '
                    f'stroke-dasharray=".35 .25" fill="{rc}" fill-opacity=".06"/></svg>'
                    f'<div class="rl" style="position:absolute;left:{rr * .72 + 12:.0f}px;top:{rr * .72:.0f}px;opacity:0;white-space:nowrap;'
                    f'font-family:\'Inter Display\';font-weight:900;font-size:36px;color:{rc}">{esc(rg.get("t", ""))}</div>')
        chip = ""
        if b.get("chip"):
            ch = b["chip"]
            chc = col(ch.get("color"), "accent")
            chip = (f'<div class="chip" style="position:absolute;{tag_pos};top:{-150 if not sm else -110}px;opacity:0;white-space:nowrap;'
                    f'padding:8px 16px;border-radius:10px;background:{chc};color:#0B0D10;font-weight:800;font-size:26px;letter-spacing:.04em">'
                    f'{esc(ch["t"])}</div>')
        html_b.append(
            f'<div id="{gid}b{k}" style="position:absolute;left:{X(b["x"]):.0f}px;top:{Y(b["y"]):.0f}px;width:0;height:0;opacity:0">'
            f'{ring}<div class="sym" style="position:absolute;left:{-sz / 2:.0f}px;top:{-sz / 2:.0f}px;width:{sz}px;height:{sz}px;'
            f'border:3px solid {cc};border-radius:3px;background:{cc}33;box-shadow:0 0 16px {cc}"></div>{leader}'
            f'<div class="tag" style="position:absolute;{tag_pos};top:{-(2.3 * fs) - 26:.0f}px;font-weight:700;font-size:{fs}px;'
            f'line-height:1.15;color:{cc};white-space:nowrap;font-variant-numeric:tabular-nums;letter-spacing:.03em">'
            f'<div>{esc(b.get("cs", ""))}</div><div style="position:relative"><div class="a a0">{esc(b.get("alt", ""))}</div>'
            f'{alts}{alt_to}</div></div>{chip}</div>')
    notes = ""
    for k, nd in enumerate(s.get("notes", [])):
        right = nd.get("side", "left") == "right"
        nc = col(nd.get("color"), "accent")
        notes += (f'<div id="{gid}n{k}" style="position:absolute;{"left:1420px;right:60px" if right else "left:60px;right:1420px"};'
                  f'top:{nd.get("y", 380)}px;text-align:{"left" if right else "right"};opacity:0">'
                  f'<div style="font-family:\'Inter Display\';font-weight:900;font-size:{nd.get("size", 72)}px;line-height:1;color:{nc}">'
                  f'{_mk(nd["t"], p["accent"])}</div><div style="font-weight:600;font-size:24px;letter-spacing:.16em;'
                  f'text-transform:uppercase;color:#E8E6E1;margin-top:14px;line-height:1.35">{esc(nd.get("sub", ""))}</div></div>')
    top = ""
    if s.get("title"):
        top += (f'<div id="{gid}T" style="position:absolute;left:0;right:0;top:56px;text-align:center;font-weight:600;font-size:28px;'
                f'letter-spacing:.28em;text-transform:uppercase;color:#C9CCD1;opacity:0">{esc(s["title"])}</div>')
    if s.get("ask"):
        top += (f'<div id="{gid}Q" style="position:absolute;left:0;right:0;top:40px;text-align:center;font-family:\'Inter Display\';'
                f'font-weight:900;font-size:64px;color:#F4F2EE;opacity:0">{_mk(s["ask"]["t"], p["accent"])}</div>')
    c.add(gid, t0, t1, c.stage() + body + storms + paths + "".join(html_b) + notes + top, z=10, cls="page")
    # --- motion
    c.tw(f'tl.to("#{gid}S",{{opacity:1,duration:0.5}},{T0:.3f});')
    c.tw(f'tl.fromTo("#{gid}sw",{{rotation:0,svgOrigin:"{cx} {cy}"}},{{rotation:{360 * dur / 4.0:.1f},svgOrigin:"{cx} {cy}",duration:{dur:.3f},ease:"none"}},{T0:.3f});')
    if s.get("title"):
        c.rise(f"#{gid}T", T0, 0.5, 10, 0.1)
    if s.get("ask"):
        c.rise(f"#{gid}Q", _at(c, s["ask"]["at"], T0), 0.5, 16)
    for k, st in enumerate(s.get("storms", [])):
        ta = _at(c, st["at"], T0)
        c.tw(f'tl.fromTo("#{gid}st{k}",{{opacity:0,scale:.6}},{{opacity:.95,scale:1,duration:1.2,ease:"power2.out"}},{ta:.3f});')
        c.tw(f'tl.to("#{gid}st{k}",{{x:{st.get("dx", 30)},duration:{max(0.5, T1 - ta):.3f},ease:"none"}},{ta:.3f});')
    for k, pa in enumerate(s.get("paths", [])):
        ta = _at(c, pa["at"], T0)
        c.tw(f'tl.fromTo("#{gid}p{k}",{{opacity:0}},{{opacity:1,duration:0.6}},{ta:.3f});')
        if pa.get("label"):
            c.rise(f"#{gid}pl{k}", ta + 0.3, 0.4, 10)
        if pa.get("out"):
            c.tw(f'tl.to("#{gid}p{k},#{gid}pl{k}",{{opacity:0,duration:0.4}},{_at(c, pa["out"], T0):.3f});')
    for k, b in enumerate(blips):
        sel = f"#{gid}b{k}"
        ta = _at(c, b["at"], T0) + b.get("lag", 0)
        c.tw(f'tl.fromTo("{sel}",{{opacity:0,scale:.4}},{{opacity:1,scale:1,duration:0.35,ease:"back.out(2)"}},{ta:.3f});')
        if b.get("drift"):
            dx, dy = b["drift"]
            c.tw(f'tl.to("{sel}",{{x:{dx * R:.0f},y:{dy * R:.0f},duration:{max(0.5, T1 - ta):.3f},ease:"none"}},{ta:.3f});')
        if b.get("to"):
            tt = b["to"]
            tb = _at(c, tt["at"], T0)
            c.tw(f'tl.to("{sel}",{{x:{(tt["x"] - b["x"]) * R:.0f},y:{(tt["y"] - b["y"]) * R:.0f},'
                 f'duration:{tt.get("d", max(0.5, T1 - tb)):.3f},ease:"{tt.get("ease", "none")}"}},{tb:.3f});')
        for j, at_ in enumerate(b.get("alts_at", [])):
            pass
        if b.get("_sw"):
            for j, chg in enumerate(sw.get("change", [])):
                tc = _at(c, chg, T0) + b.get("lag", 0) * 0.5
                c.tw(f'tl.to("{sel} .a{j}",{{opacity:0,duration:0.15}},{tc:.3f});')
                c.tw(f'tl.to("{sel} .a{j + 1}",{{opacity:1,duration:0.15}},{tc + 0.1:.3f});')
        last = f"{sel} .a0"
        for j, a in enumerate(b.get("alt_to", [])):
            tc = _at(c, a["at"], T0)
            c.tw(f'tl.to("{last}",{{opacity:0,duration:0.2}},{tc:.3f});')
            c.tw(f'tl.fromTo("{sel} .t{j}",{{opacity:0,scale:1.3}},{{opacity:1,scale:1,duration:0.35,ease:"back.out(2)"}},{tc + 0.1:.3f});')
            last = f"{sel} .t{j}"
        if b.get("chip"):
            tc = _at(c, b["chip"]["at"], T0)
            c.tw(f'tl.fromTo("{sel} .chip",{{opacity:0,y:10}},{{opacity:1,y:0,duration:0.35,ease:"back.out(2)"}},{tc:.3f});')
            if b["chip"].get("out"):
                c.tw(f'tl.to("{sel} .chip",{{opacity:0,duration:0.3}},{_at(c, b["chip"]["out"], T0):.3f});')
        if b.get("ring"):
            tc = _at(c, b["ring"]["at"], T0)
            c.tw(f'tl.fromTo("{sel} .ring",{{opacity:0,scale:.2}},{{opacity:1,scale:1,duration:0.7,ease:"power3.out"}},{tc:.3f});')
            c.tw(f'tl.fromTo("{sel} .rl",{{opacity:0}},{{opacity:1,duration:0.4}},{tc + 0.4:.3f});')
        for h in b.get("hl", []):
            th = _at(c, h, T0)
            c.tw(f'tl.fromTo("{sel} .sym",{{scale:1}},{{scale:1.8,duration:0.3,yoyo:true,repeat:3,ease:"sine.inOut"}},{th:.3f});')
        if b.get("out"):
            c.tw(f'tl.to("{sel}",{{opacity:0,duration:0.4}},{_at(c, b["out"], T0):.3f});')
    if s.get("dim"):
        td = _at(c, s["dim"]["at"], T0)
        keep = set(s["dim"].get("keep", []))
        ids = [f"#{gid}b{k}" for k in range(len(blips)) if k not in keep]
        if ids:
            c.tw(f'tl.to("{",".join(ids)}",{{opacity:0.25,duration:0.5}},{td:.3f});')
    for k, nd in enumerate(s.get("notes", [])):
        c.rise(f"#{gid}n{k}", _at(c, nd["at"], T0), 0.5, 16)
        if nd.get("out"):
            c.tw(f'tl.to("#{gid}n{k}",{{opacity:0,duration:0.35}},{_at(c, nd["out"], T0):.3f});')


def _jet(x, y, sc, color, gid):
    """Side profile of an airliner pointing right; (x, y) = nose-ish anchor, sc = scale (1 = 420 px long)."""
    return (f'<g transform="translate({x} {y}) scale({sc})"><g id="{gid}" style="opacity:0">'
            f'<path d="M-420 -6 Q-418 -26 -386 -28 L-40 -32 Q20 -30 40 -8 Q22 10 -30 12 L-386 14 Q-418 14 -420 -6 Z" '
            f'fill="{color}" fill-opacity=".18" stroke="{color}" stroke-width="4"/>'
            f'<path d="M-392 -28 L-430 -118 L-380 -118 L-320 -30" fill="{color}" fill-opacity=".25" stroke="{color}" stroke-width="4"/>'
            f'<path d="M-170 4 L-230 44 L-196 44 L-110 6" fill="{color}" fill-opacity=".25" stroke="{color}" stroke-width="4"/>'
            f'<rect x="-205" y="8" width="62" height="22" rx="11" fill="{color}" fill-opacity=".35" stroke="{color}" stroke-width="3"/>'
            f'<path d="M-6 -22 L18 -20" stroke="{color}" stroke-width="5"/></g></g>')


def _prop(x, y, sc, color, gid):
    """Side profile of a small high-wing propeller plane pointing right."""
    return (f'<g transform="translate({x} {y}) scale({sc})"><g id="{gid}" style="opacity:0">'
            f'<path d="M-200 -4 L-60 -14 Q0 -20 18 -2 Q4 12 -60 12 L-200 4 Z" fill="{color}" fill-opacity=".2" stroke="{color}" stroke-width="5"/>'
            f'<path d="M-196 -2 L-222 -60 L-196 -60 L-160 -8" fill="{color}" fill-opacity=".25" stroke="{color}" stroke-width="5"/>'
            f'<path d="M-110 -20 L-20 -20" stroke="{color}" stroke-width="9"/><path d="M22 -26 L22 22" stroke="{color}" stroke-width="5"/>'
            f'<path d="M-70 12 L-80 34 M-40 12 L-30 34" stroke="{color}" stroke-width="4"/></g></g>')


def wake(c, s, t0, t1):
    """Wake turbulence, side view: a heavy jet trailing twin vortices, a small plane held back by s.gap.
    s.heavy {t, at}; s.wake_at; s.small {t, at}; s.gap {t, sub, at}; s.title."""
    import math
    p = c.p
    gid = c.nid("wk")
    hx, hy, py = 1640, 430, 520
    sx = 470
    spirals = ""
    for k in range(7):
        cx_, cy_ = hx - 470 - k * 120, hy + 30 + k * 10
        r0 = 34 + k * 5
        pts = []
        for i in range(0, 200):
            a = i / 200 * 2.6 * 2 * math.pi
            r = r0 * (0.15 + 0.85 * i / 200)
            pts.append(f"{cx_ + r * math.cos(a):.1f} {cy_ + r * math.sin(a) * 0.8:.1f}")
        op = 0.95 - k * 0.11
        spirals += (f'<g class="vx" style="transform-origin:{cx_}px {cy_}px"><path d="M{" L".join(pts)}" stroke="{p["c1"]}" '
                    f'stroke-width="3.5" stroke-opacity="{op:.2f}" pathLength="1" stroke-dasharray="1" stroke-dashoffset="1" fill="none"/></g>')
    gy = py + 150
    gap = (f'<g id="{gid}G" style="opacity:0"><path d="M{sx + 30} {gy} L{hx - 440} {gy}" stroke="{p["accent"]}" stroke-width="4"/>'
           f'<path d="M{sx + 30} {gy - 18} L{sx + 30} {gy + 18} M{hx - 440} {gy - 18} L{hx - 440} {gy + 18}" stroke="{p["accent"]}" stroke-width="4"/></g>')
    svg = (f'<svg viewBox="0 0 1920 1080" width="1920" height="1080" style="position:absolute;inset:0">'
           f'<path id="{gid}H" d="M80 {hy + 2} L1840 {hy + 2}" stroke="rgba(244,242,238,.08)" stroke-width="2" stroke-dasharray="8 14"/>'
           f'<g id="{gid}V" style="opacity:0">{spirals}</g>{gap}'
           f'{_jet(hx, hy, 1.0, p["text"], gid + "J")}{_prop(sx, py, 0.9, p["c3"], gid + "P")}</svg>')
    labs = ""
    for key, x_, y_, colr in (("heavy", hx - 260, hy - 210, p["text"]), ("small", sx - 130, py - 150, p["c3"])):
        if s.get(key):
            labs += (f'<div id="{gid}{key}" style="position:absolute;left:{x_ - 200}px;width:400px;top:{y_}px;text-align:center;opacity:0;'
                     f'font-weight:700;font-size:26px;letter-spacing:.18em;text-transform:uppercase;color:{colr}">{esc(s[key]["t"])}</div>')
    if s.get("gap"):
        g = s["gap"]
        labs += (f'<div id="{gid}g" style="position:absolute;left:{sx + 30}px;width:{hx - 470 - sx}px;top:{gy + 28}px;text-align:center;opacity:0">'
                 f'<span style="font-family:\'Inter Display\';font-weight:900;font-size:76px;color:{p["accent"]}">{esc(g["t"])}</span>'
                 f'<div style="font-weight:600;font-size:24px;letter-spacing:.16em;text-transform:uppercase;color:#E8E6E1;margin-top:6px">'
                 f'{esc(g.get("sub", ""))}</div></div>')
    title = (f'<div id="{gid}T" style="position:absolute;left:0;right:0;top:96px;text-align:center;font-weight:600;font-size:30px;'
             f'letter-spacing:.28em;text-transform:uppercase;color:#C9CCD1;opacity:0">{esc(s.get("title", ""))}</div>')
    c.add(gid, t0, t1, c.stage() + svg + labs + title, z=10, cls="page")
    c.rise(f"#{gid}T", t0, 0.5, 10, 0.1)
    th = _at(c, s["heavy"]["at"], t0) if s.get("heavy") else t0 + 0.2
    c.tw(f'tl.fromTo("#{gid}J",{{opacity:0,x:-120}},{{opacity:1,x:0,duration:1.0,ease:"power3.out"}},{th:.3f});')
    c.tw(f'tl.to("#{gid}J",{{x:40,duration:{max(0.5, t1 - th - 1):.3f},ease:"none"}},{th + 1:.3f});')
    if s.get("heavy"):
        c.rise(f"#{gid}heavy", th + 0.3, 0.4, 10)
    tv = _at(c, s.get("wake_at", 1.2), t0)
    c.tw(f'tl.to("#{gid}V",{{opacity:1,duration:0.3}},{tv:.3f});')
    c.tw(f'tl.to("#{gid}V .vx path",{{strokeDashoffset:0,duration:1.4,ease:"power2.out",stagger:0.12}},{tv:.3f});')
    c.tw(f'tl.to("#{gid}V .vx",{{rotation:-720,transformOrigin:"50% 50%",duration:{max(1, t1 - tv):.3f},ease:"none"}},{tv:.3f});')
    if s.get("small"):
        ts = _at(c, s["small"]["at"], t0)
        c.tw(f'tl.fromTo("#{gid}P",{{opacity:0,x:-160}},{{opacity:1,x:0,duration:1.0,ease:"power3.out"}},{ts:.3f});')
        c.rise(f"#{gid}small", ts + 0.3, 0.4, 10)
    if s.get("gap"):
        tg = _at(c, s["gap"]["at"], t0)
        c.tw(f'tl.fromTo("#{gid}G",{{opacity:0,scaleX:0,transformOrigin:"100% 50%"}},{{opacity:1,scaleX:1,duration:0.8,ease:"power3.out"}},{tg:.3f});')
        c.rise(f"#{gid}g", tg + 0.4, 0.5, 14)


def radio(c, s, t0, t1):
    """A radio exchange as chat bubbles: controller on the left (c1), pilot on the right (c3).
    s.lines: [{who: ctl|pilot, t: "…*accent*…", at, color, mark: ok|x, mark_at, dim_at}]; s.title; s.who: {ctl, pilot} labels."""
    p = c.p
    gid = c.nid("rd")
    L = s["lines"]
    who = s.get("who", {"ctl": "Controller", "pilot": "Pilot"})
    y0, gap = s.get("y0", 210), s.get("gap", 175)
    out = []
    for k, ln in enumerate(L):
        pilot = ln["who"] == "pilot"
        cc = p.get(ln.get("color") or ("c3" if pilot else "c1"))
        y = y0 + k * gap
        side = "right:170px" if pilot else "left:170px"
        mark = ""
        if ln.get("mark"):
            ok = ln["mark"] == "ok"
            mc = p["c3"] if ok else p["c4"]
            d = "M16 54 L40 78 L86 24" if ok else "M22 22 L78 78 M78 22 L22 78"
            mark = (f'<svg class="mk" viewBox="0 0 100 100" style="position:absolute;{"left:-96px" if pilot else "right:-96px"};top:50%;'
                    f'margin-top:-36px;width:72px;height:72px;opacity:0"><circle cx="50" cy="50" r="46" fill="{mc}"/>'
                    f'<path d="{d}" stroke="#0B0D10" stroke-width="12" stroke-linecap="round" fill="none"/></svg>')
        out.append(
            f'<div id="{gid}l{k}" style="position:absolute;{side};top:{y}px;max-width:1240px;opacity:0">'
            f'<div style="font-weight:700;font-size:22px;letter-spacing:.2em;text-transform:uppercase;color:{cc};'
            f'text-align:{"right" if pilot else "left"};margin-bottom:10px">{esc(who["pilot" if pilot else "ctl"])}</div>'
            f'<div style="position:relative;padding:24px 34px;border-radius:26px;{"border-top-right-radius:6px" if pilot else "border-top-left-radius:6px"};'
            f'background:{cc}1f;border:3px solid {cc};font-weight:600;font-size:42px;line-height:1.25;color:#F4F2EE">'
            f'{_mk(ln["t"], p["accent"])}{mark}</div></div>')
    title = (f'<div id="{gid}T" style="position:absolute;left:0;right:0;top:96px;text-align:center;font-weight:600;font-size:30px;'
             f'letter-spacing:.28em;text-transform:uppercase;color:#C9CCD1;opacity:0">{esc(s.get("title", ""))}</div>')
    c.add(gid, t0, t1, c.stage() + title + "".join(out), z=10, cls="page")
    c.rise(f"#{gid}T", t0, 0.5, 10, 0.1)
    for k, ln in enumerate(L):
        ta = _at(c, ln["at"], t0)
        c.tw(f'tl.fromTo("#{gid}l{k}",{{opacity:0,y:24,scale:.96}},{{opacity:1,y:0,scale:1,duration:0.45,ease:"back.out(1.6)"}},{ta:.3f});')
        if ln.get("mark"):
            c.tw(f'tl.fromTo("#{gid}l{k} .mk",{{opacity:0,scale:.3}},{{opacity:1,scale:1,duration:0.4,ease:"back.out(2.4)"}},'
                 f'{_at(c, ln.get("mark_at", ln["at"]), t0) + (0 if ln.get("mark_at") else 0.6):.3f});')
        if ln.get("dim_at"):
            c.tw(f'tl.to("#{gid}l{k}",{{opacity:0.35,duration:0.4}},{_at(c, ln["dim_at"], t0):.3f});')


# ---------------------------------------------------------------- ep7 (F1 driver)
def seats(c, s, t0, t1):
    """The whole F1 grid as seats: one column per team, two seats each.
    s.teams: [names] left to right; s.seats_at: when the seats fill (staggered); s.count {t, sub, at};
    s.rookie {team, seat, t, sub, at}: that seat glows gold and the rest step back;
    s.new {team, t, sub, at}: that team's two seats light violet; s.lit: everything already drawn on entry."""
    p = c.p
    gid = c.nid("st")
    teams = s["teams"]
    n = len(teams)
    step, sw, sh = 150, 108, 132
    xs = [960 + (k - (n - 1) / 2) * step for k in range(n)]
    ys = (380, 540)
    seats_svg, labs = [], []
    for k, x in enumerate(xs):
        for r, y in enumerate(ys):
            seats_svg.append(
                f'<g id="{gid}s{k}_{r}" style="transform-origin:{x:.0f}px {y + sh / 2:.0f}px">'
                f'<rect x="{x - sw / 2:.0f}" y="{y}" width="{sw}" height="{sh}" rx="26" fill="rgba(255,255,255,.05)" '
                f'stroke="rgba(244,242,238,.55)" stroke-width="2.5"/>'
                f'<circle cx="{x:.0f}" cy="{y + 52}" r="22" fill="rgba(244,242,238,.16)" stroke="rgba(244,242,238,.55)" stroke-width="2"/>'
                f'<rect x="{x - 26:.0f}" y="{y + 84}" width="52" height="22" rx="9" fill="rgba(244,242,238,.10)"/></g>')
        labs.append(f'<div class="{gid}tn" style="position:absolute;left:{x - 72:.0f}px;width:144px;top:{ys[1] + sh + 26}px;text-align:center;'
                    f'opacity:0;font-weight:700;font-size:17px;line-height:1.25;letter-spacing:.08em;text-transform:uppercase;color:#AEB3B9">'
                    f'{esc(teams[k])}</div>')
    title = (f'<div id="{gid}T" style="position:absolute;left:0;right:0;top:96px;text-align:center;font-weight:600;font-size:30px;'
             f'letter-spacing:.3em;text-transform:uppercase;color:#C9CCD1;opacity:0">{esc(s.get("title", "THE FORMULA 1 GRID"))}</div>')
    count = ""
    if s.get("count"):
        ct = s["count"]
        count = (f'<div id="{gid}C" style="position:absolute;left:0;right:0;top:800px;text-align:center;opacity:0">'
                 f'<div style="font-family:\'Inter Display\';font-weight:900;font-size:118px;line-height:1;color:{p["accent"]}">{esc(ct["t"])}</div>'
                 f'<div style="font-weight:600;font-size:26px;letter-spacing:.22em;text-transform:uppercase;color:#E8E6E1;margin-top:12px">'
                 f'{esc(ct.get("sub", ""))}</div></div>')
    calls = ""
    for key, colr in (("rookie", p["accent"]), ("new", p["c2"])):
        if s.get(key):
            d = s[key]
            x = xs[d["team"]]
            pos = f"left:{x - 300:.0f}px;width:600px;text-align:center" if x + 300 < 1880 else f"right:{1920 - x - 80:.0f}px;width:640px;text-align:right"
            calls += (f'<div id="{gid}{key}" style="position:absolute;{pos};top:232px;opacity:0">'
                      f'<div style="font-family:\'Inter Display\';font-weight:800;font-size:50px;color:{colr}">{esc(d["t"])}</div>'
                      f'<div style="font-weight:600;font-size:22px;letter-spacing:.16em;text-transform:uppercase;color:#E8E6E1;margin-top:6px">'
                      f'{esc(d.get("sub", ""))}</div></div>')
    c.add(gid, t0, t1, c.stage() + _svg("".join(seats_svg)) + "".join(labs) + title + count + calls, z=10, cls="page")
    lit = s.get("lit", False)
    c.rise(f"#{gid}T", t0, 0.5, 10, 0.1)
    tt = t0 + 0.15 if lit else _at(c, s.get("teams_at", 0.3), t0)
    c.tw(f'tl.fromTo("#{gid} .{gid}tn",{{opacity:0,y:10}},{{opacity:1,y:0,duration:0.4,stagger:{0.02 if lit else 0.07}}},{tt:.3f});')
    ts = t0 + 0.2 if lit else _at(c, s.get("seats_at", 1.2), t0)
    order = ",".join(f"#{gid}s{k}_{r}" for k in range(n) for r in range(2))
    c.tw(f'tl.fromTo("{order}",{{opacity:0,scale:0.6}},{{opacity:1,scale:1,duration:0.4,ease:"back.out(1.8)",'
         f'stagger:{0.015 if lit else 0.06}}},{ts:.3f});')
    if s.get("count"):
        c.rise(f"#{gid}C", t0 + 0.4 if lit else _at(c, s["count"]["at"], t0), 0.6, 18)
    if s.get("rookie"):
        d = s["rookie"]
        ta = _at(c, d["at"], t0)
        me = f"#{gid}s{d['team']}_{d.get('seat', 0)}"
        others = ",".join(f"#{gid}s{k}_{r}" for k in range(n) for r in range(2) if f"#{gid}s{k}_{r}" != me)
        c.tw(f'tl.to("{others}",{{opacity:0.28,duration:0.5}},{ta:.3f});')
        c.tw(f'tl.to("{me} rect:first-child, {me} circle",{{attr:{{stroke:"{p["accent"]}"}},fill:"{p["accent"]}",fillOpacity:0.3,duration:0.5}},{ta:.3f});')
        c.tw(f'tl.to("{me}",{{scale:1.12,duration:0.6,ease:"back.out(2)"}},{ta:.3f});')
        c.rise(f"#{gid}rookie", ta, 0.5, 14, 0.2)
    if s.get("new"):
        d = s["new"]
        ta = _at(c, d["at"], t0)
        pair = f"#{gid}s{d['team']}_0,#{gid}s{d['team']}_1"
        mine = f"#{gid}s{d['team']}_0 rect:first-child,#{gid}s{d['team']}_0 circle,#{gid}s{d['team']}_1 rect:first-child,#{gid}s{d['team']}_1 circle"
        c.tw(f'tl.to("{mine}",{{attr:{{stroke:"{p["c2"]}"}},fill:"{p["c2"]}",fillOpacity:0.3,duration:0.5}},{ta:.3f});')
        c.tw(f'tl.to("{pair}",{{scale:1.1,duration:0.6,ease:"back.out(2)"}},{ta:.3f});')
        c.rise(f"#{gid}new", ta, 0.5, 14, 0.2)


def bill(c, s, t0, t1):
    """The running bill: cost items list on the left, a column fills on the right, the running total ticks over.
    s.items: [{t, sub, v, add, hi, off, a, color}] in order (off = shown but left out of the total, struck through;
    hi = upper end of a range, drawn hatched above add); s.show: last item shown in this appearance;
    s.lit: last item already shown when the page opens (re-entering); s.total {t, sub, from, at};
    s.max: column scale ($M, default 11); s.marks [{v, t, at}]: dashed levels on the column; s.title."""
    p = c.p
    gid = c.nid("bl")
    items = s["items"]
    show, lit = s.get("show", len(items) - 1), s.get("lit", -1)
    vmax = s.get("max", 11)
    X0, X1, Y0, Y1 = 1330, 1470, 900, 300
    per = (Y0 - Y1) / vmax
    col = lambda it: p.get(it.get("color", "c1"), it.get("color", p["c1"]))
    rows, segs = [], []
    acc = 0.0
    for k, it in enumerate(items[:show + 1]):
        y = 230 + k * 124
        cl = "#7C8188" if it.get("off") else col(it)
        rows.append(f'<div id="{gid}r{k}" style="position:absolute;left:190px;width:880px;top:{y}px;opacity:0">'
                    f'<div style="display:flex;justify-content:space-between;align-items:baseline">'
                    f'<div style="font-family:\'Inter Display\';font-weight:800;font-size:46px;color:{cl}">{esc(it["t"])}</div>'
                    f'<div style="font-family:\'Inter Display\';font-weight:800;font-size:44px;color:{cl}">{esc(it.get("v", ""))}</div></div>'
                    f'<div style="font-weight:600;font-size:21px;letter-spacing:.16em;text-transform:uppercase;color:#9AA0A6;margin-top:6px">'
                    f'{esc(it.get("sub", ""))}</div>'
                    + (f'<div id="{gid}x{k}" style="position:absolute;left:-10px;right:-10px;top:30px;height:4px;border-radius:2px;'
                       f'background:{p["c4"]};transform-origin:0 50%;transform:scaleX(0)"></div>' if it.get("off") else "")
                    + '</div>')
        if it.get("off") or not it.get("add"):
            continue
        h = it["add"] * per
        top = Y0 - (acc + it["add"]) * per
        segs.append(f'<rect id="{gid}g{k}" x="{X0}" y="{top:.1f}" width="{X1 - X0}" height="{h - 3:.1f}" rx="8" fill="{col(it)}" '
                    f'fill-opacity=".9" style="transform-origin:{(X0 + X1) / 2}px {top + h:.1f}px"/>')
        if it.get("hi"):
            hh = (it["hi"] - it["add"]) * per
            segs.append(f'<rect id="{gid}h{k}" x="{X0}" y="{top - hh:.1f}" width="{X1 - X0}" height="{hh - 3:.1f}" rx="8" fill="{col(it)}" '
                        f'fill-opacity=".25" stroke="{col(it)}" stroke-width="2" stroke-dasharray="8 6" '
                        f'style="transform-origin:{(X0 + X1) / 2}px {top:.1f}px"/>')
        acc += it["add"]
    frame = (f'<rect x="{X0 - 8}" y="{Y1 - 8}" width="{X1 - X0 + 16}" height="{Y0 - Y1 + 16}" rx="14" fill="rgba(255,255,255,.03)" '
             f'stroke="rgba(244,242,238,.25)" stroke-width="2"/>'
             f'<line x1="{X0 - 60}" y1="{Y0 + 8}" x2="{X1 + 60}" y2="{Y0 + 8}" stroke="rgba(244,242,238,.45)" stroke-width="2"/>')
    marks, mlabs = [], []
    for j, m in enumerate(s.get("marks", [])):
        y = Y0 - m["v"] * per
        marks.append(f'<line id="{gid}m{j}" x1="{X0 - 40}" y1="{y:.1f}" x2="{X1 + 40}" y2="{y:.1f}" stroke="{p["accent"]}" '
                     f'stroke-width="3" stroke-dasharray="12 8" opacity="0"/>')
        mlabs.append(f'<div id="{gid}ml{j}" style="position:absolute;left:{X1 + 56}px;top:{y - 30:.0f}px;opacity:0;white-space:nowrap;'
                     f'font-family:\'Inter Display\';font-weight:800;font-size:44px;color:{p["accent"]}">{esc(m["t"])}</div>')
    tot = s.get("total", {})
    totals = ""
    if tot:
        def blk(i, txt, op):
            return (f'<div id="{gid}{i}" style="position:absolute;left:{(X0 + X1) / 2 - 330:.0f}px;width:660px;top:150px;text-align:center;opacity:{op}">'
                    f'<div style="font-family:\'Inter Display\';font-weight:900;font-size:92px;line-height:1;color:{p["accent"]}">{esc(txt)}</div></div>')
        totals = (f'<div style="position:absolute;left:{(X0 + X1) / 2 - 330:.0f}px;width:660px;top:108px;text-align:center;font-weight:600;'
                  f'font-size:22px;letter-spacing:.26em;text-transform:uppercase;color:#C9CCD1">{esc(tot.get("sub", "Running total"))}</div>'
                  + (blk("P", tot["from"], 1) if tot.get("from") else "") + blk("N", tot["t"], 0))
    title = (f'<div id="{gid}T" style="position:absolute;left:190px;top:110px;font-weight:600;font-size:28px;letter-spacing:.3em;'
             f'text-transform:uppercase;color:#C9CCD1;opacity:0">{esc(s.get("title", "THE BILL"))}</div>')
    c.add(gid, t0, t1, c.stage() + _svg(frame + "".join(segs) + "".join(marks)) + "".join(rows) + "".join(mlabs) + totals + title,
          z=10, cls="page")
    c.rise(f"#{gid}T", t0, 0.5, 10, 0.05)
    nxt = t0 + 0.5
    for k, it in enumerate(items[:show + 1]):
        if k <= lit:
            ta, quick = t0 + 0.1, True
        else:
            ta, quick = (_at(c, it["a"], t0) if "a" in it else nxt), False
            nxt = ta + 0.7
        c.rise(f"#{gid}r{k}", ta, 0.3 if quick else 0.5, 6 if quick else 16)
        if it.get("off"):
            c.tw(f'tl.to("#{gid}x{k}",{{scaleX:1,duration:{0.01 if quick else 0.5},ease:"power2.out"}},{ta + (0 if quick else 0.6):.3f});')
        elif it.get("add"):
            c.tw(f'tl.fromTo("#{gid}g{k}",{{scaleY:0}},{{scaleY:1,duration:{0.3 if quick else 0.8},ease:"power3.out"}},{ta:.3f});')
            if it.get("hi"):
                c.tw(f'tl.fromTo("#{gid}h{k}",{{scaleY:0,opacity:0}},{{scaleY:1,opacity:1,duration:0.6,ease:"power2.out"}},'
                     f'{ta + (0.1 if quick else 0.8):.3f});')
    if tot:
        tn = _at(c, tot["at"], t0) if "at" in tot else t0 + 0.6
        if tot.get("from"):
            c.tw(f'tl.to("#{gid}P",{{opacity:0,y:-30,duration:0.35,ease:"power2.in"}},{tn:.3f});')
        c.tw(f'tl.fromTo("#{gid}N",{{opacity:0,y:30}},{{opacity:1,y:0,duration:0.5,ease:"power3.out"}},{tn + 0.25:.3f});')
    for j, m in enumerate(s.get("marks", [])):
        tm = _at(c, m["at"], t0)
        c.tw(f'tl.to("#{gid}m{j}",{{opacity:1,duration:0.4}},{tm:.3f});')
        c.rise(f"#{gid}ml{j}", tm, 0.5, 12)


def points(c, s, t0, t1):
    """Super Licence points: a track to s.need (40) with a target flag (s.need_at); s.chunks [{v, t, at, color}] fill it
    (results over three years); s.jump {t, sub, at}: the chunks step back and one gold bar fills all of it at once;
    s.checks [{t, at}]: the other requirements tick in below; s.title."""
    p = c.p
    gid = c.nid("pt")
    need = s.get("need", 40)
    X0, X1, Y, H = 260, 1660, 470, 72
    W = X1 - X0
    track = (f'<rect x="{X0}" y="{Y}" width="{W}" height="{H}" rx="18" fill="rgba(255,255,255,.04)" stroke="rgba(244,242,238,.3)" stroke-width="2"/>'
             + "".join(f'<line x1="{X0 + W * v / need:.0f}" y1="{Y + H + 10}" x2="{X0 + W * v / need:.0f}" y2="{Y + H + 24}" '
                       f'stroke="rgba(244,242,238,.4)" stroke-width="2"/>'
                       f'<text x="{X0 + W * v / need:.0f}" y="{Y + H + 58}" fill="#9AA0A6" font-family="Inter" font-weight="600" font-size="24" '
                       f'text-anchor="middle">{v}</text>' for v in range(0, need + 1, 10)))
    acc, chunks, clabs = 0, [], []
    for k, ch in enumerate(s.get("chunks", [])):
        cl = p.get(ch.get("color", "c1"), ch.get("color", p["c1"]))
        x, w = X0 + W * acc / need, W * ch["v"] / need
        chunks.append(f'<rect id="{gid}c{k}" x="{x + 3:.0f}" y="{Y + 6}" width="{w - 6:.0f}" height="{H - 12}" rx="12" fill="{cl}" '
                      f'fill-opacity=".85" style="transform-origin:{x:.0f}px {Y + H / 2}px"/>')
        clabs.append(f'<div id="{gid}cl{k}" style="position:absolute;left:{x:.0f}px;width:{w:.0f}px;top:{Y - 62}px;text-align:center;opacity:0;'
                     f'font-weight:700;font-size:24px;letter-spacing:.12em;text-transform:uppercase;color:{cl}">{esc(ch["t"])}</div>')
        acc += ch["v"]
    jump = ""
    if s.get("jump"):
        jump = (f'<rect id="{gid}J" x="{X0 + 3}" y="{Y + 6}" width="{W - 6}" height="{H - 12}" rx="12" fill="{p["accent"]}"/>')
    flag = (f'<div id="{gid}F" style="position:absolute;left:{X1 - 260}px;width:520px;top:{Y - 210}px;text-align:center;opacity:0">'
            f'<div style="font-family:\'Inter Display\';font-weight:900;font-size:96px;line-height:1;color:#F4F2EE">{need}</div>'
            f'<div style="font-weight:600;font-size:22px;letter-spacing:.2em;text-transform:uppercase;color:#C9CCD1;margin-top:8px">'
            f'{esc(s.get("need_sub", "Points minimum"))}</div></div>')
    jl = ""
    if s.get("jump"):
        j = s["jump"]
        jl = (f'<div id="{gid}JL" style="position:absolute;left:{X0}px;width:{W - 300}px;top:{Y - 150}px;opacity:0">'
              f'<div style="font-family:\'Inter Display\';font-weight:800;font-size:58px;color:{p["accent"]}">{esc(j["t"])}</div>'
              f'<div style="font-weight:600;font-size:22px;letter-spacing:.18em;text-transform:uppercase;color:#E8E6E1;margin-top:6px">'
              f'{esc(j.get("sub", ""))}</div></div>')
    checks = "".join(f'<div id="{gid}k{k}" style="display:inline-flex;align-items:center;gap:18px;margin:0 26px;opacity:0;'
                     f'padding:18px 32px;border-radius:999px;border:2px solid {p["c3"]};background:{p["c3"]}1F">'
                     f'<span style="font-family:\'Inter Display\';font-weight:900;font-size:34px;color:{p["c3"]}">✓</span>'
                     f'<span style="font-weight:700;font-size:30px;color:#F4F2EE">{esc(ck["t"])}</span></div>'
                     for k, ck in enumerate(s.get("checks", [])))
    checks = f'<div style="position:absolute;left:0;right:0;top:770px;text-align:center">{checks}</div>' if checks else ""
    title = (f'<div id="{gid}T" style="position:absolute;left:0;right:0;top:96px;text-align:center;font-weight:600;font-size:30px;'
             f'letter-spacing:.3em;text-transform:uppercase;color:#C9CCD1;opacity:0">{esc(s.get("title", "SUPER LICENCE"))}</div>')
    c.add(gid, t0, t1, c.stage() + _svg(track + "".join(chunks) + jump) + "".join(clabs) + flag + jl + checks + title, z=10, cls="page")
    c.rise(f"#{gid}T", t0, 0.5, 10, 0.05)
    c.tw(f'tl.fromTo("#{gid} svg",{{opacity:0}},{{opacity:1,duration:0.4}},{t0:.3f});')
    c.rise(f"#{gid}F", _at(c, s.get("need_at", 0.4), t0), 0.6, 16)
    nxt = t0 + 1.0
    for k, ch in enumerate(s.get("chunks", [])):
        ta = _at(c, ch["at"], t0) if "at" in ch else nxt
        nxt = ta + 0.6
        c.tw(f'tl.fromTo("#{gid}c{k}",{{scaleX:0}},{{scaleX:1,duration:0.6,ease:"power3.out"}},{ta:.3f});')
        c.rise(f"#{gid}cl{k}", ta, 0.4, 10, 0.2)
    if s.get("jump"):
        tj = _at(c, s["jump"]["at"], t0)
        c.tw(f'tl.to("#{gid} [id^={gid}c]",{{opacity:0.15,duration:0.4}},{tj:.3f});')
        c.tw(f'tl.fromTo("#{gid}J",{{scaleX:0,transformOrigin:"0% 50%"}},{{scaleX:1,duration:0.9,ease:"power3.inOut"}},{tj + 0.2:.3f});')
        c.rise(f"#{gid}JL", tj, 0.5, 14, 0.4)
    for k, ck in enumerate(s.get("checks", [])):
        c.tw(f'tl.fromTo("#{gid}k{k}",{{opacity:0,scale:0.85}},{{opacity:1,scale:1,duration:0.45,ease:"back.out(2)"}},{_at(c, ck["at"], t0):.3f});')


def stint(c, s, t0, t1):
    """Two drivers, identical cars: tyre grip over the laps, then the total race time.
    s.a / s.b: {t, sub, at, color} (a = flat out, its grip falls off a cliff; b = saves the tyres);
    s.mark {lap, t, at}: a dashed lap marker with each car's state; s.total {at, a, b}: bars of total race time
    (b shorter, gold), texts a / b beside them; s.laps (40); s.title."""
    p = c.p
    gid = c.nid("si")
    laps = s.get("laps", 40)
    X0, X1, YT, YB = 330, 1600, 260, 780
    gx = lambda l: X0 + (X1 - X0) * l / laps
    gy = lambda g: YB - (YB - YT) * g / 100
    ga = lambda l: 100 - 1.0 * l - 0.055 * max(0, l - 8) ** 2          # flat out: wear speeds up
    gb = lambda l: 97 - 0.55 * l                                      # backs off a touch: slower, steady
    path = lambda f: "M" + " L".join(f"{gx(l):.1f} {gy(max(5, f(l))):.1f}" for l in [i * 0.5 for i in range(2 * laps + 1)])
    ca = p.get(s["a"].get("color", "c4"), p["c4"])
    cb = p.get(s["b"].get("color", "c1"), p["c1"])
    axes = (f'<line x1="{X0}" y1="{YB}" x2="{X1 + 20}" y2="{YB}" stroke="rgba(244,242,238,.4)" stroke-width="2"/>'
            f'<line x1="{X0}" y1="{YB}" x2="{X0}" y2="{YT - 30}" stroke="rgba(244,242,238,.4)" stroke-width="2"/>'
            f'<text x="{X0 - 24}" y="{YT + 8}" fill="#9AA0A6" font-family="Inter" font-weight="700" font-size="22" text-anchor="end">MORE</text>'
            f'<text x="{X0 - 24}" y="{YB}" fill="#9AA0A6" font-family="Inter" font-weight="700" font-size="22" text-anchor="end">LESS</text>'
            f'<text x="{X0 - 70}" y="{(YT + YB) / 2:.0f}" fill="#C9CCD1" font-family="Inter" font-weight="700" font-size="24" letter-spacing="4" '
            f'text-anchor="middle" transform="rotate(-90 {X0 - 70} {(YT + YB) / 2:.0f})">TYRE GRIP</text>'
            f'<text x="{X1}" y="{YB + 50}" fill="#C9CCD1" font-family="Inter" font-weight="700" font-size="24" letter-spacing="4" text-anchor="end">LAPS →</text>')
    lines = _line(f"{gid}la", path(ga), ca, 7) + _line(f"{gid}lb", path(gb), cb, 7)
    mk, mlab = "", ""
    if s.get("mark"):
        m = s["mark"]
        x = gx(m["lap"])
        mk = (f'<line id="{gid}M" x1="{x:.0f}" y1="{YT - 20}" x2="{x:.0f}" y2="{YB}" stroke="#F4F2EE" stroke-width="2.5" stroke-dasharray="10 8" opacity="0"/>'
              f'<circle id="{gid}da" cx="{x:.0f}" cy="{gy(ga(m["lap"])):.0f}" r="14" fill="{ca}" opacity="0"/>'
              f'<circle id="{gid}db" cx="{x:.0f}" cy="{gy(gb(m["lap"])):.0f}" r="14" fill="{cb}" opacity="0"/>')
        mlab = (f'<div id="{gid}ML" style="position:absolute;left:{x - 200:.0f}px;width:400px;top:{YT - 72}px;text-align:center;opacity:0;'
                f'font-weight:700;font-size:24px;letter-spacing:.18em;text-transform:uppercase;color:#F4F2EE">{esc(m.get("t", ""))}</div>'
                f'<div id="{gid}Ma" style="position:absolute;left:{x + 30:.0f}px;top:{gy(ga(m["lap"])) - 22:.0f}px;opacity:0;white-space:nowrap;'
                f'font-weight:800;font-size:30px;color:{ca}">{esc(m.get("a", "Worn out"))}</div>'
                f'<div id="{gid}Mb" style="position:absolute;left:{x + 30:.0f}px;top:{gy(gb(m["lap"])) - 64:.0f}px;opacity:0;white-space:nowrap;'
                f'font-weight:800;font-size:30px;color:{cb}">{esc(m.get("b", "Still has grip"))}</div>')
    legend = "".join(f'<div id="{gid}L{k}" style="position:absolute;left:{X0 + 50}px;width:600px;top:{YB - 190 + k * 82}px;opacity:0">'
                     f'<div style="font-family:\'Inter Display\';font-weight:800;font-size:40px;color:{cl}">{esc(d["t"])}</div>'
                     f'<div style="font-weight:600;font-size:20px;letter-spacing:.16em;text-transform:uppercase;color:#C9CCD1;margin-top:2px">'
                     f'{esc(d.get("sub", ""))}</div></div>' for k, (d, cl) in enumerate(((s["a"], ca), (s["b"], cb))))
    total = ""
    if s.get("total"):
        tt = s["total"]
        rows = ""
        for k, (key, cl, w, d) in enumerate((("a", ca, 1180, s["a"]), ("b", p["accent"], 1080, s["b"]))):
            rows += (f'<div style="position:absolute;left:300px;top:{430 + k * 170}px;width:1400px">'
                     f'<div style="font-family:\'Inter Display\';font-weight:800;font-size:36px;color:{cl};margin-bottom:12px">{esc(d["t"])}</div>'
                     f'<div id="{gid}tb{k}" style="height:58px;width:{w}px;border-radius:14px;background:{cl};transform-origin:0 50%;transform:scaleX(0)"></div>'
                     f'<div id="{gid}tt{k}" style="position:absolute;left:{w + 30}px;top:60px;opacity:0;white-space:nowrap;'
                     f'font-family:\'Inter Display\';font-weight:900;font-size:44px;color:{cl}">{esc(tt.get(key, ""))}</div></div>')
        total = (f'<div id="{gid}TT" style="position:absolute;inset:0;opacity:0">'
                 f'<div style="position:absolute;left:0;right:0;top:300px;text-align:center;font-weight:600;font-size:28px;letter-spacing:.3em;'
                 f'text-transform:uppercase;color:#C9CCD1">{esc(tt.get("title", "Total race time"))}</div>{rows}</div>')
    title = (f'<div id="{gid}T" style="position:absolute;left:0;right:0;top:96px;text-align:center;font-weight:600;font-size:30px;'
             f'letter-spacing:.3em;text-transform:uppercase;color:#C9CCD1;opacity:0">{esc(s.get("title", "SAME CAR, TWO DRIVERS"))}</div>')
    c.add(gid, t0, t1, c.stage() + f'<div id="{gid}CH">' + _svg(axes + lines + mk) + legend + mlab + '</div>' + total + title,
          z=10, cls="page")
    c.rise(f"#{gid}T", t0, 0.5, 10, 0.05)
    c.tw(f'tl.fromTo("#{gid}CH svg line:not(#{gid}M), #{gid}CH svg text",{{opacity:0}},{{opacity:1,duration:0.5}},{t0 + 0.1:.3f});')
    ta = _at(c, s["a"].get("at", 0.5), t0)
    c.rise(f"#{gid}L0", ta, 0.5, 12)
    c.draw(f"#{gid}la", ta + 0.2, s["a"].get("draw", 2.2), 1)
    tb = _at(c, s["b"].get("at", ta - t0 + 2.0), t0)
    c.rise(f"#{gid}L1", tb, 0.5, 12)
    c.draw(f"#{gid}lb", tb + 0.2, s["b"].get("draw", 2.2), 1)
    if s.get("mark"):
        tm = _at(c, s["mark"]["at"], t0)
        c.tw(f'tl.to("#{gid}M",{{opacity:1,duration:0.4}},{tm:.3f});')
        c.rise(f"#{gid}ML", tm, 0.4, 10)
        for k in "ab":
            c.tw(f'tl.fromTo("#{gid}d{k}",{{opacity:0,scale:0.3,transformOrigin:"50% 50%"}},{{opacity:1,scale:1,duration:0.4,ease:"back.out(2)"}},'
                 f'{tm + (0.3 if k == "a" else 1.2):.3f});')
            c.rise(f"#{gid}M{k}", tm + (0.4 if k == "a" else 1.3), 0.4, 10)
    if s.get("total"):
        tt = _at(c, s["total"]["at"], t0)
        c.tw(f'tl.to("#{gid}CH",{{opacity:0.08,duration:0.5}},{tt:.3f});')
        c.tw(f'tl.to("#{gid}TT",{{opacity:1,duration:0.4}},{tt + 0.2:.3f});')
        for k in range(2):
            c.tw(f'tl.to("#{gid}tb{k}",{{scaleX:1,duration:0.9,ease:"power3.out"}},{tt + 0.4 + 0.5 * k:.3f});')
            c.rise(f"#{gid}tt{k}", tt + 1.2 + 0.5 * k, 0.4, 10)
