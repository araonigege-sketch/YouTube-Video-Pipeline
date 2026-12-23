"""sheet.py <dir> <out.jpg> [cols] [w]"""
import sys,glob
from PIL import Image,ImageDraw
d,o=sys.argv[1:3]; n=int(sys.argv[3]) if len(sys.argv)>3 else 4; w=int(sys.argv[4]) if len(sys.argv)>4 else 480; h=w*9//16
fs=sorted(glob.glob(d+'/*.jpg')); S=Image.new('RGB',(n*w,-(-len(fs)//n)*h))
for i,f in enumerate(fs):
    x,y=(i%n)*w,(i//n)*h; S.paste(Image.open(f).resize((w,h)),(x,y)); q=ImageDraw.Draw(S); q.rectangle((x,y,x+46,y+13),fill=0); q.text((x+3,y),f[-10:-4],fill='white')
S.save(o,quality=88)
