"""Investigation board: "who owns this ship?" (ep4 opening, and its callbacks later in the episode).

Grammar adapted from Lemo-Opuscar's Visual Investigation style (github.com/lemomo-ai/lemo-opuscar; its docs may be
followed to make our own films, commercial included, no credit needed): a near-black desk, greyscale evidence frames
with short mono source tags, one red accent that only ever points (circles, links, the answer), elements cut in
with a brief white flash, only drawn things move progressively (circles, links), hard-edged panels, few words.

Called as an illustration page:  {at: ..., page: illus, name: p_case, centre: {...}, items: [...], owner: {...}}
  centre: {src: archive/ship.jpg, tag: "VESSEL · AT SEA", q: "WHO OWNS IT?", origin: "50% 50%"}
  items:  [{src, tag, a: "<phrase>", pos: tl|tr|bl|br, origin, hl: [x, y, w, h]}]   hl = 0–1 box to ring in red
  owner:  {a: "<phrase>", tag: "OWNER", ans: "ATHENS", ans_a: "<phrase>", from: 3}  from = item whose link carries it
  known:  true on a callback: everything is on the board from the start, the answer already filled.
"""
from __future__ import annotations

from pathlib import Path

from .typo import esc

ROOT = Path(__file__).resolve().parents[2]
MONO = {400: ROOT / "node_modules/@fontsource/ibm-plex-mono/files/ibm-plex-mono-latin-400-normal.woff2",
        600: ROOT / "node_modules/@fontsource/ibm-plex-mono/files/ibm-plex-mono-latin-600-normal.woff2"}
RED = "#FF4A2E"
# panel boxes (x, y, w, h) on the 1920x1080 frame
BOX = {"c": (600, 300, 720, 405), "tl": (90, 110, 420, 262), "tr": (1410, 110, 420, 262),
       "bl": (90, 640, 420, 262), "br": (1410, 640, 420, 262)}
OWNER = (760, 800, 400, 108)


def fonts() -> dict:
    return {f"plexmono-{w}.woff2": p for w, p in MONO.items()}


def css() -> str:
    faces = "".join(f'@font-face{{font-family:"Plex Mono";src:url(assets/fonts/plexmono-{w}.woff2);font-weight:{w};}}'
                    for w in MONO)
    return faces + f"""
.cs-desk{{position:absolute;inset:0;background:radial-gradient(ellipse at 50% 45%,#15171B 0%,#0B0C0E 70%)}}
.cs-panel{{position:absolute;overflow:hidden;background:#141619;outline:1px solid #2E3238}}
.cs-panel img{{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;filter:grayscale(1) contrast(1.22) brightness(.94)}}
.cs-flash{{position:absolute;inset:0;background:#fff;opacity:0}}
.cs-tag{{position:absolute;font-family:"Plex Mono",monospace;font-weight:600;font-size:21px;letter-spacing:.08em;color:#ECEAE4;
  display:flex;align-items:center;gap:10px;white-space:nowrap}}
.cs-tag i{{display:inline-block;width:7px;height:15px;background:{RED}}}
.cs-q{{position:absolute;font-family:"Inter Display";font-weight:800;font-size:58px;letter-spacing:.02em;color:#ECEAE4;
  text-align:center;width:720px;text-shadow:0 4px 30px rgba(0,0,0,.6)}}
.cs-owner{{position:absolute;border:2px dashed #4A4F57;background:#0F1113;display:flex;flex-direction:column;
  align-items:center;justify-content:center;gap:4px}}
.cs-owner .k{{font-family:"Plex Mono",monospace;font-weight:600;font-size:20px;letter-spacing:.14em;color:#8B9097}}
.cs-owner .v{{font-family:"Inter Display";font-weight:800;font-size:46px;letter-spacing:.06em;color:#ECEAE4}}
.cs-owner .ans{{position:absolute;inset:0;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:4px;
  background:#0F1113;border:3px solid {RED};opacity:0}}
.cs-owner .ans .v{{color:{RED}}}
.cs-svg{{position:absolute;inset:0;overflow:visible}}
"""


def _flash(c, sel, t):
    c.tw(f'tl.set("{sel}",{{opacity:1}},{t:.3f});tl.fromTo("{sel} .cs-flash",{{opacity:.85}},{{opacity:0,duration:0.14,ease:"none"}},{t:.3f});')


def p_case(c, s, t0, t1):
    gid = c.nid("cs")
    known = bool(s.get("known"))
    parts, svg = ['<div class="cs-desk"></div>'], []

    def panel(key, it, pid):
        x, y, w, h = BOX[key]
        src = c.asset(c.proj / "media" / it["src"])
        o = it.get("origin", "50% 50%")
        flt = f";filter:grayscale(1) contrast(1.22) brightness({it['bright']})" if it.get("bright") else ""   # lift a dark source
        if it.get("color"):          # a source whose colour is the evidence (a national flag) keeps it
            flt = ";filter:contrast(1.08) brightness(.92) saturate(.9)"
        parts.append(f'<div class="cs-panel" id="{pid}" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;opacity:0">'
                     f'<img src="{src}" style="object-position:{o};transform-origin:{o}{flt}"/><div class="cs-flash"></div></div>')
        parts.append(f'<div class="cs-tag" id="{pid}t" style="left:{x}px;top:{y - 36}px;opacity:0"><i></i>{esc(it["tag"])}</div>')
        if it.get("hl"):
            hx, hy, hw, hh = it["hl"]
            cx, cy, rx, ry = x + (hx + hw / 2) * w, y + (hy + hh / 2) * h, hw * w / 2 + 14, hh * h / 2 + 12
            svg.append(f'<ellipse id="{pid}h" cx="{cx:.0f}" cy="{cy:.0f}" rx="{rx:.0f}" ry="{ry:.0f}" fill="none" stroke="{RED}" '
                       f'stroke-width="3.5" pathLength="1" stroke-dasharray="1" stroke-dashoffset="1"/>')

    # centre: the ship, frozen and circled
    cen = s["centre"]
    panel("c", cen, f"{gid}c")
    x, y, w, h = BOX["c"]
    q = f'<div class="cs-q" id="{gid}q" style="left:{x}px;top:{y + h / 2 - 40:.0f}px;opacity:0">{esc(cen.get("q", ""))}</div>' if cen.get("q") else ""
    parts.append(q)
    svg.append(f'<rect id="{gid}cr" x="{x - 10}" y="{y - 10}" width="{w + 20}" height="{h + 20}" fill="none" stroke="{RED}" '
               f'stroke-width="3" pathLength="1" stroke-dasharray="1" stroke-dashoffset="1"/>')
    for k, it in enumerate(s.get("items", [])):
        panel(it["pos"], it, f"{gid}i{k}")
        # link: from the panel's inner corner to the centre panel's nearest corner (drawn with an attr tween)
        px, py, pw, ph = BOX[it["pos"]]
        ax = px + pw if it["pos"] in ("tl", "bl") else px
        ay = py + ph if it["pos"] in ("tl", "tr") else py
        bx = x - 10 if it["pos"] in ("tl", "bl") else x + w + 10
        by = y - 10 if it["pos"] in ("tl", "tr") else y + h + 10
        svg.append(f'<line id="{gid}l{k}" x1="{ax}" y1="{ay}" x2="{ax}" y2="{ay}" data-b="{bx},{by}" stroke="{RED}" stroke-width="2.4" '
                   f'stroke-dasharray="9 8" opacity=".9"/>')
    ow = s.get("owner")
    if ow:
        ox, oy, owd, oh = OWNER
        parts.append(f'<div class="cs-owner" id="{gid}o" style="left:{ox}px;top:{oy}px;width:{owd}px;height:{oh}px;opacity:0">'
                     f'<div class="k">{esc(ow.get("tag", "OWNER"))}</div><div class="v">?</div>'
                     f'<div class="ans"><div class="k">{esc(ow.get("tag", "OWNER"))}</div><div class="v">{esc(ow["ans"])}</div></div></div>')
        if ow.get("from") is not None:
            it = s["items"][ow["from"]]
            px, py, pw, ph = BOX[it["pos"]]
            ax, ay = (px, py + ph / 2) if it["pos"] in ("tr", "br") else (px + pw, py + ph / 2)
            bx, by = (ox + owd, oy + oh / 2) if it["pos"] in ("tr", "br") else (ox, oy + oh / 2)
            svg.append(f'<path id="{gid}m" d="M{ax:.0f},{ay:.0f} C{(ax + bx) / 2:.0f},{ay:.0f} {(ax + bx) / 2:.0f},{by:.0f} {bx:.0f},{by:.0f}" '
                       f'fill="none" stroke="{RED}" stroke-width="4" pathLength="1" stroke-dasharray="1" stroke-dashoffset="1"/>')
    parts.append(f'<svg class="cs-svg" viewBox="0 0 1920 1080" width="1920" height="1080">{"".join(svg)}</svg>')
    c.add(gid, t0, t1, "".join(parts), z=10, cls="page")

    def at(a, d=0.0):
        return t0 + d if known or a is None else max(t0, c.t(a, t0, 0.05))

    # centre ship: cut in, slow push, red frame drawn, question
    tc = t0 + 0.05
    _flash(c, f"#{gid}c", tc)
    c.tw(f'tl.fromTo("#{gid}c img",{{scale:1}},{{scale:1.05,duration:{t1 - t0:.3f},ease:"none"}},{t0:.3f});')
    c.tw(f'tl.set("#{gid}ct",{{opacity:1}},{tc + 0.15:.3f});')
    c.tw(f'tl.to("#{gid}cr",{{strokeDashoffset:0,duration:0.6,ease:"power3.out"}},{tc + 0.35:.3f});')
    if q:
        tq = at(cen.get("q_a"), 0.6) if cen.get("q_a") else tc + 0.7
        c.tw(f'tl.fromTo("#{gid}q",{{opacity:0}},{{opacity:1,duration:0.1}},{tq:.3f});')
        if s.get("items") and not known:
            c.tw(f'tl.to("#{gid}q",{{opacity:0,duration:0.25}},{at(s["items"][0]["a"]) - 0.05:.3f});')
    for k, it in enumerate(s.get("items", [])):
        ti = at(it["a"], 0.15 + 0.12 * k)
        _flash(c, f"#{gid}i{k}", ti)
        c.tw(f'tl.set("#{gid}i{k}t",{{opacity:1}},{ti + 0.1:.3f});')
        c.tw(f'tl.fromTo("#{gid}i{k} img",{{scale:1}},{{scale:1.06,duration:{max(1.0, t1 - ti):.3f},ease:"none"}},{ti:.3f});')
        c.tw(f'(function(){{const l=document.getElementById("{gid}l{k}"),b=l.dataset.b.split(",");'
             f'tl.to(l,{{attr:{{x2:+b[0],y2:+b[1]}},duration:0.55,ease:"power2.out"}},{ti + 0.25:.3f});}})();')
        if it.get("hl"):
            c.tw(f'tl.to("#{gid}i{k}h",{{strokeDashoffset:0,duration:0.5,ease:"power3.out"}},{ti + 0.45:.3f});')
    if ow:
        to = at(ow.get("a"), 0.2)
        c.tw(f'tl.fromTo("#{gid}o",{{opacity:0}},{{opacity:1,duration:0.1}},{to:.3f});')
        if ow.get("from") is not None:
            tm = at(ow.get("m_a"), 0.3) if ow.get("m_a") else to + 0.3
            c.tw(f'tl.to("#{gid}m",{{strokeDashoffset:0,duration:{0.01 if known else 0.9},ease:"power2.inOut"}},{tm:.3f});')
        ta = at(ow.get("ans_a"), 0.4)
        c.tw(f'tl.fromTo("#{gid}o .ans",{{opacity:0}},{{opacity:1,duration:0.08}},{ta:.3f});')
        c.tw(f'tl.fromTo("#{gid}o .ans .v",{{scale:1.18}},{{scale:1,duration:0.35,ease:"power3.out"}},{ta:.3f});')
