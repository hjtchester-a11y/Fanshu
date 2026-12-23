import urllib.request,urllib.parse
for url in ['https://www.cricbuzz.com/search?q=Sindh','https://www.cricbuzz.com/search?q=Goa','https://www.cricbuzz.com/search?q=MSC%20Frankfurt','https://www.cricbuzz.com/cricket-team/sindh/']:
 try:
  r=urllib.request.urlopen(urllib.request.Request(url,headers={'User-Agent':'Mozilla/5.0'}),timeout=10); b=r.read(150000).decode('utf-8','replace'); print(url,r.status,r.geturl(),len(b),b[:100],flush=True)
 except Exception as e: print(url,type(e).__name__,e,flush=True)
