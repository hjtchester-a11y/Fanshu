import openpyxl
s=openpyxl.load_workbook(r'C:\Users\admins003\.codex\skills\cricket-team-abbreviation-search\outputs\abbrev-20261208-d927\squads_简称更新.xlsx',data_only=True).active
wanted=['Camberwell Magpies','Richmond','Carlton','Northcote','Ringwood','Dandenong','Essendon','Melbourne University','Kingston Hawthorn','St Kilda','Geelong','Footscray','Casey South Melbourne','Frankston Peninsula','Greenvale Kangaroos']
for n in wanted:print(n,[(r[1],r[2]) for r in s.iter_rows(min_row=2,values_only=True) if str(r[1]).strip().casefold()==n.casefold()])
