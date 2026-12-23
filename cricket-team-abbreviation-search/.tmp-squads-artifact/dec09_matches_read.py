import json
p=r'C:\Users\admins003\.codex\skills\cricket-team-abbreviation-search\.tmp-squads-artifact\dec09_crex_matches.json';x=json.load(open(p,encoding='utf-8'));print(type(x),len(x));print(str(x)[:1800])
