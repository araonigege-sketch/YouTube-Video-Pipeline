"""Builds the hook's mosaic floor, stone by stone: oriented square cells (Hausner 2001) laid along the outlines of the picture. No generated pictures: sources are museum
portraits (public domain) or drawings made here. mosaic.py <panel...> -> film/img/mo_<panel>.jpg (stones and grout) + mo_<panel>_n.png (normals: bevel and tilt of each stone)."""
import sys,json,numpy as np; from pathlib import Path; from PIL import Image,ImageDraw,ImageFont,ImageFilter; from scipy import ndimage as nd; from scipy.spatial import cKDTree
R=Path(__file__).resolve().parents[1]; O=R/'film/img'; S=R/'media/art2'; F=str(R/'film/fonts')
def stones(src,edge,T=22,it=9,seed=1,w=None):
    """src HxWx3 float, edge = bool guide lines, T = stone size in px. Returns albedo, normal, centres, angle"""
    H,W=edge.shape; rg=np.random.default_rng(seed); s=2 # work at half size
    h,wd=H//s,W//s; e=np.asarray(Image.fromarray(edge.astype('u1')*255).resize((wd,h)))>90; d=nd.distance_transform_edt(~e); d=nd.gaussian_filter(d,3); gy,gx=np.gradient(d); a=np.arctan2(gy,gx); t=T/s
    c2,s2=nd.gaussian_filter(np.cos(4*a),2),nd.gaussian_filter(np.sin(4*a),2); a=np.arctan2(s2,c2)/4
    ys,xs=np.mgrid[t/2:h:t,t/2:wd:t]; P=np.c_[ys.ravel(),xs.ravel()]+rg.uniform(-.2,.2,(ys.size,2))*t; Y,X=np.mgrid[0:h,0:wd]; Q=np.c_[Y.ravel(),X.ravel()].astype('f4'); okm=~e.ravel()
    def assign(Q,P,A,k=7):
        _,i=cKDTree(P).query(Q,k=k,workers=1); dy=Q[:,:1]-P[i,0]; dx=Q[:,1:]-P[i,1]; ca,sa=np.cos(A[i]),np.sin(A[i]); m=np.maximum(abs(dx*ca+dy*sa),abs(-dx*sa+dy*ca)); o=np.argsort(m,1); r=np.arange(len(Q)); return i[r,o[:,0]],m[r,o[:,0]],m[r,o[:,1]]
    for n in range(it):
        A=a[np.clip(P[:,0],0,h-1).astype(int),np.clip(P[:,1],0,wd-1).astype(int)]; own,_,_=assign(Q[::3],P,A,5); ok=okm[::3]; q=Q[::3][ok]; o=own[ok]; c=np.bincount(o,minlength=len(P)); 
        for j in(0,1): v=np.bincount(o,q[:,j],len(P)); P[:,j]=np.where(c>0,v/np.maximum(c,1),P[:,j])
    A=a[np.clip(P[:,0],0,h-1).astype(int),np.clip(P[:,1],0,wd-1).astype(int)]+rg.normal(0,.05,len(P))
    alb=np.zeros((H,W,3),'f4'); nor=np.zeros((H,W,3),'f4'); Pf=(P+.5)*s; N=len(P); tilt=rg.normal(0,.075,(N,2)); lum=rg.normal(1,.055,N); B=400
    sc=nd.gaussian_filter(src,(T*.22,T*.22,0)); col=sc[np.clip(Pf[:,0],0,H-1).astype(int),np.clip(Pf[:,1],0,W-1).astype(int)]
    # a mason has a limited tray of stones
    from scipy.cluster.vq import kmeans2; pal,_=kmeans2(col[rg.permutation(N)[:4000]].astype('f8'),30,minit='++',seed=seed); lab=cKDTree(pal).query(col)[1]; col=.62*pal[lab]+.38*col; col=np.clip(col*lum[:,None]+rg.normal(0,.010,(N,3)),.02,1)
    grain=nd.gaussian_filter(rg.normal(0,1,(H,W)),1.1); vein=nd.gaussian_filter(rg.normal(0,1,(H,W)),(3,7)); 
    for y in range(0,H,B):
        yy,xx=np.mgrid[y:min(H,y+B),0:W]; q=np.c_[yy.ravel(),xx.ravel()].astype('f4'); o,m1,m2=assign(q,Pf,A,6); b=((m2-m1)/T).reshape(yy.shape); o=o.reshape(yy.shape); m1=(m1/T).reshape(yy.shape)
        k=np.clip((np.minimum(b,(.60-m1)*1.5)-.045)/.05,0,1); hgt=np.clip((np.minimum(b,(.60-m1)*1.5)-.03)/.20,0,1); hgt=np.sqrt(hgt); g=np.array([.235,.200,.165])*(1+.10*grain[y:y+B,:,None]); st=col[o]*(1+.028*grain[y:y+B,:,None]+.10*vein[y:y+B,:,None]); st*=(.80+.20*hgt)[...,None]
        alb[y:y+B]=g*(1-k[...,None])+st*k[...,None]; nor[y:y+B,:,2]=hgt; nor[y:y+B,:,0]=tilt[o,0]*k; nor[y:y+B,:,1]=tilt[o,1]*k
    hg=nd.gaussian_filter(nor[...,2],1.0)+.05*grain; gy,gx=np.gradient(hg); nx=-gx*2.4+nor[...,0]; ny=gy*2.4+nor[...,1]; nz=np.ones_like(nx); l=np.sqrt(nx*nx+ny*ny+1); n=np.stack([nx/l,ny/l,nz/l],2)
    return alb,n,Pf,A,col
def save(k,alb,n):
    Image.fromarray((np.clip(alb,0,1)**1*255).astype('u1')).save(O/f'mo_{k}.jpg',quality=92,subsampling=0); Image.fromarray(((n*.5+.5)*255).astype('u1')).save(O/f'mo_{k}_n.jpg',quality=93,subsampling=0)
def edges(im,lo=.09,mn=60):
    g=nd.gaussian_filter(im.mean(2),4); m=np.hypot(nd.sobel(g,0),nd.sobel(g,1)); th=np.quantile(m,.90); e=m>th; from skimage.morphology import skeletonize; e=skeletonize(e); l,n=nd.label(e,np.ones((3,3))); z=nd.sum(e,l,range(n+1)); e=(z>mn)[l]&e; return e
CZ=str(R/'build/cinzel-latin-600-normal.ttf'); T=22
CREAM=np.array([.86,.80,.68]); DARK=(38,30,34)
def matte(im,k):
    f=R/f'build/fx/m_{k}.png'
    if f.exists(): return Image.open(f).resize(im.size,Image.LANCZOS)
    import onnxruntime as ort; o=ort.SessionOptions(); o.enable_cpu_mem_arena=False; o.enable_mem_pattern=False; s=ort.InferenceSession(str(R/'build/models/biref.onnx'),o,providers=['CPUExecutionProvider']); q=im.resize((1024,1024)); x=((np.asarray(q)/255.-[.485,.456,.406])/[.229,.224,.225]).transpose(2,0,1)[None].astype('f4')
    m=s.run(None,{s.get_inputs()[0].name:x})[-1][0,0]; m=1/(1+np.exp(-m)) if m.min()<0 or m.max()>1 else m; m=Image.fromarray((m*255).astype('u1')); m.save(f); return m.resize(im.size,Image.LANCZOS)
def cut(im,k,oval):
    import cv2; f=R/f'build/fx/g_{k}.png'
    if f.exists(): return Image.open(f)
    a=np.asarray(im)[:,:,::-1].copy(); h,w=a.shape[:2]; m=np.full((h,w),cv2.GC_PR_BGD,'u1'); m0=np.asarray(matte(im,k)); Y,X=np.mgrid[0:h,0:w]
    for cx,cy,rx,ry in oval: m[((X/w-cx)/rx)**2+((Y/h-cy)/ry)**2<1]=cv2.GC_PR_FGD; m[((X/w-cx)/(rx*.78))**2+((Y/h-cy)/(ry*.8))**2<1]=cv2.GC_FGD
    far=np.ones((h,w),bool)
    for cx,cy,rx,ry in oval: far&=((X/w-cx)/(rx*1.12))**2+((Y/h-cy)/(ry*1.12))**2>1
    m[(m0<60)|far]=cv2.GC_BGD; cv2.grabCut(a,m,None,np.zeros((1,65)),np.zeros((1,65)),6,cv2.GC_INIT_WITH_MASK); r=((m==1)|(m==3)); l,n=nd.label(r); r=l==np.argmax(np.bincount(l.ravel())[1:])+1; r=nd.binary_fill_holes(nd.binary_opening(r,iterations=3)); q=Image.fromarray((nd.gaussian_filter(r.astype('f4'),2.5)>.5).astype('u1')*255); q.save(f); return q
def text(d,xy,s,px,fill,ls=.10,anchor='m'):
    f=ImageFont.truetype(CZ,px); w=[f.getlength(c) for c in s]; tot=sum(w)+px*ls*(len(s)-1); x=xy[0]-tot/2
    for c,a in zip(s,w): d.text((x,xy[1]),c,font=f,fill=fill,anchor='lm',stroke_width=max(1,px//46),stroke_fill=fill); x+=a+px*ls
def border(W,H,b,c1,c2,c3,T=T):
    """guilloche frame b px deep around a W x H panel"""
    im=Image.new('RGB',(W,H),tuple((CREAM*255).astype(int))); d=ImageDraw.Draw(im); d.rectangle((0,0,W-1,H-1),outline=DARK,width=T); q=T*1.0; 
    def run(p0,p1,n):
        for ph,c in((0,c1),(np.pi,c2)):
            L=[]; 
            for i in range(n*24+1):
                u=i/(n*24); x=p0[0]+(p1[0]-p0[0])*u; y=p0[1]+(p1[1]-p0[1])*u; o=np.sin(u*n*np.pi+ph)*(b/2-T*1.7); nx,ny=(0,1) if p0[1]==p1[1] else (1,0); L.append((x+nx*o,y+ny*o))
            d.line(L,fill=DARK,width=int(T*1.9)); d.line(L,fill=c,width=int(T*1.05))
        for i in range(n):
            u=(i+.5)/n; x=p0[0]+(p1[0]-p0[0])*u; y=p0[1]+(p1[1]-p0[1])*u; r=T*.55; d.ellipse((x-r,y-r,x+r,y+r),fill=c3)
    h=b/2; a=round((W-2*b)/(b*1.5)); v=round((H-2*b)/(b*1.5)); run((b,h),(W-b,h),a); run((b,H-h),(W-b,H-h),a); run((h,b),(h,H-b),v); run((W-h,b),(W-h,H-b),v)
    for x in(h,W-h):
        for y in(h,H-h): r=h-T*.9; d.ellipse((x-r,y-r,x+r,y+r),fill=DARK); r-=T; d.ellipse((x-r,y-r,x+r,y+r),fill=c1); r=T*.8; d.ellipse((x-r,y-r,x+r,y+r),fill=c3)
    d.rectangle((b-T//2,b-T//2,W-b+T//2,H-b+T//2),outline=DARK,width=T); return im
RED,OCH,GRN,BLU,GLD,WHT=(150,52,38),(205,140,60),(86,112,74),(58,88,110),(226,176,70),(240,232,212)
def portrait(k,name,box,zoom,robe,bg,oval=None,gain=1.35,con=1.0,cols=(RED,OCH,WHT)):
    T=15; W,H=124*T,156*T; b=11*T; im=border(W,H,b,*cols,T=T); iw,ih=W-2*b,H-2*b; p=Image.open(S/f'{k}.jpg').convert('RGB'); w,h=p.size; p=p.crop((int(box[0]*w),int(box[1]*h),int(box[2]*w),int(box[3]*h))); m=cut(p,k,oval) if oval else matte(p,k); th=int(ih*zoom); tw=int(p.width*th/p.height); p=p.resize((tw,th),Image.LANCZOS); m=m.resize((tw,th),Image.LANCZOS)
    a=np.asarray(p)/255.; lab=a.mean(2,keepdims=True); a=np.clip((a-.5*lab-.5*lab)*1.35+lab,0,1); a=np.clip(((a*gain)-.5)*con+.5,0,1)**.95; q=a.copy()
    if robe is not None: yy,xx=np.mgrid[0:th,0:tw]; l=a.mean(2); sat=a.max(2)-a.min(2); g=nd.gaussian_filter(((yy>th*robe[1])&(sat<robe[2])).astype('f4'),6)[...,None]; q=q*(1-g)+np.clip(np.array(robe[0])/255.*(l[...,None]*1.25+.12),0,1)*g
    inn=Image.new('RGB',(iw,ih),bg); d=ImageDraw.Draw(inn); cx,cy=iw/2,ih*.44
    for i in range(6): r=iw*(.60-.075*i); d.ellipse((cx-r,cy-r,cx+r,cy+r),fill=tuple(int(c*(1+.055*i)) if c*(1+.055*i)<255 else 255 for c in bg))
    hb=17*T; x0,y0=(iw-tw)//2,ih-hb-th; inn.paste(Image.fromarray((q*255).astype('u1')),(x0,y0),m); d.rectangle((0,ih-hb,iw,ih),fill=tuple((CREAM*255).astype(int))); d.rectangle((0,ih-hb-T//2,iw,ih-hb+T//2),fill=DARK); text(d,(iw/2,ih-hb/2+T*.4),name,int(hb*.66 if len(name)<7 else hb*.58),DARK)
    im.paste(inn,(b,b)); mk=Image.new('L',(W,H),0); mk.paste(m,(b+x0,b+y0)); src=np.asarray(im)/255.; M=np.asarray(mk)/255.>.5; e=edges(src)|(M^nd.binary_erosion(M)); fr=np.zeros((H,W),bool)
    for y in(b,H-b,H-b-hb): fr[y-1:y+1,b:W-b]=1
    for x in(b,W-b): fr[b:H-b,x-1:x+1]=1
    return src,e|fr,(b+x0,b+y0,tw,th)
def P_king():
    src,e,(x,y,w,h)=portrait('mking','IZATES',(.02,.03,.98,.88),.93,((118,44,92),.66,.30),(200,176,122),oval=[(.50,.36,.42,.33),(.48,.90,.46,.30)],gain=1.5,con=1.12,cols=(RED,GLD,WHT)); im=Image.fromarray((src*255).astype('u1')); d=ImageDraw.Draw(im); crown(d,x+w*.485,y+h*.235,w*.355); s2=np.asarray(im)/255.; e2=e|edges(s2); return src,e,s2,e2
def crown(d,cx,cy,r):
    """a Parthian tiara: a tall round cap sewn with pearls, over a gold diadem band"""
    arc=lambda k,y,q,n=60:[(cx+r*k*np.cos(t),cy+y-r*q*np.sin(t)) for t in np.linspace(np.pi,0,n)]
    cap=[(cx+r*1.02*np.cos(t)*(1 if np.sin(t)<.5 else 1-.06*(np.sin(t)-.5)),cy-r*.30-r*.95*np.sin(t)**.86) for t in np.linspace(np.pi,0,80)]; d.polygon(cap+arc(1.02,-r*.28,.28)[::-1],fill=(134,34,40),outline=DARK)
    P=lambda x,y,q,c:d.ellipse((x-q,y-q,x+q,y+q),fill=c)
    for t in np.linspace(np.pi*.97,np.pi*.03,17): P(cx+r*.93*np.cos(t),cy-r*.34-r*.84*np.sin(t)**.86,r*.052,WHT)
    for t in np.linspace(0,2*np.pi,9)[:-1]: P(cx+r*.26*np.cos(t),cy-r*.80+r*.26*np.sin(t),r*.062,GLD)
    P(cx,cy-r*.80,r*.12,WHT); P(cx,cy-r*.80,r*.07,(46,92,150))
    for u in(-.60,.60): P(cx+r*u,cy-r*.66,r*.085,GLD); P(cx+r*u,cy-r*.66,r*.04,WHT)
    d.polygon(arc(1.04,-r*.30,.28)+arc(1.04,r*.04,.28)[::-1],fill=GLD,outline=DARK)
    for y in(-r*.25,-r*.01): L=arc(1.03,y,.28); d.line(L,fill=WHT,width=int(r*.055))
    for i,t in enumerate(np.linspace(np.pi*.90,np.pi*.10,7)): P(cx+r*1.0*np.cos(t),cy-r*.13-r*.28*np.sin(t),r*.062,((46,92,150),(150,30,40))[i%2])
def bake(k):
    if k=='king':
        src,e,s2,e2=P_king(); alb,n,P,A,c=stones(src,e,T=15,seed=3); save('king',alb,n); alb2,n2,P2,A2,c2=stones(s2,e2,T=15,seed=3); save('kingc',alb2,n2); ch=np.abs(s2-src).sum(2)>.08; ch=nd.binary_dilation(ch,iterations=3)
        t=[[round(float(x)/s2.shape[1],5),round(float(y)/s2.shape[0],5),round(float(a),3),*[int(v*255) for v in cc]] for (y,x),a,cc in zip(P2,A2,c2) if ch[min(int(y),s2.shape[0]-1),min(int(x),s2.shape[1]-1)]]; json.dump(t,open(O/'mo_crown.json','w')); Image.fromarray((nd.gaussian_filter(ch.astype('f4'),2)*255).astype('u1')).save(O/'mo_crown.png'); print('crown stones',len(t)); return
    r=PAN[k](); alb,n,*_=stones(r[0],r[1],T=r[2] if len(r)>2 else T,seed=len(k)+7); save(k,alb,n); print(k,alb.shape)
PAN=dict(ana=lambda:portrait('mana','ANANIAS',(.03,.03,.98,.90),.92,((70,104,120),.70,.26),(216,200,164),oval=[(.46,.35,.43,.33),(.50,.93,.46,.23),(.52,.68,.24,.2)],gain=1.5,con=1.12,cols=(BLU,OCH,WHT))[:2]+(15,),hel=lambda:portrait('mhel','HELENA',(.20,.06,.82,.80),.92,None,(104,138,124),oval=[(.50,.27,.45,.27),(.52,.86,.50,.36)],gain=1.30,con=1.15,cols=(GRN,GLD,WHT))[:2]+(15,),ele=lambda:portrait('melea','ELEAZAR',(.03,.02,.97,.93),.90,None,(212,196,158),gain=1.28,con=1.35,cols=(GRN,OCH,WHT))[:2]+(15,))
def P_map():
    T=15; W,H=212*T,150*T; b=11*T; im=border(W,H,b,RED,GLD,WHT,T=T); iw,ih=W-2*b,H-2*b; w,e=31.0,49.0; mer=lambda la:np.degrees(np.arcsinh(np.tan(np.radians(la)))); n=39.6; sm=mer(n)-(e-w)*ih/iw; X=lambda lo:(lo-w)/(e-w)*iw; Y=lambda la:(mer(n)-mer(la))/(mer(n)-sm)*ih
    B=json.load(open(O/'land_bg.json')); z=np.asarray(Image.open(O/'land_bg_h.png').convert('RGB')).astype('i4'); z=z[...,0]*256+z[...,1]-11000; zh,zw=z.shape; yy,xx=np.mgrid[0:ih,0:iw]; lo=w+(xx+.5)/iw*(e-w); m=mer(n)-(yy+.5)/ih*(mer(n)-sm); fx=(lo-B['W'])/(B['E']-B['W'])*zw-.5; fy=(mer(B['N'])-m)/(mer(B['N'])-mer(B['S']))*zh-.5; Z=nd.map_coordinates(z.astype('f4'),[fy,fx],order=1); sea=nd.gaussian_filter((Z<=0).astype('f4'),10)>.5; l,k=nd.label(sea); sz=nd.sum(sea,l,range(k+1)); sea=(sz>iw*ih*.004)[l]&sea
    a=np.empty((ih,iw,3)); a[:]=np.array([226,200,150])/255.; r=np.clip((nd.gaussian_filter(Z,8)-300)/1900,0,1)[...,None]; a=a*(1-r)+np.array([176,120,72])/255.*r; wave=(np.sin(yy/(T*1.15)+1.3*np.sin(xx/(T*5.)))>.80); a[sea]=np.array([64,110,126])/255.; a[sea&wave]=np.array([196,214,208])/255.; coast=nd.binary_dilation(sea,iterations=T)&~sea; a[coast]=np.array(DARK)/255.
    q=Image.fromarray((a*255).astype('u1')); d=ImageDraw.Draw(q); P=lambda L:[(X(x),Y(y)) for x,y in L]
    for L in([(39.0,39.4),(38.4,38.6),(38.2,37.5),(37.9,36.8),(38.3,36.0),(39.1,35.9),(40.4,34.9),(41.9,34.2),(43.6,33.2),(44.3,32.6),(45.0,31.6),(46.3,31.0),(47.6,30.6),(48.6,29.9)],[(39.6,38.5),(40.7,37.9),(41.9,37.4),(43.0,36.5),(43.4,35.6),(43.8,34.4),(44.4,33.3),(45.6,32.7),(46.2,31.6),(47.3,31.1),(47.6,30.6)],[(35.6,33.1),(35.55,31.8)]): d.line(P(L),fill=DARK,width=int(T*2.6),joint='curve'); d.line(P(L),fill=(70,122,142),width=int(T*1.5),joint='curve')
    x,y=X(35.5),Y(31.5); d.ellipse((x-T*1.5,y-T*3,x+T*1.5,y+T*3),fill=(70,122,142),outline=DARK,width=T//2)
    rg=np.random.default_rng(4)
    for lo_,la in [(44.6,36.95),(45.6,36.1),(46.6,35.2),(47.4,34.2),(46.2,37.6),(43.6,37.9),(42.0,38.5),(48.0,36.4),(36.0,37.9),(37.2,38.7),(33.6,38.0),(40.4,39.0),(45.2,38.6),(47.6,38.2),(36.1,34.0)]:
        x,y=X(lo_),Y(la); s=T*(4+1.5*rg.random()); d.polygon([(x-s,y+s*.6),(x,y-s*.8),(x+s,y+s*.6)],fill=(150,92,58),outline=DARK); d.polygon([(x,y-s*.8),(x+s,y+s*.6),(x+s*.2,y+s*.6)],fill=(112,66,46)); d.polygon([(x-s*.28,y-s*.4),(x,y-s*.8),(x+s*.28,y-s*.4)],fill=WHT)
    for lo_,la in [(38.6,32.4),(40.6,31.8),(42.4,30.6),(37.2,30.3),(44.2,30.2),(33.2,30.2)]:
        x,y=X(lo_),Y(la); d.line((x,y+T*4,x,y-T*1),fill=(120,76,40),width=int(T*1.1)); 
        for u in(-1,-.55,0,.55,1): d.line((x,y-T,x+u*T*3.4,y-T*(3.2-1.8*abs(u))),fill=GRN,width=int(T*1.1))
    def town(lo_,la,s,nm,dy,px,col=(196,92,60)):
        x,y=X(lo_),Y(la); d.ellipse((x-s*1.25,y-s*.72,x+s*1.25,y+s*.72),fill=DARK); d.ellipse((x-s*1.12,y-s*.60,x+s*1.12,y+s*.60),fill=WHT)
        for t in np.linspace(0,2*np.pi,9)[:-1]: u,v=x+s*1.16*np.cos(t),y+s*.62*np.sin(t); d.rectangle((u-T*1.1,v-T*2.2,u+T*1.1,v+T*.6),fill=OCH,outline=DARK,width=3); d.polygon([(u-T*1.5,v-T*2.1),(u,v-T*3.6),(u+T*1.5,v-T*2.1)],fill=col)
        d.rectangle((x-s*.42,y-s*.36,x+s*.42,y+s*.22),fill=OCH,outline=DARK,width=5); d.polygon([(x-s*.52,y-s*.34),(x,y-s*.74),(x+s*.52,y-s*.34)],fill=col,outline=DARK); d.rectangle((x-s*.10,y-s*.12,x+s*.10,y+s*.22),fill=DARK)
        for u in(-.28,.28): d.rectangle((x+s*u-T*.5,y-s*.30,x+s*u+T*.5,y+s*.20),fill=WHT)
        w_=len(nm)*px*.80; d.rounded_rectangle((x-w_/2,y+dy-px*.62,x+w_/2,y+dy+px*.62),radius=8,fill=(236,220,182)); text(d,(x,y+dy),nm,px,(128,34,30))
    road=[(35.23,31.77),(36.3,33.5),(37.0,34.8),(37.4,36.1),(39.0,37.0),(41.2,37.05),(43.0,36.4),(44.0,36.19)]; from scipy.interpolate import CubicSpline; u=np.linspace(0,1,len(road)); cs=CubicSpline(u,np.array(road)); L=[(X(p[0]),Y(p[1])) for p in cs(np.linspace(0,1,400))]
    s=np.r_[0,np.cumsum(np.hypot(*np.diff(np.array(L),axis=0).T))]; D=[]
    for v in np.arange(T*9,s[-1]-T*7,T*3.1): i=np.searchsorted(s,v); D.append(L[i]); x,y=L[i]; r=T*.95; d.ellipse((x-r,y-r,x+r,y+r),fill=(140,30,30))
    town(35.23,31.77,T*8.5,'JERUSALEM',T*11.5,int(T*7.6)); town(44.0,36.19,T*8.5,'ADIABENE',T*11.5,int(T*7.6),col=(66,104,126)); town(44.42,32.54,T*5.6,'BABYLON',T*9.4,int(T*6.6))
    x,y=X(33.2),Y(34.6); d.polygon([(x-T*6,y),(x+T*6,y),(x+T*4,y+T*2.6),(x-T*4,y+T*2.6)],fill=(140,84,46),outline=DARK); d.line((x,y,x,y-T*8),fill=DARK,width=T); d.polygon([(x-T*4.4,y-T*7.5),(x+T*4.4,y-T*7.5),(x+T*3.6,y-T*2),(x-T*3.6,y-T*2)],fill=WHT,outline=DARK)
    im.paste(q,(b,b)); json.dump([[(b+x)/W,(b+y)/H] for x,y in D],open(O/'mo_road.json','w')); src=np.asarray(im)/255.; e_=edges(src,mn=40); e_[:, [b,W-b]]=1; e_[[b,H-b]]=1; return src,e_,T
def P_law():
    T=15; W,H=124*T,156*T; b=11*T; im=border(W,H,b,RED,BLU,WHT,T=T); d=ImageDraw.Draw(im); d.rectangle((b,b,W-b,H-b),fill=(92,120,128)); cx,cy=W/2,H*.5
    for r,c in((.40,(112,140,144)),(.33,(140,164,162)),(.25,(172,190,182))): d.ellipse((cx-W*r,cy-W*r,cx+W*r,cy+W*r),fill=c)
    x0,x1,y0,y1=b+T*17,W-b-T*17,H*.27,H*.73; d.rectangle((x0,y0,x1,y1),fill=(240,222,180),outline=DARK,width=T)
    for x in(x0,x1): d.rounded_rectangle((x-T*4.6,y0-T*1.5,x+T*4.6,y1+T*1.5),radius=T*3,fill=(222,192,140),outline=DARK,width=T); d.rectangle((x-T*1.4,y0-T*11,x+T*1.4,y0-T*1.5),fill=(130,78,42),outline=DARK,width=4); d.rectangle((x-T*1.4,y1+T*1.5,x+T*1.4,y1+T*11),fill=(130,78,42),outline=DARK,width=4); [d.ellipse((x-T*2.6,y-T*2.6,x+T*2.6,y+T*2.6),fill=GLD,outline=DARK,width=5) for y in(y0-T*11,y1+T*11)]
    f=ImageFont.truetype(str(R/'build/noto-serif-hebrew-hebrew-400-normal.ttf'),int(T*17)); 
    for s,y in(('תורת',.42),('משה',.585)): d.text((cx,H*y),s,font=f,fill=DARK,anchor='mm',stroke_width=5,stroke_fill=DARK)
    src=np.asarray(im)/255.; e=edges(src); return src,e,T
def P_field():
    """the ground between the panels: a lattice of ivory lozenges with small flowers"""
    T=15; W=H=128*T; im=Image.new('RGB',(W,H),(222,204,168)); d=ImageDraw.Draw(im); n=4; c=W/n
    for i in range(-1,n+1):
        for j in range(-1,n+1):
            for o in(0,.5): x,y=(i+.5+o)*c,(j+.5+o)*c; r=c*.36; d.line([(x-c/2,y),(x,y-c/2),(x+c/2,y),(x,y+c/2),(x-c/2,y)],fill=(120,52,42),width=int(T*1.05)); 
            for o in(0,.5):
                x,y=(i+.5+o)*c,(j+.5+o)*c; q=T*2.6
                for a in range(4): u,v=np.cos(a*np.pi/2)*T*3.3,np.sin(a*np.pi/2)*T*3.3; d.ellipse((x+u-q,y+v-q,x+u+q,y+v+q),fill=((150,52,38),(74,100,112))[int(o*2)],outline=DARK,width=3)
                d.ellipse((x-T*1.3,y-T*1.3,x+T*1.3,y+T*1.3),fill=GLD)
    src=np.asarray(im)/255.; return src,edges(src,mn=30),T
def P_men():
    """the seven-branched lamp between two palms, as on the floors of late Roman synagogues"""
    T=15; W,H=124*T,156*T; b=11*T; im=border(W,H,b,OCH,BLU,WHT,T=T); d=ImageDraw.Draw(im); d.rectangle((b,b,W-b,H-b),fill=(232,216,178)); cx=W/2; y0=H*.335; r0=T*4.3
    def arcs(w,c):
        for i in(3,2,1):
            r=i*T*12.2*.98; d.arc((cx-r-w/2,y0-r-w/2,cx+r+w/2,y0+r+w/2),0,180,fill=c,width=int(w))
        d.rectangle((cx-w/2,y0-T,cx+w/2,H*.735),fill=c)
    arcs(T*5.4,DARK); arcs(T*3.4,(214,150,52)); arcs(T*1.1,(246,206,116))
    for y in(y0+T*12.2,y0+T*24.4,y0+T*36.6): d.ellipse((cx-T*3.6,y-T*2.4,cx+T*3.6,y+T*2.4),fill=(214,150,52),outline=DARK,width=T)
    for i in range(-3,4):
        x=cx+i*T*11.95; d.rounded_rectangle((x-T*4.4,y0-T*3.4,x+T*4.4,y0+T*.6),radius=T,fill=(214,150,52),outline=DARK,width=T); y=y0-T*4
        d.polygon([(x-T*2.7,y),(x-T*3.0,y-T*4.2),(x,y-T*11.5),(x+T*3.0,y-T*4.2),(x+T*2.7,y)],fill=(176,48,32),outline=DARK); d.polygon([(x-T*1.4,y),(x-T*1.5,y-T*3),(x,y-T*7.6),(x+T*1.5,y-T*3),(x+T*1.4,y)],fill=(250,206,96))
    y=H*.735
    for u in(-1,0,1): d.line((cx,y,cx+u*T*16,y+T*13),fill=DARK,width=int(T*5)); 
    for u in(-1,0,1): d.line((cx,y,cx+u*T*16,y+T*13),fill=(214,150,52),width=int(T*3)); d.ellipse((cx+u*T*16-T*3,y+T*12,cx+u*T*16+T*3,y+T*16),fill=(214,150,52),outline=DARK,width=T)
    for s_ in(-1,1):
        x=cx+s_*W*.285; yb=H*.85; yt=H*.69; d.line((x,yb,x,yt),fill=DARK,width=int(T*3.4)); d.line((x,yb,x,yt),fill=(150,98,52),width=int(T*2.0))
        for a in np.radians([205,180,155,125,90,55,25,0,-25]):
            L=T*(11.5 if abs(np.cos(a))>.5 else 9.5); q=[(x+np.cos(a)*L*t,yt-np.sin(a)*L*t+T*3.4*t*t*abs(np.cos(a))) for t in np.linspace(0,1,12)]; d.line(q,fill=(52,84,50),width=int(T*2.5),joint='curve'); d.line(q[:9],fill=(110,142,76),width=int(T*1.0),joint='curve')
        for u in(-1,1): d.ellipse((x+u*T*2.8-T*1.9,yt+T*1.6,x+u*T*2.8+T*1.9,yt+T*5.4),fill=(176,84,40),outline=DARK,width=4)
    src=np.asarray(im)/255.; e=edges(src); return src,e,T
def P_paul():
    """Paul as the mosaicists of Ravenna saw him (San Vitale, sixth century), relaid in our own stones; the last letters of his name beside the halo are painted out"""
    import cv2; T=15; W,H=124*T,156*T; b=11*T; im=border(W,H,b,RED,BLU,WHT,T=T); iw,ih,hb=W-2*b,H-2*b,17*T; p=np.asarray(Image.open(S/'paulr.jpg').convert('RGB')); h,w=p.shape[:2]
    m=np.zeros((h,w),'u1'); m[int(.40*h):int(.52*h),int(.692*w):int(.865*w)]=1; q=p.astype('f4'); l=(q.min(2)>120)&(m>0); l=nd.binary_dilation(l,iterations=5)&(m>0); p=cv2.inpaint(p,l.astype('u1')*255,9,cv2.INPAINT_TELEA)
    x0,x1=.17*w,.80*w; y0=.105*h; p=Image.fromarray(p).crop((int(x0),int(y0),int(x1),int(y0+(x1-x0)*(ih-hb)/iw))).resize((iw,ih-hb),Image.LANCZOS)
    a=np.asarray(p)/255.; l=a.mean(2,keepdims=True); a=np.clip((a-l)*.92+l*1.02,0,1); inn=Image.new('RGB',(iw,ih),tuple((CREAM*255).astype(int))); inn.paste(Image.fromarray((a*255).astype('u1')),(0,0)); d=ImageDraw.Draw(inn); d.rectangle((0,ih-hb-T//2,iw,ih-hb+T//2),fill=DARK); text(d,(iw/2,ih-hb/2+T*.4),'PAUL',int(hb*.66),DARK)
    im.paste(inn,(b,b)); src=np.asarray(im)/255.; e=edges(src); 
    for y in(b,H-b,H-b-hb): e[y-1:y+1,b:W-b]=1
    for x in(b,W-b): e[b:H-b,x-1:x+1]=1
    return src,e,T
PAN.update(men=P_men,map=P_map,law=P_law,field=P_field,paul=P_paul)
if __name__=='__main__':
    for k in sys.argv[2:] if sys.argv[1]=='matte' else []: PAN[k]() if k!='king' else P_king()
    for k in sys.argv[1:] if sys.argv[1]!='matte' else []: bake(k)
