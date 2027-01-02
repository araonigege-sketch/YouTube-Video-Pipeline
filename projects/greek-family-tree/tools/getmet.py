"""getmet.py <id[:n]>... : full-size Met originals (CC0) -> media/met/<id>[_n].jpg, long side at most 4200; n = which additional picture"""
import sys,json,io,subprocess
from concurrent.futures import ThreadPoolExecutor
from PIL import Image
Image.MAX_IMAGE_PIXELS=None
g=lambda u:subprocess.run(['curl','-sSL','-m','80','-A','youtube-video-pipeline/1.0',u.replace('images.metmuseum','images2.metmuseum').replace(' ','%20')],capture_output=True).stdout
def one(a):
    i,_,n=a.partition(':')
    import os
    if os.path.exists(f"media/met/{i+('_'+n if n else '')}.jpg"):return a,'have'
    try:
        d=json.loads(g('https://collectionapi.metmuseum.org/public/collection/v1/objects/'+i));assert d['isPublicDomain'];u=d['additionalImages'][int(n)-1] if n else d['primaryImage']
        im=Image.open(io.BytesIO(g(u))).convert('RGB');z=im.size;im.thumbnail((3400,3400),Image.LANCZOS);f=i+('_'+n if n else '');im.save(f'media/met/{f}.jpg',quality=93)
        json.dump({k:d[k] for k in('objectID','title','objectDate','medium','accessionNumber','objectURL','artistDisplayName')}|{'n':len(d['additionalImages'])},open(f'media/met/{f}.json','w'));return f,z,d['title'][:40],d['artistDisplayName'],len(d['additionalImages'])
    except Exception as e:return a,repr(e)[:90]
with ThreadPoolExecutor(4) as e:
    for r in e.map(one,sys.argv[1:]):print(*r,flush=True)
