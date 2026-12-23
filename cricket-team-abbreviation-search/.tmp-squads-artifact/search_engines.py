import urllib.request,urllib.parse,concurrent.futures
qs=['"Tasmanian Tigers" cricket short name','"Queensland Bulls" cricket abbreviation','"Western Province" cricket team short name','"Maldives" cricket abbreviation MDV MALD','"Pirates Cc" cricket PC PCC','"Barisal Division" cricket team abbreviation']
urls=[url for q in qs for url in ['https://www.bing.com/search?q='+urllib.parse.quote(q),'https://html.duckduckgo.com/html/?q='+urllib.parse.quote(q)]]
def get(u):
 try:
  r=urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0'}),timeout=12); b=r.read(20000).decode('utf-8','replace'); return r.status,r.geturl(),len(b),b[:160].replace('\n',' ')
 except Exception as e:return type(e).__name__,str(e)
with concurrent.futures.ThreadPoolExecutor(max_workers=8) as ex:
 for u,x in zip(urls,ex.map(get,urls)): print(u[:55],x,flush=True)
