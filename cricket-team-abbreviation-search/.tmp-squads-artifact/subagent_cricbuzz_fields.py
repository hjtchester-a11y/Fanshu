import urllib.request,re,json,html
names=['Ideal Blasters','Meru Thunders','Ideal Titans','Al Kareem','Asn 11','England (cyber)','Pakistan (cyber)','Am Flash','Royal Lions','South','Spartans','Challengers','Rocks','Sindh','Rasasi']
for path in ['/cricket-team/india','/cricket-team/domestic','/cricket-team/league','/cricket-team/countries']:
 try:
  u='https://www.cricbuzz.com'+path;r=urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0'}),timeout=15); b=r.read(500000).decode('utf-8','replace'); print('\nPAGE',r.geturl(),len(b))
  for name in names:
   i=b.lower().find(name.lower())
   if i>=0: print(name,repr(b[max(i-180,0):i+330]))
  for m in re.finditer(r'"teamName":"([^"]+)"\s*,\s*"teamSName":"([^"]+)"',b):
   if any(t.casefold() in m.group(1).casefold() for t in names): print('TEAMINFO',m.group(1),m.group(2))
 except Exception as e:print('ERROR',path,type(e).__name__,e)
