import openpyxl,collections,re
p=r'C:\Users\admins003\.codex\skills\cricket-team-abbreviation-search\outputs\abbrev-update-20261208-7f92\output.xlsx'; s=openpyxl.load_workbook(p,data_only=True).active
vals=[]
for i,r in enumerate(s.iter_rows(min_row=2,values_only=True),2):
 n=str(r[1]).strip(); c=str(r[2]).strip()
 if n.casefold()==c.casefold() and len(n.split())==1 and len(n)>5: vals.append((i,n))
print(len(vals)); print('\n'.join(f'{i}\t{n}' for i,n in vals))
