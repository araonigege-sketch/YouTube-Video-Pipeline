"""quick character of each track: length, brightness, onsets per s, minor/major guess, level spread"""
import numpy as np,subprocess
from pathlib import Path
from concurrent.futures import ProcessPoolExecutor
M=Path(__file__).resolve().parents[1]/'media/music'
MA=np.array([6.35,2.23,3.48,2.33,4.38,4.09,2.52,5.19,2.39,3.66,2.29,2.88]);MI=np.array([6.33,2.68,3.52,5.38,2.6,3.53,2.54,4.75,3.98,2.69,3.34,3.17])
def f(p):
    x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',str(p),'-ar','11025','-ac','1','-f','f32le','-'],capture_output=True).stdout,'<f4'); d=len(x)/11025; n=2048; F=x[:len(x)//n*n].reshape(-1,n)[:3000]*np.hanning(n); S=np.abs(np.fft.rfft(F,axis=1)); fr=np.fft.rfftfreq(n,1/11025); c=(S*fr).sum(1)/(S.sum(1)+1e-9)
    fl=np.maximum(np.diff(np.log1p(S*20),axis=0),0).sum(1); on=(fl[1:-1]>np.maximum(fl[:-2],fl[2:]))&(fl[1:-1]>fl.mean()*1.35); e=20*np.log10(np.sqrt((F**2).mean(1))+1e-5)
    ch=np.zeros(12); 
    for i,q in enumerate(fr):
        if 80<q<2000: ch[int(round(12*np.log2(q/440)))%12]+=S[:,i].mean()
    a=max(np.corrcoef(ch,np.roll(MA,k))[0,1] for k in range(12)); b=max(np.corrcoef(ch,np.roll(MI,k))[0,1] for k in range(12))
    return f"{p.stem[:30]:30} {d:4.0f}s bright {np.median(c):5.0f} onsets {on.sum()/min(d,3000*n/11025):.2f} {'maj' if a>b else 'min'} {abs(a-b):.2f} spread {np.percentile(e,90)-np.percentile(e,20):.0f}"
with ProcessPoolExecutor(2) as ex:
    for r in ex.map(f,sorted(M.glob('*.mp3'))): print(r)
