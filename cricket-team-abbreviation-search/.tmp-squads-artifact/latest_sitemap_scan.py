import urllib.request,re,concurrent.futures,html,json
url='https://crex.com/crex_sitemap/team.xml'
r=urllib.request.urlopen(urllib.request.Request(url,headers={'User-Agent':'Mozilla/5.0'}),timeout=20);h=r.read().decode('utf-8','replace');locs=re.findall(r'<loc>([^<]+)</loc>',h)
names=['Khalsa Warriors Nanded','Vav Samaj','Dca Aligarh U23','Dca Jalaun U23','Deesa','Guru Gobind Singh Study Circle','Khalsa Kings Haryana','Meru Thunders','Bagmati Province U19','Dvo Mumbai','Senior Quarters W','Pamba W','Gandaki Province U19','Al-Nujoom','Brahma Warrior','Renegades Chennai','Mavericks Chennai','Mailsi Titans','Rawalpindi United','Fast Runners','Wild Cats','Courageous','Military','Singh-E-Punjab Patiala','Al Buraaq','Ekaa Lions','England A W','Nepal A','India A W','Bhigwan Riders','Patna Pacers','Nairobi Lions','Northern Strikers','Central Smashers','Bhutan','Maldives','Bahrain','Western Province','North West','Lahore Lions']
for name in names:
 slug=re.sub(r'[^a-z0-9]+','-',name.casefold()).strip('-')
 links=[u for u in locs if re.search('/team/'+re.escape(slug)+r'-[a-z0-9]+$',u,re.I)]
 print(name,links)
