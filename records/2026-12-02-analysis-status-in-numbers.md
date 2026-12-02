# The analysis status in numbers on the ledger, 2 Dec 2026

## What was asked

In the Claude session of 2 Dec 2026: "On the ledger write the analysis status in numbers".

## Decided without asking

- On the Summary, under the headline figures, a table "Where the analyses stand": one row for each group the Summary lists (the leading slot games, each board or list of picked games, the games already on the studio's record) and one for all games on record. Its columns are the ledger's own states as the pages name them (Analysed, Running, Blocked, Not analysed, and Run found when any game has it), the total, and the share analysed. A game can be in more than one group; "All games" counts each game once.
- The same counts for all games head the Games page.
- Counted by `tools/build_site.py` from `registry/games.json` at each build, so they follow the ledger and are never typed in.
