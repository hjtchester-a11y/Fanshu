import urllib.request,re,json,concurrent.futures,html
urls=['https://crex.com/team/central-smashers-DI','https://crex.com/team/western-warriors-DL','https://crex.com/team/auckland-53','https://crex.com/team/wellington-57','https://www.cricketwellington.co.nz/blaze-firebirds/our-teams']
def get(u):
 try:
  r=urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0'}),timeout=15);h=r.read().decode('utf-8','replace');z=h.replace('&q;','"').replace('&a;','&');hits=[]
  for pat in [r'"n":"([^"]+)","sn":"([^"]+)"',r'"fn":"([^"]+)","sn":"([^"]+)"',r'"name":"([^"]+)","shortName":"([^"]+)"']:
   hits.extend(re.findall(pat,z))
  txt=' '.join(re.sub('<[^>]+>',' ',h).split());t=[]
  for term in ['Firebirds','Western Warriors','Central Smashers']:
   for m in list(re.finditer(re.escape(term),txt,re.I))[-5:]:t.append(txt[max(0,m.start()-100):m.start()+200])
  return u,r.status,'explicit_fields',hits[:20],'text',t
 except Exception as e:return u,type(e).__name__,str(e)
with concurrent.futures.ThreadPoolExecutor(max_workers=5) as ex:
 for x in ex.map(get,urls):print(ascii(x),flush=True)
