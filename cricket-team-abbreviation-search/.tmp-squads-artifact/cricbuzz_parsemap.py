import urllib.request,re,json,html
u='https://www.cricbuzz.com/cricket-team/uganda/44'
h=urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0'}),timeout=15).read().decode('utf-8','replace')
for pat in ['teamList','teamSName']:
 print(pat,'count',h.count(pat))
 i=0
 while True:
  i=h.find(pat,i)
  if i<0:break
  print(h[max(0,i-120):i+500]);i+=len(pat)
