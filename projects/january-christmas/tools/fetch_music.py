"""python -I tools/fetch_music.py : Kevin MacLeod tracks (incompetech.com, CC BY 4.0) -> media/music/*.mp3"""
import subprocess,urllib.parse,time
from pathlib import Path
M=Path(__file__).resolve().parents[1]/'media/music'; M.mkdir(parents=True,exist_ok=True)
T='Frost Waltz|Dance of the Sugar Plum Fairy|Wish Background|Snow Drop|Moonlight Hall|Fairytale Waltz|Perspectives|Court of the Queen|Thinking Music|Despair and Triumph|Folk Round|Peaceful Desolation|Constance|Skye Cuillin|Clean Soul|Reaching Out|Windswept|Interloper|Evening of Chaos|Bittersweet Waltz|Agnus Dei X|Almost in F|Dreamy Flashback|Sovereign Quarter|Colorless Aura|Relent|Prelude and Action|Ghost Story|Private Reflection|Lightless Dawn|Promising Relationship|Danse Macabre|Celtic Impulse|Canon in D Major|Avec Soin|Parisian|Ave Marimba|God Rest Ye Merry Gentlemen|Oh Holy Night|What Child Is This|Greensleeves|Pippin the Hunchback|Simple Duet|Sonatina in C Minor|Trio for Piano Violin and Viola|Bummin on Tremelo|Gymnopedie No 1|Long Stroll|Leaving Home|Aftermath|Mechanolith|Clockworks|Deliberate Thought|Investigations|Easy Lemon|Scheming Weasel'.split('|')
for t in T:
    f=M/f'{t}.mp3'
    if f.exists(): continue
    r=subprocess.run(['curl','-sS','-f','-m','60','-A','youtube-video-pipeline/1.0','-o',str(f)+'.part','https://incompetech.com/music/royalty-free/mp3-royaltyfree/'+urllib.parse.quote(t+'.mp3')],capture_output=True,text=True)
    if r.returncode: print('FAIL',t,r.stderr[-120:]); continue
    Path(str(f)+'.part').rename(f); time.sleep(.6)
