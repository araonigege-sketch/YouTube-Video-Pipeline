"""Trim scene starts and ends in media/pd/shots.json that are still blended with the neighbouring scene (dissolves), so plan/fit.py
never places a shot on a half-faded frame. Run it right after the scene scan, before placing shots.
  python tools/trim_dissolves.py projects/<slug> <youtube id> [<id> ...]"""
import json,sys,cv2,numpy as np
from pathlib import Path
P=Path(sys.argv[1])/'media/pd'; J=json.load(open(P/'shots.json')); W=(160,90)
from concurrent.futures import ProcessPoolExecutor
def run(name):
    c=cv2.VideoCapture(str(P/name)); fps=c.get(5); F=[]
    while c.grab():
        ok,f=c.retrieve(); F.append(cv2.GaussianBlur(cv2.resize(cv2.cvtColor(f[:int(f.shape[0]*.84)],6),W,interpolation=3),(0,0),1.2).astype(np.float32).ravel())
    N=len(F); at=lambda t:F[min(N-1,max(0,int(round(t*fps))))]
    def frac(t,p,q):      # share of neighbour p inside frame t, whose clean picture is q
        x,a,b=at(t)-at(q),at(p)-at(q),0
        d=float(a@a); return float(x@a)/d if d>160*90*60 else 0
    out=[]; S=J[name]
    for i,s in enumerate(S):
        a,b=s['s'],s['e']; a0,b0=a,b
        if a>0.7 and b-a>1:
            while a-a0<1.0 and max(frac(a+.02,a0-.5,a+.35),frac(a+.02,a0-1.0,a+.35))>.09: a=round(a+.05,3)
        if b<N/fps-.7 and b-a>1:
            while b0-b<1.0 and max(frac(b-.03,b0+.5,b-.35),frac(b-.03,b0+1.0,b-.35))>.09: b=round(b-.05,3)
        if a-a0>=.95: a=round(a0+.4,3)
        if b0-b>=.95: b=round(b0-.4,3)
        out.append({**s,'s':a,'e':b} if b-a>.8 else s)
    return name,out,[(s['s'],s['e'],o['s'],o['e']) for s,o in zip(S,out) if s!=o]
if __name__=='__main__':
    ids=sys.argv[2:]; todo=[k for k in J if any(i in k for i in ids)]
    with ProcessPoolExecutor(3) as ex:
        for n,o,d in ex.map(run,todo):
            J[n]=o; print(n[3:14],flush=True) or print(n[3:14],len(o),' '.join(f'{a}-{b}>{c}-{e}' for a,b,c,e in d))
    K=json.load(open(P/'shots.json')); K.update({k:J[k] for k in todo}); J=K
    json.dump(J,open(P/'shots.json','w'),indent=1)
