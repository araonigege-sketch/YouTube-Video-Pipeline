"""Terrain -> illuminated relief map: relief.jpg (colour), height.png (8-bit height for the mesh), geo.json (projection)."""
import sys,json,math,numpy as np
from pathlib import Path
from PIL import Image,ImageFilter
from scipy import ndimage as nd
R=Path(__file__).resolve().parents[1]; B=R/'build'; B.mkdir(exist_ok=True); O=R/'film/img'
NAME=sys.argv[1] if len(sys.argv)>1 else ''; SRC=R/('terrain'+NAME); W0,S0,E0,N0=json.load(open(SRC/'meta.json'))['bbox']
d=np.asarray(Image.open(SRC/'dem.png').convert('RGB'),float); h=d[...,0]*256+d[...,1]+d[...,2]/256-32768
h=nd.zoom(h,2,order=1); H,W=h.shape; q=W/(E0-W0)/91.; sat=np.asarray(Image.open(SRC/'img.png').convert('RGB').resize((W,H),Image.LANCZOS),float)/255
sea=h<=0; lab,n=nd.label(sea); sz=nd.sum(sea,lab,range(n+1)); big=int(np.argmax(sz)); yy,xx=np.mgrid[0:H,0:W]; lon=xx/W*(E0-W0)+W0; cy=nd.mean(yy,lab,range(n+1))/H
edge=set(lab[0])|set(lab[-1])|set(lab[:,-1])|set(lab[:,0])
keep=[k for k in range(1,n+1) if sz[k]>400*q*q and (k==big or k in edge or (NAME=='' and cy[k]<.68))]
lat=np.degrees(np.arctan(np.sinh(np.linspace(math.asinh(math.tan(math.radians(N0))),math.asinh(math.tan(math.radians(S0))),H))))[:,None]
ds=(lon>35.3)&(lon<35.65)&(lat>31.28)&(lat<31.82)&(h<-405); ds=nd.binary_fill_holes(nd.binary_closing(ds,iterations=max(2,int(12*q/4))))
sea=np.isin(lab,keep)|ds   # dry basins below sea level are land; the Dead Sea is water
def shade(z,k,az,al):
    gy,gx=np.gradient(z*k); s=np.arctan(np.hypot(gx,gy)); a=np.arctan2(gy,-gx); return np.clip(math.sin(al)*np.cos(s)+math.cos(al)*np.sin(s)*np.cos(az-a),0,1)
z=nd.gaussian_filter(np.maximum(h,0),1.0*q**.5); sh=shade(z,.0052*q**.8,math.radians(150),math.radians(28)); sh=.35+1.15*sh
lum=nd.gaussian_filter(sat.mean(2),2*q); t=np.clip(h/2600,0,1)[...,None]
land=np.array([196,164,112.])*(1-t)+np.array([226,205,166.])*t; land=land*(.72+.75*lum[...,None]); green=np.clip((sat[...,1]-sat[...,0])*6,0,1)[...,None]; land=land*(1-green*.35)+np.array([112,116,70.])*green*.35
land=land*sh[...,None]
dist=nd.distance_transform_edt(sea)/q; dep=np.clip(-h/3500,0,1)[...,None]
s=np.array([34,74,92.])*(1-dep)+np.array([10,24,46.])*dep; bs=shade(nd.gaussian_filter(np.minimum(h,0),2*q),.003*q,math.radians(150),math.radians(45)); s=s*(.7+.45*bs[...,None])
wl=np.zeros((H,W))
for i,r in enumerate((5,11,19,29,41)): wl=np.maximum(wl,np.clip(1.25-np.abs(dist-r),0,1)*(.62-.11*i))
s=s*(1-wl[...,None])+np.array([222,190,120.])*wl[...,None]
c=np.where(sea[...,None],s,land); co=nd.binary_dilation(sea,iterations=max(1,round(q*.6)))&~sea; c[co]=np.array([58,36,22.])
rng=np.random.default_rng(1); c=c*(1+rng.normal(0,.03,(H,W,1)))
Image.fromarray(np.clip(c,0,255).astype('uint8')).save(O/f'relief{NAME}.jpg',quality=93)
z8=np.clip(np.sqrt(np.maximum(nd.gaussian_filter(np.maximum(h,0),1.6*q),0)/4300),0,1); Image.fromarray((z8*255).astype('uint8')).save(O/f'height{NAME}.png')
m=lambda la:math.asinh(math.tan(math.radians(la)))
json.dump({'W':W0,'E':E0,'S':S0,'N':N0,'mS':m(S0),'mN':m(N0),'aspect':W/H},open(O/f'geo{NAME}.json','w')); print(W,H)
Image.open(O/f'relief{NAME}.jpg').resize((1200,round(1200*H/W))).save(B/f'relief{NAME}.jpg')
