# The Excel list of top performers, 1 Dec 2026

## What was asked

Roei, 1 Dec 2026, in the chat, with the file `game_list_top_performer_.xlsx` (one sheet, one column "Game", 103 names with empty rows between):

> See and download screenshots of main screens for all games in this list (you can use slotcatalog.com) and then:
> 1. add them to our art ledger
> 2. create a new section of "excel-list-games" and have a table of the background like we have in "What the backgrounds are (read)"
> 3. Create a miro dashboard with the backgrounds table.
> 4. use the collected data and recommend (by generation) 10 proposed backgrounds

## Decided without asking

- **The list is an input like a board.** It is typed into `boards/2026-12-01-excel-list-games/board.json` in the file's order (its Excel row kept) and joined with `ledger.py board`, so each game gets a pick of this list. `ledger.py` learns a list's kind (`"kind": "excel"`) so the summary names its source "Excel list" instead of "Miro board".
- **Matching** follows the ledger's rule. 94 names are an exact ledger title. Nine are not in the ledger: eight are added as new games, and "Coin Strike XXL: Hold and Win" is taken as Playson's Coin Strike XXL (`playson-coin-strike-xxl`, whose client titles itself "Coin Strike XXL: Hold and Win") and kept as an alias. Providers of the new games are as the found pages state.
- **Screenshots, one per game, of the base game.** Our own real frames come first: the run's at-rest screen for the 26 games analysed in Games-AI-art, and the Intelligate HQ competitor GDD capture for Sweet Bonanza, Gates of Olympus and Wild Wagon. For the others, a public screenshot of the base game from the provider's page or a review site, each with its page and image address.
- **SlotCatalog could not be used for files.** Its pages read through the web fetch tool (they list the screenshot addresses), but every image and page answers 403 to this container, also in a browser (a Cloudflare check). It was not worked around. Other public pages were used instead, and each screenshot names its source.
- **The section** is `documents/excel-list-games.md`, a page of the summary ("Excel list games", `#excel-list-games`), with the same columns of words as "What the backgrounds are (read)" (Game background, Elements, Reel window) and one picture column, the main screen, since a game not analysed has no art files to show. Each row is read from its screenshot; brightness and saturation of the whole screenshot are measured.
- **The Miro dashboard** is a new board of its own (Roei's ask in this message is the approval to create it), holding the table with each game's screenshot and readings. Nothing is written on any existing board.
- **"Recommend (by generation)"** is read as: ten proposed backgrounds, each drawn with the image model (Nano Banana on Roei's Vertex AI project, as in Games-AI-art `tools/generate_image.py`), each written as a recommendation that names the games of this list it rests on.

## After

**Screenshots.** 76 of the 103 rows have one (75 games; Coin Strike XXL is in the file twice, rows 94 and 164):
- 29 are our own frames: the at-rest screen of 26 Games-AI-art runs, and the Intelligate HQ competitor GDD captures of Sweet Bonanza, Gates of Olympus and Wild Wagon.
- 47 are public screenshots, found by four agents and then a second pass of three: provider pages (1x2 Network, AGS Interactive, White Hat / Blueprint, Light & Wonder, Koala Games, Octoplay, Slingshot Studios, Games Global's CDN), review sites (FanDuel Research, LCB, demoslot.com, OLBG, SportsBoom, PokerListings, iGaming Today, Irish Luck) and frames of public gameplay videos (YouTube thumbnails). Each has its page and image address in the board file. Downloads were plain HTTP requests with no browser disguise; SlotCatalog's files were not used (403 at its Cloudflare check).
- Caveats, as each row's note says: three are photos of land-casino machines (Hotter Than Blazes Respins, Super Hot Flaming Pots Mr Lee, Quick Hit Link Gems), so their background does not show; two White Hat pictures are crops of the reels; three show a bonus round, not the base game (4 Dragon Pots, Pink Joker, Voltage Blitz Rapid Boost); a streamer's webcam covers a corner of 333 Boom Banks 2. Quick Hit Link Gems was cropped to take a presenter's face out, and the Piggy Prizes trailer frame was cropped to the game's own window.
- Set aside: Buffalo Triple Power (only a promo slide with a cabinet) and 12 Loaded Pots Drum Frenzy (the only picture found is 12 Pots of Gold: Drum Frenzy, a sister game).
- 27 rows have none: Games Global's Fire And Roses, Bison Ridge, Queens Of Ra, Shark Pop; White Hat's Triple Action, Hotstepper 2, X Cash, Shimmering Sands; L&W's Quick Hit Link 888 and Fire, Jin Ji Bao Xi; Halloween Golden Winner Grand Chance (only two other titles exist under nearby names), Bigger Piggy Bank, Black Diamond Deluxe, Candy Burst, J Mania Chili Champs, Jewel Boom Triple Drop, Rwb Gems, Viva Fiesta (no game of that name found from Red Rake), Wheel Of Fortune Gold Spin Deluxe Triple Stars, and five new Playson titles (Thunder Coins XXXL, 3 Luxor Pots, X1500 Sugar Teddy 2, Multidiamond XXL, Golden Penny x1000). The second-pass agent for twelve of these stopped at a usage limit before it finished.

**Readings.** Every screenshot was opened, six to a contact sheet, and read by this session: game background, elements, reel window, mood and colours. For the 12 games already on the Backgrounds page, its readings of background, elements and reel window are used unchanged.

**Ledger.** `ledger.py board 2026-12-01-excel-list-games`: 103 picks, eight new games (Voltage Blitz Rapid by RubyPlay and Voltage Blitz Rapid Boost by Koala Games, as the file names them; Thunder Coins XXXL, Pink Joker, 3 Luxor Pots, Multidiamond XXL, Golden Penny x1000 by Playson, as the pages found say; X1500 Sugar Teddy 2 with no provider, since none was found). `ledger.py` names the source "Excel list"; each pick keeps its row and its screenshot. `build_site.py` shows the list on the summary and a page of its own. Tests pass (16).

**Summary report.** The page "Excel list games" (`#excel-list-games`) holds the table, the measures, the reading of the whole list, the ten proposals and the sources. Opened at 1280 and 390 wide: pictures load, no sideways page scroll. Republished as version 45 of https://claude.ai/artifact/LmgXcz5py18WGQnzQZipts.

**Miro.** A new board, "Excel list games: backgrounds", https://miro.com/app/board/uXjVEHqn0rA=/ : the title, a frame "What the list shows" (six key figures and the reading), a frame "Ten proposed backgrounds", a native table "What the backgrounds are (read)" of all 103 rows (sortable and filterable), and a frame "Main screens" with the 76 screenshots and their captions. 37 pictures are single images (32 fetched by Miro from their public address, 5 uploaded); the other 39 were uploaded as one transparent strip per gallery row, each picture in its cell, to keep the uploads few.

**Open.**
- The ten proposed backgrounds were first left undrawn: Roei's Google Cloud sign-in had expired ("Reauthentication failed"). See "Drawing the ten backgrounds" below.
- 27 rows without a screenshot; the twelve the stopped agent had not reached can be tried again.
- Pushed to the working branch after the repository was attached with push access later in the session.

## Drawing the ten backgrounds (1 Dec 2026, later)

Roei, after seeing the proposals without pictures: "the proposed backgrounds are empty", then "Use the secrets project, install iCloud and login yourself show me the login link and I will order it from here and then you will save the refreshed token and made it secret project" (read as gcloud).

- The gcloud application-default sign-in was started in this session; Roei opened the link and pasted back the one-time code. The new credentials were checked (a token was issued) and saved to `gcp/application_default_credentials.json` in the private `IntelligateStudios/ai-secrets` repository, on its branch `claude/friendly-mendel-wcopij` (README notes the new sign-in date). The code and the credentials are written nowhere else.
- Each proposal's prompt was sent once to Nano Banana 2.1 on Vertex AI (project art-generation-515813) with Games-AI-art `tools/generate_image.py --vertex`, 16:9, with no reference picture. Each call returned two near-identical pictures (1376x768); the first is used. The pictures and the tool's record of each call (model, prompt, time) are in `documents/excel-list-games/proposals/`.
- Each picture was opened and measured with the same code as the screenshots, and the page states the result against the proposal's own targets: Imperial red lattice meets both; the other nine are darker or less saturated than asked, which a colour grade or a second draw would correct (not done).
- The summary page shows them under each proposal (version 46 of the summary artifact); the Miro board has a new frame, "Ten proposed backgrounds: drawn", under the proposal cards, with each picture as its own image and its measures as the caption.
