"""tools/splices.py : after tools/redo.sh, measures the step across both edges of every redrawn group in build/redo*.log against its neighbours. A jump inside a shot means old and new frames disagree."""
import re,glob,json,subprocess,numpy as np
from concurrent.futures import ThreadPoolExecutor
S=json.load(open('build/shots.json'));C=[int(s['a']*30) for s in S]
E=sorted({(int(m[1]),e) for f in glob.glob('build/redo*.log') for m in re.finditer(r'^redone .* segment (\d+): frames (\d+)\.\.(\d+)',open(f).read(),re.M) for e in(int(m[2]),int(m[3])+1) if 3<e<1281})
def seg(s): # one decode per segment, whatever the number of edges
    r=subprocess.run(['ffmpeg','-v','error','-threads','1','-i',f'renders/seg/{s}.mp4','-vf','scale=480:270,format=gray','-f','rawvideo','-'],stdout=subprocess.PIPE);a=np.frombuffer(r.stdout,'u1').reshape(-1,270,480);o=[]
    for t,e in E:
        if t==s: q=a[e-4:e+4].astype('f4');o.append((s,e,s*1285+e,np.abs(np.diff(q,axis=0)).mean((1,2))))
    return o
with ThreadPoolExecutor(4) as x: R=[r for o in x.map(seg,sorted({s for s,_ in E})) for r in o]
bad=0
for s,e,F,d in R:
    r=d[3]/(np.median(np.delete(d,3))+.15); b=r>1.6; bad+=b; print('!!' if b else 'ok',s,e,f'{F/30:.2f}s',np.round(d,1).tolist(),max((q for q in S if q['a']*30<=F),key=lambda q:q['a'])['at'])
print(len(R),'edges,',bad,'to look at')
