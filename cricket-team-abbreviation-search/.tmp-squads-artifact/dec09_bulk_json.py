import urllib.request,re,html,openpyxl,glob,concurrent.futures,json,time
from pathlib import Path
src=r'C:\Users\admins003\Desktop\squads.xlsx';prior=max(glob.glob(r'C:\Users\admins003\.codex\skills\cricket-team-abbreviation-search\outputs\*\*.xlsx'),key=lambda x:Path(x).stat().st_mtime)
out=Path(r'C:\Users\admins003\.codex\skills\cricket-team-abbreviation-search\.tmp-squads-artifact\dec09_crex_matches.json')
def read(p):
 s=openpyxl.load_workbook(p,data_only=True).active
 return {str(r[0]):(r[1],r[2]) for r in s.iter_rows(min_row=2,values_only=True)}
a,b=read(src),read(prior);need={n for id,(n,c) in a.items() if str(n).strip().casefold()==str(c).strip().casefold() and (id not in b or b[id]!=(n,c))}
h=urllib.request.urlopen(urllib.request.Request('https://crex.com/crex_sitemap/team.xml',headers={'User-Agent':'Mozilla/5.0'}),timeout=20).read().decode();locs=re.findall(r'<loc>([^<]+)</loc>',h);work=[]
for n in sorted(need):
 slug=re.sub(r'[^a-z0-9]+','-',n.lower()).strip('-')
 for u in locs:
  if re.search(r'/team/'+re.escape(slug)+r'-[A-Za-z0-9]+$',u):work.append((n,u))
def get(p):
 n,u=p
 for attempt in range(2):
  try:
   r=urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0'}),timeout=16);t=html.unescape(r.read().decode('utf-8','replace')).replace('&q;','"').replace('&a;','&').replace('&s;',"'");key=u.rsplit('-',1)[1];v=re.findall(r'"f_key":"([^"]+)","n":"([^"]+)","sn":"([^"]+)"',t);vals=sorted(set((x[1],x[2]) for x in v if x[0]==key and x[1].casefold()==n.casefold()));return {'workbook_name':n,'url':u,'status':r.status,'records':[{'source_name':x[0],'code':x[1]} for x in vals]}
  except Exception as e: err=f'{type(e).__name__}: {e}'
 return {'workbook_name':n,'url':u,'status':'error','error':err,'records':[]}
with concurrent.futures.ThreadPoolExecutor(max_workers=15) as ex:results=list(ex.map(get,work))
obj={'checked_on':'2026-12-09','source':'CREX','sitemap':'https://crex.com/crex_sitemap/team.xml','candidate_count':len(need),'profiles_attempted':len(work),'matches':results,'no_sitemap_match':sorted(need-{x[0] for x in work})}
out.write_text(json.dumps(obj,ensure_ascii=False,indent=2),encoding='utf-8')
print(json.dumps({'path':str(out),'candidate_count':len(need),'profile_count':len(work),'successful':sum(bool(x['records']) for x in results),'errors':[x for x in results if x['status']=='error']},ensure_ascii=True),flush=True)
