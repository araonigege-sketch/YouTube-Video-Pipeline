"""Voice + music + effects -> audio/mix.wav at -14 LUFS, in 10 s blocks. Needs audio/mus.npy (score.py) and fx.npy (sound.py).
MUSIC / FX: how far (dB) music and effects sit under the voice while he speaks; both rise a little in the pauses."""
import numpy as np,subprocess,json,re
from pathlib import Path
from scipy.signal import lfilter
MUSIC,FX=24.0,28.0
R=Path(__file__).resolve().parents[1]; A=R/'audio'; SR=48000; DUR=json.load(open(R/'film/words.json'))['dur']; N=int(SR*DUR); db=lambda g:10**(g/20); L=lambda x:round(float(20*np.log10(x)),1)
mus=np.load(A/'mus.npy',mmap_mode='r'); fx=np.load(A/'fx.npy',mmap_mode='r'); x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',str(R/'vo/narration.wav'),'-ar',str(SR),'-ac','1','-f','f32le','-'],capture_output=True,check=True).stdout,'<f4'); v=np.zeros(N,'f4'); v[:len(x)]=x[:N]*np.float32(.1/np.sqrt((x[np.abs(x)>1e-3]**2).mean()))
H=240; M=N//H; e=np.sqrt((v[:M*H].reshape(M,H)**2).mean(1)); k=lambda T:np.exp(-1/(200*T)); e=np.clip(lfilter([1-k(.10)],[1,-k(.10)],e)/.05,0,1); e=np.maximum.reduce([np.roll(e,q) for q in range(-22,61,6)]); e=lfilter([1-k(.25)],[1,-k(.25)],e); tb=np.arange(M)*H
def rms(q,th):
    p=n=0
    for a in range(0,N,SR*10): s=np.asarray(q[a:a+SR*10]); m=np.abs(s).max(1)>th; p+=float((s[m]**2).sum()); n+=2*int(m.sum())
    return np.sqrt(p/n)
gm=.1*db(-MUSIC+5)/rms(mus,1e-4); gf=.1*db(-FX+3)/float(np.median([np.sqrt((s[np.abs(s).max(1)>.002]**2).mean()) for a in range(0,N,SR*10) if (np.abs(s:=np.asarray(fx[a:a+SR*10])).max(1)>.002).sum()>SR])); Z=np.zeros((0,3)); mx=0
with open(A/'mix.f32','wb') as out:
    for a in range(0,N,SR*10):
        z=min(N,a+SR*10); ee=np.interp(np.arange(a,z),tb,e)[:,None].astype('f4'); m=np.asarray(mus[a:z])*np.float32(gm)*(1-ee*np.float32(1-db(-5))); q=np.asarray(fx[a:z])*np.float32(gf)*(1-ee*np.float32(1-db(-3)))
        sp=ee[:,0]>.9; Z=np.vstack([Z,[(m[sp]**2).sum(),(q[sp]**2).sum(),2*sp.sum()]]); mx=max(mx,float(np.abs(q).max())); (v[a:z,None]+m+q).astype('<f4').tofile(out)
S=[Z[i:i+12].sum(0) for i in range(0,len(Z),12)]; print('under speech, per 2 min: music',[L(.1/np.sqrt(s[0]/s[2])) for s in S],'effects',[L(.1/np.sqrt(s[1]/s[2]+1e-12)) for s in S],'loudest effect vs voice',L(.1/mx))
c=['ffmpeg','-hide_banner','-y','-f','f32le','-ar',str(SR),'-ac','2','-i',str(A/'mix.f32')]
def meas(af):
    o=subprocess.run(c+['-af',af+'ebur128=peak=true','-f','null','-'],capture_output=True,text=True).stderr; o=o[o.rindex('Summary'):]; return float(re.search(r'I:\s+(-?[\d.]+)',o)[1]),float(re.search(r'Peak:\s+(-?[\d.]+)',o)[1])
g=-14-meas('')[0]; lim=lambda:f'volume={g:.2f}dB,alimiter=limit=0.79:attack=3:release=80:level=false'; g+=-14-meas(lim()+',')[0]
subprocess.run(c+['-v','error','-af',lim(),'-c:a','pcm_s24le',str(A/'mix.wav')],check=True); (A/'mix.f32').unlink(); print('gain',round(g,2),'final',meas.__name__ and subprocess.run(['ffmpeg','-hide_banner','-i',str(A/'mix.wav'),'-af','ebur128=peak=true','-f','null','-'],capture_output=True,text=True).stderr[-330:].split())
