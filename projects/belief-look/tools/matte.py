"""tools/matte.py <key:art folder>... : soft cut-out of a figure (BiRefNet) and the backdrop with the figure painted away, for words that stand behind it. Writes film/fig/<key>_f.png and _b.jpg"""
import sys,numpy as np,onnxruntime as ort,os
from PIL import Image
from scipy import ndimage as nd
o=ort.SessionOptions();o.enable_cpu_mem_arena=False;o.intra_op_num_threads=3
s=ort.InferenceSession('/tmp/claude-0/s/573285870143/scratchpad/models/biref.onnx',o,providers=['CPUExecutionProvider']);os.makedirs('film/fig',exist_ok=True)
for a in sys.argv[1:]:
    k,d=a.split(':');im=Image.open(f'{d}/{k}.jpg').convert('RGB');x=np.asarray(im.resize((1024,1024),Image.LANCZOS),'f4')/255;x=((x-[.485,.456,.406])/[.229,.224,.225]).transpose(2,0,1)[None].astype('f4')
    y=s.run(None,{s.get_inputs()[0].name:x})[-1].squeeze();y=1/(1+np.exp(-y)) if y.min()<0 or y.max()>1 else y
    m=np.asarray(Image.fromarray((np.clip(y,0,1)*255).astype('u1')).resize(im.size,Image.BICUBIC),'f4')/255;m=np.clip((m-.12)/.76,0,1)
    A=np.asarray(im,'f4');hole=nd.binary_dilation(m>.02,iterations=14);q=4;B=A[::q,::q].copy();h=hole[::q,::q];w=(~h).astype('f4');F=B*w[...,None]
    for sg in(6,14,30,60,120,240):
        n=nd.gaussian_filter(w,sg);f=np.stack([nd.gaussian_filter(F[...,c],sg) for c in range(3)],-1)/np.maximum(n,1e-5)[...,None];u=h&(n>.02)
        if sg==6: R=B.copy();left=h.copy()
        t=left&u;R[t]=f[t];left&=~u
    R=np.stack([np.where(h,nd.gaussian_filter(R[...,c],8),R[...,c]) for c in range(3)],-1)
    R=np.asarray(Image.fromarray(R.clip(0,255).astype('u1')).resize(im.size,Image.BICUBIC),'f4');e=nd.gaussian_filter(hole.astype('f4'),6)[...,None];g=np.random.default_rng(1).normal(0,5,im.size[::-1])[...,None]
    Image.fromarray((A*(1-e)+(R+g)*e).clip(0,255).astype('u1')).save(f'film/fig/{k}_b.jpg',quality=92)
    # edge colours cleaned so no backdrop rim shows
    solid=m>.97;i=nd.distance_transform_edt(~solid,return_distances=False,return_indices=True);C=A[i[0],i[1]];c=np.where((m<.97)[...,None],C*.75+A*.25,A)
    Image.fromarray(np.dstack([c,m*255]).clip(0,255).astype('u1')).save(f'film/fig/{k}_f.png');print(k,im.size,round(float(m.mean()),3))
