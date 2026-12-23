import urllib.request,re,concurrent.futures
base='https://www.cricbuzz.com'; paths=['/cricket-team','/cricket-team/domestic','/cricket-team/women','/cricket-team/league']
def get(p):
 r=urllib.request.urlopen(urllib.request.Request(base+p,headers={'User-Agent':'Mozilla/5.0'}),timeout=20); return p,r.status,r.read().decode('utf-8','replace')
for p,status,b in concurrent.futures.ThreadPoolExecutor(max_workers=4).map(get,paths):
 print('\n',p)
 for m in re.finditer(r'"teamName":"([^"]+)","teamSName":"([^"]+)"',b):
  nm,code=m.groups()
  if any(q in nm.casefold() for q in ['usa','united states','goa','frankfurt','challeng','spartan','rasasi','rocks','sindh','south']): print(nm,code)
