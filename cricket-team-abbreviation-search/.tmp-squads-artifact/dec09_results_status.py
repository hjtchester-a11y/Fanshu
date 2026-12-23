import json
for f in ['dec09_crex_results.json','dec09_crex_matches.json']:
 try:
  x=json.load(open(r'C:\Users\admins003\.codex\skills\cricket-team-abbreviation-search\.tmp-squads-artifact\\'+f,encoding='utf-8')); print(f,'size',len(x));print('errors',[i for i in x if 'error' in i or len(i.get('codes',[]))!=1]);
 except Exception as e:print(f,e)
