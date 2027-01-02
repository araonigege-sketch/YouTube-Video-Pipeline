"""Download the open-access artworks listed in art.tsv (Cleveland c:, Art Institute of Chicago a:, The Met m:, Rijksmuseum r:) -> media/art2/<key>.jpg and media/art2/credits.json. Skips files already there."""
import json,sys,urllib.request,urllib.parse,io,time
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
from PIL import Image
Image.MAX_IMAGE_PIXELS=None
R=Path(__file__).resolve().parents[1]; O=R/'media/art2'; O.mkdir(parents=True,exist_ok=True)
def get(u,ld=False,n=3):
    for k in range(n):
        try: return urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'youtube-video-pipeline/1.0',**({'Accept':'application/ld+json'} if ld else {})}),timeout=60).read()
        except Exception as e:
            if k==n-1: raise
            time.sleep(2*(k+1))
J=lambda u,ld=False:json.loads(get(u,ld))
def src(i):
    k,v=i.split(':',1)
    if k=='c': d=J('https://openaccess-api.clevelandart.org/api/artworks/'+v)['data']; assert d['share_license_status']=='CC0'; return d['images']['print']['url'],d['title'],d.get('creation_date'),'Cleveland Museum of Art '+v,'CC0'
    if k=='a': d=J(f'https://api.artic.edu/api/v1/artworks/{v}?fields=title,date_display,image_id,is_public_domain,artist_title,main_reference_number')['data']; assert d['is_public_domain']; return f"https://www.artic.edu/iiif/2/{d['image_id']}/full/1686,/0/default.jpg",d['title']+(f" ({d['artist_title']})" if d['artist_title'] else ''),d['date_display'],'Art Institute of Chicago '+d['main_reference_number'],'CC0'
    if k=='m': d=J('https://collectionapi.metmuseum.org/public/collection/v1/objects/'+v); assert d['isPublicDomain']; return f'https://collectionapi.metmuseum.org/api/collection/v1/iiif/{v}/main-image',d['title'],d['objectDate'],'The Met '+d['accessionNumber'],'CC0'
    a=J('https://id.rijksmuseum.nl/'+v,True); s=J(a['shows'][0]['id'],True); g=J(s['digitally_shown_by'][0]['id'],True); assert 'publicdomain' in json.dumps([a,s,g]); t=[x['content'] for x in a['identified_by'] if x.get('type')=='Name']; n=[x['content'] for x in a['identified_by'] if x.get('type')=='Identifier' and 'content' in x]
    return g['access_point'][0]['id'].replace('/full/max/','/full/!2600,2600/'),t[-1],'','Rijksmuseum '+(n or [v])[0],'Public domain'
C=json.loads((O/'credits.json').read_text()) if (O/'credits.json').exists() else {}
def one(l):
    k,i=l.split()
    if (O/f'{k}.jpg').exists() and k in C: return
    try:
        u,*m=src(i); im=Image.open(io.BytesIO(get(u))).convert('RGB'); im.thumbnail((2600,2600),Image.LANCZOS); im.save(O/f'{k}.jpg',quality=93); C[k]=[i]+m
    except Exception as e: print('FAIL',k,i,repr(e)[:120])
t=time.time()
with ThreadPoolExecutor(6) as e: list(e.map(one,[l for l in (R/'tools/art.tsv').read_text().splitlines() if l.strip()]))
(O/'credits.json').write_text(json.dumps(C,indent=0,ensure_ascii=False)); print(len(C),'ok',round(time.time()-t),'s')
