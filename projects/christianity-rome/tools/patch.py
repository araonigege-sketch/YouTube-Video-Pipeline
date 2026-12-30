"""python3 tools/patch.py <segment> <t0-t1> [<t0-t1> ...] : re-renders only those times (global seconds) and splices them into renders/seg/<segment>.mp4 without re-encoding the rest. Cuts sit on the segment's own keyframes."""
import sys,subprocess as sp,os,json,shutil
from pathlib import Path
os.chdir(Path(__file__).resolve().parents[1]); s=int(sys.argv[1]); P=1285; src=f'renders/seg/{s}.mp4'; w=Path(f'renders/patch/{s}'); shutil.rmtree(w,ignore_errors=True); w.mkdir(parents=True)
def frames(f): return [l.split(',') for l in sp.run(['ffprobe','-v','error','-select_streams','v','-show_entries','packet=pts_time,flags','-of','csv=p=0',f],capture_output=True,text=True,check=True).stdout.split()]
pk=sorted((round(float(t)*30),'K' in fl) for t,fl,*_ in frames(src)); n=len(pk); base=pk[0][0]; K=[i-base for i,k in pk if k]+[n]
R=[]
for r in sys.argv[2:]:
    a,b=map(float,r.split('-')); a=max(0,int(a*30)-1-s*P); b=min(n,int(b*30)+2-s*P)
    if a>=b: continue
    a=max(k for k in K if k<=a); b=min(k for k in K if k>=b); R.append([a,b])
R.sort(); M=[]
for a,b in R:
    if M and a<=M[-1][1]: M[-1][1]=max(b,M[-1][1])
    else: M.append([a,b])
parts=[]; p=0
def keep(a,b):
    if b<=a: return
    f=w/f'k{a}.mp4'; sp.run(['ffmpeg','-v','error','-y','-ss',f'{a/30+.001:.4f}' if a else '0','-i',src,'-frames:v',str(b-a),'-c','copy','-avoid_negative_ts','make_zero',str(f)],check=True); assert len(frames(str(f)))==b-a,(a,b,len(frames(str(f)))); parts.append(f)
for a,b in M:
    keep(p,a); f=w/f'n{a}.mp4'; sp.run(['node','tools/render.mjs',str(s*P+a),str(s*P+b-1),str(f)],check=True,stdout=sp.DEVNULL); assert len(frames(str(f)))==b-a; parts.append(f); p=b
keep(p,n); (w/'l.txt').write_text(''.join(f"file '{f.name}'\n" for f in parts)); out=w/'out.mp4'
sp.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',str(w/'l.txt'),'-c','copy',str(out)],check=True); assert len(frames(str(out)))==n; os.replace(out,src); print('seg',s,'patched',M,'new frames',sum(b-a for a,b in M),'of',n)
