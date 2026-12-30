"""Swap one re-recorded sentence into the narration with its original pauses; every later word moves. Used for the 1,800-years line at 12:06."""
import sys,json,subprocess,numpy as np; sys.path.insert(0,'tools')
import fix_pick as F
F.ctx=lambda k:('His letter survives because the church historian Eusebius copied it. So this isn’t a modern gotcha.','Christians were wrestling with it around eighteen hundred years ago.','Matthew’s list has another quirk.','')
SR=48000; pcm=lambda f:np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout,'<f4').copy()
x=pcm('build/narration_before1800.wav'); J=json.load(open('build/words_before1800.json')); N0=len(x)/SR; f='vo/fix/r_1800.2.mp3'; r=F.one(('r',f)); y=pcm(f)
part=next(p for p in J['parts'] if any(w[0]=='seventeen' for w in p)); s=[w[0] for w in part].index('seventeen'); part.insert(s,['around',0,0]); part[s+1][0]='eighteen'
W=[w for p in J['parts'] for w in p]; i=[w[0] for w in W].index('around',W.index(part[s-5]))-5; c=10; assert ' '.join(w[0] for w in W[i:i+c])==r[8],[w[0] for w in W[i:i+c]]
lev=lambda y,t:20*np.log10(np.sqrt((y[int(t*SR):int(t*SR)+480]**2).mean())+1e-7)
def quiet(y,t,d,lim,th=-60):
    for k in range(int(lim*100)):
        u=t+d*k*.01
        if all(lev(y,max(0,u+d*j*.01))<th for j in range(4)): return u
    raise SystemExit(f'no silence near {t}')
w=r[10]; a,b=w[0][0],w[-1][1]; s0=quiet(y,a,-1,.4); e0=quiet(y,b,1,.4); seg=y[int(s0*SR):int((e0+.03)*SR)].copy()
FN=F.feat(F.pcm('build/narration_before1800.wav')); nb=np.mean([F.m(FN,W[i-6][1],W[i-1][2])[0],F.m(FN,W[i+c][1],W[i+c+4][2])[0]]); g=nb-np.mean([F.m(r[2],*r[6])[0],F.m(r[2],*r[7])[0]]); seg*=10**(g/20); e=int(.012*SR); seg[:e]*=np.linspace(0,1,e); seg[-e:]*=np.linspace(1,0,e)
p,q=W[i-1][2],W[i+c][1]; o0,o1=W[i][1],W[i+c-1][2]; zp=quiet(x,p,1,.3); zq=quiet(x,q,-1,.4); assert zq>=zp-.02
pre=max(0,(o0-p)-(zp-p)-(a-s0)); post=max(0,(q-o1)-(q-zq)-(e0+.03-b)); t=zp+pre+(a-s0); Z=lambda k:np.zeros(int(round(k*SR)),'f4')
y1=np.concatenate([x[:int(zp*SR)],Z(pre),seg,Z(post)]); sh=len(y1)/SR-zq; x2=np.concatenate([y1,x[int(zq*SR):]])
for z in W[i+c:]: z[1]=round(z[1]+sh,3); z[2]=round(z[2]+sh,3)
for j,(wa,wb) in enumerate(w): W[i+j][1:]=[round(t+wa-a,3),round(t+wb-a,3)]
d0=J['dur']; J['dur']=d0+sh; print('sentence at',round(t,2),'shift',round(sh,3),'pauses',round(t-p,2),round(W[i+c][1]-W[i+c-1][2],2),'were',round(o0-p,2),round(q-o1,2),'gain',round(g,1),'frames',round(d0*30),'->',round(J['dur']*30),'wav',round(N0,2),round(d0,2))
subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-c:a','pcm_s24le','vo/narration.wav'],input=np.clip(x2,-.98,.98).astype('<f4').tobytes(),check=True); json.dump(J,open('film/words.json','w'),ensure_ascii=False)
