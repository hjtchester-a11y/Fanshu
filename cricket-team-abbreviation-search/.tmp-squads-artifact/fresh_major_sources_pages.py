import urllib.request,concurrent.futures,re
urls=['https://www.cricbuzz.com/cricket-team/auckland/186','https://www.cricbuzz.com/cricket-team/wellington/314','https://crex.com/','https://www.fancode.com/search?q=Central%20Smashers','https://www.crictracker.com/search/?q=Central%20Smashers','https://aucklandcricket.co.nz/','https://www.firebirds.co.nz/']
def get(u):
 try:
  r=urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0'}),timeout=12);h=r.read().decode('utf-8','replace');z=h.replace('\\"','"');hits=[]
  for term in ['Auckland Aces','Wellington Firebirds','Central Smashers','Western Warriors Malaysia','Aces','Firebirds','teamInfo','Smashers']:
   i=z.lower().find(term.lower())
   if i>=0:hits.append((term,z[max(0,i-80):i+200]))
  return u,r.status,r.geturl(),len(h),hits
 except Exception as e:return u,type(e).__name__,str(e)
with concurrent.futures.ThreadPoolExecutor(max_workers=7) as ex:
 for x in ex.map(get,urls):print(ascii(x),flush=True)
