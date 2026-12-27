"""Score from Kevin MacLeod recordings (media/music, CC BY 4.0) -> audio/mus.npy + music.json. Each cue: track, film start, film end, offset in the track, lift dB.
Every track is levelled with a slow automatic gain so quiet passages stay audible under the voice."""
import numpy as np,subprocess,json,sys
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
R=Path(__file__).resolve().parents[1]; A=R/'audio'; A.mkdir(exist_ok=True); SR=48000; DUR=json.load(open(R/'film/words.json'))['dur']; N=int(SR*DUR); X=3.0
CUES=[('Echoes of Time',0,125,0,1),('Lamentation',122.6,238.6,3,0),('Ancient Rite',236.4,309,2,0),('Oppressive Gloom',306.6,394.2,3,0),('Mesmerize',392,554.2,4,0),('Symmetry',552,681.6,3,0),('Gregorian Chant',679.4,712.6,3,-1),
 ('Tranquility',710,774.8,5,0),('Kalimba Relaxation Music',772.8,841.5,4,-1),('Willow and the Light',839.2,888.2,2,0),('Comfortable Mystery',886,1004.4,2,0),('Zanzibar',1002.4,1112.4,3,-1),('Long Note Three',1110.4,1235,3,0),
 ('Mourning Song',1232.8,1290,2,0),('Memory Lane',1287.6,1364.4,2,0),('Floating Cities',1362.2,1480.6,3,0),('Winter Reflections',1478.4,1613.6,2,0),('Frozen Star',1611.4,1699,3,0),('Echoes of Time v2',1696.6,DUR,2,1)]
def load(t):
    x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',str(R/f'media/music/{t}.mp3'),'-ar',str(SR),'-ac','2','-f','f32le','-'],capture_output=True,check=True).stdout,'<f4').reshape(-1,2)
    h=SR//10; m=len(x)//h; e=np.sqrt((x[:m*h].reshape(m,h*2)**2).mean(1))+1e-5; k=np.hanning(91); k/=k.sum(); s=np.sqrt(np.convolve(np.pad(e**2,45,'edge'),k,'valid')); ref=np.sqrt(np.median(e**2)); g=np.clip((ref/s)**.65,.35,4)
    y=x*np.interp(np.arange(len(x)),np.arange(m)*h+h/2,g)[:,None].astype('f4'); return y/np.sqrt((y**2).mean())*.1, s
if __name__=='__main__':
    names=sorted({c[0] for c in CUES}); T=dict(zip(names,ThreadPoolExecutor(4).map(load,names))); mus=np.zeros((N,2),'f4')
    for t,a,b,o,l in CUES:
        y=T[t][0]; n=int((b-a)*SR); i=int(a*SR); s=y[int(o*SR):int(o*SR)+n]
        if len(s)<n: print('SHORT',t,a,round(len(s)/SR,1),'of',b-a)
        n=min(len(s),N-i); s=s[:n].copy(); hit=False; fi=int((.02 if hit else 1.2 if o<1 else X)*SR); fo=int((1.8 if False else 3.2 if b==DUR else X)*SR)
        s[:fi]*=np.sin(np.linspace(0,np.pi/2,fi))[:,None]; s[-fo:]*=np.cos(np.linspace(0,np.pi/2,fo))[:,None]; mus[i:i+n]+=s*10**(l/20)
    np.save(A/'mus.npy',mus)
    json.dump({'credit':'{title} by Kevin MacLeod (incompetech.com), licensed under Creative Commons: By Attribution 4.0, https://creativecommons.org/licenses/by/4.0/','tracks':[{'title':t,'artist':'Kevin MacLeod','source':'https://incompetech.com/music/royalty-free/','licence':'CC BY 4.0','at':sorted([round(c[1],1),round(c[2],1)] for c in CUES if c[0]==t)} for t in names]},open(R/'music.json','w'),indent=1)
    e=np.sqrt((mus[:N//SR*SR].reshape(-1,SR*2)**2).mean(1)); print('level per 30 s (dB):',' '.join(f'{20*np.log10(e[i:i+30].mean()+1e-6):.0f}' for i in range(0,len(e),30)))
