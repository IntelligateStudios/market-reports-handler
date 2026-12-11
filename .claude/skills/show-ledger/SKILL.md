---
name: show-ledger
description: Show where the market reports handler stands, read-only, typed as /show-ledger - the ledger's counts, the queue, running and blocked games, one game's entry (ranks as stated, art status, report), what is behind, and the next command to type.
argument-hint: '[game id | title words | provider key | running | blocked | queue]'
disable-model-invocation: true
---

# Show the ledger (/show-ledger)

For Roei and the analysts (Roei, 10 Dec 2026: simple day-to-day tasks "as / commands in his session"). The answer to "where does a game's analysis stand?" from `.claude/skills/handle-market-report/SKILL.md` and `CLAUDE.md` "Start here", steps 2 to 5. It reads `registry/games.json` through `tools/ledger.py` and the files beside it; it writes nothing, commits nothing and starts nothing. README's "Where things stand" is a dated snapshot; `ledger.py status` is always the current word.

Arguments: `$ARGUMENTS`
- a game id (`pragmatic-gates-of-olympus`) or words of a title (`quick hit`): steps 1 and 4;
- a provider key (`lnw`, `gamesglobal`, `playson`; the keys are `registry/providers.json`'s): that provider's games (step 1), then step 4;
- `running` or `blocked`: step 2, then 4; `queue`: step 0's queue, then 4;
- nothing: steps 0, 3 and 4.
No question is asked before the answer: everything here can be looked up. The one question is step 4's.

Run from the repository's root. Find Games-AI-art once (it holds the runs):
```bash
ART=$(for p in ../Games-AI-art /home/user/*/Games-AI-art; do git -C "$p" remote get-url origin 2>/dev/null | grep -q IntelligateStudios/Games-AI-art && { echo "$p"; break; }; done)
echo "Games-AI-art: ${ART:-absent}"
```
Absent: say what it would have told (saved runs, open pull requests) and go on with the ledger alone.

0. **Overview.**
   ```bash
   python3 -I tools/ledger.py status | tail -1
   python3 -I tools/ledger.py queue | head -30
   python3 -I tools/ledger.py status | grep -E "art: (running|blocked)"
   ```
   Show the counts as the ledger prints them; the queue's first ten with position, status and the report or board behind it (leaders by best position, then board and list picks at 99); each `running` game with its `started`; the blocked games grouped by reason (step 2). The leaders' order is the handler's rule (README "The leaders rule"); call it that.

1. **One game.** Find it by id, name or alias (`ledger.py status` prints ids only); a provider key lists that provider's games by their `providerKey` (the second line; an id does not always start with the key: `unknown-lucky-penny-2` is 3 Oaks Gaming's):
   ```bash
   python3 -I -c "import json,sys; w=sys.argv[1].lower(); [print(g['id'], '|', g['name'], '|', g['provider'], '|', g['analysis']['art']['status']) for g in json.load(open('registry/games.json'))['games'] if w in ' '.join([g['id'], g['name']] + g.get('aliases', [])).lower()]" "<words>"
   python3 -I -c "import json,sys; [print(g['id'], '|', g['name'], '|', g['analysis']['art']['status']) for g in json.load(open('registry/games.json'))['games'] if g.get('providerKey') == sys.argv[1]]" "<provider key>"
   ```
   When several fit, ask which (up to four as options, the exact title first "(Recommended)"). Print its entry:
   ```bash
   python3 -I -c "import json,sys; print(json.dumps([g for g in json.load(open('registry/games.json'))['games'] if g['id'] == sys.argv[1]], ensure_ascii=False, indent=1))" "<game id>"
   ```
   Say, from the entry and nothing else:
   - name, provider, aliases, type; sources (its `status` line);
   - every report appearance: report, list, rank, value and page, "as stated";
   - every pick: board or list, row, the board's market note (the board's words, not a report's figure);
   - art status: `complete` with the run, the report link, Drive and Miro when present, and the art direction from `analyses/<game id>/art/digest.json`; `running` with `started`, its run (or none) and what Games-AI-art holds for it (step 2's first point); `blocked` with the reason verbatim; `none` with its queue position;
   - the demo link (it never holds a session key) or "to find".
   Show one of its small screens (`analyses/<game id>/art/*.webp`, Read it) when it is analysed.

2. **Running and blocked.**
   - A `running` game with no analyst alive is a stopped run (CLAUDE.md, Start here 4). Look for what it saved: the ledger's `run` when it names one; otherwise the provider's runs and records, searched for the title, because a run's slug is the analyst's and not always the ledger id's (`kendoo-4-gold-cards` ran as `2026-11-27-2126-kendoo-4-gold-carts`, `unknown-lucky-penny-2` as `2026-11-28-2047-3oaks-lucky-penny-2`):
     ```bash
     ls -d "$ART"/runs/*-<provider key>-* "$ART"/records/*-<provider key>-*.md 2>/dev/null
     grep -ril --exclude-dir=raw --include='*.md' --include=run.json "<title words>" "$ART"/runs "$ART"/records
     ```
     Say what is there or that nothing is.
   - Blocked games, by provider, each with the first sentence of its reason; then group them in words (demo servers refusing the United States, demos only behind an account, no public demo of the exact game):
     ```bash
     python3 -I -c "import json; [print(g['provider'], '|', g['id'], '|', g['analysis']['art'].get('reason', '').split('. ')[0]) for g in sorted(json.load(open('registry/games.json'))['games'], key=lambda g: (g['provider'] or '', g['id'])) if g['analysis']['art']['status'] == 'blocked']"
     ```

3. **Is anything behind?** Read only:
   - the summary: `site/site.json` `built` against `registry/games.json` `updated`;
   - the written documents: the number of games each says it rests on (first lines of `documents/art-report.md`, `next-steps.md`, `background-recommendations.md`) against the ledger's complete count;
   - `git status --short` here and in `$ART`, and commits not pushed, in each:
     ```bash
     git rev-parse --abbrev-ref @{u} >/dev/null 2>&1 && git log --oneline @{u}.. || echo "no upstream: this branch is not pushed"
     ```
   - open pull requests of Games-AI-art: `gh api "repos/IntelligateStudios/Games-AI-art/pulls?state=open" --jq '.[] | "\(.number) \(.head.ref) \(.title)"'` (or the session's GitHub tools), read only.

4. **Next command**, printed with its arguments and not started (a command loads in a session opened in this repository):
   - a stopped run: `/finish-stopped-run <game id>`;
   - leaders or picks not started: `/analyze-next-game`;
   - the summary behind: `/update-summary`; the documents resting on fewer games: `/update-summary documents`;
   - a new report PDF: `/add-market-report <file.pdf>`; a Miro board or a list of games: `/add-reference-board <link>`.
   Then ask: Done (Recommended) / Another game (its name through Other) / More detail on one part.

Never: write the ledger or run any `ledger.py` command but `status` and `queue`; run `tools/build_site.py` (it builds on any call); open a run's `raw/` (it holds session keys in places); or send a report link outside the studio.
