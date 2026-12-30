"""Tone check for the Yoruba words, on Scribe's word timings (ElevenLabs' own drift with IPA). yoscore.py <stem>...
Prints semitones per syllable; targets come from the tone marks (accent high, grave low, unmarked mid)."""
import sys,subprocess,numpy as np,parselmouth,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from align_check import scribe
W={'yoruba':('MLH',[.36,.66]),'orun':('LM',[.42]),'egungun':('MHH',[.25,.6]),'babatunde':('MHHH',[.27,.5,.75]),'yetunde':('HHH',[.33,.66])}
for st in sys.argv[1:]:
    p=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',st+'.mp3','-ac','1','-ar','16000','-f','f64le','-'],capture_output=True).stdout); P=parselmouth.Sound(p,16000).to_pitch_ac(.005,65,voicing_threshold=.3,octave_jump_cost=.6,pitch_ceiling=280); T=P.xs(); F=P.selected_array['frequency']; o=[];ok=tot=0
    for w,a,b in scribe(st):
        if w not in W: continue
        t,c=W[w]; c=[0]+c+[1]; v=[]
        for x,y in zip(c,c[1:]):
            q=F[(T>=a+(b-a)*(x+.15*(y-x)))&(T<=a+(b-a)*y)&(F>0)]; v.append(12*np.log2(np.median(q)/110) if len(q)>2 else np.nan)
        r=dict(L=0,M=1,H=2); g=[]
        for i in range(1,len(v)):
            d=v[i]-v[i-1]; e=r[t[i]]-r[t[i-1]]
            if not np.isnan(d): g.append(d>.7 if e>0 else d<-.7 if e<0 else abs(d)<3.5)
        ok+=sum(g); tot+=len(g); o.append(f"{w}@{a:.1f}{'✓' if all(g) else '✗'} "+'/'.join('?' if np.isnan(z) else f'{z:.1f}' for z in v))
    print(st.split('/')[-1],f'{ok}/{tot}',' · '.join(o))
