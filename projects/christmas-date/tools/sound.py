"""Original score + synthesized effects + mix. No outside recordings. -> audio/mix.wav (voice, ducked music, sfx), -14 LUFS."""
import numpy as np,subprocess,json
from pathlib import Path
from scipy.signal import butter,sosfilt,lfilter,fftconvolve
R=Path(__file__).resolve().parents[1]; A=R/'audio'; A.mkdir(exist_ok=True); SR=48000; DUR=95.4; N=int(SR*DUR); rng=np.random.default_rng(11)
bp=lambda x,lo,hi,o=2:sosfilt(butter(o,[lo,hi],'bandpass',fs=SR,output='sos'),x); lp=lambda x,f,o=2:sosfilt(butter(o,f,'lowpass',fs=SR,output='sos'),x); hp=lambda x,f,o=2:sosfilt(butter(o,f,'highpass',fs=SR,output='sos'),x)
db=lambda g:10**(g/20); mus=np.zeros((N,2)); fx=np.zeros((N,2)); wet=np.zeros((N,2))
def put(b,t,x,g,pan=0,send=0):
    i=int(t*SR); n=min(len(x),N-i)
    if n<=0: return
    s=np.stack([x[:n]*np.sqrt((1-pan)/2),x[:n]*np.sqrt((1+pan)/2)],1)*1.414*db(g); b[i:i+n]+=s
    if send: wet[i:i+n]+=s*send
mid=lambda m:440*2**((m-69)/12)
def pluck(m,d=2.6,br=.5):
    f=mid(m); P=SR/f; k=int(P-.5); x=np.zeros(int(SR*d)); e=rng.uniform(-1,1,k); e=lfilter([1-br*.0-.45,.45],[1],e); e-=np.roll(e,k//5)*.7; x[:k]=e; fr=P-.5-k; a=np.zeros(k+2); a[0]=1; g=.9965**(110/f*1.0+.4); a[k]=-g*(.5+.5*(1-fr)*.0+0); a[k+1]=-g*.5
    y=lfilter([1],a,x); y=hp(y,70); y=y*np.minimum(1,np.arange(len(y))[::-1]/(SR*.2)); y+= .35*bp(y,250,900); return y/np.abs(y).max()
def drum(low=True):
    n=int(SR*.9); t=np.arange(n)/SR
    if low: x=np.sin(2*np.pi*(62*t+9*(1-np.exp(-t*22))/22*8))*np.exp(-t*6.5)+.25*bp(rng.standard_normal(n),120,900)*np.exp(-t*45)
    else: x=bp(rng.standard_normal(n),900,5200)*np.exp(-t*38)+.3*np.sin(2*np.pi*310*t)*np.exp(-t*30)
    return x/np.abs(x).max()
def pad(ms,d,a=1.6,rl=2.2,cut=900):
    n=int(SR*d); t=np.arange(n)/SR; x=np.zeros(n)
    for m in ms:
        for c in (-.06,0,.07):
            f=mid(m+c); ph=rng.random()*6
            for h in range(1,9): x+=np.sin(2*np.pi*f*h*t+ph*h+.35*np.sin(2*np.pi*(4.6+c)*t+h*.1)*min(1,h*.3))/h**1.45
    x=lp(x,cut); return x/np.abs(x).max()*np.minimum(1,t/a)*np.minimum(1,(d-t)/rl)
# ---- score: D dorian/phrygian colour, 84 bpm
b=60/84; D=50
def line(t0,seq,g=-17,step=b/2,pan=-.2):
    for i,m in enumerate(seq):
        if m is not None: put(mus,t0+i*step+rng.uniform(0,.012),pluck(m,2.4),g+rng.uniform(-2,1)+(1.5 if i%4==0 else 0),pan+.1*rng.uniform(-1,1),.5)
for t,ms,d,g in [(0,[38,45,50],8,-17),(7.2,[38,45,53],7,-19),(14,[34,41,50],5,-20),(18.6,[36,43,52],5,-20),(23,[38,45,50],8,-19),(30.7,[38,45,50,54],4.2,-15),(33.8,[43,50,58],7,-21),(40.5,[45,52,57],5,-19),(48.4,[38,45,53],8,-19),(55.8,[34,41,53,58],5,-16),(60,[33,45,52],8,-20),(67.2,[38,50,53],4,-19),(70,[31,43,50],5,-19),(74,[36,43,55],4.6,-18),(78,[26,38,45,51],6,-15),(82.6,[34,46,53],6,-17),(87.6,[33,45,49],4.2,-17),(91.2,[38,45,50,57],4.6,-15)]: put(mus,t,pad(ms,d),g,0,.6)
A1=[50,None,57,53,55,None,53,52,50,None,48,None,50,None,None,None]; A2=[62,60,58,57,55,None,57,None,53,55,57,None,50,None,None,None]; A3=[45,None,50,52,53,None,52,50,48,None,50,None,45,None,None,None]
line(2.6,A3,-18); line(7.7,A1); line(14.0,A2,-18); line(19.7,A1,-18); line(33.8,A3,-18); line(39.0,A1[:8],-19); line(52.0,A2[:12],-18); line(56.0,[50,53,57,62,65,62,57,53,58,None,57,None],-16,b/2*.9); line(61.0,A1,-17); line(66.9,A3,-18); line(74.0,[57,58,60,62,64,65,67,69,70,None,69,None],-18,b/2*.95); line(83.0,A3[:12],-18); line(91.3,[50,None,57,None,62,None],-15)
def beat(t0,t1,pat,g=0):
    t=t0;i=0
    while t<t1:
        p=pat[i%len(pat)]
        if p=='D': put(mus,t,drum(),-15+g,0,.25)
        if p=='t': put(mus,t,drum(False),-26+g,.25,.35)
        t+=b/2;i+=1
beat(14,22.6,'D.tDt.t.'); beat(28.8,30.7,'DtDtDtDt',2); beat(56.2,59.8,'D.tDtt'); beat(61.6,67,'D.tDt.t.',-1); beat(70,77.6,'D.tDttt.',-1)
for t in (45.4,46.5,47.5): put(mus,t,drum(),-9,0,.8)
for t in (0,78.1): put(mus,t,drum(),-9,0,1.0)
ir=np.stack([rng.standard_normal(int(SR*2.8))*np.exp(-np.arange(int(SR*2.8))/SR*2.3) for _ in 'LR'],1); ir=np.stack([lp(ir[:,i],4200) for i in (0,1)],1); ir/=np.sqrt((ir**2).sum(0)); rv=lambda w:np.stack([fftconvolve(w[:,i],ir[:,i])[:N] for i in (0,1)],1); mus+=rv(wet)*.55; wet[:]=0
# ---- effects
def paper(d=.5,br=1.):
    n=int(SR*d); x=bp(rng.standard_normal(n),700*br,6500*br); gr=lp(np.abs(rng.standard_normal(n)),45); t=np.arange(n)/SR; x*=np.sin(np.pi*np.clip(t/d,0,1))**.8*(.4+gr/gr.max()); return x/np.abs(x).max()
def whoosh(d,lo=180,hi=1900):
    n=int(SR*d); x=rng.standard_normal(n); t=np.arange(n)/SR; a,b2=lp(x,lo,1),lp(x,hi,1); k=np.sin(np.pi*t/d)**2; y=(a/a.std()*(1-k)+b2/b2.std()*k)*k; return y/np.abs(y).max()
def thump():
    n=int(SR*.4); t=np.arange(n)/SR; x=np.sin(2*np.pi*(85*t-60*t*t))*np.exp(-t*13)+.35*lp(rng.standard_normal(n),1500)*np.exp(-t*60); return x/np.abs(x).max()
def shim(d=1.8,b0=1400):
    n=int(SR*d); t=np.arange(n)/SR; x=sum(np.sin(2*np.pi*b0*r*t+i)*np.exp(-t*(1.8+i*.6)) for i,r in enumerate((1,1.5,2.01,2.67,3.2))); return x/np.abs(x).max()*np.minimum(1,t/.02)
def tick():
    n=int(SR*.05); t=np.arange(n)/SR; x=bp(rng.standard_normal(n),1500,6000)*np.exp(-t*160); return x/np.abs(x).max()
W=lambda t,d,g=-27,p=0:put(fx,t,whoosh(d),g,p,.3)
for t in (7.75,14.0,16.75,17.95,18.95,20.05,22.95,33.5,59.7,60.0,60.3,60.6,60.9,61.25,91.2): put(fx,t+.12,paper(.65),-21,rng.uniform(-.3,.3),.15)
W(1.9,2.6,-22); W(43.1,1.6,-24); W(55.9,3.6,-24); W(82.3,2.6,-24); W(28.1,.9,-26); W(66,1.2,-29); W(88.7,1.4,-25)
for t in (4.35,31.35,47.65,47.9): put(fx,t,thump(),-13,0,.4); put(fx,t-.25,paper(.35,.8),-22,0)
put(fx,7.4,thump(),-16,0,.3); put(fx,8.0,thump(),-24)
for t,g in ((9.6,-34),(28.25,-31),(32.4,-29),(59.45,-31),(66.6,-32),(77.1,-32),(44.0,-32)): put(fx,t,shim(),g,.1,.7)
for i in range(9):
    d=.12; n=int(SR*d); put(fx,12.28+i*.15,bp(rng.standard_normal(n),2200,7500)*np.sin(np.pi*np.arange(n)/n),-41,.1)
n=int(SR*2.3); t=np.arange(n)/SR; hv=np.zeros(n)
for k in range(150):
    i=int(rng.uniform(0,2.15)*SR); h=thump()[:int(SR*.09)]; hv[i:i+len(h)]+=h[:max(0,n-i)]*rng.uniform(.2,.6)
cr=bp(rng.standard_normal(n),350,2400)*(1+.5*lp(rng.standard_normal(n),3)/.01*.01); env=np.minimum(1,t/.25)*np.minimum(1,(2.3-t)/.4); put(fx,28.75,hv/np.abs(hv).max()*env,-17,0,.2); put(fx,28.75,cr/np.abs(cr).max()*env,-22,0,.4)
for i in range(16): put(fx,65.75+1.25*(1-(1-i/16)**.5)*1.0,tick(),-25,.1)
for i in range(1,10): put(fx,75.0+2.2*(.5-np.arcsin(1-2*min(.98,i/9))/np.pi),tick(),-24,.2,.3)
for t in (70.9,71.7,72.9): n=int(SR*.5); q=np.arange(n)/SR; put(fx,t,(np.sin(2*np.pi*(520+60*q)*q)+.6*np.sin(2*np.pi*1290*q))*np.exp(-q*7),-36,0,.6)
fx+=rv(wet)*.5
# ---- voice, duck, master
subprocess.run(['ffmpeg','-v','error','-y','-i',str(R/'vo/raw/part1.mp3'),'-ar',str(SR),'-ac','1','-f','f32le',str(A/'vo.f32')],check=True)
v=np.fromfile(A/'vo.f32','<f4').astype(float); v=np.pad(v,(0,max(0,N-len(v))))[:N]; r=lambda x:np.sqrt((x[np.abs(x)>1e-3]**2).mean())
e=np.sqrt(np.maximum(0,lfilter([1-np.exp(-1/(SR*.12))],[1,-np.exp(-1/(SR*.12))],v**2))); e=np.clip(e/(r(v)*.5),0,1); e=np.maximum.reduce([np.roll(e,k) for k in (-4800,0,4800,9600)]); e=lfilter([1-np.exp(-1/(SR*.15))],[1,-np.exp(-1/(SR*.15))],e)
mus*=r(v)*db(-12.5)/r(mus); fx*=db(-1.5)*r(v)/.1; mus*=(1-e*(1-db(-6)))[:,None]; fx*=(1-e*(1-db(-3)))[:,None]; f=np.minimum(1,np.arange(N)[::-1]/(SR*.9))[:,None]; mix=v[:,None]+(mus+fx)*f
print('voice/music under speech dB',round(20*np.log10(r(v)/np.sqrt((mus[e>.9]**2).mean())),1),'fx',round(20*np.log10(r(v)/r(fx)),1),'peak',round(np.abs(mix).max(),2)); mix/=max(1,np.abs(mix).max()); mix.astype('<f4').tofile(A/'mix.f32')
c=['ffmpeg','-hide_banner','-y','-f','f32le','-ar',str(SR),'-ac','2','-i',str(A/'mix.f32')]
o=subprocess.run(c+['-af','loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json','-f','null','-'],capture_output=True,text=True).stderr; j=json.loads(o[o.rindex('{'):o.rindex('}')+1])
subprocess.run(c+['-v','error','-af',f"loudnorm=I=-14:TP=-1.5:LRA=11:measured_I={j['input_i']}:measured_TP={j['input_tp']}:measured_LRA={j['input_lra']}:measured_thresh={j['input_thresh']}:offset={j['target_offset']}:linear=false",'-ar',str(SR),str(A/'mix.wav')],check=True); (A/'vo.f32').unlink(); (A/'mix.f32').unlink()
