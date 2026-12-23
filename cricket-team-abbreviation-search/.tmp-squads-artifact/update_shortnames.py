from pathlib import Path
import zipfile, re, xml.etree.ElementTree as ET, openpyxl, hashlib

source = Path(r'C:\Users\admins003\Desktop\squads.xlsx')
out_dir = Path(r'C:\Users\admins003\.codex\skills\cricket-team-abbreviation-search\outputs\abbrev-update-20261208-7f92')
out_dir.mkdir(parents=True, exist_ok=True)
target = out_dir / 'output.xlsx'

codes = {
    'pirates cc': 'PCC',
    'tasmanian tigers': 'TAS',
    'goa': 'GOA',
    'hsbc': 'HSBC',
    'western province': 'WP',
    'uganda': 'UGA',
    'barisal division': 'BD',
    'jersey': 'JER',
    'italy': 'ITA',
    'queensland bulls': 'QLD',
    'maldives': 'MDV',
    'bsv britannia': 'BSVB',
    'rc dresden': 'RCD',
}
ns = {'m': 'http://schemas.openxmlformats.org/spreadsheetml/2006/main'}
with zipfile.ZipFile(source, 'r') as zin:
    sheet_xml = zin.read('xl/worksheets/sheet1.xml').decode('utf-8')
    strings_xml = zin.read('xl/sharedStrings.xml').decode('utf-8')
    strings_root = ET.fromstring(strings_xml)
    strings = [''.join(si.itertext()) for si in strings_root.findall('m:si', ns)]
    string_index = {value: index for index, value in enumerate(strings)}
    original_wb = openpyxl.load_workbook(source, data_only=True, read_only=False)
    sheet = original_wb.active
    row_updates = []
    group_counts = {}
    for key, code in codes.items():
        rows = [(row_num, row[1], row[2]) for row_num, row in enumerate(sheet.iter_rows(min_row=2, values_only=True), start=2)
                if isinstance(row[1], str) and row[1].strip().casefold() == key]
        if len(rows) < 2:
            raise RuntimeError(f'Expected repeated team name for {key}, found {len(rows)} rows')
        group_counts[key] = len(rows)
        row_updates.extend((row_num, code, old_code) for row_num, _, old_code in rows if old_code != code)
    if 'JER' not in string_index:
        new_idx = len(strings)
        new_si = '<si><t>JER</t></si>'
        strings_xml = re.sub(r'</sst>', new_si + '</sst>', strings_xml, count=1)
        strings_xml = re.sub(r'count="(\d+)"', lambda m: f'count="{int(m.group(1))+1}"', strings_xml, count=1)
        strings_xml = re.sub(r'uniqueCount="(\d+)"', lambda m: f'uniqueCount="{int(m.group(1))+1}"', strings_xml, count=1)
        string_index['JER'] = new_idx
    for row_num, code, old_code in row_updates:
        cell = f'C{row_num}'
        idx = string_index.get(code)
        if idx is None:
            raise RuntimeError(f'Target code {code!r} is not present in shared strings')
        pattern = rf'(<c\b(?=[^>]*\br="{cell}")[^>]*>\s*<v>)(\d+)(</v>\s*</c>)'
        sheet_xml, count = re.subn(pattern, lambda m: m.group(1) + str(idx) + m.group(3), sheet_xml, count=1)
        if count != 1:
            raise RuntimeError(f'Could not patch cell {cell}')
    with zipfile.ZipFile(target, 'w', compression=zipfile.ZIP_DEFLATED) as zout:
        for item in zin.infolist():
            payload = zin.read(item.filename)
            if item.filename == 'xl/worksheets/sheet1.xml':
                payload = sheet_xml.encode('utf-8')
            elif item.filename == 'xl/sharedStrings.xml':
                payload = strings_xml.encode('utf-8')
            zout.writestr(item, payload)

# Read back and verify every target group and all untouched fields.
source_wb = openpyxl.load_workbook(source, data_only=True, read_only=False)
output_wb = openpyxl.load_workbook(target, data_only=True, read_only=False)
s0, s1 = source_wb.active, output_wb.active
if (s0.max_row, s0.max_column, s1.max_row, s1.max_column) != (21943, 5, 21943, 5):
    raise RuntimeError('Workbook dimensions changed')
allowed = set()
for key, code in codes.items():
    matching_rows = [r for r in range(2, s1.max_row + 1) if isinstance(s1.cell(r, 2).value, str) and s1.cell(r, 2).value.strip().casefold() == key]
    values = {s1.cell(r, 3).value for r in matching_rows}
    if values != {code}:
        raise RuntimeError(f'Inconsistent result for {key}: {values}')
    allowed.update((r, 3) for r in matching_rows)
for row in range(1, s0.max_row + 1):
    for col in range(1, s0.max_column + 1):
        if (row, col) not in allowed and s0.cell(row, col).value != s1.cell(row, col).value:
            raise RuntimeError(f'Unexpected changed value at {row},{col}')
# Check no repeated case-insensitive full name remains with conflicting short names.
from collections import defaultdict
by_name = defaultdict(set)
for r in range(2, s1.max_row + 1):
    name = s1.cell(r, 2).value
    if isinstance(name, str):
        by_name[name.strip().casefold()].add(s1.cell(r, 3).value)
remaining = {name: vals for name, vals in by_name.items() if len(vals) > 1}
if remaining:
    raise RuntimeError(f'Remaining repeated-name conflicts: {remaining}')
print({'file': str(target), 'changed_cells': len(row_updates), 'groups_unified': len(codes), 'rows_per_group': group_counts, 'remaining_name_conflicts': len(remaining), 'source_sha256': hashlib.sha256(source.read_bytes()).hexdigest(), 'output_size': target.stat().st_size})
