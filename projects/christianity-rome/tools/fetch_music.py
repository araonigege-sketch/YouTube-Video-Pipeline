"""python -I tools/fetch_music.py : Kevin MacLeod tracks (incompetech.com, CC BY 4.0) -> media/music/*.mp3"""
import subprocess,urllib.parse,time
from pathlib import Path
M=Path(__file__).resolve().parents[1]/'media/music'; M.mkdir(parents=True,exist_ok=True)
T='Magistar|Heavy Heart|Mysterioso March|Myst|Opium|Virtutes Vocis|Silver Flame|Pride|On the Passing of Time|End of the Era|Crusade|Wounded|Juniper|Impending Boom|Rumination|Ignosi|String Impromptu Number 1|Eternal Hope'.split('|')
for t in T:
    f=M/f'{t}.mp3'
    if f.exists(): continue
    r=subprocess.run(['curl','-sS','-f','-m','60','-A','youtube-video-pipeline/1.0','-o',str(f)+'.part','https://incompetech.com/music/royalty-free/mp3-royaltyfree/'+urllib.parse.quote(t+'.mp3')],capture_output=True,text=True)
    if r.returncode: print('FAIL',t,r.stderr[-120:]); continue
    Path(str(f)+'.part').rename(f); time.sleep(.6)
