import urllib.request,urllib.parse,re,html
q='"Tasmanian Tigers" cricket short name'
u='https://www.bing.com/search?q='+urllib.parse.quote(q)
h=urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0'}),timeout=15).read().decode('utf-8','replace')
print(len(h));
for term in ['Tasmanian','Bing','robot','captcha','b_algo']:
 print(term,h.lower().find(term.lower()))
print(h[-4000:])
