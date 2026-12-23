import urllib.request,re
u='https://crex.com/cricket-live-score/ns-vs-ww-final-mca-super-series-mens-50-overs-2025-match-updates-UVX'
r=urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0'}),timeout=15);h=r.read().decode('utf-8','replace');z=h.replace('&q;','"')
print('url',u,'status',r.status,'len',len(h))
for term in ['Malaysia','Kuala','Bayuemas','Selangor','Western Warriors','"n":"Western Warriors"','"n":"MCA']:
 positions=[m.start() for m in re.finditer(re.escape(term),z,re.I)]
 print('term',term,'count',len(positions))
 for i in positions[:2]:print(ascii(z[max(0,i-100):i+250]))
