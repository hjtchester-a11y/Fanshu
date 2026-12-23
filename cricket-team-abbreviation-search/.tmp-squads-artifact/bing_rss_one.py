import urllib.request,urllib.parse
q='"Sindh" cricket abbreviation team'; u='https://www.bing.com/search?format=rss&q='+urllib.parse.quote(q)
r=urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0'}),timeout=15);b=r.read(5000).decode('utf-8','replace');print(ascii(b))
