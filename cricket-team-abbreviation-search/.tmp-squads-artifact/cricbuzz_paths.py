import urllib.request,concurrent.futures,re
base='https://www.cricbuzz.com'
paths=['/cricket-team/','/cricket-team/countries','/cricket-team/international','/cricket-team/india','/cricket-team/uganda','/cricket-team/league','/cricket-team/all']
def get(p):
 try:
  r=urllib.request.urlopen(urllib.request.Request(base+p,headers={'User-Agent':'Mozilla/5.0'}),timeout=10); h=r.read(8000).decode('utf-8','replace'); m=re.search(r'<title>(.*?)</title>',h); return p,r.status,r.geturl(),m.group(1) if m else '',h[:100]
 except Exception as e:return p,type(e).__name__,str(e)
with concurrent.futures.ThreadPoolExecutor(max_workers=7) as ex:
 for x in ex.map(get,paths): print(x,flush=True)
