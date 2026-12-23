# Cricket source registry

Use these URLs as the default candidate source pool. Availability, page structure, and coverage can change, so inspect the live page during each task rather than assuming a fixed endpoint or schema.

| Source | URL | Typical use | Priority guidance |
|---|---|---|---|
| CREX | https://crex.com/ | Scores, fixtures, team labels | Use for site/feed codes only unless a code is explicitly labeled official. |
| Cricbuzz | https://www.cricbuzz.com/ | Scores, schedules, team pages | Useful for media short names and scorecard labels. |
| CricTracker | https://www.crictracker.com/ | News, fixtures, team references | Use as a secondary media source. |
| Cricmetric | https://www.cricmetric.com/ | Scores and statistics | Treat labels as site/feed codes unless the page states otherwise. |
| ESPNcricinfo / Cricinfo | https://www.cricinfo.com/ | International and domestic cricket reference | Prefer explicit team or competition labels; verify older aliases and franchise names. |
| BCCI | https://www.bcci.tv/ | Indian governing-body material | Prefer for BCCI competitions and India-related official context. |
| CricHeroes | https://cricheroes.com/ | Grassroots and local teams | Preserve the exact local team name and competition context. |
| Styx Sports | https://www.styxsports.com/ | Scores and team listings | Treat labels as source-specific unless explicitly defined. |
| CricGiri | https://www.cricgiri.com/ | Cricket coverage and team references | Use as a secondary source and verify against a stronger source where possible. |
| ICC | https://www.icc-cricket.com/ | International teams and governing-body context | Highest priority for ICC member/team context when an explicit code is present. |
| Cricket Australia Play Cricket | https://play.cricket.com.au/ | Australian community cricket | Prefer for Australian club and competition context. |
| PlayHQ | https://www.playhq.com/ | Registration and competition team listings | Preserve the competition, association, and season because names can repeat. |
| WA Cricket | https://www.wacricket.com.au/ | Western Australia cricket | Prefer for WA-specific official context. |
| FanCode | https://www.fancode.com/ | Streaming, fixtures, score labels | Use as a media/feed source unless the code is explicitly identified. |
| SofaScore | https://www.sofascore.com/ | Live scores, fixtures, standings, and team pages | Treat short labels or slugs as site/feed identifiers unless the page explicitly defines them as official team codes. Preserve sport, competition, season, and gender context. |
| Flashscore USA | https://www.flashscoreusa.com/ | Live scores, fixtures, standings, and team labels | Treat short labels as site/feed or media identifiers unless explicitly labeled otherwise. Verify team identity against an official or competition source when possible. |

## Source selection

For international or governing-body questions, start with ICC, BCCI, Cricket Australia, or WA Cricket as applicable. For domestic, club, school, or grassroots requests, start with the relevant competition or registration page (Play Cricket, PlayHQ, CricHeroes, or the governing body). Search other configured score, news, and registration sources for corroboration.

### Resolving conflicting codes

First confirm that the records refer to the same team and context, including competition, season, gender, age group, and side. Keep different contexts separate.

When only one eligible source provides a code, copy that source's code exactly. When eligible sources give different codes for the same team and context, select a code in this order:

1. Use CREX's exact code if CREX has an accessible record explicitly matching the team and context.
2. If CREX has no eligible record, use Cricbuzz's exact code when Cricbuzz has an eligible record.
3. If neither CREX nor Cricbuzz has an eligible record, select uniformly at random from the other accessible sources that each explicitly link a code to this team in this context. Draw from distinct source names, not repeated pages or rows. If only one eligible source remains, use that source.

Do not average, concatenate, normalize into a new code, or otherwise author a compromise. Copy the selected source code exactly. Record the selected source, its code, and the competing source codes in Source and Notes, and mark the disagreement. When using the random fallback, state that the source was selected at random. Random selection applies only among eligible records meeting the minimum evidence standard below, never among inaccessible pages, snippets, unrelated teams, or different competitions.

When a source provides a dedicated short-name or code field, copy its value exactly, including when that value happens to match the full team name. Do not replace a published field value with a self-created shorter code. Treat a team name shown only as page text, without a dedicated short-name or code field, as no usable code. If no source provides an eligible code, use the inference fallback in [SKILL.md](../SKILL.md) only when the user permits inference. Clearly distinguish that inference from sourced codes.

Record the page URL and what the lookup returned. Use `no relevant result` for an accessible page without a matching code. Capture access limitations separately, such as `blocked`, `requires login`, or `dynamic page unavailable`. Record search-tool failures separately from page access failures. Search snippets can help locate pages. Verification uses the evidence below.

## Minimum evidence

To mark a code as verified, require either of the following.

1. one accessible page that explicitly labels the abbreviation/code and its team; or
2. two independent accessible sources that use the same short code in the same competition/context.

For results below this standard, follow the inference fallback in [SKILL.md](../SKILL.md) and keep the verification status visible.
