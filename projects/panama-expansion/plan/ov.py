import json,urllib.parse,urllib.request,sys,time
UA={'User-Agent':'youtube-video-pipeline/1.0 (documentary research)'}
for q in sys.argv[1:]:
    u='https://api.openverse.org/v1/images/?'+urllib.parse.urlencode({'q':q,'license':'by,by-sa,cc0,pdm','page_size':12})
    try: d=json.load(urllib.request.urlopen(urllib.request.Request(u,headers=UA),timeout=25))
    except Exception as e: print(q,'ERR',e); continue
    print('==',q,d['result_count'])
    for r in d['results']: print('  ',r['id'],r['width'],'x',r['height'],r['license'],'|',(r['title'] or '')[:60],'|',(r['creator'] or '')[:25],'|',r['foreign_landing_url'][:90])
    time.sleep(1.5)
