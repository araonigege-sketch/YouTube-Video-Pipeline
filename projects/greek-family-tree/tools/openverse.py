"""Openverse photo search (CC BY, CC BY-SA, CC0, public domain) -> media/cand/ov.json + build/sh/ov_N.jpg. openverse.py <queries: key<TAB>query>. One search at a time."""
import json,sys,subprocess,urllib.parse,time,io
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
from PIL import Image,ImageDraw
R=Path(__file__).resolve().parents[1];P=R/'media/cand/ov.json';D=json.loads(P.read_text()) if P.exists() else {};T=R/'media/th/ov';T.mkdir(parents=True,exist_ok=True);UA='youtube-video-pipeline/1.0 (documentary stills)'
get=lambda u:subprocess.run(['curl','-sSL','-m','25','-A',UA,u],capture_output=True).stdout
K=[]
for l in open(sys.argv[1]).read().splitlines():
    if not l.strip(): continue
    k,q=l.split('\t');K.append(k)
    try: r=json.loads(get('https://api.openverse.org/v1/images/?page_size=20&license=by,by-sa,cc0,pdm&q='+urllib.parse.quote(q))); r=r['results']
    except Exception as e: print(k,'FAIL',str(r)[:120],flush=True);time.sleep(20);continue
    n=0
    for x in r:
        if (x.get('width') or 0)<1000: continue
        i=x['id'][:8];n+=1;D[i]=dict(k=k,t=x['title'] or '',u=x['url'],th=x['thumbnail'],w=x['width'],h=x['height'],lic=x['license']+' '+(x.get('license_version') or ''),by=x.get('creator'),page=x['foreign_landing_url'],src=x['source'])
    print(k,n,end=' · ',flush=True);time.sleep(14)
P.write_text(json.dumps(D,ensure_ascii=False,indent=0));L=[i for i in D if D[i]['k'] in K]
def th(i):
    f=T/f'{i}.jpg'
    if not f.exists():
        try: Image.open(io.BytesIO(get(D[i]['th']))).convert('RGB').save(f)
        except Exception: pass
with ThreadPoolExecutor(3) as e: list(e.map(th,L))
for p in range(0,len(L),70):
    S=Image.new('RGB',(1900,-(-len(L[p:p+70])//10)*186),'#111');d=ImageDraw.Draw(S)
    for j,i in enumerate(L[p:p+70]):
        f=T/f'{i}.jpg';x,y=j%10*190,j//10*186
        if f.exists(): im=Image.open(f);im.thumbnail((186,150));S.paste(im,(x,y))
        d.text((x+2,y+151),f"{D[i]['k']} {i} {D[i]['w']}",fill='yellow');d.text((x+2,y+166),D[i]['t'][:32].encode('ascii','ignore').decode(),fill='white')
    S.save(R/f'build/sh/ov_{p//70}.jpg',quality=85)
print('\n',len(L))
