---
name: handle-market-report
description: Take a market report PDF (top slot games, by any publisher) through the whole handler — read which slot games it ranks, join them to the studio's one ledger of games, fix the report's 20 leading slot games, run the Games AI art analysis on each leader not analysed yet (once per game, ever), update the one-file summary report after each, and when all are done write the full art report of the leading games and the recommendation for Intelligate's next steps in art. Use when Roei attaches or names a market report PDF, asks to continue the market reports work, or asks where a leading game's analysis stands.
---

# Handle a market report

Read `CLAUDE.md` and `README.md` first. Every step leaves its state in the repository, so a later call continues where this one stops.

0. **See where things stand.** `python3 -I tools/ledger.py status` and `python3 -I tools/ledger.py queue`. An earlier call may have left leaders waiting or a run marked `running`: those are finished first (step 5), before a new report's.

1. **Record first.** `records/<YYYY-MM-DD>-<report slug>.md`: what was asked in Roei's words, the file's name, and later what you decided, how it was checked and what stays open.

2. **Take the PDF.** `python3 -I tools/ingest.py <file.pdf> --slug "<publisher period>"`. It says so when the same file was taken before; then go to step 5 with that report's leaders.

3. **Read the rankings** and write `reports/<id>/rankings.json` (schema in `README.md`).
   - Read every page's text; open the page picture (`pages/NNN.png`) wherever a ranking is a chart or a table the text scrambles. `tables/NNN.json` helps with real tables.
   - One entry in `lists` per ranked list the report prints, with its own title, metric, market and page. Keep the report's order and its words; `value` is the figure as printed, or null.
   - Give `type` on an entry that is not a slot (`crash`, `live`, `instant`, `table`): it is recorded and never a leader.
   - A list that ranks something else (providers, operators) is left out and named in `notes`.
   - Never fill a rank the report does not give. A list without ranks has `"rank": null` entries and earns no points.
   - `weight` stays 1 unless the report itself says one list matters more; write the reason in the record.

4. **Unify.** `python3 -I tools/ledger.py unify <id> --dry-run`, then without it.
   - A name it cannot place stops the run. Decide each from the report and the provider's catalogue: `"is": "<game id>"` for the same game under another spelling, `"new": true` for a different game (a sequel, a version, a clone by another provider).
   - A provider it does not know: add the spelling to `registry/providers.json` and run again.
   - Build and publish the summary (step 6) now, so Roei sees the leaders and what is waiting.

5. **Analyse each waiting leader, best position first** (`ledger.py queue`).
   - **One analyst per game**, as a background sub-agent given `analyst-brief.md` (beside this file) and the game's ledger id, title, provider, provider key and Roei's request. One at a time (Roei, 27 Nov 2026: "Reduce to 1 at the time."; several at once ran the usage allowance out again and again); start the next as each ends. `ledger.py start <game id>` as you launch one.
   - The analyst finds the demo (slotslaunch.com's Free Play opens the provider's own free-play client; `tools/find_demo.js "<page>"` prints its address), runs the `extract-game-art` skill of `../Games-AI-art` with the `generic` reader's extra steps, and publishes the art report as its own private artifact. It touches only its run folder and its record, and never the ledger or git: analysts run side by side, so the caller does both.
   - When an analyst ends with `STATUS: complete`: add what it learnt about the provider to Games-AI-art's `.claude/skills/extract-game-art/providers.md` (its SUGGESTIONS), `git add .claude` there, then run
     `COMMIT_TRAILER="<the session's attribution lines>" tools/close_game.sh <game id> <run id> <report address> <public game page> "<Title (Provider)>"`.
     It greps the run for session keys, adds the README row, commits and pushes Games-AI-art, sets the demo and completes the game in the ledger, builds the summary and runs the tests. Then commit and push here, republish the summary, and merge (below). A title or provider the analyst corrected goes in with `ledger.py set <id> name=… provider=…` and `alias+=<the old spelling>`.
   - With `STATUS: blocked`: `ledger.py block <game id> --reason "<its REASON, with the sources>"`, commit its record in Games-AI-art, rebuild and republish the summary. A block that needs Roei's choice (several candidate games) is asked in the chat.
   - Drive and Miro for each run are part of `extract-game-art` (Roei, 25 Nov 2026) but are not made by analysts; do them afterwards for the batch, or say they are still owed.
   - `ledger.py complete <game id> --run ../Games-AI-art/runs/<run id> --report <its artifact address> [--drive …] [--miro …] [--commit <sha>]`. It keeps the run's digest in `analyses/<game id>/art/`.
   - A game that cannot be analysed: `ledger.py block <game id> --reason "<what was tried and what failed>"`, and go on. Never fake an analysis and never mark one complete without a published report.
   - After each game: step 6. The summary table changes game by game.

6. **Build, publish, keep.** `python3 -I tools/build_site.py`, look at `site/index.html` once after a change to the builder, then publish it with the Artifact tool at the address in `README.md` (`url` set, so the link stays). Commit and push both repositories.

7. **When the queue is empty** (every leader complete or blocked), write the documents from the digests in `analyses/` and the full reports:
   - `documents/art-report.md`: the art of the leading games read across them: what they share, where they split, by art component (backgrounds, reel board, symbols, characters, logo, celebrations, effects, interface, typography), with the games named for every statement. The builder puts the measured comparison under it by itself, so do not retype the figures.
   - `documents/next-steps.md`: what Intelligate should do next in art. Each recommendation names the games it rests on, what to do, and how to tell it worked. Mark inference as inference; say what the set of games cannot show (blocked games, providers missing).
   - `documents/background-recommendations.md` with `background-data.json` (Roei, 27 Nov 2026: "Game background, slot background, amount of elements of the background, contrast, saturation", ranked by theo where a report gives it; `records/2026-11-27-background-recommendations.md` says how it was measured; the scripts that built it are in `work-scripts/backgrounds/`).
   - With a later report or more analysed games, all three are revised, not started again: say at the top which reports and how many games they rest on.
   Then step 6 once more.

8. **Report to Roei** in the chat: the summary's link, the report's leaders, which were new and which were known, each new art report's link, what is blocked and why, and the two documents' main points.

## A Miro board of games

When Roei names a Miro board of reference games instead of (or beside) a PDF: read it with the Miro connector (read-only; nothing is written to Miro), type its games into `boards/<date>-<slug>/board.json` as the README's Boards part says, record the request first, and join with `ledger.py board <id>`. The board's games are picks: analysed once like leaders, after them in the queue. A market on the board is the board's note. Every game's source shows in `ledger.py status` and the summary.

## Merging

After each analysed game is closed, open a pull request of the working branch in Games-AI-art and merge it without asking (Roei, 27 Nov 2026; the rule and its limits are in `CLAUDE.md`). Check the Games-AI-art repository for a pull request template first; say in the description which runs are finished and which ride along in progress.

## Finishing a stopped run

A game marked `running` whose analyst is gone (a usage limit, a restart) has its work saved in `../Games-AI-art/runs/<run id>/` and its record. Never start it again: give a new analyst (one at a time) the run folder, the record, a finished sibling run of the same provider to compare with, and these instructions: find how far it got; do only the remaining steps of the `extract-game-art` checklist (every unit read from its sheet, screens, package and report rebuilt from the current files, every quoted hex among the measured palettes, shares rounded as the measured table rounds them, the report looked at 1280 and 390 wide); check `Artifact` `list` for a report already published and republish to that address; finish the record. Then close it as in step 5. Before handing a stopped run over, a secrets grep and a commit of its saved state on the working branch keep it safe if the container ends.

## After a restart

A restart can land between any two steps. Before redoing anything, look:
- the ledger (`status`): is the game already `complete`?
- `git log -1` and `git status` in both repositories, and `git ls-remote origin <branch>`: was the close commit made and pushed?
- the open pull requests of Games-AI-art: was one opened and not merged? A pull request call that reported no result may still have run.
- the summary's published version against `site/index.html`: republishing the same file is harmless.
Then carry on from the first step not done.

## Analyst prompts

Every analyst gets a background `Agent` with a prompt that names: the game (title, provider, ledger id), why it is here (report leader or board pick, and any name decision with Roei's words), the files to read in order (`analyst-brief.md`, Games-AI-art `CLAUDE.md`, `SKILL.md`, the provider's section of `providers.md`), the sibling runs of the same provider to reuse (their `prep/` scripts), the record path `../Games-AI-art/records/<YYYY-MM-DD>-<provider key>-<slug>.md`, a scratch folder of its own, and the hard rules (secrets grep, public pages only, no git, no ledger, no Drive or Miro, publish once and republish with `url`, stop every browser and play script, hand back in the brief's format). For a provider no run has met, it also asks what a `providers.md` section should say. When the session's default model has reached its usage limit, set the `Agent` model to another one; the run's files carry everything over.
