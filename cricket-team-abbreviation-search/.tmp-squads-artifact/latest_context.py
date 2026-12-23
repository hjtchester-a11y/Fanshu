import openpyxl,collections
p=r'C:\Users\admins003\Desktop\squads.xlsx';s=openpyxl.load_workbook(p,data_only=True).active
names=['Khalsa Warriors Nanded','Vav Samaj','Dca Aligarh U23','Dca Jalaun U23','Guru Gobind Singh Study Circle','North West','Lahore Lions']
for name in names:
 print(name,[(i,r[0],r[1],r[2],r[3]) for i,r in enumerate(s.iter_rows(min_row=2,values_only=True),2) if str(r[1]).strip().casefold()==name.casefold()])
