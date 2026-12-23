import urllib.request,re,html,concurrent.futures
urls=['https://crex.com/team/sindh-74','https://crex.com/sitemap.xml','https://crex.com/team/auckland-53','https://crex.com/team/wellington-57','https://crex.com/team/western-warriors-DL']
def get(u):
 try:
  r=urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0'}),timeout=15); b=r.read().decode('utf-8','replace'); n=html.unescape(b).replace('&q;','"');return u,r.status,b,n
 except Exception as e:return u,type(e).__name__,str(e),''
with concurrent.futures.ThreadPoolExecutor(max_workers=5) as ex:
 for u,status,raw,n in ex.map(get,urls):
  print('\nURL',u,status,'size',len(raw))
  if u.endswith('sitemap.xml'):print(raw[:2500]);continue
  for term in ['"Sindh"','"Auckland"','"Wellington"','"Western Warriors"','"sn":','Auckland Aces','Firebirds','MCA Super']:
   i=n.find(term)
   if i>=0:print(term,n[max(0,i-120):i+300])
