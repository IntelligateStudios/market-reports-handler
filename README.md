# Market reports handler

A market report PDF in; out, the studio's one ledger of leading slot games, an art analysis of every leader (run once per game, ever), and one summary report that holds it all.

Roei asked for it on 25 Nov 2026 (`records/2026-11-25-origin.md`). It is called again and again, each time with another report, so every step keeps its state here.

**The summary report:** https://claude.ai/artifact/LmgXcz5py18WGQnzQZipts (private; one HTML file with every page inside, built into `site/index.html`).

## What happens to a report

1. **Taken.** `tools/ingest.py` copies the PDF in with each page's text, picture and tables. The same file is never taken twice.
2. **Read.** Its ranked lists are written, as printed, to `reports/<id>/rankings.json`.
3. **Unified.** `tools/ledger.py unify` matches every ranked name to `registry/games.json`, adds the new games, and fixes the report's 20 leading slot games.
4. **Analysed.** Each leader with no art analysis gets a run of Games AI art (`IntelligateStudios/Games-AI-art`, skill `extract-game-art`). `ledger.py complete` records where it is and keeps its digest in `analyses/`.
5. **Summarised.** `tools/build_site.py` rebuilds the summary after each game; it is republished at the address above.
6. **Concluded.** When every leader is analysed or blocked: `documents/art-report.md` (the art of the leading games) and `documents/next-steps.md` (Intelligate's next steps in art).

The skill `.claude/skills/handle-market-report/SKILL.md` is the procedure. `documents/method.md` says the same for a reader of the summary, and is its Method page.

## Commands

Six typed commands for the day-to-day work (Roei, 10 Dec 2026; `records/2026-12-10-day-to-day-commands.md`), in `.claude/skills/`. Called bare, each asks only the decisions and looks the rest up in the ledger; its arguments skip the questions they answer; after each pass it shows what changed and asks again. Each follows the procedure above by step; none replaces it.

| Command | What it does |
| --- | --- |
| `/show-ledger [game id, title words, provider key, running, blocked or queue]` | Where things stand, read only: the counts, the queue, one game's entry, what is behind, and the next command to type. |
| `/add-market-report [report.pdf]` | Takes a report in once, reads its lists as printed, joins them to the ledger and fixes its 20 leaders (steps 0 to 4 and 6). |
| `/add-reference-board [Miro link or list file]` | Types a board's games into `boards/`, read only from Miro, and joins them as picks (see Boards). |
| `/analyze-next-game [game id]` | The next leader or pick not analysed: one analyst, its hand-back checked, the game closed (step 5). |
| `/finish-stopped-run [game id]` | A game marked `running` whose analyst is gone: what it saved, then only the remaining steps. |
| `/update-summary [build, pages or documents]` | Rebuilds the summary, the tool-built pages or the written documents, and republishes the one address (steps 6 and 7). |

`--plan` on any of them says what it would do and writes nothing.

## What is where

| Path | What it is |
| --- | --- |
| `registry/games.json` | The ledger: one entry per game. Its names and spellings, provider, type, demo link, every report and list that ranks it, what the studio already had on it, and its art analysis (`none`, `running`, `complete` with the run, the published report, Drive and Miro, or `blocked` with the reason). Written only by `ledger.py`. |
| `registry/providers.json` | Each provider's key and the ways reports write its name. |
| `reports/<YYYY-MM-DD>-<slug>/` | One report: `source.pdf`, `pages/NNN.txt` and `.png`, `tables/`, `report.json` (header and, once unified, its leaders), `rankings.json` (its lists as printed), `unify.json` (what each name was taken as). |
| `analyses/<game id>/art/` | The digest of a finished art run: `digest.json` (counts, measured palette and tone, the art direction as read, takeaways), `Art-report.md` (the full report as text) and up to four small game screens. The run itself, with all its art, stays in Games-AI-art. |
| `documents/` | `method.md`, `art-report.md`, `next-steps.md`, `background-recommendations.md` with `background-data.json`. |
| `boards/<YYYY-MM-DD>-<slug>/board.json` | A Miro board's games, typed in (see Boards). |
| `work-scripts/` | Earlier sessions' and analysts' scratch scripts, kept for reference (its README). |
| `site/index.html` | The summary report, generated. Pages: Summary, Reports (one per report), Games (one per game), Art of the leaders, Next steps in art, Backgrounds, Selected backgrounds, Method. |
| `records/` | Dated records: what was asked, what was decided, how it was checked. |
| `tools/`, `tests/` | The tools below and their tests. |

A game's id is `<provider key>-<name>`, for example `pragmatic-gates-of-olympus`: the same as its art run's folder in Games-AI-art without the date.

## Tools

Python 3 with pdfplumber and Pillow; `pdftotext` and `pdftoppm` (poppler) when present. Run them with `python3 -I` from the repository's root.

| Command | What it does |
| --- | --- |
| `tools/ingest.py <file.pdf> [--slug …] [--date …]` | Takes a PDF into `reports/`. |
| `tools/ledger.py status` | The whole ledger in one table. |
| `tools/ledger.py unify <report id> [--dry-run] [--top 20]` | Joins the report's games to the ledger and fixes its leaders. Stops, writing nothing, on a name that could be two games. |
| `tools/ledger.py queue [--json]` | Leaders of any report still without a complete art analysis, best first. |
| `tools/ledger.py set <game id> demo=<link> …` | Sets a game's demo link, name, provider, type, family or notes; `alias+=<spelling>` adds a spelling. A link with a session key is refused. |
| `tools/ledger.py start <game id>` | An art run has begun. A complete game is refused: a game is analysed once. |
| `tools/ledger.py complete <game id> --run <run folder> --report <artifact address> [--drive …] [--miro …] [--commit …]` | The run is finished and published; keeps its digest here. |
| `tools/ledger.py block <game id> --reason "…"` | The game cannot be analysed, and why. |
| `tools/ledger.py board <board id> [--dry-run]` | Joins a Miro board's games (`boards/<id>/board.json`) to the ledger as picks. |
| `tools/close_game.sh <game id> <run id> <report address> <public game page> "<Title (Provider)>"` | Closes an analysed game: secrets grep, Games-AI-art README row, commit and push there, ledger `set demo` and `complete`, summary build, tests. `COMMIT_TRAILER` adds attribution lines. |
| `tools/background_thumbs.py [--art ../Games-AI-art]` | Small pictures of each game's background and reel background (the art file, or a cut from the screen) into `documents/backgrounds/`, for the Backgrounds table. |
| `tools/selected_backgrounds.py [--slotcatalog-html <saved page>]` | The Selected backgrounds page (`documents/selected-backgrounds.md`) from `documents/selected-backgrounds.json`: each selected game's screens and background pictures, and its SlotCatalog screenshot. |
| `tools/keep_work_scripts.py <scratch folder>` | Copies a session's scratch scripts into `work-scripts/` (new or changed only); stops on a session-key value. Run it before a session ends. |
| `node tools/find_demo.js "<slotslaunch page>" [ms] [screenshot]` | Presses Free Play on a Slotslaunch page and prints the frames: the provider's frame is the demo link. |
| `tools/ledger.py seed` | Takes in what the sibling repositories hold (run once, on 25 Nov 2026; safe to run again). |
| `tools/build_site.py` | Writes `site/index.html` from all of the above. |
| `python3 -I -m unittest discover tests` | The tests. |

## `rankings.json`

```jsonc
{
  "title": "Top Performing Online Slots, Q3 2026",   // as on the cover
  "publisher": "…",
  "period": "Jul–Sep 2026",                           // what the rankings cover
  "published": "2026-10",
  "markets": ["US iGaming"],
  "notes": "What was left out and why (a provider ranking on page 9, …).",
  "lists": [
    {
      "id": "us-ggr",                                 // short, unique in the report
      "title": "Top 25 games by GGR, US",             // the list's own heading
      "metric": "Share of GGR",
      "market": "US",
      "page": 4,
      "weight": 1,                                    // leave out unless the record says why not
      "entries": [
        { "rank": 1, "game": "Cash Eruption", "provider": "IGT", "value": "1.9%" },
        { "rank": 2, "game": "Aviator", "provider": "Spribe", "type": "crash" },
        { "rank": 3, "game": "Gates of Olympus 1000", "provider": "Pragmatic Play", "new": true },
        { "rank": 4, "game": "Huff N More Puff", "provider": "L&W", "is": "lnw-huff-n-more-puff" }
      ]
    }
  ]
}
```

`rank` and `value` are as the report prints them (`null` when it gives none). `type` marks a game that is not a slot. `is` and `new` answer a name `unify` could not place.

## The leaders rule

Only slot games. A game earns `weight × (21 − rank)` points in each list that ranks it 1 to 20, and the 20 highest totals are the report's leaders (ties: the better best rank, then the name). With one list this is its first 20. The rule is the handler's way to join a report's lists; it is said to be so wherever the order is shown, and each report's lists are shown unchanged beside it.

## Boards

A Miro board on which the studio collects reference games is a second kind of input beside a report. Its games are typed into `boards/<YYYY-MM-DD>-<slug>/board.json` (`id`, `title`, `url`, `read`, `about`, and `games`: each with `game`, `provider`, and where the board gives them `market`, `note`, `link`; `"is": "<game id>"` or `"new": true` answers a name the ledger asks about) and joined with `python3 -I tools/ledger.py board <board id>`. A board's games are picks: they are analysed once like leaders, and wait in the queue after them (position 99). A market written on a board is the board's note, not a report's figure.

Every game has a **source**, shown by `ledger.py status` and in the summary's tables: Market report, Miro board, Intelligate HQ, Web research, Games AI art, as many as apply (`sources_of` in `tools/ledger.py`).

## Where things stand

29 Nov 2026 (`ledger.py status` is always the current word; `/show-ledger` reads it):

- **Inputs handled:** five reports (Eilers-Fantini, U.S. Online Game Performance, July to November 2026 editions) and one Miro board of reference games (`boards/2026-11-27-miro-reference-games`). The ledger holds 159 games.
- **33 games have a complete art analysis**, each with a published art report: Octoplay 11, IGT 6, Light & Wonder 3, Kendoo 3, 3 Oaks Gaming 3, White Hat Studios 2, AGS 2, Inspired, Koala Games and Pragmatic Play 1 each (Pragmatic's came from Intelligate HQ before the handler).
- **27 are blocked**, each with its reason on the ledger: Games Global 10 and Playson 6 (their demo servers refuse the United States), White Hat Studios 5, Aristocrat 3 (demos only behind an account), ReelPlay, Evolution and IGT's Cash Eruption High Stakes (no public demo that opens). A blocked game is taken up again when a link or another machine is available: `ledger.py start <id>`.
- **In progress:** Roei, 29 Nov 2026: "Complete all what you can". One analyst at a time finishes the three stopped runs (Jewel Boom Xxx, Huff N Puff Haunted Mansion, Dancing Drums Tower), then the leaders not started yet, in the order of `records/2026-11-27-miro-board-games.md`.
- **Documents:** `art-report.md` and `next-steps.md` were written from the first 16 games and `background-recommendations.md` from the games analysed on 27 Nov; all three are rewritten over every analysed game once the queue is done.

## What is in git and what is not

Everything that carries the work is committed: the ledger, the reports with their rankings, the boards, the digests, the documents, the summary page, the records, the tools and `work-scripts/` here; and in Games-AI-art every run's pictures, skeletons, fonts, sheets, screens, readings and published report page (images and clips through Git LFS). Left out on purpose: each run's `raw/` (what the game's server sent, about 1.3 GB over all runs, with session keys in places) and the pictures the tools redraw (`components/`, `assembled/`, motion strips). The Spine 4.x drawings are redrawn by the runs' `prep/skel.js`, which needs the public `@esotericsoftware/spine-webgl` runtime of the run's version.
