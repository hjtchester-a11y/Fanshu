import urllib.request,concurrent.futures
urls=['https://www.playhq.com/','https://www.playhq.com/cricket-australia/org/cricket-victoria/victorian-premier-cricket','https://www.playhq.com/cricket-australia/org/victorian-premier-cricket','https://play.cricket.com.au/','https://www.cricketvictoria.com.au/premier-cricket/','https://www.cricbuzz.com/cricket-team/domestic','https://www.cricbuzz.com/cricket-team/league','https://crex.com/']
def get(u):
 try:
  r=urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0'}),timeout=12);h=r.read().decode('utf-8','replace'); print(u,r.status,r.geturl(),len(h),[(t,h.lower().find(t.lower())) for t in ['Camberwell','Northcote','PlayHQ','Victorian Premier']],flush=True)
 except Exception as e:print(u,type(e).__name__,str(e),flush=True)
with concurrent.futures.ThreadPoolExecutor(max_workers=8) as ex:list(ex.map(get,urls))
