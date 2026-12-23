import urllib.request
u='https://www.cricbuzz.com/cricket-team/league'
h=urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0'}),timeout=20).read().decode('utf-8','replace')
for name in ['Pirates Cc','Tasmanian Tigers','Goa','HSBC','Western Province','Uganda','Barisal Division','Jersey','Italy','Queensland Bulls','Maldives','BSV Britannia','RC Dresden']:
 print('\n',name,'count',h.lower().count(name.lower()))
 start=0; shown=0
 while shown<3:
  i=h.lower().find(name.lower(),start)
  if i<0: break
  print(h[max(0,i-220):i+300]); start=i+len(name); shown+=1
