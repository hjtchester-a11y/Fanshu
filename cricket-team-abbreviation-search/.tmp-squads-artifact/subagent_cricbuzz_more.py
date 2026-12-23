import urllib.request,concurrent.futures,re
names=['Ideal Blasters','Ideal Titans','Al Kareem','Asn 11','England (cyber)','Pakistan (cyber)','Am Flash','Royal Lions','Spartans','Challengers','Sindh','Rasasi']
paths=['/cricket-team/domestic','/cricket-team/league','/cricket-team/pakistan']
def get(p):
 try:
  u='https://www.cricbuzz.com'+p;r=urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0'}),timeout=15);b=r.read(1000000).decode('utf-8','replace');return p,r.status,len(b),[(n,b.lower().find(n.lower())) for n in names]
 except Exception as e:return p,type(e).__name__,str(e)
with concurrent.futures.ThreadPoolExecutor(max_workers=3) as ex:
 for x in ex.map(get,paths): print(x,flush=True)
