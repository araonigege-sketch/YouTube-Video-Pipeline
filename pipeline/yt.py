"""YouTube footage via yt-dlp, licence-checked (owner, 2026-11-30).

Only footage we may use goes into a video:
  - videos YouTube marks "Creative Commons Attribution" (credited like Pexels: "<channel> (YouTube, CC BY)"), or
  - footage with a stated permission, passed as --allow "<why>": a public-domain government channel (NOAA, US Navy,
    Coast Guard, CBP...), a company's media footage released for press use, or something the owner has cleared.
Standard-licence YouTube videos are refused without --allow (Content ID claims, strikes, demonetisation).

  python -m pipeline.yt search "<query>" [--n 10] [--cc]
      id | licence | height | length | channel | title.  --cc = YouTube's Creative Commons filter.
  python -m pipeline.yt get <slug> <url-or-id> [--from S --to E] [--allow "<reason>"] [--min-h 720]
      Video only (our mix is voice + music), best rendition up to 2160p, saved as media/broll/yt<id>[_<S>].mp4 and
      credited in media/broll/credits.json (licence and reason recorded). --from/--to cut a section (seconds).

Needs the YouTube hosts allowed in the environment's network settings: www.youtube.com, youtube.com, i.ytimg.com
and *.googlevideo.com (the stream servers). Old films and news reels cut every few seconds: trim to single shots.
"""
from __future__ import annotations

import argparse
import json
import subprocess
import sys
import urllib.parse
from pathlib import Path

from .config import ROOT

CC_FILTER = "EgIwAQ%253D%253D"          # YouTube search filter: Creative Commons
# From a cloud container YouTube answers metadata requests (search, licence) for the web_safari client but serves no
# video formats ("Sign in to confirm you're not a bot" / storyboards only). Search and licence checks work here; the
# download itself has to run from a normal connection (the owner's computer), then the file comes in via Drive.
META = ["--extractor-args", "youtube:player_client=web_safari", "--ignore-no-formats-error"]


def _info(url: str) -> dict:
    r = subprocess.run(["yt-dlp", "-J", "--no-warnings", "--skip-download", *META, url], capture_output=True, text=True)
    if r.returncode:
        sys.exit(r.stderr.strip()[-600:])
    return json.loads(r.stdout)


def search(query: str, n: int = 10, cc: bool = False):
    if cc:
        src = f"https://www.youtube.com/results?search_query={urllib.parse.quote_plus(query)}&sp={CC_FILTER}"
        args = ["--playlist-end", str(n)]
    else:
        src, args = f"ytsearch{n}:{query}", []
    r = subprocess.run(["yt-dlp", "--no-warnings", "--skip-download", *META, *args, "--print",
                        "%(id)s | %(license|standard)s | %(height)sp | %(duration_string)s | %(channel)s | %(title).70s", src],
                       capture_output=True, text=True)
    print(r.stdout.strip() or r.stderr.strip()[-600:])


def get(slug: str, url: str, start: float | None = None, end: float | None = None,
        allow: str | None = None, min_h: int = 720):
    if not url.startswith("http"):
        url = f"https://www.youtube.com/watch?v={url}"
    info = _info(url)
    lic = info.get("license") or "standard YouTube licence"
    if "creative commons" not in lic.lower() and not allow:
        sys.exit(f"refused: {info['id']} is under '{lic}'. Use only CC BY, public-domain or permitted footage "
                 f"(pass --allow \"<why we may use it>\").")
    best = max((f.get("height") or 0 for f in info.get("formats", []) if f.get("vcodec") not in (None, "none")), default=0)
    if best == 0:
        sys.exit(f"licence OK ({lic}), but YouTube serves no video to this container. Download it on a normal "
                 f"connection, then add it to Drive: {info.get('webpage_url', url)}")
    if best < min_h:
        sys.exit(f"refused: best rendition is {best}p (< {min_h}p); search again")
    P = ROOT / "projects" / slug
    dest = P / "media/broll"
    dest.mkdir(parents=True, exist_ok=True)
    stem = f"yt{info['id']}" + (f"_{int(start)}" if start is not None else "")
    out = dest / f"{stem}.mp4"
    cmd = ["yt-dlp", "--no-warnings", "-f", "bv*[height<=2160][ext=mp4]/bv*[height<=2160]", "--remux-video", "mp4",
           "-o", str(out), url]
    if start is not None or end is not None:
        cmd[1:1] = ["--download-sections", f"*{start or 0}-{end if end is not None else 'inf'}", "--force-keyframes-at-cuts"]
    subprocess.run(cmd, check=True)
    w, h = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width,height",
                           "-of", "csv=p=0", str(out)], capture_output=True, text=True).stdout.strip().split(",")
    who = info.get("channel") or info.get("uploader") or "YouTube"
    tag = "CC BY" if "creative commons" in lic.lower() else "used with permission"
    cf = dest / "credits.json"
    credits = json.loads(cf.read_text()) if cf.exists() else {}
    credits[stem] = {"credit": f"{who} (YouTube, {tag})", "page": info.get("webpage_url", url), "w": int(w), "h": int(h),
                     "licence": lic, **({"allow": allow} if allow else {})}
    cf.write_text(json.dumps(credits, indent=1))
    print(f"{out.relative_to(ROOT)}: {w}x{h} · {lic} · {who}")


def main(argv=None):
    ap = argparse.ArgumentParser(prog="yt")
    sub = ap.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("search"); s.add_argument("query"); s.add_argument("--n", type=int, default=10)
    s.add_argument("--cc", action="store_true")
    g = sub.add_parser("get"); g.add_argument("slug"); g.add_argument("url")
    g.add_argument("--from", dest="start", type=float); g.add_argument("--to", dest="end", type=float)
    g.add_argument("--allow"); g.add_argument("--min-h", type=int, default=720)
    a = ap.parse_args(argv)
    if a.cmd == "search":
        search(a.query, a.n, a.cc)
    else:
        get(a.slug, a.url, a.start, a.end, a.allow, a.min_h)


if __name__ == "__main__":
    main()
