import fs from 'node:fs/promises';
import path from 'node:path';
import {FileBlob, SpreadsheetFile} from '@oai/artifact-tool';
const workDir = 'C:/Users/admins003/.codex/skills/cricket-team-abbreviation-search/.tmp-squads-artifact';
const plan = JSON.parse(await fs.readFile(path.join(workDir,'global_plan.json'),'utf8'));
const workbook = await SpreadsheetFile.importXlsx(await FileBlob.load(plan.source));
const sheet = workbook.worksheets.getItem('Sheet1');
for (const item of plan.updates) {
  sheet.getRange(`C${item.row}`).values = [[item.code]];
}
workbook.recalculate();
console.log((await workbook.inspect({kind:'table',range:'Sheet1!B1:C6',tableMaxRows:6,tableMaxCols:2,maxChars:1800})).ndjson);
console.log((await workbook.inspect({kind:'match',searchTerm:'#REF!|#DIV/0!|#VALUE!|#NAME\\?|#N/A|#NUM!|#NULL!|#SPILL!|#CALC!',options:{useRegex:true,maxResults:30},summary:'formula error scan',maxChars:1000})).ndjson);
const output = await SpreadsheetFile.exportXlsx(workbook);
await output.save(path.join(workDir,'global_artifact_authored.xlsx'));
// Render the changed values in a review copy with readable column widths.
sheet.getRange('B:C').format.columnWidth = 27;
const preview = await workbook.render({sheetName:'Sheet1',range:'B1:C6',format:'png',scale:1.5});
await fs.writeFile(path.join(workDir,'global_preview.png'),new Uint8Array(await preview.arrayBuffer()));
console.log(JSON.stringify({authoredCells:plan.updates.length}));
