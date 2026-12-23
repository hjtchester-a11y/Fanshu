import urllib.request,re,concurrent.futures
urls=['https://www.cricbuzz.com/cricket-team/rocks/928','https://www.cricbuzz.com/cricket-team/south/403','https://www.cricbuzz.com/cricket-team/goa/253']
def get(u):
 try:
  r=urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0'}),timeout=20); b=r.read().decode('utf-8','replace')
  hits=[]
  for name in ['teamInfo','teamName','teamSName','Rocks','South','Goa']:
   i=b.find(name)
   if i>=0: hits.append((name,b[max(0,i-150):i+450]))
  return (u,r.status,len(b),hits)
 except Exception as e:return(u,type(e).__name__,str(e))
for x in concurrent.futures.ThreadPoolExecutor(max_workers=3).map(get,urls):print(x,flush=True)
