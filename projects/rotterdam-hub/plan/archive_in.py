"""Archive files from the owner's PC: trim scan borders and negative numbers, record credits. python3 plan/archive_in.py <credits.csv>"""
import csv, json, sys
from pathlib import Path
from PIL import Image
P = Path(__file__).resolve().parent.parent; A = P / 'media/archive'; C = A / 'credits.json'; cr = json.loads(C.read_text())
CROP = {'port_repair': (.03, .03, .97, .95), 'port_1945b': (.02, .03, .97, .95), 'port_1945a': (.01, .01, .99, .98), 'port_repair2': (.03, .03, .97, .95), 'fairland': (.03, .17, 1, .95), 'fairland2': (.02, .08, .98, .98),
        'maasvlakte1': (.01, .02, .98, .98), 'mayor': (.02, .02, .98, .75), 'ect_old': (0, .05, 1, .98)}
for r in csv.DictReader(open(sys.argv[1], encoding='utf-8-sig')):
    n = Path(r['name']); f = A / n.name
    if n.suffix != '.jpg' or not f.exists() or n.stem in cr and cr[n.stem].get('via') == 'owner': continue
    im = Image.open(f).convert('RGB'); w, h = im.size
    if n.stem in CROP: a, b, c, d = CROP[n.stem]; im = im.crop((int(a * w), int(b * h), int(c * w), int(d * h)))
    im.thumbnail((3200, 3200)); im.save(f, quality=94)
    cr[n.stem] = dict(file=n.name, title=r['Commons page link'].split('File:')[-1].replace('_', ' '), license=r['licence'], artist=r['author'], date=r['date'], page=r['Commons page link'], via='owner')
    print(n.stem, im.size, r['licence'])
C.write_text(json.dumps(cr, ensure_ascii=False, indent=1))
