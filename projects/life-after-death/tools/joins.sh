#!/bin/bash
# transcribe the finished narration end to end (events tagged) and list anything that is not in the script
cd "$(dirname "$0")/.."; mkdir -p vo/chk; rm -f vo/chk/final.*; ffmpeg -v error -y -i vo/narration.wav -b:a 96k vo/chk/final.mp3; python3 - <<'P'
import json,sys,difflib; sys.path.insert(0,'tools'); from align_check import n,scribe
B=scribe('vo/chk/final'); W=[w for p in json.load(open('film/words.json'))['parts'] for w in p if n(w[0])]; A=[n(w[0]) for w in W]; m=difflib.SequenceMatcher(None,A,[b[0] for b in B],autojunk=False)
fix=str.maketrans('',''); sp=lambda s:s.replace('ise','ize').replace('ised','ized').replace('our','or').replace('archaeo','archeo').replace('centre','center').replace('worshipp','worship').replace('ractis','ractic')
for o,i,j,k,l in m.get_opcodes():
    a,b=''.join(A[i:j]),''.join(x[0] for x in B[k:l])
    if o!='equal' and sp(a)!=sp(b) and not any(c.isdigit() for c in b): print(o,a,'->',b,'@',B[min(k,len(B)-1)][1])
d=[abs(W[i+q][1]-B[j+q][1]) for i,j,c in m.get_matching_blocks() for q in range(c)]; print('words',len(A),'timing error max',round(max(d),2))
print('events',[(w['text'],w['start']) for w in json.load(open('vo/chk/final.stt.json'))['words'] if w['type']=='audio_event'])
P
