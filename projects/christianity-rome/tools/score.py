"""Score from Kevin MacLeod recordings (media/music, CC BY 4.0) -> audio/mus.npy + music.json. Each cue: track, film start, film end, offset in the track, lift dB.
Every track is levelled with a slow automatic gain so quiet passages stay audible under the voice."""
import numpy as np,subprocess,json,sys
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
R=Path(__file__).resolve().parents[1]; A=R/'audio'; A.mkdir(exist_ok=True); SR=48000; DUR=json.load(open(R/'film/words.json'))['dur']; N=int(SR*DUR); X=3.0
CUES=[('Hidden Wonders',0,137.4,0,1),('Digya',134.8,260,3,-1),('Journey To Ascend',257.6,354,2,0),('The Sky of our Ancestors',351.4,439.4,3,0),('Enchanted Journey',436.8,480.6,2,0),('Return of the Mummy',478,557.4,2,0),('Infados',554.8,642.6,3,-1),
 ('For Originz',640.2,773,2,0),('Dama-May',770.6,881.6,3,0),('Vulcan',879.2,954.4,3,0),('Majestic Hills',951.8,1018.6,3,0),('River Fire',1016.2,1161.2,3,0),('Lost Time',1158.8,1270.4,2,0),('Decline',1267.8,1340.6,2,0),
 ('Sad Trio',1338,1440,3,0),('Slow Heat',1437.6,1540.4,3,-1),('Trio for Piano, Cello, and Clarinet',1538,1606,2,0),('Crossing the Divide',1603.6,1694.4,2,0),('Hidden Wonders',1691.6,DUR,20,1)]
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
