"""Library of Congress prints & photographs search -> media/cand/loc.json + build/sh/loc_N.jpg. locsearch.py <queries: key<TAB>query>. One request every 2 s."""
import json,sys,subprocess,urllib.parse,time,io
from pathlib import Path
from PIL import Image,ImageDraw
R=Path(__file__).resolve().parents[1]; P=R/'media/cand/loc.json'; D=json.loads(P.read_text()) if P.exists() else {}; T=R/'media/th/loc'; UA='youtube-video-pipeline/1.0 (documentary stills; one request at a time)'
get=lambda u:subprocess.run(['curl','-sSL','-m','30','-A',UA,u],capture_output=True).stdout
for l in open(sys.argv[1]).read().splitlines():
    if not l.strip(): continue
    k,q=l.split('\t'); 
    try: r=json.loads(get('https://www.loc.gov/pictures/search/?q='+urllib.parse.quote(q)+'&fo=json&c=20&co='))['results']
    except Exception as e: print(k,'FAIL',str(e)[:60],flush=True); time.sleep(4); continue
    n=0
    for x in r[:20]:
        im=x.get('image') or {}; u=im.get('full') or ''
        if not u or 'notdigitized' in u or 'group' in u: continue
        i=x['pk']; n+=1
        if i not in D: D[i]=dict(k=k,t=x['title'],d=x.get('created_published_date'),u='https:'+u if u.startswith('//') else u,th=im.get('thumb'),page=x['links']['item'],by=x.get('creator'))
        else: D[i]['k']=k
        f=T/f'{i}.jpg'
        if not f.exists():
            try: Image.open(io.BytesIO(get('https:'+D[i]['th'] if D[i]['th'].startswith('//') else D[i]['th']))).convert('RGB').save(f)
            except Exception: pass
    print(k,n,end=' · ',flush=True); time.sleep(1)
P.write_text(json.dumps(D,ensure_ascii=False,indent=0)); K=[l.split('\t')[0] for l in open(sys.argv[1]).read().splitlines() if l.strip()]; L=[i for i in D if D[i]['k'] in K]
for p in range(0,len(L),70):
    S=Image.new('RGB',(1900,-(-len(L[p:p+70])//10)*200),'#111'); d=ImageDraw.Draw(S)
    for j,i in enumerate(L[p:p+70]):
        f=T/f'{i}.jpg'; x,y=j%10*190,j//10*200
        if f.exists(): im=Image.open(f); im.thumbnail((186,150)); S.paste(im,(x,y))
        d.text((x+2,y+152),f"{D[i]['k']} {i}",fill='yellow'); d.text((x+2,y+165),D[i]['t'][:32],fill='white'); d.text((x+2,y+178),D[i]['t'][32:64],fill='white')
    S.save(R/f'build/sh/loc_{p//70}.jpg',quality=85)
print('\n',len(L))
