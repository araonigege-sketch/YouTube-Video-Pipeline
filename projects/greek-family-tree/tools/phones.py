"""What the voice really says, in IPA: phones.py <wav> <words.json> name[,name...]  (wav2vec2 espeak phoneme model, ONNX; folder in $W2V)"""
import sys,os,json,re,numpy as np,subprocess,onnxruntime as ort
from collections import defaultdict
D=os.environ.get('W2V','/tmp/claude-0/s/573285870143/scratchpad/models/w2v'); V={v:k for k,v in json.load(open(D+'/vocab.json')).items()}
o=ort.SessionOptions(); o.intra_op_num_threads=4; S=ort.InferenceSession(D+'/m.onnx',o)
x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',sys.argv[1],'-ac','1','-ar','16000','-f','f32le','-'],capture_output=True,check=True).stdout,'<f4'); W=[w for p in json.load(open(sys.argv[2]))['parts'] for w in p]
k=lambda s:re.sub(r"[^a-z]","",s.lower().replace('’s','')); G=defaultdict(list)
for w in W: G[k(w[0])].append(w)
for n in sys.argv[3].split(','):
    r=[]
    for w in G.get(k(n),[])[:int(os.environ.get('MAX','6'))]:
        a,b=max(0,w[1]-.9),w[2]+.7; y=x[int(a*16000):int(b*16000)]; y=(y-y.mean())/(y.std()+1e-6); L=S.run(None,{S.get_inputs()[0].name:y[None].astype('f4')})[0][0]; i=L.argmax(1); dt=(b-a)/len(i); s='';q=0
        for j,c in enumerate(i):
            t=a+j*dt
            if c!=q and c>3 and w[1]-.05<=t<=w[2]+.03: s+=V[c]
            q=c
        r.append(f'{int(w[1]//60)}:{w[1]%60:04.1f} {s}')
    print(f'{n:14s}',' | '.join(r))
