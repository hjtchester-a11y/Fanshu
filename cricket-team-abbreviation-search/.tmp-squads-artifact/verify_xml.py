from pathlib import Path
import zipfile, xml.etree.ElementTree as ET
source=Path(r'C:\Users\admins003\Desktop\squads.xlsx')
out=Path(r'C:\Users\admins003\.codex\skills\cricket-team-abbreviation-search\outputs\abbrev-update-20261208-7f92\output.xlsx')
ns={'m':'http://schemas.openxmlformats.org/spreadsheetml/2006/main'}
codes={'pirates cc':'PCC','tasmanian tigers':'TAS','goa':'GOA','hsbc':'HSBC','western province':'WP','uganda':'UGA','barisal division':'BD','jersey':'JER','italy':'ITA','queensland bulls':'QLD','maldives':'MDV','bsv britannia':'BSVB','rc dresden':'RCD'}
def read_book(path):
 with zipfile.ZipFile(path) as z:
  ssroot=ET.fromstring(z.read('xl/sharedStrings.xml'))
  ss=[''.join(x.itertext()) for x in ssroot.findall('m:si',ns)]
  root=ET.fromstring(z.read('xl/worksheets/sheet1.xml'))
  rows={}
  for row in root.findall('.//m:sheetData/m:row',ns):
   rn=int(row.attrib['r']); cells={}
   for c in row.findall('m:c',ns):
    v=c.find('m:v',ns)
    if v is None: val=None
    elif c.attrib.get('t')=='s': val=ss[int(v.text)]
    else: val=v.text
    cells[c.attrib['r']]=val
   rows[rn]=cells
  return rows
old=read_book(source); new=read_book(out)
assert len(old)==len(new)==21943
conflicts={}; groups={}
for r in range(2,21944):
 name=new[r].get(f'B{r}')
 short=new[r].get(f'C{r}')
 if name is None: continue
 key=name.strip().casefold()
 groups.setdefault(key,[]).append(short)
for key,vals in groups.items():
 if len(set(vals))>1: conflicts[key]=set(vals)
assert not conflicts, conflicts
changed=[]
allowed={}
for key,target in codes.items():
 rs=[r for r in range(2,21944) if new[r].get(f'B{r}') and new[r][f'B{r}'].strip().casefold()==key]
 assert len(rs)>1 and {new[r][f'C{r}'] for r in rs}=={target}, (key,rs)
 for r in rs: allowed[(r,'C')]=target
for r in range(1,21944):
 for col in 'ABCDE':
  before=old[r].get(f'{col}{r}'); after=new[r].get(f'{col}{r}')
  if before!=after:
   if col=='C' and (r,col) in allowed and after==allowed[(r,col)]: changed.append((r,before,after))
   else: raise AssertionError((r,col,before,after))
print({'rows':len(new),'updated_cells':len(changed),'duplicate_name_groups_unified':len(codes),'remaining_duplicate_name_conflicts':len(conflicts),'groups':{key:len([r for r in range(2,21944) if new[r].get(f'B{r}') and new[r][f'B{r}'].strip().casefold()==key]) for key in codes},'path':str(out)})
