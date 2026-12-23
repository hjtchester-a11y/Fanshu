import openpyxl,collections
s=openpyxl.load_workbook(r'C:\Users\admins003\Desktop\squads.xlsx',data_only=True).active;p=openpyxl.load_workbook(r'C:\Users\admins003\.codex\skills\cricket-team-abbreviation-search\outputs\abbrev-20261208-d927\squads_简称更新.xlsx',data_only=True).active
old={str(r[0]):r for r in p.iter_rows(min_row=2,values_only=True)};by=collections.defaultdict(list)
for i,r in enumerate(s.iter_rows(min_row=2,values_only=True),2):
 q=old.get(str(r[0]));
 if q and q[1]==r[1] and q[2]!=r[2]:by[str(r[1]).casefold()].append((i,r[1],q[2]))
print('pending',len(by));print('first 100');print('\n'.join(str(v[0]) for v in list(by.values())[:100]))
