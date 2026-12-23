from pathlib import Path
import openpyxl,csv,json,collections,hashlib,re
work=Path(r'C:\Users\admins003\.codex\skills\cricket-team-abbreviation-search\.tmp-squads-artifact');source=Path(r'C:\Users\admins003\Desktop\squads.xlsx');prev=Path(r'C:\Users\admins003\.codex\skills\cricket-team-abbreviation-search\outputs\abbrev-20261208-d927\squads_简称更新.xlsx');audit_prev=prev.parent/'简称核验记录.csv'
s=openpyxl.load_workbook(source,data_only=True).active
rows=[{'row':i,'id':str(r[0]),'name':r[1],'old':r[2]} for i,r in enumerate(s.iter_rows(min_row=2,values_only=True),2)]
previous={str(r[0]):r for r in openpyxl.load_workbook(prev,data_only=True).active.iter_rows(min_row=2,values_only=True)}
with audit_prev.open(encoding='utf-8-sig',newline='') as f:prior={r['ID']:r for r in csv.DictReader(f)}
crexdata=json.loads((work/'dec09_crex_matches.json').read_text(encoding='utf-8'))
verified={r['workbook_name'].strip().casefold():{'code':r['records'][0]['code'],'url':r['url'],'name':r['records'][0]['source_name']} for r in crexdata['matches'] if r['status']==200 and len(r['records'])==1}
assert len(verified)==len(crexdata['matches'])
club_bases={'camberwell magpies':'CM','richmond':'RICH','carlton':'CARL','northcote':'NORT','ringwood':'RING','dandenong':'DAND','essendon':'ESSE','melbourne university':'MU','kingston hawthorn':'KH','st kilda':'STK','geelong':'GEEL','footscray':'FOOT','casey south melbourne':'CSM','frankston peninsula':'FP','greenvale kangaroos':'GK','melbourne':'MEL'}
def infer(n):
 lower=n.casefold();match=re.match(r'^(.*?)\s+1st\s+xi$',n,re.I)
 if match:
  name=match.group(1).strip();return club_bases[name.casefold()]+'-1ST-XI','复用历史俱乐部简称，补充 1st XI 后缀' if name.casefold()!='melbourne' else '按队名推定 MEL，补充 1st XI 后缀'
 if lower=='anchor':return 'ANC','单词队名取前三个字母'
 if lower=='elite eagles pune (19) u19':return 'EEP-19-U19','按词首字母取 EEP，保留 19 和 U19'
 words=re.findall(r'[A-Za-z0-9]+',n);initials=''.join(w[0].upper() for w in words if w.casefold() not in {'the','of','and'})
 return initials,'按名称中各词首字母推定'
byname=collections.defaultdict(list)
for row in rows:byname[row['name'].strip().casefold()].append(row)
chosen={};reason={}
for key,group in byname.items():
 if key in verified:
  chosen[key]=verified[key]['code'];reason[key]='source';continue
 vals=[]
 for row in group:
  q=previous.get(row['id'])
  if q and str(q[1]).strip().casefold()==key: vals.append(q[2])
 if vals:
  unique=set(vals)
  if len(unique)==1:chosen[key]=vals[0];reason[key]='historical'
  else:raise RuntimeError(f'prior conflict {key} {unique}')
 elif len(group)==1 and row['old'].strip().casefold()==key:
  chosen[key],_ = infer(group[0]['name']);reason[key]='inferred'
 else:
  different={r['old'] for r in group if r['old'].strip().casefold()!=key}
  if len(different)==1:chosen[key]=next(iter(different));reason[key]='existing'
  elif len(different)>1:raise RuntimeError(f'ambiguous existing {key} {different}')
  else:chosen[key],_=infer(group[0]['name']);reason[key]='inferred'
updates=[];audit=[]
for row in rows:
 key=row['name'].strip().casefold();new=chosen[key];q=previous.get(row['id']);matching=bool(q and str(q[1]).strip().casefold()==key); ps=prior.get(row['id']);ps=ps if ps and ps['Team name'].strip().casefold()==key else None
 if new!=row['old']:updates.append({'row':row['row'],'id':row['id'],'name':row['name'],'old':row['old'],'code':new})
 if new==row['old'] and not ps and key not in verified and len(byname[key])==1:continue
 ctx='';country='';src_name='';url='';outcomes='';notes='';confidence='unverified'
 if reason[key]=='source':
  v=verified[key];status='来源已核实';ctype='site or feed code';url=v['url'];src_name=v['name'];confidence='medium';outcomes='CREX 队伍页 HTTP 200，n/sn 明确匹配。'
  before={str(r['old']) for r in byname[key] if str(r['old'])!=new};prev_codes={str(previous[r['id']][2]) for r in byname[key] if r['id'] in previous and previous[r['id']][2]!=new}
  if before or prev_codes:notes='其他现有或历史代码 '+', '.join(sorted(before|prev_codes))+'；按 CREX 当前代码统一。'
 elif reason[key]=='inferred':
  status='推定，未验证';ctype='inferred short name';confidence='low';_,notes=infer(row['name']);outcomes='CREX team sitemap 无对应代码；Cricbuzz 队伍目录无对应代码。'
  if re.search(r'1st\s+xi$',row['name'],re.I):
   ctx='Victorian Premier Cricket，1st XI';country='Australia';outcomes+=' 官方俱乐部目录可访问但无简称字段，PlayHQ 赛季页 HTTP 403。';url='https://www.vicpremiercricket.com.au/';
 elif ps and ps['Verification status']=='推定，未验证':
  status='推定，未验证';ctype='inferred short name';confidence='low';notes=ps['Notes'];outcomes=ps['Lookup outcomes']+'；2026-12-09 CREX 队伍地图复查无精确匹配。'
 elif ps and ps['Verification status']=='来源已核实' and ps['Short code']==new:
  status='历史来源已核实';ctype=ps['Code type'];confidence=ps['Confidence'];url=ps['Source'];src_name=ps.get('来源队名','');ctx=ps['Competition/context'];country=ps.get('Country/region','');notes=ps['Notes'];outcomes='历史 ID 和队名匹配，沿用历史来源记录；本次 CREX 地图无精确匹配。'
 else:
  status='历史简称，未核实' if reason[key]=='historical' else '现有简称，未核实';ctype='existing short name';outcomes='CREX 队伍地图未找到精确匹配；历史记录按 ID 和队名核对。';notes='复用历史或同名现有简称。'
 if key=='guru gobind singh study circle':notes+=' 历史 GCSSC 与常规首字母 GGSSC 有差异，尚无来源确认。'
 if key=='lahore lions' and reason[key]!='source':notes+=' Cricbuzz 使用 LHL，赛事背景不足。'
 audit.append([row['row'],row['id'],row['name'],row['old'],new,'已更新' if new!=row['old'] else '保留',status,ctype,ctx,country,src_name,url,'2026-12-09',confidence,outcomes,notes])
conf={k:list({chosen[k] for _ in v}) for k,v in byname.items() if len({chosen[k] for _ in v})>1};assert not conf
plan={'source':str(source),'source_sha256':hashlib.sha256(source.read_bytes()).hexdigest(),'sheet':s.title,'rows':len(rows),'maxrow':s.max_row,'updates':updates,'audit':audit}
(work/'dec09_plan.json').write_text(json.dumps(plan,ensure_ascii=False,indent=2),encoding='utf-8')
print(json.dumps({'total':len(rows),'updates':len(updates),'source_codes':len(verified),'audit_rows':len(audit),'statuses':collections.Counter(a[6] for a in audit if a[5]=='已更新'),'new_team_changes':[u for u in updates if u['id'] not in previous]},ensure_ascii=True))
