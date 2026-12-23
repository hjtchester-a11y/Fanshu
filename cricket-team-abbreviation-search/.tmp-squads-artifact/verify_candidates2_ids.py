import openpyxl,collections
p=r'C:\Users\admins003\.codex\skills\cricket-team-abbreviation-search\outputs\abbrev-update-20261208-7f92\output.xlsx'; s=openpyxl.load_workbook(p,data_only=True).active
for i,r in enumerate(s.iter_rows(min_row=2,values_only=True),2):
 if str(r[1]).strip().casefold() in {x.casefold() for x in ['Goa W','USA U19','MSC Frankfurt','Spartans','Challengers','South','Rasasi','Rocks','Sindh']} and str(r[1]).strip().casefold()==str(r[2]).strip().casefold(): print(i,r[0],r[1],r[2],r[3])
