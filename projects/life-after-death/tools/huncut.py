"""Hunefer's papyrus for the opening: the page itself and three figures cut out of it like paper (outlines given in 1920-px picture coordinates)."""
from PIL import Image,ImageDraw,ImageFilter,ImageEnhance
from pathlib import Path
R=Path(__file__).resolve().parents[1]; b=Path('/tmp/claude-0/s/573285870143/scratchpad/hunL.jpg')
im=Image.open(R/'media/art2/hun.jpg').convert('RGB')
try:
    q=Image.open(b).convert('RGB'); im=q if q.width>1920 else im
except Exception: pass
k=im.width/1920; im.save(R/'film/img/hunefer.jpg',quality=94); print(im.size)
P=dict(pair=[(60,398),(74,380),(106,379),(126,398),(132,425),(127,442),(145,458),(160,470),(168,440),(180,405),(205,390),(210,366),(218,358),(226,362),(238,385),(262,392),(278,402),(272,413),(248,419),(246,432),(270,445),(286,458),(290,490),(304,556),(318,566),(326,590),(322,608),(308,614),(298,585),(280,535),(272,505),(268,545),(272,600),(268,635),(264,700),(290,732),(334,748),(332,762),(28,762),(32,720),(32,690),(48,612),(44,592),(28,585),(22,540),(24,520),(13,482),(28,455),(58,442),(54,420)],
 ammit=[(580,592),(606,566),(640,563),(674,563),(680,577),(672,592),(646,603),(656,622),(684,648),(708,664),(724,692),(728,735),(722,762),(570,762),(568,748),(588,732),(590,690),(574,640),(575,612)],
 thoth=[(788,383),(814,381),(824,394),(834,384),(854,377),(860,390),(842,420),(866,424),(886,416),(890,394),(898,373),(930,367),(958,377),(970,420),(970,467),(954,484),(944,520),(949,600),(972,740),(972,756),(890,762),(796,762),(794,748),(836,700),(858,622),(854,560),(876,530),(864,484),(838,504),(822,484),(831,453),(791,448)])
for n,p in P.items():
    s=3; xs=[a for a,_ in p]; ys=[c for _,c in p]; x0,y0,x1,y1=min(xs)-4,min(ys)-4,max(xs)+4,max(ys)+4; c=im.crop([round(v*k) for v in(x0,y0,x1,y1)]); c=c.resize((c.width*2,c.height*2),Image.LANCZOS).filter(ImageFilter.UnsharpMask(2,60,2)); m=Image.new('L',(c.width,c.height),0); ImageDraw.Draw(m).polygon([((a-x0)*k*2,(q-y0)*k*2) for a,q in p],fill=255); m=m.filter(ImageFilter.GaussianBlur(5)).point(lambda v:255 if v>140 else 0 if v<110 else (v-110)*8); c.putalpha(m); c.save(R/f'film/img/hk_{n}.png'); print(n,c.size)
