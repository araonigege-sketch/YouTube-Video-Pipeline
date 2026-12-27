"""Documents shown on screen -> film/art/<key>.jpg with a flat depth picture. Pew pages: logo and headline only (their photographs belong to their photographers)."""
from PIL import Image,ImageOps
from pathlib import Path
R=Path(__file__).resolve().parents[1]
def out(k,im): im.save(R/f'film/art/{k}.jpg',quality=92); Image.new('L',(64,64),128).save(R/f'film/art/{k}_d.jpg'); print(k,im.size)
for n,k in((1,'pewA'),(2,'pewB')):
    s=Image.open(R/f'media/doc/pew{n}_top.jpg').convert('RGB'); c=Image.new('RGB',(1500,1000),(255,255,255)); a=s.crop((10,180,800,320)); b=s.crop((10,735,1330,1185)); c.paste(a,(80,90)); c.paste(b,(80,330)); 
    w=Image.new('RGB',c.size,(250,244,232)); out(k,Image.blend(c,Image.composite(w,c,c.convert('L')),.9))
im=Image.open(R/'media/doc/pewnone.png').convert('RGB'); im=im.resize((im.width*2,im.height*2),Image.LANCZOS); out('pewnone',im)
for n,k in((6,'tylT'),(13,'tylA')): out(k,ImageOps.autocontrast(Image.open(R/f'media/ia/ty{n}.jpg').convert('RGB'),cutoff=.3,preserve_tone=True))
im=Image.open(R/'media/doc/rees_p.png').convert('RGB'); im=im.resize((im.width*3,im.height*3),Image.LANCZOS); w=Image.new('RGB',im.size,(247,238,216)); out('rees',Image.composite(w,im,im.convert('L')))
