"""Score from Kevin MacLeod recordings (media/music, CC BY 4.0) -> audio/mus.npy + music.json. Each cue: track, film start, film end, offset in the track, lift dB.
Every track is levelled with a slow automatic gain so quiet passages stay audible under the voice."""
import numpy as np,subprocess,json,sys
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
R=Path(__file__).resolve().parents[1]; A=R/'audio'; A.mkdir(exist_ok=True); SR=48000; DUR=json.load(open(R/'film/words.json'))['dur']; N=int(SR*DUR); X=3.0
CUES=[('Danse Morialta',0,109.5,0,1),('Atlantean Twilight',106.5,242,0,1),('Evening of Chaos',239,339.5,12,0),('Magic Forest',336.5,468,0,0),('The Descent',465,549,0,0),('Stormfront',546,618.5,0,0),('Soaring',615.5,735,0,0),('Dewdrop Fantasy',732,806.5,0,0),('Interloper',803.5,908,0,0),('Lightless Dawn',905,976,60,0),('Ghost Processional',973,1065,0,0),('Private Reflection',1062,1116.5,0,0),('Truth of the Legend',1113.5,1200,0,-1),('Clash Defiant',1197,1273.5,0,-1),('Errigal',1270.5,1388.5,0,0),('Danse Morialta',1385.5,1480,0,1),('Skye Cuillin',1477,1532.5,0,0),('Hush',1529.5,1638,0,0),('Despair and Triumph',1635,1762,30,0),('Constance',1759,1809,0,0),('Shores of Avalon',1806,1843,120,0),('Tranquility Base',1840,1895,30,0),('Awaiting Return',1892,DUR,0,2)]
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
