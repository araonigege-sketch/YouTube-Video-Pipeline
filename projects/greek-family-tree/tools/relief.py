"""Clean relief maps for the date ruler and the opening scroll: soft hillshade, green valleys, blue sea. relief.py <key>
rul_<k>.jpg + rul_<k>_h.png (ruler) or hook map on papyrus (key 'hook')."""
import sys,io,math,json,time,urllib.request,numpy as np
from pathlib import Path
from PIL import Image,ImageDraw,ImageFilter
from scipy import ndimage as nd
R=Path(__file__).resolve().parents[1];O=R/'film/img';sys.argv,K=[sys.argv[0],'-none-'],sys.argv[1]
sys.path.insert(0,str(R/'tools'))
try: import land
except KeyError: land=sys.modules['land']
B=dict(bith=(26,36,42,45,7,7),ital=(6,36.5,19.5,47,7,7),egyp=(24,22.5,37.5,33,7,7),empi=(-11,24,44,55,5,6),med=(5,30,45,50,6,6),tun=(2,28,18,42,7,7),aeg=(19,34.5,31,42,7,8),iber=(-14,28,12,48,6,6),yem=(35,9,56,24,7,7),hook=(22,3,94,43,6,6),eur=(18,22,62,60,6,6),jud=(30.5,27.5,41.5,35.5,8,8),brit=(-12,48.5,6,60,7,7),usa=(-126,23,-66,51,5,5))
b=B[K][:4];dz,iz=B[K][4:];m=lambda la:math.asinh(math.tan(math.radians(la)))
dem=np.asarray(land.mosaic('https://s3.amazonaws.com/elevation-tiles-prod/terrarium/{z}/{x}/{y}.png',dz,b),np.float32);h=dem[...,0]*256+dem[...,1]+dem[...,2]/256-32768
W=4200;H=round(W*(m(b[3])-m(b[1]))/math.radians(b[2]-b[0]));h=np.asarray(Image.fromarray(h).resize((W,H),Image.BICUBIC))
sat=nd.gaussian_filter(np.asarray(land.mosaic('https://tiles.maps.eox.at/wmts/1.0.0/s2cloudless_3857/default/g/{z}/{y}/{x}.jpg',iz,b).resize((W,H),Image.LANCZOS),np.float32)/255,(2,2,0))
px=(b[2]-b[0])*111000*math.cos(math.radians((b[1]+b[3])/2))/W;ex=min(16,max(3,px/70))
lab,n=nd.label(h<=0);edge=set(np.unique(np.concatenate([lab[0],lab[-1],lab[:,0],lab[:,-1]])))-{0};sz=nd.sum(np.ones_like(h),lab,range(n+1));sea=np.isin(lab,[k for k in range(1,n+1) if (k in edge and sz[k]>6000) or (K in('eur','hook','med','empi','bith','aeg') and sz[k]>60000)])
G='/tmp/claude-0/s/573285870143/scratchpad/mock2/'
def pj(q): return((q[0]-b[0])/(b[2]-b[0])*W,(m(b[3])-m(q[1]))/(m(b[3])-m(b[1]))*H)
lk=Image.new('L',(W,H));dl=ImageDraw.Draw(lk)
for f in json.load(open(G+'lakes.json'))['features']:
    g_=f['geometry'];
    for P in ([g_['coordinates']] if g_['type']=='Polygon' else g_['coordinates']): dl.polygon([pj(q) for q in P[0]],fill=255)
sea=sea|(np.asarray(lk)>128)
rv=Image.new('L',(W,H));dr=ImageDraw.Draw(rv)
for f in json.load(open(G+'rivers.json'))['features']:
    g_=f['geometry']
    if not g_: continue
    sr=f['properties'].get('scalerank',9)
    if sr>(5 if K=='hook' else 8): continue
    for P in ([g_['coordinates']] if g_['type']=='LineString' else g_['coordinates']): dr.line([pj(q) for q in P],fill=255,width=9 if sr<4 else 6 if sr<6 else 4,joint='curve')
def shade(z,k,az,al):gy,gx=np.gradient(z*k);s=np.arctan(np.hypot(gx,gy));a=np.arctan2(gy,-gx);return np.clip(math.sin(al)*np.cos(s)+math.cos(al)*np.sin(s)*np.cos(az-a),0,1)
z=nd.gaussian_filter(np.maximum(h,0),2.0);sh=.62*shade(z,ex/px,math.radians(140),math.radians(32))+.38*shade(nd.gaussian_filter(z,7),ex*2/px,math.radians(140),math.radians(32));sh=np.clip(1+(sh-.53)*1.75,.34,1.62)
g=np.clip((sat[...,1]-sat[...,0]+.012)*(9 if K!='brit' else 5),0,1);g=nd.gaussian_filter(g,4)[...,None];wat=nd.gaussian_filter(np.asarray(rv,np.float32)/255*~sea,1.2)[...,None]
t=np.clip(h/2800,0,1)[...,None];s0=np.clip(1-nd.distance_transform_edt(~sea)/5,0,1)[...,None]*~sea[...,None];dep=np.clip(-h/2500,0,1)[...,None]**.5
if K=='hook':
    rng=np.random.default_rng(4);fib=nd.gaussian_filter(rng.normal(size=(H,W)),(1.2,60))*9+nd.gaussian_filter(rng.normal(size=(H,W)),(60,1.2))*7+nd.gaussian_filter(rng.normal(size=(H,W)),50)*30;pap=np.array([214,176,112.])*(1+fib[...,None]*.045)
    ink=np.clip(sh,.45,1.35)[...,None];c=pap*(ink**.95);c=c*(1-g*.45)+np.array([122,140,92.])*ink*g*.45;blue=np.array([64,116,132.])*(1+fib[...,None]*.05);blue=blue*(1-dep*.30);c=np.where(sea[...,None],blue,c)
    k=np.clip(nd.gaussian_filter(wat,(1,1,0))*1.6,0,1);c=c*(1-k)+np.array([52,104,124.])*k;c=c*(1-s0*.75)+np.array([70,34,18.])*s0*.75
    e=np.minimum.reduce([np.arange(H)[:,None]*np.ones(W),(H-1-np.arange(H))[:,None]*np.ones(W)]);c*=(.80+.20*np.clip(e/60,0,1))[...,None]
    Image.fromarray(np.clip(c,0,255).astype('u1')).save(O/'hookmap.jpg',quality=93)
else:
    land_=np.array([222,190,138.])*(1-t)+np.array([236,220,190.])*t;lum=nd.gaussian_filter(sat.mean(2),6);lum=np.clip(.92+(lum-lum.mean())*.45,.74,1.1)[...,None];land_=(land_*(1-g*.8)+np.array([126,140,82.])*g*.8)*lum*sh[...,None]
    s=np.array([26,104,126.])*(1-dep)+np.array([10,52,86.])*dep;c=np.where(sea[...,None],s,land_);c=c*(1-wat*.9)+np.array([30,108,132.])*wat*.9;c=c*(1-s0*.5)+np.array([92,66,38.])*s0*.5
    Image.fromarray(np.clip(c,0,255).astype('u1')).save(O/f'rul_{K}.jpg',quality=93);z8=np.clip(np.sqrt(nd.gaussian_filter(np.maximum(h,0),5)/max(900,np.percentile(h,99.8))),0,1);Image.fromarray((z8*255).astype('u1')).resize((W//2,H//2),Image.LANCZOS).save(O/f'rul_{K}_h.png')
im=Image.fromarray(np.clip(c,0,255).astype('u1'));im.thumbnail((1000,1000));im.save(R/f'build/sh/rel_{K}.jpg');print(K,b,W,H)
