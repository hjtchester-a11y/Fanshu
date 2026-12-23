import urllib.request,re,html,concurrent.futures
urls=['https://crex.com/team/england-a-women-14D','https://crex.com/team/india-a-women-PF']
def f(u):
 try:
  r=urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0'}),timeout=15);h=html.unescape(r.read().decode('utf-8','replace')).replace('&q;','"');key=u.rsplit('-',1)[1];m=re.findall(r'"f_key":"([^"]+)","n":"([^"]+)","sn":"([^"]+)"',h);return u,sorted(set(a for a in m if a[0]==key))
 except Exception as e:return u,str(e)
with concurrent.futures.ThreadPoolExecutor(max_workers=2) as ex:
 for x in ex.map(f,urls):print(x)
