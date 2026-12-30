"""which clips and pictures the parts use: clips more than once, pictures more than twice, and what is still unused"""
import re,glob,collections,json,os
U=collections.defaultdict(list)
for i in range(1,15):
    for n,l in enumerate(open(f'film/parts/p{i}.js'),1):
        for k in re.findall(r"CL_\('(\w+)'",l)+re.findall(r"clip:'(\w+)'",l): U['c:'+k].append(f'p{i}:{n}')
        for k in re.findall(r"(?:A|RL|doc)\('(\w+)'",l)+re.findall(r"two\(\['(\w+)'",l)+re.findall(r"\],\['(\w+)'",l): U['a:'+k].append(f'p{i}:{n}')
print('CLIPS TWICE',{k[2:]:v for k,v in U.items() if k[0]=='c' and len(v)>1})
print('ART >2',{k[2:]:v for k,v in U.items() if k[0]=='a' and len(v)>2})
cl=[l.split()[0] for l in open('tools/clips.tsv') if l.strip()]
print('UNUSED CLIPS',' '.join(k for k in cl if 'c:'+k not in U))
print('NO SUCH CLIP',[k for k in U if k[0]=='c' and k[2:] not in cl])
art=[l.split('\t')[0] for l in open('tools/wart.tsv') if l.strip()]+sorted({os.path.basename(f)[:-4] for f in glob.glob('film/art/*.jpg') if not re.search(r'_[dm]\.jpg$',f)})
print('UNUSED ART',' '.join(dict.fromkeys(k for k in art if 'a:'+k not in U)))
print('NO SUCH ART',[k for k in U if k[0]=='a' and k[2:] not in art])
