"""Frame QA for a Paper Explainer build (owner rules, 2026-12-16): run before every render.

  python -m channels.paper_explainer.qa <project_dir> [--shots 10-40]

For the last frame of every shot it checks, from the real rendered page:
  OFF-SCREEN   a character, item, label, photo, card or line of writing partly outside the frame
  OUT-OF-PLACE pencil writing that crosses the edge of a card, photo, label or character instead of sitting
               inside it or clear of it
  CONTRAST     pencil writing (or a label with no background) the background swallows: more than a third of
               the pixels behind it are within 2:1 contrast of the ink
Writes work/qa/report.txt and work/qa/flags.jpg (a crop of every flag, outlined in red).
"""
from __future__ import annotations

import json
import re
import subprocess
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
FW, FH = 1920, 1080


def _lum(rgb):
    c = np.asarray(rgb, dtype=np.float64) / 255.0
    c = np.where(c <= 0.03928, c / 12.92, ((c + 0.055) / 1.055) ** 2.4)
    return 0.2126 * c[..., 0] + 0.7152 * c[..., 1] + 0.0722 * c[..., 2]


def _rgb(s):
    s = (s or "").strip()
    if s.startswith("#") and len(s) == 7:
        return [int(s[k:k + 2], 16) for k in (1, 3, 5)]
    m = re.findall(r"[\d.]+", s)
    return [float(v) for v in m[:3]] if len(m) >= 3 else [0, 0, 0]


def _vis_frac(b):
    w, h = b["x1"] - b["x0"], b["y1"] - b["y0"]
    ix = max(0, min(b["x1"], FW) - max(b["x0"], 0))
    iy = max(0, min(b["y1"], FH) - max(b["y0"], 0))
    return (ix * iy) / max(1, w * h)


def _overlap(a, b):
    ix = max(0, min(a["x1"], b["x1"]) - max(a["x0"], b["x0"]))
    iy = max(0, min(a["y1"], b["y1"]) - max(a["y0"], b["y0"]))
    return ix * iy


def early_entrances(html: str):
    """Items that sit in their start state on screen before their entrance (a stamp at 2.4× size, a slide
    parked inside the frame): every entrance whose start state is not scale 0 must be hidden until its time.
    Checked on the page itself, so it holds for every frame, not only the sampled ones."""
    hidden = set(re.findall(r'tl\.set\("#(\w+)",\{opacity:0\}', html))
    hidden |= set(re.findall(r'id="(\w+)" data-rest="1"', html))        # meant to be seen in its start state (a level that later moves)
    bad = []
    for m in re.finditer(r'tl\.set\("#(\w+)",\{attr:\{transform:"([^"]*)"\}\},([\d.]+)\);'
                         r'tl\.fromTo\("#\1",[^;]*?immediateRender:false\},([\d.]+)\)', html):
        i, frm, t0, t = m.group(1), m.group(2), float(m.group(3)), float(m.group(4))
        mv = re.match(r"translate\(([-\d.]+) ([-\d.]+)\)", frm)
        parked = mv and (float(mv.group(1)) >= 2100 or float(mv.group(2)) >= 1250)    # waits beyond the frame (the pencil)
        flat = re.search(r"scale\(1 0\.001\)", frm)        # a chart bar squashed onto its baseline: hidden
        if t - t0 > 0.1 and "scale(0.001)" not in frm and not flat and i not in hidden and not parked:
            bad.append((i, t0, t))
    return bad


from channels.paper_explainer.compose import read_time  # noqa: E402
import html as html_mod  # noqa: E402


def rushed_writings(html: str, shots: list, slack: float = 0.05):
    """Pencil writings that finish less than `need` seconds before their scene cuts away, so there is no time to
    read them (2026-12-21, Joe's faster read: a writing timed to a word can now end right on the cut)."""
    spans, k = [], 0
    while k < len(shots):
        j = k
        while j + 1 < len(shots) and shots[j + 1]["scene"] == shots[k]["scene"]:
            j += 1
        spans.append((shots[k]["_t"], shots[j]["_t1"], shots[k]["scene"]))
        k = j + 1
    bad = []
    for m in re.finditer(r'tl\.fromTo\("#(hw\d+)r",\{attr:\{width:0\}\},\{attr:\{width:[\d.]+\},duration:([\d.]+),[^;]*?\},([\d.]+)\)', html):
        i, d, t = m.group(1), float(m.group(2)), float(m.group(3))
        tm = re.search(rf'<text id="{i}"[^>]*>([^<]*)<', html)
        need = read_time(html_mod.unescape(tm.group(1)) if tm else "x" * 20) - slack
        for a, b, scene in spans:
            if a - 0.02 <= t < b - 0.02:
                if b - (t + d) < need:
                    bad.append((i, scene, t + d, b))
                break
    return bad


def late_entrances(html: str, shots: list, margin: float = 0.25):
    """Items whose entrance comes at or after the end of their scene, so they never show or only flash
    (2026-12-21: a faster narrator shortens every shot while scene offsets like `t0 + 1.2` stay fixed).
    The scene is the run of consecutive shots with the same scene name; its start is where the item is set up."""
    spans, k = [], 0
    while k < len(shots):
        j = k
        while j + 1 < len(shots) and shots[j + 1]["scene"] == shots[k]["scene"]:
            j += 1
        spans.append((shots[k]["_t"], shots[j]["_t1"], shots[k]["scene"]))
        k = j + 1
    pats = (r'tl\.set\("#([\w-]+)",\{attr:\{transform:"[^"]*"\}\},([\d.]+)\);tl\.fromTo\("#\1",[^;]*?immediateRender:false\},([\d.]+)\)',
            r'tl\.set\("#([\w-]+)",\{opacity:0\},([\d.]+)\);tl\.set\("#\1",\{opacity:1\},([\d.]+)\)')
    bad, seen = [], set()
    for pat in pats:
        for m in re.finditer(pat, html):
            i, t0, t = m.group(1), float(m.group(2)), float(m.group(3))
            sp = next((x for x in spans if x[0] - 0.02 <= t0 < x[1] - 0.02), None)
            if sp and t > sp[1] - margin and (i, t) not in seen:
                seen.add((i, t))
                bad.append((i, sp[2], t, sp[1]))
    return bad


def pencil_overlaps(html: str):
    """Two pencils on screen at once in the same shot (2026-12-21, ep. 5 shot 261: three words written 0.6 s apart).
    A pencil comes in 0.42 s before its writing and has left 0.6 s after it ends."""
    import bisect
    clips = [(m.start(), m.group(1)) for m in re.finditer(r'<(?:div|g|svg)[^>]*\bid="(s\d+)"', html)]
    cpos = [c[0] for c in clips]
    ent = {m.group(1): float(m.group(2)) for m in re.finditer(
        r'tl\.fromTo\("#([\w-]+)",\{attr:\{transform:"translate\(2300 1300\)"\}\},\{attr:\{transform:"translate\([-\d.]+ [-\d.]+\)"\},duration:0\.42[^;]*?\},([\d.]+)\)', html)}
    ext = {m.group(1): float(m.group(2)) + 0.45 for m in re.finditer(
        r'tl\.fromTo\("#([\w-]+)",\{attr:\{transform:"translate\([-\d.]+ [-\d.]+\)"\}\},\{attr:\{transform:"translate\(2300 1300\)"\},duration:0\.45[^;]*?\},([\d.]+)\)', html)}
    by = {}
    for k in ent:
        if k in ext and cpos:
            c = clips[max(0, bisect.bisect(cpos, html.find(f'id="{k}"')) - 1)][1]
            by.setdefault(c, []).append((ent[k], ext[k], k))
    bad = []
    for c, iv in by.items():
        iv.sort()
        bad += [(c, a[2], b[2], b[0]) for a, b in zip(iv, iv[1:]) if b[0] < a[1] - 0.05]
    return bad


def run(P: Path, shot_range=None, log=print, tag=""):
    from channels.paper_explainer.compose import Plan
    P = Path(P)
    pl = Plan(P)
    build = P / "build"
    out = P / "work" / ("qa" + tag)          # outside build/: the renderer packages all of build/ (2 GB cap)
    out.mkdir(parents=True, exist_ok=True)
    samples = []
    for k, s in enumerate(pl.shots):
        if shot_range and not (shot_range[0] <= k <= shot_range[1]):
            continue
        # two looks at the end of each shot: things still moving (entering, leaving) are not "parked" off-screen
        samples.append({"k": f"{k}a", "t": round(s["_t1"] - 0.45, 3), "clip": f"s{k}", "scene": s["scene"]})
        samples.append({"k": f"{k}b", "t": round(s["_t1"] - 0.12, 3), "clip": f"s{k}", "scene": s["scene"]})
    (out / "samples.json").write_text(json.dumps(samples))
    subprocess.run(["node", str(HERE / "qa.cjs"), str(build), str(out), str(out / "samples.json")], check=True,
                   cwd=str(HERE.parent.parent))
    boxes = json.loads((out / "boxes.json").read_text())
    scene_of = {int(s["k"][:-1]): s["scene"] for s in samples}
    earlier = {r["k"][:-1]: {(b["kind"], b["id"]): b for b in r["found"]} for r in boxes if r["k"].endswith("a")}
    flags = []
    for rep in boxes:
        if not rep["k"].endswith("b"):
            continue
        k, found = int(rep["k"][:-1]), rep["found"]
        before = earlier.get(rep["k"][:-1], {})
        bg = np.asarray(Image.open(out / f"bg_{k}b.png").convert("RGB"))
        for b in [x for x in found if x["kind"] == "cover" and x["frac"] > 0.08]:      # owner 2026-12-24
            flags.append((k, "FACE COVERED", b, f"{b['by']} {b['text'] or b['id']!r} hides {b['frac']:.0%} of a face"))
        found = [x for x in found if x["kind"] != "cover"]
        for b in found:
            area = (b["x1"] - b["x0"]) * (b["y1"] - b["y0"])
            if b.get("bleed") or b["kind"] == "item" and (area > 0.55 * FW * FH or b["x1"] - b["x0"] > 1750):
                continue                                   # backgrounds, maps, strips and marked bleeds fill the frame on purpose
            zf = max((pl.shots[k].get(q) or [0, 0, 1])[2] if len(pl.shots[k].get(q) or []) > 2 else 1 for q in ("frame", "to"))
            if zf >= 1.2 and b["kind"] in ("item", "character"):
                continue                                   # a framed medium / close shot crops the set on purpose
            if (b["kind"] == "character" and b["y1"] - b["y0"] > 0.45 * FH and b["y0"] >= -5
                    and b["x0"] >= -5 and b["x1"] <= FW + 5):
                continue                                   # a close-up framed at the waist (cut only by the bottom edge)
            p0 = before.get((b["kind"], b["id"]))
            if p0 is None or max(abs(p0[q] - b[q]) for q in ("x0", "y0", "x1", "y1")) > 8:
                continue                                   # still moving: entering or leaving, not parked off-screen
            f = _vis_frac(b)
            if 0.03 < f < 0.93:
                flags.append((k, "OFF-SCREEN", b, f"{b['kind']} {b.get('text', b['id'])!r} only {f:.0%} in frame"))
        for b in [x for x in found if x["kind"] == "writing"]:
            for o in found:
                if o is b or o["kind"] == "writing" or o["kind"] == "item" and (o["x1"] - o["x0"]) * (o["y1"] - o["y0"]) > 0.55 * FW * FH:
                    continue
                ov = _overlap(b, o) / max(1, (b["x1"] - b["x0"]) * (b["y1"] - b["y0"]))
                if 0.12 < ov < 0.9:
                    flags.append((k, "OUT-OF-PLACE", b, f"writing {b['text']!r} crosses the edge of a {o['kind']} ({ov:.0%} inside)"))
                    break
        for b in [x for x in found if x["kind"] == "writing" or (x["kind"] == "label" and x.get("plain"))]:
            x0, y0 = int(max(0, b["x0"])), int(max(0, b["y0"]))
            x1, y1 = int(min(FW, b["x1"])), int(min(FH, b["y1"]))
            if x1 - x0 < 6 or y1 - y0 < 6:
                continue
            patch = bg[y0:y1, x0:x1].reshape(-1, 3)
            lt = _lum(_rgb(b.get("color")))
            lb = _lum(patch)
            ratio = (np.maximum(lt, lb) + 0.05) / (np.minimum(lt, lb) + 0.05)
            weak = float((ratio < 2.0).mean())
            if weak > 0.33:
                flags.append((k, "CONTRAST", b, f"{b['kind']} {b.get('text')!r} in {b.get('color')}: {weak:.0%} of its background too close in tone"))
    html = (build / "index.html").read_text()
    early = early_entrances(html)
    late = late_entrances(html, pl.shots)
    pens = pencil_overlaps(html)
    rushed = rushed_writings(html, pl.shots)
    # report
    lines = [f"QA {P.name}: {len(samples)} shots checked, {len(flags) + len(early) + len(late) + len(pens) + len(rushed)} flags"]
    for i, scene, done, end in rushed:
        lines.append(f"  item {i:6s} t={done:7.2f}  RUSHED       writing complete only {end - done:.2f}s before {scene!r} cuts away at {end:.2f}")
    for c, a, b, t in pens:
        lines.append(f"  clip {c:5s}  t={t:7.2f}  PENCILS      two pencils at once ({a}, {b}): space the writings ≥ d + 1.05 s apart")
    for i, t0, t in early:
        lines.append(f"  item {i:6s} t={t0:7.2f}  EARLY        visible in its start state {t - t0:.1f}s before its entrance at {t:.2f}")
    for i, scene, t, end in late:
        lines.append(f"  item {i:6s} t={t:7.2f}  LATE         enters {end - t:+.2f}s before its scene {scene!r} ends at {end:.2f}")
    for k, kind, b, msg in flags:
        lines.append(f"  shot {k:3d} {scene_of[k]:24s} t={pl.shots[k]['_t1'] - 0.12:7.2f}  {kind:12s} {msg}")
    (out / "report.txt").write_text("\n".join(lines) + "\n")
    log("\n".join(lines))
    if flags:
        crops = []
        font = ImageFont.load_default()
        for k, kind, b, msg in flags[:60]:
            im = Image.open(out / f"f_{k}b.png").convert("RGB")
            d = ImageDraw.Draw(im)
            d.rectangle([b["x0"], b["y0"], b["x1"], b["y1"]], outline=(230, 30, 30), width=6)
            im = im.resize((480, 270))
            ImageDraw.Draw(im).text((6, 4), f"{k} {kind}", fill=(230, 30, 30), font=font)
            crops.append(im)
        cols = 4
        rows = (len(crops) + cols - 1) // cols
        S = Image.new("RGB", (cols * 484, rows * 274), "white")
        for n, im in enumerate(crops):
            S.paste(im, ((n % cols) * 484, (n // cols) * 274))
        S.save(out / "flags.jpg", quality=85)
    return flags + [(None, "EARLY", None, i) for i, _, _ in early] + [(None, "LATE", None, i) for i, *_ in late] \
        + [(None, "PENCILS", None, a) for _, a, _, _ in pens] + [(None, "RUSHED", None, i) for i, *_ in rushed]


if __name__ == "__main__":
    a = sys.argv[1:]
    rng = None
    if "--shots" in a:
        lo, hi = a[a.index("--shots") + 1].split("-")
        rng = (int(lo), int(hi))
    sys.path.insert(0, str(HERE.parent.parent))
    run(Path(a[0]), rng, tag=f"_{rng[0]}" if rng else "")   # ranges run side by side, each in its own folder
