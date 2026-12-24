"""Pitch (semitones, relative to the median of the surrounding phrase) across marked words. tones.py <stem> <word|word...>"""
import sys,json,subprocess,numpy as np,parselmouth
stem=sys.argv[1]; words=sys.argv[2].split('|')
pcm=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',stem+'.mp3','-ac','1','-ar','16000','-f','f64le','-'],capture_output=True).stdout)
pi=parselmouth.Sound(pcm,16000).to_pitch_ac(0.005,60,voicing_threshold=.35,pitch_ceiling=300); T=pi.xs(); F=pi.selected_array['frequency']
a=json.load(open(stem+'.json'))['alignment']; s=''.join(a['characters']); A=a['character_start_times_seconds']; B=a['character_end_times_seconds']
for w in words:
    i=-1
    while (i:=s.find(w,i+1))>=0:
        x,y=A[i],B[i+len(w)-1]; m=(T>x-1)&(T<y+1)&(F>0); r=np.median(F[m]); q=(T>=x)&(T<=y)
        f=F[q]; n=8; seg=np.array_split(f,n); print(f'{w:14s} {x:6.2f}-{y:5.2f}',' '.join(f'{12*np.log2(np.median(z[z>0])/r):+5.1f}' if (z>0).sum()>2 else '   . ' for z in seg))
