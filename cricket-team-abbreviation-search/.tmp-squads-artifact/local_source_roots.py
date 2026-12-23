import urllib.request,re,concurrent.futures
headers={'User-Agent':'Mozilla/5.0'}
urls=['https://cricheroes.com/','https://cricheroes.com/search','https://www.fancode.com/','https://www.cricgiri.com/','https://www.styxsports.com/']
def get(u):
 try:
  r=urllib.request.urlopen(urllib.request.Request(u,headers=headers),timeout=10);b=r.read().decode('utf-8','replace');return u,r.status,r.geturl(),len(b),re.findall(r'<script[^>]+src="([^"]+)"',b)[:10],[(n,b.lower().find(n)) for n in ['search','deesa','ghaziabad']]
 except Exception as e:return u,type(e).__name__,str(e)
with concurrent.futures.ThreadPoolExecutor(max_workers=5) as ex:
 for x in ex.map(get,urls):print(x,flush=True)
