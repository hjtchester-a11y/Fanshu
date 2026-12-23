import urllib.request,json
u='https://crex.com/api/search/redisearch'
req=urllib.request.Request(u,data=json.dumps({'exp':'Tasmanian Tigers'}).encode(),headers={'User-Agent':'Mozilla/5.0','Content-Type':'application/json','platform':'web-crex'})
try:
 r=urllib.request.urlopen(req,timeout=10); raw=r.read(); print('status',r.status,'length',len(raw)); print(raw[:2000].decode('utf-8','replace'))
except Exception as e: print(type(e).__name__,e)
