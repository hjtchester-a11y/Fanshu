from urllib.request import Request, urlopen
import re

url = "https://www.fancode.com/cricket/tour/haridwar-t20-league-2026-20105460/matches/cricket-4251647/live-match-info"
request = Request(url, headers={"User-Agent": "Mozilla/5.0"})
with urlopen(request, timeout=20) as response:
    page = response.read().decode("utf-8", "replace")
    print("status", response.status, "url", response.url, "length", len(page))

key_pattern = re.compile(
    r'"([^"]*(?:shortName|teamSName|short_name|abbreviation|teamCode|team_code)[^"]*)"\s*:',
    re.I,
)
print("candidate fields", sorted(set(key_pattern.findall(page))))
for word in ("Jwala Kings", "Roorkee Striker", "JWK", "ROS"):
    positions = [match.start() for match in re.finditer(re.escape(word), page, re.I)]
    print(word, "hits", len(positions))
    for position in positions[:2]:
        print(page[max(0, position - 300):position + 500].replace("\n", " ")[:900])
