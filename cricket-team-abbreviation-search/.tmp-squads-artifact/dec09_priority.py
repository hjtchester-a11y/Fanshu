import json
x=json.load(open(r'C:\Users\admins003\.codex\skills\cricket-team-abbreviation-search\.tmp-squads-artifact\dec09_crex_results.json',encoding='utf-8'))
for i in x:
 if i.get('name') in ['Jersey','Uganda','Bahrain','Maldives','Gujarat','Pakistan U19']: print(i)
