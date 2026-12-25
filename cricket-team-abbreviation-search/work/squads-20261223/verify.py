import json, collections, zipfile, xml.etree.ElementTree as ET, copy
from pathlib import Path
import openpyxl
root=Path(__file__).parent
plan=json.loads((root/'plan.json').read_text())
out=root.parent.parent/'outputs/squads-20261223'
src=openpyxl.load_workbook(plan['source']).active
dst=openpyxl.load_workbook(out/'squads_updated.xlsx').active
assert (src.max_row,src.max_column)==(dst.max_row,dst.max_column)==(22270,5)
assert src.title==dst.title
expected={u['row']:u['code'] for u in plan['updates']}
diff=[]
for r in range(1,src.max_row+1):
    for c in range(1,6):
        a,b=src.cell(r,c),dst.cell(r,c)
        av,bv=a.value,b.value
        if av in ('',None) and bv in ('',None):continue
        if av!=bv:
            assert c==3 and expected.get(r)==bv,(r,c,av,bv)
            diff.append((r,c,av,bv))
        if c==1:assert b.data_type=='s',(r,b.value,b.data_type)
        assert copy.copy(a.font)==copy.copy(b.font),(r,c,'font changed')
        assert copy.copy(a.fill)==copy.copy(b.fill),(r,c,'fill changed')
        assert a.number_format==b.number_format,(r,c,'format changed')
assert len(diff)==len(expected)
audit=openpyxl.load_workbook(out/'abbreviation_audit.xlsx')
assert audit.worksheets[0].max_row==len(plan['audit'])
for i,row in enumerate(plan['audit'],1):
    for j,v in enumerate(row,1):
        actual=audit.worksheets[0].cell(i,j).value
        assert (v or None)==(actual or None),(i,j,v,actual)
assert audit.worksheets[0].freeze_panes is not None
assert len(audit.worksheets[0].tables)==1
ns={'m':'http://schemas.openxmlformats.org/spreadsheetml/2006/main'}
for file in out.glob('*.xlsx'):
    with zipfile.ZipFile(file) as z:
        assert z.testzip() is None
        for f in z.namelist():
            if f.endswith('.xml'):ET.fromstring(z.read(f))
            if f.startswith('xl/worksheets/sheet') and f.endswith('.xml'):
                x=ET.fromstring(z.read(f))
                errors=x.findall('.//m:c[@t="e"]',ns)
                assert not errors,(file,f,errors)
counts=collections.Counter(u['status'] for u in plan['updates'])
summary={'rows':dst.max_row-1,'changed_shortnames':len(diff),'changed_by_status':dict(counts),'audit_rows':len(plan['audit'])-1,'audit_status':plan['summary'],'source_unchanged':True,'other_values_unchanged':True,'id_text_preserved':True}
(root/'verification.json').write_text(json.dumps(summary,ensure_ascii=False,indent=2))
print(json.dumps(summary,ensure_ascii=False,indent=2))
