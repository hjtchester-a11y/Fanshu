import urllib.request,re,html,concurrent.futures
base='https://www.cricbuzz.com'
paths=['/cricket-team/women','/cricket-team/domestic','/cricket-team/south-africa/11','/cricket-team/usa','/cricket-team/germany','/cricket-team/india','/cricket-team/league']
def get(p):
 try:
  r=urllib.request.urlopen(urllib.request.Request(base+p,headers={'User-Agent':'Mozilla/5.0'}),timeout=18); b=r.read().decode('utf-8','replace'); return p,r.status,r.geturl(),b
 except Exception as e:return p,type(e).__name__,str(e)
for p,st,url,b in concurrent.futures.ThreadPoolExecutor(max_workers=7).map(get,paths):
 print('\nPAGE',p,st,url, len(b) if isinstance(b,str) else b)
 if isinstance(b,str):
  links=re.findall(r'<a href="([^"]*cricket-team/[^"]*)"[^>]*>(.*?)</a>',b,re.S)
  for href,inner in links:
   txt=' '.join(html.unescape(re.sub('<[^>]+>',' ',inner)).split())
   if txt and not txt.lower() in ['teams','international','domestic','league','women']:
    if any(x.lower() in txt.lower() for x in ['Goa','USA','Frankfurt','Spart','challeng','South','Rasasi','Rocks','Sindh','Domestic']): print(txt[:150],href)
  for n in ['Goa W','Goa Women','USA U19','MSC Frankfurt','Spartans','Challengers','South','Rasasi','Rocks','Sindh']:
   i=b.lower().find(n.lower())
   if i>=0: print('TEXT',n,b[max(0,i-100):i+250])
