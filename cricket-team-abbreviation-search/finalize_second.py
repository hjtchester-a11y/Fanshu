"""Keep the original XLSX package and copy only the authored edit cells."""
import json
import zipfile
import xml.etree.ElementTree as ET
from pathlib import Path
from collections import Counter
import openpyxl

source = Path(r'C:\Users\admins003\Desktop\squads (1).xlsx')
folder = Path('C:/Users/admins003/.codex/skills/cricket-team-abbreviation-search/outputs/squads_second_20261123')
output = folder/'squads_with_shortnames.xlsx'
temporary = folder/'preservation.tmp'
ns = 'http://schemas.openxmlformats.org/spreadsheetml/2006/main'
q = lambda name: '{'+ns+'}'+name
ET.register_namespace('',ns)
ET.register_namespace('r','http://schemas.openxmlformats.org/officeDocument/2006/relationships')
changes = json.loads((folder/'changes.json').read_text(encoding='utf-8'))
expected = {item['row']:item for item in changes}
sheet_path = 'xl/worksheets/sheet1.xml'

with zipfile.ZipFile(source) as original, zipfile.ZipFile(output) as authored:
    root = ET.fromstring(original.read(sheet_path))
    authored_root = ET.fromstring(authored.read(sheet_path))
    strings = []
    if 'xl/sharedStrings.xml' in authored.namelist():
        strings = [''.join(si.itertext()) for si in ET.fromstring(authored.read('xl/sharedStrings.xml'))]
    authored_cells = {cell.get('r'):cell for cell in authored_root.iter(q('c'))}

    def authored_text(address):
        cell = authored_cells[address]
        if cell.get('t') == 'inlineStr':
            return ''.join(cell.find(q('is')).itertext())
        value = cell.find(q('v'))
        return strings[int(value.text)] if cell.get('t')=='s' else value.text

    def set_text(cell,text):
        for child in list(cell):
            cell.remove(child)
        cell.set('t','inlineStr')
        ET.SubElement(ET.SubElement(cell,q('is')),q('t')).text = text

    data = root.find(q('sheetData'))
    for row in data:
        number = int(row.get('r'))
        if number!=1 and number not in expected:
            continue
        if number in expected:
            cell = next(c for c in row if c.get('r')==f'C{number}')
            set_text(cell,authored_text(f'C{number}'))
        cell = ET.Element(q('c'),{'r':f'F{number}'})
        set_text(cell,authored_text(f'F{number}'))
        row.append(cell)
        if row.get('spans'):
            row.set('spans','1:6')
    root.find(q('dimension')).set('ref',f'A1:F{len(data)}')
    cols = root.find(q('cols'))
    if cols is None:
        cols = ET.Element(q('cols'))
        root.insert(list(root).index(data),cols)
    ET.SubElement(cols,q('col'),{'min':'6','max':'6','width':'28','customWidth':'1'})
    with zipfile.ZipFile(temporary,'w',compression=zipfile.ZIP_DEFLATED) as final:
        for entry in original.infolist():
            content = original.read(entry.filename)
            if entry.filename==sheet_path:
                content = ET.tostring(root,encoding='utf-8',xml_declaration=True)
            final.writestr(entry,content)
temporary.replace(output)

# Reopen the saved file only for independent verification.
a = openpyxl.load_workbook(source,data_only=False)
b = openpyxl.load_workbook(output,data_only=False)
assert a.sheetnames==b.sheetnames
src,dst = a.active,b.active
assert src.max_row==dst.max_row==21684
assert dst.max_column==6
actual_changes = []
for rownum in range(1,src.max_row+1):
    for col in range(1,6):
        old,new = src.cell(rownum,col),dst.cell(rownum,col)
        if col==3 and rownum in expected:
            assert new.value==expected[rownum]['code'],(rownum,new.value)
            if old.value!=new.value:
                actual_changes.append(rownum)
        else:
            assert old.value==new.value,(old.coordinate,old.value,new.value)
            assert old.data_type==new.data_type,old.coordinate
        assert old._style==new._style,old.coordinate
    status = dst.cell(rownum,6).value
    if rownum==1:
        assert status=='ShortNameStatus'
    elif rownum in expected:
        assert status==expected[rownum]['status'],(rownum,status)
    else:
        assert status is None,rownum
assert src.freeze_panes==dst.freeze_panes
assert src.auto_filter==dst.auto_filter
assert str(src.merged_cells)==str(dst.merged_cells)
with zipfile.ZipFile(source) as za,zipfile.ZipFile(output) as zb:
    assert za.namelist()==zb.namelist()
    assert all(za.read(name)==zb.read(name) for name in za.namelist() if name!=sheet_path)
print(json.dumps({'output':str(output),'team_rows':dst.max_row-1,'shortnames_changed':len(actual_changes),
                  'status_rows':len(expected),'status_counts':Counter(item['status'] for item in changes),
                  'preserved_other_columns':True,'preserved_other_package_parts':True,
                  'samples':[(r,dst.cell(r,2).value,dst.cell(r,3).value) for r in actual_changes[:10]]},
                 ensure_ascii=True))
