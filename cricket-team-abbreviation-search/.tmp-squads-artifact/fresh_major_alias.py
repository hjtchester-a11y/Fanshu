import urllib.request,re,concurrent.futures
urls=['https://www.aucklandcricket.co.nz/','https://www.cricketwellington.co.nz/','https://www.cricketwellington.co.nz/teams-2/wellington-firebirds-1','https://crex.com/sitemap.xml','https://www.cricbuzz.com/cricket-team/auckland/186/news','https://www.cricbuzz.com/cricket-team/wellington/314/news']
def get(u):
 try:
  r=urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0'}),timeout=12);h=r.read().decode('utf-8','replace');hits=[]
  if 'sitemap.xml' in u:return u,r.status,h
  for term in ['Auckland Aces','Wellington Firebirds']:
   for i in [m.start() for m in re.finditer(re.escape(term),h,re.I)][:5]:hits.append((term,h[max(0,i-120):i+300]))
  links=[]
  for href,text in re.findall(r'<a[^>]+href="([^"]+)"[^>]*>(.*?)</a>',h,re.S):
   txt=' '.join(re.sub('<[^>]+>',' ',text).split())
   if ('aces' in txt.lower() or 'firebirds' in txt.lower()):links.append((href,txt[:100]))
  return u,r.status,r.geturl(),len(h),hits,links[:20]
 except Exception as e:return u,type(e).__name__,str(e)
with concurrent.futures.ThreadPoolExecutor(max_workers=6) as ex:
 for x in ex.map(get,urls):print(ascii(x),flush=True)
