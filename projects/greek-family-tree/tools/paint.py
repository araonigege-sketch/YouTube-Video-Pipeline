"""paint.py : portrait medallions from the vase photographs -> film/fig/<key>.png. Red-figure: only the clay is kept (alpha), so the drawing lines show our vase's own glaze; colour evened to one clay.
tools/faces.txt: key file cx cy r [b] [x0 y0 x1 y1 to erase ...] in fractions of the photo's width (cx, r) and height (cy); b = black-figure, kept whole."""
import numpy as np,sys
from PIL import Image
from scipy import ndimage as nd
only=sys.argv[1:]
def matte(im,box): # marble and terracotta heads: the figure cut out of its photograph
    import onnxruntime as ort
    global SE
    if 'SE' not in globals():o=ort.SessionOptions();o.intra_op_num_threads=4;SE=ort.InferenceSession('build/models/biref.onnx',o)
    i=SE.get_inputs()[0];n=i.shape[2] if isinstance(i.shape[2],int) else 1024;a=(np.asarray(im.convert('RGB').resize((n,n),Image.LANCZOS),'f4')/255-[.485,.456,.406])/[.229,.224,.225];y=SE.run(None,{i.name:a.transpose(2,0,1)[None].astype('f4')})[-1].squeeze()
    if y.min()<-.01 or y.max()>1.01:y=1/(1+np.exp(-y))
    return np.asarray(Image.fromarray((y*255).astype('u1')).resize(im.size,Image.LANCZOS).crop(box).resize((900,900),Image.LANCZOS),'f4')/255
for l in open('tools/faces.txt'):
    p=l.split()
    if not p or p[0][0]=='#' or(only and p[0] not in only):continue
    k,f=p[:2];x,y,r=map(float,p[2:5]);bf=(p[5:6] or [''])[0] in('b','m');mb='m' in p[5:6];im=Image.open(f'media/met/{f}.jpg');w,h=im.size;R=r*w/2;c=im.crop((int(x*w-R),int(y*h-R),int(x*w+R),int(y*h+R))).resize((900,900),Image.LANCZOS)
    a=np.asarray(c,'f4')/255;r_,g,b=a[...,0],a[...,1],a[...,2];L=a@np.array([.35,.5,.15],'f4');sat=(r_-b)
    m=np.clip((sat-.16)/.16,0,1)*np.clip((r_-.28)/.16,0,1)
    if bf:m=np.ones_like(m)
    else:
        lab,n=nd.label(m>.5);z=nd.sum(m>.5,lab,range(1,n+1));keep=np.isin(lab,[i+1 for i,v in enumerate(z) if v>260]);m*=nd.binary_dilation(keep,iterations=3)
    if mb:m=matte(im,(int(x*w-R),int(y*h-R),int(x*w+R),int(y*h+R)))
    for q in range(6 if bf else 5,len(p)-3,4):
        u=[int(float(v)*900) for v in p[q:q+4]];m[u[1]:u[3],u[0]:u[2]]=0
    Lb=np.clip(L/max(.3,float(np.percentile(L[m>.5] if (m>.5).any() else L,93))),0,1.1)**(1.35 if mb else 1.0);s=m>.6;md=np.median(L[s]) if s.any() else .5;t=np.clip(L/md,0,1.45)
    clay=np.stack([t*.90,t*.49,t*.235],-1) if not bf else np.stack([Lb*.92,Lb*.52,Lb*.26],-1)
    Image.fromarray((np.dstack([clay.clip(0,1),m])*255).astype('u1')).save(f'film/fig/{k}.png');sil=nd.binary_closing(m>.4,iterations=7)
    sil=nd.binary_fill_holes(sil);A=nd.gaussian_filter(sil.astype('f4'),1.2);Image.fromarray((np.dstack([np.full((900,900,3),(.56,.30,.15)),A])*255).astype('u1')).save(f'film/fig/{k}_s.png')
