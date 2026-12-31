"""Crop, tint and depth-map the artworks -> film/art/<k>.jpg + <k>_d.jpg; cut-outs and coins -> film/cut/<k>.png.
usage: art.py art|cut|coin <shard> <of>. Models (MIT / Apache-2.0): build/models/biref.onnx, depth.onnx (see fetch.sh)."""
import sys,json,numpy as np,onnxruntime as ort
from pathlib import Path
from PIL import Image,ImageFilter,ImageOps,ImageDraw,ImageChops
from scipy import ndimage as nd
R=Path(__file__).resolve().parents[1]; S=R/'media/art2'; A=R/'film/art'; C=R/'film/cut'; A.mkdir(exist_ok=True); C.mkdir(exist_ok=True); M=R/'build/models'
CROP=dict(l.split(' ',1) for l in (R/'tools/crops.txt').read_text().splitlines() if l.strip())
keys=[l.split()[0] for n in('art.tsv','wart.tsv','extra.tsv') if (R/'tools'/n).exists() for l in (R/'tools'/n).read_text().splitlines() if l.strip() and (S/f'{l.split()[0]}.jpg').exists()]
CUT=(R/'tools/cuts.txt').read_text().split(); COIN=[]; KEEP=(R/'tools/keep.txt').read_text().split(); HOLES=(R/'tools/holes.txt').read_text().split()
import os; o=ort.SessionOptions(); o.enable_cpu_mem_arena=False; o.enable_mem_pattern=False; o.intra_op_num_threads=int(os.environ.get('TH','1'))
def ses(n): return ort.InferenceSession(str(M/n),o,providers=['CPUExecutionProvider'])
def crop(k):
    im=Image.open(S/f'{k}.jpg').convert('RGB'); w,h=im.size
    if k in CROP: a=[float(x) for x in CROP[k].split(',')]; im=im.crop((int(a[0]*w),int(a[1]*h),int(a[2]*w),int(a[3]*h)))
    return im
mean,std=np.array([.485,.456,.406],'f4'),np.array([.229,.224,.225],'f4')
def feed(im,w,h): return ((np.asarray(im.resize((w,h),Image.BICUBIC),'f4')/255-mean)/std).transpose(2,0,1)[None]
def art(k,s):
    im=crop(k); w,h=im.size; r=(518*518/(w*h))**.5; dw,dh=[max(14,round(x*r/14)*14) for x in (w,h)]
    d=s.run(None,{s.get_inputs()[0].name:feed(im,dw,dh)})[0].squeeze(); lo,hi=np.percentile(d,[1,99]); d=np.clip((d-lo)/(hi-lo+1e-6),0,1); d=nd.gaussian_filter(nd.grey_dilation(d,5),1.6)
    D=Image.fromarray((d*255).astype('uint8')).resize((round(w*640/max(w,h)),round(h*640/max(w,h))),Image.BICUBIC); D.save(A/f'{k}_d.jpg',quality=92)
    colour(k,im,D,1500)
def colour(k,im,D,lim):
    w,h=im.size; q=max(1,min(w,h)/lim,max(w,h)/8000); im=im.resize((round(w/q),round(h/q)),Image.LANCZOS) if q>1 else im
    if min(im.size)<1000: f=1000/min(im.size); im=im.resize((round(im.width*f),round(im.height*f)),Image.LANCZOS).filter(ImageFilter.UnsharpMask(2,60,2))
    a=np.asarray(im,'f4'); small=np.asarray(im.resize((200,200)),'f4'); ab=small-small.mean(2,keepdims=True); sat=np.abs(ab-ab.mean((0,1))).mean()
    PH=(R/'tools/photos.txt').read_text().split()
    if k in PH and sat<9: # real photographs keep their own look: black and white, very slightly warm
        g=np.asarray(ImageOps.autocontrast(im.convert('L'),cutoff=(.5,.5)),'f4')/255; a=np.array([16,13,10.])+(np.array([250,242,228.])-np.array([16,13,10.]))*g[...,None]
    elif sat<4.2 and k not in KEEP: # single-ink print or drawing: warm paper near, cool air far, brown ink
        g=np.asarray(ImageOps.autocontrast(im.convert('L'),cutoff=(1,2)),'f4')/255; dd=np.asarray(D.resize(im.size,Image.BICUBIC),'f4')/255; dd=nd.gaussian_filter(dd,12)[...,None]
        near,mid,far=np.array([252,224,170.]),np.array([240,214,178.]),np.array([176,202,206.]); pap=np.where(dd>.45,mid+(near-mid)*np.clip((dd-.45)/.55,0,1),far+(mid-far)*np.clip(dd/.45,0,1)); ink=np.array([40,22,14.]); a=ink+(pap-ink)*(g[...,None]**.92)
    Image.fromarray(np.clip(a,0,255).astype('uint8')).save(A/f'{k}.tmp',format='JPEG',quality=91); os.replace(A/f'{k}.tmp',A/f'{k}.jpg'); print(k,im.size,round(float(sat),1),flush=True)
def cut(k,s): # mask aligned with art/<k>.jpg -> art/<k>_m.jpg, bounding box in art/<k>_m.json
    im=crop(k); w,h=im.size; m=s.run(None,{s.get_inputs()[0].name:feed(im,1024,1024)})[-1].squeeze(); m=1/(1+np.exp(-m)) if m.min()<-.01 or m.max()>1.01 else m
    m=Image.fromarray((np.clip(m,0,1)*255).astype('uint8')).resize((w,h),Image.BICUBIC); l,n=nd.label(np.asarray(m)>110)
    if n: z=nd.sum(np.ones_like(l),l,range(1,n+1)); keep=np.isin(l,[i+1 for i in range(n) if z[i]>.05*z.max()]); m=Image.fromarray((np.asarray(m)*nd.binary_dilation(keep,iterations=4)).astype('uint8'))
    f=1400/max(m.size); m=m.resize((round(w*f),round(h*f)),Image.BICUBIC); m=Image.fromarray((nd.binary_fill_holes(np.asarray(m)>120)*255).astype('uint8')) if k not in HOLES else m
    m=Image.fromarray(np.clip((np.asarray(m.filter(ImageFilter.MinFilter(3)).filter(ImageFilter.GaussianBlur(1.2)),'f4')-50)*1.6,0,255).astype('uint8')); a=np.asarray(m)>100; ys,xs=np.where(a); W,H=m.size
    m.save(A/f'{k}_m.jpg',quality=92); json.dump([xs.min()/W,ys.min()/H,xs.max()/W,ys.max()/H,W/H],open(A/f'{k}_m.json','w'),default=float); print('cut',k,m.size,round(float(a.mean()),2),flush=True)
def coin(k):
    im=Image.open(S/f'{k}.jpg').convert('RGB'); a=np.asarray(im,'f4'); bg=np.median(a[:6].reshape(-1,3),0); m=nd.binary_opening(nd.binary_fill_holes(nd.binary_closing(np.abs(a-bg).max(2)>16,iterations=4)),iterations=4); l,n=nd.label(m); b=sorted(nd.find_objects(l),key=lambda s:-(s[0].stop-s[0].start)*(s[1].stop-s[1].start))[:2]; b.sort(key=lambda s:s[1].start)
    for c,s in zip('ab',b):
        y0,y1,x0,x1=s[0].start,s[0].stop,s[1].start,s[1].stop; r=max(y1-y0,x1-x0)//2; cx,cy=(x0+x1)//2,(y0+y1)//2; box=(cx-r,cy-r,cx+r,cy+r); q=im.crop(box).resize((640,640),Image.LANCZOS).filter(ImageFilter.UnsharpMask(2,80,2)); mm=Image.fromarray((m*255).astype('uint8')).crop(box).resize((640,640),Image.BICUBIC).filter(ImageFilter.MinFilter(5)).filter(ImageFilter.GaussianBlur(1.5)); q.putalpha(mm); q.save(C/f'{k}_{c}.png'); print('coin',k,c,r*2)
mode,i,n=sys.argv[1],int(sys.argv[2]),int(sys.argv[3])
if mode=='art': s=ses('depth.onnx'); [art(k,s) for k in [k for k in keys if k not in COIN and not (A/f'{k}.jpg').exists()][i::n]]
if mode=='cut': s=ses('biref.onnx'); [cut(k,s) for k in [k for k in CUT if k in keys][i::n] if not (A/f'{k}_m.jpg').exists()]
if mode=='coin': [coin(k) for k in COIN]
if mode=='up': # sharper originals from media/up over the same picture: same crop, tint and depth, short side up to 2200
    S=R/'media/up'
    for k in sys.argv[4:]:
        old=Image.open(A/f'{k}.jpg').size; im=crop(k); D=Image.open(A/f'{k}_d.jpg').convert('L')
        if min(im.size)<=min(Image.open(R/f'media/art2/{k}.jpg').size): print('no gain',k); continue
        assert abs(im.width/im.height-old[0]/old[1])<.02,(k,im.size,old); colour(k,im,D,2200)
