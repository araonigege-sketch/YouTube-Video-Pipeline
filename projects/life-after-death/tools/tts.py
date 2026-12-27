"""Eleven v4 narration with timestamps. tts.py <in.txt> <out stem>  (voice id from $VOICE_FILE, key from env or proxy)"""
import sys,os,json,base64,urllib.request
def say(text,stem,stability=.45,seed=None,lang=None):
    vid=open(os.environ.get('VOICE_FILE','/tmp/claude-0/s/573285870143/scratchpad/olumide.id')).read().strip()
    b={'text':text,'model_id':'eleven_v4','voice_settings':{'stability':stability}}
    if seed is not None: b['seed']=seed
    if lang: b['language_code']=lang
    r=urllib.request.Request(f'https://api.elevenlabs.io/v1/text-to-speech/{vid}/with-timestamps?output_format=mp3_44100_192',json.dumps(b).encode(),{'xi-api-key':os.environ.get('ELEVENLABS_API_KEY','x'),'Content-Type':'application/json'})
    try: R=urllib.request.urlopen(r,timeout=300)
    except urllib.error.HTTPError as e: print(stem,e.code,e.read()[:400]); return False
    d=json.load(R); open(stem+'.mp3','wb').write(base64.b64decode(d.pop('audio_base64'))); json.dump(d,open(stem+'.json','w')); open(stem+'.txt','w').write(text)
    print(stem,'cost',R.headers.get('character-cost') or R.headers.get('x-character-count'),'secs',round(d['alignment']['character_end_times_seconds'][-1],1)); return True
if __name__=='__main__': say(open(sys.argv[1]).read(),sys.argv[2],seed=int(sys.argv[3]) if len(sys.argv)>3 else None,lang=sys.argv[4] if len(sys.argv)>4 else None)
