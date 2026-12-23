import urllib.request,re
for u in ['https://www.fancode.com/','https://www.cricgiri.com/','https://www.styxsports.com/','https://www.flashscoreusa.com/']:
 try:
  b=urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0'}),timeout=12).read().decode('utf-8','replace'); print('\n',u,len(b)); print('scripts',re.findall(r'<script[^>]*src=["\']([^"\']+)',b)[:8]); print('search?',b.lower().find('search'))
 except Exception as e:print(u,type(e).__name__,e)
