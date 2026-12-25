"""Book pages (public domain scans) -> film/art/<key>.jpg at full size, with a flat depth picture."""
from PIL import Image,ImageOps
from pathlib import Path
R=Path(__file__).resolve().parents[1]
D=dict(dmatt='wh2',dluke='wh113',dkyr='wh118',dsam='wh147',dsup='wh176',dafr1='eus69',dafr2='eus70',dlxx='lxx136',dheb='bh14',djos='jos600',dedict='lae387',dpap='lae388',dpri='lae526',dprip='lae522')
for k,f in D.items():
    p=R/f'media/ia/{f}.jpg'
    if not p.exists(): print('missing',k,f); continue
    im=Image.open(p).convert('RGB'); im=ImageOps.autocontrast(im,cutoff=.3,preserve_tone=True); im.save(R/f'film/art/{k}.jpg',quality=90); Image.new('L',(64,64),128).save(R/f'film/art/{k}_d.jpg'); print(k,im.size)
# the Priene stone lies on its side in the plate: turn it upright, stone only; the papyrus without its caption
im=Image.open(R/'media/ia/lae522.jpg').convert('L').crop((60,560,2320,3560)).rotate(-90,expand=True); ImageOps.autocontrast(im,cutoff=.5).convert('RGB').save(R/'film/art/dprip.jpg',quality=90)
im=Image.open(R/'media/ia/lae388.jpg').convert('RGB').crop((30,170,2760,3920)); ImageOps.autocontrast(im,cutoff=.3,preserve_tone=True).save(R/'film/art/dpap.jpg',quality=90)
