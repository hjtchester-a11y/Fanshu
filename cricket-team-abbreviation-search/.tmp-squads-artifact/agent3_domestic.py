import urllib.request,re,json,html
u='https://www.cricbuzz.com/cricket-team/domestic'
req=urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0'})
r=urllib.request.urlopen(req,timeout=20)
h=r.read().decode('utf-8','replace')
print('PAGE',r.status,r.geturl(),len(h))
for term in ['Tasmanian','Tasmania','Queensland','Barisal','Barishal','Western Province']:
 print('\nTERM',term,'count',h.count(term))
 for m in list(re.finditer(re.escape(term),h,re.I))[:8]: print(h[max(0,m.start()-200):m.start()+300])
links=re.findall(r'<a href="([^"]*cricket-team/[^"]*)"[^>]*>(.*?)</a>',h,re.S)
print('\nEXACT LINKS')
for href,inner in links:
 text=html.unescape(re.sub('<[^>]+>',' ',inner)); text=' '.join(text.split())
 if any(x in text.lower() for x in ['tasman','queensland','barisal','barishal','western province']): print(href,text)
# escaped to unescaped snippets and exact team fields
plain=h.replace('\\"','"')
print('\nTEAM FIELDS')
for m in re.finditer(r'\{"teamId":\d+,"teamName":"([^"]+)","teamSName":"([^"]+)"',plain):
 if any(x in m.group(1).lower() for x in ['tasman','queensland','barisal','barishal','western province']): print(m.group(0))
