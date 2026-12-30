"""Contact sheets of pictures. usage: sheet.py <out> <cols> <cellw> <files...> (labels = file name)"""
import sys
from pathlib import Path
from PIL import Image,ImageDraw
o,c,cw=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]);F=sys.argv[4:];ch=int(cw*.8)
S=Image.new('RGB',(c*cw,-(-len(F)//c)*(ch+14)),'#111');d=ImageDraw.Draw(S)
for i,f in enumerate(F):
    im=Image.open(f);im.draft('RGB',(cw*2,cw*2));im=im.convert('RGB');im.thumbnail((cw-4,ch));S.paste(im,(i%c*cw,i//c*(ch+14)));d.text((i%c*cw+2,i//c*(ch+14)+ch+1),Path(f).stem,fill='yellow')
S.save(o,quality=85);print(len(F))
