import urllib.request,xml.etree.ElementTree as E,re,json
url='https://crex.com/crex_sitemap/team.xml'
req=urllib.request.Request(url,headers={'User-Agent':'Mozilla/5.0'})
r=urllib.request.urlopen(req,timeout=20)
b=r.read().decode('utf-8','replace'); print('status',r.status,'size',len(b))
print(b[:350])
locs=re.findall(r'<loc>([^<]+)</loc>',b)
print('team page count',len(locs))
names=['Pirates Cc','Ideal Blasters','Ideal Titans','Al Kareem','Spartans','Challengers','Am Flash','Royal Lions','Rasasi','Goa W','BSV Britannia','RC Dresden','MSC Frankfurt','Sindh','Tasmanian Tigers','Queensland Bulls','Barisal Division','HSBC','England (cyber)','Pakistan (cyber)']
for name in names:
 slug=re.sub(r'[^a-z0-9]+','-',name.casefold()).strip('-')
 hits=[u for u in locs if '/team/'+slug+'-' in u]
 print(name,hits[:8])
