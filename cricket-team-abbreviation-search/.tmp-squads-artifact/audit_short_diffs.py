import openpyxl
p=r'C:\Users\admins003\Desktop\squads.xlsx'; q=r'C:\Users\admins003\.codex\skills\cricket-team-abbreviation-search\outputs\abbrev-revised-20261208-b71e\squads_简称修正.xlsx'
a=openpyxl.load_workbook(p,data_only=True).active;b=openpyxl.load_workbook(q,data_only=True).active
prior={str(r[0]):r for r in b.iter_rows(min_row=2,values_only=True)}
for i,r in enumerate(a.iter_rows(min_row=2,values_only=True),2):
 old=prior.get(str(r[0]))
 if old and str(r[1]).strip().casefold()==str(old[1]).strip().casefold() and r[2]!=old[2]:
  print(i,repr(r[1]),repr(r[2]),'->',repr(old[2]))
