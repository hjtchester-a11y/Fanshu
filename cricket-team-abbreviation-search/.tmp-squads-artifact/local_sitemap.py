import urllib.request,xml.etree.ElementTree as E,urllib.parse,re,concurrent.futures
u='https://crex.com/crex_sitemap/team.xml'
headers={'User-Agent':'Mozilla/5.0'}
r=urllib.request.urlopen(urllib.request.Request(u,headers=headers),timeout=15);b=r.read();root=E.fromstring(b)
urls=[x.text for x in root.iter() if x.tag.endswith('loc')]
print('status',r.status,'urls',len(urls),'bytes',len(b),flush=True)
names=['Deesa','Kushinagar Lions','Jsk Shashank Adventure','Challengers Ghaziabad','Titans Ghaziabad','Guru Gobind Singh Study Circle']
for name in names:
 slug=name.lower().replace(' ','-')
 matches=[u for u in urls if slug in u.lower()]
 print(name,matches[:20],flush=True)
