import urllib.request,re,html,concurrent.futures
urls=['https://crex.com/team/nepal-a-1GD','https://crex.com/team/nairobi-lions-1M1','https://crex.com/team/central-smashers-DI','https://crex.com/team/bhutan-Z9','https://crex.com/team/maldives-IQ','https://crex.com/team/bahrain-PM','https://crex.com/team/western-province-J7']
def read(u):
 try:
  r=urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0'}),timeout=15);h=html.unescape(r.read().decode('utf-8','replace')).replace('&q;','"'); ident=u.rsplit('-',1)[1];vals=sorted(set(re.findall(r'"f_key":"'+re.escape(ident)+r'","n":"([^"]+)","sn":"([^"]+)"',h)));return u,r.status,vals
 except Exception as e:return u,type(e).__name__,str(e)
with concurrent.futures.ThreadPoolExecutor(max_workers=7) as ex:
 for x in ex.map(read,urls):print(x,flush=True)
