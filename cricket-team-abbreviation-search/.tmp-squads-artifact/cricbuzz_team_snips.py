import urllib.request
u='https://www.cricbuzz.com/cricket-team'
r=urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0'}),timeout=15); h=r.read(300000).decode('utf-8','replace');
for n in ['Uganda','Jersey','India','Goa']:
 i=h.lower().find(n.lower()); print('\n',n,i,'\n',h[i-500:i+800])
