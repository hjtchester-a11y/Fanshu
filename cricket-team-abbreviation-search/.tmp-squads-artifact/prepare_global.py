from pathlib import Path
import zipfile,xml.etree.ElementTree as E,json,collections,csv
source=Path(r'C:\Users\admins003\.codex\skills\cricket-team-abbreviation-search\outputs\abbrev-update-20261208-7f92\output.xlsx')
work=Path(r'C:\Users\admins003\.codex\skills\cricket-team-abbreviation-search\.tmp-squads-artifact')
ns={'m':'http://schemas.openxmlformats.org/spreadsheetml/2006/main'}
with zipfile.ZipFile(source) as z:
 ss=[''.join(x.itertext()) for x in E.fromstring(z.read('xl/sharedStrings.xml')).findall('m:si',ns)]
 root=E.fromstring(z.read('xl/worksheets/sheet1.xml'))
 rows=[]
 for rr in root.findall('.//m:sheetData/m:row',ns):
  rn=int(rr.attrib['r']); vals={}
  for c in rr.findall('m:c',ns):
   v=c.find('m:v',ns); val=None if v is None else (ss[int(v.text)] if c.get('t')=='s' else v.text)
   vals[c.get('r')]=val
  if rn>1:rows.append({'row':rn,'id':vals.get(f'A{rn}'),'name':vals.get(f'B{rn}'),'old':vals.get(f'C{rn}')})
new_codes={'ideal blasters':'IB','meru thunders':'MT','ideal titans':'IT','al kareem':'AK','england (cyber)':'ENG-CYBER','pakistan (cyber)':'PAK-CYBER','am flash':'AF','royal lions':'RL','goa w':'GOA-W','msc frankfurt':'MSCF','spartans':'SPA','challengers':'CHA','rasasi':'RAS','sindh':'SIN','western province':'WPR'}
verified={
 'meru thunders':('MT','https://www.cricbuzz.com/cricket-team/meru-thunders/3985','Super 90 League 2026'),
 'rocks':('ROCKS','https://www.cricbuzz.com/cricket-team/rocks/928','South African domestic cricket'),
 'south':('SOUTH','https://www.cricbuzz.com/cricket-team/south/403','Domestic representative cricket'),
 'goa':('GOA','https://www.cricbuzz.com/cricket-team/goa/253','Indian domestic cricket'),
 'western province':('WPR','https://www.cricbuzz.com/cricket-team/western-province/917','South African domestic cricket'),
 'uganda':('UGA','https://www.cricbuzz.com/cricket-team/uganda/44','National team'),
 'jersey':('JER','https://www.cricbuzz.com/cricket-team/jersey/303','National team'),
 'italy':('ITA','https://www.cricbuzz.com/cricket-team/italy/527','National team'),
 'maldives':('MDV','https://www.cricbuzz.com/live-cricket-scores/185697/mdv-vs-bhr-5th-match-gelephu-mens-t20i-series-2026',"Gelephu Men's T20I Series 2026")}
prior_inferred={'pirates cc','tasmanian tigers','goa','hsbc','western province','barisal division','queensland bulls','bsv britannia','rc dresden'}
updates=[]; report=[]
for row in rows:
 key=row['name'].strip().casefold(); old=row['old']; new=new_codes.get(key,old)
 row['new']=new
 if new!=old:updates.append({'row':row['row'],'id':row['id'],'name':row['name'],'old':old,'code':new})
 is_same=row['name'].strip().casefold()==str(old).strip().casefold()
 if not (is_same or key in new_codes or key in prior_inferred or key in verified):continue
 url='';context='';confidence='';attempts='';notes=''
 if key in verified:
  code,url,context=verified[key]
  assert new==code,(row,key,code)
  status='来源已核实';ctype='site or feed code';confidence='medium'
  attempts='CREX search API HTTP 403; Cricbuzz exact teamName/teamSName accessible'
  notes='按可访问来源优先级采用 Cricbuzz teamSName'
 elif key in new_codes or key in prior_inferred:
  status='推定，未验证';ctype='inferred short name';confidence='low'
  attempts='CREX search API HTTP 403; Cricbuzz accessible directories no exact matching code; web search tool HTTP 404; other configured sources limited access'
  notes='多词队名取首字母；已有字母缩写保留并缩短后续词；单词队名取前三字母；保留 W 与 cyber 后缀。同名按忽略大小写及首尾空格统一。'
  if key=='spartans':notes='复用同名球队现有 SPA；来源未验证'
  if key in prior_inferred and key not in new_codes:notes='沿用上次推定值；本次仍无适用来源确认'
  if key in {'tasmanian tigers','queensland bulls'}:notes+='；Cricbuzz 有 Tasmania/TAS、Queensland/QL，别名对应关系尚待确认'
  if key=='sindh':notes+='；LogoURI 指向 Singapore，与队名不符，未用队徽地址作为身份依据'
 else:
  status='保留现有短名，未重新验证';ctype='existing short name';confidence='unverified'
  if len(row['name'].split())>1:notes='现有值是字母代码和数字/年龄后缀的组合'
  else:notes='队名本身为短单词、字母代码或包含队伍后缀'
 report.append([row['row'],row['id'],row['name'],old,new,'已补充/修正' if old!=new else '保留',status,ctype,context,url,'2026-12-08',confidence,attempts,notes])
plan={'source':str(source),'updates':updates,'report':report,'row_count':len(rows),'check_date':'2026-12-08','new_codes':new_codes}
(work/'global_plan.json').write_text(json.dumps(plan,ensure_ascii=False,indent=2),encoding='utf-8')
print(json.dumps({'rows':len(rows),'updates':len(updates),'update_groups':len(set(x['name'].casefold() for x in updates)),'rows_with_source_evidence_changed':sum(x['name'].casefold() in verified for x in updates),'inferred_changed':sum(x['name'].casefold() not in verified for x in updates),'audit_rows':len(report),'changed':updates},ensure_ascii=False))
