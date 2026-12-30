"""Script + direction tags -> vo/raw/partN.in. The words come only from script.md; this file adds tags.
Every direction is full voiced: never leaning in, reflective, hushed, quiet, gentle, intimate (episode 2: those became whispers)."""
import re,os
P=[x.strip() for x in open(os.path.dirname(os.path.abspath(__file__))+'/../script.md').read().split('\n')[1:] if x.strip()]
F=', full clear voice'; Q='reading scripture aloud, resonant'
T={0:'storytelling, inviting'+F,2:'storytelling, vivid'+F,3:'amused, warm'+F,4:'building'+F,5:'conversational, engaged'+F,6:'curious, building'+F,7:'inviting, playful'+F,8:'confident, intrigued'+F,
9:'inviting, bright'+F,10:'storytelling, vivid'+F,12:'amused, bright'+F,13:'curious'+F,14:'clear, explanatory'+F,15:'conversational, warm'+F,16:'turning, pointed'+F,18:'clear, explanatory'+F,19:'conversational, amused'+F,20:'clear, informative'+F,21:'serious, clear'+F,22:'intrigued'+F,24:'balanced, clear'+F,26:'conversational, amused'+F,27:'serious, clear'+F,
28:'storytelling, inviting'+F,29:'storytelling, clear'+F,30:'amused, engaged'+F,31:'storytelling, vivid'+F,33:'amused, firm'+F,34:'clear, explanatory'+F,36:'amused'+F,38:'convincing'+F,39:'building'+F,
40:'intrigued, engaged'+F,41:'storytelling, amused'+F,43:'serious, clear'+F,46:'serious, steady'+F,47:'curious'+F,48:'storytelling, clear'+F,50:'amused'+F,52:'intrigued'+F,53:'storytelling, vivid'+F,55:'balanced, clear'+F,57:'engaged'+F,60:'confident, resonant'+F,
61:'curious, bright'+F,63:'turning, engaged'+F,64:'clear, informative'+F,66:'intrigued'+F,67:'storytelling, warm'+F,70:'clear, informative'+F,72:'engaged, clear'+F,74:'balanced, clear'+F,
75:'inviting, warm'+F,76:'conversational, amused'+F,78:'storytelling, clear'+F,79:Q,80:'engaged'+F,83:Q,84:'warm, bright'+F,86:'storytelling, clear'+F,87:'sincere, resonant'+F,
90:'curious'+F,91:'conversational, clear'+F,93:'clear, explanatory'+F,95:'curious, pointed'+F,97:'conversational, warm'+F,99:'amused'+F,100:'building'+F,102:'storytelling, steady'+F,104:'building, bright'+F,106:'serious, clear'+F,109:'convincing'+F,
112:'curious, engaged'+F,114:'storytelling, clear'+F,115:'storytelling, vivid'+F,116:'pointed, amused'+F,117:'engaged, clear'+F,119:'turning, clear'+F,122:'resonant, confident'+F,124:'clear, informative'+F,
126:'warm, engaged'+F,128:Q,129:'fair-minded, clear'+F,131:'storytelling, warm'+F,133:'balanced, clear'+F,135:'serious, clear'+F,137:'serious, steady'+F,139:'fair-minded, clear'+F,
140:'storytelling, engaged'+F,141:'serious, clear'+F,143:'storytelling, clear'+F,144:'sincere, resonant'+F,146:'balanced, clear'+F,148:'warm, convincing'+F,150:'respectful, clear'+F,151:Q,152:'intrigued'+F,153:'storytelling, clear'+F,155:'pointed'+F,157:'engaged, clear'+F,
159:'sincere, clear'+F,160:'resonant, confident'+F,161:'conversational, pointed'+F,163:'sincere, resonant'+F,164:'balanced, clear'+F,166:'serious, building'+F,167:'conversational, pointed'+F,169:'clear, informative'+F,171:'serious, dramatic'+F,173:'intrigued'+F,174:'storytelling, clear'+F,177:'conversational, amused'+F,
179:'serious, clear'+F,181:'serious, storytelling'+F,185:'curious, pointed'+F,186:'storytelling, clear'+F,188:'serious, storytelling'+F,190:'turning, clear'+F,192:'pointed, clear'+F,194:'serious, dramatic'+F,197:'storytelling, clear'+F,
198:'intrigued, building'+F,199:'storytelling, dramatic'+F,201:'clear, storytelling'+F,204:'engaged, clear'+F,205:'intrigued'+F,206:'resonant, clear'+F,207:'pointed, engaged'+F,210:'intrigued'+F,213:'convincing'+F,214:'serious, clear'+F,216:'confident, resonant'+F,
217:'confident, inviting'+F,218:'storytelling, vivid'+F,220:'intrigued'+F,221:'storytelling, clear'+F,223:'resonant, commanding'+F,224:'clear'+F,225:'pointed'+F,227:'curious'+F,230:'intrigued, inviting'+F,233:'clear, engaged'+F,234:'amused'+F,235:'storytelling, clear'+F,236:'fair-minded, clear'+F,239:'clear, confident'+F,
240:'building, resonant'+F,241:'clear, informative'+F,244:'storytelling, engaged'+F,247:'pointed, clear'+F,248:'turning'+F,250:'storytelling, clear'+F,251:'conversational, amused'+F,253:'intrigued'+F,255:'curious, pointed'+F,256:'fair-minded, clear'+F,259:'clear, pointed'+F,261:'confident, clear'+F,262:'resonant, storytelling'+F,
264:'storytelling, intrigued'+F,266:'engaged'+F,269:'turning, clear'+F,272:'storytelling, serious'+F,274:'fair-minded, clear'+F,276:'building'+F,277:'clear, informative'+F,281:'serious, storytelling'+F,282:'resonant, serious'+F,
284:'turning, intrigued'+F,286:'storytelling, clear'+F,290:'engaged'+F,291:'warm, resonant'+F,294:'balanced, clear'+F,296:'firm, clear'+F,299:'clear, firm'+F,301:'resonant, engaged'+F,303:'pointed, clear'+F,305:'storytelling, clear'+F,
309:'curious'+F,310:'inviting, confident'+F,312:'firm, clear'+F,314:'clear, building'+F,316:'clear, engaged'+F,318:'clear, resonant'+F,321:'confident, resonant'+F,322:'resonant, storytelling'+F,325:'building'+F,327:'firm, resonant'+F,
328:'clear, serious'+F,329:'fair-minded, confident'+F,332:'storytelling, respectful'+F,334:'respectful, clear'+F,337:'building, resonant'+F,340:'resonant, serious'+F,341:'warm, direct'+F,344:'warm, friendly'+F}
I={}
PARTS=[(0,8),(9,27),(28,39),(40,60),(61,74),(75,89),(90,111),(112,125),(126,139),(140,158),(159,178),(179,197),(198,216),(217,239),(240,263),(264,283),(284,308),(309,327),(328,344)]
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
