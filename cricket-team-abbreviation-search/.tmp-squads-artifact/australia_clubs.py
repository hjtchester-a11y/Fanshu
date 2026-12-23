import urllib.request,re,concurrent.futures
urls=['https://www.cricketvictoria.com.au/','https://premier.cricketvictoria.com.au/','https://www.vicpremiercricket.com.au/','https://www.playhq.com/sitemap.xml','https://play.cricket.com.au/robots.txt','https://www.cricketvictoria.com.au/robots.txt']
def get(u):
 try:
  r=urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0'}),timeout=12);h=r.read().decode('utf-8','replace');print('\n',u,r.status,r.geturl(),len(h),'premier',h.lower().find('premier cricket'),'playhq',h.lower().find('playhq'),flush=True)
  if 'cricketvictoria.com.au/'==r.geturl().replace('https://www.',''):
   for href,text in re.findall(r'<a[^>]*href="([^"]+)"[^>]*>(.*?)</a>',h,re.I|re.S):
    if 'premier' in href.lower() or 'premier' in text.lower():print('LINK',href,re.sub('<[^>]+>',' ',text)[:100],flush=True)
  if 'robots' in u:print(h[:2000],flush=True)
 except Exception as e:print(u,type(e).__name__,e,flush=True)
with concurrent.futures.ThreadPoolExecutor(max_workers=6) as ex:list(ex.map(get,urls))
