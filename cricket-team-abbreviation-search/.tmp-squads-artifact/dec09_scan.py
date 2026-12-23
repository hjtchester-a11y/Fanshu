from pathlib import Path
import openpyxl,collections,hashlib,json
src=Path(r'C:\Users\admins003\Desktop\squads.xlsx'); prev=Path(r'C:\Users\admins003\.codex\skills\cricket-team-abbreviation-search\outputs\abbrev-20261208-d927\squads_简称更新.xlsx')
def read(p):
 w=openpyxl.load_workbook(p,data_only=True);s=w.active;a=[(i,*r) for i,r in enumerate(s.iter_rows(min_row=2,values_only=True),2)];return w,s,a
w,s,a=read(src);_,_,b=read(prev);aid={str(r[1]):r for r in a};bid={str(r[1]):r for r in b}
print('source',src.stat().st_size,'sha256',hashlib.sha256(src.read_bytes()).hexdigest(),'sheets',w.sheetnames,'shape',s.max_row,s.max_column,'records',len(a),'newids',len(aid.keys()-bid.keys()),'removed',len(bid.keys()-aid.keys()))
print('new entries',*[aid[x] for x in sorted(aid.keys()-bid.keys())],sep='\n')
changes=[(aid[k],bid[k]) for k in aid.keys()&bid.keys() if aid[k][2]!=bid[k][2] or aid[k][3]!=bid[k][3]]
print('changed name or code',len(changes));print(*sorted(changes)[:120],sep='\n')
blank=[r for r in a if r[3] is None or not str(r[3]).strip()];same=[r for r in a if str(r[2]).strip().casefold()==str(r[3]).strip().casefold()];d=collections.defaultdict(list)
for r in a:d[str(r[2]).strip().casefold()].append(r)
conf={k:v for k,v in d.items() if len(set(str(r[3]) for r in v))>1}
print('blanks',len(blank),blank);print('same',len(same));print('same multiword',[(r[0],r[1],r[2]) for r in same if len(str(r[2]).split())>1]);print('same long',[(r[0],r[1],r[2]) for r in same if len(str(r[2]).split())==1 and len(str(r[2]))>4]);print('conflicts',[(k,[(r[0],r[1],r[3]) for r in v]) for k,v in conf.items()])
