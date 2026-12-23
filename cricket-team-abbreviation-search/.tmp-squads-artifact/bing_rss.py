import urllib.request,urllib.parse
queries=['"Sindh" cricket abbreviation team','"Sindh" "teamSName" cricket','"Goa W" cricket abbreviation','"USA U19" cricket short name','"MSC Frankfurt" cricket short name']
for q in queries:
 u='https://www.bing.com/search?format=rss&q='+urllib.parse.quote(q)
 try:
  r=urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0'}),timeout=15); b=r.read().decode('utf-8','replace'); print('\nQUERY',q,'status',r.status,'len',len(b),'\n',b[:1200],flush=True)
 except Exception as e: print(q,type(e).__name__,e,flush=True)
