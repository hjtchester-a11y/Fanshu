import json
x=json.load(open(r'C:\Users\admins003\.codex\skills\cricket-team-abbreviation-search\.tmp-squads-artifact\dec09_crex_matches.json',encoding='utf-8'))
print([r for r in x['matches'] if r['workbook_name'] in ['Uganda','Jersey','Bahrain','Maldives','Gujarat','Pakistan U19','Jammu and Kashmir']])
