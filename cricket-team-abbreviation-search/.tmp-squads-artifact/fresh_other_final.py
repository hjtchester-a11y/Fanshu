import urllib.request,re,concurrent.futures,urllib.parse
names=['Strikers','Millionaires','Rani Laxmi Bai X1 W','Ag Sports W']
urls=['https://www.cricbuzz.com/cricket-team/league']+['https://cricheroes.com/search?q='+urllib.parse.quote(n) for n in names]
def get(u):
 try:
  r=urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0'}),timeout=12);h=r.read().decode('utf-8','replace');z=h.replace('\\"','"');matches=[]
  for n,c in re.findall(r'"teamName":"([^"]+)","teamSName":"([^"]+)"',z):
   if n.casefold() in [x.casefold() for x in names]:matches.append((n,c))
  print(u,r.status,len(h),'codes',sorted(set(matches)),flush=True)
 except Exception as e:print(u,type(e).__name__,str(e),flush=True)
with concurrent.futures.ThreadPoolExecutor(max_workers=5) as ex:list(ex.map(get,urls))
