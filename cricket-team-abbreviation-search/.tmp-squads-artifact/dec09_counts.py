import openpyxl,collections,json
p=r'C:\Users\admins003\Desktop\squads.xlsx'; q=r'C:\Users\admins003\.codex\skills\cricket-team-abbreviation-search\outputs\abbrev-20261208-d927\squads_简称更新.xlsx'
a=list(openpyxl.load_workbook(p,data_only=True).active.iter_rows(min_row=2,values_only=True));b=list(openpyxl.load_workbook(q,data_only=True).active.iter_rows(min_row=2,values_only=True)); prev={str(r[0]):r for r in b}
conf=collections.defaultdict(list);changes=[]; same=[]
for i,r in enumerate(a,2):
 name=str(r[1]).strip(); short=str(r[2]).strip();conf[name.casefold()].append((i,r[0],r[2]));
 if name.casefold()==short.casefold():same.append((i,r[0],name,short))
 o=prev.get(str(r[0]));
 if o and name.casefold()==str(o[1]).strip().casefold() and r[2]!=o[2]:changes.append((i,r[0],name,short,o[2]))
print('unchangedID_name_short_diff',len(changes),'of which fullnames',sum(x[2].casefold()==x[3].casefold() for x in changes));print('blank',sum(not r[2] or not str(r[2]).strip() for r in a));print('same',len(same),'same_multi',sum(len(x[2].split())>1 for x in same));print('conflicts',sum(len({x[2] for x in v})>1 for v in conf.values()))
print('conflict list')
for n,v in conf.items():
 if len({x[2] for x in v})>1:print(n, v)
print('name changes',[(str(r[0]),r[1],prev[str(r[0])][1]) for r in a if str(r[0]) in prev and str(r[1]).strip().casefold()!=str(prev[str(r[0])][1]).strip().casefold()][:20])
