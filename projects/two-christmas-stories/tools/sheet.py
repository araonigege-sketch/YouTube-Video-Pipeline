"""Contact sheets of candidates. sheet.py <out prefix> <cols> <cell w> <cell h> key[,key..]  (media/cand/<key>.json)"""
import sys,json,io,subprocess,hashlib
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
from PIL import Image,ImageDraw
R=Path(__file__).resolve().parents[1]; T=R/'media/th'; T.mkdir(exist_ok=True)
ONLY=sys.argv[6] if len(sys.argv)>6 else ''
pre,nc,cw,ch=sys.argv[1],*map(int,sys.argv[2:5]); ks=sys.argv[5].split(',') ; seen=set(); L=[]
for k in ks:
    f=R/f'media/cand/{k}.json'
    if not f.exists(): continue
    for n,x in enumerate(json.load(open(f))):
        i=x.get('id') or x['t']
        if i in seen or (ONLY and not i.startswith(ONLY)): continue
        seen.add(i); L.append((k,n,x))
def th(e):
    u=e[2]['th']; i=e[2].get('id','')
    if i[:2]=='m:': u=f'https://collectionapi.metmuseum.org/api/collection/v1/iiif/{i[2:]}/main-image'
    p=T/(hashlib.md5(u.encode()).hexdigest()+'.jpg')
    if not p.exists():
        d=subprocess.run(['curl','-sSL','-m','25','-A','youtube-video-pipeline/1.0',u],capture_output=True).stdout
        try: im=Image.open(io.BytesIO(d)).convert('RGB'); im.thumbnail((420,420)); im.save(p,quality=85)
        except Exception: return None
    return Image.open(p)
with ThreadPoolExecutor(12) as ex: I=list(ex.map(th,L))
rows=int(1500//(ch+12)); N=nc*rows
for s in range(0,len(L),N):
    q=list(zip(L[s:s+N],I[s:s+N])); S=Image.new('RGB',(nc*cw,-(-len(q)//nc)*(ch+12)),'#181818'); d=ImageDraw.Draw(S)
    for j,((k,n,x),im) in enumerate(q):
        a,b=j%nc*cw,j//nc*(ch+12)
        if im: im.thumbnail((cw-2,ch)); S.paste(im,(a,b))
        d.text((a+1,b+ch),(x.get('id') or f'{k[:9]}#{n}')[:cw//6],fill='yellow')
    S.save(R/f'build/cs/{pre}{s//N}.jpg',quality=82); print(f'build/cs/{pre}{s//N}.jpg',len(q))
