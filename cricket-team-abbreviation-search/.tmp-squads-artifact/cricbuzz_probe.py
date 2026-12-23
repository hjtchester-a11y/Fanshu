import urllib.request
u='https://www.cricbuzz.com/cricket-team/league'
q=urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0'})
try:
 r=urllib.request.urlopen(q,timeout=15); h=r.read().decode('utf-8','replace'); print(r.status,r.geturl(),len(h)); print('title',h[h.find('<title'):h.find('</title>')+8]);
 for name in ['Tasmanian Tigers','Queensland Bulls','Goa','Uganda','Jersey','Italy','Maldives','Western Province','Pirates Cc','Barisal Division','BSV Britannia','RC Dresden','HSBC']:
  print(name,h.lower().find(name.lower()))
 print(h[h.find('Tasmanian Tigers')-200:h.find('Tasmanian Tigers')+500] if 'Tasmanian Tigers' in h else 'no snippet')
except Exception as e: print(type(e).__name__,e)
