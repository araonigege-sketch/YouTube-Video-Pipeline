"""sh.py out cols cellw dir [glob-from glob-to]: tight sheet of stills, names on the picture"""
import sys
from PIL import Image,ImageDraw
from pathlib import Path
o,C,w,d=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),sys.argv[4];F=sorted(Path(d).glob('*.jpg'));
if len(sys.argv)>5:F=[f for f in F if sys.argv[5]<=f.stem<=sys.argv[6]]
h=round(w*9/16);S=Image.new('RGB',(C*(w+2),-(-len(F)//C)*(h+2)));D=ImageDraw.Draw(S)
for i,f in enumerate(F):
    x,y=i%C*(w+2),i//C*(h+2);S.paste(Image.open(f).resize((w,h)),(x,y));D.text((x+2,y+1),f.stem,fill='yellow',stroke_width=1,stroke_fill='black')
S.save(o,quality=86);print(len(F),S.size)
