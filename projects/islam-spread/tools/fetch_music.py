"""python -I tools/fetch_music.py : Kevin MacLeod tracks (incompetech.com, CC BY 4.0) -> media/music/*.mp3"""
import subprocess,urllib.parse,time
from pathlib import Path
M=Path(__file__).resolve().parents[1]/'media/music'; M.mkdir(parents=True,exist_ok=True)
T='Arid Foothills|Lost Frontier|Echoes of Time|Moorland|Tikopia|Eastern Thought|Ibn Al-Noor|Jalandhar|Master of the Feast|Desert of Lost Souls|Unanswered Questions|Procession of the King|Virtutes Vocis|Ancient Rite|Cambodian Odyssey|Djampang|Monkoto|Kumasi Groove|Song of the Volga Boatmen|Shores of Avalon|Prelude No. 2|Thatched Villagers|Lightless Dawn|Dark Times|Long Note Three|Long Note Two|Ghost Processional|Stoneworld Battle|Impact Lento|The Descent|Clash Defiant|Achaidh Cheide|Mourning Song|Memory Lane|Finding Movement|Reawakening|Truth in the Stones|Sunday Dub|Gagool|Asian Drums|Vadodara Chill Mix|Ossuary 6 - Air|Dreamer|Soaring|Pamgaea|Folk Round|Heavy Heart|Oppressive Gloom|Celtic Impulse|Willow and the Light|Peace of Mind|Kalimba Relaxation Music|Expeditionary|Simplex|Final Count|Lamentation|Ibn al-Noor|Zanzibar'.split('|')
for t in T:
    f=M/f'{t}.mp3'
    if f.exists(): continue
    r=subprocess.run(['curl','-sS','-f','-m','60','-A','youtube-video-pipeline/1.0','-o',str(f)+'.part','https://incompetech.com/music/royalty-free/mp3-royaltyfree/'+urllib.parse.quote(t+'.mp3')],capture_output=True,text=True)
    if r.returncode: print('FAIL',t,r.stderr[-120:]); continue
    Path(str(f)+'.part').rename(f); time.sleep(.6)
