import urllib.request
urls=[
'https://www.cricbuzz.com/live-cricket-scores/178283/jer-vs-uga-10th-match-icc-cricket-world-cup-qualifier-play-off-2026',
'https://www.cricbuzz.com/live-cricket-scores/178280/can-vs-ita-9th-match-icc-cricket-world-cup-qualifier-play-off-2026',
'https://www.cricbuzz.com/live-cricket-scores/185697/mdv-vs-bhr-5th-match-gelephu-mens-t20i-series-2026']
for u in urls:
 try:
  r=urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0'}),timeout=15); h=r.read().decode('utf-8','replace'); print('\n',r.status,r.geturl(),len(h));
  for name in ['Uganda','Jersey','Italy','Maldives','JER','UGA','ITA','MDV']:
   i=h.find(name)
   if i>=0: print(name, h[max(0,i-80):i+180])
 except Exception as e: print('ERROR',type(e).__name__,e)
