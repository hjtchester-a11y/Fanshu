import json
from pathlib import Path
import openpyxl

root = Path('C:/Users/admins003/.codex/skills/cricket-team-abbreviation-search')
folder = root/'outputs/squads_20261126'
folder.mkdir(parents=True, exist_ok=True)
source = Path(r'C:\Users\admins003\Desktop\squads (1).xlsx')
previous = root/'outputs/squads_20261124/squads_with_shortnames.xlsx'
s = openpyxl.load_workbook(source, data_only=False).active
assert s.max_column == 5
assert [s.cell(1,c).value for c in range(1,6)] == ['ID','FullName','ShortName','LogoURI','SportType']
rows = [[s.cell(r,c).value for c in range(1,6)] for r in range(1,s.max_row+1)]
(folder/'source_data.json').write_text(json.dumps({'rows':rows},ensure_ascii=False),encoding='utf-8')
old = openpyxl.load_workbook(previous, data_only=False).active
prior = {str(r[0]):{'name':r[1],'code':r[2],'status':r[5]} for r in old.iter_rows(min_row=2,values_only=True) if r[2]}
(folder/'prior.json').write_text(json.dumps(prior,ensure_ascii=False),encoding='utf-8')

builder = (root/'build_fourth.mjs').read_text(encoding='utf-8')
builder = builder.replace('C:/Users/admins003/Desktop/squads.xlsx','C:/Users/admins003/Desktop/squads (1).xlsx')
builder = builder.replace('outputs/squads_20261124','outputs/squads_20261126')
builder = builder.replace('U(?:18|19|21|23)',r'U\d{1,2}')
builder = builder.replace('  if (/[.]/.test(token))', '  if (upper === "XI") return upper;\n  if (/^[0-9]+[.][0-9]+$/.test(token)) return token;\n  if (/[.]/.test(token))')
builder = builder.replace('function shortCode(fullName) {', '''function shortCode(fullName) {
  const agreed = new Map([
    ["Shaurya Eleven", "SE"], ["Nakuru Hawks", "NH"], ["Rift Cavaliers", "RC"],
    ["Kibo Mountaineers", "KM"], ["Mara Lions", "ML"],
    ["Tt Select U25", "TTS-U25"], ["Kca 2.0 Academy", "KCA2.0A"],
  ]);
  if (agreed.has(clean(fullName))) return agreed.get(clean(fullName));''')
builder = builder.replace('const qualifierPreview = await workbook.render({ sheetName: sheet.name, range: "A3404:F3410"', 'const qualifierPreview = await workbook.render({ sheetName: sheet.name, range: "B25:F38"')
builder = builder.replace('  sample: changedRows.slice(0, 15),','  sample: changedRows.slice(0, 15),\n  newRows: changedRows.filter(row => !prior[String(sourceRows[row.row - 1][0])]),')
(folder/'build.mjs').write_text(builder,encoding='utf-8')

finalizer = (root/'finalize_fourth.py').read_text(encoding='utf-8')
finalizer = finalizer.replace(r'C:\Users\admins003\Desktop\squads.xlsx',r'C:\Users\admins003\Desktop\squads (1).xlsx')
finalizer = finalizer.replace('outputs/squads_20261124','outputs/squads_20261126')
finalizer = finalizer.replace('src.max_row==dst.max_row==21703','src.max_row==dst.max_row==21789')
(folder/'finalize.py').write_text(finalizer,encoding='utf-8')
print(json.dumps({'source_rows':len(rows)-1,'previous_rows':len(prior)}))
