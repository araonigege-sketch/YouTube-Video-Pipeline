"""plan/rijks.txt -> media/archive/<name>.jpg + credits.json (Rijksmuseum, public domain). arg: folder of full scans."""
import json, sys
from pathlib import Path
from PIL import Image
P = Path(__file__).parents[1]; A = P / "media/archive"; cf = A / "credits.json"
C = json.loads(cf.read_text()) if cf.exists() else {}; R = json.load(open("/tmp/rijks.json"))
for l in (P / "plan/rijks.txt").read_text().splitlines():
    if l.startswith("#") or not l.strip(): continue
    p = [x.strip() for x in l.split("|")]; name, oid, src = p[:3]; b = [float(v) for v in p[3].split()]
    im = Image.open(f"{sys.argv[1]}/{src}.jpg").convert("RGB"); w, h = im.size
    im = im.crop((int(b[0] * w), int(b[1] * h), int(b[2] * w), int(b[3] * h)))
    if len(p) > 4: im = im.convert("L").convert("RGB")
    im.save(A / f"{name}.jpg", quality=94); r = R[oid]
    C[name] = dict(file=f"{name}.jpg", title=r["title"], license="Public domain", artist=r["artist"], date=r["date"], page=r["page"])
    print(name, im.size)
cf.write_text(json.dumps(C, indent=1, ensure_ascii=False))
