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
SEA=('sea1','sea2','sea3','water1','water3'); STR=('river1',); FIRE=('fire1','fire2','fire3','fire4','fire5','fire6','candl1','candl2','candl3','candl4','candl5','lamp2','spark1'); WIND=('wheat1','cloud1','cloud2','cloud3','fog1','mist1','storm1','storm2','storm3','storm4','sand1','path1','path2','ruin1','ruin2','abbey1','tree1','tree2','vines1','road4','road6')
def pen(d):
    x=bp(W(d),1800,7500); g=np.interp(T(d),np.arange(int(d/.09)+3)*.09,rng.random(int(d/.09)+3)**1.6); return fade(nm(x*g),.05,.15)
def clink(): t=T(.5); f=rng.uniform(.96,1.05); return nm(sum(np.sin(2*np.pi*b*f*t)*np.exp(-t*k) for b,k in((3150,18),(4720,24),(6900,34),(8300,45))))
def creak(d,seed=1): # a root under tension: slow stick-slip pulses through a woody body
    r=np.random.default_rng(seed); n=int(SR*d); x=np.zeros(n+4000); i=0; v=slow(d,.7,seed+5)
    while i<n: x[i]+=.4+.6*r.random(); i+=int(SR/(9+46*v[min(i,n-1)]**2)*r.uniform(.8,1.25))
    x=x[:n]; y=bp(x,240,420)*1.0+bp(x,640,860)*.7+bp(x,1300,1900)*.35; return fade(nm(y*(.25+.75*slow(d,.45,seed+9))),.15,.35)
def crack(d=.9,seed=1): # stone giving way: a sharp split and a little grit falling
    r=np.random.default_rng(seed); n=int(SR*d); x=np.zeros(n+2000)
    for k in range(5):
        i=int(SR*(.0 if k==0 else r.uniform(.02,.22))); L=int(SR*.09); q=np.arange(L)/SR; x[i:i+L]+=(bp(r.standard_normal(L+300),350,5200)[:L]*np.exp(-q*70)+.7*np.sin(2*np.pi*r.uniform(110,170)*q)*np.exp(-q*45))*(1 if k==0 else r.uniform(.2,.6))
    for k in range(26): i=int(SR*(.12+(d-.2)*r.beta(1.2,2.4))); L=int(SR*.03); q=np.arange(L)/SR; x[i:i+L]+=bp(r.standard_normal(L+300),1400,6500)[:L]*np.exp(-q*160)*r.random()**2*.35
    return nm(x)
def rustle(d): # leaves
    return fade(nm(bp(W(d),2200,8200)*slow(d,.07,int(d*13))**2.2*(.3+.7*slow(d,.6,int(d*7)))),.3,.5)
def scratch(d): # a stylus in wax
    x=bp(W(d),900,4200); return fade(nm(x*np.interp(T(d),np.arange(int(d/.13)+3)*.13,rng.random(int(d/.13)+3)**1.4)),.05,.2)
prev=None
for x in SH:
    t,d,k=x['a'],x['b']-x['a'],x['kind']; u=[re.sub('[°@+].*$','',str(q)) for q in ([x['use']] if isinstance(x['use'],str) else x['use'])]; c=cnt[k]=cnt.get(k,-1)+1; pan=float(rng.uniform(-.3,.3)); has=lambda S:any(q in S or False for q in u)
    bed='fire' if has(FIRE) else 'sea' if has(SEA) else 'str' if has(STR) else 'wind' if has(WIND) or k=='pillars' else None
    if bed: put(t-.15,{'fire':crackle,'sea':sea,'str':stream,'wind':wind}[bed](d+.45),{'fire':-27,'sea':-25,'str':-30,'wind':-32}[bed],pan*.6,.1)
    q0=u[0] if u else ''
    if q0.startswith('pen_'): e=x['done'][0][1]; n=min(1.3,.75+.07*len(q0[4:])); put(e-n,pen(n),-30,pan*.3,.05) # exactly while the nib is writing
    elif q0 in('cert','certa'): [put(e-.75,pen(.75),-30,pan*.3,.05) for nm_,e in x.get('done') or []]
    elif q0 in('wax','waxb'): put(t+.1,scratch(d-.3),-31,.05,.05)
    elif q0.startswith('coin'): put(t+.15,clink(),-31,pan*.4,.4)
    elif q0.startswith(('web','flock')): put(t+.1,shim(2.2,900),-35,0,.7)
    elif q0.startswith(('vine','three')): put(t+.05,creak(min(d,3.0),int(t)),-31,pan*.3,.2); put(t+.4,rustle(min(d,2.2)),-35,pan*.3,.2)
    elif q0.startswith('paths') and prev!=q0: put(t+.1,shim(3.0,700),-33,0,.8)
    elif q0.startswith(('cite_','pew','tyl','rees')): put(t-.08,paper(.5,.9),-30,pan,.15)
    elif q0.startswith('rul_'): put(t-.15,whoosh(min(2.2,d)),-30,pan,.3); [put(e-.4,tick(),-28,0,.3) for nm_,e in x.get('done') or [] if ' pin ' in nm_]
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
# the opening: light air on the wall, the root creeping, stone splitting where it breaks through, leaves at the end
put(0,wind(66),-37,0,.1)
CR=[(5.2,2.4),(8.4,3.2),(12.6,2.6),(17.0,3.0),(21.6,2.8),(26.4,2.6),(31.0,3.2),(35.4,3.0),(40.2,3.6),(44.8,3.4),(49.6,3.8),(55.0,3.6),(60.6,3.4)]
for i,(t,d) in enumerate(CR): put(t,creak(d,i+3),-29,.25*(-1)**i,.25)
for i,(t,g) in enumerate([(5.4,-30),(10.4,-28),(15.8,-29),(24.2,-29),(29.4,-29),(37.8,-26),(41.4,-25),(43.6,-27),(47.2,-28),(52.4,-28),(58.2,-29)]): put(t,crack(1.0,i+2),g,.3*(-1)**i,.45)
for t,d in[(48.0,4.0),(54.0,5.0),(61.0,5.0),(77.9,4.2)]: put(t,rustle(d),-33,.1,.2)
for x in SH:
    q=x['use'][0] if x['use'] else ''
    if str(q)=='hook' and x['a']>1000: put(x['a']+.1,creak(min(3.2,x['b']-x['a']-.4),int(x['a'])),-30,0,.25); put(x['a']+.5,rustle(min(3.5,x['b']-x['a']-.6)),-34,0,.2); put(x['a']+.35,crack(1.0,int(x['a'])),-29,.2,.45)
a=at(19,'give it a like')+.55; b=at(19,'subscribe for more')+.35
for t,f,g,sn in[(a,tick,-20,.2),(a+.02,lambda:shim(1.6,1700),-29,.6),(b,tick,-19,.2),(b+.03,lambda:shim(2.4,2093),-28,.7)]: put(t,f(),g,0,sn)
L=SR*3; ir=np.stack([lp(rng.standard_normal(L)*np.exp(-np.arange(L)/SR*2.1),4000) for _ in 'LR'],1); ir/=np.sqrt((ir**2).sum(0))
for c in(0,1): fx[:,c]+=.5*oaconvolve(wet[:,c],ir[:,c].astype('f4'))[:N]
np.save(A/'fx.npy',fx); print('effects done, peak',float(np.abs(fx).max()))
