import json
from pathlib import Path
import openpyxl

root = Path('C:/Users/admins003/.codex/skills/cricket-team-abbreviation-search')
folder = root/'outputs/squads_20261127'
folder.mkdir(parents=True, exist_ok=True)
source = Path(r'C:\Users\admins003\Desktop\squads.xlsx')
previous = root/'outputs/squads_20261126/squads_with_shortnames.xlsx'
s = openpyxl.load_workbook(source, data_only=False).active
assert s.max_column == 5
assert [s.cell(1,c).value for c in range(1,6)] == ['ID','FullName','ShortName','LogoURI','SportType']
rows = [[s.cell(r,c).value for c in range(1,6)] for r in range(1,s.max_row+1)]
(folder/'source_data.json').write_text(json.dumps({'rows':rows},ensure_ascii=False),encoding='utf-8')
old = openpyxl.load_workbook(previous, data_only=False).active
prior = {str(r[0]):{'name':r[1],'code':r[2],'status':r[5]} for r in old.iter_rows(min_row=2,values_only=True) if r[2]}
(folder/'prior.json').write_text(json.dumps(prior,ensure_ascii=False),encoding='utf-8')

builder = (root/'outputs/squads_20261126/build.mjs').read_text(encoding='utf-8')
builder = builder.replace('C:/Users/admins003/Desktop/squads (1).xlsx','C:/Users/admins003/Desktop/squads.xlsx')
builder = builder.replace('outputs/squads_20261126','outputs/squads_20261127')
builder = builder.replace('    ["Tt Select U25", "TTS-U25"],', '''    ["Royal Falcons X1", "RF-X1"],
    ["Oj Srinagar", "OJS"], ["Sms Wuyan", "SMSW"],
    ["Tt Select U25", "TTS-U25"],''')
builder = builder.replace('range: "B25:F38"', 'range: "B1:F28"')
(folder/'build.mjs').write_text(builder,encoding='utf-8')

finalizer = (root/'outputs/squads_20261126/finalize.py').read_text(encoding='utf-8')
finalizer = finalizer.replace(r'C:\Users\admins003\Desktop\squads (1).xlsx',r'C:\Users\admins003\Desktop\squads.xlsx')
finalizer = finalizer.replace('outputs/squads_20261126','outputs/squads_20261127')
finalizer = finalizer.replace('src.max_row==dst.max_row==21789','src.max_row==dst.max_row==21816')
(folder/'finalize.py').write_text(finalizer,encoding='utf-8')
print(json.dumps({'source_rows':len(rows)-1,'previous_rows':len(prior)}))
