# Games from the Miro board

27 Nov 2026.

## What was asked

Roei, 27 Nov 2026: "also go the miro board https://miro.com/app/board/uXjVEJ-AMw8=/ and add the games from there (also add column 'source' to our records and report)"

## What the board holds

Read with the Miro connector, read-only: 98 items. Eleven headings each name a game or a series with its provider in red; a yellow sticky beside each gives the market ("US", "EU", "US/EU"); 72 screenshots sit under them (not opened). One heading is a series with three linked games, so the board names 13 games:

| Game | Provider as the board writes it | Market note |
| --- | --- | --- |
| Coin Strike, Coin Strike 2, Coin Strike XXL (the "Coin Strike series", each linked to its page on playson.com) | Playson | US/EU |
| King of the sky | Playson | US |
| 4 Pots Riches | Playson | US/EU |
| Sugar Teddy | Playson | US |
| 4 Gold Cards | Kendoo | US/EU |
| Locomoto | Kendoo | US/EU |
| Zeus Power | Kendoo | US/EU |
| Lucky penny 3 pots | 3oaks | US/EU |
| Lucky Penny 2 | none written | US/EU, "Most GGR comes from Turkey" |
| More magic Apples | 3oaks | EU |
| Voltage Blitz | Koala | none |

## Decided without asking

- "Add the games" is taken as: put them on the ledger and analyse each once, like a report's leaders. They are not leaders of any report; they wait in the queue after the leaders as board picks.
- A board is a new kind of input beside a report: `boards/<date>-<slug>/board.json`, joined with `ledger.py board <id>`. The same matching rules apply (never guess; a version is its own game).
- "Source" is a column in the ledger's status, in the summary's tables and on each game's page: Market report, Miro board, Intelligate HQ, Web research, Games AI art, as many as apply.
- Lucky Penny 2 is entered with no provider, as the board has none; its analyst establishes it. That it is 3 Oaks Gaming's, like Lucky Penny 3 Pots, is inference.
- Titles are written with capitals; the board's own spelling is kept as an alias. The market notes are copied as written, and are the board's statements, not a report's.
- Kendoo and Koala are new providers.
- Nothing was written to Miro.

## After

- `tools/ledger.py` gained `board` and `sources_of`; `queue` lists board picks after the leaders; `tools/build_site.py` shows Source in the summary's leader table, the games table and each game's page, and a section "From the Miro board of reference games" with the market as the board notes it. Two tests cover it (16 pass).
- The ledger holds 159 games; 13 are board picks, none of them named by any of the five reports. "Coin Strike 2" and "Coin Strike XXL" were entered as games of their own beside "Coin Strike".
- **Open**: the 13 picks wait for analysis behind the report leaders; the board's 72 screenshots were not opened; the Backgrounds, Art of the leaders and Next steps texts name only report leaders so far.

## Order changed

Roei, 27 Nov 2026 (evening): "Enough with games from report for now, let's do the miro board games". From here the board's 13 games are analysed first. The five report leaders already in analysis are finished, not dropped (Jewel Boom Xxx, Mainline Riches Hold And Win, Break More Piggy Banks, Money Stacks, Huff N Puff Haunted Mansion); Dancing Drums Tower is captured and its reading waits; the seven report leaders not started wait until Roei says. First three board games started, one per provider, so each provider's client is learnt once: Coin Strike (Playson), 4 Gold Cards (Kendoo), Lucky Penny 3 Pots (3 Oaks Gaming).

## One at a time

Roei, 27 Nov 2026 (evening): "Reduce to 1 at the time." Seven of the eight running analysts were stopped with their work saved; Coin Strike (Playson) keeps running. The order from here: the board's games one by one (Coin Strike, then 4 Gold Cards and Lucky Penny 3 Pots, which were started and stopped, then the other ten), then the five stopped report leaders (Jewel Boom Xxx, Mainline Riches Hold And Win, Break More Piggy Banks, Money Stacks, Huff N Puff Haunted Mansion) and Dancing Drums Tower, resumed from where they stopped. The skill now says one analyst at a time.

## Playson: all six blocked (27 Nov 2026, evening)

Coin Strike's analyst found that Playson's demo server refuses this container's location: the client's first server call gets 403, "This service is not available from your location or network", and the game shows "Sorry, this game is not available in your country." The main session then loaded each of the other five Playson games' demos once through Slotslaunch (`scratchpad/playson/check.js`): every one opens Playson's launch address and gets the same 403 on its first server call. All six are blocked on the ledger with that reason. Slotslaunch titles: Coin Strike: Hold and Win, Coin Strike 2: Hold and Win, Coin Strike XXL: Hold and Win, 4 Pots Riches: Hold and Win, Sugar Teddy, King of the Sky: Hit the Bonus (that the last is the board's "King of the sky" is inference). No proxy or VPN was used. They need a machine outside the United States or links from the product team.

## Voltage Blitz: which game (29 Nov 2026)

The board's "Voltage Blitz" (Koala) is Koala Games' series name; all 13 of its games carry a subtitle, so the analyst blocked it rather than guess (Games-AI-art `records/2026-11-29-koala-voltage-blitz.md`). Asked which, Roei answered: "Do Vortex". The ledger entry `koala-voltage-blitz` is now Voltage Blitz Vortex, with "Voltage Blitz" kept as another name. It runs after Mainline Riches, one analyst at a time.

## Everything that can be done (29 Nov 2026)

Roei: "Complete all what you can". Taken to mean: carry on, one analyst at a time, through every game that can still be analysed, then rewrite the written documents over all analysed games. Order decided without asking: Mainline Riches (finishing), Voltage Blitz Vortex, then the report games stopped earlier (Break More Piggy Banks, Money Stacks, Jewel Boom Xxx, Huff N Puff Haunted Mansion, Dancing Drums Tower), then the leaders not started yet in the queue's order (Quick Hit Link 888, Halloween Golden Winner Grand Chance, Mummy Reel Riches, Golden Winner Bonus Cherries, Piggy Prizes Lock And Spin Ghost Of Gambini, 5 Perfect Diamonds, Super Crystal 7s, Mystery Of The Lamp Desert Veil). Blocked games stay blocked unless something new opens them. After the last game: the art report, next steps and background recommendations rewritten over every analysed game.
