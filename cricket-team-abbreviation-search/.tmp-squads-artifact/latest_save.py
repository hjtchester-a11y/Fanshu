from pathlib import Path
import zipfile,xml.etree.ElementTree as E,json,re,csv,hashlib,collections
from xml.sax.saxutils import escape
work=Path(r'C:\Users\admins003\.codex\skills\cricket-team-abbreviation-search\.tmp-squads-artifact')
plan=json.loads((work/'latest_plan.json').read_text(encoding='utf-8'))
source=Path(plan['source']);authored_path=work/'latest_authored.xlsx'
outdir=Path(r'C:\Users\admins003\.codex\skills\cricket-team-abbreviation-search\outputs\abbrev-20261208-d927')
outdir.mkdir(parents=True,exist_ok=True)
output=outdir/'squads_简称更新.xlsx';audit_path=outdir/'简称核验记录.csv'
ns={'m':'http://schemas.openxmlformats.org/spreadsheetml/2006/main'}
def read(p):
 with zipfile.ZipFile(p) as z:
  ss=[''.join(x.itertext()) for x in E.fromstring(z.read('xl/sharedStrings.xml')).findall('m:si',ns)] if 'xl/sharedStrings.xml' in z.namelist() else []
  root=E.fromstring(z.read('xl/worksheets/sheet1.xml'));data={}
  for c in root.findall('.//m:sheetData/m:row/m:c',ns):
   v=c.find('m:v',ns)
   if c.get('t')=='inlineStr':val=''.join(c.find('m:is',ns).itertext())
   elif v is None:val=None
   elif c.get('t')=='s':val=ss[int(v.text)]
   else:val=v.text
   data[c.get('r')]=val
  return data
assert hashlib.sha256(source.read_bytes()).hexdigest()==plan['source_sha256'],'Source changed while editing'
authored=read(authored_path);old=read(source)
for item in plan['updates']:assert authored[f"C{item['row']}"]==item['code']
with zipfile.ZipFile(source) as zin:
 sx=zin.read('xl/worksheets/sheet1.xml').decode('utf-8');ssx=zin.read('xl/sharedStrings.xml').decode('utf-8')
 strings=[''.join(x.itertext()) for x in E.fromstring(ssx).findall('m:si',ns)];index={x:i for i,x in enumerate(strings)};new_strings=[]
 for item in plan['updates']:
  code=authored[f"C{item['row']}"]
  if code not in index:index[code]=len(strings)+len(new_strings);new_strings.append(code)
 if new_strings:
  ssx=ssx.replace('</sst>',''.join(f'<si><t>{escape(x)}</t></si>' for x in new_strings)+'</sst>')
  ssx=re.sub(r'uniqueCount="(\d+)"',lambda m:f'uniqueCount="{int(m.group(1))+len(new_strings)}"',ssx,count=1)
 for item in plan['updates']:
  cell=f"C{item['row']}";idx=index[item['code']]
  pattern=rf'(<c\b(?=[^>]*\br="{cell}")[^>]*>\s*<v>)(\d+)(</v>\s*</c>)'
  sx,count=re.subn(pattern,lambda m:m.group(1)+str(idx)+m.group(3),sx,count=1);assert count==1,cell
 with zipfile.ZipFile(output,'w') as zout:
  for item in zin.infolist():
   b=zin.read(item.filename)
   if item.filename=='xl/worksheets/sheet1.xml':b=sx.encode('utf-8')
   elif item.filename=='xl/sharedStrings.xml':b=ssx.encode('utf-8')
   zout.writestr(item,b)
headers=['原工作表行号','ID','Team name','原简称','Short code','操作','Verification status','Code type','Competition/context','Country/region','来源队名','Source','Checked on','Confidence','Lookup outcomes','Notes']
with audit_path.open('w',encoding='utf-8-sig',newline='') as f:
 writer=csv.writer(f);writer.writerow(headers);writer.writerows(plan['audit'])
new=read(output);assert set(new)==set(old)
expected={f"C{u['row']}":u['code'] for u in plan['updates']}
actual={cell for cell in old if old[cell]!=new[cell]}
assert actual==set(expected),actual
assert all(new[cell]==code for cell,code in expected.items())
byname=collections.defaultdict(set);blanks=0
for row in range(2,plan['maxrow']+1):
 name=new[f'B{row}'];short=new[f'C{row}'];assert name and short
 blanks+=not short.strip();byname[name.strip().casefold()].add(short)
conflicts={name:codes for name,codes in byname.items() if len(codes)>1};assert not conflicts
with zipfile.ZipFile(source) as a,zipfile.ZipFile(output) as b:
 assert b.testzip() is None and a.namelist()==b.namelist()
 changed_parts=[n for n in a.namelist() if a.read(n)!=b.read(n)]
 assert set(changed_parts)<=set(['xl/worksheets/sheet1.xml','xl/sharedStrings.xml'])
assert hashlib.sha256(source.read_bytes()).hexdigest()==plan['source_sha256']
status=collections.Counter(x[6] for x in plan['audit'] if x[5]=='已补充/修正')
print(json.dumps({'output':str(output),'audit':str(audit_path),'records':plan['rows'],'changed_shortnames':len(actual),'changed_by_status':status,'blank_shortnames':blanks,'duplicate_name_conflicts':len(conflicts),'audit_rows':len(plan['audit']),'changed_package_parts':changed_parts,'output_bytes':output.stat().st_size,'integrity':'passed'},ensure_ascii=True))
