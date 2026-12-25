import json, re, html, urllib.request, concurrent.futures, hashlib
from pathlib import Path
root=Path(__file__).parent
items=json.loads((root/'candidates.json').read_text())
prior=json.load(open(root.parent.parent/'.tmp-squads-artifact/dec09_plan.json'))
urls={x[3] for x in items}
for row in prior['audit']:
    if '已核实' in row[6]:
        urls.update(re.findall(r'https?://[^\s；,]+',row[11]))
urls.update(['https://www.cricbuzz.com/cricket-team/'+x for x in ['domestic','league','women','international']])
urls.update(['https://cricheroes.com/','https://www.fancode.com/cricket','https://crex.com/team/mi-emirates-M3'])
cached={r['url']:r for r in json.loads((root/'sources.json').read_text())} if (root/'sources.json').exists() else {}
for key,label in [('mi-emirates-M3','mi'),('khulna-division-1CJ','khulna'),('london-spirit-84','london'),('south-zone-MG','south')]:
    f=root/'pages'/('retry-'+label+'.html')
    if f.exists():
        u='https://crex.com/team/'+key
        t=html.unescape(f.read_text()).replace('&q;','"')
        cached[u]={'url':u,'status':200,'pairs':sorted(set(re.findall(r'"n":"([^"]+)","sn":"([^"]+)"',t))),'file':str(f)}
def fetch(url):
    if url in cached and cached[url].get('status')==200:return cached[url]
    try:
        req=urllib.request.Request(url,headers={'User-Agent':'Mozilla/5.0'})
        with urllib.request.urlopen(req,timeout=25) as r:
            body=r.read().decode('utf8','replace')
            file=root/'pages'/(hashlib.sha256(url.encode()).hexdigest()[:20]+'.html')
            file.write_text(body)
            body=html.unescape(body).replace('&q;','"')
            pairs=sorted(set(re.findall(r'"n":"([^"]+)","sn":"([^"]+)"',body)))
            pairs+=sorted(set(re.findall(r'"teamName":"([^"]+)","teamSName":"([^"]+)"',body.replace('\\"','"'))))
            return {'url':url,'status':r.status,'pairs':pairs,'file':str(file)}
    except Exception as e:return {'url':url,'error':str(e)}
(root/'pages').mkdir(exist_ok=True)
with concurrent.futures.ThreadPoolExecutor(max_workers=14) as pool:
    results=[]
    for i,r in enumerate(pool.map(fetch,sorted(urls))):
        results.append(r)
        if i%50==0:print('Fetched',i,'of',len(urls),flush=True)
(root/'sources.json').write_text(json.dumps(results,ensure_ascii=False,indent=2))
print('Completed',len(results),'errors',sum('error' in r for r in results),flush=True)
