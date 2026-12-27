"""Contact sheets of museum candidates: msheet.py <out prefix> <key> [key...] -> build/sh/<prefix>_N.jpg, 8 across, labelled key#n id"""
import json,sys,subprocess,io
from pathlib import Path
from PIL import Image,ImageDraw
from concurrent.futures import ThreadPoolExecutor
R=Path(__file__).resolve().parents[1];T=R/'media/th/m';T.mkdir(parents=True,exist_ok=True)
its=[(k,n,x) for k in sys.argv[2:] for n,x in enumerate(json.load(open(R/f'media/cand/m_{k}.json')))]
def g(a):
    k,n,x=a;f=T/(x['id'].replace(':','_')+'.jpg')
    if not f.exists():
        b=subprocess.run(['curl','-sSL','-m','25','-A','youtube-video-pipeline/1.0',(x['th'] if x['id'][0]!='m' else 'https://collectionapi.metmuseum.org/api/collection/v1/iiif/'+x['id'][2:]+'/main-image')],capture_output=True).stdout
        try: im=Image.open(io.BytesIO(b)).convert('RGB');im.thumbnail((400,400));im.save(f,quality=85)
        except Exception: return None
    return f
F=list(ThreadPoolExecutor(6).map(g,its));C=10;S=190
for p in range(0,len(its),60):
    B=its[p:p+60];sh=Image.new('RGB',(C*S,-(-len(B)//C)*(S+26)),'#111');D=ImageDraw.Draw(sh)
    for i,(a,f) in enumerate(zip(B,F[p:p+60])):
        x,y=i%C*S,i//C*(S+26)
        if f: im=Image.open(f);im.thumbnail((S-4,S-4));sh.paste(im,(x,y))
        D.text((x+2,y+S-2),f"{a[2]['id']} {a[0]}",fill='yellow');D.text((x+2,y+S+10),a[2]['t'][:30].encode('ascii','ignore').decode(),fill='white')
    sh.save(R/f'build/sh/{sys.argv[1]}_{p//60}.jpg',quality=84);print(sys.argv[1],p//60,len(B))
