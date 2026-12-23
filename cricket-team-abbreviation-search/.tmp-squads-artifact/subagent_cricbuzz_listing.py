import urllib.request,re,html,concurrent.futures
names=['Ideal Blasters','Meru Thunders','Ideal Titans','Al Kareem','Asn 11','England (cyber)','Pakistan (cyber)','Am Flash','Royal Lions','South','Spartans','Challengers','Rocks','Sindh','Rasasi']
paths=['/cricket-team/domestic','/cricket-team/india','/cricket-team/league','/cricket-team/countries']
def get(path):
 try:
  req=urllib.request.Request('https://www.cricbuzz.com'+path,headers={'User-Agent':'Mozilla/5.0'}); r=urllib.request.urlopen(req,timeout=12); b=r.read().decode('utf-8','replace'); result=[]
  for href,inner in re.findall(r'<a href="([^"]*cricket-team/[^"]*)"[^>]*>(.*?)</a>',b,re.S):
   text=' '.join(html.unescape(re.sub('<[^>]+>',' ',inner)).split())
   if any(n.casefold()==text.casefold() for n in names): result.append((text,href))
  return path,r.status,len(b),result
 except Exception as e:return path,type(e).__name__,str(e)
with concurrent.futures.ThreadPoolExecutor(max_workers=4) as ex:
 for x in ex.map(get,paths): print(x,flush=True)
