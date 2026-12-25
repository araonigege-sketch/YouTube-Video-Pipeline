import json,subprocess,urllib.parse,sys
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
R=Path(__file__).resolve().parents[1]; g=lambda u:json.loads(subprocess.run(['curl','-g','-sSL','-m','30','-A','youtube-video-pipeline/1.0',u],capture_output=True).stdout or b'{}')
def cma(q): return [('c:'+x['accession_number'],x['title'][:60],x.get('creation_date')) for x in g('https://openaccess-api.clevelandart.org/api/artworks/?cc0=1&has_image=1&limit=14&fields=accession_number,title,creation_date&q='+urllib.parse.quote(q)).get('data',[])]
def met(q):
    o=[]
    for i in (g('https://collectionapi.metmuseum.org/public/collection/v1/search?hasImages=true&title=true&q='+urllib.parse.quote(q)).get('objectIDs') or [])[:9]:
        d=g(f'https://collectionapi.metmuseum.org/public/collection/v1/objects/{i}')
        if d.get('isPublicDomain'): o.append((f'm:{i}',d['title'][:60],d['objectDate']))
    return o
def aic(q): return [(f"a:{x['id']}",x['title'][:60],x['date_display']) for x in g('https://api.artic.edu/api/v1/artworks/search?query[term][is_public_domain]=true&limit=9&fields=id,title,date_display&q='+urllib.parse.quote(q)).get('data',[])]
Q=sys.argv[1].split(';')
with ThreadPoolExecutor(5) as e:
    for (s,q),r in zip([(s,q) for q in Q for s in (cma,met,aic)],e.map(lambda a:a[0](a[1]),[(s,q) for q in Q for s in (cma,met,aic)])): print(f'[{s.__name__} {q}]',' · '.join(f'{a} {b} | {c}' for a,b,c in r))
