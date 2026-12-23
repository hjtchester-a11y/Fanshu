import urllib.request,re,html,concurrent.futures
base='https://www.cricbuzz.com'
for path in ['/cricket-team/domestic','/cricket-team/women','/cricket-team/league']:
 try:
  h=urllib.request.urlopen(urllib.request.Request(base+path,headers={'User-Agent':'Mozilla/5.0'}),timeout=15).read().decode('utf-8','replace')
 except Exception as e: print(path,e);continue
 print('\nPAGE',path)
 for href,inner in re.findall(r'<a href="([^"]*/cricket-team/[^"]*|/cricket-team/[^"]*)"[^>]*>(.*?)</a>',h,re.S):
  txt=' '.join(html.unescape(re.sub('<[^>]+>',' ',inner)).split())
  if txt and any(k in txt.casefold() for k in ['western province','ideal blasters','meru thunders','goa w','msc frankfurt','al kareem','royal lions','challengers','sindh','rasasi']): print(href,txt[:100])
