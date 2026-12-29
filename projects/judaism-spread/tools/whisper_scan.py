"""Whispered or breathy words: a spoken vowel has strong energy at the voice's pitch (75-320 Hz) and is periodic; a whispered one has neither.
whisper_scan.py [wav] [words.json] [min score] : for each word the best 60 ms of the vowel; then runs of words that stay far under the speaker's own norm."""
import json,re,sys,numpy as np,parselmouth,scipy.signal as sg
f=sys.argv[1] if len(sys.argv)>1 else 'vo/narration.wav'; J=json.load(open(sys.argv[2] if len(sys.argv)>2 else 'film/words.json')); W=[w for p in J['parts'] for w in p]; thr=float(sys.argv[3]) if len(sys.argv)>3 else 1.6
S=parselmouth.Sound(f).resample(16000); x=S.values[0]; H=160; n=len(x)//H
def band(a,b): y=sg.sosfiltfilt(sg.butter(4,[a,b],'band',fs=16000,output='sos'),x); e=(y[:n*H].reshape(-1,H)**2).mean(1); return np.convolve(e,np.ones(6)/6,'same')
lo,mi=band(75,320),band(500,3000); P=S.to_pitch_ac(.01,65,voicing_threshold=.3,pitch_ceiling=320); st=np.interp(np.arange(n)*.01,P.xs(),P.selected_array['strength']); st=np.convolve(st,np.ones(6)/6,'same'); db=lambda e:10*np.log10(e+1e-10)
F=[]
for w in W:
    a,b=int(w[1]*100),max(int(w[2]*100),int(w[1]*100)+4); s=slice(a,b); F.append((db(lo[s].max()),db(lo[s].max())-db(mi[s].max()),np.percentile(st[s],85)))
F=np.array(F); L=np.array([len(re.sub(r'\W','',w[0])) for w in W]); big=L>=4; m=np.median(F[big],0); s=1.483*np.median(abs(F[big]-m),0); Z=(m-F)/s; Z=np.clip(Z,-1,6); sc=Z[:,0]*.45+Z[:,1]*.25+Z[:,2]*.3; print('norm',m.round(1),'spread',s.round(2))
# phrase score: energy of the strongest vowels per phrase
G=[];g=[]
for i,w in enumerate(W):
    g.append(i)
    if re.search(r'[.!?,:;”]$',w[0]) and W[i][2]-W[g[0]][1]>=.7: G.append(g); g=[]
if g: G.append(g)
R=[]
for g in G:
    d=np.array([max(.05,W[i][2]-W[i][1]) for i in g]); q=sc[g]; R.append((float((q*d).sum()/d.sum()),float(d[q>2].sum()/d.sum()),g))
if __name__=='__main__':
    for v,p,g in sorted(R,key=lambda r:-r[0]):
        if v<thr: break
        a=W[g[0]][1]; print(f'{v:4.1f} weak {p:4.0%} {int(a//60)}:{a%60:04.1f} f0band{F[g,0].max()-m[0]:+5.1f} | '+' '.join((W[i][0].upper() if sc[i]>2 else W[i][0]) for i in g)[:110])
