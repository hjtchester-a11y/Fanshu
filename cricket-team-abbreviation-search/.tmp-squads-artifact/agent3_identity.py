import urllib.request,re,concurrent.futures
urls=['https://www.cricbuzz.com/cricket-team/tasmania/166','https://www.cricbuzz.com/cricket-team/queensland/164','https://www.cricket.com.au/teams/men/tasmania-tigers','https://www.cricket.com.au/teams/men/queensland-bulls']
def get(u):
 try:
  r=urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0'}),timeout=15); h=r.read().decode('utf-8','replace'); plain=h.replace('\\"','"');
  snips=[]
  for needle in ['Tasmanian Tigers','Tasmania','Queensland Bulls','Queensland','teamInfo','teamSName']:
   i=plain.find(needle)
   if i>=0:snips.append((needle,plain[max(0,i-100):i+300]))
  return r.status,r.geturl(),len(h),snips
 except Exception as e:return type(e).__name__,str(e)
with concurrent.futures.ThreadPoolExecutor(max_workers=4) as ex:
 for u,x in zip(urls,ex.map(get,urls)):print('\nURL',u,x,flush=True)
