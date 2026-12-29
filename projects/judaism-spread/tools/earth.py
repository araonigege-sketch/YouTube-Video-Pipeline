"""Rock wall and the tall dig section: albedo + normal maps -> film/img/{rock,strata}{,_n}.jpg"""
import numpy as np
from pathlib import Path
from PIL import Image,ImageDraw,ImageFilter
from scipy import ndimage as nd
O=Path(__file__).resolve().parents[1]/'film/img'; R=np.random.default_rng(7)
def fbm(h,w,s,o=6,p=.5,ax=1.):
    a=np.zeros((h,w),'f4'); k=1.
    for i in range(o):
        n=max(2,int(h/s*2**i*ax)),max(2,int(w/s*2**i)); g=R.random((n[0]+3,n[1]+3)).astype('f4'); a+=k*np.asarray(Image.fromarray(g).resize((w,h),Image.BICUBIC)); k*=p
    a-=a.min(); return a/a.max()
def norm(z,k): gy,gx=np.gradient(z*k); n=np.dstack([-gx,gy,np.ones_like(z)]); n/=np.linalg.norm(n,axis=2,keepdims=True); return ((n*.5+.5)*255).astype('uint8')
def save(n,a,z,k,q=90): Image.fromarray((np.clip(a,0,1)*255).astype('uint8')).save(O/f'{n}.jpg',quality=q); Image.fromarray(norm(z,k)).save(O/f'{n}_n.jpg',quality=92)
def facets(h,w,n):
    p=R.random((n,2))*[h,w]; hh,ww=h//2,w//2; from_=np.zeros((hh,ww),int); from scipy.spatial import cKDTree
    y,x=np.mgrid[0:hh,0:ww]*2.; d,i=cKDTree(p).query(np.c_[y.ravel(),x.ravel()],k=2); e=(d[:,1]-d[:,0]).reshape(hh,ww); t=R.random((n,2))-.5; b=((y.ravel()-p[i[:,0],0])*t[i[:,0],0]+(x.ravel()-p[i[:,0],1])*t[i[:,0],1]).reshape(hh,ww)
    f=lambda a:np.asarray(Image.fromarray(a.astype('f4')).resize((w,h),Image.BICUBIC)); return f(e),f(b)
# rock: ridged noise with folds, ledges and a few real cracks
def ridge(h,w,s,o=6,ax=1.):
    a=np.zeros((h,w),'f4'); k=1.; pr=1.
    for i in range(o): n=1-np.abs(fbm(h,w,s/2**i,1,.5,ax)*2-1); n=n**2; a+=k*n*pr; pr=np.clip(n*1.6,0,1); k*=.52
    return (a-a.min())/(a.max()-a.min())
def warpd(a,dx,dy): Y,X=np.mgrid[0:a.shape[0],0:a.shape[1]].astype('f4'); return nd.map_coordinates(a,[Y+dy,X+dx],order=1,mode='reflect')
h,w=1500,2600; q=lambda a:np.asarray(Image.fromarray(a).resize((w,h),Image.BICUBIC)); hh,ww=h//2,w//2
dx,dy=(fbm(hh,ww,260,4)-.5)*150,(fbm(hh,ww,260,4)-.5)*150; big=fbm(hh,ww,520,4); r1=warpd(ridge(hh,ww,330,5,.7),dx,dy); st=warpd(fbm(hh,ww,300,1),dx*2,dy*2); Yq=np.mgrid[0:hh,0:ww][0]; led=((Yq*.9+np.mgrid[0:hh,0:ww][1]*.28+dx*1.6)/118.)%1; led=np.clip(led*1.25,0,1)-np.clip((led-.8)*5,0,1)
z=q((big*170+r1*120+led*26*np.clip((fbm(hh,ww,420,3)-.35)*3,0,1)).astype('f4')); fine=fbm(h,w,90,7,.62); peb=fbm(h,w,24,4,.6); z=z*1.9+fine*46+peb*9; z=nd.gaussian_filter(z,.8)
cav=np.clip((nd.gaussian_filter(z,14)-z)/26,-1,1); mot=fbm(h,w,420,5); base=np.array([.56,.46,.35])*(.74+.45*fine[...,None])*(.84+.3*mot[...,None])*(1-.42*np.clip(cav,0,1)[...,None]+.12*np.clip(-cav,0,1)[...,None]); red=np.clip((fbm(h,w,480,5)-.58)*4,0,1)[...,None]*.4; base=base*(1-red)+np.array([.47,.27,.17])*(.7+.5*fine[...,None])*red; save('rock',base,z,.26)
# strata: 7 bands, top (now) to bottom (cave)
w,H=1920,8400; L=[('soil',.30,.22,.14),('saffron',.62,.42,.18),('brick',.56,.29,.18),('silt',.30,.36,.42),('lime',.68,.56,.36),('ochre',.55,.27,.13),('bed',.24,.20,.19)]; N=len(L); y=np.mgrid[0:H,0:w][0].astype('f4')
und=(fbm(H,w,900,4,.5,1)-.5)*260+(fbm(H,w,160,4)-.5)*46; p=(y+und)/H*N; i=np.clip(p.astype(int),0,N-1); fr=p-i; C=np.array([c[1:] for c in L],'f4'); C=C.mean(1,keepdims=True)+(C-C.mean(1,keepdims=True))*.72; a=C[i]
lam=np.sin((y+und*1.25+(fbm(H,w,240,3)-.5)*60)/13.)*.5+np.sin((y+und*1.1)/47.)*.5; g=fbm(H,w,40,5,.7); m=fbm(H,w,500,4); a=a*(.62+.55*g[...,None])*(.8+.4*m[...,None])*(1+.10*lam[...,None])
edge=np.exp(-((fr-.0)/.018)**2)+np.exp(-((1-fr)/.018)**2); a*=(1-.55*np.clip(edge,0,1))[...,None]; z=g*20+lam*3-edge*9
im=Image.new('L',(w,H)); d=ImageDraw.Draw(im); tone=Image.new('RGB',(w,H)); dt=ImageDraw.Draw(tone)
for k in range(2600):
    x0,y0=R.random()*w,R.random()*H; b=min(N-1,int(y0/H*N)); r=(3+R.random()**4*34)*(1.7 if b in(4,6) else 1); q=[(x0+np.cos(t)*r*(.7+.5*R.random())*1.35,y0+np.sin(t)*r*(.6+.4*R.random())) for t in np.linspace(0,6.28,10)[:-1]]
    if b==2 and R.random()<.45: r*=1.5; q=[(x0-r*1.6,y0-r*.6),(x0+r*1.6,y0-r*.55),(x0+r*1.55,y0+r*.6),(x0-r*1.6,y0+r*.55)]
    v=.75+.7*R.random(); c=[int(min(255,255*C[b][j]*v*1.15)) for j in range(3)]; d.polygon(q,fill=255); dt.polygon(q,fill=tuple(c))
M=np.asarray(im,'f4')/255; ds=nd.distance_transform_edt(M>.5); Ms=nd.gaussian_filter(M,1.2)[...,None]; a=a*(1-Ms)+np.asarray(tone,'f4')/255*(.8+.3*g[...,None])*Ms; z=z+np.sqrt(np.minimum(ds,30))*7*(M>.5); a*=(1-.4*np.clip(nd.gaussian_filter(M,5)-M,0,1))[...,None]
save('strata',a,nd.gaussian_filter(z,.9),.30,88); print('ok')
