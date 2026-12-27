#!/usr/bin/env python3
"""tools/black.py <segment...> : every run of (nearly) black frames, even a single one, with the brightness either side."""
import subprocess,sys,json,numpy as np
S=json.load(open('build/shots.json'))
for k in map(int,sys.argv[1:]):
    r=subprocess.run(['ffmpeg','-v','error','-threads','1','-i',f'renders/seg/{k}.mp4','-vf','scale=64:36,format=gray','-f','rawvideo','-'],capture_output=True).stdout
    a=np.frombuffer(r,'u1').reshape(-1,36*64).astype(float);m=a.mean(1);hi=np.percentile(a,99,axis=1);d=(m<3)&(hi<24);i=0
    while i<len(d):
        if d[i]:
            j=i
            while j<len(d) and d[j]: j+=1
            f=k*1285+i;print(f'{k} frame {f} {f/30:.2f}s {j-i} black frames, before {m[i-1] if i else -1:.1f} after {m[j] if j<len(m) else -1:.1f}',[s["at"] for s in S if s["a"]<=f/30<s["b"]][-1:]);i=j
        else: i+=1
    print(k,len(a),'frames checked',flush=True)
