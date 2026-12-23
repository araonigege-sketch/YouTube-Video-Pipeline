"""Reusable story devices for Football Telly scenes (all take the composition `c` and the shot `sh`):

  photo()     a taped polaroid cut-out of a real person, place or event (owner's treatment), with a caption strip
  news()      a boxed news card for lines that report or quote an outlet (Reuters, Il Foglio, Deloitte, FIGC…)
  bars()      a pencil-drawn bar chart: bars grow, the pencil writes each value (CineCode dataviz grammar)
  badge()     a logo on a small paper card
  cue()       a sound on a key highlight (use sparingly)

Photos: Creative Commons / licensed only, credited per episode (projects/<slug>/media/credits.json).
"""
from __future__ import annotations

import html as _html
from functools import lru_cache
from pathlib import Path

from channels.paper_explainer import props as p
from channels.paper_explainer import sets as X

INK, INK2, CREAM, MUSTARD, MONEY, BRICK, SKY = p.INK, p.INK2, p.CREAM, p.MUSTARD, p.MONEY, p.BRICK, p.SKY
CREDITS: dict = {}     # photo key -> source record, collected for the description


FACE_MODEL = Path.home() / ".cache/paper_explainer/face_detection_yunet_2023mar.onnx"
FACE_URL = "https://huggingface.co/opencv/face_detection_yunet/resolve/main/face_detection_yunet_2023mar.onnx"
HEADROOM = 0.10      # owner 2026-12-18: heads never cut off; the top of the head sits this far below the window's top edge
FRAMING: dict = {}   # photo key -> framing record (crop box, headroom achieved), for the build check


def faces(path) -> list[tuple[float, float, float, float]]:
    return list(_faces(str(path), Path(path).stat().st_mtime))


@lru_cache(maxsize=None)
def _faces(path, mtime) -> tuple:
    """Faces in a photo as (x, y, w, h) boxes in source pixels (OpenCV YuNet; brow-to-chin boxes)."""
    import cv2
    import numpy as np
    if not FACE_MODEL.exists():
        import urllib.request
        FACE_MODEL.parent.mkdir(parents=True, exist_ok=True)
        urllib.request.urlretrieve(FACE_URL, FACE_MODEL)
    im = cv2.imdecode(np.fromfile(str(path), np.uint8), cv2.IMREAD_COLOR)
    H, W = im.shape[:2]
    k = min(1.0, 1600 / max(H, W))
    small = cv2.resize(im, (int(W * k), int(H * k))) if k < 1 else im
    cv2.setLogLevel(0) if hasattr(cv2, "setLogLevel") else None
    det = cv2.FaceDetectorYN.create(str(FACE_MODEL), "", (small.shape[1], small.shape[0]), 0.75, 0.3, 50)
    _, found = det.detect(small)
    out = [tuple(float(v) / k for v in f[:4]) for f in (found if found is not None else [])]
    if out:                                    # keep the main faces (drop small background faces)
        big = max(f[3] for f in out)
        out = [f for f in out if f[3] >= 0.45 * big]
    return tuple(out)


def frame(path, aspect: float, faces_=None, head=None, pick=None, frac=None):
    """Crop box (x0, y0, x1, y1) of `aspect` (w/h) for a polaroid window. With people in the photo, the crop keeps
    every head whole with HEADROOM above it; `head` = (x, y) of the top of the head (source px) overrides detection."""
    from PIL import Image
    W, H = Image.open(path).size
    fs = faces(path) if faces_ is None else faces_
    others = []
    if pick is not None and fs:                # one person out of a group photo: faces counted left to right
        allf = sorted(fs)
        fs = [allf[pick]]
        others = [f for f in allf if f is not allf[pick]]
    cw = min(W, H * aspect)
    ch = cw / aspect
    if head is None and not fs:                # a place or an object: largest crop, a little above centre
        x0 = (W - cw) / 2
        y0 = (H - ch) * 0.4
        return (x0, y0, x0 + cw, y0 + ch), None
    if head is not None:                       # crown given by hand; face size from detection when there is one
        fh = max((f[3] for f in fs), default=ch * 0.25)
        cx, top = head[0], head[1]
        x0f, x1f = cx - fh / 2, cx + fh / 2
    else:
        x0f = min(f[0] for f in fs); x1f = max(f[0] + f[2] for f in fs)
        fh = max(f[3] for f in fs)
        top = min(f[1] - 0.35 * f[3] for f in fs)          # YuNet box (hairline→chin) → crown, allowing for hair
        cx = (x0f + x1f) / 2
    # zoom in when faces are tiny in a wide shot, but never so far that a face fills the window
    ch = min(ch, max(fh / (frac or (0.40 if pick is not None else 0.16)), (x1f - x0f + 2 * fh) / aspect if fs else 0)) if fs else ch
    ch = max(ch, min(fh / 0.42, H, W / aspect))
    # headroom: the crown sits HEADROOM·ch below the top edge; zoom in further if the photo has no room above
    if top - HEADROOM * ch < 0:
        ch = max(min(ch, top / HEADROOM) if top > 0 else ch, min(fh / 0.5, ch))
    cw = ch * aspect
    y0 = min(max(top - HEADROOM * ch, 0), H - ch)
    x0 = cx - cw / 2
    if others:                                 # keep neighbours' heads out of the window (never half a head at the edge)
        fx0, fx1 = fs[0][0], fs[0][0] + fs[0][2]
        lo = max([f[0] + f[2] * 1.15 for f in others if f[0] + f[2] / 2 < cx] + [-1e9])
        hi = min([f[0] - f[2] * 0.15 - cw for f in others if f[0] + f[2] / 2 > cx] + [1e9])
        lo, hi = max(lo, fx1 + fs[0][2] * 0.3 - cw), min(hi, fx0 - fs[0][2] * 0.3)    # the picked face stays well inside
        if lo <= hi:
            x0 = min(max(x0, lo), hi)
    x0 = min(max(x0, 0), W - cw)
    got = (top - y0) / ch
    return (x0, y0, x0 + cw, y0 + ch), round(got, 3)


def _photo_asset(c, path: Path, w: int, h: int, focus=None, head=None, pick=None, frac=None) -> str:
    """Crop the photo to the window (face-aware, with headroom), size it ~2× the display, copy into the build."""
    from PIL import Image
    path = Path(path)
    cache = path.parent / "_sized"
    cache.mkdir(exist_ok=True)
    if focus:                                                               # explicit object-position, as before
        iw, ih = Image.open(path).size
        fx, fy = (float(v.strip("%")) / 100 for v in str(focus).split())
        a = w / h
        cw = min(iw, ih * a); ch = cw / a
        box, got = ((iw - cw) * fx, (ih - ch) * fy, (iw - cw) * fx + cw, (ih - ch) * fy + ch), None
    else:
        box, got = frame(path, w / h, head=head, pick=pick, frac=frac)
    box = tuple(int(round(v)) for v in box)
    FRAMING[f"{path.stem} {w}x{h}"] = {"box": box, "headroom": got}
    out = cache / f"{path.stem}_{w}x{h}_{'-'.join(map(str, box))}.jpg"
    if not out.exists() or out.stat().st_mtime < path.stat().st_mtime:      # re-crop when the source photo changes
        im = Image.open(path).convert("RGB").crop(box)
        im.thumbnail((w * 2, h * 2), Image.LANCZOS)
        im.save(out, quality=90)
    return c.asset(out)


def _caption_size(text: str, w: int, size: float = 30) -> float:
    """Font size at which the caption stays on its card, measured in the real font (2026-12-23: a long caption ran off
    a 400 px card; placeholders had hidden it)."""
    from PIL import ImageFont
    font = ImageFont.truetype(next(Path(__file__).resolve().parents[2].glob("node_modules/@fontsource/nunito/files/nunito-latin-900-normal.woff2")).as_posix(), 100)
    em = font.getlength(text.upper()) / 100 + .06 * len(text)
    return round(min(size, (w - 40) / em), 1)


def photo(c, sh, t, path, caption, x, y, w=520, h=None, rot=-3, how="drop", focus=None, credit=None, out=None, head=None, pick=None, frac=None):
    """A polaroid: white frame, photo cropped to the window, caption in caps, a strip of tape.
    Cropping is face-aware: every head stays whole with headroom above it (owner 2026-12-18). `focus` ("50% 40%")
    forces a plain crop position instead; `head` = (x, y) source pixels of the crown overrides face detection;
    `pick` = which face (left to right) to frame in a group photo; `frac` = the face's share of the window height.
    (x, y) is the centre. how: drop (falls in and settles) | pop | fade | None (already there)."""
    i = c.uid("ph")
    if t <= sh.t0 + 0.02:
        how = None
    h = h or int(w * 0.72)
    src = _photo_asset(c, path, w, h, focus, head, pick, frac)
    sh.top.append(
        f'<div class="tx" style="left:{x}px;top:{y}px;transform:translate(-50%,-50%) rotate({rot}deg);">'
        f'<div id="{i}" class="polaroid" style="width:{w}px;">'
        f'<div class="tape"></div>'
        f'<div class="pwin" style="height:{h}px;"><img src="{src}"/></div>'
        f'<div class="pcap" style="font-size:{_caption_size(caption, w)}px;">{_html.escape(caption)}</div></div></div>')
    if how == "drop":
        # 2026-12-22: start fully above the frame wherever the photo sits (a fixed −900 left a low polaroid's
        # bottom edge peeking in at the top until it dropped)
        up = int(y + h / 2 + 260)
        c.tw(f'tl.set("#{i}",{{y:-{up},rotation:-8}},{sh.t0:.3f});'
             f'tl.fromTo("#{i}",{{y:-{up},rotation:-8}},{{y:0,rotation:0,duration:0.55,ease:"back.out(1.2)",immediateRender:false}},{t:.3f});')
    elif how == "pop":
        c.tw(f'tl.set("#{i}",{{scale:0,opacity:0}},{sh.t0:.3f});'
             f'tl.fromTo("#{i}",{{scale:0.6,opacity:0}},{{scale:1,opacity:1,duration:0.4,ease:"back.out(1.4)",immediateRender:false}},{t:.3f});')
    elif how == "fade":
        c.tw(f'tl.set("#{i}",{{opacity:0}},{sh.t0:.3f});tl.to("#{i}",{{opacity:1,duration:0.35}},{t:.3f});')
    if out is not None:
        c.tw(f'tl.to("#{i}",{{y:900,rotation:10,duration:0.45,ease:"power2.in"}},{out:.3f});')
    c.mark(t)
    if credit:
        CREDITS[Path(path).stem] = credit
    return i


def news(c, sh, t, outlet, headline, x=960, y=540, w=1000, date=None, logo=None, rot=-1.5, how="pop"):
    """A boxed news card: outlet masthead (logo or set type), date, headline in a serif-free bold, a rule."""
    i = c.uid("nw")
    mast = (f'<img class="nlogo" src="{logo}"/>' if logo else f'<span class="nout">{_html.escape(outlet)}</span>')
    sh.top.append(
        f'<div class="tx" style="left:{x}px;top:{y}px;transform:translate(-50%,-50%) rotate({rot}deg);">'
        f'<div id="{i}" class="newscard" style="width:{w}px;">'
        f'<div class="nhead">{mast}<span class="ndate">{_html.escape(date or "")}</span></div>'
        f'<div class="nline"></div><div class="ntext">{_html.escape(headline)}</div></div></div>')
    if t > sh.t0 + 0.02:
        c.tw(f'tl.set("#{i}",{{opacity:0,y:40}},{sh.t0:.3f});'
             f'tl.fromTo("#{i}",{{opacity:0,y:40}},{{opacity:1,y:0,duration:0.4,ease:"power2.out",immediateRender:false}},{t:.3f});')
        c.mark(t)
    return i


def badge(c, sh, t, path, x, y, h=120, card=True, how="pop", pad=22):
    from channels.paper_explainer.sets import _aspect
    w = h * _aspect(path)
    body = (f'<rect x="{-w / 2 - pad}" y="{-h / 2 - pad}" width="{w + 2 * pad}" height="{h + 2 * pad}" rx="18" fill="{X.WHITE}" {p.S} stroke-width="5"/>'
            if card else "") + X.logo(path, 0, 0, h)
    return c.item(sh, body, x, y, 1, t, how)


def bars(c, sh, t, items, x0=360, base=880, bw=220, gap=120, hmax=560, vmax=None, unit="", write=True, labels_y=None,
         dur=0.6, stagger=0.5):
    """Pencil bar chart. items = [(label, value, colour, logo_path_or_None, at_time_or_None, text_or_None)].
    Bars grow from the baseline at their time; the pencil writes the value above each."""
    vmax = vmax or max(v for _, v, *_ in items)
    sh.add(f'<line x1="{x0 - 60}" y1="{base}" x2="{x0 + len(items) * (bw + gap)}" y2="{base}" {p.S} stroke-width="6"/>')
    ids = []
    for k, it in enumerate(items):
        label, v, col = it[0], it[1], it[2]
        lg = it[3] if len(it) > 3 else None
        tk = it[4] if len(it) > 4 and it[4] is not None else t + k * stagger
        txt = it[5] if len(it) > 5 and it[5] else f"{v:g}{unit}"
        x = x0 + k * (bw + gap)
        hgt = max(6, hmax * v / vmax)
        i = c.uid("bar")
        sh.add(f'<g transform="translate({x + bw / 2} {base})"><g id="{i}" transform="scale(1 0.001)">'
               f'<rect x="{-bw / 2}" y="{-hgt}" width="{bw}" height="{hgt}" rx="6" fill="{col}" {p.S}/></g></g>')
        if tk > sh.t0 + 0.02:
            c.tw(f'tl.set("#{i}",{{attr:{{transform:"scale(1 0.001)"}}}},{sh.t0:.3f});'
                 f'tl.fromTo("#{i}",{{attr:{{transform:"scale(1 0.001)"}}}},{{attr:{{transform:"scale(1 1)"}},duration:{dur},ease:"power2.out",immediateRender:false}},{tk:.3f});')
            c.mark(tk)
        else:
            c.tw(f'tl.set("#{i}",{{attr:{{transform:"scale(1 1)"}}}},{sh.t0:.3f});')
        if lg:
            c.item(sh, X.logo(lg, 0, 0, 78), x + bw / 2, base + 70, 1, tk, "pop")
        else:
            c.text(sh, tk, label, x + bw / 2, (labels_y or base + 52), 38, style="plain")
        if write:
            c.handwrite(sh, tk + dur * 0.6, txt, x + bw / 2, base - hgt - 26, 72, INK, anchor="middle", d=0.5, sfx=None)
        ids.append(i)
    return ids


def cue(c, t, name="pop"):
    c.sfx_at(t, name)


CSS = """
.polaroid { background:#FFFDF7; padding:16px 16px 0; box-shadow: 10px 12px 0 rgba(22,90,92,.18), 0 2px 0 rgba(0,0,0,.08);
  border:3px solid #165A5C; border-radius:4px; position:relative; }
.polaroid .pwin { overflow:hidden; border:3px solid #165A5C; background:#ddd; }
.polaroid .pwin img { width:100%; height:100%; object-fit:cover; filter:saturate(.92) sepia(.08) contrast(1.02); display:block; }
.polaroid .pcap { font-family:Nunito; font-weight:900; text-transform:uppercase; letter-spacing:.06em; color:#165A5C;
  text-align:center; font-size:30px; padding:14px 8px 16px; }
.polaroid .tape { position:absolute; left:50%; top:-22px; width:150px; height:42px; transform:translateX(-50%) rotate(-3deg);
  background:rgba(214,190,140,.85); border:2px solid rgba(22,90,92,.25); }
.newscard { white-space:normal; background:#FFFDF7; border:5px solid #165A5C; border-radius:14px; padding:26px 34px 30px;
  box-shadow: 10px 12px 0 rgba(22,90,92,.18); font-family:Nunito; color:#165A5C; }
.newscard .nhead { display:flex; justify-content:space-between; align-items:center; }
.newscard .nout { font-weight:900; font-size:40px; letter-spacing:.04em; }
.newscard .nlogo { height:54px; }
.newscard .ndate { font-weight:800; font-size:26px; color:#3E7F80; text-transform:uppercase; letter-spacing:.08em; }
.newscard .nline { height:5px; background:#165A5C; margin:16px 0 18px; border-radius:3px; }
.newscard .ntext { font-weight:900; font-size:46px; line-height:1.15; }
"""
