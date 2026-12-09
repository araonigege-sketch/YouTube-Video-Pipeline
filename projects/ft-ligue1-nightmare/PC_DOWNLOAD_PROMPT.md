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
   For the two long Senate hearings, download only the part shown:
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
