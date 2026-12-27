"""Evens out the square snow strips of the satellite photo in eastern Tibet on film/img/land_<bg|wld>.jpg (from build/land_<k>_raw.jpg). desnow.py [k]."""
import sys,json,math,numpy as np
from PIL import Image
from scipy import ndimage as nd
K=sys.argv[1] if len(sys.argv)>1 else 'bg'; im=Image.open(f'build/land_{K}_raw.jpg'); A=np.asarray(im,'f4')/255; b=json.load(open(f'film/img/land_{K}.json')); H,W=A.shape[:2]; f=W/(b['E']-b['W'])/22.75; m=lambda la:math.asinh(math.tan(math.radians(la)))
X=lambda lo:int((lo-b['W'])/(b['E']-b['W'])*W); Y=lambda la:int((m(b['N'])-m(la))/(m(b['N'])-m(b['S']))*H)
x0,x1,y0,y1=X(84),X(112),Y(44),Y(16); C=A[y0:y1,x0:x1]
hq=Image.open(f'film/img/land_{K}_h.png'); h=np.asarray(hq,'f4'); h=h[...,0]*256+h[...,1]-11000; h=np.asarray(Image.fromarray(h).resize((W,H),Image.BICUBIC))[y0:y1,x0:x1]
gy,gx=np.gradient(nd.gaussian_filter(h,1.2)); sh=np.clip(1+(gx*.7-gy*.7)*.0011*f,.62,1.35)
l=C.mean(2); sat=C.max(2)-C.min(2); snow=(l>.36)&(sat<.16); w=nd.gaussian_filter((~snow&(h>0)).astype('f4'),45*f)+1e-3; B=np.stack([nd.gaussian_filter(C[...,i]*(~snow&(h>0)),45*f)/w for i in range(3)],2)
r=np.clip((l+.06)/(nd.gaussian_filter(l,5*f)+.06),.55,1.5); N=np.clip(B*(sh*r)[...,None]*.95,0,1); lo=np.linspace(84,112,C.shape[1])[None]; yy=np.linspace(m(44),m(16),C.shape[0]); la=np.degrees(np.arctan(np.sinh(yy)))[:,None]
s=lambda a,b_,v:np.clip((v-a)/(b_-a),0,1)**2*(3-2*np.clip((v-a)/(b_-a),0,1)); k=s(91.5,94.5,lo)*(1-s(107,111.5,lo))*s(20,23,la)*(1-s(37,41,la)); k=k*(h>0); k=nd.gaussian_filter(k,1)[...,None]
out=A.copy(); out[y0:y1,x0:x1]=C*(1-k)+N*k; Image.fromarray((out*255).astype('uint8')).save(f'film/img/land_{K}.jpg',quality=93); Image.fromarray((np.hstack([C,out[y0:y1,x0:x1]])*255).astype('uint8')).save('build/cs/bg.jpg')
