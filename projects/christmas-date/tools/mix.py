"""Voice + ducked music + effects -> audio/mix.wav at -14 LUFS. Works in 10 s blocks to stay small in memory. Needs audio/mus.npy and fx.npy from sound.py.
MUSIC / FX: how far (dB) the bed and the effects sit under the voice while he speaks."""
import numpy as np,subprocess,json,re
from pathlib import Path
from scipy.signal import lfilter
MUSIC,FX=24.0,24.0
R=Path(__file__).resolve().parents[1]; A=R/'audio'; SR=48000; TL=json.load(open(R/'film/words.json')); OFF=TL['off']; DUR=TL['dur']; N=int(SR*DUR); db=lambda g:10**(g/20); L=lambda x:round(float(20*np.log10(x)),1)
mus=np.load(A/'mus.npy',mmap_mode='r'); fx=np.load(A/'fx.npy',mmap_mode='r'); v=np.zeros(N,'f4'); lv=[]
for i,o in enumerate(OFF):
    raw=subprocess.run(['ffmpeg','-v','error','-i',str(R/f'vo/raw/part{i+1}.mp3'),'-ar',str(SR),'-ac','1','-f','f32le','-'],capture_output=True,check=True).stdout; x=np.frombuffer(raw,'<f4'); r=float(np.sqrt((x[np.abs(x)>1e-3]**2).mean())); lv.append(L(r)); a=int(o*SR); x=x[:N-a]*np.float32(.1/r); v[a:a+len(x)]+=x
print('voice level per recording dB',lv)
# speech envelope at 200 Hz
H=240; M=N//H; e=np.sqrt((v[:M*H].reshape(M,H)**2).mean(1)); k=lambda T:np.exp(-1/(200*T)); e=np.clip(lfilter([1-k(.10)],[1,-k(.10)],e)/.05,0,1); e=np.maximum.reduce([np.roll(e,q) for q in range(-22,61,6)]); e=lfilter([1-k(.25)],[1,-k(.25)],e)
P=lambda x,g=1:sum(float((np.asarray(x[a:a+SR*10],'f4')**2).sum()) for a in range(0,len(x),SR*10))
B=[int(o*SR) for o in OFF]+[N]; gp=[.1*db(-MUSIC+5)/np.sqrt(P(mus[a:z])/(2*(z-a))) for a,z in zip(B,B[1:])]
tt=[0]; gg=[gp[0]]
for i in range(1,8): tt+=[B[i]-SR//2,B[i]+SR//2]; gg+=[gp[i-1],gp[i]]
pw=n=0
for a in range(0,N,SR*10): q=np.asarray(fx[a:a+SR*10]); m=np.abs(q).max(1)>.004; pw+=float((q[m]**2).sum()); n+=2*int(m.sum())
gf=.1*db(-FX+3)/np.sqrt(pw/n); S=np.zeros((8,2)); F=np.zeros(2); mxf=0; tb=np.arange(M)*H
with open(A/'mix.f32','wb') as out:
    for a in range(0,N,SR*10):
        z=min(N,a+SR*10); t=np.arange(a,z); ee=np.interp(t,tb,e); f=np.minimum(1,(N-t)/(SR*2.6)); m=np.asarray(mus[a:z])*(np.interp(t,tt,gg)*(1-ee*(1-db(-5)))*f)[:,None]; q=np.asarray(fx[a:z])*(gf*(1-ee*(1-db(-3)))*f)[:,None]
        sp=ee>.9; pi=max(i for i in range(8) if B[i]<=a); S[pi]+=[(m[sp]**2).sum(),2*sp.sum()]; on=np.abs(q).max(1)>.0006; F+=[(q[on]**2).sum(),2*on.sum()]; mxf=max(mxf,np.abs(q).max()); (v[a:z,None]+m+q).astype('<f4').tofile(out)
print('music under speech dB per part',[L(.1/np.sqrt(p/n)) for p,n in S],'| effects while sounding',L(.1/np.sqrt(F[0]/F[1])),'| loudest effect peak vs voice level',L(.1/mxf))
c=['ffmpeg','-hide_banner','-y','-f','f32le','-ar',str(SR),'-ac','2','-i',str(A/'mix.f32')]
def meas(af):
    o=subprocess.run(c+['-af',af+'ebur128=peak=true','-f','null','-'],capture_output=True,text=True).stderr; o=o[o.rindex('Summary'):]; return float(re.search(r'I:\s+(-?[\d.]+)',o)[1]),float(re.search(r'Peak:\s+(-?[\d.]+)',o)[1])
g=-14-meas('')[0]; lim=lambda:f'volume={g:.2f}dB,alimiter=limit=0.79:attack=3:release=80:level=false'; g+=-14-meas(lim()+',')[0]; I,pk=meas(lim()+',')
subprocess.run(c+['-v','error','-af',lim(),'-c:a','pcm_s24le',str(A/'mix.wav')],check=True); (A/'mix.f32').unlink(); print('master LUFS',I,'true peak',pk,'gain',round(g,2))
