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
SH=json.load(open(R/'build/shots.json')); cnt={}
SEA=('beach','seasky','vez1','vez2','vez3'); STR=('reedD','oliv'); FIRE=('bur','burb','kin','heart','enk','leave','diya1','diya2','diyas','candl','can1','can2','m_pass','m_lamps5','m_lamps100','m_lamps567'); WIND=('snow1','snow2','snow3','reedA','reedC','fogc','stars','gst','threshold','m_bridge','tall','indo','seek','seekb')
def pen(d):
    x=bp(W(d),1800,7500); g=np.interp(T(d),np.arange(int(d/.09)+3)*.09,rng.random(int(d/.09)+3)**1.6); return fade(nm(x*g),.05,.15)
def clink(): t=T(.5); f=rng.uniform(.96,1.05); return nm(sum(np.sin(2*np.pi*b*f*t)*np.exp(-t*k) for b,k in((3150,18),(4720,24),(6900,34),(8300,45))))
prev=None
for x in SH:
    t,d,k=x['a'],x['b']-x['a'],x['kind']; u=[re.sub('[°@+].*$','',str(q)) for q in ([x['use']] if isinstance(x['use'],str) else x['use'])]; c=cnt[k]=cnt.get(k,-1)+1; pan=float(rng.uniform(-.3,.3)); has=lambda S:any(q in S or False for q in u)
    bed='fire' if has(FIRE) else 'sea' if has(SEA) else 'str' if has(STR) else 'wind' if has(WIND) or k=='pillars' else None
    if bed: put(t-.15,{'fire':crackle,'sea':sea,'str':stream,'wind':wind}[bed](d+.45),{'fire':-27,'sea':-25,'str':-30,'wind':-32}[bed],pan*.6,.1)
    q0=u[0] if u else ''
    if q0.startswith('pen_'): e=x['done'][0][1]; n=min(1.3,.75+.07*len(q0[4:])); put(e-n,pen(n),-30,pan*.3,.05) # exactly while the nib is writing
    elif q0=='m_ledger': [put(e-(.6 if nm_=='totals' else .7),pen(.65),-32,.05,.05) for nm_,e in x.get('done') or []]
    elif q0=='m_coins': [put(t+.25+i*.17,clink(),-33+rng.uniform(-2,1),pan*.4,.15) for i in range(int(min(d-.4,2.6)/.17))]
    elif q0=='m_pup' and prev!='m_pup': put(t+.1,whoosh(1.6,250,2400),-29,0,.2)
    elif q0.startswith(('cite_','pew','tyl','rees')): put(t-.08,paper(.5,.9),-30,pan,.15)
    elif q0.startswith('rul_'): put(t-.15,whoosh(min(2.2,d)),-30,pan,.3); [put(e-.4,tick(),-28,0,.3) for nm_,e in x.get('done') or [] if ' pin ' in nm_]
    elif q0 in('five','fiveb'): put(t+.1,shim(2.4,1050),-33,0,.7)
    elif q0.startswith('m_ward') and prev!=q0: put(t+.1,thump(60,.6),-31,0,.4)
    prev=q0
    if k=='strata': put(t,grit(d),-31,pan,.2); put(t+.05,thump(),-25,0,.4)
    elif k=='land': put(t-.2,whoosh(min(2.6,d)),-28,pan,.35)
    elif k=='clay':
        for i in range(int(d*.62/.17)): put(t+.35+i*.17+rng.uniform(-.03,.03),press(),-24+rng.uniform(-3,1),.1,.12)
    elif k=='doors': [put(t+.2+i*.35,thump(64),-26,(i-2)*.2,.6) for i in range(5)]
    elif k=='day': [put(t+i*.5,tick(),-33 if i%2 else -30,.05,.3) for i in range(int(d/.5))]
    elif k in('tray','grid'): put(t+.1,grit(min(d,2.4)),-31,pan,.1)
    elif k=='relic' and c%2==0: put(t+.1,thump(70,.5),-29,pan,.4)
    elif k=='art' and c%3==0: put(t-.10,paper(.45,.8),-31,pan,.15)
    elif any(re.match('d(afr|dict|heb|jos|kyr|luke|lxx|matt|pap|pri|sam|sup)',q) for q in u) and c%2==0: put(t-.05,paper(.55,1.),-29,pan,.2)
def at(p,phr,end=0):
    n=lambda x:re.sub(r"[^a-z0-9]",'',x.lower()); L=[n(w[0]) for w in TL['parts'][p-1]]; q=[n(w) for w in phr.split()]
    for i in range(len(L)):
        if L[i:i+len(q)]==q: w=TL['parts'][p-1]; return w[i+len(q)-1][2] if end else w[i][1]
    print('sound: not found',p,phr)
HK=[(.05,lambda:paper(3.0,.8),-27),(3.3,lambda:paper(4.2,.7),-29),(11.6,lambda:thump(70,.6),-26),(16.6,lambda:shim(2.0,1250),-30),(17.5,lambda:thump(92,.4),-26),(20.0,lambda:shim(1.8,1900),-32),(22.5,lambda:thump(48,.9),-25),(24.7,lambda:paper(4.2,.75),-28),(29.9,boom,-24),(30.1,lambda:grit(2.6),-29),(35.7,lambda:paper(4.0,.75),-28),(41.0,lambda:whoosh(3.0,120,700),-29),(49.0,lambda:shim(3.0,1400),-30)]
for t,f,g in HK: put(t,f(),g,0,.45)
for p,ph,dt,f,g,s in [(3,'could devour',-.05,boom,-28,.6),(5,'And many who sleep',-.1,boom,-30,.7),(12,'The researchers studied',-.2,lambda:whoosh(1.8,120,900),-29,.5),(14,'please like',.30,tick,-20,.2),(14,'please like',.32,lambda:shim(1.6,1700),-29,.6),(14,'and subscribe',.15,tick,-19,.2),(14,'and subscribe',.18,lambda:shim(2.4,2093),-28,.7)]:
    t=at(p,ph)
    if t is not None: put(t+dt,f(),g,0,s)
L=SR*3; ir=np.stack([lp(rng.standard_normal(L)*np.exp(-np.arange(L)/SR*2.1),4000) for _ in 'LR'],1); ir/=np.sqrt((ir**2).sum(0))
for c in(0,1): fx[:,c]+=.5*oaconvolve(wet[:,c],ir[:,c].astype('f4'))[:N]
np.save(A/'fx.npy',fx); print('effects done, peak',float(np.abs(fx).max()))
