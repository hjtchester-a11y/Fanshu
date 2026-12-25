---
name: cricket-team-abbreviation-search
description: Find, map, update, or audit cricket team abbreviations, including spreadsheet requests such as “更新简称”. Verify against configured sources first, then automatically infer missing codes and label them as unverified.
---

# Cricket Team Abbreviation Search

Use this skill when the user asks for cricket team abbreviations, short names, team codes, or a source-backed team-name mapping. Read [references/source-registry.md](references/source-registry.md) for the configured source list and source-priority rules.

## Scope

Treat “all teams” as all teams discoverable for the user's stated competition, season, country, date, or query across the configured sources. If no scope is provided, say that a globally exhaustive list cannot be guaranteed and search the configured sources for the broadest practical set of teams. Ask for a competition or geography only when the missing scope would materially change the result.

The user's configured source pool is:

- CREX
- Cricbuzz
- CricTracker
- Cricmetric
- ESPNcricinfo / Cricinfo
- BCCI
- CricHeroes
- Styx Sports
- CricGiri
- ICC Cricket
- Cricket Australia Play Cricket
- PlayHQ
- WA Cricket
- FanCode
- SofaScore
- Flashscore USA

## Verify before inferring

**Default for “更新简称” and other abbreviation requests: verify first, then automatically infer any missing code without asking for confirmation.** If the user explicitly requests verified codes only or forbids inference, leave unresolved cells unchanged and report `Not found` with the lookup outcome.

For each team in scope that needs a code, including rows with a prior inferred or unverified code, check relevant source-backed mappings already available to the task and look up the team on the relevant configured sites when live access is available. Use the evidence standard in the source registry. Match historical workbook rows by ID and confirm the team name and context before transferring a code.

Use the source-conflict rule in [source-registry.md](references/source-registry.md) whenever eligible sources disagree about the same team and context. Apply the selected source's exact code and do not blend sources or construct a compromise code. Record the selected source and the competing codes.

During spreadsheet updates, carry forward known verification status even if a new workbook omits the status column. Treat a prior inferred code as pending verification even when the short-name cell is populated. Replace it with the selected supported code when the row is in scope and the workbook edit is authorized. Preserve existing user-supplied values outside the requested edit scope and report any conflicts found there.

When the search tool fails, try a relevant direct page through another available method, then continue with other configured sources as needed. Record actual outcomes so a tool error, an inaccessible page, and an accessible page without relevant evidence remain distinguishable.

### Automatic inference

If the relevant checks yield no eligible code, reuse a suitable provisional abbreviation for the same team or derive one from its name. During spreadsheet updates, fill the in-scope `ShortName` cell with the code, including when the cell is blank or repeats a full name as a placeholder. Preserve a dedicated source-published short name even when it equals the full name.

Follow the established naming convention. For a multi-character team name, prefer a readable code of at least two characters and preserve meaningful digits and team suffixes such as `W`, `U19`, and `XI`. Use a one-character code only when it is the team's actual name or an eligible source explicitly publishes it.

Mark each inferred or reused provisional code as `推定未核实` (inferred and unverified) with low confidence in the verification record. Keep only the code in `ShortName`. Record the sources attempted, check date, and reason for falling back. If live lookup is unavailable, check available evidence, record the access limitation, and apply the same fallback.

For an inferred abbreviation of a team name that begins with the Arabic definite article `Al`, retain `Al` as a prefix and abbreviate the following words by their initials. For example, `Al Hilal Association` becomes `Al HA`. Treat this as a naming convention for the abbreviation only. The presence of `Al` does not establish the team's country or region. Preserve an explicit source-published code when one is found.

Match the workbook spelling `Mi Emirates` to `MI Emirates` in the same ILT20 context and use the sourced `MIE` to replace the historical inferred `ME`. [Cricbuzz league teams](https://www.cricbuzz.com/cricket-team/league), [CREX match page](https://crex.com/cricket-live-score/adkr-vs-mie-13th-t20-international-league-t20-2026-match-updates-14S3)

## What counts as an abbreviation

For every result, distinguish the code type:

- `official team code`: explicitly published by a governing body, competition, or team.
- `site or feed code`: a code shown by the source in a URL, API response, scoreboard, table, or other named field.
- `competition code`: a code used for a specific tournament or league.
- `media short name`: a readable shorthand used by a score/news site.
- `inferred short name`: a provisional code derived or reused under [Automatic inference](#automatic-inference).
- `country or region code`: an ISO-like or geographic code; never present it as a team code without evidence.

Prefer explicitly labeled codes over inference. A short name that is merely visible in a page title, URL slug, logo, or search snippet is not automatically an official team code.

## Search and verification workflow

1. Parse the request for competition, season, format, country or region, men's/women's/junior level, and the desired output language or file format. For batches, group matching identities and use relevant league directories or scoreboards to check multiple teams at once.
2. Match available evidence by team name and context, then search relevant official governing-body or competition pages followed by configured score, news, and registration sources. Search more than one source when the code affects identification. Require a team-to-code match for every row marked verified.
3. Capture the full team name, exact code, code type, competition or context, country/region, source URL, page date if shown, and the date checked.
4. Normalize whitespace and obvious punctuation differences, but preserve the source's exact spelling and code in separate fields. Keep distinct teams with similar names separate.
5. Cross-check names and codes across sources. Resolve conflicts using the configured source priority. Keep alternative codes and record why the selected source won.
6. Mark confidence as `high` for an explicit official/competition code confirmed by another reliable source, `medium` for one explicit reliable source or a consistent site/feed code, and `low` for an inferred or weakly supported code.
7. Before delivery, check that no inferred value in scope overrides applicable source evidence. Report the scope, check date, coverage by verification status, source access limitations, and any deduplication or unresolved ambiguity.

## Output

Return a concise table with these columns:

`Team name | Short code | Code type | Competition/context | Country/region | Source | Checked on | Confidence | Notes`

Use the exact source URL in the `Source` cell and cite the supporting page next to the claim when the interface supports citations. For a large result set, provide a readable summary and keep row-level evidence or lookup outcomes in the requested spreadsheet or a companion table, keyed to the team or its workbook ID.

For unresolved teams, follow the inference fallback above. Keep country and league codes distinct from team abbreviations.

If the user asks only for a simple list, keep the visible answer compact but retain source and confidence information in the table. If they ask for “all” teams without a defined boundary, state the operational scope before listing results.
