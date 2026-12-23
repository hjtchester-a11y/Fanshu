import urllib.request,re,concurrent.futures,html
names=['camberwell-magpies','richmond','carlton','northcote','ringwood','dandenong','essendon','melbourne-university','kingston-hawthorn','st-kilda','geelong','footscray','casey-south-melbourne','frankston-peninsula','greenvale-kangaroos','melbourne']
base='https://www.vicpremiercricket.com.au/clubs/'
def get(name):
 u=base+name
 try:
  r=urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0'}),timeout=14);h=html.unescape(r.read().decode('utf-8','replace'));tags=[]
  for tag in re.findall(r'<p[^>]*>.*?</p>',h,re.S|re.I):
   txt=' '.join(re.sub('<[^>]+>',' ',tag).split())
   if '1st xi' in txt.lower() and len(txt)<180:tags.append(txt)
  alt=re.findall(r'<h[1-4][^>]*>.*?</h[1-4]>',h,re.S|re.I)
  heads=[' '.join(re.sub('<[^>]+>',' ',x).split()) for x in alt if name.replace('-',' ').split()[0].lower() in x.lower()][:3]
  return name,r.status,r.geturl(),heads,tags[:3]
 except Exception as e:return name,type(e).__name__,str(e)
with concurrent.futures.ThreadPoolExecutor(max_workers=8) as ex:
 for x in ex.map(get,names):print(ascii(x),flush=True)
