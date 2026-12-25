"""tools/bright.py <dir> [segments] : shots that start or stay nearly empty/dark (mean of the brightest 8% of the picture), so no line begins on a blank frame"""
import sys,json,os,subprocess,numpy as np
from concurrent.futures import ThreadPoolExecutor
D=sys.argv[1]; S=json.load(open('build/shots.json')); ks=[int(x) for x in sys.argv[2:]] or sorted(int(f[:-4]) for f in os.listdir(D) if f.endswith('.mp4') and 'tmp' not in f)
def g(k):
    a=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-threads','1','-i',f'{D}/{k}.mp4','-vf','fps=5,scale=96:54,format=gray','-f','rawvideo','-'],capture_output=True).stdout,'u1').reshape(-1,54*96).astype('f4'); a=np.sort(a,1); return [(k*1285/30+i/5,float(r[-415:].mean())) for i,r in enumerate(a)]
B=sorted(x for l in ThreadPoolExecutor(4).map(g,ks) for x in l)
for s in S:
    q=[b for t,b in B if s['a']+.25<=t<s['b']-.2]
    if q and (np.mean(q)<48 or np.mean(q[:3])<38): print(f"{s['a']:.1f} p{s['part']} {str(s['at'])[:26]} mean {np.mean(q):.0f} first {np.mean(q[:3]):.0f} of {s['b']-s['a']:.1f}s")
