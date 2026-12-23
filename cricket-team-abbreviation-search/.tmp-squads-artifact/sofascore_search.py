import urllib.request,urllib.parse,json,concurrent.futures
names=['Pirates Cc','Tasmanian Tigers','Goa','HSBC','Western Province','Barisal Division','Queensland Bulls','BSV Britannia','RC Dresden']
base='https://www.sofascore.com/api/v1/search/all?q='
def get(n):
 u=base+urllib.parse.quote(n)
 try:
  r=urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0','Referer':'https://www.sofascore.com/'}),timeout=10); b=r.read(15000).decode('utf-8','replace'); return n,r.status,b[:1200]
 except Exception as e:return n,type(e).__name__,str(e)
with concurrent.futures.ThreadPoolExecutor(max_workers=9) as ex:
 for x in ex.map(get,names):print(x,flush=True)
