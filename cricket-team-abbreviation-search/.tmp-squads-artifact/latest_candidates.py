import openpyxl,collections,json
s=openpyxl.load_workbook(r'C:\Users\admins003\Desktop\squads.xlsx',data_only=True).active
p=openpyxl.load_workbook(r'C:\Users\admins003\.codex\skills\cricket-team-abbreviation-search\outputs\abbrev-revised-20261208-b71e\squads_简称修正.xlsx',data_only=True).active
old={str(r[0]):r for r in p.iter_rows(min_row=2,values_only=True)}
for i,r in enumerate(s.iter_rows(min_row=2,values_only=True),2):
 if str(r[1]).strip().casefold()==str(r[2]).strip().casefold() and (len(str(r[1]).split())>1 or len(str(r[1]))>4):
  prior=old.get(str(r[0]));print(i,str(r[0]),r[1],r[2],'|prior',prior[2] if prior else '-')
