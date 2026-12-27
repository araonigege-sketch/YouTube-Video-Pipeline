"""Clean relief of Iraq for the ruler: soft hillshade, green river plain, Tigris and Euphrates (Natural Earth, public domain). No contour lines, no modern reservoirs."""
import json,math,numpy as np,sys
from PIL import Image,ImageDraw,ImageFilter
from scipy import ndimage as nd
W0,S0,E0,N0=json.load(open('terrain_iraq8/meta.json'))['bbox'];d=np.asarray(Image.open('terrain_iraq8/dem.png').convert('RGB'),np.float32);h=d[...,0]*256+d[...,1]+d[...,2]/256-32768
h=nd.zoom(h,2,order=1);H,W=h.shape;m=lambda la:math.asinh(math.tan(math.radians(la)))
px=lambda lo,la:((lo-W0)/(E0-W0)*W,(m(N0)-m(la))/(m(N0)-m(S0))*H)
sat=nd.gaussian_filter(np.asarray(Image.open('terrain_iraq8/img.png').convert('RGB').resize((W,H),Image.LANCZOS),np.float32)/255,(3,3,0))
lab,n=nd.label(h<=0);sz=nd.sum(np.ones_like(h),lab,range(n+1));keep=[k for k in range(1,n+1) if sz[k]>30000];sea=np.isin(lab,keep)
def shade(z,k,az,al):
    gy,gx=np.gradient(z*k);s=np.arctan(np.hypot(gx,gy));a=np.arctan2(gy,-gx);return np.clip(math.sin(al)*np.cos(s)+math.cos(al)*np.sin(s)*np.cos(az-a),0,1)
z=nd.gaussian_filter(np.maximum(h,0),2.2);sh=.62*shade(z,.0062,math.radians(140),math.radians(32))+.38*shade(nd.gaussian_filter(z,7),.012,math.radians(140),math.radians(32));flat=.53;sh=np.clip(1+(sh-flat)*1.75,.34,1.62)
t=np.clip(h/2800,0,1)[...,None];land=np.array([222,190,138.])*(1-t)+np.array([236,220,190.])*t
wat=nd.gaussian_filter((sat.mean(2)<.20).astype(np.float32),4);g=np.clip((sat[...,1]-sat[...,0]+.012)*11,0,1)*(1-np.clip(wat*1.6,0,1));g=nd.gaussian_filter(g,5)[...,None];lum=nd.gaussian_filter(sat.mean(2),6);lum=np.clip(.86+(lum-lum.mean())*.55,.7,1.1)[...,None]
land=(land*(1-g*.75)+np.array([126,140,82.])*g*.75)*lum*sh[...,None]
S=2;im=Image.new('L',(W,H),0);dr=ImageDraw.Draw(im);wide=Image.new('L',(W,H),0);dw=ImageDraw.Draw(wide)
for f in json.load(open('rivers.json'))['features']:
    p=f['properties'];nm=(p.get('name') or'')+(p.get('name_en') or'');big=any(k in nm for k in('Tigris','Euphrates','Shatt','Dicle','Firat','Al Furat','Dijlah'));G=f['geometry']
    if not G or (p.get('scalerank') or 9)>8:continue
    for L in([G['coordinates']] if G['type']=='LineString' else G['coordinates']):
        if not any(W0<x<E0 and S0<y<N0 for x,y in L):continue
        if big:q=[px(*c) for c in L];dr.line(q,255,13,'curve');dw.line(q,255,60,'curve')
        elif any(43<x<50 and 30<y<38 for x,y in L):dr.line([px(*c) for c in L],200,6,'curve')
bank=nd.gaussian_filter(np.asarray(wide,np.float32)/255,24)[...,None];land=land*(1-bank*.42)+np.array([112,134,76.])*sh[...,None]*bank*.42
s=np.array([26,104,126.]);dep=np.clip(-h/90,0,1)[...,None];cas=sea&(np.arange(W)[None]>px(47,30)[0])&(np.arange(H)[:,None]<px(40,36)[1]);dep[cas]=.62;s=s*(1-dep)+np.array([10,52,86.])*dep
c=np.where(sea[...,None],s,land);r=nd.gaussian_filter(np.asarray(im,np.float32)/255,1.4)[...,None];c=c*(1-r)+np.array([30,108,132.])*r
for f in json.load(open('lakes.json'))['features']:
    if f['properties'].get('name') and any(k in f['properties']['name'] for k in('Urmia','Van','Orumiyeh')) and f['geometry']:
        k=Image.new('L',(W,H),0);kd=ImageDraw.Draw(k);G=f['geometry']
        for Pn in([G['coordinates']] if G['type']=='Polygon' else G['coordinates']):kd.polygon([px(*q) for q in Pn[0]],255)
        a=nd.gaussian_filter(np.asarray(k,np.float32)/255,1)[...,None];c=c*(1-a)+np.array([26,104,126.])*a
shore=np.clip(1-nd.distance_transform_edt(~sea)/4,0,1)[...,None]*~sea[...,None];c=c*(1-shore*.5)+np.array([92,66,38.])*shore*.5
Image.fromarray(np.clip(c,0,255).astype('uint8')).save('rul_iraq.jpg',quality=94)
z8=np.clip(np.sqrt(nd.gaussian_filter(np.maximum(h,0),4)/4300),0,1);Image.fromarray((z8*255).astype('uint8')).resize((W//2,H//2),Image.LANCZOS).save('rul_iraq_h.png')
Image.open('rul_iraq.jpg').resize((1400,round(1400*H/W))).save('iraq_s.jpg');print(W,H)
