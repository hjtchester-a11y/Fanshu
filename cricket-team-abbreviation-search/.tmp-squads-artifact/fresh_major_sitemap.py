import urllib.request,re,xml.etree.ElementTree as E,concurrent.futures
urls=['https://crex.com/crex_sitemap/team.xml','https://crex.com/crex_sitemap/cricket-live-score.xml','https://www.aucklandcricket.co.nz/our-teams/aces-1','https://www.cricketwellington.co.nz/']
def get(u):
 try:
  r=urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0'}),timeout=15);h=r.read().decode('utf-8','replace')
  if u.endswith('.xml'):
   root=E.fromstring(h); locs=[e.text for e in root.iter() if e.tag.endswith('loc')];return u,r.status,len(h),len(locs),[l for l in locs if any(t in l.lower() for t in ['auckland','wellington','smash','warrior'])][:60]
  if 'auckland' in u:
   txt=' '.join(re.sub('<[^>]+>',' ',h).split());i=txt.lower().find('auckland');return u,r.status,r.geturl(),len(h),txt[max(0,i-100):i+1800]
  links=[]
  for href,inner in re.findall(r'<a[^>]+href="([^"]+)"[^>]*>(.*?)</a>',h,re.S):
   txt=' '.join(re.sub('<[^>]+>',' ',inner).split())
   if 'fire' in href.lower() or 'fire' in txt.lower():links.append((href,txt[:100]))
  return u,r.status,r.geturl(),len(h),links
 except Exception as e:return u,type(e).__name__,str(e)
with concurrent.futures.ThreadPoolExecutor(max_workers=4) as ex:
 for x in ex.map(get,urls):print(ascii(x),flush=True)
