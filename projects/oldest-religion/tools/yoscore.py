"""Per-syllable tone and vowel check for the Yoruba words. yoscore.py <stem>...  H/M/L targets come from the tone marks."""
import sys,json,subprocess,unicodedata as U,numpy as np,parselmouth,re
VOW=set(U.normalize('NFC','aeiouAEIOUẹọàáèéìíòóùúāīōūɛɔ'))
def syl(w):
    r=[];p=0
    for i,c in enumerate(w):
        if c in VOW: r.append((p,i+1)); p=i+1
    return r
W={U.normalize('NFC',k):v for k,v in {'Ifá':'MH','Yorùbá':'MLH','babaláwo':'MMHM','odù':'ML','ẹsẹ':'MM','īfá':'MH','jōɾùbá':'MLH','bābāláwō':'MMHM','ōdù':'ML','ɛsɛ':'MM'}.items()}
for stem in sys.argv[1:]:
    pcm=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',stem+'.mp3','-ac','1','-ar','16000','-f','f64le','-'],capture_output=True).stdout); snd=parselmouth.Sound(pcm,16000)
    pi=snd.to_pitch_ac(0.005,60,voicing_threshold=.3,pitch_ceiling=320); T=pi.xs(); F=pi.selected_array['frequency']; fo=snd.to_formant_burg(maximum_formant=5000)
    a=json.load(open(stem+'.json'))['alignment']; s=U.normalize('NFC',''.join(a['characters'])); same=len(s)==len(a['characters']); A=a['character_start_times_seconds']; B=a['character_end_times_seconds']; ok=tot=0; out=[]
    for w,t in W.items():
        for m in re.finditer(w,s):
            v=[]; f1=[]
            for x,y in syl(w):
                p,q=A[m.start()+x],B[m.start()+y-1]; k=(T>=p+(q-p)*.35)&(T<=q+.03)&(F>0); v.append(12*np.log2(np.median(F[k])/100) if k.sum()>3 else np.nan); f1.append(fo.get_value_at_time(1,p+(q-p)*.7))
            g=True; r={'L':0,'M':1,'H':2}
            for i in range(1,len(v)):
                d=v[i]-v[i-1]
                if np.isnan(d): continue
                e=r[t[i]]-r[t[i-1]]; good=(d>.7) if e>0 else (d<-.7) if e<0 else abs(d)<3.5; tot+=1; ok+=bool(good); g&=bool(good)
            out.append(f"{w}{'✓' if g else '✗'} "+'/'.join('?' if np.isnan(z) else f'{z:.0f}' for z in v)+(f" F1 {f1[0]:.0f},{f1[1]:.0f}" if t=='MM' else ''))
    print(stem.split('/')[-1],f'{ok}/{tot}',' · '.join(out),'' if same else 'ALIGN?')
