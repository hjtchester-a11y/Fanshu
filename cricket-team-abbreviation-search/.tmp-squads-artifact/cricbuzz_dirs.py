import urllib.request,re,html,concurrent.futures,json
base='https://www.cricbuzz.com'
paths=['/cricket-team','/cricket-team/domestic','/cricket-team/women','/cricket-team/league']
def get(p):
 try:
  q=urllib.request.Request(base+p,headers={'User-Agent':'Mozilla/5.0'}); r=urllib.request.urlopen(q,timeout=20); b=r.read().decode('utf-8','replace'); return p,b
 except Exception as e:return p,str(e)
with concurrent.futures.ThreadPoolExecutor(max_workers=4) as ex: pages=dict(ex.map(get,paths))
targets=['Ideal Blasters','Meru Thunders','Ideal Titans','Al Kareem','Asn 11','England (cyber)','Pakistan (cyber)','Am Flash','Royal Lions','USA U19','Goa W','MSC Frankfurt','Spartans','Challengers','South','Rasasi','Rocks','Sindh']
for p,b in pages.items():
 print('\nPAGE',p,'size',len(b))
 normalized=b.replace('\\"','"').replace('\\u0026','&')
 for target in targets:
  if target.casefold() in html.unescape(normalized).casefold():
   i=html.unescape(normalized).casefold().find(target.casefold())
   print('HIT',target,repr(normalized[max(0,i-160):i+260]))
 # show matching teamInfo/shortcodes relevant to list
 pat=r'"teamName":"([^"]+)","teamSName":"([^"]+)"'
 for name,code in re.findall(pat,normalized):
  if any(t.casefold()==name.casefold() for t in targets): print('MAP',name,code)
