import urllib.request
u='https://www.cricbuzz.com/cricket-team/league';r=urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0'}),timeout=15);h=r.read().decode('utf-8','replace');print(len(h))
for name in ['Royal Lions','Spartans','Challengers','Sindh']:
 i=h.find(name);print('\n',name,i, h[i-300:i+400] if i>=0 else '')
