import urllib.request,re,concurrent.futures,html
urls=['https://www.vicpremiercricket.com.au/mens-competition','https://www.vicpremiercricket.com.au/clubs/camberwell-magpies','https://www.playhq.com/cricket-australia/org/victorian-premier-cricket/summer-202627/af17accd','https://www.vicpremiercricket.com.au/clubs/richmond']
def get(u):
 try:
  r=urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0'}),timeout=15);h=r.read().decode('utf-8','replace');z=html.unescape(h)
  print('\nPAGE',u,r.status,r.geturl(),len(z),flush=True)
  for term in ['Camberwell Magpies','Camberwell','Abbreviation','shortName','shortname','teamCode','short name','1st XI','Premier First','1st XI','First XI']:
   positions=[m.start() for m in re.finditer(re.escape(term),z,re.I)]
   if positions:
    print(term,'count',len(positions),'context',ascii(z[max(0,positions[-1]-100):positions[-1]+220]),flush=True)
 except Exception as e:print(u,type(e).__name__,str(e),flush=True)
with concurrent.futures.ThreadPoolExecutor(max_workers=4) as ex:list(ex.map(get,urls))
