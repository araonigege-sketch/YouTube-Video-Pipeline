"""tools/ends.py : the last frames of every redrawn stretch and of every segment, against their neighbours (an encoder can starve its very last frame). Fix a named frame with tools/mend.sh <frame>."""
import re,glob,subprocess,numpy as np
from concurrent.futures import ThreadPoolExecutor
P=1285;K=len([f for f in glob.glob("renders/seg/*.mp4") if "tmp" not in f]);N=round(__import__('json').load(open('film/words.json'))['dur']*30);E={s*P-1 for s in range(1,K)}
for f in glob.glob('build/redo*.log')+glob.glob('build/oldlogs/*.log')+glob.glob('build/ends*.log'):
    for m in re.finditer(r'segment (\d+): frames (\d+)\.\.(\d+)',open(f).read()): E.add(int(m[1])*P+int(m[3]))
E=sorted(e for e in E if 4<e<N-4)
def rd(F,n=1):
    r=subprocess.run(['ffmpeg','-v','error','-threads','1','-ss',str(max(0,(F%P)/30-.01)),'-i',f'renders/seg/{F//P}.mp4','-frames:v',str(n),'-vf','scale=960:540,format=gray','-f','rawvideo','-'],capture_output=True).stdout;return list(np.frombuffer(r,'u1').reshape(-1,540,960).astype('f4'))
def fine(x): return float(np.abs(x[1:-1,1:-1]*4-x[:-2,1:-1]-x[2:,1:-1]-x[1:-1,:-2]-x[1:-1,2:]).mean()) # fine grain: a starved frame loses it
def g(e):
    F=[e-3,e-2,e-1,e,e+1,e+2];X=[]
    for a in F:
        y=rd(a) or rd(a);assert y,f'no frame {a}';X+=y
    v=[fine(x) for x in X];o=np.median([v[0],v[1],v[2],v[4],v[5]]);return e,v[3]/o,min(v[2],v[1])/o,[round(q,2) for q in v]
with ThreadPoolExecutor(4) as x: R=list(x.map(g,E))
B=[r for r in R if r[1]<.8]
for r in B: print('!!',r[0],f'{r[0]/30:.2f}s',round(r[1],2),r[3])
print(len(R),'ends,',len(B),'starved')
