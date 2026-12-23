import json
from pathlib import Path
import openpyxl

root = Path('C:/Users/admins003/.codex/skills/cricket-team-abbreviation-search')
folder = root/'outputs/squads_20261130'
folder.mkdir(parents=True, exist_ok=True)
source = Path(r'C:\Users\admins003\Desktop\squads (1).xlsx')
previous = root/'outputs/squads_20261127/squads_with_shortnames.xlsx'
s = openpyxl.load_workbook(source, data_only=False).active
assert s.max_column == 5
assert [s.cell(1,c).value for c in range(1,6)] == ['ID','FullName','ShortName','LogoURI','SportType']
rows = [[s.cell(r,c).value for c in range(1,6)] for r in range(1,s.max_row+1)]
(folder/'source_data.json').write_text(json.dumps({'rows':rows},ensure_ascii=False),encoding='utf-8')
old = openpyxl.load_workbook(previous, data_only=False).active
prior = {str(r[0]):{'name':r[1],'code':r[2],'status':r[5]} for r in old.iter_rows(min_row=2,values_only=True) if r[2]}
(folder/'prior.json').write_text(json.dumps(prior,ensure_ascii=False),encoding='utf-8')

builder = (root/'outputs/squads_20261127/build.mjs').read_text(encoding='utf-8')
builder = builder.replace('C:/Users/admins003/Desktop/squads.xlsx','C:/Users/admins003/Desktop/squads (1).xlsx')
builder = builder.replace('outputs/squads_20261127','outputs/squads_20261130')
builder = builder.replace('    ["Royal Falcons X1", "RF-X1"],', '''    ["Usgs Gladdiators", "USGSG"],
    ["Royal Falcons X1", "RF-X1"],''')
builder = builder.replace('  const priorRow = prior[String(sourceRows[i][0])];', '''  const priorRow = prior[String(sourceRows[i][0])];
  if (!status && priorRow && priorRow.name !== fullName && key(priorRow.name) === key(existing) && priorRow.code !== existing) {
    finalCode = priorRow.code;
    status = "历史别名简称复用，未核实";
    reusedCount += 1;
    changedRows.push({ row: i + 1, name: fullName, code: finalCode, status });
  }''')
builder = builder.replace('range: "B1:F28"', 'range: "B1:F25"')
(folder/'build.mjs').write_text(builder,encoding='utf-8')

finalizer = (root/'outputs/squads_20261127/finalize.py').read_text(encoding='utf-8')
finalizer = finalizer.replace(r'C:\Users\admins003\Desktop\squads.xlsx',r'C:\Users\admins003\Desktop\squads (1).xlsx')
finalizer = finalizer.replace('outputs/squads_20261127','outputs/squads_20261130')
finalizer = finalizer.replace('src.max_row==dst.max_row==21816','src.max_row==dst.max_row==21840')
(folder/'finalize.py').write_text(finalizer,encoding='utf-8')
print(json.dumps({'source_rows':len(rows)-1,'previous_rows':len(prior)}))
