import openpyxl,collections,re
p=r'C:\Users\admins003\.codex\skills\cricket-team-abbreviation-search\outputs\abbrev-update-20261208-7f92\output.xlsx'; s=openpyxl.load_workbook(p,data_only=True).active
rows=[(i,*r) for i,r in enumerate(s.iter_rows(min_row=2,values_only=True),2)]
print('marker values',[(x[0],x[2],x[3]) for x in rows if str(x[3]).strip().lower() in ['null','none','n/a','na','-','--','tba','tbc','unknown','undefined','0']])
print('very long codes',[(x[0],x[2],x[3]) for x in rows if len(str(x[3]))>=12][:100])
print('contains lowercase words',[(x[0],x[2],x[3]) for x in rows if re.search(r'[a-z]{3,}',str(x[3])) and str(x[2]).strip().casefold()!=str(x[3]).strip().casefold()][:100])
print('space trim differences',[(x[0],x[2],x[3]) for x in rows if isinstance(x[3],str) and x[3]!=x[3].strip()][:100])
print('same full tail',[(x[0],x[2],x[3]) for x in rows if str(x[2]).strip().casefold()==str(x[3]).strip().casefold() and x[0]>=19500])
