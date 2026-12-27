"""Script + direction tags -> vo/raw/partN.in. The words come only from script.md; this file adds tags.
Every direction is full voiced: never leaning in, reflective, hushed, quiet, gentle, intimate (episode 2: those became whispers)."""
import re,os
P=[x.strip() for x in open(os.path.dirname(os.path.abspath(__file__))+'/../script.md').read().split('\n')[1:] if x.strip()]
F=', full clear voice'
Y='native Yoruba speaker, Yoruba words with their true Yoruba tones, warm, storytelling'+F
T={0:'storytelling, confident'+F,2:'dramatic'+F,3:'storytelling, vivid'+F,4:'building, fascinated'+F,6:'resonant, deliberate'+F,8:'engaged'+F,9:'clear, informative'+F,13:'intrigued'+F,14:'building, pointed'+F,15:'inviting'+F,
16:'storytelling, inviting'+F,19:'fascinated'+F,20:'storytelling, clear'+F,23:'curious'+F,25:'engaging'+F,26:'storytelling, vivid'+F,29:'clear, explanatory'+F,31:'convincing'+F,33:'building'+F,
35:'storytelling, confident'+F,38:'vivid, clear'+F,41:'dramatic'+F,42:'pointed'+F,45:'storytelling, serious'+F,48:'resonant'+F,49:'storytelling, clear'+F,52:'clear, informative'+F,54:'reading scripture aloud, resonant',55:'storytelling'+F,56:'pointed'+F,57:'curious, building'+F,58:'amused, pointed'+F,59:'balanced'+F,
60:'intrigued'+F,63:'clear, explanatory'+F,65:'storytelling, warm'+F,68:'amused, intrigued'+F,71:'curious'+F,72:'storytelling, fascinated'+F,75:'clear, explanatory'+F,77:'engaged'+F,80:'pointed'+F,83:'convincing, resonant'+F,85:'inviting, sincere'+F,
87:'engaging, building'+F,88:'storytelling'+F,91:'serious, clear'+F,94:'storytelling, vivid'+F,96:'resonant'+F,98:'clear, storytelling'+F,99:'reading scripture aloud, resonant',100:'serious, clear'+F,103:'curious'+F,105:'clear, informative'+F,
108:'confident, clear'+F,110:'engaged'+F,111:'reading scripture aloud, resonant',112:'convincing'+F,113:'respectful, clear'+F,114:'engaged'+F,117:'warm, sincere'+F,118:'direct, sincere'+F,121:'turning, pointed'+F,123:'warm'+F,
124:Y,127:Y,129:Y,132:Y,136:'storytelling, bright'+F,138:'balanced, clear'+F,140:'engaged, warm'+F,143:'intrigued'+F,144:'sincere, resonant'+F,
146:'inviting'+F,148:'inviting, playful'+F,149:'vivid, storytelling'+F,151:'intrigued'+F,154:'clear, informative'+F,157:'storytelling, amused'+F,160:'clear, explanatory'+F,163:'engaged'+F,165:'conversational'+F,
166:'turning, pointed'+F,168:'clear'+F,170:'pointed'+F,173:'storytelling, clear'+F,176:'intrigued'+F,179:'fair-minded, clear'+F,182:'balanced'+F,
184:'building'+F,185:'dramatic'+F,186:'clear, storytelling'+F,188:'engaged'+F,191:'warm, clear'+F,193:'storytelling, intrigued'+F,195:'turning, pointed'+F,198:'balanced, clear'+F,201:'convincing'+F,
203:'warm, clear'+F,204:'sincere, resonant'+F,205:'storytelling'+F,206:'warm, storytelling'+F,209:'storytelling, clear'+F,213:'clear, informative'+F,216:'balanced, sincere'+F,220:'clear, reassuring'+F,222:'sincere, convincing'+F,225:'intrigued'+F,
226:'curious, engaging'+F,228:'vivid'+F,230:'clear, informative'+F,237:'pointed'+F,239:'balanced, clear'+F,241:'serious, clear'+F,243:'fair-minded, sincere'+F,
246:'conversational, engaged'+F,250:'storytelling'+F,252:'clear, warm'+F,254:'confident'+F,256:'building, intrigued'+F,257:'sincere, resonant'+F,259:'reading scripture aloud, resonant',260:'respectful, clear'+F,265:'balanced, clear'+F,
269:'engaged, building'+F,272:'storytelling, resonant'+F,277:'pointed, clear'+F,279:'convincing'+F,282:'direct, confident'+F,285:'resonant'+F,287:'sincere, direct'+F,288:'warm, friendly'+F}
I={290:[('Thanks for','friendly'+F)]}
PARTS=[(0,15),(16,34),(35,59),(60,86),(87,107),(108,123),(124,145),(146,165),(166,183),(184,202),(203,225),(226,245),(246,268),(269,290)]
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
