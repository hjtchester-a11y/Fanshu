import urllib.request,re,html,concurrent.futures
us=['https://crex.com/team/uganda-HO','https://crex.com/team/jersey-6Y','https://crex.com/team/maldives-IQ','https://crex.com/team/bahrain-PM','https://crex.com/team/gujarat-GX']
def f(u):
 try:
  h=urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0'}),timeout=15).read().decode('utf-8','replace');h=html.unescape(h).replace('&q;','"').replace('&a;','&');key=u.rsplit('-',1)[-1];m=re.findall(r'"f_key":"'+re.escape(key)+r'","n":"([^"]+)","sn":"([^"]+)"',h);return u,list(dict.fromkeys(m))
 except Exception as e:return u,str(e)
with concurrent.futures.ThreadPoolExecutor(max_workers=5) as ex:
 for x in ex.map(f,us):print(x)
