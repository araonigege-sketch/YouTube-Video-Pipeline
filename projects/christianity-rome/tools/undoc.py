"""UNESCO's own page on Vedic chanting (ich.unesco.org/doc/src/00010-EN.pdf, spread 24, "Masterpieces of the Oral and Intangible Heritage of Humanity") -> film/art/undoc1.jpg (heading) and undoc2.jpg (text column) on warm paper.
The photograph on the page belongs to its photographer, so it is thrown out of focus: only the wording is shown."""
from PIL import Image,ImageFilter; import numpy as np,subprocess,os
os.chdir(os.path.dirname(os.path.abspath(__file__))+'/..'); D='media/new/un'; rng=np.random.default_rng(3)
def page(n,r,x,y,w,h): subprocess.run(['pdftoppm','-r',str(r),'-f','24','-l','24','-x',str(x),'-y',str(y),'-W',str(w),'-H',str(h),'-singlefile','-png',f'{D}/00010.pdf',f'{D}/{n}'],check=True); return Image.open(f'{D}/{n}.png').convert('RGB')
def paper(im,k):
    a=np.asarray(im,'f4')/255; h,w=a.shape[:2]; n=np.asarray(Image.fromarray((rng.random((h//6,w//6))*255).astype('uint8')).resize((w,h),Image.BICUBIC).filter(ImageFilter.GaussianBlur(5)),'f4')/255-.5
    Image.fromarray(np.clip(a*np.array([.93,.875,.775])*(1+n[...,None]*.10+rng.normal(0,.012,(h,w))[...,None])*255,0,255).astype('uint8')).save(f'film/art/{k}.jpg',quality=93); Image.new('L',(64,64),128).save(f'film/art/{k}_d.jpg')
a=page('h',260,0,0,2150,1750); m=np.zeros((1750,2150),'u1'); m[690:]=255; paper(Image.composite(a.filter(ImageFilter.GaussianBlur(60)),a,Image.fromarray(m).filter(ImageFilter.GaussianBlur(5))),'undoc1')
paper(page('q',520,2100,2560,2200,2100),'undoc2')
