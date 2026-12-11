---
name: finish-stopped-run
description: Finish a game whose art run stopped (running, no analyst alive), typed as /finish-stopped-run - what the run saved and how far it got, kept safe, only the remaining steps handed to one analyst, the report republished at its one address.
argument-hint: '[game id] [--plan]'
disable-model-invocation: true
---

# Finish a stopped run (/finish-stopped-run)

For Roei and the analysts (Roei, 10 Dec 2026: simple day-to-day tasks "as / commands in his session"). A front door to `.claude/skills/handle-market-report/SKILL.md` "Finishing a stopped run" and "After a restart". A game marked `running` whose analyst is gone (a usage limit, a restart, an ended container) is finished from what it saved, never started again (CLAUDE.md, Start here 4). Read `CLAUDE.md` and `README.md` first; run everything from the repository's root with `python3 -I`.

Arguments: `$ARGUMENTS`
- the ledger id of the running game (the first argument that is not a flag): skips "Which run"; otherwise chosen in step 0;
- `--plan`: steps 0 to 2 and the plan; nothing committed, launched, written or published, and no question asked.

**Called bare.** Step 0 lists the running games; one AskUserQuestion: Which run: up to four, the oldest `started` "(Recommended)".

0. **Settle the game.** Read only (each Bash call is a new shell: set `ART` again):
   ```bash
   ART=$(for p in ../Games-AI-art /home/user/*/Games-AI-art; do git -C "$p" remote get-url origin 2>/dev/null | grep -q IntelligateStudios/Games-AI-art && { echo "$p"; break; }; done)
   echo "Games-AI-art: ${ART:-absent}"
   python3 -I tools/ledger.py status | grep "art: running"
   ```
   - Games-AI-art absent: ask to attach `IntelligateStudios/Games-AI-art` with push access (`add_repo`) or to clone it beside this one; the saved run lives there. Stop until it is.
   - A game named in the arguments that is not `running`: `complete` has nothing to finish (give its report link); `none` is `/analyze-next-game`; `blocked` shows its reason.
   - Its `started` and `run` from the ledger entry (read as `.claude/skills/show-ledger/SKILL.md` step 1 does).
   - Ask: Is another session analysing <game> now? No, it stopped (Recommended) / Yes: stop here (one analyst at a time). With `--plan`, say this instead of asking.

1. **Find what it saved** (SKILL.md "After a restart"). The run folder is the ledger entry's `run` when it names one; otherwise `<YYYY-MM-DD>-<HHMM>-<provider key>-<slug>` and the record `<YYYY-MM-DD>-<provider key>-<slug>.md`, the slug as the analyst wrote it, which is not always the ledger id's (`kendoo-4-gold-cards` ran as `2026-11-27-2126-kendoo-4-gold-carts`, `unknown-lucky-penny-2` as `2026-11-28-2047-3oaks-lucky-penny-2`). So list the provider's runs and records and search them for the title:
   ```bash
   ls -d "$ART"/runs/*-<provider key>-* "$ART"/records/*-<provider key>-*.md 2>/dev/null
   grep -ril --exclude-dir=raw --include='*.md' --include=run.json "<title words>" "$ART"/runs "$ART"/records
   git -C "$ART" log --all --oneline -- "runs/*-<provider key>-*" "records/*-<provider key>-*" | head -20
   git -C "$ART" status --short -- runs records
   gh api "repos/IntelligateStudios/Games-AI-art/pulls?state=open" --jq '.[] | "\(.number) \(.head.ref) \(.title)"'   # read only; REST, as gh pr list needs GraphQL, which cloud sessions refuse
   ```
   Fetch first (`git -C "$ART" fetch origin`) when the session may, so other branches are seen, and say which branches were searched.
   - **Nothing anywhere** (no folder, no record, no commit on any branch searched): the analyst saved nothing, so there is nothing to finish. Say so, with where you looked; never invent progress. Propose, as "confirm this proposal": analyse it from the start, one analyst, as `.claude/skills/analyze-next-game/SKILL.md` steps 2 to 7 do (`ledger.py start <game id>` again). Nothing saved is lost by that.
   - A record with a report address, or an artifact found by `list_artifacts` (query: the game's title): that is the one report address; the finish republishes there, never to a second one. `list_artifacts` must show it as `mine`; otherwise stop and say its owner republishes it (the analyst cannot).

2. **How far it got.** Pull the pictures first: `git -C "$ART" lfs pull --include="runs/<run id>/**"`, then `head -c 4 <picture> | od -c` shows `211 P N G` for a PNG (`R I F F` for a WebP) and `v e r s` for a pointer still unpulled. Check the run against the steps of `$ART/.claude/skills/extract-game-art/SKILL.md`, file by file, and show it as a table:

   | Step of extract-game-art | Done when the run holds |
   | --- | --- |
   | 1. Run the pipeline | `run.json`, `manifest.json`, `textures/`, `screens/` |
   | 2. Add the game as it looks | `game-screens/index.json` and its screens |
   | 3. Correct the sorting | `classification.json` (only when units were moved: its absence alone does not show the step was skipped); `art.json` and `sheets/` measured again |
   | 4. Read the art | `analysis/<group>.json` for every unit outside `provider-ui`, then `analysis/game.json` |
   | 5. Build and look | `art-package.json`, `Art-report.md`, `report.html`, `report-files.json` |
   | 6. Publish | a report address in the record |

   `python3 -I "$ART/tools/brief.py" "$ART/runs/<run id>"` lists every unit by category, to count what is read against what exists. Show `screens/02-main.png` (Read it) so the person sees the game it captured. With `--plan`: print this table, the sibling run (step 4) and the plan; stop.

3. **Keep it safe.** Before handing it over (SKILL.md "Finishing a stopped run"): the secrets grep, then a commit of its saved state on the working branch in Games-AI-art, pushed:
   ```bash
   grep -rIl -E "mgckey=|token=[A-Za-z0-9]|session=[A-Za-z0-9]|sessionid=[A-Za-z0-9]|IGTGSRID=[A-Za-z0-9]|bp_guid=[A-Za-z0-9]|jwt=" "$ART/runs/<run id>" --exclude-dir=raw   # prints nothing
   ```
   A hit: remove the value from the file first; never commit it.

4. **Hand the rest to one analyst.** The cost: one background analyst for the remaining steps; ask Start (Recommended) / Stop. The sibling to match is the newest finished run of the same provider (`grep -i "(<Provider>)" "$ART/README.md"`). Launch one background `Agent` whose prompt gives the run folder, the record, the sibling run, `.claude/skills/handle-market-report/analyst-brief.md` by its absolute path for its limits and hand-back format, the step 2 table of what is done, the report address if one exists, and the instructions of `.claude/skills/handle-market-report/SKILL.md` "Finishing a stopped run" quoted from that file as they stand (they end with republishing to the existing address and finishing the record). When the model's usage limit is reached, the next analyst runs on another model, continuing the saved run.

5. **Check, close, merge, report.** Exactly as `.claude/skills/analyze-next-game/SKILL.md` steps 4 to 7: the hand-back checked as data, `tools/close_game.sh` (or `ledger.py block` with what was tried), the summary republished at its one address, commits pushed here and in Games-AI-art, the project's own pull request merged after the branch check, two real screens shown. Ask: Next stopped run or the next game (Recommended while one waits) / Stop here; with nothing waiting, Stop here comes first as the recommendation.

Never: start a stopped run again from scratch while its saved work exists; run two analysts at once; publish a second report address for the game; mark it complete without a published report; commit a session key.
