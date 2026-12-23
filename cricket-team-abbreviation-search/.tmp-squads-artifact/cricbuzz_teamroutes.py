import urllib.request,concurrent.futures
base='https://www.cricbuzz.com'
paths=['/cricket-team/','/cricket-team/countries','/cricket-team/uganda','/cricket-team/india','/cricket-team/league']
def get(p):
 try:
  r=urllib.request.urlopen(urllib.request.Request(base+p,headers={'User-Agent':'Mozilla/5.0'}),timeout=15); h=r.read(300000).decode('utf-8','replace');
  return p,r.geturl(),len(h),[(n,h.lower().find(n.lower())) for n in ['Uganda','Jersey','India','League','Goa']]
 except Exception as e:return p,type(e).__name__,str(e)
with concurrent.futures.ThreadPoolExecutor(max_workers=5) as ex:
 for x in ex.map(get,paths): print(x,flush=True)
