"""Script + direction tags -> vo/raw/partN.in. The words come only from script.md; this file adds tags."""
import re
P=[x.strip() for x in open(__import__('os').path.dirname(__import__('os').path.abspath(__file__))+'/../script.md').read().split('\n')[1:] if x.strip()]
YO='native Yoruba speaker, Yoruba words with their true Yoruba tones'
T={0:'storytelling, warm, full clear voice',1:'curious',2:'warm, storytelling',3:'investigative',4:'engaging, inviting',5:'intrigued',6:'conversational',7:'explanatory, clear',8:'thoughtful',9:'engaged',
10:'warm, informative',11:'clear, explanatory',12:'fascinated',13:'warm, resonant',14:'thoughtful, full clear voice',15:'balanced, clear',16:'conversational',17:'respectful, warm',18:'engaged, full clear voice',
19:'storytelling, clear',20:'engaged, investigative',21:'measured',22:'thoughtful, storytelling',23:'intrigued, building',24:'storytelling, clear',25:'warm, narrative',26:'informative',27:'fascinated, warm',28:'measured, narrative',29:'clear, explanatory',30:'convincing',31:'balanced',32:'intrigued, full clear voice',
33:'storytelling, awed',34:'thoughtful',35:'investigative, balanced',36:'engaged, building, full clear voice',37:'engaging, storytelling',38:'measured, clear',39:'conversational',40:'thoughtful',41:'investigative',42:'clear, explanatory',43:'thoughtful, full clear voice',
44:'intrigued',45:'pointed',46:'warm, respectful',47:'respectful, clear',48:'fascinated, storytelling',49:'warm, respectful',50:'balanced, sincere',
51:'warm, respectful, '+YO,52:'thoughtful, '+YO,53:'measured, clear',
54:'storytelling, clear',55:'resonant, respectful',56:'respectful, clear',57:'thoughtful, clear',58:'warm',59:'respectful, balanced',60:'warm, clear',61:'reverent, reading aloud',62:'measured, sincere',
63:'resonant',64:'conversational',65:'clear, measured',66:'warm, convincing',67:'warm, building',68:'balanced',69:'thoughtful, '+YO,70:'measured, sincere',71:'thoughtful, full clear voice',72:'direct, sincere',73:'thoughtful, full clear voice',74:'storytelling, resonant',75:'thoughtful, full clear voice',76:'resonant, full clear voice',77:'thoughtful, full clear voice',78:'warm, clear',79:'warm, curious',80:'warm, friendly'}
I={0:[('Archaeologists even','intrigued')],3:[('Those people in','measured, building')],4:[('Through a lost','measured')],6:[('There was never','lightly amused')],7:[('It’s just the','lightly amused')],11:[('But here’s the','pointed, full clear voice')],13:[('That’s what','thoughtful, full clear voice')],15:[('It’s connected','thoughtful')],
19:[('This is the','resonant')],21:[('But there’s a','pointed')],22:[('That’s the Indus','thoughtful, full clear voice')],23:[('Names.','short pause')],27:[('And remarkably','warm')],28:[('Not a mystery','resonant')],31:[('So the oldest','pointed')],33:[('That’s roughly','fascinated')],35:[('But the arch','balanced')],37:[('Almost the','resonant')],
41:[('But many','matter-of-fact')],46:[('Archaeological and','clear')],48:[('So if those','awed')],52:[('If you lose','thoughtful, full clear voice')],55:[('He was wrong.','pointed')],58:[('But nobody','lightly amused')],72:[('Age tells','thoughtful, full clear voice')],80:[('And if you','friendly')]}
PARTS=[(0,9),(10,18),(19,32),(33,43),(44,50),(51,53),(54,62),(63,80)]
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
