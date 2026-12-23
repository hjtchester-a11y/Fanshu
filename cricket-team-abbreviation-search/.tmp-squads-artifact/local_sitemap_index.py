import urllib.request,xml.etree.ElementTree as E,re,concurrent.futures
urls=['https://crex.com/robots.txt','https://crex.com/sitemap.xml','https://crex.com/crex_sitemap/team.xml']
h={'User-Agent':'Mozilla/5.0'}
def get(u):
 try:
  r=urllib.request.urlopen(urllib.request.Request(u,headers=h),timeout=10);b=r.read(400000).decode('utf-8','replace');return u,r.status,len(b),b[:1500],b[-500:]
 except Exception as e:return u,type(e).__name__,str(e)
with concurrent.futures.ThreadPoolExecutor(max_workers=3) as ex:
 for x in ex.map(get,urls):print(ascii(x),flush=True)
