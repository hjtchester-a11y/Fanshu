import urllib.request,html
u='https://crex.com/team/central-smashers-DI'
r=urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0'}),timeout=15)
h=html.unescape(r.read().decode('utf-8','replace')).replace('&q;','"').replace('&a;','&')
i=h.casefold().find('southern hitters')
print(r.status,r.geturl(),len(h),i,flush=True)
print(h[max(0,i-250):i+400] if i>=0 else 'no exact name on page',flush=True)
