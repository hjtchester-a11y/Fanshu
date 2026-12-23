import urllib.request,re,html,json
base='https://www.cricbuzz.com'
pages=['/cricket-team','/cricket-team/domestic','/cricket-team/women','/cricket-team/league']
needles=['Goa W','USA U19','MSC Frankfurt','Spartans','Challengers','South','Rasasi','Rocks','Sindh']
for page in pages:
 try:
  resp=urllib.request.urlopen(urllib.request.Request(base+page,headers={'User-Agent':'Mozilla/5.0'}),timeout=20); body=resp.read().decode('utf-8','replace')
 except Exception as e: print('PAGE_ERROR',page,type(e).__name__,e); continue
 print('\nPAGE',page,resp.status,len(body))
 links=re.findall(r'<a href="([^"]*cricket-team/[^"]*)"[^>]*>(.*?)</a>',body,re.S)
 for href,inner in links:
  txt=' '.join(html.unescape(re.sub('<[^>]+>',' ',inner)).split())
  if any(txt.casefold()==n.casefold() for n in needles): print('EXACT',repr(txt),href)
 # extract visible team directory short + names from bundled data with regex around teamInfo objects
 for m in re.finditer(r'\{"teamId":\d+,"teamName":"([^"]+)","teamSName":"([^"]+)"',body):
  name,code=m.group(1),m.group(2)
  if any(name.casefold()==n.casefold() for n in needles): print('DATA',name,code)
