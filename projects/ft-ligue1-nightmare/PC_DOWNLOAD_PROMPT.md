Paste everything below the line into a Claude Code session on your PC (Claude desktop app → Code).

---

Download the footage and photos for my channel "Football Telly" (episode: Ligue 1’s Worst Nightmare Just Came True) into my
Google Drive folder "Football Telly/ligue1-footage" (videos) and "Football Telly/ligue1-footage/photos" (photos). Find where Google Drive for desktop syncs on this PC
(usually `G:\My Drive`); create the folder if needed.

## Part 1: videos (yt-dlp)

1. Make sure yt-dlp and ffmpeg are installed (`winget install yt-dlp.yt-dlp` and `winget install Gyan.FFmpeg` if
   missing; run `yt-dlp -U` once so it's current).
2. These are official league, club, broadcaster and parliament videos (plus a few news-agency clips where no official
   source has the moment). I use a few seconds of each, boxed, under commentary, with the source named on screen.
   A standard YouTube licence is expected; download them anyway.
3. Download each as MP4, video only (we don't use their sound), best quality up to 1080p, named by its id:
   `yt-dlp -f "bv*[height<=1080][ext=mp4]/bv*[height<=1080]" -o "<folder>/yt_%(id)s.%(ext)s" <url>`
   For the two long Senate hearings, download only the part shown (and the same with `*0:00-08:00` for the clips marked in F):
   `yt-dlp --download-sections "*0:00-25:00" -f "bv*[height<=1080][ext=mp4]/bv*[height<=1080]" -o "<folder>/yt_%(id)s.%(ext)s" <url>`
4. One at a time (no parallel downloads). If one fails, retry once, then move on.
5. When finished, give me a table: id, title, channel, height, size, and any that failed.

A. Ligue 1 (official league channel)
https://www.youtube.com/watch?v=yeeOAHx1jSs
https://www.youtube.com/watch?v=A3k19YnQuAA
https://www.youtube.com/watch?v=jNIIHKKumPE
https://www.youtube.com/watch?v=tPItgNzbBLw
https://www.youtube.com/watch?v=1o_EsS0CCY4
https://www.youtube.com/watch?v=yHZdkCs1Nh8
https://www.youtube.com/watch?v=LZBVfK_9P0s
https://www.youtube.com/watch?v=au8ysufNVEk
https://www.youtube.com/watch?v=3QxaPgdPfuI
https://www.youtube.com/watch?v=HKTGZkYpux8

B. Clubs (official)
PSG: https://www.youtube.com/watch?v=CxFPrVmWbDA
PSG: https://www.youtube.com/watch?v=wFOKhl40AMk
PSG: https://www.youtube.com/watch?v=ok-6b4l2ucg
PSG: https://www.youtube.com/watch?v=7c6SnYEOzsk
Real Madrid: https://www.youtube.com/watch?v=kpmNqDm15-k
RC Lens: https://www.youtube.com/watch?v=Zx4mjGCvBXE
FC Nantes: https://www.youtube.com/watch?v=-q6Y_q5itrg
Stade Brestois 29: https://www.youtube.com/watch?v=-o2-zvD3cJc
French Football Federation: https://www.youtube.com/watch?v=f26gGzv0-Qs
Premier League: https://www.youtube.com/watch?v=NQlZ2ADavLQ

C. Broadcasters (their own channels)
beIN SPORTS France: https://www.youtube.com/watch?v=OqnWXa7bPiA
beIN SPORTS France: https://www.youtube.com/watch?v=R4csxxR6liI
Prime Video Sport France: https://www.youtube.com/watch?v=JVgMkohAhOk
Prime Video Sport France: https://www.youtube.com/watch?v=_F33S0EeZVg
CANAL+: https://www.youtube.com/watch?v=L7fq3qG3tgU

D. French Senate (public hearings) — first 25 minutes only, see step 3
Sénat: https://www.youtube.com/watch?v=BBErj605IGM
Sénat: https://www.youtube.com/watch?v=ZwzG7weUyko
Public Sénat: https://www.youtube.com/watch?v=y_qi_lPCKFM

E. News agencies (moments no official channel has)
FRANCE 24, season stopped (2020): https://www.youtube.com/watch?v=wI3CiBv7Koc
AFP, PSG–Dortmund behind closed doors (2020): https://www.youtube.com/watch?v=_dF1QPuxzOo
Le Point, Téléfoot shuts down: https://www.youtube.com/watch?v=F7E5Ww1qK1k
Téléfoot launch advert (Aug 2020): https://www.youtube.com/watch?v=JuTXwBpYlMk
Europe 1, DAZN arrives: https://www.youtube.com/watch?v=kcw2Uuc8KXc
Europa Press, LaLiga–CVC deal: https://www.youtube.com/watch?v=BEO7rNiW-gA
Le Parisien, IPTV codes sold in Paris: https://www.youtube.com/watch?v=nOE4XKxfKj0

F. More official footage (for variety). The three round-ups and the Mbappé interview (marked "first 8 min"): download only
the first 8 minutes, with `--download-sections "*0:00-08:00"` as in step 3.
Ligue 1, PSG 5-0 OM at the Parc (Feb 2026): https://www.youtube.com/watch?v=tPuXveQ8Sa0
Ligue 1, round 1 of 2026-27 (first 8 min): https://www.youtube.com/watch?v=7DZpZGYJq1M
Ligue 1, round 1 of 2025-26 (first 8 min): https://www.youtube.com/watch?v=2zYYrbpzLhs
Ligue 1, round 32 of 2025-26 (first 8 min): https://www.youtube.com/watch?v=JtX2Xo8dgZQ
Ligue 1, opening titles 2020-21: https://www.youtube.com/watch?v=t3Ddkk_ratY
Ligue 1, Ligue 1 Conforama launch (2017): https://www.youtube.com/watch?v=ZkQMvbvWWE0
PSG, Inside PSG–Dortmund behind closed doors (2020): https://www.youtube.com/watch?v=F3VURFTLs4c
Olympique de Marseille, OM 3-2 Lyon: https://www.youtube.com/watch?v=Vr3Vs6mUr28
Prime Video Sport France, OL–PSG advert: https://www.youtube.com/watch?v=e1Jx5WlpOxE
Prime Video Sport France, Messi interview: https://www.youtube.com/watch?v=crXBmWtWYkU
Prime Video Sport France, Mbappé interview (first 8 min): https://www.youtube.com/watch?v=3eQDaIzKMRk
Contrechamp (the studio that made it), Canal Football Club titles: https://www.youtube.com/watch?v=1WUvNpfTfMw
Yannis Dumoutiers (its arranger), Ligue 1 on beIN Sports & Canal+ titles 2016: https://www.youtube.com/watch?v=y1dD43t2Pwo
BFM Business, Ligue 1+ second season: https://www.youtube.com/watch?v=aRrja8yAPBs

## Part 2: Wikimedia Commons photos

1. Make sure Python 3 and Pillow are installed (`pip install pillow` if missing).
2. Save the list below as `photo_list.json` and the script below as `commons_find.py` (any temp folder).
3. Run `python commons_find.py "<Drive>/Football Telly/ligue1-footage/photos" photo_list.json`.
   For each entry it searches Wikimedia Commons, keeps only freely licensed photos (CC0, public domain, CC BY,
   CC BY-SA) at least 1000 px wide, and saves up to 3 candidates as `<key>_1.jpg`, `<key>_2.jpg`, `<key>_3.jpg`
   (a number in the list is an exact Commons page id: that one photo is saved as `<key>.jpg`). It sends a
   descriptive User-Agent, waits whenever Wikimedia asks it to, records licence and author in `credits.json`,
   and skips what is already done if you re-run it. I pick the right candidate afterwards, so don't judge them.
4. When finished, tell me how many photos were saved and list any keys with no result.

Finally, make sure the "ligue1-footage" folder (with "photos" inside) is shared as "Anyone with the link can view"
(my editing room fetches the files by link).

photo_list.json
```json
{
 "khelaifi": 192586625, "khelaifi_wide": 36450129, "khelaifi_lucas": 25963935,
 "khelaifi_s": "Nasser Al-Khelaifi",
 "labrune": "Vincent Labrune",
 "tavernost": "Nicolas de Tavernost",
 "mbappe18": "Kylian Mbappé 2018",
 "mbappe_psg": "Kylian Mbappé Paris Saint-Germain",
 "neymar_psg": "Neymar Paris Saint-Germain 2017",
 "roures": "Jaume Roures",
 "saada": "Maxime Saada",
 "tebas": "Javier Tebas",
 "laporta": "Joan Laporta",
 "perez": "Florentino Pérez",
 "parc": "Parc des Princes",
 "parc_night": "Parc des Princes night",
 "bollaert": "Stade Bollaert-Delelis",
 "beaujoire": "Stade de la Beaujoire",
 "brest": "Stade Francis-Le Blé",
 "mosson": "Stade de la Mosson",
 "velodrome": "Stade Vélodrome Marseille",
 "sdf": "Stade de France",
 "wc2018": "France World Cup 2018 celebration Paris",
 "empty_stadium": "empty stadium Covid 2020 football",
 "lfp_hq": "Ligue de football professionnel siège",
 "senate": "Sénat Palais du Luxembourg",
 "canal_hq": "Canal+ siège Issy-les-Moulineaux",
 "bein_hq": "beIN Media Group Doha",
 "ultras": "Paris Saint-Germain supporters Auteuil",
 "lens_fans": "RC Lens supporters Bollaert",
 "trophy": "Trophée des champions Ligue 1 trophy"
}
```

commons_find.py
```python
import io, json, re, sys, time, urllib.error, urllib.parse, urllib.request
from pathlib import Path
from PIL import Image
OUT = Path(sys.argv[1]); OUT.mkdir(parents=True, exist_ok=True)
WANT = json.loads(Path(sys.argv[2]).read_text())
UA = "youtube-video-pipeline/1.0 (documentary photo research; one request at a time)"
API = "https://commons.wikimedia.org/w/api.php?"
FREE = re.compile(r"^(cc0|public domain|pd|cc by(-sa)? [0-9.]+)", re.I)
def get(url):
    for _ in range(8):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": UA}), timeout=120) as r:
                return r.read()
        except urllib.error.HTTPError as e:
            if e.code != 429 and e.code < 500: raise
            w = min(900, int(e.headers.get("retry-after") or 60)); print("  waiting", w, "s"); time.sleep(w)
    raise SystemExit("gave up: " + url)
strip = lambda h: re.sub(r"\s+", " ", re.sub(r"<[^>]+>", "", h or "")).strip()
def info(params):
    q = dict(action="query", prop="imageinfo", format="json", iiprop="url|size|extmetadata|mime",
             iiextmetadatafilter="LicenseShortName|Artist|ObjectName", **params)
    pages = json.loads(get(API + urllib.parse.urlencode(q))).get("query", {}).get("pages", {})
    return sorted(pages.values(), key=lambda p: p.get("index", 0))
cf = OUT / "credits.json"
credits = json.loads(cf.read_text()) if cf.exists() else {}
def save(key, page):
    ii = page["imageinfo"][0]
    md = {k: strip(v.get("value", "")) for k, v in ii.get("extmetadata", {}).items()}
    lic = md.get("LicenseShortName", "")
    img = Image.open(io.BytesIO(get(ii["url"]))).convert("RGB")
    if img.width > 2560: img = img.resize((2560, round(img.height * 2560 / img.width)), Image.LANCZOS)
    img.save(OUT / f"{key}.jpg", quality=92)
    credits[key] = {"title": md.get("ObjectName") or page["title"][5:], "credit": f"{md.get('Artist', '')} (Wikimedia Commons), {lic}",
                    "page": ii.get("descriptionurl", ""), "license": lic, "size": f"{ii['width']}x{ii['height']}"}
    cf.write_text(json.dumps(credits, indent=1, ensure_ascii=False))
    print(key, img.size, lic); time.sleep(2)
missing = []
for key, want in WANT.items():
    if isinstance(want, int):
        if key not in credits: save(key, info({"pageids": want})[0])
        continue
    if any(k.startswith(key + "_") for k in credits): continue
    pages = info({"generator": "search", "gsrsearch": f"{want} filetype:bitmap", "gsrnamespace": 6, "gsrlimit": 20})
    n = 0
    for p in pages:
        ii = (p.get("imageinfo") or [{}])[0]
        lic = strip(ii.get("extmetadata", {}).get("LicenseShortName", {}).get("value", ""))
        if ii.get("mime") not in ("image/jpeg", "image/png") or ii.get("width", 0) < 1000 or not FREE.match(lic): continue
        n += 1; save(f"{key}_{n}", p)
        if n == 3: break
    if not n: missing.append(key)
    time.sleep(2)
print("done:", len(credits), "photos; no result for:", ", ".join(missing) or "none")
```

## Part 3: logos (Wikipedia / Wikidata)

1. Save the script below as `logo_find.py` (same temp folder) and run
   `python logo_find.py "<Drive>/Football Telly/ligue1-footage/logos"`.
   For each organisation it looks up the article's current logo (Wikidata "logo image", else the logo file used on
   the English or French Wikipedia article), asks Wikimedia for a 2000 px PNG rendering (SVG logos come out sharp),
   and saves it as `<key>.png`, with the file page and licence in `logo_credits.json`. Same manners as Part 2:
   descriptive User-Agent, waits when asked, one request at a time, skips what's done.
2. When finished, list any keys with no logo. For those, search Wikipedia/Commons by hand for the organisation's
   current logo and save it as `<key>.png` (2000 px wide or the largest there is); tell me where each came from.

logo_find.py
```python
import json, re, sys, time, urllib.parse, urllib.request
from io import BytesIO
from pathlib import Path
from PIL import Image

OUT = Path(sys.argv[1]); OUT.mkdir(parents=True, exist_ok=True)
UA = "FootballTellyLogoFetcher/1.0 (personal video editing; one request at a time)"
WANT = {  # key: articles to try, in order
    "bein": [("en", "BeIN Sports"), ("fr", "BeIN Sports")],
    "brest": [("en", "Stade Brestois 29")],
    "bundesliga": [("en", "Bundesliga")],
    "canal": [("fr", "Canal+"), ("en", "Canal+ (French TV channel)")],
    "cvc": [("en", "CVC Capital Partners")],
    "dazn": [("en", "DAZN")],
    "disney_plus": [("en", "Disney+")],
    "fifa": [("en", "FIFA")],
    "laliga": [("en", "La Liga")],
    "lens": [("en", "RC Lens")],
    "lfp": [("fr", "Ligue de football professionnel"), ("en", "Ligue de Football Professionnel")],
    "lfp_media": [("fr", "LFP Media"), ("fr", "Ligue de football professionnel")],
    "ligue1": [("en", "Ligue 1"), ("fr", "Championnat de France de football")],
    "ligue1plus": [("fr", "Ligue 1+"), ("en", "Ligue 1+")],
    "marseille": [("en", "Olympique de Marseille")],
    "mediapro": [("en", "Mediapro"), ("es", "Mediapro")],
    "nantes": [("en", "FC Nantes")],
    "premier_league": [("en", "Premier League")],
    "prime_video": [("en", "Amazon Prime Video")],
    "psg": [("en", "Paris Saint-Germain FC")],
    "serie_a": [("en", "Serie A")],
    "telefoot": [("fr", "Téléfoot (chaîne de télévision)"), ("en", "Téléfoot (TV channel)")],
}

def get(url, params):
    url += "?" + urllib.parse.urlencode({**params, "format": "json", "formatversion": 2})
    for wait in (5, 15, 45, 90):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": UA}), timeout=60) as r:
                return json.load(r)
        except urllib.error.HTTPError as e:
            if e.code not in (429, 503): raise
            time.sleep(int(e.headers.get("retry-after") or wait))
    raise RuntimeError("gave up: " + url)

def fetch(url):
    for wait in (5, 15, 45, 90):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": UA}), timeout=120) as r:
                return r.read()
        except urllib.error.HTTPError as e:
            if e.code not in (429, 503): raise
            time.sleep(int(e.headers.get("retry-after") or wait))
    raise RuntimeError("gave up: " + url)

strip = lambda s: re.sub("<[^>]+>", "", s or "").strip()

def wikidata_logo(lang, title):
    q = get(f"https://{lang}.wikipedia.org/w/api.php", {"action": "query", "prop": "pageprops", "titles": title, "redirects": 1})
    pages = q["query"]["pages"]
    qid = pages and pages[0].get("pageprops", {}).get("wikibase_item")
    if not qid: return None
    claims = get("https://www.wikidata.org/w/api.php", {"action": "wbgetclaims", "entity": qid, "property": "P154"}).get("claims", {}).get("P154", [])
    claims = [c for c in claims if c["mainsnak"].get("datavalue")]
    if not claims: return None
    best = [c for c in claims if c["rank"] == "preferred"] or [c for c in claims if "P582" not in c.get("qualifiers", {})] or claims
    return "https://commons.wikimedia.org/w/api.php", "File:" + best[-1]["mainsnak"]["datavalue"]["value"]

def article_logo(lang, title):
    q = get(f"https://{lang}.wikipedia.org/w/api.php", {"action": "query", "prop": "images", "titles": title, "redirects": 1, "imlimit": 100})
    pages = q["query"]["pages"]
    names = [i["title"] for i in (pages[0].get("images") or [])] if pages else []
    names = [n for n in names if "logo" in n.lower() and n.lower().endswith((".svg", ".png"))]
    names.sort(key=lambda n: (not n.lower().endswith(".svg"), len(n)))
    return (f"https://{lang}.wikipedia.org/w/api.php", names[0]) if names else None

cf = OUT / "logo_credits.json"
credits = json.loads(cf.read_text()) if cf.exists() else {}
missing = []
for key, tries in WANT.items():
    if (OUT / f"{key}.png").exists(): continue
    found = None
    for lang, title in tries:
        found = wikidata_logo(lang, title) or article_logo(lang, title)
        time.sleep(1)
        if found: break
    if not found: missing.append(key); continue
    api, name = found
    q = get(api, {"action": "query", "prop": "imageinfo", "titles": name, "iiprop": "url|mime|size|extmetadata", "iiurlwidth": 2000})
    ii = (q["query"]["pages"][0].get("imageinfo") or [{}])[0]
    url = ii.get("thumburl") or ii.get("url")
    if not url: missing.append(key); continue
    img = Image.open(BytesIO(fetch(url))).convert("RGBA")
    img.save(OUT / f"{key}.png")
    md = ii.get("extmetadata", {})
    credits[key] = {"file": name, "page": ii.get("descriptionurl", ""), "license": strip(md.get("LicenseShortName", {}).get("value")),
                    "size": f"{img.width}x{img.height}"}
    cf.write_text(json.dumps(credits, indent=1, ensure_ascii=False))
    print(key, name, img.size); time.sleep(2)
print("done:", len(credits), "logos; no logo for:", ", ".join(missing) or "none")
```
