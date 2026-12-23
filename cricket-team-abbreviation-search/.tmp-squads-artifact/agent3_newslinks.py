import urllib.request,re,html,concurrent.futures
urls=['https://www.cricbuzz.com/cricket-team/queensland/164','https://www.cricbuzz.com/cricket-team/tasmania/166']
for u in urls:
 try:
  h=urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0'}),timeout=15).read().decode('utf-8','replace')
  print('\nURL',u)
  for m in re.finditer(r'<a[^>]+href="([^"]*cricket-news/[^"]+)"[^>]*>(.*?)</a>',h,re.S):
   text=' '.join(html.unescape(re.sub('<[^>]+>',' ',m.group(2))).split())
   if text: print(m.group(1),text[:300])
 except Exception as e:print(type(e).__name__,str(e))
