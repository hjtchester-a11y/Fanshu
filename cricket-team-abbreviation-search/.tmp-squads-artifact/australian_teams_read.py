import openpyxl
p=r'C:\Users\admins003\Desktop\squads.xlsx';s=openpyxl.load_workbook(p,data_only=True).active
print(s.max_row,s.max_column)
for i,r in enumerate(s.iter_rows(min_row=2,values_only=True),2):
 if '1st xi' in str(r[1]).lower() or '1st grade' in str(r[1]).lower():
  print(i,*r,sep=' | ')
