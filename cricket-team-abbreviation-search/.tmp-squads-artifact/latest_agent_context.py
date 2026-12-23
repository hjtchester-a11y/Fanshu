import openpyxl
s=openpyxl.load_workbook(r'C:\Users\admins003\Desktop\squads.xlsx',data_only=True).active
for r in s.iter_rows(min_row=2,values_only=True):
 if str(r[1]).lower() in ['north west','northern strikers','nairobi lions','usa u19','western province','maldives']: print(r)
