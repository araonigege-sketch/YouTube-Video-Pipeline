"""Cuneiform signs split into single wedges -> film/signs/<hex>.png (R = wedge number, G = pressing depth) + film/signs.json {sign:{adv,upm,n,box,order:[[x,y],...]}}. Font: Noto Sans Cuneiform (OFL)."""
import json,numpy as np; from pathlib import Path; from PIL import Image,ImageDraw,ImageFont; from scipy import ndimage as nd; from skimage.segmentation import watershed; from skimage.feature import peak_local_max; from fontTools.ttLib import TTFont
R=Path(__file__).resolve().parents[1]; O=R/'film/signs'; O.mkdir(exist_ok=True); f=TTFont(R/'film/fonts/noto-sans-cuneiform-cuneiform-400-normal.woff2'); f.flavor=None; tt=R/'build/cun.ttf'; f.save(tt); PX=420; F=ImageFont.truetype(str(tt),PX); o={}; sheet=[]
for ch in '𒂗𒃶𒌌𒀭𒈾𒆤𒆠𒈹𒋀𒂍':
    b=F.getbbox(ch,anchor='ls'); w,h=b[2]-b[0]+20,b[3]-b[1]+20; im=Image.new('L',(w,h)); ImageDraw.Draw(im).text((10-b[0],10-b[1]),ch,font=F,fill=255,anchor='ls'); m=np.asarray(im)>127
    d=nd.distance_transform_edt(m); pk=peak_local_max(nd.gaussian_filter(d,2),min_distance=16,threshold_abs=max(6.5,.50*d.max()),labels=m); mk=np.zeros(m.shape,int)
    for i,(y,x) in enumerate(pk): mk[y,x]=i+1
    L=watershed(-d,mk,mask=m,compactness=0); left=m&(L==0)
    if left.any(): near=nd.distance_transform_edt(L==0,return_indices=True)[1]; L=np.where(left,L[near[0],near[1]],L)
    ord_=sorted(range(1,len(pk)+1),key=lambda i:pk[i-1][1]+pk[i-1][0]*.35); Z=np.zeros(m.shape,'u1'); G=np.zeros(m.shape,'f4'); yy,xx=np.mgrid[0:h,0:w]; pts=[]
    for n,i in enumerate(ord_): s=L==i; Z[s]=n+1; y,x=pk[i-1]; r=np.hypot(yy-y,xx-x); G[s]=np.clip(1-r[s]/170.,.28,1); pts.append([int(x)-10+b[0],int(y)-10+b[1]])
    ed=np.clip(d/9.,0,1)**.7; g=(G*ed*255).astype('u1'); Image.fromarray(np.dstack([Z,g,(m*255).astype('u1')])).save(O/f'{ord(ch):x}.png'); o[ch]=dict(adv=F.getlength(ch),px=PX,n=len(ord_),off=[b[0]-10,b[1]-10],pts=pts); print(ch,len(ord_),end=' '); sheet.append(Image.fromarray((np.dstack([(Z*37)%255,g,(m*90).astype('u1')])).astype('u1')))
json.dump(o,open(R/'film/signs.json','w')); W=sum(s.width+20 for s in sheet[:5]); S=Image.new('RGB',(2600,1100)); x=y=0
for s in sheet:
    if x+s.width>2600: x=0;y+=520
    S.paste(s,(x,y)); x+=s.width+20
S.resize((1300,550)).save(R/'build/cs/signs.png')
