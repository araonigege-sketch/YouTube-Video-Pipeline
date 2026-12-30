"""The hook's stone: a tileable travertine (colour, normal, height) and slabs with true V-cut Roman lettering, faded red lead in the grooves -> film/img/hk_*.jpg"""
import numpy as np,cv2,io,sys
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
from fontTools.ttLib import TTFont
R=Path(__file__).resolve().parents[1]; O=R/'film/img'; O.mkdir(exist_ok=True); rg=np.random.default_rng(7)
f=TTFont(R/'film/fonts/cinzel-latin-600-normal.woff2'); f.flavor=None; B=io.BytesIO(); f.save(B)
def font(s): B.seek(0); return ImageFont.truetype(io.BytesIO(B.getvalue()),s)
def tnoise(n,kx,ky,oct_=5,g=.5,sd=0):
    r=np.random.default_rng(sd); o=np.zeros((n,n),'f4'); a=1; t=0
    for i in range(oct_):
        c=r.random((ky*2**i,kx*2**i)).astype('f4'); c=np.pad(c,2,mode='wrap'); h,w=c.shape
        y=(np.arange(n)+.5)/n*(ky*2**i)+1.5; x=(np.arange(n)+.5)/n*(kx*2**i)+1.5; X,Y=np.meshgrid(x.astype('f4'),y.astype('f4')); o+=a*cv2.remap(c,X,Y,cv2.INTER_CUBIC); t+=a; a*=g
    return o/t
def norm(h,k):
    dx=(np.roll(h,-1,1)-np.roll(h,1,1))*k; dy=(np.roll(h,-1,0)-np.roll(h,1,0))*k; z=np.ones_like(h); l=np.sqrt(dx*dx+dy*dy+1); return np.stack([(-dx/l*.5+.5),(dy/l*.5+.5),(z/l*.5+.5)],-1)
def save(n,a,q=93): Image.fromarray((np.clip(a,0,1)*255).astype('uint8')).save(O/f'hk_{n}.jpg',quality=q,subsampling=0)
N=2048
band=tnoise(N,2,14,5,.55,1); fine=tnoise(N,64,96,4,.6,2); big=tnoise(N,3,3,4,.5,3); st=tnoise(N,10,70,4,.55,4); pit=tnoise(N,70,190,3,.6,5); pm=tnoise(N,4,16,3,.5,6)
p=np.clip((pit-.665-.10*(.62-pm)*4)*8,0,1); p=cv2.GaussianBlur(p,(0,0),1.1)
H=.5+.10*(big-.5)+.10*(st-.5)+.05*(fine-.5)-.42*p; H=H.astype('f4')
def col(b,s,fi,g,p):
    c0,c1,c2=np.array([.80,.735,.635]),np.array([.70,.60,.47]),np.array([.89,.85,.77]); t=np.clip((b-.42)*2.6,0,1)[...,None]; u=np.clip((s-.46)*4,0,1)[...,None]; c=c0*(1-t)+c1*t; c=c*(1-.45*u)+c2*.45*u; c=c*(.86+.28*fi[...,None])*(.90+.20*g[...,None]); return c*(1-.62*p[...,None])
C=col(band,st,fine,big,p*.75); save('trav',C); save('trav_n',norm(H,26))
def slab(name,lines,w,h,size,lead,cap=26,track=0):
    im=Image.new('L',(w,h),0); d=ImageDraw.Draw(im); F=font(size); y=(h-lead*(len(lines)-1))/2
    for l in lines:
        ws=[d.textlength(c,F) for c in l]; T=sum(ws)+track*(len(l)-1); x=(w-T)/2
        for c,q in zip(l,ws): d.text((x,y),c,255,F,anchor='lm'); x+=q+track
        y+=lead
    m=np.asarray(im)>127; D=cv2.distanceTransform(m.astype('uint8'),cv2.DIST_L2,5); cut=np.minimum(D,cap)/cap
    wob=tnoise(2048,40,40,3,.6,11); wob=np.tile(wob,(2,3))[:h,:w]; cut=cv2.GaussianBlur((cut*(.92+.16*wob)).astype('f4'),(0,0),1.4)
    tl=lambda a:np.tile(np.roll(a,(sum(map(ord,name))*7%N,sum(map(ord,name))*13%N),(0,1)),(h//N+1,w//N+1))[:h,:w]
    # frame moulding
    Y,X=np.mgrid[:h,:w]; e=np.minimum(np.minimum(X,w-1-X),np.minimum(Y,h-1-Y)).astype('f4'); fr=np.clip(e/26,0,1); gr=np.exp(-((e-92)/11)**2)
    hh=tl(H)*.55+fr*.5-.55*gr-1.05*cut; c=col(tl(band),tl(st),tl(fine),tl(big),tl(p)*.45)
    red=np.array([.50,.17,.11]); w1=(np.clip(cut*1.5,0,1)*(.42+.42*tl(big)))[...,None]; c=c*(1-w1)+red*w1; c*=(1-.35*cut)[...,None]*(1-.30*gr)[...,None]
    save(name,c); save(name+'_n',norm(hh.astype('f4'),13)); print(name,w,h)
slab('spqr',['SENATVS','POPVLVSQVE','ROMANVS'],3072,2048,372,540,30,10)
slab('conq',['CONQVER'],3584,1344,640,0,40,26)
