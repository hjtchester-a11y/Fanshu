from pathlib import Path
import openpyxl,csv,json,collections,hashlib
source=Path(r'C:\Users\admins003\Desktop\squads.xlsx')
previous=Path(r'C:\Users\admins003\.codex\skills\cricket-team-abbreviation-search\outputs\abbrev-revised-20261208-b71e\squads_简称修正.xlsx')
prior_path=previous.parent/'简称核验记录.csv';work=Path(r'C:\Users\admins003\.codex\skills\cricket-team-abbreviation-search\.tmp-squads-artifact')
s=openpyxl.load_workbook(source,data_only=True).active
rows=[{'row':i,'id':str(r[0]),'name':r[1],'old':r[2]} for i,r in enumerate(s.iter_rows(min_row=2,values_only=True),2)]
prior_rows={str(r[0]):r for r in openpyxl.load_workbook(previous,data_only=True).active.iter_rows(min_row=2,values_only=True)}
with prior_path.open(encoding='utf-8-sig',newline='') as f: prior={r['ID']:r for r in csv.DictReader(f)}
# Team names use a case-insensitive exact match. Historical values require ID plus name match.
fallback={'khalsa warriors nanded':'KWN','vav samaj':'VS','dca aligarh u23':'DCA-U23','dca jalaun u23':'DCJ-U23'}
verified={
'meru thunders':('MT','Cricbuzz','https://www.cricbuzz.com/cricket-team/meru-thunders/3985','Meru Thunders','Super 90 League 2026','Kenya','CREX sitemap no exact team entry; Cricbuzz teamInfo.teamSName'),
'nepal a':('NEP-A','CREX','https://crex.com/team/nepal-a-1GD','Nepal A','National A team','Nepal','Cricbuzz uses NEP A; CREX priority'),
'nairobi lions':('NL','CREX','https://crex.com/team/nairobi-lions-1M1','Nairobi Lions','Super 90 League 2026','Kenya','CREX n/sn'),
'northern strikers':('NS','CREX','https://crex.com/team/central-smashers-DI','Northern Strikers',"MCA Super Series Men's 50 Overs 2025",'Malaysia','CREX opponent team mapping n/sn'),
'central smashers':('CS','CREX','https://crex.com/team/central-smashers-DI','Central Smashers',"MCA Super Series Men's 50 Overs 2025",'Malaysia','CREX n/sn'),
'bhutan':('BHU','CREX','https://crex.com/team/bhutan-Z9','Bhutan','National team','Bhutan','Cricbuzz BTN; CREX priority'),
'maldives':('MALD','CREX','https://crex.com/team/maldives-IQ','Maldives','National team','Maldives','Cricbuzz MDV; CREX priority'),
'bahrain':('BRN','CREX','https://crex.com/team/bahrain-PM','Bahrain','National team','Bahrain','Cricbuzz BHR; CREX priority'),
'western province':('WP','CREX','https://crex.com/team/western-province-J7','Western Province','Domestic cricket','South Africa','Cricbuzz WPR; CREX priority'),
'usa u19':('USA U19','CREX','https://crex.com/team/usa-u19-TE','USA U19','Under-19 national team','USA','CREX explicitly publishes complete name in short-code field'),
'sindh':('Sindh','CREX','https://crex.com/team/sindh-74','Sindh','Domestic cricket','Pakistan','CREX explicitly publishes complete name in short-code field'),
'england a w':('ENGW-A','CREX','https://crex.com/team/england-a-women-14D','England A Women','Women A team','England','W means Women'),
'india a w':('INDW-A','CREX','https://crex.com/team/india-a-women-PF','India A Women','Women A team','India','W means Women')}
changed_filled=[]
for row in rows:
 key=row['name'].strip().casefold();pr=prior_rows.get(row['id']);sameprior=bool(pr and str(pr[1]).strip().casefold()==key)
 prior_status=prior.get(row['id']);prior_status=prior_status if prior_status and prior_status['Team name'].strip().casefold()==key else None
 is_full=key==str(row['old']).strip().casefold()
 differs_from_prior=sameprior and row['old']!=pr[2]
 if is_full and len(row['name'].split())==1 and len(row['name'])<=4 and key not in verified and (not differs_from_prior or str(pr[2]).strip().casefold()==key):continue
 eligible=key in fallback or key in verified or (is_full and differs_from_prior) or (is_full and len(row['name'].split())>1 and len(str(row['old']))>8) or (prior_status and prior_status['Verification status']=='推定，未验证')
 if not eligible:continue
 if key in verified:new=verified[key][0]
 elif key in fallback:new=fallback[key]
 elif is_full and differs_from_prior:new=pr[2]
 else:new=row['old']
 row['new']=new;row['previous']=pr;row['prior_status']=prior_status
 changed_filled.append(row)
# The prior explicit request requires all identical team names to use the same shortname.
code_by_name={r['name'].strip().casefold():r['new'] for r in changed_filled if r['name'].strip().casefold() in verified or r['name'].strip().casefold() in fallback or r['new']!=r['old']}
updates=[]
for row in rows:
 key=row['name'].strip().casefold();new=code_by_name.get(key,row['old'])
 if new!=row['old']:updates.append({'row':row['row'],'id':row['id'],'name':row['name'],'old':row['old'],'code':new})
lookup='CREX search API HTTP 403, publicly available https://crex.com/crex_sitemap/team.xml and cricket-live-score.xml HTTP 200, no exact matching team/code found; Cricbuzz https://www.cricbuzz.com/cricket-team/domestic, /women, /league HTTP 200, no exact eligible team/code; historical workbook ID and name compared.'
audit=[]
for row in rows:
 key=row['name'].strip().casefold();pr=prior_rows.get(row['id']);match=bool(pr and str(pr[1]).strip().casefold()==key);ps=prior.get(row['id']);ps=ps if ps and ps['Team name'].strip().casefold()==key else None
 new=code_by_name.get(key,row['old']);is_full=key==str(row['old']).strip().casefold()
 # Preserve status of earlier inferences including same-name rows and include all reviewed candidates.
 if not (key in code_by_name or key in verified or (ps and ps['Verification status']=='推定，未验证') or (is_full and len(row['name'].split())>1)):continue
 status='';ctype='';context='';country='';source_name='';url='';confidence='';outcomes='';notes=''
 if key in verified:
  code,provider,url,source_name,context,country,notes=verified[key];assert code==new;status='来源已核实';ctype='site or feed code';confidence='medium';outcomes='CREX or Cricbuzz accessible direct team-to-code field; checked 2026-12-08.'
 elif key=='lahore lions':
  status='推定，未验证';ctype='inferred short name';confidence='low';outcomes='CREX sitemap no exact result; Cricbuzz https://www.cricbuzz.com/cricket-team/lahore-lions/293 shows Lahore Lions LHL; workbook has no competition/season context';notes='历史 ID 对应 LL；Cricbuzz LHL 与历史 LL 有冲突，队伍上下文不足，暂沿用历史值。'
 elif key in fallback:
  status='推定，未验证';ctype='inferred short name';confidence='low';outcomes=lookup;notes='取队名首字母；保留 DCA 和 U23，其中 DCA-U23/DCJ-U23 区分 Aligarh 与 Jalaun。'
 elif ps and ps['Verification status']=='推定，未验证':
  status='推定，未验证';ctype='inferred short name';confidence='low';outcomes=ps['Lookup outcomes']+'; CREX sitemap rechecked 2026-12-08, no exact match.';notes=ps['Notes']
 elif row['old']!=new:
  status='沿用历史简称，未验证';ctype='existing short name';confidence='unverified';outcomes=lookup;notes='按相同 ID 和队名匹配历史记录；未确认来源。'
  if key=='guru gobind singh study circle':notes='沿用历史 GCSSC；字母顺序与常规首字母 GGSSC 有差异，缺少来源确认。'
  if key=='north west':notes='历史代码 NW；CREX 的 North West Dragons / Warriors 均为不同名称，缺少身份上下文。'
 else:
  status='保留现有短名，未重新验证';ctype='existing short name';confidence='unverified';notes='现有字母代码与数字/年龄后缀组合。'
 audit.append([row['row'],row['id'],row['name'],row['old'],new,'已补充/修正' if row['old']!=new else '保留',status,ctype,context,country,source_name,url,'2026-12-08',confidence,outcomes,notes])
by=collections.defaultdict(set)
for row in rows:by[row['name'].strip().casefold()].add(code_by_name.get(row['name'].strip().casefold(),row['old']))
conflicts={k:list(v) for k,v in by.items() if len(v)>1}
assert not conflicts,conflicts
plan={'source':str(source),'source_sha256':hashlib.sha256(source.read_bytes()).hexdigest(),'sheet':s.title,'rows':len(rows),'maxrow':s.max_row,'updates':updates,'audit':audit,'checked_on':'2026-12-08'}
(work/'latest_plan.json').write_text(json.dumps(plan,ensure_ascii=False,indent=2),encoding='utf-8')
print(json.dumps({'total':len(rows),'updated':len(updates),'audit_records':len(audit),'same_name_conflicts':len(conflicts),'updates':updates},ensure_ascii=True))

