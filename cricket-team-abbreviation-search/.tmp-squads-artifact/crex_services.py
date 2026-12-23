import urllib.request,re
b='https://crex.com/'; h=urllib.request.urlopen(urllib.request.Request(b,headers={'User-Agent':'Mozilla/5.0'}),timeout=15).read().decode('utf-8','replace')
src=[x.split('"')[0] for x in re.findall(r'src="([^"]+\.js)"',h) if 'main-es2015' in x][0]
js=urllib.request.urlopen(urllib.request.Request(b+src,headers={'User-Agent':'Mozilla/5.0'}),timeout=20).read().decode('utf-8','replace')
for needle in ['searchUrl','baseNewUrl','searchService','teamSearch','mapping/getHomeMapData']:
 print('\n',needle,'count',js.count(needle)); pos=0
 for k in range(min(6,js.count(needle))):
  i=js.find(needle,pos); print(js[max(0,i-200):i+350]); pos=i+len(needle)
