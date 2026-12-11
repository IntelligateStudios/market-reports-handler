# Day-to-day commands for the handler, 10 Dec 2026

## What was asked

Roei, 10 Dec 2026, in a Claude Code chat, for every repository the studio's people work in (not Intelligate HQ or ai-secrets):

> Then for each repo, create all the relevant skills that would ease employees work and simplicity by giving him simple day to day tasks as / commands in his session. That applies for all repos facing except hq and secrets (which are more for our ai infra and management). Eg art repos would have /generate-character etc, where if called directly will prompt the user with relevant questions and allow iterative development. [...] and so on.

## What was made

Six commands in `.claude/skills/`, each a typed front door to the procedure that already exists (`.claude/skills/handle-market-report/SKILL.md` and its `analyst-brief.md`, the tools, Games-AI-art's `extract-game-art`). Called bare, a command asks only the decisions (at most four questions a round, the recommended option first) and looks the rest up in the ledger; its arguments skip the questions they answer. After each pass it shows what changed and asks again until the person says done.

| Command | For | What it follows |
| --- | --- | --- |
| `/add-market-report [report.pdf]` | Roei, analysts | `handle-market-report` steps 0 to 4 and 6: take the PDF once, read its lists as printed, `ledger.py unify`, summary |
| `/add-reference-board [Miro link or list file]` | Roei, analysts | "A Miro board of games" and README's Boards: type the games, `ledger.py board`, summary |
| `/show-ledger [game, provider, running, blocked or queue]` | anyone | `CLAUDE.md` "Start here" 2 to 5, read only: counts, queue, one game's entry, what is behind, the next command |
| `/analyze-next-game [game id]` | Roei, analysts | `handle-market-report` step 5, "Analyst prompts", "After a restart", "Merging": one analyst, its hand-back checked, `close_game.sh` |
| `/finish-stopped-run [game id]` | Roei, analysts | "Finishing a stopped run": what the run saved, kept safe, only the remaining steps |
| `/update-summary [build, pages or documents]` | Roei, analysts | `handle-market-report` steps 6 and 7: `build_site.py`, the document tools, the three written documents, the one summary address |

`CLAUDE.md` names the commands in "Start here" and lists `.claude/skills/` in "Where things are", whose `tools/` row also gains `excel_list_colour_parts.py` and `excel_list_games.py` (both existed and were not listed); README has a "Commands" section.

Their frontmatter carries `argument-hint` and `disable-model-invocation: true`, fields new in this repository: they load only when typed, so a plain request ("continue the market reports work") still runs `handle-market-report` as before. A command that needs another's work reads that command's `SKILL.md` by path.

## Decided without asking

- **The procedure stays where it is.** No step of `handle-market-report` or `analyst-brief.md` is copied into a command; each command names the step it follows. The project's rules hold unchanged: one analyst at a time, a game analysed once, never guess a match, only `ledger.py` writes the ledger and only `build_site.py` writes `site/`, merge without asking for this project's own work only.
- **A name that fits several games is not offered with a recommendation.** Everywhere else a command marks its recommended answer; at a match question it marks none (`/add-market-report`) or recommends leaving it for Roei (`/add-reference-board`), because a recommended candidate would be a guess.
- **The summary is republished only by its owner.** `/update-summary` checks that the session's account owns https://claude.ai/artifact/LmgXcz5py18WGQnzQZipts before republishing, and otherwise stops and says Roei republishes from the pushed branch. Never a second address.
- **No cost figure.** No record gives an analyst run's length or usage, so `/analyze-next-game` and `/finish-stopped-run` say it is long and draws on the session's usage allowance, and wait for a go, without a number.
- **Playson is not named as refusing the United States.** README's "Where things stand" of 29 Nov says so, but Playson's six games were analysed later (`records/2026-11-30-playson-complete-and-backgrounds.md`); the commands read each provider's block reasons from the ledger instead.
- **Board games are looked up by their picks.** A board's `board.json` names games as the board writes them; `/add-reference-board` finds them in the ledger through each game's `picks`, which name the board.

## How it was checked

- Every `SKILL.md` frontmatter parses as YAML; each description is one line under 300 characters; every argument hint is in square brackets.
- Every path, tool, subcommand and flag the commands cite was found: `ledger.py` (`status`, `queue`, `unify --dry-run`, `board --dry-run`, `start`, `block`, `set`, `complete`), `ingest.py --slug --date`, `close_game.sh` with `COMMIT_TRAILER` and `GAMES_AI_ART`, `background_thumbs.py --only`, `selected_backgrounds.py`, `excel_list_colour_parts.py`, `excel_list_games.py`, and in Games-AI-art `tools/brief.py`, `tools/extract.py` and `extract-game-art`'s `providers.md`.
- The read-only commands they print were run here: the sha256 lookup finds the November edition's `report.json`; the board lookup lists the 13 games of `boards/2026-11-27-miro-reference-games`, all complete; the title search finds `lnw-quick-hit-link-888` from "quick hit"; the blocked listing; the summary's build time against the ledger's.
- Each command has one eval case that writes nothing (`--plan`; `/show-ledger` only reads) (`evals/<case>/case.yaml`, `prompt.md`, `graders/`) in ai-games' layout, tagged `market-reports`. Their expectations rest on the ledger of 10 Dec 2026: `lnw-quick-hit-link-888` running since 2026-11-29T17:42:41Z with no run and nothing saved in Games-AI-art; 167 games, 42 complete, 21 blocked; the next not started `inspired-halloween-golden-winner-grand-chance` (position 15); the summary built 2026-12-02T18:43:46Z after the ledger's last update (2026-12-01T14:07:09Z); the written documents resting on sixteen games. When the ledger moves, their graders move with it.
- `python3 -I -m unittest discover tests` passes. Nothing was built, published, started or committed.
- Review of 11 Dec 2026: the search for a stopped run's saved work (`/show-ledger` step 2, `/finish-stopped-run` step 1) looked only for `runs/*-<game id>` and `records/*-<game id>.md`, but 7 of the 42 complete games ran under another slug (the ledger's `run` against its id: `kendoo-4-gold-cards` as `2026-11-27-2126-kendoo-4-gold-carts`, `unknown-lucky-penny-2` as `2026-11-28-2047-3oaks-lucky-penny-2`), so saved work could be missed and the run started again. Both now take the ledger's `run`, else list the provider's runs and records and search them for the title. `/show-ledger` lists a provider's games by `providerKey` (an id need not start with it), and `/analyze-next-game` names the analyst's record as SKILL.md's "Analyst prompts" does (`<YYYY-MM-DD>-<provider key>-<slug>.md`). Games-AI-art's open pull requests are listed with `gh api "repos/IntelligateStudios/Games-AI-art/pulls?state=open"`: `gh pr list` uses GraphQL, which this cloud session refused (HTTP 403), and the REST call answered. The evals' expectations hold unchanged: Games-AI-art has no run or record of Quick Hit Link 888 under any slug.

## Still open (for Roei)

- **Quick Hit Link 888** is marked `running` since 29 Nov with no run and nothing saved in Games-AI-art. `/finish-stopped-run lnw-quick-hit-link-888` proposes analysing it from the start; it waits for your go.
- **The summary's owner.** This session's account could read the summary but not list it as its own, so a republish from it would stop at the owner check. Republish from your account, or say which account should own it.
- **`tools/build_site.py` builds on any call**, `--help` included (it has no options). Should it get an argument parser, so a look never rewrites `site/`?
- **The branch.** `CLAUDE.md` names `claude/market-research-slot-games-yh6cnm`; these commands were written on `claude/inspiring-newton-4nsrzp`. The commands ask before a first commit on any other branch.
- **The Miro connector** was not in this session, so `/add-reference-board`'s read of a board was not tried; without it the command asks for the games as text or a screenshot.
