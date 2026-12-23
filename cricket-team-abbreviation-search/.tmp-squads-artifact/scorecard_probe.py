import urllib.request
u='https://www.cricbuzz.com/live-cricket-scorecard/178283/jer-vs-uga-10th-match-icc-cricket-world-cup-qualifier-play-off-2026'
r=urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0'}),timeout=20)
print('status',r.status,'lenHeader',r.headers.get('Content-Length'),'enc',r.headers.get('Content-Encoding'),flush=True)
h=r.read(500000).decode('utf-8','replace')
print('read',len(h),'title',h[h.find('<title'):h.find('</title>')+8],flush=True)
for name in ['Jersey','Uganda','JER','UGA','jer','uga']:
 i=h.find(name); print('\n',name,i,h[max(0,i-120):i+250],flush=True)
