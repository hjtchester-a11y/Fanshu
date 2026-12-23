import urllib.request, re
base='https://crex.com/'
req=urllib.request.Request(base,headers={'User-Agent':'Mozilla/5.0'})
h=urllib.request.urlopen(req,timeout=15).read().decode('utf-8','replace')
print('html',len(h))
for src in re.findall(r'src="([^"]+\.js)"',h):
    if 'main-es2015' in src:
        print('main',src)
        js=urllib.request.urlopen(urllib.request.Request(base+src,headers={'User-Agent':'Mozilla/5.0'}),timeout=20).read().decode('utf-8','replace')
        print('js',len(js))
        for needle in ['apiUrl','apiBase','api.','/api/','baseUrl']:
            at=0
            hits=0
            while hits<3:
                at=js.find(needle,at)
                if at<0: break
                print(needle,js[max(0,at-100):at+220])
                at+=len(needle)
                hits+=1
