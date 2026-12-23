"""Pop-up cut-outs, medallions, chariots, hi-res Nativity. Run after paint.py."""
import numpy as np
from pathlib import Path
from PIL import Image,ImageDraw,ImageFilter,ImageChops,ImageOps
R=Path(__file__).resolve().parents[1]; B=R/'build'; B.mkdir(exist_ok=True); O=R/'film/img'; M=R/'media/plates'
def cut(im,m,name,b=10,h=None):
    m=m.filter(ImageFilter.GaussianBlur(1)); wide=m.filter(ImageFilter.MaxFilter(2*b+1)).filter(ImageFilter.GaussianBlur(1.5))
    o=Image.new('RGB',im.size,(241,231,207)); o.paste(im,(0,0),m); o.putalpha(wide); o=o.crop(wide.getbbox())
    if h: o=o.resize((round(o.width*h/o.height),h),Image.LANCZOS)
    o.save(O/f'cut_{name}.png'); print(name,o.size)
def poly(size,pts,s=(1,1)): m=Image.new('L',size); ImageDraw.Draw(m).polygon([(x*s[0],y*s[1]) for x,y in pts],fill=255); return m
# tabula with the two winged figures (dedication page)
p=Image.open(O/'page_ded.jpg'); W,H=p.size
cut(p,poly((W,H),[(.02,.40),(.05,.355),(.14,.35),(.20,.40),(.31,.34),(.33,.37),(.29,.415),(.70,.415),(.60,.355),(.62,.335),(.75,.36),(.80,.345),(.88,.37),(.96,.44),(.955,.60),(.90,.615),(.10,.615),(.02,.60)],(W,H)),'ded')
# hi-res coloured Nativity
e=ImageOps.autocontrast(Image.open(M/'nativity.jpg').convert('L').crop((60,60,2200,3340)),cutoff=1); c=Image.open(O/'page_nat.jpg'); s=min(1200/2140,1540/3280)*.95; w,h=round(2140*s),round(3280*s); c=c.crop(((1200-w)//2,(1540-h)//2,(1200-w)//2+w,(1540-h)//2+h)).filter(ImageFilter.MaxFilter(7)).filter(ImageFilter.GaussianBlur(7)).resize(e.size,Image.BICUBIC)
hi=ImageChops.multiply(c,ImageOps.colorize(e.point(lambda v:min(255,int(v*1.25))),(38,22,16),(255,250,240))); hi=hi.point(lambda v:min(255,int(v*1.08))); hi.save(O/'nat_hi.jpg',quality=92)
w,h=hi.size; m=Image.new('L',hi.size); d=ImageDraw.Draw(m); x0,x1,yt,yb=.27*w,.90*w,.44*h,.93*h; r=(x1-x0)/2; d.rectangle((x0,yt,x1,yb),fill=255); d.pieslice((x0,yt-r*.8,x1,yt+r*.8),180,360,fill=255); cut(hi,m,'nat',16,1300)
def medal(im,cx,cy,r,name):
    q=im.crop((cx-r,cy-r,cx+r,cy+r)).resize((640,640),Image.LANCZOS); m=Image.new('L',(640,640)); ImageDraw.Draw(m).ellipse((6,6,634,634),fill=255); o=q.convert('RGB'); d=ImageDraw.Draw(o)
    for i in range(34): t=i/34; k=.55+.6*np.sin(t*np.pi); d.ellipse((6+i,6+i,634-i,634-i),outline=(int(196*k),int(146*k),int(56*k)),width=2)
    o.putalpha(m.filter(ImageFilter.GaussianBlur(1))); o.save(O/f'medal_{name}.png')
p=Image.open(O/'page_sol.jpg'); medal(p,.158*W,.148*H,.092*W,'sol'); medal(hi,.52*w,.585*h,.2*w,'nat')
hi.crop((int(.14*w),int(.36*h),int(.50*w),int(.66*h))).save(O/'shepherds.jpg',quality=92)
# chariot from the carved gem, in the four racing colours
g=Image.open(M/'gem.png'); G=[(133,380),(190,330),(222,328),(238,305),(262,312),(305,295),(360,284),(400,296),(405,270),(440,262),(480,282),(590,344),(655,306),(596,297),(598,250),(630,238),(657,253),(664,285),(672,258),(690,250),(745,270),(835,362),(765,350),(730,358),(750,395),(778,422),(812,450),(832,520),(822,585),(790,597),(750,568),(715,522),(645,498),(658,560),(637,600),(637,652),(610,662),(372,658),(372,628),(392,588),(330,592),(250,588),(175,599),(122,580),(148,500),(200,485),(185,412),(142,407)]
gl=np.asarray(ImageOps.autocontrast(g.convert('L').filter(ImageFilter.GaussianBlur(.8)),cutoff=2),float)/255; gl=np.clip((gl-.12)*1.9,0,1)
for n,col in (('r',(190,48,36)),('g',(66,122,74)),('b',(48,88,150)),('w',(222,212,190))):
    c=np.array(col,float); a=c*.35+(np.array([250,238,212.])-c*.35)*gl[...,None]**1.1; a=a*.7+c*.3*(.5+gl[...,None]); cut(Image.fromarray(np.clip(a,0,255).astype('uint8')),poly(g.size,G),'car_'+n,7,360)
m=Image.new('L',g.size); ImageDraw.Draw(m).ellipse((4,30,994,860),fill=255); g2=g.copy(); g2.putalpha(m.filter(ImageFilter.GaussianBlur(2))); g2.save(O/'gem.png')
im=Image.open(M/'gospel.jpg'); im.crop((150,150,2500,3250)).resize((1600,2110)).save(O/'gospel.jpg',quality=90)
S=Image.new('RGB',(1900,760),(60,70,80)); x=10
for n in ('cut_ded','cut_sol','cut_nat','cut_dec','medal_sol','medal_nat','cut_car_r','gem'):
    q=Image.open(O/f'{n}.png'); q.thumbnail((360,360)); S.paste(q,(x%1880,10 if x<1880 else 390),q); x+=q.width+12
q=Image.open(O/'shepherds.jpg'); q.thumbnail((300,360)); S.paste(q,(1000,390)); q=Image.open(O/'page_frame.jpg'); q.thumbnail((300,360)); S.paste(q,(1320,390)); q=Image.open(O/'page_frame2.jpg'); q.thumbnail((300,360)); S.paste(q,(1610,390)); S.save(B/'cuts.jpg')
