import urllib.request,html,re
url='https://www.cricbuzz.com/cricket-team/lahore-lions/293'
r=urllib.request.urlopen(urllib.request.Request(url,headers={'User-Agent':'Mozilla/5.0'}),timeout=15);h=r.read().decode('utf-8','replace').replace('\\"','"');print(r.status,r.geturl(),len(h))
for term in ['"teamInfo"','"teamName":"Lahore Lions"','"teamSName":"LHL"']:
 i=h.find(term);print(term,i,h[max(0,i-200):i+350])
