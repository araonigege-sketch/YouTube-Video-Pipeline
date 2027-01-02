"""tools/mpmeta.py : title, date, number of every museum piece in tools/mp.txt -> tools/mp.json (for the credits)"""
import json,subprocess
from concurrent.futures import ThreadPoolExecutor
def C(u):return json.loads(subprocess.run(['curl','-sSL','-m','60','-A','youtube-video-pipeline/1.0',u],capture_output=True).stdout)
def g(l):
    k,i=l.split()[:2]
    try:
        if i[0]=='m':d=C('https://collectionapi.metmuseum.org/public/collection/v1/objects/'+i[2:]);return k,[d['title'],d['artistDisplayName'],d['objectDate'],'The Met '+d['accessionNumber'],'CC0' if d['isPublicDomain'] else '??',d['objectURL']]
        d=C('https://openaccess-api.clevelandart.org/api/artworks/'+i[2:])['data'];return k,[d['title'],(d['creators'] or [{'description':''}])[0]['description'],d['creation_date'],'Cleveland Museum of Art '+d['accession_number'],d['share_license_status'],d['url']]
    except Exception as e:return k,repr(e)[:80]
r=dict(ThreadPoolExecutor(3).map(g,[l for l in open('tools/mp.txt') if l.strip()]));json.dump(r,open('tools/mp.json','w'),indent=0,ensure_ascii=False)
print(len(r),[x for x in r.items() if isinstance(x[1],str) or x[1][4]!='CC0'])
