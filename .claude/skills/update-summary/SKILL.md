---
name: update-summary
description: Bring the one summary report up to date, typed as /update-summary - rebuild site/index.html with build_site.py, refresh the tool-built pages or revise the three written documents, test, and republish the same private address after an owner check.
argument-hint: '[build | pages | documents] [--plan]'
disable-model-invocation: true
---

# Update the summary report (/update-summary)

For Roei and the analysts (Roei, 10 Dec 2026: simple day-to-day tasks "as / commands in his session"). A front door to `.claude/skills/handle-market-report/SKILL.md` steps 6 and 7. The summary is one HTML file, `site/index.html`, written only by `tools/build_site.py` and published at the one address on README.md's "The summary report" line. Read `CLAUDE.md` and `README.md` first; run everything from the repository's root with `python3 -I`.

Arguments: `$ARGUMENTS`
- `build`: rebuild, test, republish;
- `pages`: also run the tools that write the document pages whose inputs changed (step 2);
- `documents`: also revise `documents/art-report.md`, `documents/next-steps.md` and `documents/background-recommendations.md` over every analysed game (step 3);
- `--plan`: step 0's comparison and the plan; nothing built, written, committed or published, and no question asked.
`build`, `pages` or `documents` answers "What to update".

**Called bare.** Step 0 first, then one AskUserQuestion: What to update, with the option step 0 points to first and marked "(Recommended)": Rebuild and republish (when only the ledger moved) / Also revise the written documents (when they rest on fewer games than the ledger has complete) / Also the tool-built pages / Plan only.

0. **See what is behind.** Read only. `tools/build_site.py` has no options: it builds on any call, `--help` included, so never run it to look.
   ```bash
   python3 -I -c "import json; print('summary built ', json.load(open('site/site.json'))['built']); print('ledger updated', json.load(open('registry/games.json'))['updated'])"
   python3 -I tools/ledger.py status | tail -1
   ls analyses | wc -l
   head -5 documents/art-report.md documents/next-steps.md documents/background-recommendations.md | cut -c1-300
   git status --short
   ```
   - The ledger updated after the summary was built, or `analyses/` or `documents/` changed since: a rebuild is due.
   - Each written document says near its top which reports and how many games it rests on. Fewer than the ledger's complete count means a revision is due (`documents`).
   - The artifact: `get_artifact` on the README address (its title is "Slot Market Art Ledger"); note its `version` and `read`.
   - With `--plan`: print what is behind, which steps would run and what each writes; stop.

1. **Record first** when the pass revises a document or changes a tool: `records/<YYYY-MM-DD>-<slug>.md` with the request in the person's own words, who and when, and what you decide without asking. A plain rebuild after a closed game needs none: that game's records carry it.

2. **Pages** (`pages`). Each tool's header says what it reads and writes; run only those whose inputs changed, and never edit their output by hand:
   - `python3 -I tools/background_thumbs.py --only <game id>,<game id>` for the Backgrounds pictures. It reads each run's `components/`, which git does not keep: in Games-AI-art, `git lfs pull --include="runs/<run id>/**"` then `python3 -I tools/extract.py runs/<run id>` first. Without `--only` it remakes every game's pictures, and an older run's cannot always be remade.
   - `python3 -I tools/selected_backgrounds.py` for Selected backgrounds (`documents/selected-backgrounds.json`).
   - `python3 -I tools/excel_list_colour_parts.py`, then `python3 -I tools/excel_list_games.py`, for Excel list games (`documents/excel-list-games.json`).
   - **Look.** Read two of the new pictures into the chat.

3. **Documents** (`documents`). SKILL.md step 7, from `analyses/*/art/digest.json`, each game's `Art-report.md` and the published reports:
   - revised, not started again, and the top says which reports and how many games they rest on;
   - every statement names its games; measured, read and "as stated" kept apart; inference marked as inference; no figure invented; what the set cannot show (blocked games, missing providers) said;
   - `art-report.md` does not retype the measured comparison: the builder puts it under the text;
   - the background recommendations are measured as `records/2026-11-27-background-recommendations.md` says, with the scripts in `work-scripts/backgrounds/`.
   - **Look.** Show, per document, the games added and the statements that changed. Ask: Accept (Recommended) / Change something (the note through Other) / Redo / Stop.

4. **Build and test.**
   ```bash
   python3 -I tools/build_site.py
   python3 -I -m unittest discover tests
   ```
   After a change to a tool or a document, look at `site/index.html` once at 1280 and 390 wide (a Playwright screenshot of the local file, Playwright through `NODE_PATH`), and Read both screenshots into the chat. A wrong page is fixed in its tool or its document, never in `site/`.

5. **Republish the one address.** `list_artifacts` with `query` "Slot Market Art Ledger" must show it as `mine`. Otherwise stop: say the summary's owner (Roei) republishes it from the pushed branch, and do not publish anywhere else. Then publish `site/index.html` to that address:
   - with the artifact tools: `list_files` for its served path, then `publish_files` with `slug`, `base_version` (the `version` read in step 0, read again if it moved) and `shared_live` (its `read`);
   - with the `Artifact` tool: `url` set to the README address.
   Never a second address.

6. **Commit and push** on the working branch (the one `CLAUDE.md`'s last line names; this repository has no `main` yet, and the working branch is the record; a session on another branch says so and asks before its first commit): `site/`, `documents/`, the record, and whatever else the calling pass changed (`git status --short`). The tests pass first, and the secrets grep over what is staged prints nothing:
   ```bash
   git diff --cached --name-only -z | xargs -0 -r grep -IlE "(mgckey|token|session|sessionid|IGTGSRID|bp_guid|jwt)=[A-Za-z0-9]"
   ```

7. **Report** in the chat: the link and its new version, what `site/site.json` now counts (pages, reports, games, analysed), what changed, and what is still behind (documents not revised, pictures not remade). Ask: Done (Recommended) / Change something / Redo.

Never: edit `site/` or `registry/games.json` by hand, publish a second summary, republish one this account does not own, or share the summary or a report outside the studio (a market report may be licensed; Roei's approval first).
