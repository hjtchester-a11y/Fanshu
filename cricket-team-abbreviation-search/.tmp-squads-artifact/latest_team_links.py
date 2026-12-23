import urllib.request,re,html
u='https://www.cricbuzz.com/cricket-team/domestic';h=urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0'}),timeout=15).read().decode('utf-8','replace')
for href,inner in re.findall(r'<a href="([^"]*/cricket-team/[^"]*|/cricket-team/[^"]*)"[^>]*>(.*?)</a>',h,re.S):
 t=' '.join(html.unescape(re.sub('<[^>]+>',' ',inner)).split())
 if t.casefold() in ['lahore lions','meru thunders']:print(href,t)
