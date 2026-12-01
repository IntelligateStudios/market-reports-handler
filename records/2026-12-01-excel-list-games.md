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

## Five more sets of ten (1 Dec 2026, later)

Roei: "understand all data and games performances and then create 5 more blocks of "Ten proposed backgrounds: drawn" (each with 10 images, auto approve without asking me) where each 10 comes from different way of thinking".

Decided without asking (as he asked):
- **Performance** is the ledger's report data: each game's best rank and highest Theo Win Index across the five Eilers-Fantini editions, as stated. 49 games of the list have both a Theo figure and a reading. Split in thirds by Theo: the top third (median 20.7) has more scenes (7 of 16 against 5), three element groups (against two), and the same edge brightness and saturation (0.24 / 0.68 against 0.26 / 0.66); the bottom third (median 10.5) has more light-only and pattern fields and more magenta. Themes by median Theo: spooky 21.6 (3 games), electric blue 17.6 (5), fire 14.8 (11), money 14.5 (7), Asian 12.9 (7). Small groups: read as hints, not findings.
- **Five ways of thinking**, ten pictures each, drawn with the same tool and model as the first set, no reference picture: A, follow the leaders (the top third's traits, one archetype per leading game's idea, never its art); B, white space (themes and hues the list under-serves while their few games perform well); C, mechanic first (backgrounds laid out for hold-and-win, jackpot ladders, collectors, wheels and towers); D, live-ops seasons (one calendar of events for the US market); E, colour science (ten palette pairs at the measured median brightness and saturation, each with its reel-window colour).
- On the summary page each set is its own block under the first ten; on Miro each set is its own frame "Ten proposed backgrounds: drawn (<way>)" below the first.

After: the 50 pictures were drawn (five streams of ten, one call each, the first of the two near-identical pictures kept), every one opened on a contact sheet per set and measured; all keep the middle calm for the reels. The page "Excel list games" has the performance reading and the five sets as blocks 2 to 6, each picture with what it comes from and its measures (summary artifact version 47, 8.8 MB). On Miro, five frames "Ten proposed backgrounds: drawn (<way>)" sit under the first, each with the way's reasoning, ten captions and its pictures as two strips of five (to keep the uploads to ten). The pictures and the model's record of each call are in `documents/excel-list-games/proposals/`; the set definitions and prompts in `documents/excel-list-games.json` (`extraSets`) and `work-scripts/excel-list-games/sets.py`.

## Background families: three options with all their backgrounds (1 Dec 2026, later)

Roei: "Create another table/component in which for each background you also suggest the reel background and any other relevant background. Let's start with table of 3 rows (each is an option) and with as many columns you need for the other backgrounds".

Decided without asking:
- **Three options**, one per row, taken from the drawn proposals: Imperial red lattice (the only one of the first ten to meet both its targets), Volcano temple at dusk (set 2, built on the list's leader Cash Eruption) and Storm night over the reels (the coin hold-and-win look most of the leaders share).
- **Columns**, the backgrounds a slot ships besides its base game, as the analysed runs show them: base game (the drawn proposal itself), reel background (the opaque backing behind a 5x3 grid), free spins background, hold-and-win bonus background, loading screen, and the base background in portrait for phones.
- Each new picture is drawn with the same model, with the option's base background given as the reference picture so the family keeps one look; the reference is our own generated art, never a competitor's.
- On the page a new section "Background families" after the proposals; on Miro a new frame with the same table.

After: 15 pictures drawn, each with its option's base picture as the reference; all were looked at together, row by row. Two missed their brief and were drawn again with stricter wording: Storm's reel background (the first drew the whole scene with a panel over it; the redraw is a clean five-column backing) and Volcano's loading screen (the first was nearly the base picture; the redraw is a distant valley view with sky left for a logo). Measured: in every family the reel background is the darkest picture (brightness 0.11, 0.14, 0.13), as the Backgrounds page recommends; free spins and bonus are as bright as or brighter than the base. The page shows the table under "Background families" (summary version 48); Miro has the frame "Background families: three options with all their backgrounds" under the five sets, each row one strip of six pictures with the measures under each. Pictures, prompts and the model's records are in `documents/excel-list-games/families/`.

## Original packages by colour popularity (1 Dec 2026, later)

Roei: "generate almost one on one copy of the input game that will keep the originality , verify that the style , theme , look at feel will stay exactly the same , try to replace the icons , redesign them … Add the input data oand to make according to the popularity of the colors". A near one-to-one copy of an existing game with only its icons redrawn was declined in the chat (it recreates that game's look; Games-AI-art CLAUDE.md: "A concept is made of our art only"), and an original package built on the data offered instead. Roei: "In a new table".

Decided without asking:
- **Three rows, one per most popular edge-band hue** of the 75 games read (measured): orange 16, red 14, blue 13. Each row is an original theme, named after no game in the list: Sun Forge (orange), Crimson Carnival (red), Thunder Reef (blue).
- **Targets** for every base background: the row's hue, edge brightness about 0.24 and saturation about 0.68 (the top third by Theo), a place with three groups of elements at the edges, a calm middle for a dark opaque reel window.
- **Columns:** base background, reel background, high-pay symbols (four on one sheet), royals A K Q J 10 (one sheet), specials wild, scatter and cash coin (one sheet), then the checks: measured hue, edge brightness and saturation against the targets, and the list game whose screenshot is nearest by colour histogram, with the distance, as a guard against resemblance.
- All drawn with the same model; the four other pictures of a row take that row's base picture as their reference. No competitor art is given to the model.

After: 15 pictures drawn (3 bases with no reference, then 12 from them), all looked at together. Measured checks, as the page and the board show them: the three hues met (orange, red, blue); edge brightness met for Sun Forge (0.22) and Thunder Reef (0.25), missed for Crimson Carnival (0.14, darker); edge saturation missed for all three (0.60 and 0.56 under 0.68, 0.84 over); reel background darker than the base for Sun Forge and Crimson Carnival, not for Thunder Reef (0.36 against 0.26: its reel backing came out light cyan and should be redrawn dark). Resemblance: each base's colour histogram is further from its nearest list game (Sun Forge 0.37 to 4 Dragon Pots, Crimson Carnival 0.27 to Hot As Hades Power Combo, Thunder Reef 0.28 to Gold Blitz Express) than the list's games are from each other (median 0.16); subjects and shapes were compared by eye and match no listed game (read). Summary version 49; Miro frame "Original packages by colour popularity" under the families frame. Not redrawn yet: the three misses (to grade or redraw on Roei's word).

## Original themes on the leaders' look and feel (1 Dec 2026, later)

Roei: "I never said copies. I want our original themes based on the leading games". The earlier reading of "almost one on one copy" as a copy request was wrong; he asked for originality in the leaders' look and feel.

Decided without asking:
- **Rows**: the three leaders by Theo Win Index that have our own frames: Cash Eruption (48.53), Money Gong Empress (29.68), Fire Rail Express Hold And Win (27.51).
- **Kept from each leader (look and feel)**: its background type, its palette and measured edge brightness and saturation, its reel-window treatment and its mechanic, written into the prompt as words and numbers. **New**: the place, the story and every icon. The model is given no picture of the leader; the base is drawn from words, the rest from our base.
- **Columns**: the leader's own screenshot (from our run, for comparison), base background, reel background, high-pay symbols, royals, specials, checks.
- **Checks (measured)**: look and feel kept, our edge brightness within 0.05 and saturation within 0.10 of the leader's, same hue family; originality, the colour-histogram distance from our base to the leader at least the list's median nearest distance (0.16), so it is no closer to its leader than two different listed games are to each other; subjects and icons compared by eye (read).

After: 15 pictures drawn (three bases from words alone, then twelve from our bases), compared row by row with each leader's screenshot. Measured: all three hues kept and all three original (distance to the leader 0.29 to 0.43 against the list median 0.16). Comet Observatory (0.13 / 0.54) and Sky Ferry Express (0.14 / 0.67) came out darker than their leaders and were colour-graded with gamma and saturation to the leaders' edge figures (to 0.19 / 0.72 and 0.23 / 0.73), the original kept beside the graded copy; still original after grading (0.34, 0.30). Jade Moon Festival kept its leader's figures without grading. Reel backgrounds: Sky Ferry darker than its base; Comet lighter, as Cash Eruption's own teal cells are lighter than its hall (read); Jade Moon lighter, to redraw darker. Summary version 50; Miro frame "Our original themes on the leaders' look and feel" under the packages frame, each row a strip of the leader's screen and our five pictures, with its checks.

## Colours in numbers (1 Dec 2026, later)

Roei: "Based on the game I provided - analyze their colors and write a table of which colors are being used in numbers."

Decided without asking: measured on the 640 px copy of each list screenshot (75 games; Coin Strike XXL, listed twice, once), every pixel sorted into one colour family with the hue bands of `tools/excel_list_games.py` (red, orange, yellow, green, cyan, blue, purple, magenta) and three neutrals (black: lightness under 0.12; grey and white: saturation under 0.12). Reported per family: its share of all pixels, the games where it is the largest chromatic family, the games where it covers at least 10% of the screen, and its mean colour; and per game its three largest families. Whole screens are measured, interface included, so the figures describe what a player sees, not the background art file alone.

After: 75 games measured. Orange is the largest colour family (18.6% of all pixels, the largest family on 19 games, at least 10% of the screen on 52), then near-black (17.6%), red (16.0%, 17 games), blue (15.6%, 18 games); green, magenta, purple and yellow 6 to 7% each; cyan 3.8%; grey and white under 3%. Against the bottom third by Theo, the top third shows more orange (20.2% against 16.8%), more black (25.5% against 22.5%) and less blue, green, magenta and purple; the groups are 16 games each, so this is a hint, not a finding. On the page as "Colours in numbers" with a per-game table of three largest families (summary version 51); data in `documents/excel-list-games.json` (`colours`).

## Our themes on the leaders, second round: prompt only against prompt plus the leader's image (1 Dec 2026, later)

Roei: "generate me another "our themes on leaders games" and do it again and better, with same level of complexity of the image (if the base is simple, so should our). Make 2 attempts for generating each image (q more column per rendered item) - on with prompt to nano banana (latest version) and one with prompt plus attached image as reference in which you send the base game image (while adapting the prompt) . No need to generate components and symbols, just background and reels".

Decided without asking:
- **Same three leaders and the same three themes** (Comet Observatory on Cash Eruption, Jade Moon Festival on Money Gong Empress, Sky Ferry Express on Fire Rail Express Hold And Win), so the second round can be set beside the first.
- **Two attempts per picture, each its own column**: A, the prompt alone; B, the prompt plus the leader's base-game screenshot (our own capture of it) as the reference picture, the prompt adapted to say what to take from it (level of detail, composition density, light and palette) and what not (its place, objects, characters, logo, symbols, interface). Giving a competitor's screen to the image model is an exception to Games-AI-art's rule that references are our own art only; Roei asked for it here in these words, for this table. For reels B our own background B is attached as well, so the reel backing belongs to it.
- **Complexity** is matched in the prompt (each leader's background described as plainly as it is) and measured: edge density, the share of pixels with a strong luma gradient, on the 640 px copy.
- **Reel layout follows the leader**: 5x3 for Cash Eruption and Money Gong Empress, 3x3 for Fire Rail Express.
- Backgrounds and reels only, no symbols.

After: 12 pictures kept (three rows, background A and B, reels A and B), all drawn with `gemini-nano-banana-2.1`, the newest Nano Banana the Vertex project lists (checked on 1 Dec 2026). Each was opened beside its leader's screenshot and measured.
- **First pass was too plain.** Every background came out far simpler than its leader (edge density on the same interface-free patches), so the briefs were rewritten to ask for the leader's amount of fine surface detail, and all six backgrounds redrawn. Comet A (carving hidden in dark corners) and Jade Moon A and B (a gold frame nobody asked for) were drawn once more.
- **Complexity, measured** (share of pixels with a luma gradient over 0.04, on background patches at 1280x720; "matched" is within 0.10 of the leader): Comet A 0.18 and B 0.22 against Cash Eruption's 0.30 (A simpler, B matched); Jade Moon A 0.26 and B 0.14 against Money Gong Empress's 0.27 (A matched, B simpler); Sky Ferry A 0.16 and B 0.00 against Fire Rail Express's 0.11 (A matched, B simpler).
- **Tone, measured** (edge brightness within 0.05, saturation within 0.10 of the leader): kept by Comet A and Jade Moon B; brightness missed, darker than the leader, by Comet B (0.12 against 0.19, saturation 0.92 against 0.81 also missed), Jade Moon A (0.11 against 0.21), Sky Ferry A (0.15 against 0.23) and Sky Ferry B (0.18 against 0.23). No picture was colour-graded this round: the figures are the model's own.
- **Originality, measured**: colour-histogram distance to the leader 0.27 to 0.62, all above the list's median nearest distance of 0.16. B is closer to its leader than A on every row (0.27 against 0.38, 0.28 against 0.62, 0.31 against 0.32).
- **What attaching the leader did (read).** It pulled the palette and the composition towards the leader, and it pulled the leader's content in. For Fire Rail Express three attempts at background B at the leader's level of detail redrew its postcards, its locomotives and the word "POSTCARD"; all three were rejected and are kept nowhere but the session's scratch folder. The B shown for Sky Ferry is the plain clean redraw, which is why it measures 0.00. Sky Ferry reels B were refused twice by the service as too close to an attached picture (its recitation check) and drawn on the third, reworded brief. The prompt alone never copied.
- **Reels**: all six are darker than their own background (measured), which the first round missed on two rows.
- On the page as "Our themes on the leaders, second round" (summary version 52), each cell with its prompt, references, model, time and checks. On the Miro board as the frame "Our themes on the leaders, round 2: prompt only (A) against prompt + leader's screen (B)" under the first round's frame: one strip per row (leader, background A, background B, reels A, reels B) with the checks under each picture.

Open: four of six backgrounds are darker than their leader, and Sky Ferry B is too plain. A third round would grade or re-brief for brightness, and give the model the leader as a tone reference only (a blurred or palette-only copy), so it cannot copy content.

## The colours table on the Miro board (1 Dec 2026, later)

Roei: "Regarding the table you posted here - post it to miro board with visual coloring".

Decided without asking: the table is the "Colours in numbers" one. It goes on the same board as a frame of its own under the round-2 frame, each family's row carrying a swatch and a bar filled with that family's measured mean colour, the bar's length its share of all pixels, then the number columns as on the page (largest colour in, 10%+ of screen, mean colour, top and bottom third by Theo). Under it, one picture drawn from the same data: every game as a stacked bar of its colour shares.

After: the frame "Colours in numbers (measured on the 75 list screenshots)" holds eleven rows (orange 18.6%, black 17.6%, red 16.0%, blue 15.6%, green 7.2%, magenta 6.3%, purple 6.0%, yellow 6.0%, cyan 3.8%, grey 2.6%, white 0.3%) and the per-game chart. No figure differs from the page's.

## Colours three more times: background only, reels only, bonus only (1 Dec 2026, later)

Roei: "Now let's do the colors analysis 3 more times. One table only the background of the game. One only on the reels. One only on the bonus."

Decided without asking:
- **The same count on a part of the screen.** The method of "Colours in numbers" is kept exactly (same hue bands, same black, grey and white, a family's share is its part of all measured pixels), so the four tables compare. It is now a tool, `tools/excel_list_colour_parts.py`; the first table was computed by a script of the session.
- **Reels** are the reel window of each main screen, symbols included, marked by eye on a gridded contact sheet of the 640 px copies and checked by drawing the boxes back on the screens (`documents/excel-list-games/regions.json`).
- **Background** is what is left of the main screen after the reel window, a band of 2% of the width round it (the frame), and everything marked as neither: interface, logo, prize meters, collectors and feature panels fixed to the reel frame, letterbox and site chrome. Characters and scenery beside the reels stay in the background. It is the background as the player sees it round the reels, not the background art file (which only the analysed games have). A screen with under 5% background is left out.
- **Bonus** is one whole frame of the bonus round per game, interface included, so it compares with the whole-screen table. Our own captures come first: 16 Games AI art runs and the three Intelligate HQ competitor captures have a bonus frame (the hold-and-win or bonus board where a game has one, else its free spins). Three list screenshots show a bonus round instead of the base game (4 Dragon Pots, Voltage Blitz Rapid Boost, Pink Joker): they move from the base-game tables to this one. No new web search for bonus pictures of the other games was made: the earlier search for one base-game picture a game took seven agents; it can be done if Roei wants the bonus table wider.
- Cabinet photos (3) stay in the reels table, marked; they and the two reel crops have no background.

After: measured, on the page as "Colours three more times" with the four counts side by side, one table per part, each game's three largest families, and three screens with the parts drawn on them. Colour codes on the page now carry a chip of the colour (`build_site.py`).
- **Background, 63 games** (9 left out: 2 reel crops, 3 cabinet photos, 88 Fortunes and Super Ace with nothing but reels and panels, Fortune Tiger and Fourfold The Gold under 5%): blue is the largest family, 22.8% of background pixels and the largest colour of 16 games, against 15.6% on whole screens; then red 15.3%, black 15.3%, orange 14.7%, green 9.2%, purple 8.5%. Yellow is 3.5% and the largest colour of no background.
- **Reels, 72 games**: orange 19.5% (the largest colour of 24 reel windows, at least a tenth of 60), red 16.2%, black 16.0%, blue 15.2%, magenta 7.7%, yellow 7.5%.
- **Bonus, 22 games**: orange 25.1%, red 23.4%, blue 13.1%, black 11.1%. On the 19 games with both a main screen and a bonus frame of ours, the bonus has more red (+3.0 points) and orange (+1.7) and less green (-3.2) and cyan (-2.6).
- **By Theo (a hint, 13 and 16 games a third):** the top third's backgrounds are darker and less blue and green than the bottom third's (black 31.7% against 14.7%, blue 10.2% against 17.2%, green 7.8% against 13.7%); its reels are more orange (23.5% against 18.1%) and less red (12.1% against 17.9%).
- Checked: the tool's classifier gives the first table's method (the session script, read back from the transcript); every box drawn back on its screen and seven corrected; the page opened at 1280 wide, no broken picture, no sideways scroll; tests pass (16).

Open: the bonus table rests on 22 games.

Roei, next: "and also in the miro board". On the board, under the first colours frame, four frames: "Colours by part: whole screen, background, reels, bonus" (the four counts side by side, every bar in the family's measured mean colour for that part, with the picture of how the parts were cut), then "Colours of the background only", "Colours of the reels only" and "Colours of the bonus only", each with swatches, bars and the page's number columns, and under each a chart of every game as a bar of its colour shares. The bonus frame carries the same-19-games comparison in place of the Theo thirds. No figure differs from the page's.
