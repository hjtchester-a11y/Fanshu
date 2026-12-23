import urllib.request,re,xml.etree.ElementTree as E,concurrent.futures
u='https://crex.com/crex_sitemap/team.xml'
r=urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0'}),timeout=15);b=r.read().decode('utf-8','replace');print('SITEMAP',r.status,len(b),flush=True)
root=E.fromstring(b);urls=[x.text for x in root.iter() if x.tag.endswith('loc') and x.text]
print('urls',len(urls),flush=True)
for word in ['striker','million','laxmi','laxmibai','sports-w','ag-sports','rani']:
 matches=[x for x in urls if word in x.lower()]; print(word,matches[:50],flush=True)
