"""1888 plates -> ink masks (film/img/ink_*.png, L) for parchment pages. grid=1 also writes a coordinate sheet."""
import sys
from pathlib import Path
import numpy as np
from PIL import Image,ImageDraw,ImageFilter
R=Path(__file__).resolve().parents[1]; B=R/'build'; B.mkdir(exist_ok=True); O=R/'film/img'
CROP={'ded':('119',194,335,1547,2018),'roma':('120',370,388,1635,1929),'const':('122',347,382,1594,1941),'sol':('125',282,412,1470,1929),
'luna':('126',441,412,1500,1894),'feb':('131',329,400,1470,1911),'oct':('141',376,435,1388,1929),'nov':('142',400,412,1553,1929),
'dec':('144',465,400,1559,1894),'emp':('146',406,394,1576,1911),'nat':('nativity',60,60,2200,3340)}
W,H=1200,1540
def ink(k):
    n,x0,y0,x1,y1=CROP[k]; f=R/f'media/plates/{n}.png'
    if not f.exists(): f=f.with_suffix('.jpg')
    im=Image.open(f).convert('L').crop((x0,y0,x1,y1)); s=min(W/im.width,H/im.height)*0.95
    im=im.resize((round(im.width*s),round(im.height*s)),Image.LANCZOS)
    a=np.asarray(im,float); bg=np.asarray(im.filter(ImageFilter.MaxFilter(9)).filter(ImageFilter.GaussianBlur(22)),float)
    d=np.clip((bg-a)/np.maximum(bg,1),0,1); lo,hi=(.2,.72) if k!='nat' else (.12,.75)
    d=np.clip((d-lo)/(hi-lo),0,1)
    m=np.zeros((H,W)); oy,ox=(H-d.shape[0])//2,(W-d.shape[1])//2; m[oy:oy+d.shape[0],ox:ox+d.shape[1]]=d
    return m
if __name__=='__main__':
    ks=list(CROP); S=Image.new('L',(4*620,3*800),255)
    for i,k in enumerate(ks):
        m=ink(k); im=Image.fromarray((m*255).astype('uint8')); im.save(O/f'ink_{k}.png')
        v=Image.fromarray((255-m*255).astype('uint8')).resize((600,770)); d=ImageDraw.Draw(v)
        for q in range(1,10): d.line((q*60,0,q*60,770),fill=190); d.line((0,q*77,600,q*77),fill=190)
        S.paste(v,((i%4)*620,(i//4)*800)); ImageDraw.Draw(S).text(((i%4)*620+5,(i//4)*800+775),k,fill=0)
    S.save(B/'ink.png')
