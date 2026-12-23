from pathlib import Path
import json,csv,openpyxl,collections
p=Path(r'C:\Users\admins003\Desktop\squads.xlsx')
s=openpyxl.load_workbook(p,data_only=True).active
rows=[{'row':i,'id':str(r[0]),'name':r[1],'code':r[2],'logo':r[3]} for i,r in enumerate(s.iter_rows(min_row=2,values_only=True),2)]
prior=Path(r'C:\Users\admins003\.codex\skills\cricket-team-abbreviation-search\outputs\abbrev-global-20261208-f31a\简称核验记录.csv')
pr={}
with prior.open(encoding='utf-8-sig',newline='') as f:
 rd=list(csv.DictReader(f))
 for r in rd:pr[r['ID']]=r
print('prior audit records',len(pr))
carry=[(x['row'],x['id'],x['name'],x['code'],pr[x['id']]['Short code'],pr[x['id']]['Verification status']) for x in rows if x['id'] in pr and pr[x['id']]['Verification status']=='推定，未验证']
print('pending prior inferred',len(carry));print(json.dumps(carry,ensure_ascii=False))
