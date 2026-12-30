"""Pictures used in Wikipedia articles, licence-checked 50 at a time -> media/cand/w.json. wiki.py <articles.txt: key<TAB>Article>"""
import json,sys,re,time,subprocess,urllib.parse,html
from pathlib import Path
R=Path(__file__).resolve().parents[1]; UA='youtube-video-pipeline/1.0'; P=R/'media/cand/wfiles.json'; F=json.loads(P.read_text()) if P.exists() else {}
def cu(u,n=30):
    w=3
    for _ in range(n):
        r=subprocess.run(['curl','-sSL','-m','25','-A',UA,'-w','\n%{http_code}',u],capture_output=True,text=True).stdout; b,_,s=r.rpartition('\n')
        if s=='200': return b
        if s=='404': return ''
        time.sleep(w); w=min(w*1.4,15)
    return ''
for l in open(sys.argv[1]):
    k,a=l.rstrip('\n').split('\t')
    if a in F: continue
    h=cu(('https://commons.wikimedia.org/wiki/' if a.startswith('Category:') else 'https://en.wikipedia.org/wiki/')+urllib.parse.quote(a.replace(' ','_'))); f=[]
    for m in re.findall(r'wiki/File:([^"#?& ]+)',h):
        m=html.unescape(urllib.parse.unquote(m)).replace('_',' ')
        if re.search(r'\.(jpe?g|png|tiff?|webm|ogv)$',m,re.I) and m not in f and not re.search(r'icon|logo|flag|symbol|Wiki|chart|plan |locator|svg',m,re.I): f.append(m)
    F[a]=[k,f]; P.write_text(json.dumps(F,ensure_ascii=False)); print(k,len(f),end=' · ',flush=True); time.sleep(1)
O=R/'media/cand/w.json'; W=json.loads(O.read_text()) if O.exists() else {}
key={f:k for k,fs in F.values() for f in fs}; todo=[f for f in key if f not in W]; strip=lambda s:re.sub(r'<[^>]+>','',s or '').strip()[:140]
for n in range(0,len(todo),50):
    q='&'.join(f'{a}={urllib.parse.quote(b)}' for a,b in dict(action='query',format='json',prop='imageinfo',iiprop='url|size|mime|extmetadata',iiurlwidth='500',iiextmetadatafilter='LicenseShortName|Artist|ImageDescription',titles='|'.join('File:'+f for f in todo[n:n+50])).items())
    d={}
    for t in range(40):
        try: d=json.loads(subprocess.run(['curl','-sS','-m','30','-A',UA,'--data',q,'https://commons.wikimedia.org/w/api.php'],capture_output=True,text=True).stdout)
        except Exception: d={}
        if 'query' in d: break
        time.sleep(4)
    for p in d.get('query',{}).get('pages',{}).values():
        f=p['title'][5:]; i=(p.get('imageinfo') or [None])[0]
        if not i: W[f]=None; continue
        m={a:strip(b['value']) for a,b in i['extmetadata'].items()}; L=m.get('LicenseShortName','')
        W[f]=dict(k=key.get(f,'?'),t=f,w=i['width'],h=i['height'],u=i['url'],th=i.get('thumburl'),mime=i['mime'],lic=L,by=m.get('Artist',''),desc=m.get('ImageDescription',''),page=i['descriptionurl']) if re.match(r'(public domain|pd|cc0|cc by(-sa)? |no restrictions)',L.lower()) else None
    O.write_text(json.dumps(W,ensure_ascii=False,indent=0)); print('\nbatch',n//50,len(W),sum(v is not None for v in W.values()),flush=True)
print('END',flush=True)
