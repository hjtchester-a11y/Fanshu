import openpyxl,collections
p=r'C:\Users\admins003\.codex\skills\cricket-team-abbreviation-search\outputs\abbrev-update-20261208-7f92\output.xlsx'; s=openpyxl.load_workbook(p,data_only=True).active
names=['Ideal Blasters','Meru Thunders','Ideal Titans','Al Kareem','Asn 11','England (cyber)','Pakistan (cyber)','Am Flash','Royal Lions','USA U19','Goa W','MSC Frankfurt','Spartans','Challengers','Rasasi','Sindh','South','Rocks']
for name in names:
 rows=[(i,r[0],r[1],r[2],r[3]) for i,r in enumerate(s.iter_rows(min_row=2,values_only=True),2) if str(r[1]).strip().casefold()==name.casefold()]
 print(name,rows)
