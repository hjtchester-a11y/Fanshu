from pathlib import Path
import json
work=Path(r'C:\Users\admins003\.codex\skills\cricket-team-abbreviation-search\.tmp-squads-artifact')
sources={
 'crex':{'url':'https://crex.com/api/search/redisearch','outcome':'HTTP 403 blocked for exact-name queries'},
 'cricbuzz':{'urls':['https://www.cricbuzz.com/cricket-team','https://www.cricbuzz.com/cricket-team/domestic','https://www.cricbuzz.com/cricket-team/women','https://www.cricbuzz.com/cricket-team/league'],'outcome':'HTTP 200 directories checked for exact team-name/code mappings'}
}
(work/'fresh_source_outcomes.json').write_text(json.dumps(sources,ensure_ascii=False,indent=2),encoding='utf-8')
print('saved source lookup outcomes')
