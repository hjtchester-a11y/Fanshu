import urllib.request,re,concurrent.futures,urllib.parse,xml.etree.ElementTree as E
headers={'User-Agent':'Mozilla/5.0'}
queries=['site:cricheroes.com "Deesa"','"Kushinagar Lions"','"Jsk Shashank Adventure"','"Challengers Ghaziabad"','"Titans Ghaziabad"','"Guru Gobind Singh Study Circle" cricket']
def get(q):
 u='https://www.bing.com/search?format=rss&q='+urllib.parse.quote(q)
 try:
  r=urllib.request.urlopen(urllib.request.Request(u,headers=headers),timeout=7);b=r.read(20000);root=E.fromstring(b);return q,[(x.findtext('title'),x.findtext('link')) for x in root.findall('.//item')][:4]
 except Exception as e:return q,type(e).__name__,str(e)
with concurrent.futures.ThreadPoolExecutor(max_workers=6) as ex:
 for x in ex.map(get,queries): print(ascii(x),flush=True)
