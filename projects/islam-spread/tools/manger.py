"""A plain wooden feeding trough filled with straw, drawn stroke by stroke (no generator): film/art/manger*.jpg"""
import math,random,json
import numpy as np
from PIL import Image,ImageDraw,ImageFilter
from pathlib import Path
A=Path(__file__).resolve().parents[1]/'film/art'; random.seed(4); rng=np.random.default_rng(4); W,H=1500,900
im=Image.new('RGB',(W,H),(60,45,30)); mk=Image.new('L',(W,H),0); dp=Image.new('L',(W,H),40)
def plank(p,base,dep,ang=0):
    x0=min(q[0] for q in p);x1=max(q[0] for q in p);y0=min(q[1] for q in p);y1=max(q[1] for q in p); w,h=int(x1-x0)+2,int(y1-y0)+2
    X,Y=np.meshgrid(np.arange(w),np.arange(h)); a=(X if w>=h else Y).astype(float); b=(Y if w>=h else X).astype(float); s=rng.random()*99
    g=np.sin(b*.35+3*np.sin(a*.006+s)+1.3*np.sin(a*.017+s*2))*.5+np.sin(b*1.1+2*np.sin(a*.011+s))*.3; n=np.asarray(Image.fromarray((rng.random((max(2,h//2 if w>=h else h//70+2),max(2,w//70+2 if w>=h else w//2)))*255).astype('u1')).resize((w,h),Image.BICUBIC),float)/255-.5
    v=.78+.13*g+.45*n; e=np.minimum(np.minimum(b,(h if w>=h else w)-b)/9,1); v*=.45+.55*np.clip(e,0,1)
    t=Image.fromarray(np.clip(v[...,None]*np.array(base),0,255).astype('u1')); m=Image.new('L',(w,h),0); ImageDraw.Draw(m).polygon([(q[0]-x0,q[1]-y0) for q in p],fill=255)
    im.paste(t,(int(x0),int(y0)),m); mk.paste(255,(int(x0),int(y0)),m); r=np.clip(e,0,1)*18+dep; dp.paste(Image.fromarray(r.astype('u1')),(int(x0),int(y0)),m)
B=(150,104,62)
def straw(n,cx,cy,sx,sy,d0,d1,l0=90,l1=260):
    d=ImageDraw.Draw(im);q=ImageDraw.Draw(dp);k=ImageDraw.Draw(mk)
    for i in range(n):
        f=i/n; x=cx+rng.normal()*sx; y=cy+rng.normal()*sy*(1-.2*f); a=rng.normal()*.55+(math.pi if rng.random()<.5 else 0)+(x-cx)/sx*.16; l=rng.uniform(l0,l1); c=rng.uniform(-.0022,.0022); sh=(.42+.62*f)*rng.uniform(.72,1.12); col=tuple(int(min(255,v*sh)) for v in random.choice([(226,184,98),(240,206,128),(204,156,74),(232,196,112),(188,140,66)]))
        pts=[(x+math.cos(a+c*s)*s,y+math.sin(a+c*s)*s+.0007*s*s) for s in np.linspace(0,l,9)]; w=rng.integers(3,7); d.line(pts,fill=col,width=int(w)); q.line(pts,fill=int(d0+(d1-d0)*f),width=int(w)); k.line(pts,fill=255,width=int(w)); d.line([(a_,b_-1) for a_,b_ in pts],fill=tuple(min(255,int(v*1.22)) for v in col),width=1)
# legs crossed behind, back board, straw, front boards
for s in(1,-1):
    cx=W/2+s*455; plank([(cx-s*40-28,880),(cx-s*40+28,880),(cx+s*120+28,250),(cx+s*120-28,250)],(112,76,44),40); plank([(cx+s*110-28,880),(cx+s*110+28,880),(cx-s*70+28,300),(cx-s*70-28,300)],(132,92,54),70)
plank([(190,300),(1310,300),(1270,420),(230,420)],(110,74,42),50)
straw(1500,W/2,350,265,46,60,150)
plank([(150,400),(1350,400),(1330,500),(170,500)],B,150); plank([(172,506),(1328,506),(1296,606),(204,606)],(140,96,56),140); plank([(208,612),(1292,612),(1256,700),(244,700)],(128,86,50),130)
straw(420,W/2,372,300,22,120,190,60,170)
for x in(230,1270): 
    d=ImageDraw.Draw(im)
    for y in(450,556,656): d.ellipse((x-9,y-9,x+9,y+9),fill=(52,40,32)); d.ellipse((x-6,y-7,x+2,y),fill=(120,104,92))
m=np.asarray(mk)>0; ys,xs=np.where(m); im.filter(ImageFilter.UnsharpMask(1.2,60)).save(A/'manger.jpg',quality=93); dp.filter(ImageFilter.GaussianBlur(4)).save(A/'manger_d.jpg'); mk.filter(ImageFilter.GaussianBlur(.8)).save(A/'manger_m.jpg',quality=94); json.dump([xs.min()/W,ys.min()/H,xs.max()/W,ys.max()/H,W/H],open(A/'manger_m.json','w'),default=float)
