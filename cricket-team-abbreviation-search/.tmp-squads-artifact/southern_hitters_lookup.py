import urllib.request,re,html
url='https://crex.com/crex_sitemap/team.xml'
req=urllib.request.Request(url,headers={'User-Agent':'Mozilla/5.0'})
r=urllib.request.urlopen(req,timeout=20); body=r.read().decode('utf-8','replace')
locs=re.findall(r'<loc>([^<]+)</loc>',body)
hits=[u for u in locs if 'southern-hitters' in u.casefold()]
print('sitemap_status',r.status,'hits',hits)
for u in hits:
 try:
  p=urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0'}),timeout=20)
  h=html.unescape(p.read().decode('utf-8','replace')).replace('&q;','"').replace('&a;','&')
  print('profile_status',p.status,'url',p.geturl())
  key=u.rstrip('/').rsplit('-',1)[-1]
  matches=re.findall(r'"f_key":"'+re.escape(key)+r'","n":"([^"]+)","sn":"([^"]+)"',h)
  print('team_mapping',list(dict.fromkeys(matches)))
  for term in ['Southern Hitters','MCA Super Series']:
   i=h.find(term)
   if i>=0: print('context',h[max(0,i-120):i+250])
 except Exception as e: print('profile_error',type(e).__name__,str(e))
