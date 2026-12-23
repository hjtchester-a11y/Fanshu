import urllib.request,re,html
base='https://www.cricbuzz.com'
for name,path in [('Western Province','/cricket-team/western-province/917'),('Meru Thunders','/cricket-team/meru-thunders/3985'),('Rocks','/cricket-team/rocks/928'),('South','/cricket-team/south/403'),('Goa','/cricket-team/goa/253')]:
 try:
  r=urllib.request.urlopen(urllib.request.Request(base+path,headers={'User-Agent':'Mozilla/5.0'}),timeout=15); h=r.read().decode('utf-8','replace'); z=h.replace('\\"','"')
  pat=r'"teamInfo":\{"teamId":\d+,"teamName":"([^"]+)","teamSName":"([^"]+)"'
  ms=re.findall(pat,z)
  match=[x for x in ms if x[0].casefold()==name.casefold()]
  print(name,r.status,r.geturl(),'matches',match,'size',len(h),flush=True)
 except Exception as e: print(name,type(e).__name__,e,flush=True)
