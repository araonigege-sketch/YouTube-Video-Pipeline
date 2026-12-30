"""tools/splices.py : after tools/redo.sh, measures the step across both edges of every redrawn group in build/redo*.log against its neighbours. A jump inside a shot means old and new frames disagree."""
import re,glob,json,subprocess,numpy as np
from concurrent.futures import ThreadPoolExecutor
S=json.load(open('build/shots.json'));C=[int(s['a']*30) for s in S]
E=sorted({(int(m[1]),e) for f in glob.glob('build/redo*.log') for m in re.finditer(r'^redone .* segment (\d+): frames (\d+)\.\.(\d+)',open(f).read(),re.M) for e in(int(m[2]),int(m[3])+1) if 3<e<1281})
def g(q):
    s,e=q;r=subprocess.run(['ffmpeg','-v','error','-i',f'renders/seg/{s}.mp4','-vf',f"select='between(n,{e-4},{e+3})',scale=480:270,format=gray",'-fps_mode','passthrough','-f','rawvideo','-'],capture_output=True).stdout
    a=np.frombuffer(r,'u1').reshape(-1,270,480).astype('f4');d=np.abs(np.diff(a,axis=0)).mean((1,2));F=s*1285+e;return s,e,F,d
with ThreadPoolExecutor(4) as x: R=list(x.map(g,E))
bad=0
for s,e,F,d in R:
    r=d[3]/(np.median(np.delete(d,3))+.15); b=r>1.6; bad+=b; print('!!' if b else 'ok',s,e,f'{F/30:.2f}s',np.round(d,1).tolist(),max((q for q in S if q['a']*30<=F),key=lambda q:q['a'])['at'])
print(len(R),'edges,',bad,'to look at')
