import urllib.request,re,concurrent.futures
urls=['https://crex.com/robots.txt','https://crex.com/sitemap.xml','https://www.fancode.com/cricket/matches','https://www.cricmetric.com/search.py?search=Central+Smashers','https://cricheroes.com/search?search=Central%20Smashers','https://www.cricgiri.com/?s=Central+Smashers','https://www.styxsports.com/search?q=Central%20Smashers']
def get(u):
 try:
  r=urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0'}),timeout=12);h=r.read().decode('utf-8','replace');hits=[]
  for term in ['sitemap','Central Smashers','Western Warriors','Wellington Firebirds','Auckland Aces']:
   i=h.lower().find(term.lower())
   if i>=0:hits.append((term,h[max(0,i-150):i+500]))
  return u,r.status,r.geturl(),len(h),h[:100] if len(h)<2000 else '',hits
 except Exception as e:return u,type(e).__name__,str(e)
with concurrent.futures.ThreadPoolExecutor(max_workers=7) as ex:
 for x in ex.map(get,urls):print(ascii(x),flush=True)
