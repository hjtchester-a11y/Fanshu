import urllib.request,re,html,json
u='https://www.cricbuzz.com/cricket-team'
r=urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0'}),timeout=20)
h=r.read().decode('utf-8','replace')
print('page',r.status,r.geturl(),len(h))
for name in ['South','Sindh','Goa','Italy','Uganda','Jersey','South Africa','South Zone']:
 print('\nNAME',name,'occurrences',len(list(re.finditer(re.escape(name),h,re.I))))
 for m in list(re.finditer(re.escape(name),h,re.I))[:2]: print(h[max(0,m.start()-120):m.start()+280])
# extract embedded JSON-ish `teamList` context
for m in re.finditer('teamList',h):
 print('\nTEAMLIST',h[m.start()-100:m.start()+800]); break
