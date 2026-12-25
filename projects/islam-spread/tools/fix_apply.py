"""Put the chosen re-recorded sentences into the narration, each inside its own slot, so every later word keeps its time. Reads vo/narration_v1.wav + build/words_v1.json, writes vo/narration.wav + film/words.json."""
import sys,json,subprocess,numpy as np; sys.path.insert(0,'tools')
from fix_pick import one,find,weak,phr,m,feat,W as _; from fix_takes import ctx; from align_check import n as key
USE='n_quir1.1 n_quir2.3 b_manger.14 n_arch1.5 d_wrap.15 e_two.12 n_jos.9 g_text.12 h_preg.15 j_naz.4 n_arch2.7 k_job.3 n_pri.4 l_fact.2 m_nomagi.14 o_version.3'.split()
SR=48000
def pcm(f): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout,'<f4').copy()
x=pcm('vo/narration_v1.wav'); J=json.load(open('build/words_v1.json')); W=[w for p in J['parts'] for w in p]; G=json.load(open('build/fix.json')); N=len(x)
lev=lambda y,t:20*np.log10(np.sqrt((y[int(t*SR):int(t*SR)+480]**2).mean())+1e-7)
def quiet(y,t,d,lim,th=-62):
    "walk from t in direction d (+1/-1) to the first 40 ms of silence"
    for k in range(int(lim*100)):
        u=t+d*k*.01
        if u<0 or u>=len(y)/SR-.05: return max(0,min(u,len(y)/SR))
        if all(lev(y,max(0,u+d*j*.01))<th for j in range(4)): return u
    return None
from concurrent.futures import ThreadPoolExecutor; from fix_pick import pcm as p16
with ThreadPoolExecutor(4) as ex: fo=ex.submit(lambda:feat(p16('vo/narration_v1.wav'))); RR=dict(zip(USE,ex.map(lambda u:one((u.split('.')[0],f'vo/fix/{u}.mp3')),USE))); FO=fo.result()
for u in sorted(USE,key=lambda u:-G[u.split('.')[0]]['i']):
    k,s=u.split('.'); f=f'vo/fix/{u}.mp3'; r=RR[u]; pre,sen,post,_=ctx(k); i=G[k]['i']; c=G[k]['n']; words_=r[10]
    y=pcm(f); a,b=words_[0][0],words_[-1][1]
    s0=quiet(y,a,-1,.9); e0=quiet(y,b,1,.6); assert s0 is not None and e0 is not None,(u,'cut not silent',s0,e0); seg=y[int(s0*SR):int((e0+.03)*SR)].copy()
    # loudness: the take's neighbouring sentences are set to the film's neighbouring sentences
    p,q=W[i-1][2],W[i+c][1]; o0,o1=W[i][1],W[i+c-1][2]
    F=r[2]; np_=len(pre.split()); nn=len(post.split()); Fo=FO
    A=[m(Fo,W[i-np_][1],p)[0],m(Fo,q,W[min(len(W)-1,i+c-1+nn)][2])[0]]; B=[m(F,*r[6])[0],m(F,*r[7])[0]]; gain=float(np.mean(A)-np.mean(B)); seg*=10**(gain/20)
    e=int(.012*SR); seg[:e]*=np.linspace(0,1,e); seg[-e:]*=np.linspace(1,0,e)
    # free length: the original pauses before and after are kept, everything later moves (use only before the film is timed)
    zp=quiet(x,p,1,.6,-60); zq=quiet(x,q,-1,.6,-60); assert zp is not None and zq is not None and zq>=zp-.02,(u,'slot',p,zp,zq,q)
    gb,ga=o0-p,q-o1; pre_=max(0,gb-(zp-p)-(a-s0)); post_=max(0,ga-(q-zq)-(e0+.03-b)); t=zp+pre_+(a-s0); Z=lambda k:np.zeros(int(round(k*SR)),'f4')
    y1=np.concatenate([x[:int(zp*SR)],Z(pre_),seg,Z(post_)]); sh=len(y1)/SR-zq; x=np.concatenate([y1,x[int(zq*SR):]])
    for z_ in W[i+c:]: z_[1]=round(z_[1]+sh,3); z_[2]=round(z_[2]+sh,3)
    for j,(wa,wb) in enumerate(words_): W[i+j][1:]=[round(t+wa-a,3),round(t+wb-a,3)]
    print(f'{u:14s} {t:8.2f} shift {sh:+.2f} pauses {t-p:.2f}/{W[i+c][1]-W[i+c-1][2]:.2f} (were {gb:.2f}/{ga:.2f}) gain {gain:+.1f} peak {np.abs(seg).max():.2f}')
J['dur']=len(x)/SR; [print('overlap',W[i-1],W[i]) for i in range(1,len(W)) if W[i][1]<W[i-1][2]-.02]; x=np.clip(x,-.98,.98)
subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-c:a','pcm_s24le','vo/narration.wav'],input=x.astype('<f4').tobytes(),check=True); json.dump(J,open('film/words.json','w'),ensure_ascii=False)
