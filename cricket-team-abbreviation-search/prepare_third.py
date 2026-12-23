import json
from pathlib import Path
import openpyxl

root = Path('C:/Users/admins003/.codex/skills/cricket-team-abbreviation-search')
folder = root/'outputs/squads_third_20261123'
folder.mkdir(parents=True, exist_ok=True)
source = Path(r'C:\Users\admins003\Desktop\squads.xlsx')
previous = root/'outputs/squads_second_20261123/squads_with_shortnames.xlsx'
s = openpyxl.load_workbook(source, data_only=False).active
rows = [[s.cell(r,c).value for c in range(1,6)] for r in range(1,s.max_row+1)]
(folder/'source_data.json').write_text(json.dumps({'rows':rows},ensure_ascii=False),encoding='utf-8')
old = openpyxl.load_workbook(previous, data_only=False).active
prior = {str(r[0]):{'name':r[1],'code':r[2],'status':r[5]} for r in old.iter_rows(min_row=2,values_only=True) if r[5]}
(folder/'prior.json').write_text(json.dumps(prior,ensure_ascii=False),encoding='utf-8')

builder = (root/'build_second.mjs').read_text(encoding='utf-8')
builder = builder.replace('C:/Users/admins003/Desktop/squads (1).xlsx','C:/Users/admins003/Desktop/squads.xlsx')
builder = builder.replace('outputs/squads_second_20261123','outputs/squads_third_20261123')
(root/'build_third.mjs').write_text(builder,encoding='utf-8')

finalizer = (root/'finalize_second.py').read_text(encoding='utf-8')
finalizer = finalizer.replace(r'C:\Users\admins003\Desktop\squads (1).xlsx',r'C:\Users\admins003\Desktop\squads.xlsx')
finalizer = finalizer.replace('outputs/squads_second_20261123','outputs/squads_third_20261123')
finalizer = finalizer.replace('src.max_row==dst.max_row==21684','src.max_row==dst.max_row==21689')
(root/'finalize_third.py').write_text(finalizer,encoding='utf-8')
print(json.dumps({'source_rows':len(rows)-1,'prior_unverified_rows':len(prior)}))
