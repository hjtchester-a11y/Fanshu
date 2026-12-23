import urllib.request,json,concurrent.futures
names=['Pirates Cc','Tasmanian Tigers','Goa','HSBC','Western Province','Uganda','Barisal Division','Jersey','Italy','Queensland Bulls','Maldives','BSV Britannia','RC Dresden']
url='https://crex.com/api/search/redisearch'
def get(name):
 try:
  req=urllib.request.Request(url,data=json.dumps({'exp':name}).encode(),headers={'User-Agent':'Mozilla/5.0','Content-Type':'application/json','platform':'web-crex'})
  r=urllib.request.urlopen(req,timeout=8); body=r.read(2000).decode('utf-8','replace'); return name,r.status,body[:250]
 except Exception as e:
  return name,type(e).__name__,str(e)
with concurrent.futures.ThreadPoolExecutor(max_workers=13) as ex:
 for x in ex.map(get,names): print(x,flush=True)
