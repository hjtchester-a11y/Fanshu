import urllib.request,re,html,concurrent.futures
b=urllib.request.urlopen(urllib.request.Request('https://crex.com/crex_sitemap/team.xml',headers={'User-Agent':'Mozilla/5.0'}),timeout=15).read().decode('utf-8','replace')
locs=re.findall(r'<loc>([^<]+)</loc>',b)
for term in ['queensland','tasman','barisal','barishal','britann','dresden','frankfurt','pirate','sindh','western-province']:
 print(term,[u for u in locs if term in u and '/matches' not in u])
