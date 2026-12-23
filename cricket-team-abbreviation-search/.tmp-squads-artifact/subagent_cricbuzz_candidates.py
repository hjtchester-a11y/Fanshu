import urllib.request,re,concurrent.futures
urls=['https://www.cricbuzz.com/cricket-team/rocks/928','https://www.cricbuzz.com/cricket-team/meru-thunders/3985','https://www.cricbuzz.com/cricket-team/south/403']
def get(u):
 try:
  r=urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0'}),timeout=15); b=r.read().decode('utf-8','replace'); matches=re.findall(r'"teamInfo":\{[^{}]*"teamName":"([^"]+)"[^{}]*"teamSName":"([^"]+)"',b); return u,r.status,len(b),matches[:5],b[b.find('teamInfo')-120:b.find('teamInfo')+350]
 except Exception as e:return u,type(e).__name__,str(e)
with concurrent.futures.ThreadPoolExecutor(max_workers=3) as ex:
 for x in ex.map(get,urls): print(x,flush=True)
