"""Score from Kevin MacLeod recordings (media/music, CC BY 4.0) -> audio/mus.npy + music.json. Each cue: track, film start, film end, offset in the track, lift dB.
Every track is levelled with a slow automatic gain so quiet passages stay audible under the voice."""
import numpy as np,subprocess,json,sys
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
R=Path(__file__).resolve().parents[1]; A=R/'audio'; A.mkdir(exist_ok=True); SR=48000; DUR=json.load(open(R/'film/words.json'))['dur']; N=int(SR*DUR); X=3.0
CUES=[('Ossuary 1 - A Beginning',0,27,0,0),('Dhaka',24.4,57,0,0),('The Pyre',54,85,4,0),('Teller of the Tales',82.6,155.5,0,0),
 ('Dhaka',153.2,238.5,40,0),('Virtutes Instrumenti',236.8,322,6,0),('Healing',320,411.2,10,0),('Mystery Bazaar',413.4,457.4,2,0),('Tempting Secrets',458.1,509,0,1),
 ('Temple of the Manes',506.9,587,0,0),('Shamanistic',585.2,670.5,4,0),('Long Road Ahead',669.0,706.5,30,2),('Night Vigil',704.6,833.5,4,0),('Heart of Nowhere',831.2,987,2,0),
 ('Accralate',984.6,1074.5,4,0),('Tabuk',1072.6,1111,4,0),('Plaint',1109,1150.5,3,0),('Dhaka',1148.5,1186,128,0),('Ishikari Lore',1183.9,1207,4,0),('Desert City',1205.2,1235,3,0),
 ('Angevin',1233.2,1279,6,0),('Lord of the Land',1276.9,1367.2,4,0),('Ossuary 1 - A Beginning',1365.4,1404.6,60,0),('The Parting',1407.4,DUR,113,1)]
def load(t):
    x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',str(R/f'media/music/{t}.mp3'),'-ar',str(SR),'-ac','2','-f','f32le','-'],capture_output=True,check=True).stdout,'<f4').reshape(-1,2)
    h=SR//10; m=len(x)//h; e=np.sqrt((x[:m*h].reshape(m,h*2)**2).mean(1))+1e-5; k=np.hanning(91); k/=k.sum(); s=np.sqrt(np.convolve(np.pad(e**2,45,'edge'),k,'valid')); ref=np.sqrt(np.median(e**2)); g=np.clip((ref/s)**.65,.35,4)
    y=x*np.interp(np.arange(len(x)),np.arange(m)*h+h/2,g)[:,None].astype('f4'); return y/np.sqrt((y**2).mean())*.1, s
if __name__=='__main__':
    names=sorted({c[0] for c in CUES}); T=dict(zip(names,ThreadPoolExecutor(4).map(load,names))); mus=np.zeros((N,2),'f4')
    for t,a,b,o,l in CUES:
        y=T[t][0]; n=int((b-a)*SR); i=int(a*SR); s=y[int(o*SR):int(o*SR)+n]
        if len(s)<n: print('SHORT',t,a,round(len(s)/SR,1),'of',b-a)
        n=min(len(s),N-i); s=s[:n].copy(); hit=t=='Tempting Secrets'; fi=int((.02 if hit else 1.2 if o<1 else X)*SR); fo=int((1.8 if b in(411.2,457.4,1404.6) else 3.2 if b==DUR else X)*SR)
        s[:fi]*=np.sin(np.linspace(0,np.pi/2,fi))[:,None]; s[-fo:]*=np.cos(np.linspace(0,np.pi/2,fo))[:,None]; mus[i:i+n]+=s*10**(l/20)
    np.save(A/'mus.npy',mus)
    json.dump({'credit':'{title} by Kevin MacLeod (incompetech.com), licensed under Creative Commons: By Attribution 4.0, https://creativecommons.org/licenses/by/4.0/','tracks':[{'title':t,'artist':'Kevin MacLeod','source':'https://incompetech.com/music/royalty-free/','licence':'CC BY 4.0','at':sorted([round(c[1],1),round(c[2],1)] for c in CUES if c[0]==t)} for t in names]},open(R/'music.json','w'),indent=1)
    e=np.sqrt((mus[:N//SR*SR].reshape(-1,SR*2)**2).mean(1)); print('level per 30 s (dB):',' '.join(f'{20*np.log10(e[i:i+30].mean()+1e-6):.0f}' for i in range(0,len(e),30)))
