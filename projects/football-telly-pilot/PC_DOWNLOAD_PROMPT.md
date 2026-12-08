Paste everything below the line into a Claude Code session on your PC (Claude desktop app → Code).

---

Download the footage and photos for my channel "Football Telly" (pilot: The Gambler Who Outsmarted Football) into my
Google Drive folder "Football Telly/pilot-footage" (videos) and "Football Telly/pilot-footage/photos" (photos). Find
where Google Drive for desktop syncs on this PC (usually `G:\My Drive`); create the folders if needed.

## Part 1: videos (yt-dlp)

1. Make sure yt-dlp and ffmpeg are installed (`winget install yt-dlp.yt-dlp` and `winget install Gyan.FFmpeg` if missing;
   run `yt-dlp -U` once so it's current).
2. All videos below are cleared by me: official club channels (and two poker TV clips) used for a few seconds each,
   boxed, under commentary, with the source named. A standard YouTube licence is expected; download them anyway.
3. Download each one as MP4, video only (we don't use their sound), best quality up to 1080p, named by its id:
   `yt-dlp -f "bv*[height<=1080][ext=mp4]/bv*[height<=1080]" -o "<folder>/yt_%(id)s.%(ext)s" <url>`
4. One at a time (no parallel downloads). If one fails, retry once, then move on.
5. When finished, give me a table: id, title, channel, height, size, and any that failed.

A. Official Brighton & Hove Albion FC
https://www.youtube.com/watch?v=5QmEZUQBG8w
https://www.youtube.com/watch?v=OQtwJuJxjXc
https://www.youtube.com/watch?v=qdQwu9ExxmE
https://www.youtube.com/watch?v=k3uff1ADmaY
https://www.youtube.com/watch?v=9w3R6-CoToU
https://www.youtube.com/watch?v=Qvai6AQc9ec
https://www.youtube.com/watch?v=a9pbKXyZZC4
https://www.youtube.com/watch?v=CEzVHpSxLMw

B. Chelsea Football Club (official)
https://www.youtube.com/watch?v=AAJXAQZPv4A
https://www.youtube.com/watch?v=MQ1J4NZOl4w

C. Poker TV (Tony Bloom at the table)
https://www.youtube.com/watch?v=hgtJggMmudM
https://www.youtube.com/watch?v=2ozXUqYT7AA

## Part 2: Wikimedia Commons photos

1. Make sure Python 3 and Pillow are installed (`pip install pillow` if missing).
2. Save the list below as `commons_list.json` and the script below as `commons_get.py` (any temp folder).
3. Run `python commons_get.py "<Drive>/Football Telly/pilot-footage/photos" commons_list.json`.
   It fetches one photo at a time with a descriptive User-Agent, waits whenever Wikimedia asks it to, records each
   photo's licence and author in `credits.json` next to the photos, and skips photos already done if you re-run it.
4. When finished, tell me how many photos were saved and list any that failed.

Finally, make sure the "pilot-footage" folder (with "photos" inside) is shared as "Anyone with the link can view"
(my editing room fetches the files by link).

commons_list.json
```json
{
 "cai_bha22_05": 121290924, "cai_bha22_09": 121290930, "cai_bha22_11": 121290977, "cai_bha22_12": 121290978,
 "cai_bha22_28": 121291120, "cai_bha22_29": 121291130, "cai_bha22_30": 121291137, "cai_bha22_35": 121291150,
 "cai_bha22_43": 121291171, "cai_bha22_52": 121291186, "cai_bha22_55": 121291190, "cai_bha22_57": 121291191,
 "cai_bha22_58": 121291193, "cai_bha22_61": 121291201, "cai_bha22_74": 121291227, "cai_bha22_75": 121291229,
 "cai_bha22_87": 121291268, "cai_bha22_88": 121291271, "cai_bha22_96": 121291296, "cai_bha22_103": 121291314,
 "cai_bha22_125": 121291388, "cai_bha22_139": 121291417, "cai_bha22_152": 121291447, "cai_bha22_154": 121291460,
 "cai_bha22_155": 121291459,
 "cai_che25": 164011293, "che_ful25_5": 164013710, "che_ful25_6": 164013715, "che_ful25_7": 164013714,
 "cwc25_a": 169977395, "cwc25_b": 169977396, "cwc25_c": 169978320,
 "amex15_1": 91131427, "amex15_2": 91131430, "amex11_approach": 91131156, "amex11_gill": 91131017,
 "bloom07": 2171049
}
```

commons_get.py
```python
import io, json, re, sys, time, urllib.error, urllib.parse, urllib.request
from pathlib import Path
from PIL import Image
OUT = Path(sys.argv[1]); OUT.mkdir(parents=True, exist_ok=True)
WANT = json.loads(Path(sys.argv[2]).read_text())
UA = "youtube-video-pipeline/1.0 (documentary photo research; one request at a time)"
API = "https://commons.wikimedia.org/w/api.php?"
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
cf = OUT / "credits.json"
credits = json.loads(cf.read_text()) if cf.exists() else {}
for key, pid in WANT.items():
    if key in credits and (OUT / f"{key}.jpg").exists(): continue
    q = urllib.parse.urlencode({"action": "query", "pageids": pid, "prop": "imageinfo", "format": "json", "iiprop": "url|size|extmetadata",
                                "iiextmetadatafilter": "LicenseShortName|Artist|ObjectName"})
    page = next(iter(json.loads(get(API + q))["query"]["pages"].values()))
    ii = page["imageinfo"][0]
    md = {k: strip(v.get("value", "")) for k, v in ii.get("extmetadata", {}).items()}
    img = Image.open(io.BytesIO(get(ii["url"]))).convert("RGB")
    if img.width > 2560: img = img.resize((2560, round(img.height * 2560 / img.width)), Image.LANCZOS)
    img.save(OUT / f"{key}.jpg", quality=92)
    lic = md.get("LicenseShortName", "")
    credits[key] = {"title": md.get("ObjectName") or page["title"][5:], "credit": f"{md.get('Artist', '')} (Wikimedia Commons), {lic}",
                    "page": ii.get("descriptionurl", ""), "license": lic, "size": f"{ii['width']}x{ii['height']}"}
    cf.write_text(json.dumps(credits, indent=1, ensure_ascii=False))
    print(key, img.size, lic); time.sleep(2)
print("done:", len(credits), "of", len(WANT))
```
