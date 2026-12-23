import urllib.request,concurrent.futures
base='https://www.cricbuzz.com'
slug='178283/jer-vs-uga-10th-match-icc-cricket-world-cup-qualifier-play-off-2026'
urls=[base+'/live-cricket-scores/'+slug,base+'/live-cricket-scorecard/'+slug,'https://m.cricbuzz.com/live-cricket-scores/'+slug,'https://m.cricbuzz.com/live-cricket-scorecard/'+slug,base+'/live-cricket-scores/178283']
def get(u):
 try:
  r=urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0','Accept':'text/html'}),timeout=9); h=r.read(1000); return (r.status,r.geturl(),len(h),h[:100])
 except Exception as e: return (type(e).__name__,str(e))
with concurrent.futures.ThreadPoolExecutor(max_workers=5) as ex:
 for u,x in zip(urls,ex.map(get,urls)): print(u,x,flush=True)
