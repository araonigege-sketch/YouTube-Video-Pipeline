"""artsheet.py out cols cellw p|x [from to]: prepared pictures with their keys and a light grid of tenths"""
import sys
from PIL import Image,ImageDraw
from pathlib import Path
o,C,cw,m=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),sys.argv[4]
K=[l.split()[0] for l in open('tools/use.tsv') if l.strip() and l.split()[2]==m] if m in('p','x') else m.split(',')
if len(sys.argv)>6:K=K[int(sys.argv[5]):int(sys.argv[6])]
K=[k for k in K if Path(f'film/art/{k}.jpg').exists()]
ch=int(cw*.72);S=Image.new('RGB',(C*cw,-(-len(K)//C)*(ch+13)));d=ImageDraw.Draw(S,'RGBA')
for i,k in enumerate(K):
    im=Image.open(f'film/art/{k}.jpg');im.draft('RGB',(cw*2,ch*2));W,H=im.size;im.thumbnail((cw-3,ch));x,y=i%C*cw,i//C*(ch+13)+13;S.paste(im,(x,y));d.text((x+1,y-12),f'{k} {W}x{H}',fill='yellow')
    for j in range(1,10):
        a=150 if j==5 else 60
        d.line([(x+im.width*j/10,y),(x+im.width*j/10,y+im.height)],fill=(0,255,255,a));d.line([(x,y+im.height*j/10),(x+im.width,y+im.height*j/10)],fill=(0,255,255,a))
S.save(o,quality=85);print(len(K),S.size)
