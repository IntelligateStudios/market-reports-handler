---
name: add-market-report
description: Take a new market report PDF into the handler, typed as /add-market-report - taken once, its ranked lists read as printed, joined to the ledger without guessing a match, its 20 leaders fixed, the summary rebuilt; plain requests trigger handle-market-report.
argument-hint: '[report.pdf] [--slug "publisher period"] [--date YYYY-MM-DD] [--plan]'
disable-model-invocation: true
---

# Add a market report (/add-market-report)

For Roei and the analysts (Roei, 10 Dec 2026: simple day-to-day tasks "as / commands in his session"). A front door to `.claude/skills/handle-market-report/SKILL.md` steps 0 to 4 and 6: it asks only what it cannot look up, follows those steps by number, and shows the lists it read before anything joins the ledger. The analyses come after, one game at a time, with `/analyze-next-game`. Read `CLAUDE.md` and `README.md` first; run everything from the repository's root with `python3 -I`.

Arguments: `$ARGUMENTS`
- the PDF's path, the first argument that is not a flag (a file attached in the chat is saved to the scratchpad first): skips "Which PDF";
- `--slug "<publisher period>"`: the folder name after the date, `reports/<YYYY-MM-DD>-<slug>/`; otherwise proposed from the cover and shown in "Take it in";
- `--date YYYY-MM-DD`: the day the report was received (today, UTC, by default);
- `--plan`: step 0's checks and the plan; nothing written, committed or published, and no question asked.

**Called bare.** Look for PDFs, newest first (a PDF found here may still be one taken before: step 0 checks its sha256):
```bash
find . .. ~/Downloads -maxdepth 3 -iname '*.pdf' -not -path '*/reports/*' -not -path '*/node_modules/*' -printf '%T@ %p\n' 2>/dev/null | sort -rn | head -8 | cut -d' ' -f2-
```
One AskUserQuestion: Which PDF: up to four found, the newest "(Recommended)", another path through Other. Who asked and their words for the record are asked plainly when the chat does not hold them.

0. **See where things stand** (SKILL.md step 0). Read only:
   ```bash
   python3 -I tools/ledger.py status | tail -1
   python3 -I tools/ledger.py queue | head -20
   grep -l "$(sha256sum "<pdf>" | cut -d' ' -f1)" reports/*/report.json
   pdftotext -l 2 -layout "<pdf>" - | head -60
   ```
   - The `grep` names a `report.json`: the same file was taken before (`ingest.py` would say so and write nothing). Show that report's title, its leaders with their art status (`report.json` `leaders`, then `ledger.py status`), name `/analyze-next-game`, and stop.
   - A game marked `running` is finished before this report's leaders are analysed (`/finish-stopped-run`); taking the PDF in and reading it can go ahead.
   - The cover gives the publisher, the edition and the period, and so the slug, in the form of the existing folders (`ls reports`: `2026-11-27-eilers-fantini-us-online-game-performance-november`).
   - With `--plan`: print the report id it would get, the steps below and what each writes; stop.
   - Otherwise ask once, before anything is written: Take it in as `reports/<YYYY-MM-DD>-<slug>/`: Go (Recommended) / Plan only / Stop; another slug through Other.

1. **Record first.** `records/<YYYY-MM-DD>-<slug>.md`: what was asked, quoted with who and when; the file's name; "Decided without asking". Later the same file says how the lists were read, what was decided at unify, how it was checked and what stays open. `records/2026-11-27-eilers-fantini-september-october-november.md` is a worked example.

2. **Take the PDF** (SKILL.md step 2):
   ```bash
   python3 -I tools/ingest.py "<pdf>" --slug "<slug>" [--date YYYY-MM-DD]
   ```
   It writes `reports/<id>/` (`source.pdf`, `pages/NNN.txt` and `.png`, `tables/`, `report.json`). "Already taken as reports/<id>": back to step 0's first case.

3. **Read the rankings** into `reports/<id>/rankings.json` (SKILL.md step 3; the schema is README's "`rankings.json`"). Every ranked list the report prints, with its own title, metric, market and page; ranks and values as printed (`null` when none); `type` on a game that is not a slot; lists of providers or operators left out and named in `notes`; `weight` 1 unless the report itself says otherwise, with the reason in the record. Open `pages/NNN.png` (Read it) wherever a ranking is a chart or a table the text scrambles.
   - **Look.** Show one row per list: id, title, page, entries, slot entries ranked 1 to 20; then `notes`; then the page picture of one chart-read list beside its entries. Ask: Accept (Recommended when every list was checked against its page) / Change something (the note through Other) / Redo a list / Stop.

4. **Unify** (SKILL.md step 4):
   ```bash
   python3 -I tools/ledger.py unify <id> --dry-run
   ```
   - "Providers not in registry/providers.json": add the spelling to its key's list under `providers` there (a new provider gets a new short key), then dry-run again.
   - "could not be placed": decide each from the report and the provider's catalogue under `CLAUDE.md`'s rule (the same title from the same provider is the same game; a sequel or a version is another). Where the evidence still fits more than one game, ask, one AskUserQuestion per four names: each question offers up to three of the candidates `unify` printed (more through Other) and "A different game (new)". No option is marked Recommended there: the evidence did not single one out, and a recommendation would be a guess. Someone other than Roei who cannot tell answers "leave it for Roei" through Other: the report then stays taken and read but not unified, and the record names the open names with their candidates. Write each answer into the entry (`"is": "<game id>"` or `"new": true`) and into the record, quoted with who decided.
   - Then the real run, which writes the ledger, `report.json` (its leaders) and `unify.json`:
     ```bash
     python3 -I tools/ledger.py unify <id>
     ```

5. **Build, publish, keep.** Follow `.claude/skills/update-summary/SKILL.md` steps 4 to 6: build, tests, owner check, republish at the one summary address, then the secrets grep and a commit and push of the record, `reports/<id>/`, `registry/` and `site/` on the working branch.

6. **Report** in the chat: the summary's link; the 20 leaders with their points (the handler's rule, called that) and art status; which were new to the ledger and which known, with the report links of those analysed; what waits in `ledger.py queue`; what is blocked and why. Ask: Analyse the next game now (Recommended when the queue holds one not started: read `.claude/skills/analyze-next-game/SKILL.md` and follow it) / Done / Change something; with nothing waiting, Done comes first as the recommendation.

Never: take a file twice, fill or round a rank the report does not give, carry a figure from one list to another, guess a match, write `registry/games.json` or `site/` by hand, or post, send or share the report or the summary (a market report may be licensed; Roei's approval first).
