import urllib.request,xml.etree.ElementTree as E
for u in ['https://crex.com/sitemap.xml','https://crex.com/crex_sitemap/team.xml']:
 try:
  r=urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0'}),timeout=15);b=r.read().decode('utf-8','replace');print(u,r.status,len(b),flush=True)
  if u.endswith('/sitemap.xml'):print(b[:10000],flush=True)
  else:print('start',b[:1000],'end',b[-1500:],flush=True)
 except Exception as e:print(type(e).__name__,e,flush=True)
