import fs from 'node:fs/promises';
import path from 'node:path';
import {FileBlob,SpreadsheetFile} from '@oai/artifact-tool';
const workDir='C:/Users/admins003/.codex/skills/cricket-team-abbreviation-search/.tmp-squads-artifact';
const plan=JSON.parse(await fs.readFile(path.join(workDir,'latest_plan.json'),'utf8'));
const wb=await SpreadsheetFile.importXlsx(await FileBlob.load(plan.source));
const sh=wb.worksheets.getItem(plan.sheet);
for(const item of plan.updates){sh.getRange(`C${item.row}`).values=[[item.code]];}
wb.recalculate();
console.log((await wb.inspect({kind:'table',range:`${plan.sheet}!B1:C12`,tableMaxRows:12,tableMaxCols:2,maxChars:2600})).ndjson);
console.log((await wb.inspect({kind:'match',searchTerm:'#REF!|#DIV/0!|#VALUE!|#NAME\\?|#N/A|#NUM!|#NULL!|#SPILL!|#CALC!',options:{useRegex:true,maxResults:30},summary:'formula error scan',maxChars:1000})).ndjson);
const output=await SpreadsheetFile.exportXlsx(wb);await output.save(path.join(workDir,'latest_authored.xlsx'));
sh.getRange('B:C').format.columnWidth=32;
const image=await wb.render({sheetName:plan.sheet,range:'B1:C12',format:'png',scale:1.3});
await fs.writeFile(path.join(workDir,'latest_preview.png'),new Uint8Array(await image.arrayBuffer()));
console.log(JSON.stringify({edited:plan.updates.length}));
