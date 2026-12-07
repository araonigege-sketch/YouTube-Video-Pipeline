"""Fetch Wikimedia Commons photos by page id, politely, into a project's media/archive.

  python -m pipeline.commons <project_dir> <list.json> [--max 2560]

<list.json> is {"key": pageid, ...}. For each key not yet on disk: read the file's URL and licence metadata from the
Commons API, download the original from upload.wikimedia.org, scale it to at most --max px wide, save
media/archive/<key>.jpg and record title / credit / licence / page in media/archive/credits.json.
Commons rate-limits this sandbox's shared IP: requests go one at a time with a descriptive User-Agent, and every 429
is answered by waiting its retry-after (capped at 15 min) before trying again. Safe to re-run; done keys are skipped.
"""
from __future__ import annotations

import argparse
import io
import json
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

from PIL import Image

UA = "youtube-video-pipeline/1.0 (documentary photo research; one request at a time)"
API = "https://commons.wikimedia.org/w/api.php?"


def _get(url: str, tries: int = 8) -> bytes:
    for _ in range(tries):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": UA}), timeout=120) as r:
                return r.read()
        except urllib.error.HTTPError as e:
            if e.code != 429 and e.code < 500:
                raise
            wait = min(900, int(e.headers.get("retry-after") or 120))
            print(f"    {e.code}, waiting {wait}s", flush=True)
            time.sleep(wait)
        except (urllib.error.URLError, TimeoutError) as e:
            print(f"    {e}, waiting 60s", flush=True)
            time.sleep(60)
    raise SystemExit(f"gave up on {url}")


def _strip(html: str) -> str:
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", "", html or "")).strip()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("project")
    ap.add_argument("listfile")
    ap.add_argument("--max", type=int, default=2560)
    a = ap.parse_args()
    out = Path(a.project) / "media/archive"
    out.mkdir(parents=True, exist_ok=True)
    cf = out / "credits.json"
    credits = json.loads(cf.read_text()) if cf.exists() else {}
    want = json.loads(Path(a.listfile).read_text())
    for key, pid in want.items():
        if (out / f"{key}.jpg").exists() and key in credits:
            continue
        q = urllib.parse.urlencode({"action": "query", "pageids": pid, "prop": "imageinfo", "format": "json",
                                    "iiprop": "url|size|extmetadata",
                                    "iiextmetadatafilter": "LicenseShortName|Artist|ImageDescription|ObjectName"})
        page = next(iter(json.loads(_get(API + q))["query"]["pages"].values()))
        ii = page["imageinfo"][0]
        md = {k: _strip(v.get("value", "")) for k, v in ii.get("extmetadata", {}).items()}
        img = Image.open(io.BytesIO(_get(ii["url"].split("?")[0]))).convert("RGB")
        if img.width > a.max:
            img = img.resize((a.max, round(img.height * a.max / img.width)), Image.LANCZOS)
        img.save(out / f"{key}.jpg", quality=92)
        lic = md.get("LicenseShortName", "")
        credits[key] = {"title": md.get("ObjectName") or page["title"][5:], "credit": f"{md.get('Artist', '')} (Wikimedia Commons), {lic}",
                        "page": ii.get("descriptionurl", f"https://commons.wikimedia.org/?curid={pid}"),
                        "license": lic, "size": f"{ii['width']}x{ii['height']}"}
        cf.write_text(json.dumps(credits, indent=1, ensure_ascii=False))
        print(f"  {key}: {img.width}x{img.height} {lic} — {credits[key]['title'][:70]}", flush=True)
        time.sleep(4)


if __name__ == "__main__":
    sys.exit(main())
