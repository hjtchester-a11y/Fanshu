from pathlib import Path
import openpyxl,glob
p=r'C:\Users\admins003\Desktop\squads.xlsx';outs=sorted(glob.glob(r'C:\Users\admins003\.codex\skills\cricket-team-abbreviation-search\outputs\*\*.xlsx'),key=lambda x:Path(x).stat().st_mtime,reverse=True)
print('candidates',[(x,Path(x).stat().st_mtime) for x in outs[:4]])
def get(p):
 s=openpyxl.load_workbook(p,data_only=True).active
 return {str(r[0]):(i,r[1],r[2]) for i,r in enumerate(s.iter_rows(min_row=2,values_only=True),2)}
a=get(p);b=get(outs[0]);print('source',len(a),'previous',len(b));print('NEW',[(id,a[id]) for id in a.keys()-b.keys()]);print('CHANGED',[(id,a[id],b[id]) for id in a.keys()&b.keys() if a[id][1:]!=b[id][1:]])
