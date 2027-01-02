"""Compare ElevenLabs' own character timings with Scribe's word timings. align_check.py <stem>... (reports drift > 0.15 s)"""
import sys,json,re,os,subprocess,difflib,unicodedata as U
n=lambda s:''.join(c for c in U.normalize('NFD',s.lower().translate(str.maketrans('ɛɾ','er'))) if c.isalnum() and not U.combining(c))
def scribe(st):
    f=st+'.stt.json'
    if not os.path.exists(f): subprocess.run(['curl','-sS','-H','xi-api-key: '+os.environ.get('ELEVENLABS_API_KEY','x'),'-F','model_id=scribe_v2','-F','language_code=en','-F','tag_audio_events=true','-F',f'file=@{st}.mp3','https://api.elevenlabs.io/v1/speech-to-text','-o',f])
    return [(n(w['text']),w['start'],w['end']) for w in json.load(open(f))['words'] if w['type']=='word']
def words(st):
    a=json.load(open(st+'.json'))['alignment']; t=''.join(c[0] if c else ' ' for c in a['characters']); b=re.sub(r'\[[^\]]*\]',lambda m:' '*len(m.group()),t)
    return [(n(m.group()),a['character_start_times_seconds'][m.start()],a['character_end_times_seconds'][m.end()-1]) for m in re.finditer(r'\S+',b)]
if __name__=='__main__':
    for st in sys.argv[1:]:
        A,B=words(st),scribe(st); d=[(A[i+k][0],round(A[i+k][1],2),round(A[i+k][1]-B[j+k][1],2)) for i,j,m in difflib.SequenceMatcher(None,[x[0] for x in A],[x[0] for x in B],autojunk=False).get_matching_blocks() for k in range(m)]
        bad=[x for x in d if abs(x[2])>.15]; print(st,'matched',len(d),'of',len(A),'max drift',max(abs(x[2]) for x in d),'bad',len(bad),bad[:6])
