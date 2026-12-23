from pathlib import Path
import csv,json,zipfile,openpyxl
outdir=Path(r'C:\Users\admins003\.codex\skills\cricket-team-abbreviation-search\outputs\abbrev-global-20261208-f31a')
audit=outdir/'简称核验记录.csv'
with audit.open('r',encoding='utf-8-sig',newline='') as f:
 rows=list(csv.reader(f))
for row in rows[1:]:
 if row[6]=='推定，未验证':
  row[12]='CREX https://crex.com/api/search/redisearch — HTTP 403 blocked; Cricbuzz https://www.cricbuzz.com/cricket-team/domestic , https://www.cricbuzz.com/cricket-team/league , https://www.cricbuzz.com/cricket-team/women — accessible, no eligible exact team/code match; web search tool — HTTP 404 tool failure'
with audit.open('w',encoding='utf-8-sig',newline='') as f:
 writer=csv.writer(f);writer.writerows(rows)
p=outdir/'squads_简称补全.xlsx'
w=openpyxl.load_workbook(p,read_only=False,data_only=True)
s=w.active
assert (s.max_row,s.max_column)==(21943,5)
assert s['C2'].value=='IB' and s['C24'].value=='MT'
assert s['C20999'].value=='MSCF' and s['C21533'].value=='SIN'
assert s['D2'].value=='' and s['A2'].value=='899938860783570944'
print(json.dumps({'files':[(x.name,x.stat().st_size) for x in outdir.iterdir()],'readback':'passed','audit_records':len(rows)-1,'actual_names':[str(x) for x in outdir.iterdir()]},ensure_ascii=True))
