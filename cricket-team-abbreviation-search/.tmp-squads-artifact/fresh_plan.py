from pathlib import Path
import openpyxl,json,csv,collections,hashlib
work=Path(r'C:\Users\admins003\.codex\skills\cricket-team-abbreviation-search\.tmp-squads-artifact')
source=Path(r'C:\Users\admins003\Desktop\squads.xlsx')
previous=Path(r'C:\Users\admins003\.codex\skills\cricket-team-abbreviation-search\outputs\abbrev-global-20261208-f31a\squads_简称补全.xlsx')
prior_audit=previous.parent/'简称核验记录.csv'
w=openpyxl.load_workbook(source,data_only=True,read_only=False);s=w.active
rows=[{'row':i,'id':str(r[0]),'name':r[1],'old':r[2],'logo':r[3]} for i,r in enumerate(s.iter_rows(min_row=2,values_only=True),2)]
prior_rows={str(r[0]):r for r in openpyxl.load_workbook(previous,data_only=True).active.iter_rows(min_row=2,values_only=True)}
with prior_audit.open(encoding='utf-8-sig',newline='') as f: prior={r['ID']:r for r in csv.DictReader(f)}
codes={'deesa':'DEE','kushinagar lions':'KL','jsk shashank adventure':'JSA','challengers ghaziabad':'CG','titans ghaziabad':'TG','rani laxmi bai x1 w':'RLBX1-W','ag sports w':'AS-W','strikers':'STRI','millionaires':'MILL','central smashers':'CS','western warriors malaysia':'WW','auckland aces':'AUCK','wellington firebirds':'WEL','western province':'WP','sindh':'Sindh'}
verified={
'central smashers':{'code':'CS','source':'CREX','url':'https://crex.com/team/central-smashers-DI','source_name':'Central Smashers','context':"MCA Super Series Men's 50 Overs 2025",'country':'Malaysia','notes':'明确 n/sn 字段'},
'western warriors malaysia':{'code':'WW','source':'CREX','url':'https://crex.com/team/western-warriors-DL','source_name':'Western Warriors','context':"MCA Super Series Men's 50 Overs 2025",'country':'Malaysia','notes':'匹配 Malaysia 限定；赛事场地 Kuala Lumpur；https://crex.com/cricket-live-score/ns-vs-ww-final-mca-super-series-mens-50-overs-2025-match-updates-UVX'},
'auckland aces':{'code':'AUCK','source':'CREX','url':'https://crex.com/team/auckland-53','source_name':'Auckland','context':'New Zealand domestic cricket','country':'New Zealand','notes':'同一队伍键包含 Auckland Aces；Cricbuzz AKL 与 CREX AUCK 不同，依优先级采用 CREX'},
'wellington firebirds':{'code':'WEL','source':'CREX','url':'https://crex.com/team/wellington-57','source_name':'Wellington','context':'Super Smash 2025-26','country':'New Zealand','notes':'同队映射及 Firebirds 视频标题确认别名；https://crex.com/cricket-live-score/cant-vs-wel-23rd-match-super-smash-2025-26-match-updates-WBK'},
'western province':{'code':'WP','source':'CREX','url':'https://crex.com/team/western-province-J7','source_name':'Western Province','context':'South African domestic cricket','country':'South Africa','notes':'CREX WP；Cricbuzz WPR；按优先级选 CREX'},
'sindh':{'code':'Sindh','source':'CREX','url':'https://crex.com/team/sindh-74','source_name':'Sindh','context':'Pakistan domestic cricket','country':'Pakistan','notes':'CREX 专用 sn 字段明确为 Sindh，复制该原值替换历史推定 SIN；LogoURI 与队名不符，未作为身份依据'}
}
lookup='CREX https://crex.com/api/search/redisearch — HTTP 403; https://crex.com/crex_sitemap/team.xml — HTTP 200, no eligible exact-name entry; Cricbuzz https://www.cricbuzz.com/cricket-team , /domestic , /women , /league — HTTP 200, no eligible exact-name code; CricHeroes https://cricheroes.com/search — HTTP 403'
updates=[];audit=[]
for row in rows:
 key=row['name'].strip().casefold();new=codes.get(key,row['old']);row['new']=new
 oldrow=prior_rows.get(row['id']);oldstatus=prior.get(row['id'])
 match_prior=oldrow is not None and str(oldrow[1]).strip().casefold()==key
 if oldstatus is not None and oldstatus['Team name'].strip().casefold()!=key:oldstatus=None
 if new!=row['old']:updates.append({'row':row['row'],'id':row['id'],'name':row['name'],'old':row['old'],'code':new})
 same=key==str(row['old']).strip().casefold()
 if not (same or key in codes or oldstatus or key=='guru gobind singh study circle'):continue
 country='';context='';url='';source_name='';status='';ctype='existing short name';confidence='unverified';notes='';outcomes=''
 if key in verified:
  v=verified[key];assert new==v['code'];country=v['country'];context=v['context'];url=v['url'];source_name=v['source_name'];status='来源已核实';ctype='site or feed code';confidence='medium';notes=v['notes'];outcomes='CREX source profile HTTP 200; explicit team n/sn field accessible. Search API HTTP 403.'
 elif key in codes:
  status='推定，未验证';ctype='inferred short name';confidence='low';outcomes=lookup
  if match_prior and new==oldrow[2]:notes='按 ID 与完整队名匹配历史记录后复用原简称；保留年龄、数字和女子后缀'
  elif key=='deesa':notes='单词队名取前三字母 DEE；未获得来源代码'
  elif key in ('strikers','millionaires'):notes='复用同名队伍的现有简称，以统一同名记录；未获得来源代码'
  else:notes='按词首字母补充并保留有意义的数字和队伍后缀；未获得来源代码'
 elif oldstatus:
  status=oldstatus['Verification status'];ctype=oldstatus['Code type'];confidence=oldstatus['Confidence'];context=oldstatus['Competition/context'];url=oldstatus['Source'];notes=oldstatus['Notes'];outcomes=oldstatus['Lookup outcomes']
  if status=='推定，未验证':outcomes+='; Current CREX team sitemap checked: no eligible exact-name record; Cricbuzz domestic directory rechecked: no exact match'
 elif key=='guru gobind singh study circle':
  status='现有简称待核实';notes='GCSSC 与常规首字母组合 GGSSC 有差异；未找到适用来源代码，保留现有值';outcomes=lookup
 else:
  status='保留现有短名，未重新验证';notes='队名本身为短词、字母代码或带数字/队伍后缀的短名'
 audit.append([row['row'],row['id'],row['name'],row['old'],new,'已补充/修正' if new!=row['old'] else '保留',status,ctype,context,country,source_name,url,'2026-12-08',confidence,outcomes,notes])
# Every duplicate team name must resolve to one code after applying the selected mapping.
by=collections.defaultdict(set)
for row in rows:by[row['name'].strip().casefold()].add(row['new'])
assert not {k:v for k,v in by.items() if len(v)>1}
plan={'source':str(source),'source_sha256':hashlib.sha256(source.read_bytes()).hexdigest(),'sheet':s.title,'rows':len(rows),'maxrow':s.max_row,'updates':updates,'audit':audit,'checked_on':'2026-12-08'}
(work/'fresh_plan.json').write_text(json.dumps(plan,ensure_ascii=False,indent=2),encoding='utf-8')
print(json.dumps({'records':len(rows),'updates':len(updates),'supplemented':sum(u['old'].strip().casefold()==u['name'].strip().casefold() for u in updates),'verified_changes':sum(u['name'].strip().casefold() in verified for u in updates),'inferred_changes':sum(u['name'].strip().casefold() not in verified for u in updates),'audit_rows':len(audit),'changes':updates},ensure_ascii=True))
