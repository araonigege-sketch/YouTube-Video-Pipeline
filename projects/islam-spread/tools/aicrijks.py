"""Art Institute of Chicago + Rijksmuseum searches (public domain) -> media/cand/x_<key>.json. aicrijks.py <queries: key<TAB>english<TAB>dutch title>"""
import json,sys,subprocess,urllib.parse
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
R=Path(__file__).resolve().parents[1]; O=R/'media/cand'
def J(u,ld=0):
    try: return json.loads(subprocess.run(['curl','-g','-sSL','-m','25','-A','youtube-video-pipeline/1.0',*(['-H','Accept: application/ld+json'] if ld else []),u],capture_output=True,text=True).stdout)
    except Exception: return {}
def rj(i):
    v=i.split('/')[-1]
    try:
        a=J('https://id.rijksmuseum.nl/'+v,1); s=J(a['shows'][0]['id'],1); g=J(s['digitally_shown_by'][0]['id'],1)
        if 'publicdomain' not in json.dumps([a,s,g]): return
        t=[x['content'] for x in a['identified_by'] if x.get('type')=='Name']; return dict(id='r:'+v,t=t[-1],d='',th=g['access_point'][0]['id'].replace('/full/max/','/full/!420,420/'),w=0,h=0)
    except Exception: return
def one(l):
    k,q,*n=l.split('\t'); o=[]
    for d in J(f'https://api.artic.edu/api/v1/artworks/search?q={urllib.parse.quote(q)}&query[term][is_public_domain]=true&limit=14&fields=id,title,date_display,image_id,thumbnail').get('data',[]):
        if d.get('image_id'): t=d.get('thumbnail') or {}; o.append(dict(id=f"a:{d['id']}",t=d['title'],d=d.get('date_display'),th=f"https://www.artic.edu/iiif/2/{d['image_id']}/full/400,/0/default.jpg",w=t.get('width') or 0,h=t.get('height') or 0))
    m=0
    if n and n[0]:
        I=[x['id'] for x in J(f'https://data.rijksmuseum.nl/search/collection?title={urllib.parse.quote(n[0])}&imageAvailable=true').get('orderedItems',[])][:12]
        for r in map(rj,I):
            if r: o.append(r); m+=1
    (O/f'x_{k}.json').write_text(json.dumps(o,ensure_ascii=False,indent=0)); return k,len(o),m
with ThreadPoolExecutor(6) as e:
    for r in e.map(one,[l for l in open(sys.argv[1]).read().splitlines() if l.strip()]): print(*r,end=' · ',flush=True)
