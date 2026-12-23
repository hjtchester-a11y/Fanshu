import urllib.request,re,html,concurrent.futures
urls=['https://crex.com/team/usa-u19-TE','https://crex.com/team/sindh-74','https://crex.com/team/tasmania-FV','https://crex.com/team/queensland-FU','https://crex.com/team/north-west-dragons-JE','https://crex.com/team/north-west-warriors-HR','https://www.cricbuzz.com/cricket-team/meru-thunders/3985']
def get(u):
 try:
  r=urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0'}),timeout=18);h=r.read().decode('utf-8','replace'); n=html.unescape(h).replace('&q;','"').replace('\\"','"')
  pairs=re.findall(r'"n":"([^"]+)","sn":"([^"]+)"',n)
  cb=re.findall(r'"teamInfo":\{"teamId":\d+,"teamName":"([^"]+)","teamSName":"([^"]+)"',n)
  first=sorted(set(pairs[:10])); return (u,r.status,'maps',first,'cricbuzz',cb[:2])
 except Exception as e:return (u,type(e).__name__,str(e))
with concurrent.futures.ThreadPoolExecutor(max_workers=7) as ex:
 for x in ex.map(get,urls):print(x,flush=True)
