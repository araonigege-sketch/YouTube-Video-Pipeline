"""museum pieces by id -> media/mp/<key>.jpg : mget.py <list>"""
import json,sys,subprocess,io
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
from PIL import Image
T=Path('media/mp');T.mkdir(exist_ok=True);UA='youtube-video-pipeline/1.0'
def C(u,t=90):return subprocess.run(['curl','-sSL','-m',str(t),'-A',UA,u],capture_output=True).stdout
def g(l):
    k,i=l.split()[:2];f=T/f'{k}.jpg'
    if f.exists():return
    try:
        if i[0]=='m':u=json.loads(C(f'https://collectionapi.metmuseum.org/public/collection/v1/objects/{i[2:]}'))['primaryImage']
        elif i[0]=='c':u=json.loads(C(f'https://openaccess-api.clevelandart.org/api/artworks/{i[2:]}'))['data']['images']['print']['url']
        else:u=i
        im=Image.open(io.BytesIO(C(u)));im.draft('RGB',(3400,3400));im=im.convert('RGB');im.thumbnail((3400,3400),Image.LANCZOS);im.save(f,quality=93);print(k,*im.size,flush=True)
    except Exception as e:print('FAIL',k,i,str(e)[:80],flush=True)
list(ThreadPoolExecutor(4).map(g,[l for l in open(sys.argv[1]) if l.strip()]))
