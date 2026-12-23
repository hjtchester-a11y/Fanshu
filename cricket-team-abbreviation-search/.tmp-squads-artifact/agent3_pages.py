import urllib.request,concurrent.futures,re,json
urls=['https://www.cricbuzz.com/cricket-team/pakistan/3','https://www.cricbuzz.com/cricket-team/india/2','https://www.cricbuzz.com/cricket-team/league']
def fetch(u):
 try:
  r=urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0'}),timeout=15); h=r.read().decode('utf-8','replace');
  names=['Sindh','Goa W','South','Spartans','Challengers','Rasasi','Rocks']
  return r.status,r.geturl(),len(h),{n:len(re.findall(re.escape(n),h,re.I)) for n in names},[(m.group(0)) for m in re.finditer(r'.{0,100}teamName.{0,200}',h) if 'Sindh' in m.group(0)][:2]
 except Exception as e:return type(e).__name__,str(e)
with concurrent.futures.ThreadPoolExecutor(max_workers=3) as ex:
 for u,x in zip(urls,ex.map(fetch,urls)):print(u,x,flush=True)
