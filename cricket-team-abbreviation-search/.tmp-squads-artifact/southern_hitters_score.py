import urllib.request,html,re,sys
sys.stdout.reconfigure(encoding='utf-8')
u='https://crex.com/cricket-live-score/cs-vs-soh-3rd-place-playoff-mca-super-series-mens-50-overs-2025-match-updates-UVW'
r=urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0'}),timeout=20)
h=html.unescape(r.read().decode('utf-8','replace')).replace('&q;','"').replace('&a;','&')
print('status',r.status,'url',r.geturl(),'length',len(h))
for pattern in [r'"n":"Southern Hitters","sn":"([^"]+)"',r'"f_key":"[^"]+","n":"Southern Hitters","sn":"([^"]+)"']:
 print('pattern',re.findall(pattern,h))
i=h.find('Southern Hitters'); print('snippet',repr(h[max(0,i-140):i+350]))
