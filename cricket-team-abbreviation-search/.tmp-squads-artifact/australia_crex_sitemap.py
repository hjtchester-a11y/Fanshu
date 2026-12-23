import urllib.request,re,xml.etree.ElementTree as E
u='https://crex.com/crex_sitemap/team.xml'; h=urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0'}),timeout=20).read();root=E.fromstring(h);locs=[x.text for x in root.iter() if x.tag.endswith('loc')]
for term in ['camberwell','richmond','carlton','northcote','ringwood','dandenong','essendon','melbourne-university','kingston-hawthorn','st-kilda','geelong','footscray','casey-south','frankston','greenvale','melbourne']:
 found=[x for x in locs if term in x.lower()];print(term,len(found),found[:8])
