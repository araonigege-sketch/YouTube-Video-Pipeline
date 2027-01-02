"""prep.py <shard> <of> [keys] : tools/use.tsv -> film/art/<key>.jpg + <key>_d.jpg (+ cut/<key>.png for cut-outs).
mode x = object lifted off the museum backdrop on to one dark stage; numbers = centre x, centre y, height of the 16:9 picture, as fractions of the source. mode p = plain crop x0,y0,x1,y1."""
import sys,os,numpy as np,onnxruntime as ort
from pathlib import Path
from PIL import Image,ImageFilter,ImageOps
from scipy import ndimage as nd
R=Path('.');A=R/'film/art';C=R/'film/cut';A.mkdir(exist_ok=True);C.mkdir(exist_ok=True);MK=R/'build/mask';MK.mkdir(exist_ok=True)
o=ort.SessionOptions();o.enable_cpu_mem_arena=False;o.enable_mem_pattern=False;o.intra_op_num_threads=int(os.environ.get('TH','1'))
ses=lambda n:ort.InferenceSession(f'build/models/{n}',o,providers=['CPUExecutionProvider'])
mean,std=np.array([.485,.456,.406],'f4'),np.array([.229,.224,.225],'f4')
feed=lambda im,w,h:((np.asarray(im.resize((w,h),Image.BICUBIC),'f4')/255-mean)/std).transpose(2,0,1)[None]
def src(k):
    for d in('media/met','media/mp','media/drive'):
        p=R/d/f'{k}.jpg'
        if p.exists():return p
B=None;D=None;BG=np.array([15,10,8],'f4')
def mask(k,im):
    global B;f=MK/f'{k}.png'
    if f.exists():return Image.open(f)
    B=B or ses('biref.onnx');m=B.run(None,{B.get_inputs()[0].name:feed(im,1024,1024)})[-1].squeeze();m=1/(1+np.exp(-m)) if m.min()<-.01 or m.max()>1.01 else m
    l,n=nd.label(m>.4)
    if n:z=nd.sum(np.ones_like(l),l,range(1,n+1));m=m*nd.binary_dilation(np.isin(l,[i+1 for i in range(n) if z[i]>.05*z.max()]),iterations=3)
    Image.fromarray((np.clip(m,0,1)*255).astype('uint8')).save(f);return Image.open(f)
def go(k,s,mode,box):
    global D
    im=Image.open(src(s)).convert('RGB');w,h=im.size;b=[float(x) for x in box.split(',')]
    if mode=='x':
        m=mask(s,im).resize((w,h),Image.BICUBIC);H=b[2]*h;W=H*16/9;x0,y0=b[0]*w-W/2,b[1]*h-H/2;q=min(1,3000/W);ow,oh=round(W*q),round(H*q)
        T=lambda i:i.transform((ow,oh),Image.AFFINE,(W/ow,0,x0,0,H/oh,y0),Image.BICUBIC)
        if q<1:i2=im.resize((round(w*q),round(h*q)),Image.LANCZOS);m2=m.resize(i2.size,Image.LANCZOS);T=lambda i:i.transform((ow,oh),Image.AFFINE,(1,0,x0*q,0,1,y0*q),Image.BICUBIC);a=T(i2);mm=T(m2)
        else:a,mm=T(im),T(m)
        r=max(1,round(w*q/1024*.9));mm=mm.filter(ImageFilter.GaussianBlur(r));M=np.clip((np.asarray(mm,'f4')/255-.55)/.35,0,1)[...,None]
        yy,xx=np.mgrid[0:oh,0:ow];g=np.exp(-(((xx-ow/2)/(ow*.36))**2+((yy-oh*.5)/(oh*.55))**2))[...,None]
        sh=nd.gaussian_filter(M[::8,::8,0],14);sh=np.asarray(Image.fromarray((sh*255).astype('uint8')).resize((ow,oh),Image.BICUBIC),'f4')[...,None]/255
        bg=BG+np.array([62,40,24],'f4')*g*(1-.35*sh);bg=bg+np.random.default_rng(1).normal(0,1.1,(oh,ow,1)).astype('f4')
        A0=np.asarray(a,'f4');lim=np.clip(1-((((yy-oh*.48)/(oh*.62))**2)),.45,1)[...,None]  # a little light fall-off towards the top and foot
        out=Image.fromarray(np.clip(bg*(1-M)+A0*lim*M,0,255).astype('uint8'))
        c=Image.merge('RGBA',[*a.split(),Image.fromarray((M[...,0]*255).astype('uint8'))]);bb=c.getchannel('A').getbbox();c=c.crop(bb);c.thumbnail((1400,1400),Image.LANCZOS);c.save(C/f'{k}.png')
    else:
        out=im.crop((round(b[0]*w),round(b[1]*h),round(b[2]*w),round(b[3]*h)));q=min(1,3000/out.width,3600/out.height)
        if q<1:out=out.resize((round(out.width*q),round(out.height*q)),Image.LANCZOS)
        sm=np.asarray(out.resize((200,200)),'f4');ab=sm-sm.mean(2,keepdims=True);sat=np.abs(ab-ab.mean((0,1))).mean()
        if sat<4.2:  # single-ink prints: aged paper and brown ink
            g=np.asarray(ImageOps.autocontrast(out.convert('L'),cutoff=(1,2)),'f4')[...,None]/255;ink,pap=np.array([38,22,15.]),np.array([236,208,164.]);out=Image.fromarray(np.clip(ink+(pap-ink)*g**.95,0,255).astype('uint8'))
        if out.width<1500:out=out.resize((1800,round(out.height*1800/out.width)),Image.LANCZOS).filter(ImageFilter.UnsharpMask(2,60,2))
    D=D or ses('depth.onnx');w,h=out.size;r=(392*392/(w*h))**.5;dw,dh=[max(14,round(x*r/14)*14) for x in(w,h)]
    d=D.run(None,{D.get_inputs()[0].name:feed(out,dw,dh)})[0].squeeze();lo,hi=np.percentile(d,[1,99]);d=np.clip((d-lo)/(hi-lo+1e-6),0,1);d=nd.gaussian_filter(nd.grey_dilation(d,5),1.8)
    Image.fromarray((d*255).astype('uint8')).resize((round(w*640/max(w,h)),round(h*640/max(w,h))),Image.BICUBIC).save(A/f'{k}_d.jpg',quality=92)
    out.save(A/f'{k}.tmp',format='JPEG',quality=92);os.replace(A/f'{k}.tmp',A/f'{k}.jpg');print(k,*out.size,flush=True)
i,n=int(sys.argv[1]),int(sys.argv[2]);want=sys.argv[3:]
L=[l.split() for l in open('tools/use.tsv') if l.strip()];L=[l for l in L if (l[0] in want if want else not (A/f'{l[0]}.jpg').exists())]
if want==['masks']:
    for s_ in sorted({l[1] for l in [l.split() for l in open('tools/use.tsv') if l.strip()] if l[2]=='x'}):
        if not (MK/f'{s_}.png').exists():mask(s_,Image.open(src(s_)).convert('RGB'));print(s_,flush=True)
    sys.exit()
L=[l for l in L if l[2]!='x' or (MK/f'{l[1]}.png').exists()]
# same source in the same shard, so that its mask is made once
S=sorted({l[1] for l in L});L=[l for l in L if S.index(l[1])%n==i]
for l in L:
    try:go(*l)
    except Exception as e:print('FAIL',l,repr(e)[:200],flush=True)
