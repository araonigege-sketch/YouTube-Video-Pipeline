"""figsheet.py keys... : portraits as they look in a medallion -> build/f5.jpg"""
import sys
from PIL import Image,ImageDraw
K=sys.argv[1:];S=Image.new('RGB',(1680,-(-len(K)//7)*250),'#0b0808');D=ImageDraw.Draw(S)
for i,k in enumerate(K):
    im=Image.open(f'film/fig/{k}.png').resize((236,236));x,y=i%7*240,i//7*250;M=Image.new('L',(236,236));ImageDraw.Draw(M).ellipse((0,0,235,235),fill=255)
    L=Image.new('RGB',(236,236),'#1a1210');L.paste(im,(0,0),im);S.paste(L,(x,y),M);D.text((x+4,y+236),k,fill='yellow')
S.save('build/f5.jpg')
