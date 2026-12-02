"""Library of Congress photos (most FSA/OWI, Detroit Publishing and Fenton images: no known restrictions).

  python -m pipeline.loc search "<query>" [n]
  python -m pipeline.loc get <project_dir> <item url> <name>     largest JPEG → media/archive/<name>.jpg + credits.json
"""
from __future__ import annotations

import json
import sys
import urllib.parse
import urllib.request
from pathlib import Path

UA = {"User-Agent": "youtube-video-pipeline/1.0 (documentary research)"}


def _json(url: str) -> dict:
    sep = "&" if "?" in url else "?"
    for _ in range(3):
        try:
            with urllib.request.urlopen(urllib.request.Request(url + sep + "fo=json", headers=UA), timeout=90) as r:
                return json.loads(r.read())
        except Exception as e:          # loc.gov sometimes cuts a large response short
            err = e
    raise err


def search(q: str, n: int = 10):
    d = _json("https://www.loc.gov/photos/?" + urllib.parse.urlencode({"q": q, "c": n}))
    for r in d.get("results", []):
        if not any(".jpg" in u for u in r.get("image_url", []) or []):
            continue                    # not digitized
        print(f"  {r.get('id', '')} | {str(r.get('title'))[:80]} | {r.get('date')}")


def get(P: Path, url: str, name: str):
    d = _json(url.rstrip("/") + "/")
    item = d.get("item", {})
    best = None
    files = [f for res in d.get("resources", []) for fl in (res.get("files") or []) for f in fl]
    if not files:                       # some items keep their files on the resource page
        for res in d.get("resources", [])[:1]:
            try:
                rd = _json(res["url"])
                files = [f for fl in (rd.get("resource", {}).get("files") or rd.get("files") or []) for f in fl]
            except Exception:
                files = []
    for f in files:
        if f.get("mimetype") == "image/jpeg" and (best is None or (f.get("width") or 0) > (best.get("width") or 0)):
            best = f
    if not best:                        # fall back to the item's own image links: the "v" rendition is 1024 px
        imgs = [u.split("#")[0] for u in (item.get("image_url") or d.get("image_url") or []) if "tile.loc.gov" in u and ".jpg" in u]
        if imgs:
            u = imgs[-1]
            best = {"url": u[:-5] + "v.jpg" if u[-5] in "rt" else u}
    if not best:
        sys.exit("no jpeg on this item")
    out = P / "media/archive" / f"{name}.jpg"
    out.parent.mkdir(parents=True, exist_ok=True)
    with urllib.request.urlopen(urllib.request.Request(best["url"], headers=UA), timeout=180) as r:
        out.write_bytes(r.read())
    if not out.read_bytes()[:3] == b"\xff\xd8\xff":
        out.unlink()
        sys.exit("download was not a JPEG")
    rights = " ".join(item.get("rights_advisory") or []) if isinstance(item.get("rights_advisory"), list) else str(item.get("rights_advisory") or "")
    cf = P / "media/archive/credits.json"
    cr = json.loads(cf.read_text()) if cf.exists() else {}
    cr[name] = {"title": str(item.get("title") or d.get("title"))[:120], "credit": "Library of Congress", "page": url,
                "licence": rights[:160] or "No known restrictions on publication"}
    cf.write_text(json.dumps(cr, indent=1, ensure_ascii=False))
    from PIL import Image
    print(f"{out}: {Image.open(out).size} · {rights[:80]}")


if __name__ == "__main__":
    a = sys.argv[1:]
    if a[0] == "search":
        search(a[1], int(a[2]) if len(a) > 2 else 10)
    else:
        get(Path(a[1]), a[2], a[3])
