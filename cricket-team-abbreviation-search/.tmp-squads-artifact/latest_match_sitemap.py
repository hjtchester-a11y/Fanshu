import urllib.request,html,re
u='https://crex.com/crex_sitemap/cricket-live-score.xml'
r=urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0'}),timeout=25);h=r.read().decode('utf-8','replace');locs=re.findall(r'<loc>([^<]+)</loc>',h)
print('status',r.status,'matches',len(locs))
for term in ['lahore-lions','dca-aligarh','dca-jalaun','khalsa-warriors','vav-samaj','guru-gobind','dvo-mumbai','northern-strikers']:
 print(term,[x for x in locs if term in x][:4])
