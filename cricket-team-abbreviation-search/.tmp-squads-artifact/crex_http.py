import urllib.request,re
b='https://crex.com/'; h=urllib.request.urlopen(urllib.request.Request(b,headers={'User-Agent':'Mozilla/5.0'}),timeout=15).read().decode('utf-8','replace')
src=[x.split('"')[0] for x in re.findall(r'src="([^"]+\.js)"',h) if 'main-es2015' in x][0]
js=urllib.request.urlopen(urllib.request.Request(b+src,headers={'User-Agent':'Mozilla/5.0'}),timeout=20).read().decode('utf-8','replace')
for needle in ['http.get(','this.http.get(','http.post(','this.http.post(']:
 pos=0; hits=0; print('\n'+needle)
 while hits<40:
  i=js.find(needle,pos)
  if i<0: break
  print(js[max(0,i-80):i+180]); pos=i+len(needle); hits+=1
 print('hits shown',hits)
