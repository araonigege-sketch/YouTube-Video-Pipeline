"""Transcribe the recordings (one CPU thread) and list spoken-vs-script differences. vo_check.py parts..."""
import sys,re,difflib,subprocess
import numpy as np
from pathlib import Path
from faster_whisper import WhisperModel
V=Path(__file__).resolve().parents[1]/'vo'; m=WhisperModel('small.en',device='cpu',compute_type='int8',cpu_threads=1)
n=lambda s:re.findall(r"[a-z0-9]+",s.lower().replace('’','').replace("'",''))
for p in sys.argv[1:]:
    s=re.sub(r'\[[^\]]*\]','',(V/f'raw/part{p}.txt').read_text()); (V/f'part{p}.txt').write_text(re.sub(r'[ \t]+',' ',s).strip()+'\n')
    pcm=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',str(V/f'raw/part{p}.mp3'),'-ar','16000','-ac','1','-f','f32le','-'],capture_output=True,check=True).stdout,'<f4')
    seg,_=m.transcribe(pcm,beam_size=1,vad_filter=False); seg=list(seg); h=' '.join(x.text for x in seg); (V/f'heard{p}.txt').write_text(h)
    a,b=n(s),n(h); print(f'== part {p}: script {len(a)} words, heard {len(b)}',flush=True)
    for t,i,j,k,l in difflib.SequenceMatcher(None,a,b,autojunk=False).get_opcodes():
        if t!='equal': print('  ',t,'|',' '.join(a[max(0,i-2):i]),'[',' '.join(a[i:j]),'] ->[',' '.join(b[k:l]),']',flush=True)
