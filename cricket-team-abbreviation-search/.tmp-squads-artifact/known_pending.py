import openpyxl,re,collections
p=r'C:\Users\admins003\.codex\skills\cricket-team-abbreviation-search\outputs\abbrev-update-20261208-7f92\output.xlsx'; s=openpyxl.load_workbook(p,data_only=True).active
for i,r in enumerate(s.iter_rows(min_row=2,values_only=True),2):
 n=str(r[1]); c=str(r[2]);
 if 'emirates' in n.lower() or ('Short' in c):print(i,r)
