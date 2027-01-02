"""tools/stall.py : a section whose last one to three frames hardly move while the picture is moving (a hitch at the seam; the encoder ran out of bits). Mend with tools/mend.sh <last frame of the section>."""
import subprocess,glob,json,numpy as np
from concurrent.futures import ThreadPoolExecutor
P=1285;K=len([f for f in glob.glob('renders/seg/*.mp4') if 'tmp' not in f]);S=json.load(open('build/shots.json'))
def rd(s,a,n): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-threads','1',*a,'-i',f'renders/seg/{s}.mp4','-frames:v',str(n),'-vf','scale=960:540,format=gray','-f','rawvideo','-'],capture_output=True).stdout,'u1').reshape(-1,540,960).astype('f4')
def g(s):
    A=rd(s,['-ss',f'{1276/30-.004:.4f}'],9);B=rd(s+1,[],6);d=np.abs(np.diff(np.concatenate([A,B]),axis=0)).mean((1,2));return s,len(A),d
with ThreadPoolExecutor(4) as e: R=list(e.map(g,range(K-1)))
n=0
for s,m,d in R:
    ref=np.median(np.r_[d[:5],d[9:]]);low=min(d[6],d[7]);bad=low<.6*ref and d[8]>1.25*max(low,.1) and ref>.25
    n+=bad;t=(s+1)*P/30
    if bad: print('!!',s,(s+1)*P-1,f'{t:.2f}s',np.round(d,2).tolist(),next((q['at'][:24] for q in S if q['a']<=t<q['b']),''))
print(K-1,'seams,',n,'with a hitch')
