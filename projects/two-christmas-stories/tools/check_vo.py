"""Spoken-vs-script differences from ElevenLabs Scribe (events tagged), long gaps, pace, loudness per part. check_vo.py <stem>..."""
import sys,re,json,difflib,subprocess,os,unicodedata as U
n=lambda s:re.findall(r"[a-z0-9]+",''.join(c for c in U.normalize('NFD',s.lower()) if not U.combining(c)).replace('’','').replace("'",''))
def one(st):
    f=st+'.stt.json'
    if not os.path.exists(f): subprocess.run(['curl','-sS','-H','xi-api-key: '+os.environ.get('ELEVENLABS_API_KEY','x'),'-F','model_id=scribe_v2','-F','language_code=en','-F','tag_audio_events=true','-F',f'file=@{st}.mp3','https://api.elevenlabs.io/v1/speech-to-text','-o',f])
    d=json.load(open(f)); W=[w for w in d['words'] if w['type']=='word']; ev=[(round(w['start'],1),w['text']) for w in d['words'] if w['type']=='audio_event']
    s=re.sub(r'\[[^\]]*\]','',open(st+'.txt').read()); a=n(s); b=[];t=[]
    for w in W:
        for x in n(w['text']): b.append(x); t.append(w['start'])
    o=[f"== {st}: script {len(a)} heard {len(b)}  pace {len(a)/W[-1]['end']*60:.0f} wpm  events {ev}"]
    for op,i,j,k,l in difflib.SequenceMatcher(None,a,b,autojunk=False).get_opcodes():
        if op!='equal' and ''.join(a[i:j])!=''.join(b[k:l]): o.append(f"   {t[min(k,len(t)-1)]:6.1f}s {' '.join(a[max(0,i-2):i])} [{' '.join(a[i:j])}] -> [{' '.join(b[k:l])}]")
    g=[(round(p['end'],1),round(q['start']-p['end'],2),p['text']+' … '+q['text']) for p,q in zip(W,W[1:]) if q['start']-p['end']>1.6]; o.append(f"   gaps>1.6s {g}")
    r=subprocess.run(['ffmpeg','-hide_banner','-i',st+'.mp3','-af','ebur128','-f','null','-'],capture_output=True,text=True).stderr; o.append('   '+' '.join(re.findall(r'(?:I|LRA):\s+[-\d.]+ L\w+',r)[-2:])); return '\n'.join(o)
if __name__=='__main__':
    from concurrent.futures import ThreadPoolExecutor
    with ThreadPoolExecutor(4) as e:
        for x in e.map(one,sys.argv[1:]): print(x)
