"""The opening's reliefs: even out the lighting and tone them to one stone, so all of them belong to the same wall; the coin gets its round mask."""
from PIL import Image,ImageFilter
import numpy as np,json,sys,os
from scipy import ndimage as nd
for k in sys.argv[1:]:
    p=f'film/art/{k}.jpg'; im=Image.open(p).convert('RGB'); a=np.asarray(im,'f4')/255
    if k=='hkC':
        s=a.max(2)-a.min(2); m=nd.binary_opening(nd.binary_fill_holes(s>.12),iterations=5); l,n=nd.label(m); z=nd.sum(m,l,range(1,n+1)); m=l==1+int(np.argmax(z)); M=Image.fromarray((m*255).astype('uint8')).resize((1400,1400)).filter(ImageFilter.MinFilter(5)).filter(ImageFilter.GaussianBlur(1.5)); q=np.asarray(M)>100; ys,xs=np.where(q); M.save('film/art/hkC_m.jpg',quality=92); json.dump([xs.min()/1400,ys.min()/1400,xs.max()/1400,ys.max()/1400,1.],open('film/art/hkC_m.json','w'),default=float)
    l=a@np.array([.3,.59,.11],'f4')
    if k=='hkS': l=nd.gaussian_filter(l,1.6)
    b=nd.gaussian_filter(l,max(l.shape)/7); q=np.clip(np.clip(l/(b+.03)*.60,0,1.25)*.85+l*.12,0,1); c=q[...,None]*np.array([1.03,.947,.813],'f4'); Image.fromarray((np.clip(c,0,1)*255).astype('uint8')).save(p,quality=93); print(k,q.mean())

for k in sys.argv[1:]: # high-pass the depth: figures keep their relief, the slow tilt of the photograph goes
    if k=='hkC': continue
    p=f'film/art/{k}_d.jpg'; d=np.asarray(Image.open(p).convert('L'),'f4')/255; b=nd.gaussian_filter(d,max(d.shape)/6); h=d-b; lo,hi=np.percentile(h,[3,98]); h=np.clip((h-lo)/(hi-lo),0,1); Image.fromarray((nd.gaussian_filter(h,.8)*255).astype('uint8')).save(p,quality=94)
