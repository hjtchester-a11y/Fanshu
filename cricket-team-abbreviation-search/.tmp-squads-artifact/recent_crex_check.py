import urllib.request,re,concurrent.futures,html,openpyxl
s=openpyxl.load_workbook(r'C:\Users\admins003\Desktop\squads.xlsx',data_only=True).active
rows=[(i,str(r[1]),str(r[2])) for i,r in enumerate(s.iter_rows(min_row=2,values_only=True),2) if r[1] is not None and r[2] is not None and str(r[1]).strip().casefold()==str(r[2]).strip().casefold() and (len(str(r[1]).split())>1 or len(str(r[1]))>4)]
u='https://crex.com/crex_sitemap/team.xml';h=urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0'}),timeout=20).read().decode();locs=re.findall(r'<loc>([^<]+)</loc>',h)
candidates=[]
for i,n,c in rows:
 slug=re.sub('[^a-z0-9]+','-',n.casefold()).strip('-')
 hits=[x for x in locs if re.search('/team/'+re.escape(slug)+r'-[^/]+$',x)]
 for x in hits:candidates.append((i,n,x))
print('matching links',len(candidates),flush=True)
def get(x):
 i,n,u=x
 try:
  t=urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0'}),timeout=15).read().decode('utf-8','replace');t=html.unescape(t).replace('&q;','"');code=re.findall(r'"n":"([^"]+)","sn":"([^"]+)"',t)
  exact=sorted(set((name,short) for name,short in code if name.casefold()==n.casefold()))
  return (i,n,u,exact)
 except Exception as e:return(i,n,u,type(e).__name__,str(e))
with concurrent.futures.ThreadPoolExecutor(max_workers=12) as ex:
 for res in ex.map(get,candidates):print(res,flush=True)
