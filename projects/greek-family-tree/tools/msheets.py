"""thumb sheets of museum search results: msheets.py <out prefix> <keys...>; skips ids already on a sheet"""
import json,sys,io,subprocess
from PIL import Image,ImageDraw
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
P=sys.argv[1];R=[];S=set();T=Path('media/th/m');T.mkdir(parents=True,exist_ok=True)
for k in sys.argv[2:]:
    for r in json.load(open(f'media/cand/m_{k}.json')) if Path(f'media/cand/m_{k}.json').exists() else []:
        if r['id'] not in S:S.add(r['id']);R.append((k,r))
def g(a):
    k,r=a;f=T/(r['id'].replace(':','_').replace('/','_')+'.jpg')
    if not f.exists():
        try:Image.open(io.BytesIO(subprocess.run(['curl','-sSL','-m','20','-A','youtube-video-pipeline/1.0',r['th']],capture_output=True).stdout)).convert('RGB').save(f)
        except Exception:return None
    im=Image.open(f);im.thumbnail((170,150));return im
I=list(ThreadPoolExecutor(8).map(g,R));C=11;N=88
for p in range(0,len(R),N):
    Q=R[p:p+N];Z=Image.new('RGB',(C*175,-(-len(Q)//C)*182));D=ImageDraw.Draw(Z)
    for j,(k,r) in enumerate(Q):
        x,y=j%C*175,j//C*182
        if I[p+j]:Z.paste(I[p+j],(x,y))
        D.text((x+1,y+151),f"{r['id']}",fill='yellow');D.text((x+1,y+164),(r['t'] or '')[:28].encode('latin1','replace').decode('latin1'),fill='#ccc')
    Z.save(f'build/sh/{P}{p//N}.jpg',quality=84)
print(len(R))
