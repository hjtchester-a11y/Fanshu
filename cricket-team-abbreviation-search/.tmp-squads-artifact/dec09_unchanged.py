import openpyxl,collections
s=openpyxl.load_workbook(r'C:\Users\admins003\Desktop\squads.xlsx',data_only=True).active;p=openpyxl.load_workbook(r'C:\Users\admins003\.codex\skills\cricket-team-abbreviation-search\outputs\abbrev-20261208-d927\squads_简称更新.xlsx',data_only=True).active
old={str(r[0]):r for r in p.iter_rows(min_row=2,values_only=True)};same=[]
for i,r in enumerate(s.iter_rows(min_row=2,values_only=True),2):
 if str(r[1]).strip().casefold()==str(r[2]).strip().casefold() and not (str(r[0]) in old and old[str(r[0])][2]!=r[2]):
  if len(str(r[1]).split())>1: same.append((i,r[1],r[2]))
print('unchanged equal multiword',len(same));print(*same,sep='\n')
