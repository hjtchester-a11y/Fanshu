import openpyxl,re,collections
p=r'C:\Users\admins003\.codex\skills\cricket-team-abbreviation-search\outputs\abbrev-update-20261208-7f92\output.xlsx'
s=openpyxl.load_workbook(p,read_only=False,data_only=True).active
same=[]
for i,r in enumerate(s.iter_rows(min_row=2,values_only=True),2):
 n=str(r[1]).strip(); c=str(r[2]).strip()
 if n.casefold()==c.casefold(): same.append((i,n,c))
print('\n'.join(str(x) for x in same[350:]))
print('mixed cased same values:')
print('\n'.join(str(x) for x in same if not x[2].isupper()))
