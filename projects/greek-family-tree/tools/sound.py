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
SEA=('stormsea','sounion','seadark','foam','foam2','surf','goldsea','raysea','wavetop','crete','sounion2'); STR=('river','milky_','flood2'); UNDER=('under','under2'); FIRE=('forge1','forge2','ember','ember2','fire','torch','lava'); WIND=('dawn','olym1','olym2','olym3','olym4','gorge','wheat1','wheat2','straw','barren','goat','eagle','stars2','cloud1','cloud2','cloud3','stag','stag2','sheep','sheep2','rocks'); RAIN=('rain','rain2'); PEND=('pend','clk1','clk2','clk3','pw','gear2')
def pen(d):
    x=bp(W(d),1800,7500); g=np.interp(T(d),np.arange(int(d/.09)+3)*.09,rng.random(int(d/.09)+3)**1.6); return fade(nm(x*g),.05,.15)
def clink(): t=T(.5); f=rng.uniform(.96,1.05); return nm(sum(np.sin(2*np.pi*b*f*t)*np.exp(-t*k) for b,k in((3150,18),(4720,24),(6900,34),(8300,45))))
def click(seed=1,big=0): # a brass pawl dropping over a tooth: a dry snap and a short metal ring
    r=np.random.default_rng(seed); t=T(.12); f=r.uniform(.94,1.06); return nm(bp(r.standard_normal(len(t)),1100,5200)*np.exp(-t*(150-50*big))+.35*np.sin(2*np.pi*(2350-900*big)*f*t)*np.exp(-t*55)+(.25+.5*big)*np.sin(2*np.pi*(240-70*big)*f*t)*np.exp(-t*60))
def bell(k=0,d=4.2): # small tower bells, four sizes, with the partials of a cast bell
    t=T(d); f=(523,587,659,440)[k]; return nm(sum(a*np.sin(2*np.pi*f*q*t+i)*np.exp(-t*e) for i,(q,a,e) in enumerate(((.5,.35,.9),(1,1,1.3),(1.2,.55,1.7),(1.5,.35,2.1),(2,.6,2.6),(2.67,.25,4),(3.01,.2,5),(4.1,.12,8))))*np.minimum(1,t/.004)+.10*bp(W(d),1500,5000)*np.exp(-t*70))
def door(seed=1): # two little wooden shutters: a latch, a short hinge, a soft stop
    r=np.random.default_rng(seed); t=T(.75); x=.8*bp(r.standard_normal(len(t)),700,3200)*np.exp(-t*90); h=np.sin(2*np.pi*np.cumsum(330+120*t/.75+18*np.sin(2*np.pi*23*t))/SR)*np.sin(np.pi*np.clip((t-.06)/.5,0,1))**2*.12
    q=np.clip(t-.52,0,None); return nm(x+h+.55*np.sin(2*np.pi*150*q)*np.exp(-q*45)*(t>.52))
def spin(d): return fade(nm(bp(W(d),160,900)*(.6+.4*slow(d,.06,3))),.1,.4)
def rumble(d=3.4,seed=1): # thunder: a low roll that breaks, swells and dies
    r=np.random.default_rng(seed); t=T(d); x=lp(r.standard_normal(len(t)),150,2)*1.6+bp(r.standard_normal(len(t)),150,900)*np.exp(-t*5)*.5; return nm(x*(.35+.65*slow(d,.16,seed))*np.minimum(1,t/.05)*np.exp(-t*1.15))
def clay(seed=1,big=0): # a fired pot touched with a fingertip: short, warm, a little hollow
    r=np.random.default_rng(seed); t=T(.34); f=r.choice([392,440,494,587,659])*(.5 if big else 1); return nm(sum(a*np.sin(2*np.pi*f*q*t)*np.exp(-t*k) for q,a,k in((1,1,17),(2.32,.45,30),(3.9,.2,48)))*np.minimum(1,t/.003)+.25*bp(r.standard_normal(len(t)),600,2600)*np.exp(-t*120))
def brush(d=.5): x=bp(W(d),900,4200); return nm(x*np.sin(np.pi*np.clip(T(d)/d,0,1))**1.3*(.5+.5*slow(d,.05,4)))
def turn(d): return nm(lp(W(d),240,2)*np.sin(np.pi*T(d)/d)**1.6+.25*bp(W(d),300,900)*np.sin(np.pi*T(d)/d)**3) # the heavy vase turning on its stand
BORN=json.load(open(R/'build/born.json')); last=-9
ev=sorted([t for t in BORN.values()]+[t for x in SH for t in x.get('ev') or []])
for n,t in enumerate(ev):
    if t-last<.33 or t<0 or t>DUR-1: continue
    last=t; put(t+.05,brush(.42),-33,float(rng.uniform(-.25,.25)),.1); put(t+.22,clay(n),-31,float(rng.uniform(-.3,.3)),.35)
prev=None
for x in SH:
    t,d,k=x['a'],x['b']-x['a'],x['kind']; u=[re.sub('[°@+].*$','',str(q)) for q in ([x['use']] if isinstance(x['use'],str) else x['use'])]; c=cnt[k]=cnt.get(k,-1)+1; pan=float(rng.uniform(-.3,.3)); has=lambda S:any(q in S for q in u); q0=u[0] if u else ''
    bed='fire' if has(FIRE) else 'sea' if has(SEA) else 'str' if has(STR) or has(RAIN) else 'wind' if has(WIND) else None
    if bed: put(t-.15,{'fire':crackle,'sea':sea,'str':stream,'wind':wind}[bed](d+.35),{'fire':-27,'sea':-25,'str':-29,'wind':-32}[bed],pan*.6,.1)
    if q0.startswith('bolt'): put(t+.25,rumble(min(3.6,d+1),int(t)),-24,pan,.5)
    if x.get('travel') and x['travel'][0]>2.2: put(t-.05,turn(x['travel'][1]+.35),-27+min(3,x['travel'][0]/5),0,.25)
    elif k=='land': put(t-.2,whoosh(min(2.6,d)),-28,pan,.35)
    elif k=='statues': [put(t+.15+i*.62,thump(58,.7),-27,(-1)**i*.4,.8) for i in range(int(d/.62))]
    elif q0.startswith('rul_'): put(t-.15,whoosh(min(2.2,d)),-30,pan,.3); [put(e-.4,tick(),-28,0,.3) for nm_,e in x.get('done') or []]
    elif k=='art' and c%3==0: put(t-.10,paper(.45,.8),-31,pan,.15)
    elif k=='relic' and c%2==0: put(t+.1,thump(70,.5),-30,pan,.4)
def at(p,phr,end=0):
    n=lambda x:re.sub(r"[^a-z0-9]",'',x.lower()); L=[n(w[0]) for w in TL['parts'][p-1]]; q=[n(w) for w in phr.split()]
    for i in range(len(L)):
        if L[i:i+len(q)]==q: w=TL['parts'][p-1]; return w[i+len(q)-1][2] if end else w[i][1]
    print('sound: not found',p,phr)
put(at(5,'And then came the war')-.1,boom(4),-28,0,.5); put(at(14,'And then they wrote')-.1,turn(2.2),-25,0,.4)
a=at(14,'give it a like')+.45; b=at(14,'and subscribe')+.35
for t,f,g,sn in[(a,tick,-20,.2),(a+.02,lambda:shim(1.6,1700),-29,.6),(b,tick,-19,.2),(b+.03,lambda:shim(2.4,2093),-28,.7)]: put(t,f(),g,0,sn)
L=SR*3; ir=np.stack([lp(rng.standard_normal(L)*np.exp(-np.arange(L)/SR*2.1),4000) for _ in 'LR'],1); ir/=np.sqrt((ir**2).sum(0))
for c in(0,1): fx[:,c]+=.5*oaconvolve(wet[:,c],ir[:,c].astype('f4'))[:N]
np.save(A/'fx.npy',fx); print('effects done, peak',float(np.abs(fx).max()))
