"""Effects chosen by the kind of shot, all synthesized here (no outside recordings) -> audio/fx.npy. Needs build/shots.json (tools/shots.mjs). Levels: tools/mix.py."""
import numpy as np,json,re
from pathlib import Path
from scipy.signal import butter,sosfilt,oaconvolve
R=Path(__file__).resolve().parents[1]; A=R/'audio'; A.mkdir(exist_ok=True); SR=48000; TL=json.load(open(R/'film/words.json')); DUR=TL['dur']; N=int(SR*DUR); rng=np.random.default_rng(23)
bp=lambda x,lo,hi,o=2:sosfilt(butter(o,[lo,hi],'bandpass',fs=SR,output='sos'),x); lp=lambda x,f,o=2:sosfilt(butter(o,f,'lowpass',fs=SR,output='sos'),x)
db=lambda g:10**(g/20); fx,wet=np.zeros((N,2),'f4'),np.zeros((N,2),'f4'); nm=lambda x:x/np.abs(x).max()
def put(t,x,g,pan=0,send=0):
    i=int(t*SR)
    if i<0: x=x[-i:]; i=0
    n=min(len(x),N-i)
    if n<=0: return
    s=(np.stack([x[:n]*np.sqrt((1-pan)/2),x[:n]*np.sqrt((1+pan)/2)],1)*1.414*db(g)).astype('f4'); fx[i:i+n]+=s
    if send: wet[i:i+n]+=s*send
T=lambda d:np.arange(int(SR*d))/SR; W=lambda d:rng.standard_normal(int(SR*d))
def slow(d,p,seed):
    r=np.random.default_rng(seed); k=int(d/p)+4; return np.interp(T(d),np.arange(k)*p,r.random(k))
fade=lambda x,a=.35,b=.5:x*np.minimum(1,np.arange(len(x))/(a*SR))*np.minimum(1,np.arange(len(x))[::-1]/(b*SR))
def paper(d=.5,br=1.):
    x=bp(W(d),700*br,6500*br); gr=lp(np.abs(W(d)),45); return nm(x*np.sin(np.pi*np.clip(T(d)/d,0,1))**.8*(.4+gr/gr.max()))
def whoosh(d,lo=160,hi=1300):
    x=W(d); a,b=lp(x,lo,1),lp(x,hi,1); k=np.sin(np.pi*T(d)/d)**2; return nm((a/a.std()*(1-k)+b/b.std()*k)*k)
def thump(f=78,d=.6): t=T(d); return nm(np.sin(2*np.pi*(f*t-45*t*t))*np.exp(-t*9)+.3*lp(W(d),1300)*np.exp(-t*50))
def boom(d=4.5): t=T(d); return nm(np.sin(2*np.pi*(46*t+7*(1-np.exp(-t*9))/9*6))*np.exp(-t*1.25)+.18*lp(W(d),420)*np.exp(-t*3))
def shim(d=2.2,b0=1400): t=T(d); return nm(sum(np.sin(2*np.pi*b0*r*t+i)*np.exp(-t*(1.6+i*.6)) for i,r in enumerate((1,1.5,2.01,2.67,3.2)))*np.minimum(1,t/.02))
def tick(): t=T(.05); return nm(bp(W(.05),1500,6000)*np.exp(-t*160))
def press(): t=T(.14); return nm(bp(W(.14),180,1500)*np.exp(-t*42)+.7*np.sin(2*np.pi*120*t)*np.exp(-t*48))
def crackle(d):
    x=.05*bp(W(d),120,900)*(.5+slow(d,.23,int(d*99))); n=len(x)
    for _ in range(int(d*11)):
        i=int(rng.random()*n); L=int(SR*rng.uniform(.003,.018)); p=bp(rng.standard_normal(L+400),900,7000)[:L]*np.exp(-np.arange(L)/L*5)*rng.random()**2.2*1.6; m=min(L,n-i); x[i:i+m]+=p[:m]
    return fade(x/ (np.abs(x).max()+1e-6))
def sea(d): s=(.25+.75*np.clip(np.sin(2*np.pi*T(d)/6.2+.4),0,1)**1.4); return fade(nm((bp(W(d),90,700)*1.4+bp(W(d),700,5200)*.5*s)*s),.5,.7)
def stream(d): return fade(nm(bp(W(d),450,3800)*(.55+.45*slow(d,.05,5))+.5*bp(W(d),200,700)*slow(d,.12,8)),.4,.6)
def wind(d): return fade(nm(bp(W(d),130,620)*(.25+.75*slow(d,1.1,int(d*77)))),.8,.8)
def grit(d): x=np.zeros(int(SR*d)); [x.__setitem__(slice(i,i+300),x[i:i+300]+bp(rng.standard_normal(300),800,5000)*rng.random()**2) for i in rng.integers(0,len(x)-300,int(d*60))]; return fade(nm(x+.12*bp(W(d),200,1200)),.2,.4)
import subprocess
w=[x for p in TL['parts'] for x in p]; at=lambda s:next(x[1] for x in w if x[0].startswith(s))
put(0,boom(),-4,0,.3); put(.05,grit(1.6),-14,-.2,.3); put(.5,shim(2.4,900),-22,.2,.5)          # stone title
put(at('papal')-.1,paper(.6),-9,-.2,.2); put(at('Inter')-.1,shim(1.8,1250),-22,-.3,.4)          # document
put(at('flew')-.2,wind(8),-17,0,0); put(at('Bethlehem')-.25,press(),-8,-.4,.2); put(at('Armenia,')+.35,press(),-7,.2,.2)
put(at('But')-.4,whoosh(1.0),-15,0,.2); put(at('none')-.1,boom(3.5),-7,0,.3); put(at('Armenians')+.2,shim(2.6,800),-20,0,.5)
q=next(x[1] for x in w if 'One' in x[0]); put(q-.55,paper(.7,.7),-9,0,.2); put(at('convinced'),shim(2.8,1000),-21,0,.5)
ir=np.stack([rng.standard_normal(SR*2)*np.exp(-np.arange(SR*2)/SR*3.2) for _ in(0,1)],1); ir/=np.sqrt((ir**2).sum(0)); fx+=np.stack([oaconvolve(wet[:,c],ir[:,c])[:N] for c in(0,1)],1).astype('f4')*.8
np.save(A/'fx.npy',fx)
m=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-ss','4','-i',str(R/'../january-christmas/media/music/Private Reflection.mp3'),'-t',str(DUR),'-ar',str(SR),'-ac','2','-f','f32le','-'],capture_output=True).stdout,'<f4').reshape(-1,2).copy()
k=np.minimum(1,np.arange(len(m))/(1.2*SR))*np.minimum(1,np.arange(len(m))[::-1]/(2.5*SR)); o=np.zeros((N,2),'f4'); o[:len(m)]=(m*k[:,None])[:N]; np.save(A/'mus.npy',o); print('music rms',np.sqrt((o**2).mean()).round(3))
