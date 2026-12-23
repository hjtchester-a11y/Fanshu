import urllib.request,json
u='https://crex.com/api/search/redisearch'
for term in ['Tasmanian Tigers','Queensland Bulls','Maldives','Pirates Cc']:
 req=urllib.request.Request(u,data=json.dumps({'exp':term}).encode(),headers={'User-Agent':'Mozilla/5.0','Content-Type':'application/json','platform':'web-crex'})
 try:
  r=urllib.request.urlopen(req,timeout=20); raw=r.read(); print('\n',term,r.status,len(raw),raw[:2000].decode('utf-8','replace'))
 except Exception as e: print('\n',term,type(e).__name__,e)
