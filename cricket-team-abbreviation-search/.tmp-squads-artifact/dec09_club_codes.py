import openpyxl,collections
s=openpyxl.load_workbook(r'C:\Users\admins003\Desktop\squads.xlsx',data_only=True).active
wanted=['Camberwell Magpies','Richmond','Carlton','Northcote','Ringwood','Dandenong','Essendon','Melbourne University','Kingston Hawthorn','St Kilda','Geelong','Footscray','Casey South Melbourne','Frankston Peninsula','Greenvale Kangaroos','Melbourne']
for name in wanted:
 print(name,[(i,r[1],r[2]) for i,r in enumerate(s.iter_rows(min_row=2,values_only=True),2) if str(r[1]).strip().casefold()==name.casefold()])
