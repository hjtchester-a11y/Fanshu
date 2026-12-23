import json,collections
x=json.load(open(r'C:\Users\admins003\.codex\skills\cricket-team-abbreviation-search\.tmp-squads-artifact\dec09_crex_matches.json',encoding='utf-8'))
print(x.keys());print('failures',x.get('failures'));print('conflicting',[m for m in x['matches'] if len(m['records'])!=1]);print('last',str(x['matches'][-3:]))
