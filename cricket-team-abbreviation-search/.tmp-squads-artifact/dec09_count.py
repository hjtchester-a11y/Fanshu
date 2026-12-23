import json
p=r'C:\Users\admins003\.codex\skills\cricket-team-abbreviation-search\.tmp-squads-artifact\dec09_crex_results.json'
a=json.load(open(p,encoding='utf8'));print('all',len(a),'exact',sum(bool(x.get('codes')) for x in a),'errors',[(x['name'],x.get('error')) for x in a if 'error' in x]);print('empty codes',[(x['name'],x['url']) for x in a if not x.get('codes') and 'error' not in x])
