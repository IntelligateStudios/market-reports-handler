# Playson: the six board games closed, and their backgrounds part, 30 Nov 2026

## What was asked

In the Claude session of 30 Nov 2026 (from Games-AI-art):

- "See recent pull requests on games ai art and merged them, update the artifact if needed and publish it"
- "Then update other relevant docs like backgrounds report etc. make sure to add the games to all Relevant places"
- "We have the part of miro board games - it's the playson"
- "Clone the repository IntelligateStudios/market-reports-handler into this session."

## Where things stood

The six Playson games of the Miro board (`boards/2026-11-27-miro-reference-games`: Coin Strike, Coin Strike 2, Coin Strike XXL, King Of The Sky, 4 Pots Riches, Sugar Teddy) were `blocked` here since 27 Nov 2026 (Playson's edge answered 403). On 29 Nov 2026 another session analysed all six in Games-AI-art (record `records/2026-11-29-playson-six-games.md` there; pull request #42, merged), but it had no Artifact tool, so nothing was published and this ledger was not changed.

On 30 Nov 2026 this session published the six reports (after a reviewer read them in full and readings copied from Coin Strike were corrected against the screens and sheets; Games-AI-art commit `666374b0` on `claude/quirky-mendel-gqboaw`). Before this repository was attached, the summary artifact was patched by hand (version 43) so the six showed as analysed; the build below replaces that patch with the builder's own output.

| Game | Run | Report |
| --- | --- | --- |
| `playson-coin-strike` | `2026-11-29-1827-playson-coin-strike` | https://claude.ai/artifact/Fd1G3JLv4EAEEiko861C5g |
| `playson-coin-strike-2` | `2026-11-29-1827-playson-coin-strike-2` | https://claude.ai/artifact/LPxCMsCdTkL8iLNw9Xn7m9 |
| `playson-coin-strike-xxl` | `2026-11-29-1827-playson-coin-strike-xxl` | https://claude.ai/artifact/CdbC3VejqnK1oN9SAim1Jf |
| `playson-king-of-the-sky` | `2026-11-29-1852-playson-king-of-the-sky` | https://claude.ai/artifact/Qug6QWHsPWGMUiQJ6JDSeL |
| `playson-4-pots-riches` | `2026-11-29-1844-playson-4-pots-riches` | https://claude.ai/artifact/5pn7YwHicE11RGY9pYdRHu |
| `playson-sugar-teddy` | `2026-11-29-1907-playson-sugar-teddy` | https://claude.ai/artifact/8q2k9d5u3VWVFhE8Gpv1XR |

## Decided without asking

- `ledger.py complete` for each, with its run, report and that commit. The demo field is left as the ledger had it.
- The Backgrounds section gets a part of its own for the six, "Playson games from the Miro board", read as the instruction "We have the part of miro board games - it's the playson". They are picks from the board with no Theo rank, so they are kept out of the sixteen-game sort, the recommendations and their figures; the part checks each against the recommendations' targets instead. Only the Playson games are added, as asked; the board's other analysed games (Kendoo, 3 Oaks Gaming, Koala Games) are not in Backgrounds yet.
- Same method as the leaders: one screenshot (`02-base`) per game, boxes by eye checked on overlays (4 Pots Riches', Sugar Teddy's and Coin Strike XXL's window patches were moved off symbol tiles and the frame after the first overlay), the functions of `work-scripts/backgrounds/measure_bg.py` copied unchanged. The scripts are kept in `work-scripts/backgrounds-board/`.
- `tools/background_thumbs.py` learnt the board table and `--only`, because a run's `components/` is not in git and the leaders' pictures could not all be remade in this container.
- Selected backgrounds is Roei's own list of eleven games and is left as it is.
