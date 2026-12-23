import urllib.request,re,html
u='https://www.cricbuzz.com/cricket-team'
h=urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0'}),timeout=15).read(300000).decode('utf-8','replace')
links=re.findall(r'<a href="([^"]*cricket-team/[^"]*)"[^>]*>(.*?)</a>',h,re.S)
for href,inner in links:
 text=html.unescape(re.sub('<[^>]+>',' ',inner)); text=' '.join(text.split())
 if any(x in text.lower() for x in ['uganda','jersey','italy']): print(href,text[:220])
