import json,openpyxl,collections
x=json.load(open(r'C:\Users\admins003\.codex\skills\cricket-team-abbreviation-search\.tmp-squads-artifact\dec09_crex_results.json',encoding='utf-8'))
p=openpyxl.load_workbook(r'C:\Users\admins003\.codex\skills\cricket-team-abbreviation-search\outputs\abbrev-20261208-d927\squads_简称更新.xlsx',data_only=True).active
prev={str(r[0]):r for r in p.iter_rows(min_row=2,values_only=True)}
for item in x:
 q=prev.get(item['id']);c=item.get('codes',[])
 if q and len(c)==1 and q[2]!=c[0]:print(item['name'],repr(q[2]),repr(c[0]),item['url'])
