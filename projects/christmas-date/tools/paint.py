"""Ink layers -> hand-coloured parchment pages (page_*.jpg), gold-leaf masks (gold_*.jpg), cut-out figures (cut_*.png)."""
import numpy as np
from pathlib import Path
from PIL import Image,ImageDraw,ImageFilter
from scipy import ndimage as nd
from skimage.segmentation import watershed
R=Path(__file__).resolve().parents[1]; O=R/'film/img'; B=R/'build'; B.mkdir(exist_ok=True); W,H=1200,1540; rng=np.random.default_rng(3)
def fbm(w,h,s=6,o=5):
    a=np.zeros((h,w)); 
    for i in range(o):
        n=s*2**i; g=Image.fromarray(rng.random((max(2,n*h//w)+1,n+1)).astype('float32')).resize((w,h),Image.BICUBIC); a+=np.asarray(g)/2**i
    return (a-a.min())/(a.max()-a.min())
def parch(w,h):
    f=fbm(w,h); g=fbm(w,h,40,3); y,x=np.mgrid[0:h,0:w]; e=np.minimum(np.minimum(x,w-x)/w,np.minimum(y,h-y)/h*h/w); e=np.clip(e/.09,0,1)**.6
    c=np.array([232,214,176.])*(0.86+.16*f+.05*(g-.5))[...,None]; b=np.array([150,112,66.])
    k=((1-e)*(.35+.5*f))[...,None]; c=c*(1-k)+b*k; c+=rng.normal(0,2.4,(h,w,1)); return np.clip(c,0,255)
P=parch(W,H); Image.fromarray(P.astype('uint8')).save(O/'parch.jpg',quality=93)
RED,BLU,GRN,PUR,OCH,FLE,GLD=(178,52,38),(38,70,120),(86,112,70),(112,48,84),(206,150,70),(226,178,140),(214,160,52)
def E(cx,cy,r,ry=None): return ('e',cx,cy,r,ry or r*W/H)
def R(a,b,c,d): return ('p',[(a,b),(c,b),(c,d),(a,d)])
def arch(cx,cy,r0,r1): return ('a',cx,cy,r0,r1)
def pg(*p): return ('p',list(p))
SOLP=pg((.36,.19),(.40,.20),(.455,.265),(.49,.235),(.48,.165),(.515,.145),(.55,.165),(.55,.22),(.60,.21),(.645,.235),(.635,.285),(.60,.32),(.645,.44),(.62,.49),(.59,.53),(.47,.53),(.37,.47),(.37,.41),(.42,.31),(.385,.255))
DECP=pg((.23,.485),(.36,.455),(.41,.40),(.47,.395),(.465,.33),(.50,.305),(.57,.305),(.61,.34),(.60,.39),(.68,.42),(.75,.52),(.75,.545),(.62,.53),(.60,.60),(.66,.69),(.62,.72),(.62,.84),(.52,.87),(.45,.86),(.51,.80),(.45,.68),(.48,.58),(.43,.51),(.24,.51))
WASH={
'ded':([(FLE,pg((.08,.37),(.20,.37),(.24,.60),(.36,.83),(.10,.86),(.05,.6))),(FLE,pg((.76,.37),(.90,.37),(.88,.62),(.88,.86),(.52,.87),(.62,.6))),(BLU,pg((.02,.38),(.08,.40),(.09,.58),(.02,.58))),(BLU,pg((.9,.38),(.97,.44),(.95,.58),(.89,.56))),(RED,pg((.02,.60),(.09,.6),(.08,.74),(.02,.7))),(RED,pg((.79,.45),(.9,.45),(.92,.72),(.86,.72))),((236,222,190),R(.255,.43,.715,.60))],[E(.42,.24,.18)]),
'roma':([(RED,pg((.04,.06),(.27,.06),(.2,.38),(.06,.5))),(RED,pg((.66,.06),(.93,.06),(.93,.8),(.80,.4))),(PUR,pg((.38,.33),(.66,.31),(.70,.55),(.68,.82),(.36,.8),(.26,.58))),(FLE,pg((.46,.22),(.57,.22),(.57,.32),(.48,.32))),(FLE,pg((.1,.62),(.26,.64),(.3,.88),(.14,.88))),(OCH,R(.29,.8,.68,.88))],[E(.27,.43,.075),pg((.42,.14),(.62,.14),(.62,.26),(.44,.26)),R(.29,.32,.40,.38),R(.62,.31,.72,.40)]),
'const':([(BLU,pg((.40,.30),(.64,.28),(.66,.9),(.40,.9),(.36,.5))),(OCH,pg((.38,.4),(.6,.42),(.56,.6),(.44,.66))),(FLE,pg((.13,.12),(.4,.12),(.4,.22),(.13,.22))),(FLE,pg((.58,.12),(.87,.16),(.85,.26),(.6,.22))),(FLE,pg((.12,.5),(.24,.5),(.26,.9),(.1,.9))),(FLE,pg((.75,.58),(.9,.58),(.9,.9),(.75,.9))),(FLE,pg((.44,.2),(.54,.2),(.53,.3),(.46,.3)))],[E(.195,.33,.085),E(.505,.15,.075)]),
'sol':([(BLU,pg((.345,.24),(.37,.17),(.43,.12),(.52,.10),(.61,.12),(.67,.17),(.69,.24),(.69,.53),(.345,.53))),(RED,SOLP),(FLE,pg((.485,.165),(.55,.165),(.545,.22),(.49,.22))),(FLE,pg((.335,.19),(.39,.19),(.41,.25),(.38,.26))),(RED,R(.11,.24,.165,.65)),(RED,R(.86,.24,.915,.65)),(GRN,R(.17,.55,.85,.65)),(OCH,R(.08,.68,.19,.92)),(OCH,R(.81,.68,.93,.92))],[arch(.52,.255,.19,.275),E(.605,.255,.052),E(.158,.148,.10),E(.875,.14,.10),pg((.475,.14),(.555,.14),(.55,.175),(.48,.175)),R(.08,.525,.93,.555),R(.08,.645,.93,.67),R(.04,.925,.93,.945)]),
'luna':([(BLU,pg((.33,.24),(.38,.14),(.52,.08),(.65,.14),(.68,.24),(.68,.51),(.33,.51))),((205,205,215),pg((.46,.14),(.6,.13),(.63,.5),(.47,.5))),(BLU,R(.12,.23,.17,.64)),(BLU,R(.86,.23,.92,.64)),(GRN,R(.17,.55,.85,.64))],[arch(.5,.25,.19,.275),E(.158,.13,.095),E(.87,.12,.095),R(.08,.505,.93,.535),R(.08,.635,.93,.655)]),
'feb':([(PUR,pg((.38,.36),(.5,.3),(.56,.44),(.66,.55),(.66,.89),(.28,.89),(.34,.6))),(BLU,pg((.17,.32),(.3,.3),(.22,.5),(.2,.88),(.14,.6))),(GRN,pg((.7,.64),(.8,.64),(.82,.9),(.7,.88))),(RED,R(.07,.28,.115,.91)),(RED,R(.82,.28,.87,.91))],[('q',[(.05,.24),(.44,.05),(.82,.24)],),R(.05,.905,.9,.935)]),
'nov':([(OCH,pg((.38,.42),(.55,.4),(.58,.55),(.52,.88),(.38,.88),(.36,.6))),(RED,R(.03,.28,.085,.91)),(RED,R(.8,.28,.86,.91)),(GRN,pg((.1,.3),(.33,.3),(.3,.7),(.1,.7))),(FLE,E(.47,.36,.05))],[('q',[(.03,.24),(.42,.06),(.84,.24)]),R(.03,.905,.88,.935)]),
'dec':([(RED,pg((.40,.44),(.47,.40),(.60,.39),(.68,.44),(.62,.52),(.42,.52))),(BLU,pg((.46,.52),(.61,.52),(.65,.69),(.45,.69))),(FLE,pg((.49,.31),(.58,.31),(.58,.40),(.5,.4))),(OCH,pg((.17,.55),(.43,.55),(.46,.86),(.17,.86))),(RED,R(.09,.27,.145,.91)),(RED,R(.835,.27,.885,.91)),(GRN,pg((.21,.28),(.35,.28),(.35,.43),(.21,.43))),((235,120,30),pg((.62,.27),(.75,.29),(.75,.36),(.68,.36)))],[('q',[(.08,.24),(.47,.05),(.89,.24)]),R(.05,.905,.93,.935),pg((.69,.35),(.755,.35),(.80,.85),(.77,.85))]),
'oct':([(RED,R(.06,.23,.12,.93)),(RED,R(.77,.23,.83,.93)),(BLU,E(.71,.72,.10))],[arch(.45,.23,.0,.25),E(.21,.09,.07),E(.7,.09,.07),R(.06,.225,.84,.255),R(.06,.925,.85,.96)]),
'emp':([(PUR,pg((.40,.42),(.58,.42),(.68,.6),(.62,.82),(.36,.78),(.34,.55),(.25,.5))),(RED,pg((.17,.28),(.43,.28),(.25,.42),(.17,.6))),(RED,pg((.58,.28),(.84,.28),(.84,.6),(.72,.4))),(BLU,R(.095,.28,.145,.93)),(BLU,R(.855,.28,.905,.93)),(FLE,E(.50,.37,.035))],[E(.5,.375,.085),('q',[(.05,.24),(.48,.06),(.92,.24)]),R(.06,.915,.93,.955),E(.185,.10,.08),E(.82,.10,.08)]),
'nat':([(BLU,pg((.42,.50),(.52,.46),(.58,.58),(.62,.72),(.72,.88),(.34,.9),(.32,.82),(.44,.66))),(RED,pg((.56,.40),(.68,.36),(.78,.5),(.74,.56),(.68,.72),(.60,.7))),(FLE,pg((.48,.48),(.55,.48),(.54,.55),(.49,.55))),(FLE,pg((.62,.34),(.7,.34),(.7,.42),(.63,.42))),((170,140,100),pg((.64,.58),(.83,.52),(.86,.86),(.7,.8))),((190,200,205),pg((.28,.3),(.45,.18),(.6,.18),(.72,.3),(.6,.4),(.4,.46),(.28,.44)))],[E(.52,.50,.07),E(.66,.37,.06),E(.62,.825,.06)]),
}
def mask(s,blur):
    im=Image.new('L',(W,H)); d=ImageDraw.Draw(im); k=s[0]
    if k in 'pq': d.polygon([(a*W,b*H) for a,b in s[1]],fill=255)
    if k=='e': _,x,y,r,ry=s; d.ellipse(((x-r)*W,(y-ry)*H,(x+r)*W,(y+ry)*H),fill=255)
    if k=='a':
        _,x,y,a,b=s; d.pieslice((x*W-b*W,y*H-b*W,x*W+b*W,y*H+b*W),180,360,fill=255); d.ellipse((x*W-a*W,y*H-a*W,x*W+a*W,y*H+a*W),fill=0)
        im.paste(0,(0,int(y*H),W,H))
    return np.asarray(im.filter(ImageFilter.GaussianBlur(blur)),float)/255
wn=fbm(W,H,9,5)
def snap(poly,ink):
    # colour stops at the nearest ink line instead of the hand-placed polygon edge
    m=mask(poly,1)>.5; lvl=np.clip(ink,0,1)+.25*nd.gaussian_filter(ink,3)
    r=16 if m.sum()>40000 else 7
    inn=nd.binary_erosion(m,iterations=r); out=~nd.binary_dilation(m,iterations=r)
    if inn.sum()<50: return nd.gaussian_filter(m.astype(float),2)
    w=watershed(lvl,inn*1+out*2)==1; w=nd.binary_opening(w,iterations=2)
    return nd.gaussian_filter(w.astype(float),1.6)
for k,(ws,gs) in WASH.items():
    ink=np.asarray(Image.open(O/f'ink_{k}.png'),float)/255; lab,n=nd.label(ink>.35); sz=nd.sum(ink>.35,lab,range(n+1)); ink=np.where((sz[lab]<14)&(lab>0),0,ink) if k!='nat' else ink
    c=P.copy()
    for col,s in ws:
        q=mask(s,2) if k=='oct' else snap(s,ink); m=q*(.50+.42*wn); m+=np.clip(q-nd.gaussian_filter(q,12),0,1)*.35; m=np.clip(m,0,.92)[...,None]; c=c*(1-m)+(c/235*np.array(col,float)*1.12)*m
    g=np.zeros((H,W))
    for s in gs: g=np.maximum(g,mask(s,2.5) if s[0] in 'ae' else snap(s,ink))
    crack=np.clip((fbm(W,H,60,3)-.27)*9,0,1); g=g*crack; gl=(np.array(GLD,float)*(.80+.30*wn)[...,None]); c=c*(1-g[...,None]*.92)+gl*g[...,None]*.92
    i=np.clip(ink*(1.12 if k!='nat' else .95)*(.88+.2*wn),0,1)[...,None]; c=c*(1-i)+np.array([44,26,18.])*i
    Image.fromarray(np.clip(c,0,255).astype('uint8')).save(O/f'page_{k}.jpg',quality=92); Image.fromarray((np.clip(g*(1-ink),0,1)*255).astype('uint8')).save(O/f'gold_{k}.jpg',quality=88)
    for nm,poly in (('sol',SOLP),('dec',DECP)):
        if k==nm:
            m=snap(poly,ink)>.4; near=nd.binary_dilation(m,iterations=9); s=m|(near&nd.binary_closing(ink>.4,iterations=3)); s=nd.binary_fill_holes(nd.binary_opening(s,iterations=2)); b=nd.binary_dilation(s,iterations=9)
            c2=c if nm=='dec' else 255*np.clip(c/255*1.12,0,1)**np.array([.56,.86,.95]); cc=np.where(s[...,None],c2,np.array([240,229,204.])); al=np.asarray(Image.fromarray((b*255).astype('uint8')).filter(ImageFilter.GaussianBlur(1.2)))
            ys,xs=np.where(b); bb=(xs.min()-6,ys.min()-6,xs.max()+6,ys.max()+6); im=Image.fromarray(np.dstack([np.clip(cc,0,255),al]).astype('uint8')).crop(bb); im.save(O/f'cut_{nm}.png'); print(nm,im.size)
i=np.asarray(Image.open(O/'ink_oct.png'),float)/255
for nm,y0 in (('frame',.262),('frame2',.225)):
    j=i.copy(); j[int((y0+.012 if nm=='frame' else y0)*H):int(.918*H),int(.125*W):int(.783*W)]=0; j[:,int(.0*W):int(.055*W)]*=0
    o=np.asarray(Image.open(O/'page_oct.jpg'),float); a=P.copy(); ys,xs=slice(int((y0+.012 if nm=='frame' else y0)*H),int(.918*H)),slice(int(.125*W),int(.783*W)); o[ys,xs]=a[ys,xs]
    bx=slice(int(.775*W),int(.87*W)); o[int(.60*H):int(.84*H),bx]=o[int(.34*H):int(.34*H)+int(.84*H)-int(.60*H),bx]
    for xx in (.122,.783): o[ys,int(xx*W)-2:int(xx*W)+2]=(60,36,24)
    Image.fromarray(o.astype('uint8')).save(O/f'page_{nm}.jpg',quality=92)
S=Image.new('RGB',(6*330,2*430))
for i,k in enumerate(WASH): S.paste(Image.open(O/f'page_{k}.jpg').resize((325,417)),((i%6)*330,(i//6)*430))
q=Image.open(O/'cut_sol.png'); q.thumbnail((160,400)); S.paste(q,(5*330,430),q); q=Image.open(O/'cut_dec.png'); q.thumbnail((160,400)); S.paste(q,(5*330+165,430),q); S.save(B/'paint.jpg',quality=90)
