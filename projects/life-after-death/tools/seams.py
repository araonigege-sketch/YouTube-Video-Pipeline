"""tools/seams.py : takes the tone steps of the 2016 Sentinel-2 mosaic over northern India out of land_ind / land_old. The brightness steps along the known seam lines are
removed in the gradient domain (Poisson, per colour channel), so detail stays and tone flows across. Originals are kept in media/land_orig/."""
import json,math,shutil,numpy as np; from pathlib import Path; from PIL import Image; from scipy.fft import dctn,idctn
import os; os.chdir(Path(__file__).resolve().parents[1]); O=Path('media/land_orig'); O.mkdir(parents=True,exist_ok=True); mm=lambda la:math.asinh(math.tan(math.radians(la)))
J=json.load(open('film/img/land_ind.json')); IW,IH=3274,3800; lon=lambda x:J['W']+x/IW*(J['E']-J['W']); lat=lambda y:math.degrees(math.atan(math.sinh(mm(J['N'])-y/IH*(mm(J['N'])-mm(J['S'])))))
SEG=[('h',1530,851,2577),('v',2577,1290,1530),('v',851,1530,1846),('h',1846,640,851)] # pixels of land_ind
def one(k,half,soft):
    src=O/f'land_{k}.jpg'
    if not src.exists(): shutil.copy(f'film/img/land_{k}.jpg',src)
    j=json.load(open(f'film/img/land_{k}.json')); a=np.log(np.asarray(Image.open(src).convert('RGB'),'f4')+6); H,W=a.shape[:2]
    px=lambda x:(lon(x)-j['W'])/(j['E']-j['W'])*W; py=lambda y:(mm(j['N'])-mm(lat(y)))/(mm(j['N'])-mm(j['S']))*H
    lx=2-2*np.cos(np.pi*np.arange(W)/W); ly=2-2*np.cos(np.pi*np.arange(H)/H); den=lx[None]+ly[:,None]; den=den+soft; out=[]
    for c in range(3):
        im=a[...,c]; dx=np.zeros((H,W),'f4'); dy=np.zeros((H,W),'f4') # what to take away
        for t,p,q,r in SEG:
            if t=='h': y=round(py(p)); s=slice(max(0,round(px(q))),round(px(r))); r0=slice(y-half,y+half); dy[r0,s]=im[y-half+1:y+half+1,s]-im[r0,s]
            else: x=round(px(p)); s=slice(round(py(q)),round(py(r))); r0=slice(x-half,x+half); dx[s,r0]=im[s,x-half+1:x+half+1]-im[s,r0]
        div=dx.copy(); div[:,1:]-=dx[:,:-1]; div+=dy; div[1:]-=dy[:-1] # solve lap(u)=div for the part to subtract
        F=dctn(-div,type=2,norm='ortho')/den; F[0,0]=0; out.append(im-idctn(F,type=2,norm='ortho'))
    r=np.clip(np.exp(np.dstack(out))-6,0,255).astype('uint8'); Image.fromarray(r).save(f'film/img/land_{k}.jpg',quality=93); print(k,'done')
one('ind',3,2e-6); one('old',2,3e-4)
