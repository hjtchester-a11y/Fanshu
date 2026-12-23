import openpyxl,collections,os
src=r'C:\Users\admins003\Desktop\squads.xlsx'; old=r'C:\Users\admins003\.codex\skills\cricket-team-abbreviation-search\outputs\abbrev-20261208-d927\squads_简称更新.xlsx'
def get(p):
 s=openpyxl.load_workbook(p,data_only=True,read_only=False).active
 rows=list(s.iter_rows(min_row=2,values_only=True));d={str(r[0]):(i,*r) for i,r in enumerate(rows,2)}
 return s,rows,d
s,rows,a=get(src);t,oldrows,b=get(old)
print('stats',s.title,s.max_row,s.max_column,len(rows),'uniqueIDs',len(a),'old',len(oldrows),'new',len(set(a)-set(b)),'removed',len(set(b)-set(a)))
print('NEW')
for id in sorted(set(a)-set(b)):print(a[id])
print('SHORT CHANGES')
for id in sorted(set(a)&set(b)):
 if str(a[id][2]).strip().casefold()==str(b[id][2]).strip().casefold() and a[id][3]!=b[id][3]:print(a[id][:4],'=>',b[id][3])
print('NAME CHANGES')
for id in sorted(set(a)&set(b)):
 if str(a[id][2]).strip().casefold()!=str(b[id][2]).strip().casefold():print(a[id][:4],'=>',b[id][2:4])
d=collections.defaultdict(list)
for i,r in enumerate(rows,2):
 if isinstance(r[1],str):d[r[1].strip().casefold()].append((i,str(r[0]),r[1],r[2]))
print('CONFLICTS')
for key,v in d.items():
 if len(set(x[3] for x in v))>1:print(key,v)
print('BLANKS',[(i,str(r[0]),r[1],r[2]) for i,r in enumerate(rows,2) if r[2] is None or str(r[2]).strip()==''])
same=[(i,str(r[0]),r[1],r[2]) for i,r in enumerate(rows,2) if str(r[1]).strip().casefold()==str(r[2]).strip().casefold()]
print('SAME COUNT',len(same))
print('SAME MULTI',*[x for x in same if len(str(x[2]).split())>1],sep='\n')
print('SAME LONG',*[x for x in same if len(str(x[2]).split())==1 and len(str(x[2]))>4],sep='\n')
