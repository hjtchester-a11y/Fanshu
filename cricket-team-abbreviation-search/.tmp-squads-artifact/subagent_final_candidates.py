import urllib.request,re,html,concurrent.futures
names=['Ideal Blasters','Ideal Titans','Al Kareem','Asn 11','England (cyber)','Pakistan (cyber)','Am Flash','Royal Lions','Spartans','Challengers','Sindh','Rasasi','USA U19','MSC Frankfurt']
paths=['/cricket-team/domestic','/cricket-team/league','/cricket-team','/cricket-team/usa','/cricket-team/usa-u19']
def get(path):
 try:
  u='https://www.cricbuzz.com'+path; r=urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0'}),timeout=15); b=r.read().decode('utf-8','replace'); links=[]
  for href,inner in re.findall(r'<a href="([^"]*cricket-team/[^"]*)"[^>]*>(.*?)</a>',b,re.S):
   text=' '.join(html.unescape(re.sub('<[^>]+>',' ',inner)).split())
   if any(n.casefold()==text.casefold() for n in names): links.append((text,href))
  hits=[]
  for n in names:
   i=b.casefold().find(n.casefold())
   if i>=0: hits.append((n, b[max(0,i-100):i+200]))
  return path,r.status,len(b),links,hits
 except Exception as e:return path,type(e).__name__,str(e)
with concurrent.futures.ThreadPoolExecutor(max_workers=5) as ex:
 for x in ex.map(get,paths): print(x,flush=True)
