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
SEA=('ath1','ath2','gspire'); STR=('river','water'); FIRE=('cand1','cand2','cand3','bday','bday2','pr2','pr5','priestc','lund'); WIND=('sn1','sn2','sn3','snowc','snowf','snowg','ruswalk','ice1','xtr','sunr','summ'); PEND=('pend','clk1','clk2','clk3','pw','gear2')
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
prev=None
for x in SH:
    t,d,k=x['a'],x['b']-x['a'],x['kind']; u=[re.sub('[°@+].*$','',str(q)) for q in ([x['use']] if isinstance(x['use'],str) else x['use'])]; c=cnt[k]=cnt.get(k,-1)+1; pan=float(rng.uniform(-.3,.3)); has=lambda S:any(q in S or False for q in u)
    bed='fire' if has(FIRE) else 'sea' if has(SEA) else 'str' if has(STR) else 'wind' if has(WIND) or k=='pillars' else None
    if bed: put(t-.15,{'fire':crackle,'sea':sea,'str':stream,'wind':wind}[bed](d+.45),{'fire':-27,'sea':-25,'str':-30,'wind':-32}[bed],pan*.6,.1)
    q0=u[0] if u else ''
    if q0.startswith('pen_'): e=x['done'][0][1]; n=min(1.3,.75+.07*len(q0[4:])); put(e-n,pen(n),-30,pan*.3,.05) # exactly while the nib is writing
    elif q0 in('cert','certa'): [put(e-.75,pen(.75),-30,pan*.3,.05) for nm_,e in x.get('done') or []]
    elif q0.startswith('coin') or q0=='caesi': put(t+.15,clink(),-31,pan*.4,.4)
    elif q0.startswith('clocks') or has(PEND): [put(t+.1+i*.5,tick(),-31 if i%2 else -28,.05,.25) for i in range(int((d-.1)/.5)+1)]
    elif q0.startswith(('tapes','suntape')) and prev!=q0: put(t,paper(min(1.5,d*.5),.7),-32,pan,.1)
    elif q0.startswith('month'): put(t+.05,paper(.55,1.1),-29,pan,.15)
    elif q0.startswith('cents'): [put(t+.25+i*.16,press(),-31,(i-3)*.1,.1) for i in range(6)]
    elif q0.startswith('wheel'): [put(t+.2+i*.42,click(i),-31,.1,.2) for i in range(int((d-.3)/.42))]
    elif q0.startswith(('four','thirteen','plates')): put(t+.05,click(int(t),1),-28,pan*.4,.25)
    elif q0=='bulla': put(t-.08,paper(.6,.8),-29,pan,.15)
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
# the calendar machine: exactly what is seen (tools/clicks.mjs)
for x in json.load(open(R/'build/clicks.json')):
    ev=sorted(x['R']+(x['L'] if len(x['L'])>len(x['R']) else [])); last=-9
    for n,(t,v) in enumerate(ev):
        if t-last<.045: continue # above about 22 a second separate clicks turn into a buzz: the whirr below carries those
        last=t; slowish=v<14; put(t-.012,click(n%7,.6 if slowish else 0),-24 if slowish else -31,.12*(-1)**n,.18)
    if ev and max(v for _,v in ev)>14: a,b=ev[0][0],ev[-1][0]; put(a-.1,spin(max(.5,b-a+.3)),-33,0,.1)
    for k,t in[(q[0],q[1]) for q in x['bells']]: put(t,bell(k),-23 if len(x['bells'])<2 else -28,(-.25,0,.25,-.5)[k],.6)
    for k,t in x['doors']: put(t-.02,door(k+int(t)),-26,(-.25,0,.25,-.5)[k],.25)
    if x['a']<13: put(x['b']-.55,whoosh(.9,220,1900),-29,0,.3) # flying in through the open door
a=at(12,'give this a like')+.1; b=at(12,'subscribe for more')+.1
for t,f,g,sn in[(a,tick,-20,.2),(a+.02,lambda:shim(1.6,1700),-29,.6),(b,tick,-19,.2),(b+.03,lambda:shim(2.4,2093),-28,.7)]: put(t,f(),g,0,sn)
L=SR*3; ir=np.stack([lp(rng.standard_normal(L)*np.exp(-np.arange(L)/SR*2.1),4000) for _ in 'LR'],1); ir/=np.sqrt((ir**2).sum(0))
for c in(0,1): fx[:,c]+=.5*oaconvolve(wet[:,c],ir[:,c].astype('f4'))[:N]
np.save(A/'fx.npy',fx); print('effects done, peak',float(np.abs(fx).max()))
