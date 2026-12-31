"""vo/vo.txt = the owner's Google Doc, with only the seven approved amendments (partner's note, 2026-12-31) swapped in."""
import json, re, sys, difflib
J='/root/.claude/projects/-home-user-youtube-video-pipeline/ed530aa9-7fe8-56d5-bbbb-1c4e276be56e.jsonl'
src=None
def walk(o):
    global src
    if isinstance(o,dict):
        for v in o.values(): walk(v)
    elif isinstance(o,list):
        for v in o: walk(v)
    elif isinstance(o,str) and o.startswith('{"fileContent"') and 'Terribly Designed**' in o[:120]:
        src=json.loads(o)['fileContent']
for l in open(J):
    if 'Terribly Designed**' in l: walk(json.loads(l))
P=[p.strip() for p in src.split('\n\n') if p.strip()]
assert P[0].startswith('# '); P=P[1:]
def rep(a,b,new):
    i=[k for k,p in enumerate(P) if p.startswith(a)]; j=[k for k,p in enumerate(P) if p.startswith(b)]
    assert len(i)==1 and len(j)==1 and i[0]<=j[0],(a,i,b,j)
    P[i[0]:j[0]+1]=[x.strip() for x in new.strip().split('\n\n')]
rep('In its 2024 financial year, according','In its 2024 financial year, according','''In its 2024 financial year, according to the canal authority’s own figures, an average crossing through the original locks required 144 million litres of fresh water, around 38 million gallons. And the same lakes that feed the canal also supply drinking water to around half of Panama’s population.''')
rep('In June 2024, Panama','A new reservoir on the R','''In July 2024, a Supreme Court ruling was made public that restored the canal’s original watershed boundaries.

That brought Río Indio back within the canal authority’s jurisdiction. It didn’t overturn the separate provision excluding new reservoirs from the original expansion. But the canal authority maintains that its constitutional responsibilities give it the power to build additional reservoirs.

And so Panama is moving forward with a project it had been studying for decades.

A new reservoir on the Río Indio.''')
rep('The main construction contract','The main construction contract','''The main construction tender is planned for 2027, with major construction expected to begin around 2028 and the reservoir targeted to become operational in the early 2030s.''')
rep('But this time, the human cost','Around 500 families','''But this time, the human cost is front and centre.

According to the canal authority, around 550 families across 38 communities live within the proposed reservoir area and would have to be resettled.''')
rep('In 2025, Panama’s Supreme Court declined','In 2025, Panama’s Supreme Court declined','''Opponents have pursued legal challenges against the project in Panama and have also sought intervention from the Inter-American Commission on Human Rights.''')
rep('Now, in fairness, this expansion','That’s a volume-based','''Now, in fairness, this expansion is not a failure.

In its 2026 financial year, the canal handled 13,951 vessel transits in total, up from 11,240 during the drought-affected 2024 financial year.

It also reported record revenue of about 6.6 billion dollars, in figures that were still unaudited at the time of their announcement.

The new locks accounted for more than half of the canal’s measured vessel tonnage.

That’s a volume-based measurement of vessels, not the physical weight of their cargo. But it gives you an idea of just how important the expanded locks have become to the business.''')
rep('The water problem, however','But in December 2026, the World','''The water problem, however, hasn’t gone away.

In September 2026, Panama reduced the number of daily reservation slots, and the maximum permitted draught in the new locks fell to 48 feet.

Conditions improved, and by November, the limit was back at 50 feet.

But November brought exceptionally low rainfall. And from December 27, the canal reduced that limit again, this time to 49 feet.

That’s considerably milder than the 2023 crisis. But in December 2026, the World Meteorological Organization described the ongoing El Niño as the strongest since modern records began in 1950, and forecast that it would continue into 2027.''')
O=[p.strip() for p in src.split('\n\n') if p.strip()][1:]
open('vo/vo.txt','w').write('\n\n'.join(P)+'\n')
for d in difflib.unified_diff(O,P,lineterm='',n=0): print(d[:230])
print(len(O),len(P),'paragraphs',sum(len(p.split()) for p in P),'words',sum(map(len,P)),'chars')
