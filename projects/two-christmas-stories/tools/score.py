"""Score from Kevin MacLeod recordings (media/music, CC BY 4.0) -> audio/mus.npy + music.json. Each cue: track, film start, film end, offset in the track, lift dB.
Every track is levelled with a slow automatic gain so quiet passages stay audible under the voice."""
import numpy as np,subprocess,json,sys
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
R=Path(__file__).resolve().parents[1]; A=R/'audio'; A.mkdir(exist_ok=True); SR=48000; DUR=json.load(open(R/'film/words.json'))['dur']; N=int(SR*DUR); X=3.0
CUES=[('Crypto',0,29,0,1),('River of Io',26.8,91,4,0),('Darkest Child',89,206,0,0),('Enchanted Valley',204,289,2,0),('Angels We Have Heard',286.6,357,0,1),
 ('Suonatore di Liuto',354.8,455.5,0,0),('Silent Night',453,488.5,2,0),('Hidden Past',486.3,629.5,2,0),('Dreams Become Real',627.3,745.5,4,0),('Minstrel Guild',743.2,785.5,2,-1),
 ('Bittersweet',783.2,829,4,0),('Midnight Tale',826.8,901.5,2,0),('Lachaim',899.6,919,2,1),('Anguish',916.6,955,3,0),('Rites',952.8,1036,3,0),('Ascending the Vale',1033.8,1073,4,0),
 ('Evening Fall (Harp)',1070.8,1118.5,3,0),('Sovereign',1116.2,1161,5,0),('Bathed in the Light',1158.6,1215,4,0),('Meditation Impromptu 01',1212.8,1312.5,3,0),('Drone in D',1310.4,1364,20,0),
  ('Immersed',1361.8,1406,8,0),('At Rest',1403.8,1502.5,3,0),('Silent Night',1499.6,DUR,37,1)]
CUES=[(t,a+.36*(a>730),b+.36*(b>730 and b!=DUR),o,l) for t,a,b,o,l in CUES]   # the re-recorded sentence at 12:06 is .36 s longer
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
