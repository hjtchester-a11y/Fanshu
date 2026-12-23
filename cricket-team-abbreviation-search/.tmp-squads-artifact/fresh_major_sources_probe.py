import urllib.request,urllib.parse,json,re,concurrent.futures
names=['Auckland Aces','Wellington Firebirds','Central Smashers','Western Warriors Malaysia']
urls=[('CREX '+n,'https://crex.com/api/search/redisearch',n) for n in names]
urls += [('Cricbuzz domestic','https://www.cricbuzz.com/cricket-team/domestic',None)]
def get(item):
 label,u,n=item
 try:
  data=json.dumps({'exp':n}).encode() if n else None
  req=urllib.request.Request(u,data=data,headers={'User-Agent':'Mozilla/5.0','Content-Type':'application/json','platform':'web-crex'})
  r=urllib.request.urlopen(req,timeout=15);h=r.read().decode('utf-8','replace')
  if n:return label,r.status,h[:1000]
  z=h.replace('\\"','"'); hits=[]
  for term in names+['Auckland','Wellington','Central','Western']:
   for m in re.finditer(re.escape(term),z,re.I):
    hits.append((term,z[max(0,m.start()-100):m.start()+200]))
  return label,r.status,len(h),hits[-30:]
 except Exception as e:return label,type(e).__name__,str(e)
with concurrent.futures.ThreadPoolExecutor(max_workers=5) as ex:
 for x in ex.map(get,urls):print(ascii(x),flush=True)
