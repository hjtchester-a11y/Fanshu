import urllib.request,re,concurrent.futures
urls=['https://crex.com/cricket-live-score/auck-vs-wel-final-super-smash-2019-20-match-updates-8DO','https://crex.com/cricket-live-score/cant-vs-wel-23rd-match-super-smash-2025-26-match-updates-WBK','https://crex.com/team/wellington-57/matches','https://www.cricketwellington.co.nz/']
def get(u):
 try:
  r=urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0'}),timeout=15);h=r.read().decode('utf-8','replace');z=h.replace('&q;','"');hits=[]
  for term in ['Firebirds','Auckland Aces','"f_key":"57"','"n":"Wellington"','"fr":']:
   pp=[m.start() for m in re.finditer(re.escape(term),z,re.I)]
   for i in pp[:4]:hits.append(z[max(0,i-150):i+300])
  if 'cricketwellington' in u:
   hits=[z[max(0,i-100):i+250] for i in [m.start() for m in re.finditer('firebird',z,re.I)][-10:]]
  return u,r.status,len(h),hits
 except Exception as e:return u,type(e).__name__,str(e)
with concurrent.futures.ThreadPoolExecutor(max_workers=4) as ex:
 for x in ex.map(get,urls):print(ascii(x),flush=True)
