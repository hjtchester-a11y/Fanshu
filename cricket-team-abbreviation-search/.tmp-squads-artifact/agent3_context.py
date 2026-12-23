import urllib.request,re
u='https://www.cricbuzz.com/cricket-team/league'; h=urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0'}),timeout=15).read().decode('utf-8','replace')
for term in ['Sindh','Rocks','Spartans','Challengers']:
 print('\nTERM',term,'count',len(list(re.finditer(term,h,re.I))))
 for m in list(re.finditer(term,h,re.I))[:5]: print(h[max(0,m.start()-180):m.start()+320])
