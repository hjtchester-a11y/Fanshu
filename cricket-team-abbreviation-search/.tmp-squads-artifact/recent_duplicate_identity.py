import openpyxl
s=openpyxl.load_workbook(r'C:\Users\admins003\Desktop\squads.xlsx',data_only=True).active
for name in ['Lahore Lions','North West','Nairobi Lions','Meru Thunders','Maldives','Bhutan','Bahrain','Western Province']:
 print(name,[(i,r[0],r[1],r[2],r[3]) for i,r in enumerate(s.iter_rows(min_row=2,values_only=True),2) if str(r[1]).strip().casefold()==name.casefold()])
