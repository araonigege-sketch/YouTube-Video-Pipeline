"""Sentence by sentence: level (dB), voiced share, harmonicity, breath (dB: 2-8 kHz vs 0-1 kHz). sent_check.py <stem> [n sentences] [skip]"""
import sys,os,subprocess,json,re,numpy as np,parselmouth
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from align_check import scribe
def rows(st,n=99,sk=0):
    scribe(st); W=[w for w in json.load(open(st+'.stt.json'))['words'] if w['type']=='word']; S=[];c=[]
    for w in W:
        c.append(w)
        if re.search(r'[.?!]["”]?$',w['text']): S.append(c);c=[]
    x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',st+'.mp3','-ac','1','-ar','22050','-f','f64le','-'],capture_output=True).stdout); P=parselmouth.Sound(x,22050); o=[]
    for s in S[sk:sk+n]:
        q=P.extract_part(max(0,s[0]['start']-.03),s[-1]['end']+.03); y=q.values[0]; e=np.sqrt(np.convolve(y**2,np.ones(500)/500,'same')); f=q.to_pitch_ac(.01,65,voicing_threshold=.45,pitch_ceiling=300).selected_array['frequency']; h=q.to_harmonicity_ac(.01,65).values[0]; sp=q.to_spectrum()
        cpp=parselmouth.praat.call(parselmouth.praat.call(q,'To PowerCepstrogram',60,.005,5000,50),'Get CPPS',False,.02,.0005,60,330,.05,'Parabolic',.001,.05,'Straight','Robust')
        o.append((round(20*np.log10(np.sqrt(np.mean(y[e>.01]**2))+1e-9),1),round((f>0).mean(),2),round(float(np.median(h[h>-100])),1),round(cpp,1),' '.join(w['text'] for w in s)[:52]))
    return o
if __name__=='__main__':
    st=sys.argv[1]; print('==',st)
    for r in rows(st,int(sys.argv[2]) if len(sys.argv)>2 else 99,int(sys.argv[3]) if len(sys.argv)>3 else 0): print('  ',*r)
