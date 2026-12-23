import openpyxl,json,collections,re
s=openpyxl.load_workbook(r'C:\Users\admins003\Desktop\squads.xlsx',data_only=True).active
rows=list(s.iter_rows(min_row=2,values_only=True))
same=[(i+2,r[1],r[2]) for i,r in enumerate(rows) if str(r[1]).strip().casefold()==str(r[2]).strip().casefold()]
print('same multiwords',[(i,n,c) for i,n,c in same if len(n.split())>1])
print('same long single',[(i,n,c) for i,n,c in same if len(n.split())==1 and len(n)>4])
print('invalid_short_type',[(i+2,r[1],r[2]) for i,r in enumerate(rows) if not isinstance(r[2],str)])
print('padded',[(i+2,r[1],r[2]) for i,r in enumerate(rows) if isinstance(r[2],str) and r[2].strip()!=r[2]])
print('short_equals_ID',[(i+2,r[1],r[2]) for i,r in enumerate(rows) if r[2]==r[0]])
print('headers',list(s.values)[0])
print('formula_count',sum(c.data_type=='f' for row in s for c in row))
