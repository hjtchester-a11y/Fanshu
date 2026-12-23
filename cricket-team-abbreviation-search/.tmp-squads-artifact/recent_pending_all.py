import urllib.request,re,html,concurrent.futures,csv,openpyxl
p=r'C:\Users\admins003\.codex\skills\cricket-team-abbreviation-search\outputs\abbrev-revised-20261208-b71e\简称核验记录.csv'
with open(p,encoding='utf-8-sig',newline='') as f: audit=list(csv.DictReader(f))
prior=[r for r in audit if r['Verification status']=='推定，未验证']
names=sorted(set(r['Team name'] for r in prior),key=str.casefold)
h=urllib.request.urlopen(urllib.request.Request('https://crex.com/crex_sitemap/team.xml',headers={'User-Agent':'Mozilla/5.0'}),timeout=15).read().decode('utf-8','replace');locs=re.findall(r'<loc>([^<]+)</loc>',h)
print('prior inferred distinct',len(names),names,flush=True)
for name in names+['Lahore Lions']:
 slug=re.sub(r'[^a-z0-9]+','-',name.casefold()).strip('-');hits=[u for u in locs if re.search('/team/'+re.escape(slug)+r'-[a-z0-9]+$',u,re.I)]
 if hits:print('exact sitemap',name,hits,flush=True)
u='https://www.cricbuzz.com/cricket-team/lahore-lions/293'
try:
 r=urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0'}),timeout=15);t=r.read().decode('utf-8','replace').replace('\\"','"');a=re.findall(r'"teamInfo":\{"teamId":\d+,"teamName":"([^"]+)","teamSName":"([^"]+)"',t);print('cricbuzz',u,r.status,a,flush=True)
except Exception as e:print(type(e).__name__,str(e),flush=True)
