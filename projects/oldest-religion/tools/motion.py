#!/usr/bin/env python3
"""tools/motion.py <dir> <segment...> : reads each segment at 160x90 grey and lists jumps inside shots, black stretches and freezes."""
import sys,json,subprocess,os,numpy as np
from concurrent.futures import ThreadPoolExecutor
D=sys.argv[1]; S=json.load(open('build/shots.json')); cut=np.array([s['a']*30 for s in S]+[s['b']*30 for s in S])
def nm(f): t=f/30; return next((f"p{s['part']} {str(s['at'])[:28]}" for s in S if s['a']<=t<s['b']),'?')
def seg(k):
    r=subprocess.run(['ffmpeg','-v','error','-i',f'{D}/{k}.mp4','-vf','scale=160:90,format=gray','-f','rawvideo','-'],capture_output=True).stdout
    a=np.frombuffer(r,'u1').reshape(-1,90,160).astype('f4'); o=[]; b=k*1285; m=a.mean((1,2)); d=np.abs(np.diff(a,axis=0)).mean((1,2)) if len(a)>1 else np.zeros(0)
    for i in range(3,len(d)-3):
        nb=np.median(np.r_[d[i-3:i],d[i+1:i+4]]); f=b+i+1
        if d[i]>max(2.2,nb*3.2) and np.abs(cut-f).min()>8: o.append(f'{f/30:.2f}s jump {d[i]:.1f} (around {nb:.1f}) {nm(f)}')
    for nme,c in (('dark',m<3.2),('still',np.r_[d<.012,False])):
        n=0
        for i,x in enumerate(np.r_[c,False]):
            if x: n+=1
            else:
                if n>=(12 if nme=='dark' else 20): o.append(f'{(b+i-n)/30:.2f}s {nme} {n} frames {nm(b+i-n)}')
                n=0
    return k,len(a),o
ks=[int(x) for x in sys.argv[2:]] or sorted(int(f[:-4]) for f in os.listdir(D) if f.endswith('.mp4') and 'tmp' not in f); T=0
with ThreadPoolExecutor(4) as p:
    for k,n,o in p.map(seg,ks): T+=n; print(k,n,*(['ok'] if not o else ['']+o),sep='\n  ' if o else ' ')
print('frames',T)
