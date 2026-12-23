import urllib.request,urllib.parse,re,concurrent.futures
names=['Pirates Cc','Ideal Blasters','Ideal Titans','Al Kareem','Spartans','Challengers','Am Flash','Royal Lions','Rasasi','Goa W','BSV Britannia','RC Dresden','MSC Frankfurt','Sindh','Tasmanian Tigers','Queensland Bulls','Barisal Division','HSBC','England (cyber)','Pakistan (cyber)']
u='https://www.cricbuzz.com/cricket-team/domestic'
try:
 h=urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0'}),timeout=15).read().decode('utf-8','replace')
 norm=h.replace('\\"','"');pairs=re.findall(r'"teamName":"([^"]+)","teamSName":"([^"]+)"',norm)
 matches=[(a,b) for a,b in pairs if a.casefold() in {n.casefold() for n in names}]
 print('Cricbuzz domestic exact matching pending records',matches,'page length',len(h))
except Exception as e: print(type(e).__name__,e)
