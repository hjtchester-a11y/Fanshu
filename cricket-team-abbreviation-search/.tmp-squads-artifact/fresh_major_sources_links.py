import urllib.request,re,html
u='https://www.cricbuzz.com/cricket-team/domestic'
h=urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0'}),timeout=15).read().decode('utf-8','replace')
z=h.replace('\\"','"')
for name in ['Auckland Aces','Wellington Firebirds','Central Smashers','Western Warriors Malaysia','Auckland','Wellington','Western Warriors']:
 print('\nNAME',name,'literal count',z.count(name))
 print('code fields',[(n,c) for n,c in re.findall(r'"teamName":"([^"]+)","teamSName":"([^"]+)"',z) if name.lower() in n.lower()])
 for href,inner in re.findall(r'<a href="(/cricket-team/[^"]+)"[^>]*>(.*?)</a>',h,re.S):
  t=' '.join(html.unescape(re.sub('<[^>]+>',' ',inner)).split())
  if name.lower() in t.lower():print('link',href,t)
