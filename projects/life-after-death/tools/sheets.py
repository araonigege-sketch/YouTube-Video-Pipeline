"""Contact sheets of every clip and museum picture this episode holds."""
from PIL import Image,ImageDraw
from pathlib import Path
R=Path(__file__).resolve().parents[1]
key=lambda f:[l.split()[0] for l in open(R/f'tools/{f}.tsv') if l.strip()]
def sheet(ks,out,cols,cw,ch,get):
    rows=-(-len(ks)//cols);S=Image.new('RGB',(cols*cw,rows*(ch+12)),(17,17,17));d=ImageDraw.Draw(S)
    for i,k in enumerate(ks):
        im=get(k)
        if im: im.thumbnail((cw-2,ch));S.paste(im,(i%cols*cw,i//cols*(ch+12)))
        else: print('missing',k)
        d.text((i%cols*cw,i//cols*(ch+12)+ch-1),k,fill=(255,255,0))
    S.save(R/'build/sh'/out,quality=88)
def gc(k):
    f=sorted((R/'film/clip'/k).glob('*.jpg'));return Image.open(f[len(f)//2]).convert('RGB') if f else None
def ga(k):
    for d in ('media/art2','media','film/art'):
        for p in (R/d).glob(k+'.*'): return Image.open(p).convert('RGB')
c=key('clips');sheet(c[:70],'cl1.jpg',10,190,107,gc);sheet(c[70:],'cl2.jpg',10,190,107,gc);sheet(key('art'),'mart.jpg',15,128,128,ga)
