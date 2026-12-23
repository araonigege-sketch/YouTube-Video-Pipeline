"""Soft dissolves in a project's owner clips (reel_scenes.py finds hard cuts only): the middle frame is the average of the frames either side.
  cd projects/<slug> && python3 ../../tools/find_dissolves.py <out.json>     → {file: [[start, end], ...]}; add them to media/pd/shots.json as scene boundaries (±0.45 s)"""
import subprocess,sys,json,numpy as np
from concurrent.futures import ThreadPoolExecutor
W,H,F=96,54,10
def run(f):
    r=subprocess.run(['ffmpeg','-v','error','-threads','2','-i',f'media/pd/{f}','-vf',f'fps={F},scale={W}:{H},format=gray','-f','rawvideo','-'],capture_output=True).stdout
    a=np.frombuffer(r,np.uint8).reshape(-1,H,W).astype(np.float32); out=[]
    for h in (3,5,8):
        A,B,M=a[:-2*h],a[2*h:],a[h:-h]
        d=np.sqrt(((A-B)**2).mean((1,2))); e=np.sqrt((((A+B)/2-M)**2).mean((1,2)))
        for i in np.where((d>14)&(e/np.maximum(d,1)<.16))[0]: out.append(float(i+h)/F)
    out=sorted(set(out)); g=[]
    for t in out:
        if g and t-g[-1][1]<.6: g[-1][1]=t
        else: g.append([t,t])
    return f,[[round(x,1),round(y,1)] for x,y in g]
import os
fs=[f for f in os.listdir('media/pd') if f.startswith('yt_') and f.endswith('.mp4')]
with ThreadPoolExecutor(3) as ex: R=dict(ex.map(run,fs))
json.dump(R,open(sys.argv[1],'w'))
for f,g in R.items(): print(f,len(g),g[:14])
