import urllib.request,re,html
u='https://crex.com/team/central-smashers-DI';h=urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0'}),timeout=15).read().decode('utf-8','replace');h=html.unescape(h).replace('&q;','"')
pairs=re.findall(r'"f_key":"([^"]+)","n":"([^"]+)","sn":"([^"]+)"',h)
print(sorted(set(pairs)))
