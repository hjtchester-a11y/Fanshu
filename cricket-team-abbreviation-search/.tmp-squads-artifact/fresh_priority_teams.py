import urllib.request,re,html,concurrent.futures
urls=['https://crex.com/team/queensland-FU','https://crex.com/team/tasmania-FV','https://crex.com/team/western-province-J7']
def get(u):
 try:
  r=urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0'}),timeout=15);h=r.read().decode('utf-8','replace');n=html.unescape(h).replace('&q;','"').replace('&s;',"'")
  pairs=re.findall(r'"f_key":"([^"]+)","n":"([^"]+)","sn":"([^"]+)"',n)
  target=u.rsplit('-',1)[1];actual=sorted(set(x for x in pairs if x[0]==target))
  aliases=re.findall(r'"fr":"([^"]+)"',n)
  return u,r.status,actual,sorted(set(aliases))[:12]
 except Exception as e:return u,type(e).__name__,str(e)
with concurrent.futures.ThreadPoolExecutor(max_workers=3) as ex:
 for x in ex.map(get,urls):print(x,flush=True)
