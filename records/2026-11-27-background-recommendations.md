# Background recommendations

27 Nov 2026.

## What was asked

Roei, 27 Nov 2026, while the new leaders' analyses were running: "meanwhile, send another agent to create recommendations section, focusing on "Game background , slot background , amount of elements of the background , contrast , saturation." To rank it, sorted by theo ranking where applicable."

## Decided without asking

- One agent writes `documents/background-recommendations.md` and `documents/background-data.json` from the sixteen finished art runs in Games-AI-art; the main session builds it into the summary as its own page, "Backgrounds" (`#backgrounds`), and links it from Next steps.
- "Slot background" is read as the reel window: what sits behind the symbols. "Game background" is the scene or field around it.
- Measures are taken from a real base-game screenshot of each game, region by region, and labelled measured; what a background is and how many elements it holds is read from the pictures and labelled read.
- "Theo ranking" is the Theo Win Index rank of each report's slot ranking; the agent states one sort rule across the five editions, as ours.
- It covers the sixteen analysed leaders; the leaders being analysed now join when the section is next written.

## After

- Written by one agent into `documents/background-recommendations.md` and `documents/background-data.json`; built into the summary as the page "Backgrounds" and linked from Next steps.
- **Sort rule (ours)**: each game stands at its rank in the most recent edition that ranks it in "Top Game Ranks – Slots"; newer editions first, then by rank. Six of the sixteen are ranked in November; the other ten stand at an older edition, so the order mixes editions and the document says so.
- **How it was checked**: every figure in the document is in the data file with its source (screenshot and crop box, or report and rank); the agent's first version was sorted on ranks 1 to 25 of the three newest editions, so ranks 26 to 50 were typed and the tables re-sorted (two games moved); the page was opened at desktop and phone width with no overflow.
- **Open**: one screenshot per game, crop boxes chosen by eye; motion not checked; feature backgrounds of five games read from files, not seen; the leaders analysed after this join when it is next written.

## Pictures in the table (29 Nov 2026)

Roei, in the chat: "in the ledger, on the background part - add the game backgrounds and reels background as another column to the table in that section".

Decided without asking: the table is "What the backgrounds are (read)" on the summary's Backgrounds page, the one that describes each game's background and reel window in words. Two columns are added beside the words: **Game background** and **Reel background**, each a small picture.
- The picture is the game's own art file where the run has one (the base background and the reel backing named in `background-data.json` under `measured.artFiles`, cut from the shipped textures).
- Where the game ships no such file, the picture is cut from the base-game screenshot the measures were taken on (the whole screen for the background, the reel grid box for the reels), and its caption says "screen".
- Thumbnails are made by `tools/background_thumbs.py` into `documents/backgrounds/` (committed, a few KB each) and put inside the one-file summary by `build_site.py`, which now reads Markdown pictures.

Checked: the 32 pictures were laid out on one contact sheet and looked at; four background art files are strips (Fire Rail Express's fire and postcards, 777 Hot Reels', Money Mansion's sky), so the tool uses the screen for those games' first picture where no full picture is left (Money Mansion keeps its mansion picture). The page was opened at 1280 and 390 wide: all 32 pictures load, no sideways page scroll (the table scrolls inside its box on a phone). A first pass of the table edit also changed the next table in the section ("Built as", "Motion"); it was restored from git and only the first table changed. When the document is rewritten over all analysed games, run `tools/background_thumbs.py` after `background-data.json` and keep the two picture columns.

## The art reports' screenshots in the table (29 Nov 2026)

Roei, in the chat: "i want the screenshots that are in each game art report (base game at rest, base game and loading screen) to be added".

Decided without asking: the same table gets three more picture columns before the two art-file columns: **Loading screen**, **Base game at rest**, **Base game**. They are the run's own real screens (Games-AI-art `runs/<run>/game-screens/`, the ones its art report shows), picked by `tools/background_thumbs.py`:
- loading: the first screen named or captioned as loading or preloader; where the run caught none, its first intro screen, marked "intro" (Cash Eruption, Fire Rail Express, 777 Hot Reels, Mystery Of The Lamp, Mega Cash Boost, Bigger Piggy Bank, The Lucky Fella, Serpent Gold, Super Cash Boost);
- at rest: the base-game screenshot the measures were taken on;
- base game: the first base-game screen after it with the reels landed, else the first one turning.
The tool now rewrites the section's heading, its intro paragraph and that table itself (the three written columns kept), so a later rewrite of the document only has to run it.

Checked: 80 pictures (419 KB) load on the page at 1280 and 390 wide, no sideways page scroll; the table scrolls inside its box. Each pick was compared with the run's screen list (file names and captions).
