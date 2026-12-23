"""Original score + synthesized effects + mix for the whole film. No outside recordings. -> audio/mix.wav (voice, ducked music, sfx), -14 LUFS.
MUSIC / FX: how far (dB) the bed and the effects sit under the voice while he speaks."""
MUSIC,FX=24.0,24.0
import numpy as np,subprocess,json,functools,re
from pathlib import Path
from scipy.signal import butter,sosfilt,lfilter,oaconvolve
R=Path(__file__).resolve().parents[1]; A=R/'audio'; A.mkdir(exist_ok=True); SR=48000; TL=json.load(open(R/'film/words.json')); DUR=TL['dur']; N=int(SR*DUR); rng=np.random.default_rng(11)
bp=lambda x,lo,hi,o=2:sosfilt(butter(o,[lo,hi],'bandpass',fs=SR,output='sos'),x); lp=lambda x,f,o=2:sosfilt(butter(o,f,'lowpass',fs=SR,output='sos'),x); hp=lambda x,f,o=2:sosfilt(butter(o,f,'highpass',fs=SR,output='sos'),x)
db=lambda g:10**(g/20); mus,fx,wet=(np.zeros((N,2),'f4') for _ in '...')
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
# ---- parts 2-8: every part has its own mode, tempo and colour; the sections change at pauses in the narration
def reed(m,d):
    n=int(SR*d); t=np.arange(n)/SR; f=mid(m); v=2*np.pi*f*t+.012*f/5*np.sin(2*np.pi*4.8*t)*np.minimum(1,t/.8); x=np.sin(v)+.32*np.sin(2*v)+.10*np.sin(3*v)+.10*bp(rng.standard_normal(n),f*.8,min(f*3,9000)); return x/np.abs(x).max()*np.minimum(1,t/.22)*np.minimum(1,(d-t)/.5)
def bellp(m,d=3.2):
    n=int(SR*d); t=np.arange(n)/SR; f=mid(m); x=sum(a*np.sin(2*np.pi*f*r*t)*np.exp(-t*q) for r,a,q in((1,1,1.5),(2.0,.35,2.4),(3.01,.16,4),(5.4,.06,7))); return x/np.abs(x).max()*np.minimum(1,t/.004)
pl=functools.lru_cache(None)(lambda m,d,i:pluck(m,d).astype('f4')); pd_=functools.lru_cache(40)(lambda ms,d,c:pad(ms,d,cut=c).astype('f4')); dr=[drum(),drum(False)]; bl=functools.lru_cache(None)(bellp)
DOR,AEO,PHR,ION,LYD=[0,2,3,5,7,9,10],[0,2,3,5,7,8,10],[0,1,3,5,7,8,10],[0,2,4,5,7,9,11],[0,2,4,6,7,9,11]
def deg(root,mode,k): return root+12*(k//7)+mode[k%7]
# part: root, mode, bpm, chord degrees, order of textures
P={2:(52,DOR,80,(0,5,3,4,0,2,3,0),['pluck','pad','pulse','lead','pluck','full']),3:(45,AEO,72,(0,5,2,6,0,3,5,4),['pad','pluck','lead','pulse','pad','pluck']),4:(50,PHR,88,(0,1,0,6,0,5,1,0),['pulse','full','pluck','pad','full','pulse']),
   5:(43,DOR,76,(0,3,0,6,2,3,4,0),['bell','pluck','pad','lead','bell','pulse']),6:(50,AEO,84,(0,5,3,4,0,6,5,4),['pluck','pulse','lead','full','bell','pluck']),7:(41,LYD,66,(0,1,0,4,5,1,3,0),['lead','bell','pad','pluck','pad','lead']),8:(50,DOR,74,(0,3,6,2,0,5,3,4),['pluck','pad','pulse','lead','bell','full'])}
HUSH=[(8,'And one thing',5.0),(6,'linked to the apostles',2.0),(7,'Christmas as old',4.0)]
norm=lambda x:re.sub(r"[^a-z0-9 ]",'',x.lower().replace('-',' '))
def at(p,phr,nth=0):
    W=TL['parts'][p-1]; q=norm(phr).split(); L=[(norm(w).split() or [''])[0] for w,_,_ in W]; H=[i for i in range(len(L)) if L[i:i+len(q)]==q]
    if not H: print('sound: phrase not found',p,phr); return None
    return TL['off'][p-1]+W[H[nth]][1]
for p,(root,mode,bpm,ch,tex) in P.items():
    o,L=TL['off'][p-1],TL['len'][p-1]+(TL['dur']-TL['voice'] if p==8 else .55); W=TL['parts'][p-1]; B=60/bpm; cuts=[0]
    for i in range(1,len(W)):
        if W[i][1]-W[i-1][2]>.38 and W[i][1]-cuts[-1]>24 and L-W[i][1]>16: cuts.append(W[i][1])
    put(mus,o,dr[0],-12,0,1.0); put(mus,o,pd_((root-12,root-5,root),7.0,700),-19,0,.6); rs=np.random.default_rng(40+p)
    for si,(s0,s1) in enumerate(zip(cuts,cuts[1:]+[L])):
        kind=tex[si%len(tex)]; last=p==8 and si==len(cuts)-1; mot=[int(x) for x in rs.choice([0,2,4,2,7,4,1,3],8)]; mot[0]=0; rest=set(rs.choice(np.arange(1,8),3,replace=False).tolist()); bar=4*B; nb=max(2,round((s1-s0)/(2*bar))); cl=(s1-s0)/nb; B2=cl/8
        for c in range(nb):
            t=o+s0+c*cl; k=ch[(c+si*2)%len(ch)]
            if last and c>=nb-2: k=0
            md=ION if last and c>=nb-2 else mode; tri=[deg(root,md,k+j) for j in(0,2,4)]; lo=tri[0]-12 if tri[0]-12>=33 else tri[0]
            put(mus,t,pd_((lo,tri[0],tri[1],tri[2]) if kind!='pluck' else (lo,tri[2]),round(cl+1.8,2),700 if kind in('pad','lead') else 560),{'pad':-15.5,'lead':-17,'bell':-18}.get(kind,-19),0,.6)
            if kind in('pluck','full','pulse'):
                for j in range(16 if kind!='pulse' else 8):
                    q=j%8
                    if q in rest and not(q==4 and c%2): continue
                    m=deg(root,md,k+mot[q]+(7 if j>=8 and q in(2,6) and c%2 else 0)); st=B2/2 if kind!='pulse' else B2
                    if kind=='pulse': m=deg(root,md,k+(0,4,0,2,0,4,7,4)[q])
                    put(mus,t+j*st+rs.uniform(0,.012),pl(m,2.4,int(rs.integers(3))),(-17.5 if kind!='pulse' else -18.5)+rs.uniform(-2,1)+(1.5 if q==0 else 0),-.2+.2*rs.uniform(-1,1),.5)
            if kind=='bell':
                for j,m in enumerate((4,2,7,4,9,7)):
                    if (j+c)%3!=2: put(mus,t+j*cl/6,bl(deg(root+12,md,k+m)),-24+rs.uniform(-2,1),.3*rs.uniform(-1,1),.8)
            if kind=='lead':
                sg=(4,3,2) if c%2 else (2,4,1)
                for j,m in enumerate(sg): put(mus,t+(0,.42,.68)[j]*cl,reed(deg(root+12 if root<48 else root,md,k+m),cl*(.44,.28,.36)[j]),-25,.15,.9)
            if kind in('full','pulse'):
                for j,b_ in enumerate('D..tD.t.' if kind=='full' else 'D...t...'):
                    if b_!='.': put(mus,t+j*B2,dr[0 if b_=='D' else 1],-16.5 if b_=='D' else -28,0 if b_=='D' else .25,.3)
    if p<8: put(mus,o+L-1.2,pd_((root-12,root,root+7),4.0,500),-24,0,.6)
env=np.ones(N,'f4')
for p,phr,d in HUSH:
    t=at(p,phr)
    if t is not None:
        i,j,f=int(t*SR),int((t+d)*SR),int(.8*SR); env[i-f:i]*=np.linspace(1,.18,f); env[i:j]*=.18; env[j:j+2*f]*=np.linspace(.18,1,2*f)
mus*=env[:,None]
ir=np.stack([rng.standard_normal(int(SR*2.8))*np.exp(-np.arange(int(SR*2.8))/SR*2.3) for _ in 'LR'],1); ir=np.stack([lp(ir[:,i],4200) for i in (0,1)],1); ir/=np.sqrt((ir**2).sum(0)); rv=lambda w:np.stack([oaconvolve(w[:,i],ir[:,i].astype('f4'))[:N] for i in (0,1)],1).astype('f4'); mus+=rv(wet)*.55; wet[:]=0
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
T0=np.arange(len(hv))/SR
# ---- effects of parts 2-8, chosen by the kind of shot
def scratch(d):
    n=int(SR*d); t=np.arange(n)/SR; return bp(rng.standard_normal(n),2000,7000)*(.25+.75*np.clip(np.sin(2*np.pi*(5.5*t+.8*np.sin(t*2.1))),0,1))*np.minimum(1,t/.05)*np.minimum(1,(d-t)/.08)/3
SH=[x for x in json.load(open(R/'build/shots.json')) if x['part']>1]; lastk=''; cnt={}
for x in SH:
    t,k,d=x['a'],x['kind'],x['b']-x['a']; c=cnt[k]=cnt.get(k,-1)+1; pan=float(rng.uniform(-.3,.3)); s_=x.get('src') or ''
    if k=='art': put(fx,t-.10,paper(.45,.8),-29,pan,.15) if c%2==0 else (put(fx,t-.35,whoosh(1.1,160,1100),-34,pan,.3) if c%4==1 else None)
    elif k in('fly','ring'): put(fx,t-.15,whoosh(min(3.2,d)),-26,pan,.35)
    elif k in('stage','line','night','row','shops'):
        if 'C.anchor' in s_ or 'C.plinth' in s_ or 'C.temple' in s_ or k=='row': put(fx,t+.18,thump(),-22,0,.35)
        elif c%2==0: put(fx,t+.12,thump(),-27,pan,.3)
        if 'coin' in s_: put(fx,t+.25,shim(1.4,1900),-40,pan,.6)
    elif k=='wheel':
        if 'move' in s_:
            for i in range(int(min(d-.6,2.6)/.21)): put(fx,t+.4+i*.21,tick(),-34,.15,.2)
        elif c%2==0: put(fx,t+.3,tick(),-31,.1,.3)
    elif k in('C.tl','tl','L2'): put(fx,t-.05,whoosh(min(2.4,d),140,1000),-31,pan,.3)
    elif k=='C.book': put(fx,t+.2,paper(.65),-25,pan,.2)
    elif k in('C.write','C.month','maths','paper'): put(fx,t+.25,scratch(min(d-.4,2.4)),-31,.1,.1)
    elif k in('C.folio','C.page'): put(fx,t-.05,paper(.5,.7),-29,pan,.15)
    elif k=='C.bal': put(fx,t+.2,shim(1.2,900),-37,0,.5)
E_=[(4,'so it stuck',.75,thump,-22),(4,'cracks appear',0,lambda:bp(rng.standard_normal(int(SR*.5)),300,3500)*np.exp(-np.arange(int(SR*.5))/SR*7),-30),(5,'weak spot',0,lambda:bp(rng.standard_normal(int(SR*.4)),300,3500)*np.exp(-np.arange(int(SR*.4))/SR*8),-31),(8,'those errors',0,lambda:bp(rng.standard_normal(int(SR*.4)),300,3500)*np.exp(-np.arange(int(SR*.4))/SR*8),-31),
    (7,'shake the trunk',0,lambda:paper(.9,1.6),-27),(8,'hit like',.22,tick,-24),(8,'hit like',.24,lambda:shim(1.3,1700),-34),(8,'share it',.12,tick,-24),(8,'share it',.14,lambda:shim(1.3,1900),-34),(8,'subscribe so',.10,tick,-23),(8,'subscribe so',.13,lambda:shim(2.0,2093),-31)]+[(7,'so that fresh',.5+i*.27,thump,-36) for i in range(7)]
for p,ph,dt,f,g in E_:
    t=at(p,ph)
    if t is not None: put(fx,t+dt,f(),g,0,.3)
a=at(4,'and set up games')
if a: 
    m=min(int(SR*4.6),int(2.3*SR)*2); g=np.concatenate([hv/np.abs(hv).max()*env0 for env0 in (np.minimum(1,T0/.25)*np.minimum(1,(2.3-T0)/.4),)*2]); put(fx,a,g[:m],-26,0,.2)
fx+=rv(wet)*.5
np.save(A/'mus.npy',mus); np.save(A/'fx.npy',fx); print('score and effects done',flush=True); del mus,fx,wet
subprocess.run(['python3' if False else __import__('sys').executable,str(R/'tools/mix.py')],check=True)
