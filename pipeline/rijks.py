"""Rijksmuseum open data (CC0 / public domain images): search, look at a sheet, fetch full size.

  python -m pipeline.rijks search "<title words>" [--n 12] [--by title|description] [--date 194?] [--type painting|photograph|print|...] -> prints rows, adds to cache
  python -m pipeline.rijks sheet <out.jpg> [query]     contact sheet of cached hits (optionally only one query's)
  python -m pipeline.rijks get <id> <out.jpg> [--w 3840]

Rights are read from the image itself; `get` refuses anything that is not public domain / CC0 (many 20th-century photos are in copyright).
Cache: /tmp/rijks.json  {id: {title, artist, date, rights, iiif, page, q}}
"""
import io, json, re, sys, time, urllib.parse, urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

UA = {"User-Agent": "youtube-video-pipeline/1.0 (documentary research)", "Accept": "application/ld+json, application/json"}
CACHE = Path("/tmp/rijks.json")
free = lambda x: "creativecommons.org/publicdomain/" in x.get("rights", "")


def _get(u, raw=False):
    for k in range(3):
        try:
            with urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=40) as r:
                b = r.read()
                return b if raw else json.loads(b)
        except Exception as e:
            err = e
            time.sleep(1.5 * (k + 1))
    raise err


def _first(x):
    return x[0] if isinstance(x, list) and x else x


def info(oid):
    o = _get(f"https://data.rijksmuseum.nl/{oid}")
    names = [n.get("content") for n in o.get("identified_by", []) if n.get("type") == "Name" and n.get("content")]
    s = json.dumps(o, ensure_ascii=False)
    out = {"title": (names or ["?"])[0], "artist": "", "date": "", "rights": "", "iiif": "", "page": f"https://id.rijksmuseum.nl/{oid}"}
    pb = o.get("produced_by", {})
    m = re.search(r'"content": "([^"]+)"', json.dumps(pb.get("referred_to_by", pb), ensure_ascii=False)); out["artist"] = m[1][:60] if m else ""
    ts = pb.get("timespan") or {}
    m = re.search(r'"content": "([^"]+)"', json.dumps(ts, ensure_ascii=False)); out["date"] = m[1] if m else str(_first(ts).get("begin_of_the_begin", ""))[:10] if ts else ""
    vi = _first(o.get("shows") or [])
    if vi:
        v = _get(vi["id"].replace("id.rijksmuseum.nl", "data.rijksmuseum.nl"))
        # the image's own rights: the visual item's `subject_to`. The CC0 inside `subject_of` covers only the catalogue text.
        out["rights"] = " ".join(c.get("id", "") for r in v.get("subject_to") or [] for c in r.get("classified_as", []))
        d = _first(v.get("digitally_shown_by") or [])
        if d:
            g = _get(d["id"].replace("id.rijksmuseum.nl", "data.rijksmuseum.nl"))
            m = re.search(r"https://iiif\.micr\.io/[A-Za-z0-9]+", json.dumps(g)); out["iiif"] = m[0] if m else ""
    return out


def main(a):
    C = json.loads(CACHE.read_text()) if CACHE.exists() else {}
    opt = lambda k, d: a[a.index(k) + 1] if k in a else d
    if a[0] == "search":
        q = {opt("--by", "title"): a[1], "imageAvailable": "true"}
        if "--type" in a: q["type"] = opt("--type", "")
        if "--date" in a: q["creationDate"] = opt("--date", "")          # wildcards work: 194?
        r = _get("https://data.rijksmuseum.nl/search/collection?" + urllib.parse.urlencode(q))
        ids = [x["id"].rsplit("/", 1)[1] for x in r.get("orderedItems", [])]
        n = int(opt("--n", "12")); step = max(1, len(ids) // n); ids = ids[::step][:n]
        print(f"## {a[1]}: {r.get('partOf', {}).get('totalItems')} hits")
        def f(i):
            try: return i, C.get(i) or info(i)
            except Exception as e: return i, {"title": f"ERR {e}", "iiif": ""}
        with ThreadPoolExecutor(4) as ex:
            for i, x in ex.map(f, ids):
                if x.get("iiif"): C[i] = {**x, "q": a[1]}
                print(i, "|", x["title"][:90], "|", x.get("artist"), "|", x.get("date"), "|", "FREE" if free(x) else "IN COPYRIGHT", "|", "img" if x.get("iiif") else "-")
        CACHE.write_text(json.dumps(C, ensure_ascii=False, indent=1))
    elif a[0] == "sheet":
        from PIL import Image, ImageDraw
        it = [(i, x) for i, x in C.items() if free(x) and (len(a) < 3 or x["q"] in a[2:])]
        def f(p):
            try: return Image.open(io.BytesIO(_get(p[1]["iiif"] + "/full/!400,280/0/default.jpg", True))).convert("RGB")
            except Exception: return Image.new("RGB", (400, 280), "red")
        with ThreadPoolExecutor(6) as ex: ims = list(ex.map(f, it))
        o = Image.new("RGB", (5 * 404, 300 * ((len(it) + 4) // 5)), "black"); d = ImageDraw.Draw(o)
        for k, ((i, x), im) in enumerate(zip(it, ims)):
            o.paste(im, (k % 5 * 404, k // 5 * 300)); d.text((k % 5 * 404 + 2, k // 5 * 300 + 284), f"{i} {x['title'][:52]}", fill="yellow")
        o.save(a[1], quality=82); print(a[1], len(it))
    elif a[0] == "get":
        x = C[a[1]]; w = opt("--w", "3840")
        if not free(x): sys.exit(f"{a[1]} {x['title']}: not free to use ({x['rights'] or 'no rights stated'})")
        try: b = _get(f"{x['iiif']}/full/{w},/0/default.jpg", True)
        except Exception: b = _get(f"{x['iiif']}/full/max/0/default.jpg", True)        # scan narrower than asked
        Path(a[2]).write_bytes(b); print(a[2], len(b) >> 10, "KB", x["title"], x["rights"])


if __name__ == "__main__":
    main(sys.argv[1:])
