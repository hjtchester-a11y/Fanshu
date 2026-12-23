import urllib.request, json, concurrent.futures, re, html
names=['Deesa','Kushinagar Lions','Jsk Shashank Adventure','Challengers Ghaziabad','Titans Ghaziabad','Guru Gobind Singh Study Circle']
headers={'User-Agent':'Mozilla/5.0'}
def crex(n):
 u='https://crex.com/api/search/redisearch'
 try:
  r=urllib.request.urlopen(urllib.request.Request(u,data=json.dumps({'exp':n}).encode(),headers={**headers,'Content-Type':'application/json','platform':'web-crex'}),timeout=10)
  return n,r.status,r.read(1500).decode('utf-8','replace')
 except Exception as e:return n,type(e).__name__,str(e)
with concurrent.futures.ThreadPoolExecutor(max_workers=6) as ex:
 for x in ex.map(crex,names):print('CREX',x,flush=True)
def page(p):
 u='https://www.cricbuzz.com'+p
 try:
  r=urllib.request.urlopen(urllib.request.Request(u,headers=headers),timeout=15);b=r.read().decode('utf-8','replace');z=html.unescape(b.replace('\\"','"'));return p,r.status,len(b),[(n,z.casefold().find(n.casefold())) for n in names]
 except Exception as e:return p,type(e).__name__,str(e)
with concurrent.futures.ThreadPoolExecutor(max_workers=4) as ex:
 for x in ex.map(page,['/cricket-team','/cricket-team/domestic','/cricket-team/league','/cricket-team/women']):print('CRICBUZZ',x,flush=True)
