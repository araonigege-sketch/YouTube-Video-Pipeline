"""grid.py out.jpg cols cell file... : contact sheet with tenth marks along the edges, for choosing framings"""
import sys
from PIL import Image,ImageDraw,ImageFont
o,c,z=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]);F=sys.argv[4:];S=Image.new('RGB',(c*z,-(-len(F)//c)*(z+14)));D=ImageDraw.Draw(S)
for i,f in enumerate(F):
    im=Image.open(f);im.draft('RGB',(z*2,z*2));im=im.convert('RGB');im.thumbnail((z-4,z-4));X,Y=i%c*z,i//c*(z+14);S.paste(im,(X,Y));w,h=im.size
    for k in range(1,10):
        L=12 if k==5 else 6;D.line((X+w*k/10,Y,X+w*k/10,Y+L),fill='red');D.line((X,Y+h*k/10,X+L,Y+h*k/10),fill='red')
        if k%2==0 or k==5:
            D.line((X+w*k/10,Y+h-5,X+w*k/10,Y+h),fill='red');D.line((X+w-5,Y+h*k/10,X+w,Y+h*k/10),fill='red')
    D.text((X+2,Y+z-1),f.split('/')[-1][:-4],fill='yellow')
S.save(o,quality=88);print(S.size)
