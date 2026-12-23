import urllib.request,re,html,json
for u in ['https://www.cricbuzz.com/cricket-team','https://www.cricbuzz.com/cricket-team/india','https://www.cricbuzz.com/cricket-team/domestic']:
 try:
  r=urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0'}),timeout=15); b=r.read(300000).decode('utf-8','replace'); print('\nURL',r.geturl(),'len',len(b),'target hits',[(x,b.lower().find(x.lower())) for x in ['Ideal Blasters','Meru Thunders','Ideal Titans','Al Kareem','Asn 11','England','Pakistan','Am Flash','Royal Lions','South','Spartans','Challengers','Rocks','Sindh','Rasasi']]);
  for href,inner in re.findall(r'<a href="([^"]*cricket-team/[^"]*)"[^>]*>(.*?)</a>',b,re.S):
   text=' '.join(html.unescape(re.sub('<[^>]+>',' ',inner)).split())
   if any(x.lower() in text.lower() for x in ['sindh','south','england','pakistan','challengers','spartan','rock']): print('LINK',href,text[:140])
 except Exception as e:print('ERR',u,type(e).__name__,e)
