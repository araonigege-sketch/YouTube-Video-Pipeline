"""Previews of the Pixabay finds that were throttled the first time (kept on disk, gentle), then sheets build/cs/w*.jpg"""
import json,subprocess,io,time
from pathlib import Path
from PIL import Image,ImageDraw
from concurrent.futures import ThreadPoolExecutor
R=Path(__file__).resolve().parents[1];V=json.loads((R/'media/cand/v.json').read_text())[770:];T=R/'media/th/pb';T.mkdir(parents=True,exist_ok=True)
def t(x):
    f=T/f"{x['id']}.jpg"
    for k in range(3):
        if f.exists():return
        try: im=Image.open(io.BytesIO(subprocess.run(['curl','-sSL','-m','15','-A','youtube-video-pipeline/1.0',x['th']],capture_output=True).stdout)).convert('RGB');im.thumbnail((192,108));im.save(f)
        except Exception:time.sleep(1.5+k*2)
with ThreadPoolExecutor(4) as e:list(e.map(t,V))
V=[x for x in V if (T/f"{x['id']}.jpg").exists()];print(len(V));C=10;N=140
for n in range(0,len(V),N):
    B=V[n:n+N];S=Image.new('RGB',(1920,-(-len(B)//C)*122),'#111');d=ImageDraw.Draw(S)
    for i,x in enumerate(B):S.paste(Image.open(T/f"{x['id']}.jpg"),(i%C*192,i//C*122));d.text((i%C*192+2,i//C*122+109),f"{x['id']} {x['dur']}s {x['q'][:14]}",fill='yellow')
    S.save(R/f'build/cs/w{n//N}.jpg',quality=82)
