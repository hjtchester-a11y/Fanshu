import urllib.request,re,html,concurrent.futures
urls=['https://www.cricbuzz.com/cricket-news/129527/labuschagne-clayton-lead-queensland-to-easy-win','https://www.cricbuzz.com/cricket-news/136105/khawaja-backs-mini-uz-renshaw-for-ashes-recall','https://www.cricbuzz.com/cricket-news/129975/gannon-five-fer-helps-wa-complete-sheffield-shield-hat-trick','https://www.cricbuzz.com/cricket-news/129940/tasmania-hit-back-after-whiteman-ton']
def get(u):
 try:
  r=urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0'}),timeout=15); h=r.read().decode('utf-8','replace'); txt=' '.join(html.unescape(re.sub('<[^>]+>',' ',h)).split())
  hits=[]
  for term in ['Bulls','Tigers','Tasmania','Queensland']:
   for m in list(re.finditer(term,txt,re.I))[:3]:hits.append((term,txt[max(0,m.start()-150):m.start()+260]))
  return r.status,len(h),hits
 except Exception as e:return type(e).__name__,str(e)
with concurrent.futures.ThreadPoolExecutor(max_workers=4) as ex:
 for u,x in zip(urls,ex.map(get,urls)):print('\nURL',u,x,flush=True)
