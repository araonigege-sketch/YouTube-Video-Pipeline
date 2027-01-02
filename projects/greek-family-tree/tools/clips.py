"""Chosen real clips -> film/clip/<key>/%03d.jpg frames at 30 fps 1920x1080 (every frame decoded once so the render is deterministic). clips.tsv: key id start dur [fps]"""
import json,sys,subprocess,time
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
R=Path(__file__).resolve().parents[1]; V={str(v['id']):v for v in json.load(open(R/'media/cand/v.json'))}; V.update({'p'+i:v for i,v in json.load(open(R/'media/cand/px.json')).items()}); M=R/'media/clip'; M.mkdir(exist_ok=True); F=R/'film/clip'; F.mkdir(exist_ok=True); C={}
def conf(f): # footage shot at 24 or 25 frames a second: show every real frame once at 30 (a touch slower) instead of repeating every sixth, which stutters
    r=subprocess.run(['ffprobe','-v','error','-select_streams','v','-show_entries','stream=avg_frame_rate','-of','csv=p=0',str(f)],capture_output=True,text=True).stdout.strip().strip(',').split('/'); r=int(r[0])/int(r[1])
    return 'settb=1/30,setpts=N,fps=30,' if r<29 or 45<r<59 else 'fps=30,' # settb first: these files count time in 1/24 or 1/25 s, which rounded N/30 back onto the old beat
CROP={'parth1':'1600:900:320:0','stars':'1216:684:672:0','parth3':'1440:810:190:0','sounion2':'1632:918:288:60','milky':'1536:864:225:0','bolt1':'1568:882:210:0','bolt2':'1652:929:134:0','bolt3':'1652:929:134:0','bolt4':'1568:882:210:0'} # modern things kept out of the frame: town lights, a pole, scaffolding, visitors
BAKED=('phone2','icono','chand','clk1') # clips whose repeated frames are baked into the file itself (tools/repeats.py finds them): drop them and renumber
def drop(o):
    import numpy as np; from PIL import Image
    P=sorted(o.glob('[0-9][0-9][0-9].jpg')); I=[np.asarray(Image.open(p).convert('L').resize((320,180),Image.BILINEAR),'f4') for p in P]; d=[9e9]+[float(np.abs(a-b).mean()) for a,b in zip(I,I[1:])]; m=float(np.median(d)); k=[p for p,x in zip(P,d) if x>=max(.05,.22*m)]
    [p.unlink() for p in P if p not in k]; [p.rename(o/f'{i:03d}.jpg') for i,p in enumerate(k)]
def one(l):
    k,i,s,d=l.split()[:4]; v=V[i]; f=M/f'{i}.mp4'; C[k]=[i,v['user'],v['page']]
    
    for n in range(8):
        if f.exists(): break
        r=subprocess.run(['curl','-sSL','-f','-m','200','-A','youtube-video-pipeline/1.0','-o',str(f)+'.p',v['u']]).returncode
        if r==0: Path(str(f)+'.p').rename(f)
        else: time.sleep(12)
    o=F/k
    if not o.exists(): o.mkdir(); subprocess.run(['ffmpeg','-v','error','-ss',s,'-t',d,'-i',str(f),'-vf',conf(f)+(f'scale=1920:1080:flags=lanczos,crop={CROP[k]},' if k in CROP else '')+'scale=1920:1080:force_original_aspect_ratio=increase:flags=lanczos,crop=1920:1080','-q:v','4','-start_number','0',str(o/'%03d.jpg')])
    if k in BAKED: drop(o); drop(o)
    return k,len(list(o.glob('*.jpg')))
L=[l for l in (R/'tools/clips.tsv').read_text().splitlines() if l.strip()]
with ThreadPoolExecutor(2) as e:
    for r in e.map(one,L): print(*r,end=' · ',flush=True)
json.dump(C,open(M/'credits.json','w'),indent=0); json.dump({p.name:len(list(p.glob('*.jpg'))) for p in F.iterdir() if p.is_dir()},open(R/'film/clips.json','w'));print('END')
