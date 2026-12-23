import fs from "node:fs/promises";
import os from "node:os";
import path from "node:path";
import { FileBlob, SpreadsheetFile } from "@oai/artifact-tool";

const inputPath = "C:/Users/admins003/Desktop/squads.xlsx";
const outputDir = "C:/Users/admins003/.codex/skills/cricket-team-abbreviation-search/outputs/squads_20261124";
const outputPath = path.join(outputDir, "squads_with_shortnames.xlsx");

const clean = (value) => String(value ?? "").trim();
const key = (value) => clean(value).toLocaleLowerCase("en-US");

const teamCodes = new Map([
  ["afghanistan", "AFG"], ["australia", "AUS"], ["bangladesh", "BAN"],
  ["england", "ENG"], ["india", "IND"], ["ireland", "IRE"],
  ["netherlands", "NED"], ["new zealand", "NZ"], ["pakistan", "PAK"],
  ["scotland", "SCO"], ["south africa", "SA"], ["sri lanka", "SL"],
  ["united arab emirates", "UAE"], ["united states", "USA"], ["usa", "USA"],
  ["west indies", "WI"], ["zimbabwe", "ZIM"],
  ["chennai super kings", "CSK"], ["delhi capitals", "DC"],
  ["gujarat titans", "GT"], ["kolkata knight riders", "KKR"],
  ["lucknow super giants", "LSG"], ["mumbai indians", "MI"],
  ["punjab kings", "PBKS"], ["rajasthan royals", "RR"],
  ["royal challengers bengaluru", "RCB"], ["sunrisers hyderabad", "SRH"],
]);

function tokenCode(token) {
  const upper = token.toLocaleUpperCase("en-US");
  if (/[.]/.test(token)) return upper.replace(/[^A-Z0-9]/g, "");
  if (/^[A-Z0-9]+(?:-[A-Z0-9]+)*$/.test(upper) && /[0-9-]/.test(upper)) return upper;
  if (/^[A-Z]{2,4}$/.test(token) || ["CMR", "HSBC", "HDFC", "BCCI", "SG", "OCA", "CC", "CSIR"].includes(upper)) return upper;
  if (/\d/.test(upper)) return upper.replace(/[^A-Z0-9]/g, "").slice(0, 4);
  return upper.slice(0, 1);
}

function baseCode(name) {
  const normalized = clean(name).replace(/\s+/g, " ");
  const known = teamCodes.get(key(normalized));
  if (known) return known;

  const tokens = normalized.split(" ").filter(Boolean);
  if (!tokens.length) return "";
  if (tokens.length === 1) {
    const token = tokens[0];
    const upper = token.toLocaleUpperCase("en-US");
    if (/[a-z]/.test(token) && /^[A-Za-z]+-[A-Za-z]+$/.test(token)) return token.split("-").map((part) => part[0].toLocaleUpperCase("en-US")).join("");
    if (/\d|[-]/.test(upper) || token.length <= 4 || token === upper) return upper;
    return upper.slice(0, 3);
  }
  return tokens.map(tokenCode).join("");
}

function shortCode(fullName) {
  const normalizedFull = clean(fullName);
  const outerSuffix = normalizedFull.match(/^(.*\))\s+(U\d+|W|WOMEN)$/i);
  if (outerSuffix) return `${shortCode(outerSuffix[1])}-${outerSuffix[2].toUpperCase().replace("WOMEN", "W")}`;
  const qualified = clean(fullName).match(/^(.*?)\s*\(([^()]*)\)$/);
  if (qualified) {
    const qualifier = clean(qualified[2]);
    const qualifierCode = qualifier.includes(" ")
      ? qualifier.split(/\s+/).map(tokenCode).join("")
      : qualifier.toLocaleUpperCase("en-US").replace(/[^A-Z0-9]/g, "").slice(0, 4);
    return `${baseCode(qualified[1])}-${qualifierCode}`;
  }

  let tokens = clean(fullName).replace(/\s+/g, " ").split(" ").filter(Boolean);
  const suffix = [];
  while (tokens.length) {
    const last = tokens[tokens.length - 1];
    const upper = last.toLocaleUpperCase("en-US");
    if (upper === "W" || upper === "WOMEN") {
      tokens.pop();
      suffix.unshift("W");
      continue;
    }
    if (upper === "XI" && tokens.length > 1 && /^(SECOND|2ND)$/i.test(tokens[tokens.length - 2])) {
      tokens.pop();
      tokens.pop();
      suffix.unshift("2ND-XI");
      continue;
    }
    if (/^U(?:18|19|21|23)$/.test(upper) || upper === "A" || upper === "XI") {
      tokens.pop();
      suffix.unshift(upper);
      continue;
    }
    break;
  }

  const core = baseCode(tokens.join(" "));
  return [core, ...suffix].filter(Boolean).join("-");
}

function alreadyCompact(name) {
  const text = clean(name);
  const compact = text.replace(/[^A-Za-z0-9]/g, "");
  return !/\s/.test(text) && (compact.length <= 4 || (/^[A-Z0-9-]+$/.test(text) && compact.length <= 6));
}

await fs.mkdir(outputDir, { recursive: true });
const workbook = await SpreadsheetFile.importXlsx(await FileBlob.load(inputPath));
const sheet = workbook.worksheets.getItemAt(0);
const sourceData = JSON.parse(await fs.readFile(path.join(outputDir, "source_data.json"), "utf8"));
const sourceRows = sourceData.rows;
const prior = JSON.parse(await fs.readFile(path.join(outputDir, "prior.json"), "utf8"));
const rowCount = sourceRows.length;
// Restore the authoritative source values before editing: the importer can
// misread an empty shared string in the input as its shared-string index.
sheet.getRange(`A1:E${rowCount}`).values = sourceRows;

const before = await workbook.render({ sheetName: sheet.name, range: "A1:E12", scale: 1.5, format: "png" });
await fs.writeFile(path.join(os.tmpdir(), "squads_before.png"), new Uint8Array(await before.arrayBuffer()));

const alternatives = new Map();
for (let i = 1; i < sourceRows.length; i += 1) {
  const fullName = clean(sourceRows[i][1]);
  const existing = clean(sourceRows[i][2]);
  if (!fullName || !existing || key(fullName) === key(existing)) continue;
  const groupKey = key(fullName);
  if (!alternatives.has(groupKey)) alternatives.set(groupKey, new Map());
  const codes = alternatives.get(groupKey);
  codes.set(existing, (codes.get(existing) ?? 0) + 1);
}

const updatedShortNames = [];
const statusValues = [];
const changedRows = [];
let reusedCount = 0;
let inferredCount = 0;
let compactCount = 0;

for (let i = 1; i < sourceRows.length; i += 1) {
  const fullName = clean(sourceRows[i][1]);
  const existing = clean(sourceRows[i][2]);
  let finalCode = existing;
  let status = "";

  const sameNameText = fullName && existing && key(fullName) === key(existing);
  const caseOnlyUnshortened = sameNameText && fullName !== existing && existing !== existing.toLocaleUpperCase("en-US") && !alreadyCompact(fullName);
  if (sameNameText && (fullName === existing || caseOnlyUnshortened)) {
    const choices = alternatives.get(key(fullName));
    if (prior[String(sourceRows[i][0])] && prior[String(sourceRows[i][0])].name === fullName && prior[String(sourceRows[i][0])].code !== existing) {
      finalCode = prior[String(sourceRows[i][0])].code;
      status = prior[String(sourceRows[i][0])].status || "上次表内简称复用，未核实";
      if (status === "推定，未核实") inferredCount += 1; else reusedCount += 1;
    } else if (choices?.size === 1) {
      finalCode = [...choices.keys()][0];
      status = "表内简称复用，未核实";
      reusedCount += 1;
    } else if (!choices?.size && alreadyCompact(fullName)) {
      status = "保留（已有短简称）";
      compactCount += 1;
    } else {
      finalCode = shortCode(fullName);
      status = "推定，未核实";
      inferredCount += 1;
    }
    changedRows.push({ row: i + 1, name: fullName, code: finalCode, status });
  }

  const priorRow = prior[String(sourceRows[i][0])];
  if (!status && priorRow && priorRow.name === fullName && priorRow.code === existing && priorRow.status?.includes("未核实")) {
    status = priorRow.status;
    changedRows.push({ row: i + 1, name: fullName, code: finalCode, status });
  }
  updatedShortNames.push([finalCode || null]);
  statusValues.push([status || null]);
}

const inferredGroups = new Map();
for (const row of changedRows) {
  if (row.status !== "推定，未核实" || prior[String(sourceRows[row.row - 1][0])]) continue;
  const firstToken = clean(row.name).split(/\s+/)[0].toLocaleLowerCase("en-US");
  const groupKey = `${row.code}|${firstToken}`;
  if (!inferredGroups.has(groupKey)) inferredGroups.set(groupKey, new Map());
  inferredGroups.get(groupKey).set(key(row.name), row);
}
for (const group of inferredGroups.values()) {
  const names = [...group.values()];
  if (names.length < 2) continue;
  const lastTokens = names.map((row) => clean(row.name).replace(/\([^)]*\)/g, "").trim().split(/\s+/).at(-1));
  if (new Set(lastTokens.map(key)).size < 2) continue;
  for (let extra = 1; extra <= Math.max(...lastTokens.map((token) => token.length)); extra += 1) {
    const oldCode = names[0].code;
    const candidates = names.map((row, index) => `${row.code}${lastTokens[index].slice(1, extra + 1).toLocaleUpperCase("en-US")}`);
    if (new Set(candidates).size !== candidates.length) continue;
    const codeByName = new Map(names.map((row, index) => [key(row.name), candidates[index]]));
    for (const row of changedRows) {
      const nextCode = codeByName.get(key(row.name));
      if (row.status === "推定，未核实" && nextCode && row.code === oldCode) {
        row.code = nextCode;
        updatedShortNames[row.row - 2] = [nextCode];
      }
    }
    break;
  }
}

sheet.getRange("C2:C" + rowCount).values = updatedShortNames;
sheet.getRange("F1").values = [["ShortNameStatus"]];
sheet.getRange("F2:F" + rowCount).values = statusValues;
sheet.getRange("F1:F" + rowCount).format.columnWidth = 28;
workbook.recalculate();

const auditRows = sheet.getRange(`B2:F${rowCount}`).values;
let nameStillEqualsShort = 0;
let markedCount = 0;
for (const row of auditRows) {
  if (clean(row[0]) && clean(row[0]) === clean(row[1])) nameStillEqualsShort += 1;
  if (clean(row[4])) markedCount += 1;
}
if (markedCount !== changedRows.length) throw new Error(`Status count mismatch: ${markedCount} vs ${changedRows.length}`);

const verifyPreview = await workbook.render({ sheetName: sheet.name, range: "A1:F12", scale: 1.5, format: "png" });
await fs.writeFile(path.join(os.tmpdir(), "squads_after.png"), new Uint8Array(await verifyPreview.arrayBuffer()));
const qualifierPreview = await workbook.render({ sheetName: sheet.name, range: "A3404:F3410", scale: 1.5, format: "png" });
await fs.writeFile(path.join(os.tmpdir(), "squads_qualifiers.png"), new Uint8Array(await qualifierPreview.arrayBuffer()));

const inspect = await workbook.inspect({
  kind: "region",
  sheetId: sheet.name,
  range: "A1:F12",
  maxChars: 3500,
});
const output = await SpreadsheetFile.exportXlsx(workbook);
await output.save(outputPath);
await fs.writeFile(path.join(outputDir, "changes.json"), JSON.stringify(changedRows, null, 2));

console.log(JSON.stringify({
  outputPath,
  sheet: sheet.name,
  rows: rowCount - 1,
  annotatedRows: changedRows.length,
  reusedFromWorkbook: reusedCount,
  inferredUnverified: inferredCount,
  alreadyCompactRetained: compactCount,
  rowsStillEqualToFullName: nameStillEqualsShort,
  statusMarked: markedCount,
  sample: changedRows.slice(0, 15),
  parentheticalSample: changedRows.filter((row) => row.name.includes("(" )).slice(0, 8),
  inspect: inspect.ndjson,
}, null, 2));
