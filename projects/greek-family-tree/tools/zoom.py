"""zoom.py out.jpg cols cell file:x,y,w,h ... crops (fractions) side by side with tenth marks of the crop"""
import sys
from PIL import Image,ImageDraw
o,c,z=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]);A=sys.argv[4:];S=Image.new('RGB',(c*z,-(-len(A)//c)*z));D=ImageDraw.Draw(S)
for i,a in enumerate(A):
    f,b=a.split(':');x,y,w,h=map(float,b.split(','));im=Image.open(f);W,H=im.size;im=im.crop((int(x*W),int(y*H),int((x+w)*W),int((y+h)*H))).convert('RGB');im.thumbnail((z-4,z-4));X,Y=i%c*z,i//c*z;S.paste(im,(X,Y));w_,h_=im.size
    for k in range(1,10):D.line((X+w_*k/10,Y,X+w_*k/10,Y+(14 if k==5 else 7)),fill='red');D.line((X,Y+h_*k/10,X+(14 if k==5 else 7),Y+h_*k/10),fill='red')
S.save(o,quality=88)
