#!/usr/bin/env python3
"""tools/flash.py <segments…> : finds single frames that differ from BOTH neighbours in any small area (titles that blink, a wrong picture for one frame)."""
import subprocess,sys,numpy as np,json
from concurrent.futures import ThreadPoolExecutor
S=json.load(open('build/shots.json'));w,h,B=320,180,20
def rd(i):
    r=subprocess.run(['ffmpeg','-v','error','-threads','1','-i',f'renders/seg/{i}.mp4','-vf',f'scale={w}:{h}','-pix_fmt','gray','-f','rawvideo','-'],capture_output=True).stdout
    return np.frombuffer(r,np.uint8).reshape(-1,h,w).astype(np.int16)
def one(i):
    f=rd(i);out=[]
    M=np.zeros(len(f));C=np.zeros(len(f),int)
    for k in range(1,len(f)-1):
        a,b,c=f[k-1],f[k],f[k+1]
        d=np.minimum(abs(b-a),abs(b-c))-abs(c-a);d=np.maximum(d,0).reshape(h//B,B,w//B,B).mean((1,3));M[k]=d.max();C[k]=(d>3).sum()
    for k in range(1,len(f)-1):
        near=[M[j] for j in range(max(1,k-7),min(len(f)-1,k+8)) if abs(j-k)>1]
        if M[k]>3 and M[k]>4*max(near):
            t=(i*1285+k)/30;s=[x for x in S if x['a']<=t<x['b']];out.append((round(t,3),i*1285+k,round(float(M[k]),1),int(C[k]),str(s[0]['part'])+' '+s[0]['at'] if s else ''))
    return out
with ThreadPoolExecutor(4) as e:
    for i,o in zip(sys.argv[1:],e.map(one,map(int,sys.argv[1:]))):
        for x in o:print(i,*x)
print('END')
