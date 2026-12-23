import urllib.request,re
base='https://crex.com/'
h=urllib.request.urlopen(urllib.request.Request(base,headers={'User-Agent':'Mozilla/5.0'}),timeout=15).read().decode('utf-8','replace')
src=[x.split('"')[0] for x in re.findall(r'src="([^"]+\.js)"',h) if 'main-es2015' in x][0]
js=urllib.request.urlopen(urllib.request.Request(base+src,headers={'User-Agent':'Mozilla/5.0'}),timeout=20).read().decode('utf-8','replace')
for needle in ['shortName','short_name','teamName','team-name','teamId','/teams','getTeams','getTeam','team/list','teams/']:
    poss=[]; at=0
    while len(poss)<10:
        at=js.find(needle,at)
        if at<0: break
        poss.append(at); at+=len(needle)
    print('\nNEEDLE',needle,'count',js.count(needle))
    for at in poss[:5]: print(js[max(0,at-160):at+260])
