import openpyxl,collections,json
s=openpyxl.load_workbook(r'C:\Users\admins003\Desktop\squads.xlsx',data_only=True).active
p=openpyxl.load_workbook(r'C:\Users\admins003\.codex\skills\cricket-team-abbreviation-search\outputs\abbrev-20261208-d927\squads_简称更新.xlsx',data_only=True).active
old={str(r[0]):r for r in p.iter_rows(min_row=2,values_only=True)};d=collections.defaultdict(list)
for i,r in enumerate(s.iter_rows(min_row=2,values_only=True),2):d[str(r[1]).strip().casefold()].append((i,str(r[0]),r[1],r[2]))
for n,v in d.items():
 codes=set(x[3] for x in v)
 if len(codes)>1:
  prev=set(old[x[1]][2] for x in v if x[1] in old and str(old[x[1]][1]).strip().casefold()==n)
  if len(prev)>1:print('PRIOR CONFLICT',n,prev,[(x[0],x[3]) for x in v])
print('nonfull changed from prior')
for i,r in enumerate(s.iter_rows(min_row=2,values_only=True),2):
 q=old.get(str(r[0]));
 if q and q[1]==r[1] and q[2]!=r[2] and str(r[1]).strip().casefold()!=str(r[2]).strip().casefold():print(i,r[1],repr(r[2]),repr(q[2]))
