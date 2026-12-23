import openpyxl,collections,json
src=r'C:\Users\admins003\Desktop\squads.xlsx';prev=r'C:\Users\admins003\.codex\skills\cricket-team-abbreviation-search\outputs\abbrev-global-20261208-f31a\squads_简称补全.xlsx'
def get(p):
 s=openpyxl.load_workbook(p,data_only=True).active
 return {str(row[0]):(i,row[1],row[2],row[3],row[4]) for i,row in enumerate(s.iter_rows(min_row=2,values_only=True),2)}
a,b=get(src),get(prev)
print('source ids',len(a),'prev ids',len(b),'new ids',len(set(a)-set(b)),'missing ids',len(set(b)-set(a)))
print('new_rows')
for id in list(set(a)-set(b))[:30]:print(id,a[id])
print('changed_common')
changes=[]
for id in set(a)&set(b):
 if a[id][1:]!=b[id][1:]:changes.append((id,a[id],b[id]))
print('count',len(changes));print('\n'.join(map(str,changes[:50])))
print('conflict group records')
s=openpyxl.load_workbook(src,data_only=True).active
for name in ['Strikers','Millionaires']:
 print(name,[(i,*r) for i,r in enumerate(s.iter_rows(min_row=2,values_only=True),2) if str(r[1]).strip().casefold()==name.casefold()])
