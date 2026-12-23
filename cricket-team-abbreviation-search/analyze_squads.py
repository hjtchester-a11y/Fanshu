import openpyxl, json, collections, os
from pathlib import Path

SRC = r'C:\Users\admins003\Desktop\squads.xlsx'
OUT = Path('C:/Users/admins003/.codex/skills/cricket-team-abbreviation-search/outputs/squads_20261123')
OUT.mkdir(parents=True, exist_ok=True)
w = openpyxl.load_workbook(SRC, data_only=False)
s = w.active
rows = [[s.cell(r,c).value for c in range(1,6)] for r in range(1,s.max_row+1)]
by = collections.defaultdict(collections.Counter)
for row in rows[1:]:
    n, sh = (row[1] or '').strip(), (row[2] or '').strip()
    if n and sh and n.casefold() != sh.casefold():
        by[n.casefold()][sh] += 1
targets = [{'row':i,'id':r[0],'name':r[1],'original':r[2], 'matches':dict(by[(r[1] or '').strip().casefold()])}
           for i,r in enumerate(rows[1:],2) if (r[1] or '').strip().casefold() == (r[2] or '').strip().casefold()]
data = {'source':SRC, 'sheet':s.title, 'rows':rows,'targets':targets}
(OUT/'source_data.json').write_text(json.dumps(data,ensure_ascii=False),encoding='utf-8')
print(json.dumps({'rows':len(rows)-1,'targets':len(targets),'reuse':sum(len(t['matches'])==1 for t in targets),'ambiguous': [t for t in targets if len(t['matches'])>1],'reuse_examples':[t for t in targets if len(t['matches'])==1][:20]},ensure_ascii=False))
