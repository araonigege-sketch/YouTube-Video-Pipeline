"""Join the chosen takes into vo/narration.wav + film/words.json. Cuts fall only in silences between sentences; speech is never stretched."""
import json,subprocess,re,unicodedata as U,numpy as np,sys,os
R=os.path.abspath(os.path.dirname(__file__)+'/..'); SR=48000; sys.path.insert(0,R+'/tools'); import direct as D, difflib; from align_check import scribe,n as key
N=lambda s:U.normalize('NFC',s)
def load(st):
    x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f'{R}/vo/{st}.mp3','-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout,'<f4').copy()
    a=json.load(open(f'{R}/vo/{st}.json'))['alignment']; return x,a['characters'],a['character_start_times_seconds'],a['character_end_times_seconds']
C={}
IPA={}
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
    s,e=W[0][1],W[-1][2]; first=not body[:i].strip(); last=not body[j:].strip()
    B=scribe(f'{R}/vo/{st}'); A=[key(w) for w,_,_ in W]; worst=0
    for i,j,m in difflib.SequenceMatcher(None,A,[x[0] for x in B],autojunk=False).get_matching_blocks():
        for q in range(m):
            if abs(W[i+q][1]-B[j+q][1])<=1.1: worst=max(worst,abs(W[i+q][1]-B[j+q][1])); W[i+q][1:]=B[j+q][1:]
            else: raise SystemExit(f'{st}: timing broken at {W[i+q]} vs {B[j+q]}')
    for i in range(1,len(W)): W[i][1]=max(W[i][1],W[i-1][1]+.01); W[i][2]=max(W[i][2],W[i][1]+.03)
    # cut only inside true silence (V4 pauses are digitally silent, about -86 dB): a run of 60 ms or more below -68 dB
    end=len(x)/SR; hop=int(.01*SR); z=x[:len(x)//hop*hop].reshape(-1,hop); L=20*np.log10(np.sqrt((z**2).mean(1))+1e-7); q=lambda u:L[min(len(L)-1,max(0,int(u*100)))]
    quiet=L<-68; run=np.zeros(len(L),bool); k=0
    while k<len(L):
        m=k
        while m<len(L) and quiet[m]: m+=1
        if m-k>=6: run[k:m]=True
        k=max(m,k+1)
    if (st,frm) in AT: s0=AT[st,frm]
    elif first: s0=0.
    else:
        c=[u for u in range(int((s-.7)*100),int((s+.06)*100)) if 0<=u<len(L) and run[u]]; assert c,(st,'no silence before',W[0]); s0=max(c[-1]-4,c[0])/100
    if (st,to) in AT: e0=AT[st,to]
    elif last: e0=end
    else:
        c=[u for u in range(int((e-.3)*100),int((e+.7)*100)) if 0<=u<len(L) and run[u]]; 
        if c: e0=min(c[0]+4,c[-1]+1)/100
        else:   # a breath follows: take the quietest moment between the word and the breath
            r=range(int((e-.05)*100),int((e+.35)*100)); m=min(r,key=lambda u:L[u]); assert L[m]<-58,(st,'no quiet moment after',W[-1],L[m]); e0=m/100
    print(f'   cut {st:14s} lead {s-s0:.2f}s at {q(s0):.0f} dB · tail {e0-e:.2f}s at {q(e0-.02) if not last else -140:.0f} dB')
    y=x[int(s0*SR):int(e0*SR)].copy(); f=int(.012*SR); y[:f]*=np.linspace(0,1,f); g=int(.05*SR); y[-g:]*=np.linspace(1,0,g)
    return y,[[w,p-s0,q-s0] for w,p,q in W]
def lufs(y):
    r=subprocess.run(['ffmpeg','-hide_banner','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-af','ebur128','-f','null','-'],input=y.astype('<f4').tobytes(),capture_output=True).stderr.decode(); return float(re.findall(r'I:\s+([-\d.]+) LUFS',r)[-1])
# hand-set cuts, only if a pause has no true silence: {(take, from or to): seconds}
AT={('raw/fix_r.s2','religious duty.'):11.955}
# (part, take, from, to, silence before in s)
L=[(k,f'raw/part{k}.s1',None,None,.35 if k==1 else 1.0) for k in range(1,len(D.PARTS)+1)]
def sw(k,*r):
    i=[q[0] for q in L].index(k); L[i:i+1]=[(k,)+x for x in r]
H='A surviving letter from'; HE='she should put it out.'; Rr='It’s a little'; RE='religious duty.'; TT='In 380, the'; TE='Nicene orthodoxy.'
sw(9,('raw/part9.s1',None,'in the Roman world.',1.0),('raw/fix_h.s3',H,HE,.6),('raw/part9.s1','The extraordinary thing',None,.6))
sw(11,('raw/part11.s1',None,'is dated June 250.',1.0),('raw/fix_r.s2',Rr,RE,.55),('raw/part11.s1','Dozens of documents',None,.6))
sw(16,('raw/part16.s1',None,'take on another meaning.',1.0),('raw/fix_t.s2',TT,TE,.6),('raw/part16.s1','Christians who followed',None,.6))
if __name__=='__main__':
    out=[];T=0;words=[[] for _ in range(len(D.PARTS))];cut=[]
    for p,st,f,t,gap in L:
        y,W=seg(st,f,t); y=y*10**((-19-lufs(y))/20); out+=[np.zeros(int(gap*SR),'f4'),y]; T+=int(gap*SR)/SR
        words[p-1]+=[[w,round(T+a,3),round(T+b,3)] for w,a,b in W]; cut.append((st,round(T,2),round(T+len(y)/SR,2))); T+=len(y)/SR
    z=np.concatenate(out+[np.zeros(int(1.0*SR),'f4')]); print('peak',np.abs(z).max(),'dur',len(z)/SR)
    said=' '.join(w for q in words for w,_,_ in q).split(); script=N(' '.join(D.P)).split(); assert said==script,[(a,b) for a,b in zip(said,script) if a!=b][:5]
    z=z*min(1,.891/np.abs(z).max())
    subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-c:a','pcm_s24le',R+'/vo/narration.wav'],input=z.astype('<f4').tobytes(),check=True)
    os.makedirs(R+'/film',exist_ok=True); json.dump({'dur':len(z)/SR,'parts':words},open(R+'/film/words.json','w'),ensure_ascii=False); [print(c) for c in cut]; open(R+'/vo/cuts.txt','w').write('\n'.join(map(str,cut)))
