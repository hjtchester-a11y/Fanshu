import urllib.request,re,html
u='https://www.cricbuzz.com/cricket-team'
h=urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0'}),timeout=15).read(300000).decode('utf-8','replace')
for name in ['Uganda','Jersey','Italy']:
 pattern=r'<a href="([^"]*cricket-team/'+name.lower()+r'/\d+)"[^>]*>(.*?)</a>'
 m=re.search(pattern,h,re.I|re.S)
 print(name,m.group(0)[:700] if m else 'not found')
