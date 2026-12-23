from pathlib import Path
import csv,collections
p=Path(r'C:\Users\admins003\.codex\skills\cricket-team-abbreviation-search\outputs\abbrev-revised-20261208-b71e\简称核验记录.csv')
with p.open(encoding='utf-8-sig',newline='') as f:r=list(csv.DictReader(f))
print('status',collections.Counter(x['Verification status'] for x in r))
for x in r:
 if x['Verification status']=='推定，未验证':print(x['Team name'],x['Short code'],x['ID'])
