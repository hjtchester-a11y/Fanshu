import urllib.request,re
u='https://crex.com/crex_sitemap/team.xml';t=urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0'}),timeout=20).read().decode();ls=re.findall(r'<loc>([^<]+)</loc>',t)
for key in ['northern-strikers','meru','england-a','india-a','lahore-lions','kings-haryana','gandaki','bagmati','buraaq','senior-quarters','deesa','dca','vav','central-smashers']:
 print(key,[x for x in ls if key in x and not x.endswith('/matches')][:15])
