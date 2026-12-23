import urllib.request,re,openpyxl,collections
url='https://crex.com/crex_sitemap/team.xml'
h=urllib.request.urlopen(urllib.request.Request(url,headers={'User-Agent':'Mozilla/5.0'}),timeout=30).read().decode()
locs=re.findall(r'<loc>([^<]+)</loc>',h)
s=openpyxl.load_workbook(r'C:\Users\admins003\Desktop\squads.xlsx',data_only=True).active
same=[r[1] for r in s.iter_rows(min_row=2,values_only=True) if str(r[1]).strip().casefold()==str(r[2]).strip().casefold() and (len(str(r[1]).split())>1 or len(str(r[1]))>4)]
for name in sorted(set(same)):
 slug=re.sub('[^a-z0-9]+','-',name.casefold()).strip('-')
 matches=[u for u in locs if '/team/'+slug+'-' in u and not u.endswith('/matches')]
 if matches: print(name,repr(matches))
