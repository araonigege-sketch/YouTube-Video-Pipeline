"""Script + direction tags -> vo/raw/partN.in. The words come only from script.md; this file adds tags.
Every direction is full voiced: never leaning in, reflective, hushed, quiet, gentle, intimate (episode 2: those became whispers)."""
import re,os
P=[x.strip() for x in open(os.path.dirname(os.path.abspath(__file__))+'/../script.md').read().split('\n')[1:] if x.strip()]
F=', full clear voice'
T={0:'storytelling, confident'+F,1:'intrigued'+F,2:'clear, storytelling',3:'pointed'+F,4:'engaging, clear',5:'storytelling, vivid',6:'warm, conversational',7:'investigative'+F,8:'curious, building'+F,9:'inviting'+F,
10:'clear, inviting'+F,11:'storytelling, clear',12:'pointed, engaged'+F,13:'storytelling, vivid',14:'reading scripture aloud, resonant',15:'pointed'+F,16:'storytelling, urgent',17:'reading scripture aloud, resonant',18:'dramatic, engaged'+F,19:'inviting, brisk'+F,
20:'storytelling, warm',21:'warm, engaged',22:'storytelling, clear',23:'reading scripture aloud, warm, resonant',24:'storytelling, joyful',25:'reading scripture aloud, resonant',26:'pointed, warm'+F,27:'convincing'+F,28:'clear, informative',29:'curious, building'+F,30:'inviting'+F,
31:'investigative, clear',32:'balanced, clear',33:'lightly amused'+F,34:'engaged, explanatory',35:'fascinated, clear',36:'storytelling, warm',37:'convincing'+F,38:'building'+F,
39:'intrigued, pointed'+F,40:'clear, storytelling',41:'pointed'+F,42:'measured, clear',43:'pointed, clear',44:'investigative, clear',45:'conversational, amused',46:'balanced'+F,47:'clear, explanatory',48:'direct, sincere'+F,
49:'engaging'+F,50:'pointed'+F,51:'clear, explanatory',52:'reading scripture aloud, resonant',53:'clear'+F,54:'reading scripture aloud, resonant',55:'intrigued, pointed'+F,56:'conversational, clear',57:'storytelling, informative',58:'engaged'+F,59:'reading scripture aloud, resonant',60:'lightly amused'+F,61:'conversational, convincing',62:'fascinated, clear',63:'warm'+F,64:'convincing'+F,
65:'building, engaged'+F,66:'balanced, clear',67:'clear, step by step',68:'balanced, clear',69:'investigative, pointed',70:'conversational, warm',71:'serious, clear'+F,72:'inviting, building'+F,
73:'intrigued'+F,74:'storytelling, dramatic',75:'balanced, clear',76:'engaged, clear',77:'reading scripture aloud, resonant',78:'fascinated, clear',79:'warm, explanatory',80:'storytelling, engaged',
81:'warm, engaged'+F,82:'storytelling, resonant',83:'warm, clear',84:'fascinated, storytelling',85:'building, pointed'+F,86:'balanced, clear',87:'convincing, clear',88:'engaged'+F,89:'fascinated, clear',90:'resonant'+F,
91:'curious, engaging'+F,92:'clear, informative',93:'reading scripture aloud, resonant',94:'measured, clear',95:'clear'+F,96:'explanatory, clear',97:'balanced, sincere'+F,98:'inviting'+F,99:'respectful, storytelling',100:'pointed'+F,101:'respectful, balanced',102:'respectful, clear',103:'explanatory, clear',104:'clear'+F,105:'respectful, clear'+F,
106:'resonant, inviting'+F,107:'warm, convincing',108:'measured, clear',109:'building'+F,110:'resonant, storytelling'+F,111:'warm, clear'+F,112:'sincere'+F,113:'sincere, clear'+F,114:'confident'+F,115:'inviting'+F,116:'storytelling, resonant'+F,117:'warm, resonant'+F,118:'resonant, confident'+F,119:'warm, friendly'+F}
I={8:[('Or is there','pointed'+F)],13:[('The big event','building'+F)],28:[('Both put the','building')],35:[('And the idea','curious')],44:[('Luke has Joseph','pointed'+F)],71:[('But we have no','direct'+F)],84:[('In 9 BC','clear')],92:[('And Paul,','engaged')],107:[('And many of','lightly amused')],108:[('And even Bethlehem','pointed')],119:[('And if you','friendly'+F)]}
PARTS=[(0,9),(10,19),(20,30),(31,38),(39,48),(49,64),(65,72),(73,80),(81,90),(91,105),(106,119)]
def para(i):
    s=P[i]
    for a,t in I.get(i,[]):
        assert s.count(a)==1,(i,a,s.count(a)); s=s.replace(a,f'[{t}] '+a)
    return f'[{T[i]}] '+s
if __name__=='__main__':
    assert set(T)==set(range(len(P))); n=0
    for k,(a,b) in enumerate(PARTS,1):
        t='\n\n'.join(para(i) for i in range(a,b+1)); c=re.sub(r'\[[^\]]*\] ?','',t); assert c=='\n\n'.join(P[a:b+1]); open(f'vo/raw/part{k}.in','w').write(t); n+=len(t); print(k,len(t))
    print('total',n)
