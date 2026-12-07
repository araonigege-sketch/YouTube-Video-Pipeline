Paste everything below the line into a Claude Code session on your PC (Claude desktop app → Code).

---

Download 75 Wikimedia Commons photos for my channel "Mr. Davos" (episode 7: F1 driver) into my Google Drive folder
"Mr. Davos Footage/ep7-f1-driver/photos". Find where Google Drive for desktop syncs on this PC (usually `G:\My Drive`);
create the folders if needed.

1. Make sure Python 3 and Pillow are installed (`pip install pillow` if missing).
2. Save the list below as `commons_list.json` and the script below as `commons_get.py` (any temp folder).
3. Run `python commons_get.py "<Drive>/Mr. Davos Footage/ep7-f1-driver/photos" commons_list.json`.
   It fetches one photo at a time with a descriptive User-Agent, waits whenever Wikimedia asks it to, records each
   photo's licence and author in `credits.json` next to the photos, and skips photos already done if you re-run it.
4. When finished, tell me how many photos were saved and list any that failed.
5. Make sure the "photos" folder is shared as "Anyone with the link can view" (my editing room fetches the files by link).

commons_list.json
```json
{
 "ant_chn26_cele": 186533910,
 "ant_melb26": 185797508,
 "ant_melb26b": 185920813,
 "ant_w17_suzuka": 189045130,
 "ant_bah26": 201334075,
 "ant_chn26_q": 186405419,
 "ant_f2spa24": 151199111,
 "ant_f2spa24b": 151199067,
 "ant_monza25": 175700250,
 "ant_jpn25": 163324690,
 "ant_imola25": 175371584,
 "ant_w17_car": 185945148,
 "pia_chn26_q": 186405421,
 "pia_chn26": 186530813,
 "pia_f4_2017": 103054571,
 "pia_f4_podium": 75112499,
 "pia_spa": 86437097,
 "pia_jpn25": 163401654,
 "pia_monza25": 176622109,
 "pia_2025": 176250066,
 "pia_sgp25": 176187598,
 "lin_melb26": 185819575,
 "lin_chn26_q": 186405423,
 "lin_sgp26": 202956138,
 "lin_fanzone": 185532044,
 "bot_cad_chn26": 186405410,
 "per_cad_chn26": 186566052,
 "per_cad_monza26": 199003830,
 "cad_cars": 198669200,
 "per_cad_aut26": 194819265,
 "coul_2025": 179013904,
 "coul_1995": 89282678,
 "coul_2008": 4189687,
 "osu_f2spa24": 151199146,
 "osu_f2spa24b": 151199073,
 "osu_sf_grid26": 196835587,
 "osu_sf_pits26": 197939672,
 "osu_2026": 195956398,
 "osu_f3_2021": 107125414,
 "dennis_1991": 1606593,
 "dennis_2016": 49763509,
 "dennis_1990": 5495143,
 "ham_2007_gb": 2539856,
 "ham_2007_can": 4196165,
 "ham_2007_usa": 2776387,
 "ham_fer_jpn25": 163351413,
 "ham_fer_monza25": 174544109,
 "ham_kart_replica": 196864195,
 "ham_kart_display": 160271901,
 "wolff_melb26": 185760854,
 "wolff_2022": 125594259,
 "wolff_melb26b": 185760852,
 "ver_tr_2015": 38643992,
 "ver_tr_2015b": 38644081,
 "ver_mal15": 39428934,
 "ver_monza25": 176619308,
 "ver_jpn25": 163317526,
 "pou_f2_bahrain": 100163429,
 "pou_f4_2018": 92598141,
 "f1a_2026": 198551389,
 "f1a_2023": 131371786,
 "f1a_2023b": 131371752,
 "lombardi_1975": 23267590,
 "lombardi_1975roc": 47748193,
 "sf_2018": 73595326,
 "sf_start": 35337928,
 "f4_vir": 73477518,
 "f4_aus": 45478087,
 "f2_car": 88036449,
 "f3_car": 174717067,
 "mex_gp26": 203548369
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
