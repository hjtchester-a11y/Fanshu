import json
from pathlib import Path
import openpyxl

root = Path('C:/Users/admins003/.codex/skills/cricket-team-abbreviation-search')
folder = root/'outputs/squads_second_20261123'
folder.mkdir(parents=True, exist_ok=True)
src = Path(r'C:\Users\admins003\Desktop\squads (1).xlsx')
previous = root/'outputs/squads_20261123/squads_with_shortnames.xlsx'
s = openpyxl.load_workbook(src).active
rows = [[s.cell(r,c).value for c in range(1,6)] for r in range(1,s.max_row+1)]
(folder/'source_data.json').write_text(json.dumps({'rows':rows},ensure_ascii=False),encoding='utf-8')
old = openpyxl.load_workbook(previous).active
prior = {str(r[0]):{'name':r[1],'code':r[2],'status':r[5]} for r in old.iter_rows(min_row=2,values_only=True) if r[5]}
(folder/'prior.json').write_text(json.dumps(prior,ensure_ascii=False),encoding='utf-8')

builder = (root/'build_squads.mjs').read_text(encoding='utf-8')
builder = builder.replace('C:/Users/admins003/Desktop/squads.xlsx','C:/Users/admins003/Desktop/squads (1).xlsx')
builder = builder.replace('outputs/squads_20261123','outputs/squads_second_20261123')
builder = builder.replace('const sourceRows = sourceData.rows;', 'const sourceRows = sourceData.rows;\nconst prior = JSON.parse(await fs.readFile(path.join(outputDir, "prior.json"), "utf8"));')
builder = builder.replace('if (choices?.size === 1) {', '''if (prior[String(sourceRows[i][0])] && prior[String(sourceRows[i][0])].name === fullName && prior[String(sourceRows[i][0])].code !== existing) {
      finalCode = prior[String(sourceRows[i][0])].code;
      status = prior[String(sourceRows[i][0])].status;
      if (status === "推定，未核实") inferredCount += 1; else reusedCount += 1;
    } else if (choices?.size === 1) {''')
# Preserve already assigned prior abbreviations: resolve any collisions only among new inferred rows.
builder = builder.replace('if (row.status !== "推定，未核实") continue;', 'if (row.status !== "推定，未核实" || prior[String(sourceRows[row.row - 1][0])]) continue;')
builder = builder.replace('  updatedShortNames.push([finalCode || null]);', '''  const priorRow = prior[String(sourceRows[i][0])];
  if (!status && priorRow && priorRow.name === fullName && priorRow.code === existing && priorRow.status.includes("未核实")) {
    status = priorRow.status;
    changedRows.push({ row: i + 1, name: fullName, code: finalCode, status });
  }
  updatedShortNames.push([finalCode || null]);''')
builder = builder.replace('unshortenedRowsHandled: changedRows.length','annotatedRows: changedRows.length')
(root/'build_second.mjs').write_text(builder,encoding='utf-8')

finalizer = (root/'finalize_squads.py').read_text(encoding='utf-8')
finalizer = finalizer.replace(r'C:\Users\admins003\Desktop\squads.xlsx',r'C:\Users\admins003\Desktop\squads (1).xlsx')
finalizer = finalizer.replace('outputs/squads_20261123','outputs/squads_second_20261123')
finalizer = finalizer.replace('src.max_row==dst.max_row==21675','src.max_row==dst.max_row==21684')
(root/'finalize_second.py').write_text(finalizer,encoding='utf-8')
print(json.dumps({'rows':len(rows)-1,'prior_status_rows':len(prior)}))
