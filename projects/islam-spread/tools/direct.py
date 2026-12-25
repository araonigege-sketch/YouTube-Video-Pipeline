"""Script + direction tags -> vo/raw/partN.in. The words come only from script.md; this file adds tags.
Every direction is full voiced: never leaning in, reflective, hushed, quiet, gentle, intimate (episode 2: those became whispers)."""
import re,os
P=[x.strip() for x in open(os.path.dirname(os.path.abspath(__file__))+'/../script.md').read().split('\n')[1:] if x.strip()]
F=', full clear voice'
T={0:'storytelling, confident'+F,1:'building, vivid'+F,3:'pointed'+F,5:'clear, investigative'+F,6:'pointed'+F,7:'intrigued'+F,9:'curious, building'+F,11:'inviting'+F,12:'pointed'+F,
13:'storytelling, clear'+F,14:'storytelling, engaged'+F,15:'clear, explanatory'+F,17:'storytelling'+F,18:'clear, informative'+F,
20:'dramatic'+F,21:'storytelling, clear'+F,22:'building'+F,23:'vivid, urgent'+F,24:'serious, clear'+F,25:'lively, conversational'+F,27:'dramatic'+F,28:'storytelling, driving'+F,30:'resonant'+F,
31:'curious, engaging'+F,33:'intrigued'+F,34:'clear, explanatory'+F,36:'balanced'+F,37:'respectful, warm'+F,38:'measured, sincere'+F,39:'inviting, clear'+F,41:'curious'+F,42:'clear, explanatory'+F,45:'storytelling, serious'+F,47:'direct, sincere'+F,48:'convincing'+F,
49:'intrigued'+F,51:'amused, pointed'+F,52:'fascinated, clear'+F,54:'engaged'+F,57:'curious'+F,58:'warm, convincing'+F,60:'inviting'+F,62:'fascinated, storytelling'+F,64:'pointed'+F,
66:'clear, explanatory'+F,69:'balanced, clear'+F,73:'direct'+F,76:'respectful, clear'+F,78:'intrigued'+F,79:'storytelling, clear'+F,81:'pointed'+F,83:'engaged'+F,
86:'inviting, brisk'+F,89:'lively'+F,90:'clear, explanatory'+F,94:'amused, conversational'+F,95:'clear, informative'+F,
97:'curious, engaging'+F,99:'storytelling, fascinated'+F,102:'engaged'+F,104:'clear, explanatory'+F,107:'clear, informative'+F,110:'balanced'+F,111:'convincing'+F,113:'warm, storytelling'+F,
116:'intrigued'+F,117:'pointed, conversational'+F,121:'inviting, warm'+F,123:'engaged'+F,124:'reading scripture aloud, resonant',125:'fascinated'+F,127:'respectful, warm'+F,130:'storytelling, warm'+F,132:'clear, respectful'+F,134:'balanced, sincere'+F,137:'warm, confident'+F,
138:'conversational, direct'+F,140:'fair-minded, clear'+F,143:'serious, storytelling'+F,147:'turning, pointed'+F,150:'intrigued'+F,153:'pointed'+F,156:'curious, building'+F,157:'amused, pointed'+F,158:'storytelling, clear'+F,162:'balanced'+F,164:'convincing'+F,
165:'inviting, bright'+F,168:'storytelling, vivid'+F,172:'clear, storytelling'+F,175:'convincing'+F,179:'lively'+F,
181:'storytelling, warm'+F,184:'clear, explanatory'+F,186:'storytelling, grand'+F,188:'pointed'+F,190:'serious, clear'+F,193:'warm, storytelling'+F,194:'resonant'+F,
196:'inviting'+F,199:'building'+F,202:'convincing'+F,204:'intrigued, building'+F,205:'dramatic, serious'+F,209:'pointed, surprised'+F,212:'clear, balanced'+F,216:'building, resonant'+F,220:'confident, resonant'+F,
224:'curious, conversational'+F,225:'clear, informative'+F,229:'explanatory, clear'+F,233:'engaging, confident'+F,237:'pointed'+F,240:'serious'+F,242:'storytelling, clear'+F,243:'convincing'+F,246:'balanced, sincere'+F,248:'storytelling, resonant'+F,251:'resonant'+F,253:'confident, resonant'+F,255:'warm, friendly'+F}
I={256:[('Thanks for','friendly'+F)]}
PARTS=[(0,12),(13,19),(20,30),(31,48),(49,65),(66,85),(86,96),(97,115),(116,137),(138,164),(165,180),(181,195),(196,223),(224,256)]
def para(i):
    s=P[i]
    for a,t in I.get(i,[]):
        assert s.count(a)==1,(i,a,s.count(a)); s=s.replace(a,f'[{t}] '+a)
    return (f'[{T[i]}] ' if i in T else '')+s
if __name__=='__main__':
    assert PARTS[0][0]==0 and PARTS[-1][1]==len(P)-1 and all(a[1]+1==b[0] for a,b in zip(PARTS,PARTS[1:])) and all(a in T for a,_ in PARTS); n=0
    for k,(a,b) in enumerate(PARTS,1):
        t='\n\n'.join(para(i) for i in range(a,b+1)); c=re.sub(r'\[[^\]]*\] ?','',t); assert c=='\n\n'.join(P[a:b+1]); open(f'vo/raw/part{k}.in','w').write(t); n+=len(t); print(k,len(t))
    print('total',n)
