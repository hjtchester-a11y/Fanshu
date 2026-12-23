import openpyxl,collections,re
p=r'C:\Users\admins003\.codex\skills\cricket-team-abbreviation-search\outputs\abbrev-update-20261208-7f92\output.xlsx'
w=openpyxl.load_workbook(p,read_only=False,data_only=True); s=w.active
rows=list(s.iter_rows(min_row=2,values_only=True))
blank=[(i+2,r[0],r[1],repr(r[2])) for i,r in enumerate(rows) if r[2] is None or (isinstance(r[2],str) and not r[2].strip())]
same=[(i+2,r[0],r[1],r[2]) for i,r in enumerate(rows) if isinstance(r[1],str) and isinstance(r[2],str) and r[1].strip().casefold()==r[2].strip().casefold()]
short1=[(i+2,r[0],r[1],r[2]) for i,r in enumerate(rows) if isinstance(r[2],str) and len(r[2].strip())==1]
by=collections.defaultdict(list)
for i,r in enumerate(rows,2):
 if isinstance(r[1],str): by[r[1].strip().casefold()].append((i,r[0],r[1],r[2]))
conflicts={k:v for k,v in by.items() if len(set(x[3] for x in v))>1}
print('shape',s.max_row,s.max_column,'data',len(rows),'blank_short',len(blank),'same_full_short',len(same),'one_char',len(short1),'duplicate_name_conflicts',len(conflicts))
print('blank examples',blank[:50])
print('same examples',same[:350])
print('one-char',short1[:100])
print('conflicts',[(k,sorted(set(x[3] for x in v)),[(x[0],x[2]) for x in v]) for k,v in conflicts.items()])
