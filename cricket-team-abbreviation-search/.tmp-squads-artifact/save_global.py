from pathlib import Path
import zipfile,xml.etree.ElementTree as E,json,re,collections,csv
from xml.sax.saxutils import escape
work=Path(r'C:\Users\admins003\.codex\skills\cricket-team-abbreviation-search\.tmp-squads-artifact')
plan=json.loads((work/'global_plan.json').read_text(encoding='utf-8'))
source=Path(plan['source'])
staging=work/'global_artifact_authored.xlsx'
outdir=Path(r'C:\Users\admins003\.codex\skills\cricket-team-abbreviation-search\outputs\abbrev-global-20261208-f31a')
outdir.mkdir(parents=True,exist_ok=True)
target=outdir/'squads_简称补全.xlsx'
audit=outdir/'简称核验记录.csv'
ns={'m':'http://schemas.openxmlformats.org/spreadsheetml/2006/main'}
def read_sheet(p):
 with zipfile.ZipFile(p) as z:
  names=z.namelist()
  ss=[]
  if 'xl/sharedStrings.xml' in names:
   ss=[''.join(x.itertext()) for x in E.fromstring(z.read('xl/sharedStrings.xml')).findall('m:si',ns)]
  root=E.fromstring(z.read('xl/worksheets/sheet1.xml'))
  values={}
  for c in root.findall('.//m:c',ns):
   v=c.find('m:v',ns)
   if c.get('t')=='inlineStr': val=''.join(c.find('m:is',ns).itertext())
   elif v is None:val=None
   elif c.get('t')=='s':val=ss[int(v.text)]
   else:val=v.text
   values[c.get('r')]=val
  return values
old=read_sheet(source); authored=read_sheet(staging)
for item in plan['updates']:
 assert authored[f"C{item['row']}"]==item['code'],item
with zipfile.ZipFile(source) as zin:
 sx=zin.read('xl/worksheets/sheet1.xml').decode('utf-8')
 ssx=zin.read('xl/sharedStrings.xml').decode('utf-8')
 strings=[''.join(x.itertext()) for x in E.fromstring(ssx).findall('m:si',ns)]
 index={value:i for i,value in enumerate(strings)}
 added=[]
 for item in plan['updates']:
  code=authored[f"C{item['row']}"]
  if code not in index:
   index[code]=len(strings)+len(added);added.append(code)
 if added:
  ssx=ssx.replace('</sst>',''.join(f'<si><t>{escape(code)}</t></si>' for code in added)+'</sst>')
  ssx=re.sub(r'uniqueCount="(\d+)"',lambda m:f'uniqueCount="{int(m.group(1))+len(added)}"',ssx,count=1)
 for item in plan['updates']:
  cell=f"C{item['row']}"
  idx=index[item['code']]
  pattern=rf'(<c\b(?=[^>]*\br="{cell}")[^>]*>\s*<v>)(\d+)(</v>\s*</c>)'
  sx,n=re.subn(pattern,lambda m:m.group(1)+str(idx)+m.group(3),sx,count=1)
  assert n==1,cell
 with zipfile.ZipFile(target,'w') as zout:
  for info in zin.infolist():
   b=zin.read(info.filename)
   if info.filename=='xl/worksheets/sheet1.xml':b=sx.encode('utf-8')
   elif info.filename=='xl/sharedStrings.xml':b=ssx.encode('utf-8')
   zout.writestr(info,b)
headers=['原工作表行号','ID','Team name','原简称','Short code','操作','Verification status','Code type','Competition/context','Source','Checked on','Confidence','Lookup outcomes','Notes']
with audit.open('w',encoding='utf-8-sig',newline='') as f:
 writer=csv.writer(f);writer.writerow(headers);writer.writerows(plan['report'])
new=read_sheet(target)
assert set(old)==set(new)
allowed={f"C{item['row']}":item['code'] for item in plan['updates']}
changes={a:(old[a],new[a]) for a in old if old[a]!=new[a]}
assert set(changes)==set(allowed),(changes,allowed)
assert all(new[a]==value for a,value in allowed.items())
by_name=collections.defaultdict(set)
blank=0;same=0
for rn in range(2,21944):
 name=new[f'B{rn}'];code=new[f'C{rn}']
 assert isinstance(name,str) and isinstance(code,str)
 blank+=not code.strip()
 same+=name.strip().casefold()==code.strip().casefold()
 by_name[name.strip().casefold()].add(code)
conflicts={n:codes for n,codes in by_name.items() if len(codes)>1}
assert not conflicts,conflicts
with zipfile.ZipFile(source) as a,zipfile.ZipFile(target) as b:
 assert b.testzip() is None
 assert a.namelist()==b.namelist()
 parts=[n for n in a.namelist() if a.read(n)!=b.read(n)]
 assert set(parts)=={'xl/worksheets/sheet1.xml','xl/sharedStrings.xml'}
print(json.dumps({'output':str(target),'audit':str(audit),'records':21942,'updated_cells':len(changes),'supplemented_rows':16,'source_backed_changes':3,'inferred_changes':15,'remaining_blank_shortnames':blank,'remaining_duplicate_name_conflicts':len(conflicts),'retained_fullname_equals_shortname':same,'audit_rows':len(plan['report']),'preserved_unrelated_package_parts':True,'zip_integrity':'passed'},ensure_ascii=False))
