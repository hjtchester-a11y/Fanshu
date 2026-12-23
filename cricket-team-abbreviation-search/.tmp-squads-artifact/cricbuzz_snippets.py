import urllib.request
u='https://www.cricbuzz.com/cricket-team/league'
h=urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0'}),timeout=15).read().decode('utf-8','replace')
for term in ['Goa','Uganda','Jersey','Italy','Maldives']:
 i=h.lower().find(term.lower()); print('\nTERM',term,'\n',h[i-450:i+650])
