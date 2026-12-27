"""Paper cut-outs: Samarra minaret, arch of Ctesiphon (cream paper edge)."""
import numpy as np;from PIL import Image,ImageDraw;from scipy import ndimage as nd
A='projects/islam-spread/film/art/'
def out(rgb,m,name,e=6):
    m=nd.binary_erosion(m,iterations=1);lab,n=nd.label(m);sz=nd.sum(m,lab,range(n+1));m=lab==int(np.argmax(sz));p=e+4
    m=np.pad(m,p);rgb=np.pad(rgb,((p,p),(p,p),(0,0)),'edge');idx=nd.distance_transform_edt(~m,return_indices=True)[1];S=3
    M=lambda q:np.asarray(Image.fromarray((nd.gaussian_filter(q.astype(float),1.0)*255).astype('uint8')).resize((q.shape[1]*S,q.shape[0]*S),Image.BICUBIC),float)/255
    hard=lambda a:np.clip((a-.5)*3+.5,0,1);a=hard(M(m));pa=hard(M(nd.distance_transform_edt(~m)<e))
    c=np.asarray(Image.fromarray(rgb[idx[0],idx[1]].astype('uint8')).resize((m.shape[1]*S,m.shape[0]*S),Image.LANCZOS),float);col=c*a[...,None]+np.array([246,236,212.])*(1-a[...,None])
    im=Image.fromarray(np.dstack([col,pa*255]).clip(0,255).astype('uint8'));bb=im.getchannel('A').getbbox();im=im.crop(bb);im.save(name);print(name,im.size)
a=np.asarray(Image.open(A+'samar.jpg').convert('RGB').crop((380,60,860,960)),float);y,x=np.mgrid[:a.shape[0],:a.shape[1]]
m=(a[...,0]>a[...,2]+8)|(a.mean(2)<60);m&=(x<419)&(y<762)&(x>18)&(y>50);m&=(a[...,0]>a[...,2]+35)|(x>60)|(y<600);dk=(a.mean(2)<48)&(x>60);lb,n=nd.label(nd.binary_dilation(dk,iterations=2));sz=nd.sum(np.ones_like(lb),lb,range(n+1));bad=np.isin(lb,[k for k in range(1,n+1) if 25<sz[k]<520]);bad=nd.binary_dilation(bad,iterations=2)&m;ix=nd.distance_transform_edt(bad,return_indices=True)[1];a=a.copy();a[bad]=a[ix[0],ix[1]][bad];m=nd.binary_opening(m,iterations=4);m=nd.binary_fill_holes(m);out(a,m,'cut_samarra.png',4)
b=np.asarray(Image.open(A+'ctes2.jpg').convert('L').crop((260,350,1660,1000)),float);y,x=np.mgrid[:b.shape[0],:b.shape[1]]
bs=nd.gaussian_filter(b,1.2);sky=bs>150
np.save('b.npy',b);m=~sky&(y<592)&(y>62)&(x>18)&(x<1338);m=nd.binary_opening(m,iterations=3);hl,n=nd.label(~m);hz=nd.sum(np.ones_like(hl),hl,range(n+1));sm=np.isin(hl,[k for k in range(1,n+1) if hz[k]<2500]);m|=sm;b=np.where(nd.binary_dilation(sm,iterations=6)&(b>95),30,b)
v=np.clip((b-22)/(135-22),0,1)**.85;dark=np.array([70,38,20.]);mid=np.array([176,120,68.]);hi=np.array([238,200,142.]);v=v[...,None];b0=b;c=np.where(v<.5,dark+(mid-dark)*v*2,mid+(hi-mid)*(v-.5)*2);c[526:592,1256:1306]=c[526:592,1190:1240];out(c,m,'cut_ctes.png',7)
s=Image.new('RGB',(1900,900),(60,90,110))
for n,x0 in(('cut_samarra.png',0),('cut_ctes.png',520)):
    i=Image.open(n);i.thumbnail((1360,880));s.paste(i,(x0,0),i)
s.save('cuts.jpg')
