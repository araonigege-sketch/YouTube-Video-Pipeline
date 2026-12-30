"""Paper cut-outs (cream edge) for the date ruler, from a picture and its mask: papercut.py key … -> film/img/cut_<key>.png"""
import sys,numpy as np;from PIL import Image;from scipy import ndimage as nd;from pathlib import Path
R=Path(__file__).resolve().parents[1]
for k in sys.argv[1:]:
    im=Image.open(R/f'film/art/{k}.jpg').convert('RGB');mp=R/f'film/art/{k}_m.jpg'
    m=Image.open(mp).convert('L').resize(im.size) if mp.exists() else Image.new('L',im.size,255)
    s=900/max(im.size);sz=(round(im.width*s),round(im.height*s));a=np.pad(np.asarray(im.resize(sz,Image.LANCZOS),float),((30,30),(30,30),(0,0)),'edge');m=np.pad(np.asarray(m.resize(sz),float),30)>128
    e=nd.distance_transform_edt(~m);ix=nd.distance_transform_edt(~m,return_indices=True)[1];a=a[ix[0],ix[1]];A=np.clip(1.5-e,0,1)[...,None];P=np.clip(13-e,0,1)
    c=a*A+np.array([246,236,212.])*(1-A);o=Image.fromarray(np.dstack([c,P*255]).clip(0,255).astype('u1'));o=o.crop(o.getchannel('A').getbbox());o.save(R/f'film/img/cut_{k}.png');print(k,o.size)
