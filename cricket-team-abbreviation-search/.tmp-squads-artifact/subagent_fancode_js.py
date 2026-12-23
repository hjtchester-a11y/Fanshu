import urllib.request,re
base='https://www.fancode.com'
h=urllib.request.urlopen(urllib.request.Request(base+'/',headers={'User-Agent':'Mozilla/5.0'}),timeout=15).read().decode('utf-8','replace')
src=re.findall(r'<script[^>]*src=["\']([^"\']+)',h)[0]
print('src',src)
js=urllib.request.urlopen(urllib.request.Request(base+src,headers={'User-Agent':'Mozilla/5.0'}),timeout=20).read().decode('utf-8','replace')
print('jslen',len(js))
for n in ['search','team','api','graphql']:
 print(n,js.lower().count(n))
for n in ['search?q','/search','searchTerm','teamSearch','teams','api/v']:
 i=js.lower().find(n.lower());print('\n',n,i,js[max(i-120,0):i+250] if i>=0 else '')
