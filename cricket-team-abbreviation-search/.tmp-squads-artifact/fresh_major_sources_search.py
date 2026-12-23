import urllib.request,urllib.parse,concurrent.futures,xml.etree.ElementTree as E
qs=['"Auckland Aces" "AKL" cricket','"Wellington Firebirds" "WEL" cricket','"Central Smashers" cricket','"Western Warriors Malaysia" cricket']
def get(q):
 u='https://www.bing.com/search?format=rss&setlang=en&cc=us&q='+urllib.parse.quote(q)
 try:
  r=urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0'}),timeout=12);b=r.read();root=E.fromstring(b);return q,[(x.findtext('title'),x.findtext('link'),x.findtext('description')) for x in root.findall('.//item')][:6]
 except Exception as e:return q,str(e)
with concurrent.futures.ThreadPoolExecutor(max_workers=4) as ex:
 for x in ex.map(get,qs):print(ascii(x),flush=True)
