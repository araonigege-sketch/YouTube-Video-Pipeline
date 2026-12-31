"""Contact sheets of Library of Congress candidates already in media/cand/loc.json. locsheet.py <key...>"""
import json,sys,io,subprocess
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
from PIL import Image,ImageDraw
R=Path(__file__).resolve().parents[1];D=json.load(open(R/'media/cand/loc.json'));T=R/'media/th/loc';T.mkdir(parents=True,exist_ok=True);L=[i for k in sys.argv[1:] for i in D if D[i]['k']==k]
def g(i):
    f=T/f'{i}.jpg';u=D[i]['th'];u='https:'+u if u.startswith('//') else u
    if f.exists(): return
    try: Image.open(io.BytesIO(subprocess.run(['curl','-sSL','-m','20','-A','youtube-video-pipeline/1.0',u],capture_output=True).stdout)).convert('RGB').save(f)
    except Exception: pass
with ThreadPoolExecutor(3) as e: list(e.map(g,L))
for p in range(0,len(L),60):
    S=Image.new('RGB',(1900,-(-len(L[p:p+60])//10)*196),'#111');d=ImageDraw.Draw(S)
    for j,i in enumerate(L[p:p+60]):
        x,y=j%10*190,j//10*196;f=T/f'{i}.jpg'
        if f.exists(): im=Image.open(f);im.thumbnail((186,150));S.paste(im,(x,y))
        d.text((x+2,y+151),i,fill='yellow');d.text((x+2,y+164),D[i]['t'][:32].encode('ascii','ignore').decode(),fill='white');d.text((x+2,y+177),D[i]['t'][32:64].encode('ascii','ignore').decode(),fill='white')
    S.save(R/f'build/sh/L_{sys.argv[1]}_{p//60}.jpg',quality=86);print(sys.argv[1],p//60,len(L))
