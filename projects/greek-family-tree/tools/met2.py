"""The Met's Greek and Roman department (CC0): met.py <key:query> ... -> media/cand2/<key>.json + contact sheet build/e_<key>.jpg. One request at a time per worker, polite."""
import json,sys,subprocess,urllib.parse,io,time
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
from PIL import Image,ImageDraw
def g(u,n=3):
    for k in range(n):
        u=u.replace('images.metmuseum','images2.metmuseum').replace(' ','%20'); r=subprocess.run(['curl','-sSL','-m','25','-A','youtube-video-pipeline/1.0',u],capture_output=True).stdout
        if r[:1]!=b'<': return r
        time.sleep(3*(k+1))
    return b''
def one(a):
    k,q=a.split(':',1); f=Path(f'media/cand2/{k}.json')
    if not f.exists():
        r=g(f'https://collectionapi.metmuseum.org/public/collection/v1.1/search?hasImages=true&isPublicDomain=true&departmentIds=9|11|12&limit=24&q={urllib.parse.quote(q)}')
        try: ids=json.loads(r).get('objectIDs') or []
        except Exception: return print('NO',k,r[:80])
        o=[]
        for i in ids[:24]:
            try: d=json.loads(g(f'https://collectionapi.metmuseum.org/public/collection/v1/objects/{i}'))
            except Exception: continue
            if d.get('isPublicDomain') and d.get('primaryImageSmall'): o.append(dict(id=i,t=d['title'],d=d['objectDate'],m=d['medium'],tags=[t['term'] for t in d.get('tags') or []],s=d['primaryImageSmall'],full=d['primaryImage'],more=d.get('additionalImages') or []))
        f.write_text(json.dumps(o,ensure_ascii=False,indent=0))
    o=json.loads(f.read_text()); S=Image.new('RGB',(8*240,-(-len(o)//8)*275 or 10)); D=ImageDraw.Draw(S)
    for n,x in enumerate(o):
        try: im=Image.open(io.BytesIO(g(x['s']))).convert('RGB'); im.thumbnail((236,236)); S.paste(im,(n%8*240,n//8*275))
        except Exception: pass
        D.text((n%8*240+3,n//8*275+240),f"{x['id']} {x['d'][:22]}\n{x['t'][:38]}",fill='yellow')
    S.save(f'build/e_{k}.jpg'); print(k,len(o))
with ThreadPoolExecutor(3) as e: list(e.map(one,sys.argv[1:]))
