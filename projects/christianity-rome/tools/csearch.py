"""Commons search through the ordinary results page, one request at a time (the API search refuses shared addresses) -> media/cand/wfiles.json; run wiki.py afterwards for licences. csearch.py <queries.txt>"""
import json,sys,re,time,subprocess,urllib.parse,html
from pathlib import Path
R=Path(__file__).resolve().parents[1]; P=R/'media/cand/wfiles.json'; F=json.loads(P.read_text()) if P.exists() else {}
for l in open(sys.argv[1]):
    if '\t' not in l: continue
    k,q=l.rstrip('\n').split('\t')
    if 'S:'+q in F: continue
    w=4
    for _ in range(12):
        r=subprocess.run(['curl','-sS','-m','30','-A','youtube-video-pipeline/1.0','-w','\n%{http_code} %header{retry-after}','https://commons.wikimedia.org/w/index.php?ns6=1&limit=30&search='+urllib.parse.quote(q)],capture_output=True,text=True).stdout; b,_,s=r.rpartition('\n'); c,*ra=s.split()
        if c=='200': break
        time.sleep(max(w,int(ra[0]) if ra and ra[0].isdigit() else 0)); w=min(w*1.6,40)
    else: print('refused',k,flush=True); continue
    f=[]
    for m in re.findall(r'title="File:([^"]+)"|wiki/File:([^"#?& ]+)"',b):
        m=html.unescape(m[0] or urllib.parse.unquote(m[1])).replace('_',' ')
        if re.search(r'\.(jpe?g|png|tiff?)$',m,re.I) and m not in f: f.append(m)
    F['S:'+q]=[k,f]; P.write_text(json.dumps(F,ensure_ascii=False)); print(k,len(f),end=' · ',flush=True); time.sleep(2.5)
