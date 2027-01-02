"""narration.wav with the planned pause; ab.wav = Episode 8 as directed, then the same lines undirected; pitch and loudness spread of both"""
import json,re,numpy as np,parselmouth,subprocess,scipy.io.wavfile as wf
SR=48000;rd=lambda f:np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ar',str(SR),'-ac','1','-f','f32le','-'],capture_output=True,check=True).stdout,'<f4')
d=json.load(open('film/words.json'));g,n=d['gap'];x=rd('vo/raw.wav');i=int(g*SR);f=int(.02*SR);y=np.concatenate([x[:i]*np.r_[np.ones(i-f),np.linspace(1,0,f)],np.zeros(int(n*SR)),x[i:]*np.r_[np.linspace(0,1,f),np.ones(len(x)-i-f)]]).astype('f4');wf.write('vo/narration.wav',SR,y)
J='../january-christmas/';old=rd(J+'vo/narration.wav');W=[w for p in json.load(open(J+'film/words.json'))['parts'] for w in p];N=d['parts'][0];k=lambda s:re.sub(r'\W','',s.lower())
def find(W,a,z):
    A=[k(s) for s in a.split()];Z=[k(s) for s in z.split()];K=[k(w[0]) for w in W]
    for i in range(len(K)):
        if K[i:i+len(A)]==A:
            for j in range(i,min(i+45,len(K))):
                if K[j:j+len(Z)]==Z:return W[i][1],W[j+len(Z)-1][2]
L=[('And if you flew from','sixth of January'),('But none of that explains','the Armenians'),('One person regards a','his own mind')]
cut=lambda x,a,b:x[max(0,int((a-.08)*SR)):int((b+.18)*SR)].copy();lv=lambda s:s*.1/np.sqrt((s[abs(s)>.01]**2).mean())
O=[];U=[]
for a,z in L:
    for X,w,out,nm in((old,W,O,'ep8 '),(y,N,U,'new ')):
        r=find(w,a,z);s=lv(cut(X,*r));e=int(.01*SR);s[:e]*=np.linspace(0,1,e);s[-e:]*=np.linspace(1,0,e);out.append(s);S=parselmouth.Sound(s.astype('f8'),SR);p=S.to_pitch_ac(.01,65,pitch_ceiling=400).selected_array['frequency'];p=12*np.log2(p[p>0]/100)
        q=np.percentile(p,[5,50,95]);print(nm,a[:22].ljust(22),f'{r[1]-r[0]:5.2f}s  pitch mid {100*2**(q[1]/12):.0f} Hz  range {q[2]-q[0]:.1f} semitones  highest {100*2**(q[2]/12):.0f} Hz')
gap=np.zeros(int(.7*SR),'f4');big=np.zeros(int(1.6*SR),'f4');join=lambda v:np.concatenate([t for s in v for t in(s,gap)]);wf.write('vo/ab.wav',SR,np.concatenate([join(O),big,join(U)]).astype('f4'));print('undirected starts at',round((len(join(O))+len(big))/SR,1),'s')
