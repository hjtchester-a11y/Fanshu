import urllib.request,re,html
for u in ['https://crex.com/team/central-smashers-DI','https://crex.com/team/western-warriors-DL','https://crex.com/crex_sitemap/cricket-live-score.xml']:
 try:
  r=urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0'}),timeout=20);raw=r.read().decode('utf-8','replace');h=html.unescape(raw).replace('&q;','"').replace('&a;','&')
  i=h.casefold().find('southern hitters')
  print('\nURL',u,'status',r.status,'length',len(raw),'match',i)
  if i>=0:print(h[max(0,i-250):i+400])
 except Exception as e:print('ERROR',u,type(e).__name__,str(e))
