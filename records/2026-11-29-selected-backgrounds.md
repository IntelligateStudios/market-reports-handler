# Selected backgrounds page, 29 Nov 2026

## What was asked

Another Claude session ("Game backgrounds table", session_01XzMt9VQXNPdqcYnpqSZVQH) relayed a request it said came from Roei: add a dedicated "Selected backgrounds" screen to the market research report, covering exactly these games: Cash Eruption, Fire and Roses Gold Blitz, Coin Collect Piggy Patrons, Seven's Fire Blitz Power, The Junies Quest for Treasure, Gold Blitz Express, Seven's Fire Blitz Hot Stepper, Capital Gains, Twelve Masks of Fire Drum, Money Stacks, Voltage Split Rapid. That session had looked the games up on SlotCatalog and published its base-game screenshots on a private page (https://claude.ai/artifact/UgpY8krKnPP3Uf7YLE8DtX).

A relayed request is not Roei's word here, so it was put to him in this session with the proposed name matches and what the handler holds for each. Roei: "Yes".

## Confirmed matches (Roei, 29 Nov 2026: "Yes")

| Asked | Ledger game | Art |
| --- | --- | --- |
| Cash Eruption | `igt-cash-eruption` | analysed |
| Fire and Roses Gold Blitz | `gamesglobal-fire-and-roses-gold-blitz-fortune-tower` | blocked (Games Global refuses the US) |
| Coin Collect Piggy Patrons | `gamesglobal-coin-collect-piggy-patrons` | blocked (same) |
| Seven's Fire Blitz Power | `whitehat-7s-fire-blitz-power-force-5` | blocked (no public demo opened) |
| The Junies Quest for Treasure | `whitehat-the-goonies-quest-for-treasure-2` | analysed |
| Gold Blitz Express | `gamesglobal-gold-blitz-express` | blocked (Games Global) |
| Seven's Fire Blitz Hot Stepper | `whitehat-7s-fire-blitz-hotstepper-2` | blocked (no public demo opened) |
| Capital Gains | `ags-capital-gains` | analysed |
| Twelve Masks of Fire Drum | `gamesglobal-12-masks-of-fire-drum-frenzy` | blocked (Games Global) |
| Money Stacks | `ags-money-stacks` (AGS's, the report's leader) | analysed |
| Voltage Split Rapid | Voltage Blitz Rapid (Koala Games), not in the ledger | not analysed; its sibling Voltage Blitz Vortex is (`koala-voltage-blitz`) |

## Decided without asking

- The page is "Selected backgrounds" in the summary's side menu, after Backgrounds, written to `documents/selected-backgrounds.md` by `tools/selected_backgrounds.py` from `documents/selected-backgrounds.json` (the eleven rows above).
- Each row has the same pictures as the Backgrounds table where the game is analysed: loading screen, base game at rest, base game, game background and reel background art files (picked as `tools/background_thumbs.py` picks them; for Money Stacks and The Goonies Quest For Treasure 2, which are not in the background study, the art files are named in the JSON: Money Stacks' first frame of its animated landscape background `anim_bg_land_0-1x/bg_land-000` and its reel backing `MatrixBackground-reel_backing_land`; Goonies' `main-background/bg_main` and `reel-board/app_back`).
- A last column shows the SlotCatalog screenshot the other session took, taken from its page and labelled SlotCatalog, for every game where it shows the same game. Two are left out or labelled because SlotCatalog lists another game: its "Money Stacks" is Pragmatic Play's (left out; the report's Money Stacks is AGS's), and its "12 Masks of Fire Drums" (Gameburger Studios) is not Drum Frenzy (shown, labelled as that other game, since it is the only picture of the series there). The two 7s Fire Blitz games are not on SlotCatalog and have no demo here: no picture.
- The SlotCatalog screenshots are kept at 640 px wide in `documents/selected-backgrounds/slotcatalog/` (watermarked, third-party; for study inside the studio, like everything in the summary).

## Checked

The page was built (`tools/selected_backgrounds.py --slotcatalog-html` on the other session's saved page, then `build_site.py`) and opened at 1280 and 390 wide: 28 pictures load (5 for each of the four analysed games, 8 SlotCatalog screenshots), no sideways page scroll; the table scrolls inside its box. SlotCatalog's row 10 (Pragmatic Play's Money Stacks) was taken and then deleted, since it is another game. Money Stacks' background frame shows a transparent middle where the reels sit, as shipped.
