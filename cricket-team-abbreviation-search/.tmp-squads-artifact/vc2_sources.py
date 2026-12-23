import urllib.request,urllib.parse,json,concurrent.futures,re,html
names=['Goa W','USA U19','MSC Frankfurt','Spartans','Challengers','South','Rasasi','Rocks','Sindh']
def fetch(item):
 typ,url,data=item
 try:
  req=urllib.request.Request(url,data=data,headers={'User-Agent':'Mozilla/5.0','Content-Type':'application/json','platform':'web-crex'})
  r=urllib.request.urlopen(req,timeout=12); body=r.read(1500000).decode('utf-8','replace')
  return typ,url,r.status,body
 except Exception as e:return typ,url,type(e).__name__,str(e)
items=[(n,'https://crex.com/api/search/redisearch',json.dumps({'exp':n}).encode()) for n in names]
items+=[('Cricbuzz root','https://www.cricbuzz.com/cricket-team',None)]
for typ,url,status,body in concurrent.futures.ThreadPoolExecutor(max_workers=10).map(fetch,items):
 print('\nITEM',typ,status,url,flush=True)
 if typ=='Cricbuzz root' and status==200:
  links=re.findall(r'<a[^>]+href="([^"]+)"[^>]*>(.*?)</a>',body,re.S)
  for href,content in links:
   text=html.unescape(re.sub('<[^>]+>',' ',content)); text=' '.join(text.split())
   if '/cricket-team' in href and (len(href.split('/'))<4 or any(n.lower() in text.lower() for n in names)): print(text[:120],href)
 else: print(body[:200])
