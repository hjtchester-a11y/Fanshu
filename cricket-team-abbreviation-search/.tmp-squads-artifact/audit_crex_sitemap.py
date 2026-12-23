import urllib.request,re,html,concurrent.futures,openpyxl
s=openpyxl.load_workbook(r'C:\Users\admins003\Desktop\squads.xlsx',data_only=True).active
old=openpyxl.load_workbook(r'C:\Users\admins003\.codex\skills\cricket-team-abbreviation-search\outputs\abbrev-revised-20261208-b71e\squads_简称修正.xlsx',data_only=True).active
prev={str(r[0]):r for r in old.iter_rows(min_row=2,values_only=True)}
candidates=[(i,r[1],r[2]) for i,r in enumerate(s.iter_rows(min_row=2,values_only=True),2) if str(r[0]) in prev and str(r[1]).casefold()==str(prev[str(r[0])][1]).casefold() and r[2]!=prev[str(r[0])][2]]
u='https://crex.com/crex_sitemap/team.xml'; h=urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0'}),timeout=20).read().decode('utf-8','replace');links=re.findall(r'<loc>([^<]+)</loc>',h)
for i,n,c in candidates:
 slug=re.sub(r'[^a-z0-9]+','-',n.casefold()).strip('-')
 matches=[x for x in links if '/team/'+slug+'-' in x and not x.endswith('/matches')]
 if matches:print(i,n,matches)
