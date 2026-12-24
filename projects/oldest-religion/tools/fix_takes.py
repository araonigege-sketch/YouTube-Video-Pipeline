"""Re-record soft sentences. fix_takes.py gen : one context passage per target (previous sentence, target, next sentence) x seeds -> vo/fix/<id>.<seed>.mp3
Directions are always full voiced; never leaning in, reflective, hushed, quiet, gentle, awed."""
import sys,os,re,json; sys.path.insert(0,'tools'); import direct as D
from concurrent.futures import ThreadPoolExecutor
# paragraph, first words of the target, tag for the take
T={'a_buried':(0,'They buried it','storytelling, full clear voice'),
'b_rot':(7,'It’s just the oldest','clear, lightly amused, full voice'),
'c_part':(11,'But here’s the part','engaged, projecting, full clear voice'),
'd_desc':(12,'Its description is','impressed, projecting, full clear voice'),
'e_fragile':(14,'And it’s fragile','firm, serious, full clear voice'),
'f_not':(15,'Not quite','firm, full clear voice'),
'g_ident':(15,'But it’s not identical','firm, full clear voice'),
'h_english':(16,'Go back to English','conversational, full clear voice'),
'i_voice':(16,'Very different voice','conversational, full clear voice'),
'j_truth':(17,'It’s a truth','warm, firm, full clear voice'),
'k_orn':(22,'A Christmas tree','amused, full clear voice'),
'l_gob':(33,'In south-eastern','storytelling, projecting, full clear voice'),
'm_lit':(26,'It’s one of the oldest','impressed, full clear voice'),
'n_statue':(28,'Not a mystery statue','firm, full clear voice'),
'o_cave':(38,'So, back to the cave','storytelling, full clear voice'),
'p_harder':(40,'What they believed','firm, full clear voice'),
'q_strike':(41,'It’s a striking idea','impressed, full clear voice'),
'r_kinds':(55,'Those are different','clear, firm, full voice'),
's_brush':(58,'That’s just when','amused, full clear voice'),
't_islam':(59,'Islam, for example','clear, warm, full voice'),
'u_first':(71,'And humanity’s very first','resonant, projecting, full clear voice'),
'v_age':(72,'Age tells you','direct, firm, full clear voice'),
'w_answer':(72,'It doesn’t tell you','direct, firm, full clear voice'),
'x_think':(73,'Because think back','resonant, projecting, full clear voice'),
'y_die':(76,'What happens to us','resonant, projecting, full clear voice'),
'z_xmas':(37,'Christianity around','storytelling, full clear voice'),
'z_islam':(37,'And Islam, as a','storytelling, full clear voice'),
'A_time':(None,'So what were humans doing','engaged, projecting, full clear voice'),
'B_test':(None,'We’ll start with the answer','engaged, projecting, full clear voice'),
'C_more':(None,'Then great devotional','clear, projecting, full voice'),
'D_order':(None,'Many Hindus call','clear, projecting, full voice'),
'E_tax':(None,'Writing appeared here','clear, projecting, full voice'),
'F_big':(None,'And even these records','engaged, projecting, full clear voice'),
'G_hist':(None,'They’re living traditions','warm, projecting, full clear voice'),
'H_know':(None,'We may have evidence','resonant, projecting, full clear voice'),
'I_count':(None,'When we decide how old','engaged, projecting, full clear voice'),
'J_kept':(None,'Its earliest surviving','engaged, projecting, full clear voice'),
'K_thirt':(None,'UNESCO’s heritage listing','serious, projecting, full clear voice')}
STRONG='confident, projecting to a large hall, loud and clear'  # second round (seeds 20 and up)
sent=lambda p:re.findall(r'\S.*?[.!?][”"]?(?=\s|$)',D.P[p]); ALL=[(i,s) for i in range(len(D.P)) for s in sent(i)]
def ctx(k):
    p,st,tag=T[k]; j=[n for n,(i,s) in enumerate(ALL) if p in(None,i) and s.startswith(st)]; assert len(j)==1,(k,j); j=j[0]
    a=max(0,j-2); return ' '.join(s for _,s in ALL[a:j]),ALL[j][1],ALL[j+1][1] if j+1<len(ALL) else '',tag
if __name__=='__main__':
    from tts import say; J=[]; n=0
    for k in T:
        a,s,b,tag=ctx(k); t=f'[{tag}] {a} {s} {b}'.replace('  ',' ')
        for seed in map(int,sys.argv[1].split(',')):
            if seed>=20: t=f'[{STRONG}] {a} {s} {b}'.replace('  ',' ')
            if (len(sys.argv)<3 or k in sys.argv[2].split(',')) and not os.path.exists(f'vo/fix/{k}.{seed}.mp3'): J.append((t,f'vo/fix/{k}.{seed}',seed)); n+=len(t)
    print(len(J),'takes',n,'characters')
    if '--dry' in sys.argv: sys.exit([print(j) for j in J[:30]] and None)
    with ThreadPoolExecutor(5) as e: print(sum(e.map(lambda j:say(j[0],j[1],seed=j[2],stability=.5),J)),'ok')
