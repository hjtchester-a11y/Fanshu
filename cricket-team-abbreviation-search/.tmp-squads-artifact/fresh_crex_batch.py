import urllib.request,concurrent.futures,re,html,json
names=['Deesa','Kushinagar Lions','Jsk Shashank Adventure','Challengers Ghaziabad','Titans Ghaziabad','Rani Laxmi Bai X1 W','Ag Sports W','Strikers','Millionaires','Central Smashers','Western Warriors Malaysia','Auckland Aces','Wellington Firebirds']
url='https://crex.com/api/search/redisearch'
def get(name):
 try:
  req=urllib.request.Request(url,data=json.dumps({'exp':name}).encode(),headers={'User-Agent':'Mozilla/5.0','Content-Type':'application/json','platform':'web-crex'})
  r=urllib.request.urlopen(req,timeout=8); body=r.read(3000).decode('utf-8','replace');return name,r.status,body[:600]
 except Exception as e:return name,type(e).__name__,str(e)
with concurrent.futures.ThreadPoolExecutor(max_workers=7) as ex:
 for res in ex.map(get,names):print(res,flush=True)
