from pathlib import Path
import openpyxl,collections,datetime,json,os
source=Path(r'C:\Users\admins003\Desktop\squads.xlsx')
previous=Path(r'C:\Users\admins003\.codex\skills\cricket-team-abbreviation-search\outputs\abbrev-global-20261208-f31a\squads_简称补全.xlsx')
print('source exists/size/mtime',source.exists(),source.stat().st_size,source.stat().st_mtime)
print('previous exists/size/mtime',previous.exists(),previous.stat().st_size if previous.exists() else None,previous.stat().st_mtime if previous.exists() else None)
s=openpyxl.load_workbook(source,data_only=True,read_only=False).active
rows=list(s.iter_rows(min_row=2,values_only=True))
blanks=[(i+2,r[0],r[1],r[2]) for i,r in enumerate(rows) if r[2] is None or (isinstance(r[2],str) and not r[2].strip())]
same=[(i+2,r[0],r[1],r[2]) for i,r in enumerate(rows) if str(r[1]).strip().casefold()==str(r[2]).strip().casefold()]
by=collections.defaultdict(list)
for i,r in enumerate(rows,2):
 if isinstance(r[1],str): by[r[1].strip().casefold()].append((i,r[0],r[1],r[2]))
conflicts={k:v for k,v in by.items() if len(set(x[3] for x in v))>1}
print(json.dumps({'sheets':[s.title],'dimensions':[s.max_row,s.max_column],'rows':len(rows),'blank_count':len(blanks),'same_full_short':len(same),'conflict_groups':{k:[{'row':x[0],'name':x[2],'code':x[3]} for x in v] for k,v in conflicts.items()}},ensure_ascii=False))
print('blank examples',blanks[:25])
print('same_count',len(same),'same first',same[:20])
