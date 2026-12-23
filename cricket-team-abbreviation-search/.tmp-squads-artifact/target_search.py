import urllib.request,urllib.parse,xml.etree.ElementTree as E,concurrent.futures
qs=['MSC Frankfurt cricket','Ideal Blasters cricket','Ideal Titans cricket','Al Kareem cricket team','Royal Lions cricket abbreviation','Sindh cricket team cricbuzz','Goa Women cricket cricbuzz','USA Under 19 cricket cricbuzz','Challengers cricket team crex']
def get(q):
 u='https://www.bing.com/search?format=rss&q='+urllib.parse.quote(q)
 try:
  r=urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0'}),timeout=10); b=r.read(); root=E.fromstring(b); return q,[(it.findtext('title'),it.findtext('link')) for it in root.findall('.//item')][:5]
 except Exception as e:return q,str(e)
with concurrent.futures.ThreadPoolExecutor(max_workers=9) as ex:
 for x in ex.map(get,qs):print(ascii(x),flush=True)
