import openpyxl,collections,json
src=r'C:\Users\admins003\Desktop\squads.xlsx'
old=r'C:\Users\admins003\.codex\skills\cricket-team-abbreviation-search\outputs\abbrev-revised-20261208-b71e\squads_简称修正.xlsx'
def get(p):
 w=openpyxl.load_workbook(p,data_only=True,read_only=False); s=w.active; rows=list(s.iter_rows(min_row=2,values_only=True)); d={str(r[0]):(i,*r) for i,r in enumerate(rows,2)}; return s,rows,d
s,a,da=get(src); t,b,db=get(old)
print('shape',s.max_row,s.max_column,'current',len(a),'prior',len(b),'unique ids',len(da),'new',len(set(da)-set(db)),'removed',len(set(db)-set(da)))
print('NEW',*[da[i] for i in set(da)-set(db)],sep='\n')
print('CHANGED',*[(da[i],db[i]) for i in set(da)&set(db) if da[i][2:] != db[i][2:]],sep='\n')
d=collections.defaultdict(list)
for rownum,r in enumerate(a,2):
 if isinstance(r[1],str): d[r[1].strip().casefold()].append((rownum,r[0],r[1],r[2]))
print('CONFLICTS',[(k,v) for k,v in d.items() if len({x[3] for x in v})>1])
blank=[(i,*r) for i,r in enumerate(a,2) if r[2] is None or str(r[2]).strip()=='']
same=[(i,r[0],r[1],r[2]) for i,r in enumerate(a,2) if str(r[1]).strip().casefold()==str(r[2]).strip().casefold()]
print('BLANKS',blank)
print('SAME COUNT',len(same))
print('SAME MULTI',*[x for x in same if len(str(x[2]).split())>1],sep='\n')
print('SAME LONG',*[x for x in same if len(str(x[2]).split())==1 and len(str(x[2]))>4],sep='\n')
