"""Score the re-recorded sentences against the film's narration and choose one take each. fix_pick.py [ids] -> build/fix.json"""
import sys,json,re,subprocess,difflib,os,glob,numpy as np,parselmouth,scipy.signal as sg; sys.path.insert(0,'tools')
from fix_takes import T,ctx,IPA; from align_check import scribe,words,n as key
from concurrent.futures import ThreadPoolExecutor
SR=16000; H=160
def pcm(f): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar',str(SR),'-f','f64le','-'],capture_output=True,check=True).stdout,'<f8').copy()
def feat(x):
    n=len(x)//H; f=lambda a,b:np.convolve((sg.sosfiltfilt(sg.butter(4,[a,b],'band',fs=SR,output='sos'),x)[:n*H].reshape(-1,H)**2).mean(1),np.ones(6)/6,'same')
    P=parselmouth.Sound(x,SR).to_pitch_ac(.01,65,voicing_threshold=.3,pitch_ceiling=320); t=np.arange(n)*.01; s=np.interp(t,P.xs(),P.selected_array['strength']); fz=P.selected_array['frequency']; fz=fz[np.clip(np.round((t-P.xs()[0])*100).astype(int),0,len(fz)-1)]
    return f(75,320),f(500,3000),f(4000,7800),np.convolve(s,np.ones(6)/6,'same'),fz
db=lambda e:10*np.log10(e+1e-10)
def m(F,a,b,g=0):
    s=slice(int(a*100),int(b*100)); lo,mi,hi,st,f=[z[s] for z in F]; k=(db(mi)>db(hi)+3)&(db(mi)>-50)
    if k.sum()<10: return None
    z=f[f>0]; return db((lo+mi)[k].mean())+g,(st[k]<.6).mean(),np.median(z) if len(z) else 0
J=json.load(open('build/words_v1.json')); W=[w for p in J['parts'] for w in p]; KW=[key(w[0]) for w in W]
def find(s): q=[key(x) for x in s.split()]; i=[i for i in range(len(KW)-len(q)+1) if KW[i:i+len(q)]==q]; assert i,s; return i,len(q)
def phr(s,t):
    "the weakest phrase counts: spans of the sentence between commas"
    o=[];i=0
    for j,x in enumerate(s.split()):
        if x[-1] in ',.?!”' and j-i>=1 or j==len(s.split())-1: o.append((t[i][0],t[j][1])); i=j+1
    return o
def weak(F,ph,g=0): z=[m(F,*x,g) for x in ph]; return min([x[0] for x in z if x] or [-99])
RK={key(b):key(a) for a,b in IPA.items()}
def one(a):
    k,f=a; st=f[:-4]; pre,s,post,tag=ctx(k); F=feat(pcm(f)); A=words(st); B=scribe(st)
    n=len(s.split()); n0=len(pre.split()); L=[list(x) for x in A]; ka=[RK.get(x[0],x[0]) for x in A]; ok=0; want=[key(x) for x in (pre+' '+s+' '+post).split()]
    for i,j,c in difflib.SequenceMatcher(None,ka,[x[0] for x in B],autojunk=False).get_matching_blocks():
        for q in range(c): L[i+q][1:]=B[j+q][1:]; ok+=n0<=i+q<n0+n
    a,b=L[n0][1],L[n0+n-1][2]; c0=(L[0][1],L[n0-1][2]) if n0 else None; c1=(L[n0+n][1],L[-1][2])
    return k,f,F,a,b,ok/n,c0,c1,s,phr(s,[x[1:] for x in L[n0:n0+n]]),[x[1:] for x in L[n0:n0+n]]
if __name__=='__main__':
    ids=sys.argv[1].split(',') if len(sys.argv)>1 else list(T); N=feat(pcm('vo/narration_v1.wav')); out={}
    jobs=[(k,f) for k in ids for f in sorted(glob.glob(f'vo/fix/{k}.*.mp3'))]
    with ThreadPoolExecutor(6) as e: R=list(e.map(one,jobs))
    for k in ids:
        pre,s,post,_=ctx(k); I,c=find(s); I=[i for i in I if not pre or key(pre.split()[-1])==KW[i-1]]; i=I[0]; a,b=W[i][1],W[i+c-1][2]; p,q=(W[i-1][2] if i else 0),W[i+c][1]
        np_=len(pre.split()); nb=[x for x in (m(N,W[max(0,i-np_)][1],p) if np_ else None,m(N,q,W[min(len(W)-1,i+c-1+len(post.split()))][2])) if x]; ref=np.mean([x[0] for x in nb]); pit=np.mean([x[2] for x in nb]); o=m(N,a,b); ow=weak(N,phr(s,[x[1:] for x in W[i:i+c]]))-ref
        print(f'\n{k} @{int(a//60)}:{a%60:04.1f} {b-a:.2f}s gaps {a-p:.2f}/{q-b:.2f}  now lev{o[0]-ref:+.1f} weakest{ow:+.1f} unv{o[1]:.2f} f0{o[2]/pit:.2f} | {s[:60]}'); C=[]
        for r in [r for r in R if r[0]==k]:
            F=r[2]; cx=[x for x in (m(F,*r[6]) if r[6] else None,m(F,*r[7])) if x]; g=ref-np.mean([x[0] for x in cx]); z=m(F,r[3],r[4],g); d=r[4]-r[3]; wk=weak(F,r[9],g)-ref; room=(q-p)-d
            sc=max(0,z[1]-.30)*14+max(0,-.8-min(wk+.8,z[0]-ref))*1.2+max(0,z[0]-ref-3)+abs(np.log2(z[2]/pit))*3+(r[5]<1)*4+max(0,.45-room)*8
            C.append((sc,r[1],g)); print(f'  {sc:5.1f} {r[1][7:-4]:14s} lev{z[0]-ref:+.1f} weakest{wk:+.1f} unv{z[1]:.2f} f0{z[2]/pit:.2f} dur {d:.2f} room {room:.2f} words {r[5]:.0%} gain {g:+.1f}')
        C.sort(); out[k]=dict(take=C[0][1],score=C[0][0],gain=C[0][2],i=i,n=c,was=ow)
    old=json.load(open('build/fix.json')) if os.path.exists('build/fix.json') else {}; old.update(out); json.dump(old,open('build/fix.json','w'),indent=1)
