import urllib.request,concurrent.futures,re
urls=['https://www.cricbuzz.com/cricket-team/uganda/44','https://www.cricbuzz.com/cricket-team/jersey/303','https://www.cricbuzz.com/cricket-team/italy/527']
def get(u):
 try:
  r=urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0'}),timeout=15); h=r.read().decode('utf-8','replace');
  pats=['teamSName','shortName','UGA','JER','ITA']
  snippets=[]
  for p in pats:
   i=h.find(p)
   if i>=0: snippets.append((p,h[max(i-100,0):i+220]))
  return u,r.status,len(h),snippets
 except Exception as e: return u,type(e).__name__,str(e)
with concurrent.futures.ThreadPoolExecutor(max_workers=3) as ex:
 for x in ex.map(get,urls): print(x,flush=True)
