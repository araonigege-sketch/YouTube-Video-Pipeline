"""archive.org helper (public-domain books). ia.py find <title words> | text <id> <regex> | page <id> <leaf> <out.jpg>"""
import sys,json,re,subprocess,urllib.parse
from pathlib import Path
R=Path(__file__).resolve().parents[1]; O=R/'media/ia'
def c(u,o=None,m='90'): return subprocess.run(['curl','-g','-sSL','-m',m,'-A','youtube-video-pipeline/1.0',*(['-o',str(o)] if o else []),u],capture_output=True)
def xml(i):
    f=O/f'{i}.xml'
    if not f.exists():
        n=[x['name'] for x in json.loads(c(f'https://archive.org/metadata/{i}').stdout)['files'] if x['name'].endswith('_djvu.xml')]
        if not n: return None
        c(f'https://archive.org/download/{i}/'+urllib.parse.quote(n[0]),f,'170')
    return f.read_text(errors='ignore')
if __name__=='__main__':
    a=sys.argv
    if a[1]=='find':
        for q in a[2:]:
            d=json.loads(c('https://archive.org/advancedsearch.php?q='+urllib.parse.quote(q+' AND mediatype:texts AND NOT collection:inlibrary AND NOT collection:printdisabled')+'&fl[]=identifier,title,year,creator&rows=8&output=json&sort[]=downloads+desc').stdout)['response']['docs']; print('##',q)
            for x in d: print('  ',x['identifier'],x.get('year'),str(x['title'])[:80])
    if a[1]=='text':
        s=xml(a[2]) or ''; pg=re.split(r'<OBJECT ',s)[1:]; print(a[2],len(pg),'pages')
        for n,p in enumerate(pg):
            t=' '.join(re.findall(r'<WORD[^>]*>([^<]*)</WORD>',p))
            for m in list(re.finditer(a[3],t,re.I))[:2]: print(n,re.search(r'usemap="([^"]*)"',p).group(1)[-12:] if 'usemap' in p else '',t[max(0,m.start()-100):m.end()+160].replace('\n',' '))
    if a[1]=='page': c(f'https://archive.org/download/{a[2]}/page/n{a[3]}_w2400.jpg',a[4]); print(subprocess.run(['file',a[4]],capture_output=True,text=True).stdout[-60:])
