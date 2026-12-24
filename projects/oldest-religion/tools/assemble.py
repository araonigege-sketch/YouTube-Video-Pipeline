"""Join the chosen takes into vo/narration.wav + film/words.json. Cuts fall only in silences between sentences; speech is never stretched."""
import json,subprocess,re,unicodedata as U,numpy as np,sys,os
R=os.path.abspath(os.path.dirname(__file__)+'/..'); SR=48000; sys.path.insert(0,R+'/tools'); import direct as D, difflib; from align_check import scribe,n as key
N=lambda s:U.normalize('NFC',s)
def load(st):
    x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f'{R}/vo/{st}.mp3','-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout,'<f4').copy()
    a=json.load(open(f'{R}/vo/{st}.json'))['alignment']; return x,a['characters'],a['character_start_times_seconds'],a['character_end_times_seconds']
C={}
IPA={'/īfá/':'Ifá','/bābāláwō/':'babaláwo','/bàbàˈláwō/':'babaláwo'}
def seg(st,frm=None,to=None):
    """audio and words from the sentence starting `frm` to the one ending `to`"""
    if st not in C: C[st]=load(st)
    x,ch,a,b=C[st]; t=''.join(c if len(c)==1 else c[0] for c in ch); n=N(t); assert len(n)==len(t),(st,len(n),len(t)); t=n
    i=t.index(N(frm)) if frm else 0; j=t.index(N(to),i)+len(to) if to else len(t)
    W=[]; k=i
    body=re.sub(r'\[[^\]]*\]',lambda m:' '*len(m.group()),t)
    for m in re.finditer(r'\S+',body[i:j]):
        p,q=i+m.start(),i+m.end()-1; w=m.group()
        for u,v in IPA.items(): w=w.replace(N(u),N(v))
        W.append([w,a[p],b[q]])
    s,e=W[0][1],W[-1][2]
    B=scribe(f'{R}/vo/{st}'); A=[key(w) for w,_,_ in W]; worst=0
    for i,j,m in difflib.SequenceMatcher(None,A,[x[0] for x in B],autojunk=False).get_matching_blocks():
        for q in range(m):
            if abs(W[i+q][1]-B[j+q][1])<=1.1: worst=max(worst,abs(W[i+q][1]-B[j+q][1])); W[i+q][1:]=B[j+q][1:]
            else: raise SystemExit(f'{st}: timing broken at {W[i+q]} vs {B[j+q]}')
    for i in range(1,len(W)): W[i][1]=max(W[i][1],W[i-1][1]+.01); W[i][2]=max(W[i][2],W[i][1]+.03)
    # widen to the surrounding silence, at most to the neighbours' midpoint
    env=lambda u,v:np.abs(x[int(max(0,u)*SR):int(v*SR)])
    pa=max([z for z,c in zip(b,body) if c.strip() and z<=s-1e-6] or [0]); nx=min([z for z,c in zip(a,body) if c.strip() and z>=e-1e-6] or [len(x)/SR])
    s0=max(0,s-.12,(pa+s)/2 if pa else 0); e0=min(len(x)/SR,e+(.02 if to and to.endswith('still debated.') else .35),(e+nx)/2 if nx<len(x)/SR else 9e9)
    y=x[int(s0*SR):int(e0*SR)].copy(); f=int(.012*SR); y[:f]*=np.linspace(0,1,f); g=int(.05*SR); y[-g:]*=np.linspace(1,0,g)
    return y,[[w,p-s0,q-s0] for w,p,q in W]
def lufs(y):
    r=subprocess.run(['ffmpeg','-hide_banner','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-af','ebur128','-f','null','-'],input=y.astype('<f4').tobytes(),capture_output=True).stderr.decode(); return float(re.findall(r'I:\s+([-\d.]+) LUFS',r)[-1])
# (part, take, from, to, silence before in s)
L=[(1,'raw/part1.s1',None,None,.35),(2,'raw/part2.s1',None,None,1.0),(3,'raw/part3.s1',None,None,1.0),(4,'raw/part4.s1',None,None,1.0),
(5,'raw/part5.s1',None,'that date is still debated.',1.0),(5,'raw/part5.s1','Archaeological and genetic',None,.7),
(6,'test/t1','And it isn’t just Australia.','neighbouring lands.',1.0),(6,'test/S22',None,None,.42),(6,'test/t1','Its sacred body','learning this material.',.42),
(6,'test/Bp2',None,'passed down orally.',.8),(6,'test/t1','And that’s the point.','way of remembering.',.42),(6,'raw/part6.s1','So, written records',None,.8),
(7,'raw/part7.s1',None,None,1.0),(8,'raw/part8.s1',None,'more than seven thousand years ago.',1.0),(8,'test/Dp1','That takes us','crowned the oldest.',.7),(8,'raw/part8.s1','And humanity’s very',None,.7)]
if __name__=='__main__':
    out=[];T=0;words=[[] for _ in range(8)];cut=[]
    for p,st,f,t,gap in L:
        y,W=seg(st,f,t); y=y*10**((-19-lufs(y))/20); out+=[np.zeros(int(gap*SR),'f4'),y]; T+=int(gap*SR)/SR
        words[p-1]+=[[w,round(T+a,3),round(T+b,3)] for w,a,b in W]; cut.append((st,round(T,2),round(T+len(y)/SR,2))); T+=len(y)/SR
    z=np.concatenate(out+[np.zeros(int(1.0*SR),'f4')]); print('peak',np.abs(z).max(),'dur',len(z)/SR)
    said=' '.join(w for q in words for w,_,_ in q).split(); script=N(' '.join(D.P)).split(); assert said==script,[(a,b) for a,b in zip(said,script) if a!=b][:5]
    subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-c:a','pcm_s24le',R+'/vo/narration.wav'],input=z.astype('<f4').tobytes(),check=True)
    os.makedirs(R+'/film',exist_ok=True); json.dump({'dur':len(z)/SR,'parts':words},open(R+'/film/words.json','w'),ensure_ascii=False); [print(c) for c in cut]
