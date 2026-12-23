import urllib.request,re,html,concurrent.futures,urllib.parse,xml.etree.ElementTree as E
headers={'User-Agent':'Mozilla/5.0'}
u='https://www.fancode.com/'
r=urllib.request.urlopen(urllib.request.Request(u,headers=headers),timeout=10);b=r.read().decode('utf-8','replace')
for n in ['search','<script','Deesa']:
 i=b.find(n);print('FANCODE',n,b[max(0,i-150):i+300])
urls=['https://www.bing.com/search?format=rss&q='+urllib.parse.quote(q) for q in ['site:cricheroes.com "Deesa"','"Kushinagar Lions"','"Jsk Shashank Adventure"','"Challengers Ghaziabad"','"Titans Ghaziabad"','"Guru Gobind Singh Study Circle" cricket']]
def get(u):
 try:
  r=urllib.request.urlopen(urllib.request.Request(u,headers=headers),timeout=9);b=r.read();root=E.fromstring(b);return u,[(x.findtext('title'),x.findtext('link')) for x in root.findall('.//item')][:4]
 except Exception as e:return u,type(e).__name__,str(e)
with concurrent.futures.ThreadPoolExecutor(max_workers=6) as ex:
 for x in ex.map(get,urls): print(ascii(x),flush=True)
