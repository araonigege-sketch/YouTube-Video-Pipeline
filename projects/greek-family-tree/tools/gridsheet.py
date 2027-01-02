"""gridsheet.py <out> <cols> <rows> name... : pictures with a .1 grid, for choosing crops and camera points. name = id in media/met, key in media/mp or media/drive, or a path"""
import sys
from PIL import Image,ImageDraw,ImageFont
from pathlib import Path
o,C,Rn=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]);W,H=480,480;F=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',13)
def src(k):
    for d in('media/met','media/mp','media/drive','film/art'):
        p=Path(d)/f'{k}.jpg'
        if p.exists():return p
    return Path(k)
K=sys.argv[4:]
for n in range(0,len(K),C*Rn):
    S=Image.new('RGB',(C*W,Rn*H));d=ImageDraw.Draw(S)
    for i,k in enumerate(K[n:n+C*Rn]):
        x,y=i%C*W,i//C*H
        try:im=Image.open(src(k));z=im.size;im.draft('RGB',(960,960));im=im.convert('RGB');im.thumbnail((W-4,H-18),Image.LANCZOS)
        except Exception as e:print(k,e);continue
        S.paste(im,(x,y+16));d.text((x,y),f'{k} {z[0]}x{z[1]}',font=F,fill='yellow')
        for q in range(1,10):
            X,Y=x+im.width*q/10,y+16+im.height*q/10;c=(0,255,255) if q==5 else (120,170,190)
            d.line([X,y+16,X,y+16+im.height],fill=c,width=1);d.line([x,Y,x+im.width,Y],fill=c,width=1);d.text((X+1,y+16),f'.{q}',font=F,fill='red');d.text((x,Y-7),f'.{q}',font=F,fill='red')
    S.save(f'{o}{n//(C*Rn)}.jpg',quality=86)
