"""Real terrain -> film/img/land_<k>.jpg (satellite colour x hillshade, sea floor shaded) + land_<k>_h.png (16-bit height in R*256+G, metres+11000). land.py [keys]"""
import sys,io,math,json,time,urllib.request,numpy as np
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
from PIL import Image,ImageFilter
from scipy import ndimage as nd
R=Path(__file__).resolve().parents[1]; O=R/'film/img'; O.mkdir(exist_ok=True)
B=dict(bar=(29,28,49.5,43.5,7,8),eur=(-13,30,62,63,6,6),nil=(20,2,52,34.5,6,7),rom=(-12,22,47,57.5,6,6),aeg=(19.5,34.8,30.2,41.8,8,9),bit=(25.5,38.3,38.5,43.4,8,8),ita=(7,36.4,19,46.8,7,8),tib=(11.6,41.4,13.3,42.5,10,12),bg=(-85,-55,179.9,76,5,5),emp=(-18,6,84,54,6,6),wld=(-28,-38,156,60,5,5),ara=(22,10,66,43,7,7),ioc=(28,-14,132,32,6,6),wafr=(-19,1,45,38,6,7),ben=(85,20.5,94,27,8,9),lvw=(30.4,28.6,40.0,35.8,9,10),jud=(33.7,30.95,36.7,33.35,10,12),med=(8,27,42,45,6,7),lev=(33.2,30.8,36.8,33.8,9,10),ind=(62,4,94,38,6,8),mes=(40,28.5,51,37.5,7,8),egy=(27,24,36,32.5,7,8),tur=(35.5,35,42,39.5,8,9),sun=(28,49,50,61,6,7),mad=(42,-27,52,-11,7,8),wal=(-6.5,50.6,-0.5,54.2,8,9),esp=(-11,35,5,45,7,7),chn=(96,19,126,43,6,6),aus=(108,-46,157,-8,6,6),vic=(140.6,-39.3,144.4,-36.8,9,10),nga=(0.5,3.5,11,12,7,8),ira=(43,24,64,41,6,7),jap=(127,30,146,46,6,7),zaf=(22,-31,34,-22,7,8),old=(-12,-42,156,58,3,4))
def xy(lo,la,z): n=2**z; return (lo+180)/360*n,(1-math.asinh(math.tan(math.radians(la)))/math.pi)/2*n
def get(u):
    for k in range(5):
        try: return urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'youtube-video-pipeline/1.0'}),timeout=40).read()
        except Exception:
            if k==4: raise
            time.sleep(1+2*k)
def mosaic(t,z,b):
    W,S,E,N=b; x0,y0=xy(W,N,z); x1,y1=xy(E,S,z); a,q,c,d=int(x0),int(y0),int(x1),int(y1); im=Image.new('RGB',((c-a+1)*256,(d-q+1)*256)); js=[(x,y) for y in range(q,d+1) for x in range(a,c+1)]
    with ThreadPoolExecutor(6) as ex:
        for (x,y),by in ex.map(lambda j:(j,get(t.format(z=z,x=j[0],y=j[1]))),js): im.paste(Image.open(io.BytesIO(by)).convert('RGB'),((x-a)*256,(y-q)*256))
    return im.crop((round((x0-a)*256),round((y0-q)*256),round((x1-a)*256),round((y1-q)*256)))
def shade(z,k,az,al): gy,gx=np.gradient(z*k); s=np.arctan(np.hypot(gx,gy)); a=np.arctan2(gy,-gx); return np.clip(math.sin(al)*np.cos(s)+math.cos(al)*np.sin(s)*np.cos(az-a),0,1)
def one(k):
    if (O/f'land_{k}_h.png').exists(): return
    *b,dz,iz=B[k]; dem=np.asarray(mosaic('https://s3.amazonaws.com/elevation-tiles-prod/terrarium/{z}/{x}/{y}.png',dz,b),float); h=dem[...,0]*256+dem[...,1]+dem[...,2]/256-32768
    im=mosaic('https://tiles.maps.eox.at/wmts/1.0.0/s2cloudless_3857/default/g/{z}/{y}/{x}.jpg',iz,b); f=min(1,(7600 if k in('eur','rom','lvw','ben','emp','ioc','wafr','wld','ara','bg') else 5600 if k=='jud' else 3800)/max(im.size)); im=im.resize((round(im.width*f),round(im.height*f)),Image.LANCZOS); W,H=im.size
    hh=np.asarray(Image.fromarray(h.astype('f4')).resize((W,H),Image.BICUBIC)); px=(b[2]-b[0])*111000*math.cos(math.radians((b[1]+b[3])/2))/W; ex=min(9,max(1.2,px/130))
    sat=np.asarray(im,'f4')/255; sh=shade(nd.gaussian_filter(hh,1),ex/px,math.radians(140),math.radians(38)); sh2=shade(nd.gaussian_filter(hh,6),ex*1.6/px,math.radians(140),math.radians(38)); l=(.30+1.05*sh+.35*(sh2-.6))[...,None]
    g=sat.mean(2,keepdims=True); c=np.clip(g+(sat-g)*1.18,0,1)**.88*np.array([1.05,.985,.90])*l*1.0; c=np.where(c>.62,.62+.36*(1-np.exp(-(c-.62)/.36)),c); dep=np.clip(-hh/4500,0,1)[...,None]**.5; bs=shade(nd.gaussian_filter(np.minimum(hh,0),3),ex*.8/px,math.radians(140),math.radians(45))[...,None]
    s=(np.array([.13,.30,.36])*(1-dep)+np.array([.02,.06,.13])*dep)*(.55+.75*bs); m=nd.gaussian_filter((hh<=0).astype('f4'),1)[...,None]
    if k!='aus': wat=(sat[...,2]>sat[...,0]*1.05)&(sat.mean(2)<.25); m=np.maximum(m*(nd.gaussian_filter(wat.astype('f4'),3)[...,None]>.2),0)
    if k=='aus': # keep land-coloured sea floor to 150 m so the drowned plain can be shown dry
        shelf=np.clip((hh+150)/20,0,1)[...,None]*(hh<=0)[...,None]; dry=np.array([.52,.40,.25])*(.35+1.0*sh[...,None]); s=s*(1-shelf)+dry*shelf
    c=c*(1-m)+s*m; Image.fromarray((np.clip(c,0,1)*255).astype('uint8')).save(O/f'land_{k}.jpg',quality=92)
    w=1152 if k in('eur','rom','aus','lvw','emp','wld','ara','ioc','wafr','ben') else 768; hs=np.asarray(Image.fromarray(nd.gaussian_filter(hh,max(1,W/w/2)).astype('f4')).resize((w,round(w*H/W)),Image.BILINEAR)); v=np.clip(hs+11000,0,65535).astype('u2'); Image.fromarray(np.dstack([v>>8,v&255,v*0]).astype('uint8')).save(O/f'land_{k}_h.png')
    mm=lambda la:math.asinh(math.tan(math.radians(la))); json.dump(dict(W=b[0],S=b[1],E=b[2],N=b[3]),open(O/f'land_{k}.json','w')); print(k,W,H,flush=True)
if sys.argv[1:]!=["-none-"]:
    for k in sys.argv[1:] or B: one(k)
