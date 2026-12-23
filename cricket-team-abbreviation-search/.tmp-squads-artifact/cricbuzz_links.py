import urllib.request,re,html
u='https://www.cricbuzz.com/cricket-team'
h=urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0'}),timeout=15).read(250000).decode('utf-8','replace')
for url,name in re.findall(r'<a href="([^"]*cricket-team/[^"]*)"[^>]*>.*?<span class="text-base flex items-center">(.*?)</span>',h,re.S):
 n=html.unescape(re.sub('<.*?>','',name))
 if any(x.lower() in n.lower() for x in ['Uganda','Jersey','Italy','Maldives','Tasman','Queensland','Western Province','Goa','Barisal']): print(n,url)
