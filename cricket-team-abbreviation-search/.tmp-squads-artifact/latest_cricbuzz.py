import urllib.request,re,html,concurrent.futures
base='https://www.cricbuzz.com';paths=['/cricket-team/domestic','/cricket-team/women','/cricket-team/league','/cricket-team']
targets=['Khalsa Warriors Nanded','Vav Samaj','Dca Aligarh U23','Dca Jalaun U23','Deesa','Guru Gobind Singh Study Circle','Khalsa Kings Haryana','Meru Thunders','Bagmati Province U19','Dvo Mumbai','Senior Quarters W','Pamba W','Gandaki Province U19','Al-Nujoom','Brahma Warrior','Renegades Chennai','Mavericks Chennai','Mailsi Titans','Rawalpindi United','Fast Runners','Wild Cats','Courageous','Military','Singh-E-Punjab Patiala','Al Buraaq','Ekaa Lions','England A W','Nepal A','India A W','Bhigwan Riders','Patna Pacers','Nairobi Lions','Northern Strikers','Central Smashers','Bhutan','Maldives','Bahrain','Western Province','North West','Lahore Lions']
def get(path):
 try:
  r=urllib.request.urlopen(urllib.request.Request(base+path,headers={'User-Agent':'Mozilla/5.0'}),timeout=18);h=r.read().decode('utf-8','replace').replace('\\"','"'); pairs=re.findall(r'"teamName":"([^"]+)","teamSName":"([^"]+)"',h)
  return path,r.status,len(h),list(dict.fromkeys((n,c) for n,c in pairs if n.strip().casefold() in {x.casefold() for x in targets}))
 except Exception as e:return path,type(e).__name__,str(e)
with concurrent.futures.ThreadPoolExecutor(max_workers=4) as ex:
 for a in ex.map(get,paths):print(a,flush=True)
