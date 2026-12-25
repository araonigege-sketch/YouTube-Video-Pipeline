"""Museum searches (CC0/public domain only) -> media/cand/m_<key>.json. museums.py <queries file: key<TAB>query>"""
import json,sys,subprocess,urllib.parse,re
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
R=Path(__file__).resolve().parents[1]; O=R/'media/cand'; O.mkdir(parents=True,exist_ok=True)
def J(u):
    try: return json.loads(subprocess.run(['curl','-sS','-m','25','-A','youtube-video-pipeline/1.0',u],capture_output=True,text=True).stdout)
    except Exception: return {}
def one(l):
    k,q=l.split('\t'); Q=urllib.parse.quote(q); o=[]
    for d in J(f'https://openaccess-api.clevelandart.org/api/artworks/?q={Q}&has_image=1&cc0&limit=14&fields=id,accession_number,title,creation_date,images,share_license_status').get('data',[]):
        if d.get('share_license_status')=='CC0' and d.get('images',{}).get('print'): i=d['images']; o.append(dict(id='c:'+d['accession_number'],t=d['title'],d=d.get('creation_date'),th=i['web']['url'],w=int(i['print']['width']),h=int(i['print']['height'])))
    for d in J(f'https://api.artic.edu/api/v1/artworks/search?q={Q}&query[term][is_public_domain]=true&limit=14&fields=id,title,date_display,image_id,thumbnail').get('data',[]):
        if d.get('image_id'): t=d.get('thumbnail') or {}; o.append(dict(id=f"a:{d['id']}",t=d['title'],d=d.get('date_display'),th=f"https://www.artic.edu/iiif/2/{d['image_id']}/full/400,/0/default.jpg",w=t.get('width') or 0,h=t.get('height') or 0))
    ids=[]; r=J(f"https://collectionapi.metmuseum.org/public/collection/v1.1/search?hasImages=true&isPublicDomain=true&limit=14&q={Q}"); ids=r.get("objectIDs") or []
    for i in ids[:14]:
        d=J(f'https://collectionapi.metmuseum.org/public/collection/v1/objects/{i}')
        if d.get('isPublicDomain') and d.get('primaryImageSmall'): o.append(dict(id=f'm:{i}',t=d['title'],d=d.get('objectDate'),th=d['primaryImageSmall'],w=0,h=0))
    (O/f'm_{k}.json').write_text(json.dumps(o,ensure_ascii=False,indent=0)); return k,len(o),[x['id'][0] for x in o].count('m')
Q=[l for l in open(sys.argv[1]).read().splitlines() if l.strip()]
with ThreadPoolExecutor(5) as e:
    for r in e.map(one,Q): print(*r,end=' · ',flush=True)
