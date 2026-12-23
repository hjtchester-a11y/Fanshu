import urllib.request,urllib.parse,xml.etree.ElementTree as E,concurrent.futures
qs=['Camberwell Magpies Richmond First XI 2026 premier cricket playhq','Victorian premier cricket 2026 27 fixture 1st XI play cricket','"Casey South Melbourne" "Frankston Peninsula" cricket','"Camberwell Magpies" "Richmond" "Carlton" "Northcote" first xi']
def get(q):
 u='https://www.bing.com/search?format=rss&q='+urllib.parse.quote(q)
 try:
  r=urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0'}),timeout=12);root=E.fromstring(r.read());return q,[(it.findtext('title'),it.findtext('link')) for it in root.findall('.//item')][:8]
 except Exception as e:return q,type(e).__name__,str(e)
with concurrent.futures.ThreadPoolExecutor(max_workers=4) as ex:
 for x in ex.map(get,qs):print(ascii(x),flush=True)
