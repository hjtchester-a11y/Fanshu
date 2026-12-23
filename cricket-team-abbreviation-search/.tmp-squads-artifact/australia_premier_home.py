import urllib.request,re,html
u='https://www.vicpremiercricket.com.au/';h=urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0'}),timeout=20).read().decode('utf-8','replace')
print('length',len(h))
for n in ['Camberwell Magpies','Richmond','Carlton','Northcote','Ringwood','Dandenong','Essendon','Melbourne University','Kingston Hawthorn','St Kilda','Geelong','Footscray','Casey South Melbourne','Frankston Peninsula','Greenvale Kangaroos','Melbourne']:
 matches=[m.start() for m in re.finditer(re.escape(n),h,re.I)];print('\n',n,len(matches))
 for i in matches[:2]: print(ascii(h[max(0,i-200):i+300]))
for match in re.findall(r'https?[^"\s<>]*playhq[^"\s<>]*',h,re.I)[:15]: print('PLAYHQ',html.unescape(match))
