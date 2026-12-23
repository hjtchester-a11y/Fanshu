import urllib.request,re,html,concurrent.futures
u='https://crex.com/crex_sitemap/team.xml';h=urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0'}),timeout=20).read().decode();ls=re.findall(r'<loc>([^<]+)</loc>',h)
for k in ['pirates-cc','ideal-blasters','ideal-titans','al-kareem','spartans-','challengers-','am-flash','royal-lions','rasasi','goa-women','bsv-britannia','rc-dresden','msc-frankfurt','sindh-','tasmania-','queensland-','barisal','lahore-lions','hsbc-','north-west-','india-a-women','england-a-women']:
 print(k,[x for x in ls if '/team/'+k in x and not x.endswith('/matches')][:10])
