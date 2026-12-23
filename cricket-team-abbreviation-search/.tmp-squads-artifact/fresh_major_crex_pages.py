import urllib.request,re,concurrent.futures,html
urls=['https://crex.com/team/central-smashers-DI','https://crex.com/team/western-warriors-DL','https://crex.com/team/auckland-53','https://crex.com/team/wellington-57','https://www.cricketwellington.co.nz/blaze-firebirds/our-teams']
def get(u):
 try:
  r=urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0'}),timeout=15);h=r.read().decode('utf-8','replace');hits=[]
  for term in ['Central Smashers','Western Warriors','Malaysia','Auckland','Wellington','short','"sn"','"fn"','"tn"','team_name','Firebirds','Aces']:
   indices=[m.start() for m in re.finditer(re.escape(term),h,re.I)]
   if indices:hits.append((term,len(indices),[(h[max(0,i-100):i+300]) for i in indices[:3]]))
  return u,r.status,r.geturl(),len(h),hits
 except Exception as e:return u,type(e).__name__,str(e)
with concurrent.futures.ThreadPoolExecutor(max_workers=5) as ex:
 for x in ex.map(get,urls):print(ascii(x),flush=True)
