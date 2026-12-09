"""Satellite stills for the `sat` page: EOX Sentinel-2 cloudless tiles stitched into one image per zoom level.

Layer s2cloudless-2017_3857 is CC BY 4.0 (the 2018+ layers are non-commercial, so not for a monetised channel).
Credit on screen and in CREDITS.md: "Sentinel-2 cloudless 2017 by EOX IT Services GmbH (contains modified
Copernicus Sentinel data 2017), CC BY 4.0".

Each still is centred on the pin: pixel (w/2, h/2) of the image is the pin's position at that zoom.
  python -m channels.football_telly.sat <out.jpg> <lon> <lat> <zoom> <width> <height>
"""
from __future__ import annotations

import io
import math
import sys
import time
import urllib.request
from pathlib import Path

from PIL import Image

LAYER = "s2cloudless-2017_3857"
URL = "https://tiles.maps.eox.at/wmts/1.0.0/{layer}/default/g/{z}/{y}/{x}.jpg"
UA = "youtube-video-pipeline/1.0 (video research tool)"
CREDIT = "Sentinel-2 cloudless 2017 by EOX · contains modified Copernicus Sentinel data · CC BY 4.0"
TILE = 256


def px(lon: float, lat: float, z: float) -> tuple[float, float]:
    """Web Mercator pixel position at (possibly fractional) zoom z."""
    n = TILE * 2 ** z
    s = math.sin(math.radians(lat))
    return (lon + 180) / 360 * n, (0.5 - math.log((1 + s) / (1 - s)) / (4 * math.pi)) * n


def _tile(cache: Path, z: int, x: int, y: int) -> Image.Image:
    f = cache / str(z) / str(x) / f"{y}.jpg"
    if not f.exists():
        f.parent.mkdir(parents=True, exist_ok=True)
        req = urllib.request.Request(URL.format(layer=LAYER, z=z, x=x, y=y), headers={"User-Agent": UA})
        for attempt in range(4):
            try:
                data = urllib.request.urlopen(req, timeout=30).read()
                Image.open(io.BytesIO(data)).verify()
                f.write_bytes(data)
                break
            except Exception:
                if attempt == 3:
                    raise
                time.sleep(2 * (attempt + 1))
        time.sleep(0.05)
    return Image.open(f).convert("RGB")


def _sd(a, k=9):
    from scipy import ndimage as nd
    g = a.mean(2)
    m = nd.uniform_filter(g, k)
    return (nd.uniform_filter(g * g, k) - m * m).clip(0) ** 0.5


def _repair(canvas: Image.Image) -> Image.Image:
    """EOX's mosaic has a few flat navy fill rectangles in coastal water (e.g. the Strait of Dover at z9).
    Real flat water (deep sea) has curved edges; a dead-flat region that fills >75 % of its bounding box is
    such a fill. Repaint it from the surrounding water (normalised blur) with a little grain."""
    import numpy as np
    from scipy import ndimage as nd
    a = np.asarray(canvas).astype(np.float32)
    m = nd.binary_opening(_sd(a) < 0.6, iterations=3)
    lab, n = nd.label(m)
    if n == 0:
        return canvas
    objs = nd.find_objects(lab)
    sizes = nd.sum(m, lab, range(1, n + 1))
    bad = np.zeros(m.shape, bool)
    for k, sl in enumerate(objs):
        h, w = sl[0].stop - sl[0].start, sl[1].stop - sl[1].start
        if 1500 < sizes[k] < 300000 and sizes[k] / (w * h) > 0.75 and 0.25 < h / w < 4:
            bad[sl] |= lab[sl] == k + 1
    if not bad.any():
        return canvas
    bad = nd.binary_dilation(bad, iterations=14)
    keep = (~bad).astype(np.float32)
    wsum = nd.gaussian_filter(keep, 40)
    rng = np.random.default_rng(0)
    grain = nd.gaussian_filter(rng.normal(0, 1.2, bad.shape), 1.0)
    for c in range(3):
        fill = nd.gaussian_filter(a[..., c] * keep, 40) / np.maximum(wsum, 1e-4)
        a[..., c] = np.where(bad, fill + grain, a[..., c])
    soft = nd.gaussian_filter(bad.astype(np.float32), 7)[..., None]
    a = np.asarray(canvas).astype(np.float32) * (1 - soft) + a * soft
    return Image.fromarray(a.clip(0, 255).astype("uint8"))


def still(out: Path, lon: float, lat: float, z: int, w: int, h: int, cache: Path | None = None) -> Path:
    """Stitch a w×h still at integer zoom z with the point (lon, lat) at its centre."""
    out = Path(out)
    if out.exists():
        return out
    cache = cache or out.parent / "tiles"
    cx, cy = px(lon, lat, z)
    x0, y0 = cx - w / 2, cy - h / 2
    tx0, ty0 = int(x0 // TILE), int(y0 // TILE)
    tx1, ty1 = int((x0 + w) // TILE), int((y0 + h) // TILE)
    n = 2 ** z
    canvas = Image.new("RGB", ((tx1 - tx0 + 1) * TILE, (ty1 - ty0 + 1) * TILE))
    for ty in range(ty0, ty1 + 1):
        for tx in range(tx0, tx1 + 1):
            if 0 <= ty < n:
                canvas.paste(_tile(cache, z, tx % n, ty), ((tx - tx0) * TILE, (ty - ty0) * TILE))
    canvas = _repair(canvas)
    ox, oy = round(x0 - tx0 * TILE), round(y0 - ty0 * TILE)
    out.parent.mkdir(parents=True, exist_ok=True)
    canvas.crop((ox, oy, ox + w, oy + h)).save(out, quality=92)
    return out


if __name__ == "__main__":
    o, lon, lat, z, w, h = sys.argv[1:7]
    print(still(Path(o), float(lon), float(lat), int(z), int(w), int(h)))


def outline(query: str, cache: Path, simplify_px: float = 1.5, z: int = 12) -> list[list[tuple[float, float]]]:
    """A place's boundary from OpenStreetMap (Nominatim, ODbL: "© OpenStreetMap contributors"), as rings of
    (lon, lat). Cached as JSON; one request, with a descriptive User-Agent, as Nominatim's policy asks."""
    import json
    import urllib.parse
    cache.mkdir(parents=True, exist_ok=True)
    f = cache / ("osm_" + "".join(c if c.isalnum() else "_" for c in query.lower())[:60] + ".json")
    if not f.exists():
        q = urllib.parse.urlencode({"q": query, "format": "json", "polygon_geojson": 1, "limit": 1,
                                    "polygon_threshold": 0.0005})
        req = urllib.request.Request("https://nominatim.openstreetmap.org/search?" + q, headers={"User-Agent": UA})
        with urllib.request.urlopen(req, timeout=60) as r:
            hits = json.loads(r.read())
        if not hits:
            raise SystemExit(f"Nominatim found nothing for {query!r}")
        f.write_text(json.dumps(hits[0]["geojson"]))
    g = json.loads(f.read_text())
    polys = [g["coordinates"]] if g["type"] == "Polygon" else g["coordinates"] if g["type"] == "MultiPolygon" else []
    rings = []
    for poly in polys:
        ring = poly[0]                                      # outer ring only
        out, last = [], None
        for lon, lat in ring:                               # thin points closer than simplify_px at zoom z
            p = px(lon, lat, z)
            if last is None or abs(p[0] - last[0]) + abs(p[1] - last[1]) >= simplify_px:
                out.append((lon, lat))
                last = p
        if len(out) > 3:
            rings.append(out)
    rings.sort(key=len, reverse=True)
    return rings[:6]                                        # the main body and the larger islands


OSM_CREDIT = "Boundary © OpenStreetMap contributors (ODbL)"
