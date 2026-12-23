import urllib.request,concurrent.futures
urls=['https://www.espncricinfo.com/','https://www.cricmetric.com/','https://www.crictracker.com/','https://www.fancode.com/','https://www.sofascore.com/','https://www.cricgiri.com/','https://www.styxsports.com/','https://www.flashscoreusa.com/','https://www.icc-cricket.com/','https://www.bcci.tv/']
def get(u):
 try:
  r=urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0'}),timeout=9);return u,r.status,r.geturl(),r.read(100)[:80]
 except Exception as e:return u,type(e).__name__,str(e)
with concurrent.futures.ThreadPoolExecutor(max_workers=10) as ex:
 for x in ex.map(get,urls):print(x,flush=True)
