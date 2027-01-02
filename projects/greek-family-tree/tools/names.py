"""names.py <stem>... : for each capitalised word of a test recording, the phonemes the voice really says (wav2vec2, ONNX)"""
import sys,os,json,re,numpy as np,subprocess,onnxruntime as ort
D='/tmp/claude-0/s/573285870143/scratchpad/models/w2v';V={v:k for k,v in json.load(open(D+'/vocab.json')).items()};o=ort.SessionOptions();o.intra_op_num_threads=4;S=ort.InferenceSession(D+'/m.onnx',o)
for st in sys.argv[1:]:
    a=json.load(open(st+'.json'))['alignment'];t=''.join(c[0] if c else ' ' for c in a['characters']);x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',st+'.mp3','-ac','1','-ar','16000','-f','f32le','-'],capture_output=True,check=True).stdout,'<f4');out=[]
    P=[];N=len(x);step=16000*12
    for s in range(0,N,step):
        u,v=max(0,s-16000),min(N,s+step+16000);y=x[u:v];y=(y-y.mean())/(y.std()+1e-6);L=S.run(None,{S.get_inputs()[0].name:y[None].astype('f4')})[0][0].argmax(1);dt=(v-u)/16000/len(L);q=0
        for j,c in enumerate(L):
            T=u/16000+j*dt
            if s/16000<=T<(s+step)/16000 and c!=q and c>3:P.append((T,V[c]))
            q=c
    for m in re.finditer(r'(/[^/]+/|[\w’\-]+)',t):
        w=m.group()
        if not(w[0].isupper() or w[0]=='/' or w=='aphros'):continue
        b,e=a['character_start_times_seconds'][m.start()],a['character_end_times_seconds'][m.end()-1];out.append(f"{w}={''.join(c for T,c in P if b-.04<=T<=e+.02)}")
    print('==',st,'\n  '+'  '.join(out))
