import urllib.request,html,re
u='https://crex.com/team/gujarat-GX'
for i in range(3):
 try:
  r=urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0'}),timeout=12);h=html.unescape(r.read().decode('utf8','replace')).replace('&q;','"');print('Gujarat',r.status,sorted(set(code for name,code in re.findall(r'"n":"([^"]+)","sn":"([^"]+)"',h) if name=='Gujarat')));break
 except Exception as e:print('attempt',i+1,type(e).__name__,str(e))
