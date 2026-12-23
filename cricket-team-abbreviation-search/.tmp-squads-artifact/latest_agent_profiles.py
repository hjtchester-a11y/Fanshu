import urllib.request,re,html,concurrent.futures
urls=['https://crex.com/team/bahrain-PM','https://crex.com/team/bhutan-Z9','https://crex.com/team/central-smashers-DI','https://crex.com/team/maldives-IQ','https://crex.com/team/nairobi-lions-1M1','https://crex.com/team/nepal-a-1GD','https://crex.com/team/usa-u19-TE','https://crex.com/team/western-province-J7','https://crex.com/team/sindh-74','https://crex.com/team/north-west-dragons-JE']
def get(u):
 try:
  res=urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0'}),timeout=20)
  n=html.unescape(res.read().decode('utf-8','replace')).replace('&q;','"').replace('&s;',"'")
  target=u.rsplit('-',1)[1];ps=re.findall(r'"f_key":"([^"]+)","n":"([^"]+)","sn":"([^"]+)"',n)
  return u,res.status,sorted(set(x for x in ps if x[0]==target)),n.find('Malaysia')
 except Exception as e:return u,type(e).__name__,str(e)
with concurrent.futures.ThreadPoolExecutor(max_workers=8) as ex:
 for row in ex.map(get,urls):print(row,flush=True)
