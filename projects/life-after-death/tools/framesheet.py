"""First, middle and last extracted frame of each clip (args: shard of) -> build/cs/fr<shard>.jpg"""
import sys
from pathlib import Path
from PIL import Image,ImageDraw
i,n=int(sys.argv[1]),int(sys.argv[2]);D=sorted(p for p in Path('film/clip').iterdir() if not p.is_symlink());D=D[len(D)*i//n:len(D)*(i+1)//n]
C=4;cw=480;ch=106;S=Image.new('RGB',(C*cw,-(-len(D)//C)*ch),'#111');d=ImageDraw.Draw(S)
for j,p in enumerate(D):
    F=sorted(p.iterdir());x,y=j%C*cw,j//C*ch
    for q,f in enumerate((F[3],F[len(F)//2],F[-3])):
        im=Image.open(f);im.draft('RGB',(320,180));im=im.convert('RGB');W0=im.size;im=im.resize((158,89));S.paste(im,(x+q*159,y))
    d.text((x+2,y+91),f'{p.name} {len(F)} {Image.open(F[0]).size}',fill='yellow')
S.save(f'build/cs/fr{i}.jpg',quality=85)
