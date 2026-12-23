import openpyxl,collections
src=r'C:\Users\admins003\Desktop\squads.xlsx';prev=r'C:\Users\admins003\.codex\skills\cricket-team-abbreviation-search\outputs\abbrev-revised-20261208-b71e\squads_简称修正.xlsx'
def read(p):
 s=openpyxl.load_workbook(p,data_only=True).active
 return {str(r[0]):(i,r[1],r[2],r[3]) for i,r in enumerate(s.iter_rows(min_row=2,values_only=True),2)}
a,b=read(src),read(prev)
print('rows',len(a),len(b),'new',len(a.keys()-b.keys()),'removed',len(b.keys()-a.keys()))
for id in a.keys()-b.keys():print('new',id,a[id])
for id in a.keys()&b.keys():
 if a[id][1:]!=b[id][1:]:print('changed',id,a[id],b[id])
print('current equal full names, multi')
for id,(i,n,c,l) in a.items():
 if isinstance(n,str) and isinstance(c,str) and n.strip().casefold()==c.strip().casefold() and (len(n.split())>1 or len(n)>4): print(id,i,n,repr(c))
