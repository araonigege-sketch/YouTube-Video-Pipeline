"""tools/joints.py : measures the step between the last frame of each segment and the first of the next against its neighbours. A jump inside a shot means the two were drawn from different versions of the film."""
import glob,json,subprocess,os,numpy as np
from concurrent.futures import ThreadPoolExecutor
S=json.load(open('build/shots.json'))
def rd(f,a): return np.frombuffer(subprocess.run(['ffmpeg','-v','error',*a,'-i',f,'-frames:v','4','-vf','scale=480:270,format=gray','-f','rawvideo','-'],capture_output=True).stdout,'u1').reshape(-1,270,480).astype('f4')
def g(s):
    a,b=(f'renders/seg/{i}.mp4' for i in(s,s+1))
    if not(os.path.exists(a) and os.path.exists(b)): return s,None
    x=np.concatenate([rd(a,['-ss',f'{1281/30+.001:.4f}']),rd(b,[])]);return s,np.abs(np.diff(x,axis=0)).mean((1,2))
with ThreadPoolExecutor(2) as e:
    for s,d in e.map(g,range(len(glob.glob("renders/seg/*.mp4"))-1)):
        if d is None: continue
        t=(s+1)*1285/30;m=len(d)-4;r=d[m]/(np.median(np.delete(d,m))+.15);print('!!' if r>1.6 else 'ok',s,s+1,f'{t:.2f}s',np.round(d,1).tolist(),'near a cut' if min(abs(q['a']-t) for q in S)<.15 else '')
