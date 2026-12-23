import urllib.request,json,re,concurrent.futures
base_headers={'User-Agent':'Mozilla/5.0'}
names=['Strikers','Millionaires','Rani Laxmi Bai X1 W','Ag Sports W']
def crex(name):
 u='https://crex.com/api/search/redisearch'
 try:
  req=urllib.request.Request(u,data=json.dumps({'exp':name}).encode(),headers={**base_headers,'Content-Type':'application/json','platform':'web-crex'})
  r=urllib.request.urlopen(req,timeout=12);body=r.read(10000).decode('utf-8','replace');return name,r.status,body
 except Exception as e:return name,type(e).__name__,str(e)
with concurrent.futures.ThreadPoolExecutor(max_workers=4) as ex:
 for x in ex.map(crex,names):print(x,flush=True)
for path in ['/cricket-team','/cricket-team/domestic','/cricket-team/women','/cricket-team/league']:
 u='https://www.cricbuzz.com'+path
 try:
  r=urllib.request.urlopen(urllib.request.Request(u,headers=base_headers),timeout=20);h=r.read().decode('utf-8','replace').replace('\\"','"')
  exact=[]
  for n,c in re.findall(r'"teamName":"([^"]+)","teamSName":"([^"]+)"',h):
   if n.casefold() in [x.casefold() for x in names]:exact.append((n,c))
  print(u,r.status,len(h),'exact codes',sorted(set(exact)),flush=True)
 except Exception as e:print(u,type(e).__name__,str(e),flush=True)
