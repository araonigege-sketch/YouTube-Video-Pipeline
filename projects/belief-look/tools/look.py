"""Contact sheet of stills: look.py <dir> <out.jpg> [cols] [cell width] [first] [count]"""
import sys
from pathlib import Path
from PIL import Image,ImageDraw
d,o=sys.argv[1:3]; c=int(sys.argv[3]) if len(sys.argv)>3 else 4; w=int(sys.argv[4]) if len(sys.argv)>4 else 480; a=int(sys.argv[5]) if len(sys.argv)>5 else 0; n=int(sys.argv[6]) if len(sys.argv)>6 else 999
F=sorted(Path(d).glob('*.jpg'))[a:a+n]; h=w*9//16; S=Image.new('RGB',(c*w,((len(F)+c-1)//c)*(h+14))); q=ImageDraw.Draw(S)
for i,f in enumerate(F): S.paste(Image.open(f).convert('RGB').resize((w-4,h-2),Image.LANCZOS),(i%c*w,i//c*(h+14))); q.text((i%c*w+3,i//c*(h+14)+h),f.stem,fill='yellow')
S.save(o,quality=88); print(len(F),S.size)
