import openpyxl,collections,re
p=r'C:\Users\admins003\.codex\skills\cricket-team-abbreviation-search\outputs\abbrev-update-20261208-7f92\output.xlsx'; s=openpyxl.load_workbook(p,data_only=True).active
same=[]
for i,r in enumerate(s.iter_rows(min_row=2,values_only=True),2):
 n=str(r[1]).strip(); c=str(r[2]).strip()
 if n.casefold()==c.casefold(): same.append((i,n))
print('same_count',len(same),'unique',len(set(n.casefold() for _,n in same)))
print('multitoken',sum(len(n.split())>1 for _,n in same),'single',sum(len(n.split())==1 for _,n in same))
print('wordcount',collections.Counter(len(n.split()) for _,n in same))
print('long multiparts:')
print('\n'.join(f'{i}\t{n}' for i,n in same if len(n.split())>1 and (len(n)>8 or len(n.split())>1)))
