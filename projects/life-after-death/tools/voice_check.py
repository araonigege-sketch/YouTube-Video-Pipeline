"""Per paragraph: level, share of voiced sound, harmonicity (low = breathy/whispered), median pitch. voice_check.py [min paragraphs shown]"""
import json,sys,os,numpy as np,parselmouth
R=os.path.abspath(os.path.dirname(__file__)+'/..'); sys.path.insert(0,R+'/tools'); import direct as D
W=[w for p in json.load(open(R+'/film/words.json'))['parts'] for w in p]; S=parselmouth.Sound(R+'/vo/narration.wav').resample(16000); k=0; o=[]
for i,p in enumerate(D.P):
    n=len(p.split()); a,b=W[k][1],W[k+n-1][2]; k+=n; q=S.extract_part(a,b); x=q.values[0]; e=np.sqrt(np.convolve(x**2,np.ones(400)/400,'same')); lv=20*np.log10(np.sqrt(np.mean(x[e>.01]**2))+1e-9)
    P=q.to_pitch_ac(.01,65,voicing_threshold=.45,pitch_ceiling=300); f=P.selected_array['frequency']; h=q.to_harmonicity_ac(.01,65).values[0]; sp=q.to_spectrum(); hi=sp.get_band_energy(3000,8000)/sp.get_band_energy(80,1000)
    o.append((i,round(a,1),round(lv,1),round((f>0).mean(),2),round(float(np.median(h[h>-100])),1),round(np.median(f[f>0])),round(10*np.log10(hi),1),D.T.get(i,'')[:28],p[:34]))
m=np.median([x[4] for x in o]); print('median level %.1f voiced %.2f hnr %.1f pitch %d hi %.1f'%tuple(np.median([x[j] for x in o]) for j in (2,3,4,5,6)))
for x in o: print(*x,sep=' | ')
