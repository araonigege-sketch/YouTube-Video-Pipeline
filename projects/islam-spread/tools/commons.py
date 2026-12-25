"""Commons search queue, one request at a time, waiting as asked. commons.py <queries.txt: key<TAB>query> -> media/cand/<key>.json. Free licences only (PD, CC0, CC BY, CC BY-SA)."""
import json,sys,time,subprocess,urllib.parse,re
from pathlib import Path
R=Path(__file__).resolve().parents[1]; O=R/'media/cand'; O.mkdir(parents=True,exist_ok=True); UA='youtube-video-pipeline/1.0'
def get(u,n=60):
    w=3
    for _ in range(n):
        r=subprocess.run(['curl','-sS','-m','25','-A',UA,'-w','\n%{http_code} %header{retry-after}',u],capture_output=True,text=True).stdout; b,_,s=r.rpartition('\n'); c,*ra=s.split()
        if c=='200':
            try:
                d=json.loads(b)
                if 'error' not in d: return d
            except Exception: pass
        time.sleep(max(w,int(ra[0]) if ra and ra[0].isdigit() else 0)); w=min(w*1.4,20)
    return None
strip=lambda s:re.sub(r'<[^>]+>','',s or '').strip()[:160]
for l in open(sys.argv[1]):
    if not l.strip() or l[0]=='#': continue
    k,q=l.rstrip('\n').split('\t'); f=O/f'{k}.json'
    if f.exists(): continue
    G='generator=categorymembers&gcmtype=file&gcmlimit=40&gcmtitle='+urllib.parse.quote(q) if q.startswith('Category:') else 'generator=search&gsrnamespace=6&gsrlimit=24&gsrsearch='+urllib.parse.quote(q)
    d=get('https://commons.wikimedia.org/w/api.php?action=query&format=json&'+G+'&prop=imageinfo&iiprop=url|size|mime|extmetadata&iiurlwidth=500&iiextmetadatafilter=LicenseShortName|Artist|ImageDescription')
    if d is None: print('GIVEUP',k,flush=True); continue
    o=[]
    for p in sorted(d.get('query',{}).get('pages',{}).values(),key=lambda p:p.get('index',0)):
        i=p.get('imageinfo',[None])[0]
        if not i: continue
        m={a:strip(b['value']) for a,b in i['extmetadata'].items()}; L=m.get('LicenseShortName','')
        if not re.match(r'(public domain|pd|cc0|cc by(-sa)? |no restrictions)',L.lower()) or not i['mime'].startswith(('image/jp','image/png','image/ti','video')) or i['width']<900: continue
        o.append(dict(t=p['title'][5:],w=i['width'],h=i['height'],u=i['url'],th=i.get('thumburl'),mime=i['mime'],lic=L,by=m.get('Artist',''),desc=m.get('ImageDescription',''),page=i['descriptionurl']))
    f.write_text(json.dumps(o,ensure_ascii=False,indent=0)); print(k,len(o),'of',len(d.get('query',{}).get('pages',{})),flush=True); time.sleep(2)
print('END',flush=True)
