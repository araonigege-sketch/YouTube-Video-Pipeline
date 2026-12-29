"""asheet.py <out.jpg> <keys...> : prepared pictures, for framing"""
import sys
from PIL import Image,ImageDraw
K=sys.argv[2:];S=Image.new('RGB',(6*316,-(-len(K)//6)*250));d=ImageDraw.Draw(S)
for i,k in enumerate(K):
    try: im=Image.open(f'film/art/{k}.jpg')
    except Exception: continue
    s=im.size;im.thumbnail((312,246));S.paste(im,(i%6*316,i//6*250));d.text((i%6*316+3,i//6*250+3),f'{k} {s}',fill='yellow',stroke_width=2,stroke_fill='black')
S.save(sys.argv[1])
