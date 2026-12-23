import json
import re
import html
from html.parser import HTMLParser
from urllib.request import Request, urlopen

class Links(HTMLParser):
    def __init__(self):
        super().__init__()
        self.links = []
    def handle_starttag(self,tag,attrs):
        if tag=='a':
            a=dict(attrs)
            if 'href' in a:
                self.links.append(a['href'])

result=[]
for url in ['https://crex.com/cricket-live-score/adkr-vs-mie-13th-t20-international-league-t20-2026-match-updates-14S3']:
    try:
        with urlopen(Request(url,headers={'User-Agent':'Mozilla/5.0'}),timeout=20) as r:
            content=r.read().decode('utf8','replace')
            status=r.status
        links=Links()
        links.feed(content)
        result.append({'url':url,'status':status,
                       'matches':[html.unescape(m.group(0)) for m in re.finditer(r'.{0,110}(?:MI Emirates|MIE|mi-emirates).{0,180}',content,re.I)][:12],
                       'links':[u for u in links.links if re.search('emirates|teams?',u,re.I)][:25]})
    except Exception as e:
        result.append({'url':url,'error':str(e)})
print(json.dumps(result,ensure_ascii=True))
