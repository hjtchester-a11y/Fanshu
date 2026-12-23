import json
from pathlib import Path
import openpyxl

root = Path('C:/Users/admins003/.codex/skills/cricket-team-abbreviation-search')
folder = root/'outputs/squads_20261124'
folder.mkdir(parents=True, exist_ok=True)
source = Path(r'C:\Users\admins003\Desktop\squads.xlsx')
previous = root/'outputs/squads_third_20261123/squads_with_shortnames.xlsx'
s = openpyxl.load_workbook(source, data_only=False).active
assert s.max_column == 5
assert [s.cell(1,c).value for c in range(1,6)] == ['ID','FullName','ShortName','LogoURI','SportType']
rows = [[s.cell(r,c).value for c in range(1,6)] for r in range(1,s.max_row+1)]
(folder/'source_data.json').write_text(json.dumps({'rows':rows},ensure_ascii=False),encoding='utf-8')
old = openpyxl.load_workbook(previous, data_only=False).active
prior = {str(r[0]):{'name':r[1],'code':r[2],'status':r[5]} for r in old.iter_rows(min_row=2,values_only=True) if r[2]}
(folder/'prior.json').write_text(json.dumps(prior,ensure_ascii=False),encoding='utf-8')

builder = (root/'build_third.mjs').read_text(encoding='utf-8')
builder = builder.replace('outputs/squads_third_20261123','outputs/squads_20261124')
builder = builder.replace('status = prior[String(sourceRows[i][0])].status;', 'status = prior[String(sourceRows[i][0])].status || "上次表内简称复用，未核实";')
builder = builder.replace('priorRow.status.includes("未核实")','priorRow.status?.includes("未核实")')
(root/'build_fourth.mjs').write_text(builder,encoding='utf-8')

finalizer = (root/'finalize_third.py').read_text(encoding='utf-8')
finalizer = finalizer.replace('outputs/squads_third_20261123','outputs/squads_20261124')
finalizer = finalizer.replace('src.max_row==dst.max_row==21689','src.max_row==dst.max_row==21703')
(root/'finalize_fourth.py').write_text(finalizer,encoding='utf-8')
print(json.dumps({'source_rows':len(rows)-1,'prior_annotated_rows':len(prior)}))
