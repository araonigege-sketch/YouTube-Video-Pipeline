"""tools/repeats.py : frames repeated on a regular beat in the footage used by the film (24/25 fps shown at 30 = stutter). Must print 0 clips."""
import json,glob,numpy as np
from PIL import Image
from concurrent.futures import ProcessPoolExecutor as T
u={}
for s in json.load(open('build/shots.json')):
    if s['kind']=='clip': u.setdefault(s['use'][0].split('@')[0],[]).append(s['b']-s['a'])
def f(k):
    F=sorted(glob.glob(f'film/clip/{k}/*.jpg'))[:int(max(u[k])*30)+2]
    I=[np.asarray(Image.open(p).convert('L').resize((320,180),Image.BILINEAR),'f4') for p in F];d=np.array([np.abs(a-b).mean() for a,b in zip(I,I[1:])]);z=np.flatnonzero(d<max(.05,.22*np.median(d))) # relative, so repeats baked into the source file (re-compressed) are caught too
    g=np.diff(z);return k,len(d),len(z),float(np.median(d)),len(z)>=4 and np.mean(np.isin(g,(2,3,4,5,6)))>.5
if __name__=='__main__':
    with T(4) as e: R=list(e.map(f,u))
    B=[r for r in R if r[4]]
    for r in B: print(*r)
    print(len(B),'clips repeat frames on a beat, of',len(R),'| most still frames:',sorted([(r[2],r[0]) for r in R])[-5:])
