"""tools/met_full.py <keys...> : full-size originals of Met pictures (images2.metmuseum.org must be allowed) -> media/up/<key>.jpg (long side at most 4200); says whether the framing matches the copy in use."""
import json,sys,io,urllib.request,numpy as np
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
from PIL import Image
Image.MAX_IMAGE_PIXELS=None
R=Path(__file__).resolve().parents[1];O=R/'media/up';O.mkdir(exist_ok=True);ID=dict(l.split()[:2] for l in open(R/'tools/art.tsv') if l.strip())
get=lambda u:urllib.request.urlopen(urllib.request.Request(u.replace(' ','%20'),headers={'User-Agent':'youtube-video-pipeline/1.0'}),timeout=60).read()
sm=lambda im:np.asarray(im.convert('L').resize((64,64),Image.BOX),'f4').ravel()
def one(k):
    try:
        old=Image.open(R/f'media/art2/{k}.jpg');d=json.loads(get('https://collectionapi.metmuseum.org/public/collection/v1/objects/'+ID[k][2:]));best=None
        for u in [d['primaryImage']]+d.get('additionalImages',[])[:0]:
            im=Image.open(io.BytesIO(get(u))).convert('RGB');c=float(np.corrcoef(sm(im),sm(old))[0,1]);best=(c,im)
        c,im=best;z=im.size;im.thumbnail((4200,4200),Image.LANCZOS);im.save(O/f'{k}.jpg',quality=94);return f"{'ok ' if c>.97 and abs(z[0]/z[1]-old.width/old.height)<.02 else '!! '}{k} {old.size} -> {z} match {c:.3f}"
    except Exception as e: return f'!! {k} {repr(e)[:140]}'
with ThreadPoolExecutor(5) as e:
    for r in e.map(one,[k for k in sys.argv[1:] if not (O/f'{k}.jpg').exists()]): print(r,flush=True)
