import urllib.request,json,re,concurrent.futures
urls=['https://www.cricbuzz.com/cricket-team/league','https://cricheroes.com/','https://www.fancode.com/','https://www.styxsports.com/']
def get(u):
 try:
  r=urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0'}),timeout=12);h=r.read(500000).decode('utf-8','replace');print('\nURL',u,'STATUS',r.status,'SIZE',len(h),flush=True)
  if 'cricheroes' in u:print(h[:2000],flush=True)
  else:
   z=h.replace('\\"','"');names=['Strikers','Millionaires','Rani Laxmi Bai X1 W','Ag Sports W']
   matches=[(n,c) for n,c in re.findall(r'"teamName":"([^"]+)","teamSName":"([^"]+)"',z) if n.casefold() in [x.casefold() for x in names]]
   print('exact field matches',matches,flush=True)
 except Exception as e:print(u,type(e).__name__,str(e),flush=True)
with concurrent.futures.ThreadPoolExecutor(max_workers=4) as ex:list(ex.map(get,urls))
