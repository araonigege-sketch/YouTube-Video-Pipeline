"""Re-record soft sentences. fix_takes.py gen : one context passage per target (previous sentence, target, next sentence) x seeds -> vo/fix/<id>.<seed>.mp3
Directions are always full voiced; never leaning in, reflective, hushed, quiet, gentle, awed."""
import sys,os,re,json; sys.path.insert(0,'tools'); import direct as D
from concurrent.futures import ThreadPoolExecutor
# paragraph, first words of the target, tag for the take
S='confident, projecting, full clear voice'; M='storytelling, measured, even, full clear voice'
IPA={'Quirinius':'/kwɪˈrɪniəs/','Archelaus':'Arkelayus','Priene':'/praɪˈiːni/'}   # V4 reads IPA between slashes
T={'n_quir1':(0,'Roughly a decade','storytelling, '+S),'n_quir2':(2,'Luke connects it','clear, '+S),'n_arch1':(16,'But Joseph is afraid','storytelling, '+S),'n_jos':(42,'Meanwhile, the Jewish','clear, '+S),
'n_arch2':(69,'Matthew says they','investigative, '+S),'n_pri':(84,'An inscription','clear, '+S),
'a_joseph':(11,'So Joseph marries','storytelling, '+S),'b_manger':(13,'No manger',M),'c_house':(15,'A house','pointed, '+S),'d_wrap':(23,'She wrapped him',M),
'e_two':(27,'They’re two quite',M),'f_tax':(44,'Roman censuses','clear, '+S),'g_text':(56,'The text doesn’t',M),'h_preg':(62,'Some scholars think','storytelling, every word full and strong to the very end of the sentence'),
'i_picks':(67,'Then Matthew picks','clear, '+S),'j_naz':(67,'And the family settles','clear, '+S),'k_job':(70,'But if they give','pointed, '+S),'l_fact':(97,'The idea that','direct, every word full and strong to the very end of the sentence'),
'm_nomagi':(100,'No magi',M),'o_version':(104,'That’s the version','clear, '+S)}
STRONG='confident, projecting to a large hall, loud and clear'  # second round (seeds 20 and up)
sent=lambda p:re.findall(r'\S.*?(?:[.!?][”"]?(?=\s|$)|:$)',D.P[p]); ALL=[(i,s) for i in range(len(D.P)) for s in sent(i)]
def ctx(k):
    p,st,tag=T[k]; j=[n for n,(i,s) in enumerate(ALL) if p in(None,i) and s.startswith(st)]; assert len(j)==1,(k,j); j=j[0]
    a=max(0,j-2); return ' '.join(s for _,s in ALL[a:j]),ALL[j][1],ALL[j+1][1] if j+1<len(ALL) else '',tag
def ipa(t):
    for a,b in IPA.items(): t=t.replace(a,b)
    return t
if __name__=='__main__':
    from tts import say; J=[]; n=0
    for k in T:
        a,s,b,tag=ctx(k); t=f'[{tag}] {a} {s} {b}'.replace('  ',' ')
        for seed in map(int,sys.argv[1].split(',')):
            if seed>=20: t=f'[{STRONG}] {a} {s} {b}'.replace('  ',' ')
            if (len(sys.argv)<3 or k in sys.argv[2].split(',')) and not os.path.exists(f'vo/fix/{k}.{seed}.mp3'): J.append((ipa(t),f'vo/fix/{k}.{seed}',seed)); n+=len(t)
    print(len(J),'takes',n,'characters')
    if '--dry' in sys.argv: sys.exit([print(j) for j in J[:30]] and None)
    with ThreadPoolExecutor(5) as e: print(sum(e.map(lambda j:say(j[0],j[1],seed=j[2],stability=.5),J)),'ok')
