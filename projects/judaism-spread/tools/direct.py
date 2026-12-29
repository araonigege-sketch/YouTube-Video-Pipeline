"""Script + direction tags -> vo/raw/partN.in. The words come only from script.md; this file adds tags.
Every direction is full voiced: never leaning in, reflective, hushed, quiet, gentle, intimate (episode 2: those became whispers)."""
import re,os
P=[x.strip() for x in open(os.path.dirname(os.path.abspath(__file__))+'/../script.md').read().split('\n')[1:] if x.strip()]
F=', full clear voice'; Q='reading scripture aloud, resonant'
T={0:'storytelling, intrigued'+F,2:'storytelling, vivid'+F,3:'intrigued'+F,4:'amused, engaged'+F,5:'storytelling, vivid'+F,6:'amused, warm'+F,7:'building'+F,8:'confident, clear'+F,9:'clear, informative'+F,10:'curious, building'+F,11:'inviting, playful'+F,
12:'inviting'+F,13:'engaging'+F,14:'clear, friendly'+F,16:'curious'+F,18:'clear, explanatory'+F,20:'sincere, clear'+F,21:'clear, informative'+F,22:'pointed'+F,23:'balanced, clear'+F,
24:'turning, intrigued'+F,25:'engaging'+F,27:'storytelling, resonant'+F,29:'building'+F,30:'conversational, warm'+F,32:'clear, explanatory'+F,
33:'intrigued'+F,34:'storytelling, vivid'+F,36:'dramatic, warm'+F,37:'building, resonant'+F,38:'convincing'+F,39:'curious'+F,41:'storytelling, warm'+F,42:Q,43:'engaged'+F,44:'warm, clear'+F,
45:'intrigued'+F,46:'storytelling, clear'+F,47:'balanced, clear'+F,48:'storytelling, intrigued'+F,50:'fascinated'+F,51:'engaged'+F,52:'curious, pointed'+F,53:'fair-minded, clear'+F,54:'turning, clear'+F,56:'conversational, amused'+F,58:'balanced, clear'+F,59:'building'+F,
60:'inviting, conversational'+F,63:'pointed'+F,64:'storytelling, clear'+F,66:'clear, informative'+F,68:'conversational, amused'+F,69:'clear, informative'+F,71:'engaged'+F,72:'convincing'+F,74:'warm, clear'+F,75:Q,76:'clear, explanatory'+F,77:'resonant, confident'+F,
78:'intrigued'+F,79:'storytelling, engaged'+F,80:'storytelling, clear'+F,82:'storytelling, vivid'+F,84:'curious, building'+F,85:'pointed, amused'+F,86:'storytelling, dramatic'+F,88:'amused'+F,89:'clear, confident'+F,90:Q,91:'clear, resonant'+F,92:'balanced, clear'+F,
94:'serious, clear'+F,95:'fair-minded, clear'+F,96:'turning, convincing'+F,98:'storytelling, building'+F,99:Q,100:'clear, explanatory'+F,101:'turning'+F,103:'storytelling, engaging'+F,104:'serious, vivid'+F,105:'storytelling, bright'+F,106:'pointed, clear'+F,107:'clear, informative'+F,109:'pointed, clear'+F,
110:'curious'+F,111:'clear, explanatory'+F,112:'serious'+F,113:'storytelling, clear'+F,115:'confident, resonant'+F,116:'engaged'+F,117:'inviting, storytelling'+F,119:'respectful, clear'+F,121:'respectful, clear'+F,123:'respectful, resonant'+F,124:'engaged, clear'+F,125:'storytelling, clear'+F,126:'convincing'+F,127:'pointed'+F,
128:'turning, intrigued'+F,129:'serious, clear'+F,131:'pointed'+F,132:'serious, clear'+F,134:'engaging, serious'+F,136:'pointed, serious'+F,137:'balanced, clear'+F,139:'storytelling, serious'+F,140:'warm, clear'+F,142:'storytelling, bright'+F,143:'serious'+F,145:'intrigued'+F,146:'storytelling, clear'+F,148:'sincere, clear'+F,
150:'dramatic'+F,151:'storytelling, serious'+F,153:'storytelling, resonant'+F,154:'intrigued'+F,157:'sincere, resonant'+F,158:'serious, steady'+F,160:'warm, sincere, steady'+F,161:'grave, steady'+F,162:'serious, clear'+F,164:'sincere, steady'+F,165:'serious, clear'+F,
168:'inviting, friendly'+F,169:'clear, engaging'+F,171:'building'+F,173:'pointed'+F,174:'clear, explanatory'+F,176:'confident, resonant'+F,177:'engaged'+F,178:'clear, informative'+F,181:'balanced, clear'+F,
183:'engaged'+F,184:'clear, informative'+F,187:'warm, clear'+F,188:'intrigued, playful'+F,189:'clear, explanatory'+F,191:'building'+F,192:'turning, pointed'+F,193:'fascinated'+F,
194:'balanced, clear'+F,195:'warm, clear'+F,197:'serious, clear'+F,200:'fair-minded, sincere'+F,201:'warm, direct'+F,202:'building, resonant'+F,204:'sincere, resonant'+F,205:'warm, friendly'+F}
I={}
PARTS=[(0,11),(12,23),(24,32),(33,44),(45,59),(60,77),(78,93),(94,109),(110,127),(128,149),(150,167),(168,182),(183,193),(194,205)]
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
