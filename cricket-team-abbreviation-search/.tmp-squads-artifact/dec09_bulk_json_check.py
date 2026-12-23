import json
p=r'C:\Users\admins003\.codex\skills\cricket-team-abbreviation-search\.tmp-squads-artifact\dec09_crex_matches.json';d=json.load(open(p,encoding='utf-8'))
print('multiple',[(x['workbook_name'],x['records']) for x in d['matches'] if len(x['records'])>1]);print('special',[(x['workbook_name'],x['records']) for x in d['matches'] if x['workbook_name'] in ['Bahrain','Maldives','Jersey','Uganda']]);print('new matched',[(x['workbook_name'],x['records']) for x in d['matches'] if '1st Xi' in x['workbook_name']])
