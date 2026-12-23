from pathlib import Path
import zipfile,re
src=Path(r'C:\Users\admins003\Desktop\squads.xlsx')
out=Path(r'C:\Users\admins003\.codex\skills\cricket-team-abbreviation-search\outputs\abbrev-update-20261208-7f92\output.xlsx')
with zipfile.ZipFile(src) as a, zipfile.ZipFile(out) as b:
 assert a.testzip() is None and b.testzip() is None
 assert a.namelist()==b.namelist()
 changed=[n for n in a.namelist() if a.read(n)!=b.read(n)]
 count=re.search(rb'count="(\d+)"',b.read('xl/sharedStrings.xml')).group(1).decode()
 unique=re.search(rb'uniqueCount="(\d+)"',b.read('xl/sharedStrings.xml')).group(1).decode()
 print({'zip_integrity':'ok','changed_package_parts':changed,'shared_string_counts':(count,unique),'output_bytes':out.stat().st_size})
