---
name: add-reference-board
description: Add the games of a Miro board of reference games, or a list file, to the handler, typed as /add-reference-board - the board read only, its games typed into boards/[id]/board.json, joined as picks without guessing a match, the summary rebuilt.
argument-hint: '[Miro board link | list file .xlsx or .csv] [--plan]'
disable-model-invocation: true
---

# Add a board of reference games (/add-reference-board)

For Roei and the analysts (Roei, 10 Dec 2026: simple day-to-day tasks "as / commands in his session"). A front door to `.claude/skills/handle-market-report/SKILL.md` "A Miro board of games" and README's "Boards". A board's games are picks: each is analysed once like a report's leader, and waits in the queue after the leaders (position 99). A market written on a board is the board's note, never a report's figure. Read `CLAUDE.md` and `README.md` first; run everything from the repository's root with `python3 -I`.

Arguments: `$ARGUMENTS`
- the board's link, the first argument that is not a flag (`https://miro.com/app/board/<id>/`), or the path of a list given as a file (Excel or CSV), which is joined the same way with `"kind": "excel"` (the ledger names that source "Excel list") and each game's `row` (worked example: `boards/2026-12-01-excel-list-games/board.json`, `records/2026-12-01-excel-list-games.md`): skips the question for the link;
- `--plan`: step 0's checks and the plan; nothing read from Miro, written, committed or published, and no question asked.

**Called bare.** Ask for the board's link or the list file plainly (only the person has it). The folder, `boards/<today>-<slug of the board's title>/`, is proposed in step 3's look, where it can be changed. Who asked and their words for the record are asked plainly when the chat does not hold them.

0. **See where things stand.** Read only:
   ```bash
   grep -l "<board id from the link>" boards/*/board.json
   grep -l "<list file's name>" boards/*/board.json records/*.md   # for a list file
   python3 -I tools/ledger.py status | tail -1
   ```
   - A `board.json` already holds this link (or a record names this list file): that board is joined. Show its games with each one's art status and report, found through the picks that name the board (`board.json` writes names as the board does, not ledger ids):
     ```bash
     python3 -I -c "import json,sys; [print(g['id'], '|', g['name'], '|', g['analysis']['art']['status'], '|', g['analysis']['art'].get('report') or g['analysis']['art'].get('reason', '')) for g in json.load(open('registry/games.json'))['games'] if any(p.get('board') == sys.argv[1] for p in g.get('picks', []))]" "<folder name under boards/>"
     ```
     Then stop, offering (not doing) a new read of the board for games added since; a second join of the same board replaces its first.
   - With `--plan`: print the board id it would get, the steps below and what each writes; stop.

1. **Record first.** `records/<YYYY-MM-DD>-<slug>.md`: what was asked, quoted with who and when; the link; "Decided without asking". `records/2026-11-27-miro-board-games.md` is the worked example (its table of games as the board writes them).

2. **Read the board, read-only**, with the Miro connector: its headings, stickies, links and pictures' captions. Nothing is written to Miro, ever (CLAUDE.md). When the connector cannot see the board (it is identity-gated) or is not connected, say so and ask the person for the games as text or a screenshot of the board; record which it was. For a list file, print its rows with their numbers, as the file numbers them:
   ```bash
   python3 -I -c "import openpyxl,sys; ws=openpyxl.load_workbook(sys.argv[1], read_only=True).active; [print(i, '|', ' | '.join('' if c is None else str(c) for c in r)) for i, r in enumerate(ws.iter_rows(values_only=True), 1) if any(c is not None for c in r)]" "<file.xlsx>"
   python3 -I -c "import csv,sys; [print(i, '|', ' | '.join(r)) for i, r in enumerate(csv.reader(open(sys.argv[1], newline='')), 1) if any(r)]" "<file.csv>"
   ```

3. **Type the games** into `boards/<YYYY-MM-DD>-<slug>/board.json`: `id`, `title`, `url`, `read` (the day), `about` (what the board holds and how it was read), and `games`, each with `game` and `provider` as the board writes them, and where the board gives them `market`, `note` and `link` (a link never carries a session key). Titles take capitals; the board's own spelling becomes an alias at the join. No provider written: leave `provider` out and say so in `note` (Lucky Penny 2 in `boards/2026-11-27-miro-reference-games/board.json`); a provider guessed from the title is inference and is written as such in the record, never into `provider`.
   - **Look.** Show the folder name and the games as a table (game, provider, market, note). Ask: Accept (Recommended when every heading of the board is in it) / Change something (the folder or a game, the note through Other) / Redo / Stop.

4. **Join** (the dry run writes nothing):
   ```bash
   python3 -I tools/ledger.py board <board id> --dry-run
   ```
   - "Providers not in registry/providers.json": add the spelling to its key's list under `providers` there (a new provider gets a new short key), then dry-run again.
   - "could not be placed": a series name, a missing subtitle or no provider is never resolved by guessing (CLAUDE.md "Never guess a match": blocked with the candidates until Roei names one). Ask, one AskUserQuestion per four names: Leave it for Roei (Recommended) / up to three of the candidates the join printed (more through Other). Only Roei's own answer settles it; write it into the entry (`"is": "<game id>"` or `"new": true`) and quote it, with the day, in the record. Left for Roei: take the entry out of `games`, name it with its candidates in `about` and in the record, and join again once he answers.
   - A name new to the ledger that is itself a series (Koala's "Voltage Blitz": `records/2026-11-27-miro-board-games.md`, "Voltage Blitz: which game") is joined as `"new": true`, then `python3 -I tools/ledger.py block <game id> --reason "<the series and its candidates; waits for Roei>"`.
   - Then the real join, which writes the ledger:
     ```bash
     python3 -I tools/ledger.py board <board id>
     ```

5. **Build, publish, keep.** Follow `.claude/skills/update-summary/SKILL.md` steps 4 to 6: build, tests, owner check, republish at the one summary address, the secrets grep, then commit and push the record, `boards/<id>/`, `registry/` and `site/` on the working branch.

6. **Report** in the chat: how many games the board names, which were new to the ledger, which are analysed already (their report links), which wait as picks and where in the queue, which are blocked or left for Roei and why; that nothing was written to Miro. Ask: Done (Recommended) / Analyse the next game now (read `.claude/skills/analyze-next-game/SKILL.md` and follow it; the queue's order holds, leaders before picks, unless Roei's recorded word changes it) / Change something.

Never: write to Miro or any company service, guess which game a name means, carry a board's market note as a report figure, write `registry/games.json` or `site/` by hand, or share the board's games or the summary outside the studio.
