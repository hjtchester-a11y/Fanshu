import urllib.request,re
b='https://crex.com/'; h=urllib.request.urlopen(urllib.request.Request(b,headers={'User-Agent':'Mozilla/5.0'}),timeout=15).read().decode('utf-8','replace')
src=[x.split('"')[0] for x in re.findall(r'src="([^"]+\.js)"',h) if 'main-es2015' in x][0]
js=urllib.request.urlopen(urllib.request.Request(b+src,headers={'User-Agent':'Mozilla/5.0'}),timeout=20).read().decode('utf-8','replace')
for needle in ['this.baseUrl+"/','this.baseUrl+\'/','this.baseUrl+`','https://oc.crickapi.com/']:
 vals=[]; pos=0
 while len(vals)<80:
  i=js.find(needle,pos)
  if i<0: break
  vals.append(js[i:i+120]); pos=i+len(needle)
 print('\nNEEDLE',needle,'hits',len(vals)); print('\n'.join(vals[:40]))
