# Mainline Riches Hold And Win: art report

octoplay · run `2026-11-27-1510-octoplay-mainline-riches-hold-and-win` · captured 2026-11-27

Source: the provider's free-play demo, https://lobby-api.octoplay.com/platform/public/launch/mainline-riches-hold-and-win

**Extracted:** 644 named components from 48 textures in 48 atlases; 45 Spine skeletons; 20 frame sequences (400 frames); 3 fonts. Grouped into 28 units of art.

What is **measured** is computed from the pixels by `measure.py`. What is **read** is the analyst's reading of the sheets, with inference marked.

## Art direction (read)

A gold-and-wine show locomotive and its jovial conductor cross an antique world map: the reels are a dark carriage panel in brass trim, the prizes are gold coins stamped with the globe, and every feature is a new stretch of scenery in the window behind the train.

**Style.** Three manners held together by two colours. The conductor and the train are glossy toy-like 3D figures; the symbols are realistic polished objects (whistle, ticket, cap, suitcase, watch) and slab-serif letters; the world is a flat vintage map with small soft-painted landscape strips. Wine red and gold run through all of them. Inference: the conductor, the train and the landscapes have the look of an image model's work finished and cut by hand; frame, plates, lettering and effects are drawn in the usual production way.

**Rendering.** Figures and objects: smooth rendered shading, crisp white speculars, no outline. Lettering: chrome or gold gradients with a horizon line, dark outline and drop shadow. Plates and dials: glossy enamel gradients with diagonal sheen bands in a bevelled gold rim. Map: flat two-tone fills on paper grain. Landscapes: soft painted gradients. Effects: white sprites tinted by the engine, hand-animated lightning, rendered coin and gem turnarounds.

**Colour.** Measured over the game's art: parchment #f2d497 20%, charcoal #24222a 15%, near-white #f6f7f6 15%, tan #d1a069 6%, pale blue-grey #c4cbd2 5%, red-orange #eb6a3b 4%. Parchment for the world, charcoal for the board, gold and wine for everything that matters. Colour carries the rules: black-and-gold, red, green, blue and purple for GRAND, MAXI, MAJOR, MINOR and MINI on the ladder, the Jackpot Coins and the jackpot win; the same blue, green and red on Q, K and A; one scenery colour per train feature (white mist for Steam, navy for Tunnel, storm blue for Storm, pink-violet for Conductor); red-orange for the Hold & Win, where the whole map is tinted; green for the SUPER WIN seen.

**Lighting.** No scene light: the map is unlit and every game piece carries its own top or upper-left light with strong speculars. Light is used as an event instead: a pale yellow flood in the opening, a white wash on a reel as a Cash Train lands, two soft suns behind the board in the Hold & Win, a green wash and rays on the big win.

**Ambience.** A grand rail journey in the age of steam, told as a money story: cheerful, polished and warm, with steam as the constant sign of life. The bonus is the same board at sunset on a mountain of gold.

**Shape language.** Circles and slabs. Round: coins, medallions, dials, the engine's smokebox door, the conductor himself. Slab: the heavy serif of the logo, the letters, the jackpot names and every heading. The five-point gold star is the mark (the A of the logo, the Wild, the stars on the engine, the jackpot rosettes, the total win), and the globe is the second motif (map, coins, medallions, the intro floor).

**Materials.** Polished gold and brass, wine lacquer, chrome, enamel; parchment and ink; dark woven cloth for the board; steam and smoke; leather, felt, steel and printed card on the symbols.

**Typography and lettering.** One heavy Western slab serif drawn as pictures: chrome-white for the logo, the jackpot names, the win tiers, WILD and the feature names, orange-gold for HOLD & WIN, white with a red-orange edge for the bonus splash. Numbers come from three bitmap fonts of the provider's shared store, all the fat "Ultra" face: gold with a dark red extrusion (the win sum seen; by inference the jackpot values), black with a gold rim (by inference the values on coins and Cash Trains), red with a gold rim (use not established). The shell's Poppins sets the help, buttons and balance line.

**Motion.** All layout and character motion is Spine: 45 skeletons in one bundle file, all version 4.2.43, with 20 frame sequences (400 frames): a 19-frame neon outline for each picture symbol and 21 frames for the Wild, turning glints on coins, the Cash Train and the engine, a 30-frame coin and three 30-frame gems, five lightning sequences, a fire ring and a burst. Seen in play: the conductor waving on the intro; a flood of light and the train rolling in; steam at the funnel all the time; coins tipping on edge and flying to the heap, which rises around the logo; a thin gold win line with the amount on it; the Bonus Game splash with falling coins; the train crossing a dark screen in mist and lightning as the change of scene, in both directions; smoke clearing from the board; a smoke trail to the 1 2 3 counter at each reset; coins drawn to the Cash Trains on white trails; the SUPER WIN count with the conductor rising from the heap among coins and green gems. No skeleton frame is drawn in this report: the project's renderer does not read Spine 4.2.

**Variants and themes.** One background serves every state: the base and the bonus differ by a tint of the map, a 1097x340 scenery strip and the counter in place of the dial; four more strips wait for the four train features. One jackpot shape in five colours, three times over (ladder plate, coin, win medallion). One coin rig with six skins. One rig with eight skins for all pay symbols. Two logo sizes. Only the landscape desktop layout was captured.

**How it is built.** Two atlas pages (4096 px wide) hold 556 sprites; localised words are separate en-GB pictures; help pictures and fonts come from the provider's asset store. The conductor is an eight-part cut-out and the train a single picture on a large rig (57 bones) with blur wheels and a glint sequence; the same engine picture is reused in the symbol and the transition. Symbols are single sprites: a win is a traced outline sequence, not a rigged animation. White base art is tinted at run time for the jackpot medallions, the win tiers and the bonus map (inference from the white sprites shipped and the colours on screen). The board's frame is built from short rail pieces so it can grow to 5x5.

**Consistency.** Strong in colour and lettering, looser in drawing: wine and gold, the slab serif, the star and the globe tie everything together, while the realistic symbols, the toy-like figures, the flat map and the soft landscapes are four different hands. The dark board keeps them from clashing by isolating the symbols. The effects are mostly the provider's stock light kit; steam and lightning are the game's own.

**What to take from it.** (1) A theme can be carried by two colours and two motifs: here wine and gold, the star and the globe. Decide them first and stamp them on the character, the hero prop, the coin, the logo and the frame. (2) Make the collector a prop in the scene, not only a symbol: the same engine picture is the scene piece, the symbol and the transition, so one asset does three jobs and the rule is visible above the reels. (3) Feature states do not need full backgrounds. A flat backdrop plus a small scenery strip per feature (1097x340 here) gives six states for the cost of one background and six strips, and the engine's tint gives the bonus its own mood. (4) Ship jackpot art white and tint it: one medallion, one plate shape and one word set cover five jackpots on the ladder, on the reels and on the win screen. (5) Symbols can stay single sprites if the win is a traced neon outline sequence in the symbol's colour: 19 frames each here, no rigging, and it reads well on a dark board. (6) A dark, plain board is what lets realistic objects, slab letters and gold coins sit together; on a busy board this mix of manners would not hold. (7) A cheap host works: an eight-part cut-out with a wave is enough for an intro and a big-win cameo. (8) For AI art work: the figures, objects and landscapes here are the kind of picture an image model makes well (inference that they were made so); what needed a designer is the system around them: the plates, the lettering, the dial, the frame pieces and the colour code.

## Colour, measured

The game's own art (provider interface left out): mid-tone, saturated, warm and cool mixed, medium contrast, strong highlights · brightness 58% · saturation 45% · contrast 48% · warm 64% / cool 21% · brighter towards: top (75), top-right (35), right (11)

Palette: #f2d497 light orange 20%, #24222a grey 15%, #f6f7f6 white 15%, #d1a069 orange 6%, #c4cbd2 light blue 5%, #eb6a3b orange 4%, #94989a grey 2%, #040403 black 2%

| Art component | Units | Brightness | Saturation | Contrast | Warm / cool | Leading colours |
| --- | --- | --- | --- | --- | --- | --- |
| Backgrounds and environment | 2 | 57% | 47% | 44% | 71% / 27% | #f1d299 light orange 38%, #0d1825 black 12%, #cd9c6c orange 10% |
| Reel board | 2 | 32% | 34% | 20% | 62% / 9% | #221b20 grey 63%, #feffff light cyan 13%, #48fe3f green 7% |
| Symbols | 7 | 54% | 60% | 60% | 64% / 24% | #f7f8f1 light green 14%, #2b201e dark red 11%, #ef592e red 8% |
| Characters | 2 | 57% | 54% | 60% | 80% / 1% | #924630 red 19%, #f1f0ed white 18%, #481b1b dark red 12% |
| Logo and title | 2 | 54% | 40% | 94% | 90% / 10% | #b5bfc5 grey 21%, #0d0503 black 17%, #edf3f5 light cyan 13% |
| Win celebrations and banners | 3 | 62% | 34% | 56% | 50% / 17% | #f7f7f6 white 30%, #c9cdd0 grey 14%, #322830 grey 13% |
| Effects | 4 | 76% | 33% | 36% | 38% / 22% | #f9f9f9 white 38%, #fcdf72 gold 14%, #c15915 orange 7% |
| Game interface | 2 | 35% | 64% | 81% | 90% / 10% | #190504 black 27%, #590c07 dark red 14%, #900e0a red 11% |
| Typography | 3 | 49% | 78% | 90% | 100% / 0% | #f0c135 gold 36%, #1d0703 black 25%, #741a0a dark red 14% |
| Provider interface (shared) | 1 | 52% | 96% | 74% | 100% / 0% | #e48305 orange 50%, #b13a02 brown 17%, #fbd812 gold 17% |

## Backgrounds and environment

Full-screen scenes and the animated layers that sit on them.

### World map backdrop and the six landscapes behind the train

`backgrounds` · atlas · 9 parts · largest 2750×2479 · sheet `sheets/backgrounds.webp`

- **Role:** The full-screen backdrop of every state, and the 1097x340 scene strip behind the train and the jackpots, which changes with the feature in play.
- **Subject:** An antique world map with a compass rose on parchment, over a grey paper texture; and six landscape strips: sunset mountains with a pine valley (Normal), a misty river meadow with pines (Steam), a navy brick tunnel mouth (Tunnel), blue storm peaks under cloud (Storm), a pink and violet evening sky (Conductor) and a red-orange sunset sky (Special, the Hold & Win).
- **Style:** Two manners side by side: the map is flat vintage cartography in two tones; the landscapes are soft digital paintings in the manner of concept art. Inference: the landscapes have the look of an image model's work (smeared tree and rock detail, no drawn edges).
- **Rendering:** Map: flat fills with a thin darker coastline and a paper grain. Landscapes: painted gradients, soft brush detail, no outlines. The tunnel is the exception, drawn as tidy rounded bricks with a thin gold edge.
- **Colour:** Measured: parchment #f1d298 41%, tan #cd9c6b 11%, navy #1a3758 8%, dusty red #a5614b 8%, near-black #09121a 7%, red-orange #f46842 3%. Each feature owns a colour key: gold sunset, white-grey mist, navy, storm blue, pink-violet, red-orange.
- **Lighting:** The map is unlit. Each landscape has its own light: a low sun at the upper right of the Normal strip, flat fog light on Steam, none in the tunnel, overcast on Storm, a glow from below on the two skies.
- **Ambience:** A railway journey told by scenery: the same window shows a new stretch of country for each feature, over the map the line crosses.
- **Materials:** Parchment and ink; rock, snow, pine, mist, water, brick, cloud.
- **Variants:** Six strips of one size, one per state (Normal, Steam, Tunnel, Storm, Conductor, Special); one map (2750x2479), one paper texture (1369x1255) and a 29 px four-point sparkle (bgPatternBlink).
- **Motion:** Read from the files: Backgrounds and ProgressBackground are skin-switched rigs (skins normal, special, feature0 to feature3) with no animation of their own; BackgroundEffects adds rays (featureStart 0.52 s, specialRaysLoop 3.00 s). Seen in play: in the Hold & Win the map is tinted red-orange with two soft suns of light behind the board and the strip is the red sky. The four feature strips were not seen in play.
- **Construction:** The map is one large sprite laid over a tiling paper texture and tinted by the engine for the bonus (inference from the one map sprite and the red map on screen); the strip sits in a frame with gold filigree corners.
- **Notes:** The whole "world" of the game is 1097 px wide: most of the screen is the flat map, so six states cost six small strips rather than six full backgrounds.
- **Measured:** mid-tone, saturated, warm, medium contrast · brightness 60% · saturation 47% · contrast 39% · warm 77% / cool 21% · brighter towards: bottom-right (2), top (2), right (1)
- **Palette (measured):** #f1d298 light orange 41%, #cd9c6b orange 11%, #1a3758 dark blue 8%, #a5614b red 8%, #09121a black 7%, #7e3f38 red 4%

### Intro stage: five scenery panels and a round floor

`intro-stage` · atlas · 2 parts · largest 911×669 · sheet `sheets/intro-stage.webp`

- **Role:** The stage the conductor and the train stand on in the intro and in the opening sequence.
- **Subject:** Five slanted vertical panels, each a slice of one feature landscape (sunset peak, misty pines, brick tunnel, blue storm, pink sky), standing on an oval floor that mirrors the map in dark blue.
- **Style:** A showroom turntable: the features presented as a fan of posters. Same painted landscapes as the strips.
- **Rendering:** Painted panels with a soft reflection at their feet; the floor is a dark glossy ellipse with a pale map reflection.
- **Colour:** Measured: near-black blue #0e1728 28%, slate blue #3e455f 25%, parchment #fcd69b 12%, blue #438ee6 11%. The coolest piece of the game; it sets off the gold and wine-red train and conductor.
- **Lighting:** No light of its own beyond the panels' painted light and a sheen on the floor.
- **Ambience:** A reveal: "here is the journey", before any reel is seen.
- **Materials:** Printed panels, polished floor.
- **Variants:** One panel sprite (911x669) and one floor sprite (1009x237).
- **Motion:** Read from the file: GameSplash (33 bones, 41 slots) gameIntro 1.52 s and loop 3.33 s, carrying the train, its wheel blur, smoke and glints. Seen in play: after START the stage stays while the screen floods with pale yellow light and the train rolls in from the left.
- **Construction:** Two sprites under the GameSplash rig, with the train and the conductor placed on top.
- **Notes:** Seen on the intro and the opening only.
- **Measured:** mid-tone, saturated, warm and cool mixed, high contrast · brightness 40% · saturation 48% · contrast 72% · warm 31% / cool 69% · brighter towards: top-right (1), right (1)
- **Palette (measured):** #0e1728 black 28%, #3e455f blue 25%, #fcd69b light orange 12%, #438ee6 blue 11%, #b6bcbf grey 5%, #e9f0f3 light cyan 4%


## Reel board

The frame, the reel backing, dividers, win lines and what holds the symbols.

### Jackpot ladder: five plates

`jackpot-panel` · atlas · 11 parts · largest 240×91 · sheet `sheets/jackpot-panel.webp`

- **Role:** The five fixed jackpots shown above the reels beside the train.
- **Subject:** Five glossy plates with a stepped top edge, each with its name in chrome slab capitals and its value in gold numerals: GRAND black with a gold rim, MAXI red, MAJOR green, MINOR blue, MINI purple.
- **Style:** Enamel station signs: one shape in five colours.
- **Rendering:** Flat glossy gradient with two diagonal sheen bands, a thin bright rim; chrome lettering with a dark outline and drop shadow. Measured hard-edged.
- **Colour:** Measured: dark plum #401f33 22%, black #090708 15%, dark green #265314 9%, navy #0b3359 8%, magenta #7f1f89 6%, blue #135799 6%, green #3d8c21 5%. The five jackpot colours are used again on the Jackpot Coins and the jackpot win.
- **Lighting:** A sheen across each plate from the upper left.
- **Ambience:** A prize board: clear and orderly.
- **Materials:** Enamel or glass, chrome.
- **Variants:** Five plates (GRAND 240x91, the others 199x75), five name sprites and a thin gradient line. Values seen on screen: 500x, 100x, 50x, 25x, 15x.
- **Motion:** Read from the file: Jackpot (11 bones, skins jackpot0 to jackpot4) idle 1.60 s, win 0.95 s, winLoop 1.67 s, with white rays behind a winning plate. No jackpot was won in play.
- **Construction:** Plate and word are separate sprites; the value is set in a bitmap font over them.
- **Notes:** GRAND is larger and sits alone on top: size and position rank the prizes, colour names them.
- **Measured:** mid-tone, saturated, warm and cool mixed, medium contrast, hard-edged · brightness 30% · saturation 56% · contrast 58% · warm 48% / cool 35% · brighter towards: bottom-left (5)
- **Palette (measured):** #401f33 dark magenta 22%, #090708 black 15%, #265314 dark green 9%, #0b3359 dark blue 8%, #7f1f89 magenta 6%, #135799 blue 6%

### Reel board and gold frame

`reel-board` · atlas · 19 parts · largest 560×515 · sheet `sheets/reel-board.webp`

- **Role:** The 5x3 board that holds the symbols (5x5 during the Conductor feature, as the help text says).
- **Subject:** A charcoal panel with a fine diagonal weave, thin dark dividers, a gold rail frame with square corners, gold filigree at the sides and under the bottom edge, and a brighter gold divider on each side of the middle reel.
- **Style:** Art Deco railway-carriage trim: straight polished rails and scrollwork.
- **Rendering:** Gold drawn as a banded gradient rail with a hard highlight; the panel is a flat dark texture with a vignette.
- **Colour:** Measured: charcoal #231b21 69%, white #ffffff 15% and green #47ff3f 8% (the white glow squares and the green layout guides, which are not shown), grey-brown #453d3b 4%. On screen the board is charcoal and gold only.
- **Lighting:** The rails are lit from above; the panel is evenly dark so the symbols glow against it.
- **Ambience:** A dark velvet display case.
- **Materials:** Polished brass, woven dark fabric.
- **Variants:** One panel (560x515), frame pieces (corner, side, top, bottom, fades), two filigree ornaments, a divider, two white glow squares, a white win ring (cycleWinGlow) and the win-line pieces.
- **Motion:** Read from the files: SlotFrame and SlotBackgrounds each have expand and contract of 1.00 s (the 5x5 board of the Conductor feature, not seen in play); ReelEffect show 0.67 s. Seen in play: a reel is washed in white light as a Cash Train lands; in the Hold & Win every empty cell holds a small orange stud.
- **Construction:** A nine-slice style frame built from short rail pieces stretched by the rig, so one set of pieces serves 5x3 and 5x5.
- **Notes:** The gold dividers around the middle reel mark it as the Cash Train's reel.
- **Measured:** mid-tone, saturated, warm and cool mixed, low contrast, strong highlights · brightness 33% · saturation 30% · contrast 13% · warm 65% / cool 4% · brighter towards: right (1), top (1), bottom-left (1)
- **Palette (measured):** #231b21 grey 69%, #ffffff white 15%, #47ff3f green 8%, #453d3b grey 4%


## Symbols

Every reel symbol: its still picture and its animated skeleton.

### Help pictures of every symbol

`help-symbol-pictures` · atlas · 18 parts · largest 225×225 · sheet `sheets/help-symbol-pictures.webp`

- **Role:** One flat 225x225 picture per symbol for the shell's help pages.
- **Subject:** The Q, K, A, whistle, ticket, cap, suitcase, watch, Wild, Cash Train, Golden Coin, the empty stud and the five Jackpot Coins with their star rosettes, each composed as it looks on the reels; tile0 is an empty picture.
- **Style:** As the symbols.
- **Rendering:** Flattened composites of the atlas parts.
- **Colour:** Measured: dark red #8d0c09 13%, gold #f5c540 10%, green #1f6e09 9%, blue #0d4d98 8%: the game's symbol colours in one place.
- **Lighting:** From above.
- **Ambience:** A catalogue.
- **Materials:** As the symbols.
- **Variants:** Eighteen pictures (tile0 to tile17).
- **Motion:** Still.
- **Construction:** Served from the provider's asset store, one file each, apart from the game's atlas.
- **Notes:** The clearest single reference for the finished look of each symbol, and the only place the Jackpot Coins' star rosettes are shipped whole.
- **Measured:** mid-tone, vivid, warm and cool mixed, high contrast, hard-edged · brightness 45% · saturation 70% · contrast 66% · warm 65% / cool 26% · brighter towards: top (2), top-right (1), top-left (1)
- **Palette (measured):** #8d0c09 dark red 13%, #f5c540 orange 10%, #1f6e09 dark green 9%, #0d4d98 blue 8%, #230f0c black 7%, #f1dda7 light orange 5%

### Jackpot Coins

`symbols-jackpot-coins` · atlas · 14 parts · largest 247×202 · sheet `sheets/symbols-jackpot-coins.webp`

- **Role:** The five jackpot symbols, which land only in the Hold & Win (help text).
- **Subject:** A globe medallion in a copper ring with a name plate across it: MINI purple, MINOR blue, MAJOR green, MAXI red, GRAND black on gold, the names in chrome slab capitals. The help pictures add a rosette of one to five gold stars under each.
- **Style:** The jackpot plates turned into coins.
- **Rendering:** A white-and-grey globe disc that the engine tints per jackpot (inference: one silver base and one gold base are shipped, and five colours are seen); glossy plates and chrome words as on the ladder.
- **Colour:** Measured: dark plum #2c242b 25%, white #f8faf8 16%, red #891910 10%, grey #c6cacc 10%, gold #fbbc0a 10%, green #1c7c12 4%, purple #58285a 2%.
- **Lighting:** From above; a sheen on the plates.
- **Ambience:** Medals: rarer and more formal than the gold coins.
- **Materials:** Enamel, copper, gold.
- **Variants:** Two bases (silver TileJackpotBase and gold Tile17JackpotBase, 183x183), a ring (207x207), five plates (236x66), five words, a shadow.
- **Motion:** Read from the file: they are skins of TileCash (tile13 to tile17) and share its landing, lock and collect. In the Hold & Win played, a MAXI coin was caught passing through a turning reel (red plate, gold stars); none landed. Their look is taken from the help pictures and the Bonus Game splash.
- **Construction:** Base, ring, plate and word stacked under the shared coin rig; colour by tint.
- **Notes:** The star count (one for MINI to five for GRAND, on the help pictures) ranks them without reading.
- **Measured:** mid-tone, saturated, warm and cool mixed, high contrast, hard-edged, strong highlights · brightness 50% · saturation 46% · contrast 68% · warm 62% / cool 15% · brighter towards: top (3), top-right (3)
- **Palette (measured):** #2c242b grey 25%, #f8faf8 light green 16%, #891910 red 10%, #c6cacc grey 10%, #fbbc0a orange 10%, #8c8a86 grey 4%

### Picture symbols: whistle, ticket, conductor's cap, suitcase, pocket watch

`symbols-high` · atlas · 100 parts · largest 189×201 · sheet `sheets/symbols-high.webp`

- **Role:** The five higher-paying symbols (tile4 to tile8), the conductor's belongings.
- **Subject:** A steel whistle, a blue TICKET with white scrollwork, a green peaked cap with a CONDUCTOR band, a red leather suitcase with brass corners and a gold pocket watch with an open lid.
- **Style:** Glossy realistic object illustration, close to stock 3D icons; more realistic than the conductor himself.
- **Rendering:** Smooth shading with crisp speculars and no outline. Each has a 19-frame neon outline that traces its silhouette.
- **Colour:** Measured: near-white #f2f7f0 25% and red #f4513f 18%, blue #7fcff9 11% and #4e8cf0 7%, green #4ffa4b 5% are mostly the outline frames; the objects are steel grey, ticket blue, cap green, suitcase red #6d0b08 and watch gold. One colour per object, repeating the letters' blue, green and red.
- **Lighting:** Top light with strong highlights on metal and leather.
- **Ambience:** A conductor's kit laid out on dark cloth.
- **Materials:** Steel, printed card, felt and patent leather, leather and brass, gold and enamel.
- **Variants:** Five objects, 147x93 to 176x192, each with 19 outline frames in its own colour (pale blue, blue, green, red, orange).
- **Motion:** Read from the files: TileContainer win 0.58 s plays the outline sequence around the object. Seen in play as stills: the symbols land stacked (three watches on a reel).
- **Construction:** One sprite each plus a traced-outline sequence, so no symbol has parts or a rig of its own.
- **Notes:** The outline sequences are 95 of this unit's 100 sprites: the win animation is paid for in frames, not in rigging.
- **Measured:** bright, saturated, warm and cool mixed, medium contrast, glow or soft effect, strong highlights · brightness 64% · saturation 49% · contrast 50% · warm 51% / cool 42% · brighter towards: top-left (2), top (1), top-right (1)
- **Palette (measured):** #f2f7f0 light green 25%, #f4513f red 18%, #7fcff9 blue 11%, #4e8cf0 blue 7%, #6d0b08 dark red 7%, #f4d2b4 light orange 6%

### Low symbols: Q, K, A

`symbols-letters` · atlas · 7 parts · largest 121×117 · sheet `sheets/symbols-letters.webp`

- **Role:** The three low-paying symbols (tile1 to tile3).
- **Subject:** A blue Q, a green K and a red A in a heavy slab serif with a thin gold rim; each has a white outline copy for its win.
- **Style:** Poster slab capitals, the same family as the logo.
- **Rendering:** Glossy gradient fill with a diagonal sheen, a bevelled gold edge and a soft shadow.
- **Colour:** Measured: green #1f7201 24%, blue #0c4b97 23%, red #9b0705 18%, white #fffffd 15% (the outlines), copper #c2773c 8%. One hue per letter, and the same blue, green and red as the MINOR, MAJOR and MAXI plates.
- **Lighting:** A sheen from the upper left.
- **Ambience:** Plain and secondary.
- **Materials:** Enamel with a gilt edge.
- **Variants:** Three letters about 110 to 123 px wide, each with a white outline sprite (the Q has two).
- **Motion:** Read from the file: TileContainer (5 bones, a skin per symbol tile1 to tile8) win 0.58 s; the outline sprite is laid over the letter for the win. No letter win was caught in a frame.
- **Construction:** One sprite and one outline each on a shared rig.
- **Notes:** Only three letters: with five picture symbols the set is eight pay symbols.
- **Measured:** mid-tone, vivid, warm and cool mixed, medium contrast, strong highlights · brightness 41% · saturation 76% · contrast 46% · warm 34% / cool 39% · brighter towards: top-right (2)
- **Palette (measured):** #1f7201 dark green 24%, #0c4b97 blue 23%, #9b0705 red 18%, #fffffd light gold 15%, #c2773c orange 8%, #190201 black 4%

### Cash Train symbol (the collector)

`symbol-cash-train` · atlas · 22 parts · largest 208×208 · sheet `sheets/symbol-cash-train.webp`

- **Role:** The collector symbol of the middle reel: it collects every Golden Coin and Jackpot Coin on the board and stays locked in the Hold & Win.
- **Subject:** The locomotive bursting out of a round gold frame with a fiery orange-red centre; a collected sum is written across its lower part.
- **Style:** The scene's engine made into a medallion.
- **Rendering:** The rendered engine over a soft painted fire disc inside a bevelled gold ring; curved white glints sweep the ring.
- **Colour:** Measured: gold #f8bf0f 18%, orange #e18222 17%, cream #fefbf0 13%, wine #984231 13%, dark wine #44242d 13%.
- **Lighting:** The disc glows from inside; the engine keeps its upper-left light.
- **Ambience:** The hero piece of the board: hot and heavy.
- **Materials:** Gold, fire, lacquered steel.
- **Variants:** Plate 208x208, frame 208x208, engine 175x189, a flat 129 px copy (tileCollector) used as the piece that flies to the progress dial, 18 glint frames.
- **Motion:** Read from the file: TileCollector (14 bones, 18 slots) onLand 0.52 s, collect 0.50 s, win 1.35 s, loop 1.00 s, and a sum track. Seen in play: it lands on the bottom of the middle reel showing 5, a pale smoke trail runs from it to the counter, and in the Hold & Win its sum grows (5, 24, 36 and on) as coins are collected.
- **Construction:** Three stacked sprites (fire disc, ring, engine) with glints and shared halo and ray sprites.
- **Notes:** The engine breaks the ring's edge, which makes it read larger than a coin of the same cell.
- **Measured:** mid-tone, vivid, warm, high contrast, hard-edged, strong highlights · brightness 57% · saturation 66% · contrast 66% · warm 84% / cool 3% · brighter towards: top-left (1)
- **Palette (measured):** #f8bf0f gold 18%, #e18222 orange 17%, #fefbf0 light gold 13%, #984231 red 13%, #44242d dark red 13%, #fbe098 light orange 6%

### Golden Coin and the empty cell

`symbols-golden-coin` · atlas · 20 parts · largest 219×202 · sheet `sheets/symbols-golden-coin.webp`

- **Role:** The cash symbol (values 1x to 10x the stake) and the stud that marks an empty cell in the Hold & Win.
- **Subject:** A thick gold coin embossed with a faint world map, with its value in black numerals; a small orange enamel stud; a soft round shadow.
- **Style:** Glossy game-token illustration.
- **Rendering:** Radial gold gradient with a bevelled double rim and a diagonal sheen; 17 white glint frames turn around the face.
- **Colour:** Measured: gold #f6cc40 40%, cream #fffdf8 37% (glints), deep gold #bb6b13 12%.
- **Lighting:** From the upper left, with a moving sheen.
- **Ambience:** Bright and plentiful: the board fills with gold.
- **Materials:** Gold; enamel for the stud.
- **Variants:** One coin (207x207), one stud (55x56), a shadow, 17 glint frames. Values seen: 1, 2, 5, 7, 10.
- **Motion:** Read from the file: TileCash (28 bones, 26 slots, skins tile11 and tile13 to tile17) onLand 0.55 s, lock 0.83 s, collect 0.87 s, loop 2.00 s, with a sum track. Seen in play: coins land flat, tip and spin edge-on as they are collected (the 30-frame coin of the effects), and a coin flies up to the heap.
- **Construction:** One coin sprite under a rig shared with the Jackpot Coins; the value is a bitmap font.
- **Notes:** The world map on the coin ties it to the backdrop.
- **Measured:** bright, saturated, warm and cool mixed, medium contrast, strong highlights · brightness 80% · saturation 49% · contrast 34% · warm 63% / cool 0%
- **Palette (measured):** #f6cc40 gold 40%, #fffdf8 light orange 37%, #bb6b13 orange 12%, #dc9a3a orange 3%, #f9e291 light gold 3%, #7d2f07 brown 2%

### Wild: the gold star

`symbol-wild` · atlas · 23 parts · largest 165×143 · sheet `sheets/symbol-wild.webp`

- **Role:** The Wild, which only lands when the Steam feature triggers (help text).
- **Subject:** A faceted gold five-point star, the star of the logo, with WILD in chrome slab capitals across it.
- **Style:** As the logo: gold bevel and chrome lettering.
- **Rendering:** Hard faceted gradient on the star; chrome word with a dark outline; a 21-frame orange neon line traces the star.
- **Colour:** Measured: orange #f95b24 43%, cream #fdedc7 24%, light orange #fbad62 20% (the outline frames dominate); the star itself is gold and the word silver.
- **Lighting:** From above.
- **Ambience:** A sheriff's or railway badge.
- **Materials:** Gold, chrome.
- **Variants:** One star (157x147), one word (211x57), 21 outline frames (named tile6Highlight but used by the Wild rig).
- **Motion:** Read from the file: TileWild (10 bones, 13 slots) win 0.67 s. Not seen in play: the Steam feature was not unlocked. Its look is taken from the help picture.
- **Construction:** Star and word are separate sprites on a rig.
- **Notes:** The same star serves the logo, the Wild, the jackpot rosettes and the total win.
- **Measured:** bright, vivid, warm, medium contrast, glow or soft effect, strong highlights · brightness 64% · saturation 61% · contrast 58% · warm 100% / cool 0%
- **Palette (measured):** #f95b24 orange 43%, #fdedc7 light orange 24%, #fbad62 orange 20%, #b6babe grey 4%, #ea9a25 orange 3%, #120402 black 2%


## Characters

Mascots and full-figure character art, as skeletons and as painted poses.

### The Cash Train on its pile of gold

`train` · atlas · 25 parts · largest 390×401 · sheet `sheets/train.webp`

- **Role:** The scene collector above the reels: the locomotive that stands behind the logo, on a heap of coins that grows as Golden Coins land.
- **Subject:** A steam locomotive seen three-quarter from the front: wine-red boiler and cab with gold bands, a gold smokebox door embossed with three stars, gold cowcatcher, lamps, pistons and wheels; a heap of gold coins; blurred gold wheels; a black ground shadow.
- **Style:** Toy-like 3D illustration, polished and rounded, in the same wine and gold as the conductor.
- **Rendering:** Smooth rendered shading, strong white speculars on the gold, no outline. The highlights are a separate 19-frame white glint pass over the engine's edges.
- **Colour:** Measured: white #f1f0ed 30% (the glint frames), gold #f2c34a 19%, brown gold #7f4913 18%, deep gold #c58119 11%, wine #4c191d 4%.
- **Lighting:** Light from the upper left on the engine; the lamps are drawn lit.
- **Ambience:** Wealth on rails: a show engine, not a working one.
- **Materials:** Lacquered steel, polished brass and gold, coin.
- **Variants:** One locomotive (390x401), one coin heap (325x145) repeated to build the pile, two wheel-blur sprites (111x200), a 46 px coin, a shadow, and 19 glint frames.
- **Motion:** Read from the file: SceneCollector (57 bones, 62 slots) loop 1.42 s, activate 0.82 s, collect 0.33 s, progress 1.67 s, with showCharacter and hideCharacter tracks. Seen in play: the engine idles with white steam at the funnel; each Golden Coin sends a coin up to it and the heap of gold rises around the logo until it fills the strip; in the Hold & Win it stands on the full heap. In the opening it rolls in large from the left, and on the way into the Hold & Win it crosses the darkened screen large, in mist with blue lightning.
- **Construction:** One painted engine on a large rig: the wheels are blur sprites, the glint is a frame sequence, steam is the shared smoke sprites and the heap is one sprite placed many times.
- **Notes:** The same engine picture is used three times: here, inside the Cash Train symbol (tile10Train, 175x189) and in the transition into the bonus.
- **Measured:** bright, saturated, warm and cool mixed, medium contrast, strong highlights · brightness 66% · saturation 47% · contrast 56% · warm 69% / cool 2% · brighter towards: top-left (1), bottom-left (1)
- **Palette (measured):** #f1f0ed white 30%, #f2c34a orange 19%, #7f4913 brown 18%, #c58119 orange 11%, #c1c0be grey 6%, #fbe39d light orange 5%

### The conductor

`conductor` · atlas · 8 parts · largest 399×414 · sheet `sheets/conductor.webp`

- **Role:** The game's mascot: he greets the player on the intro and waves during the opening sequence.
- **Subject:** A short, stout conductor with a big brown moustache, round pink nose and blue eyes, in a wine-red uniform with a gold waistcoat, gold bow tie, gold peaked cap, gold gloves and gold shoes, one hand on his hip and the other raised in a wave.
- **Style:** Animated-feature 3D caricature: large head, small body, rounded forms. Inference: a rendered or image-model figure cut into parts, not a hand-drawn one.
- **Rendering:** Smooth 3D shading with soft speculars on the gold and a light rim; no outline. Measured hard-edged, high contrast.
- **Colour:** Measured: wine red #924335 33%, gold #cd993f 22%, dark wine #431721 17%, skin pink #de9683 10%, ochre #ae7033 7%. Two colours only, wine and gold, the same pair as the train.
- **Lighting:** Soft light from the upper front; gold parts carry bright top highlights.
- **Ambience:** A jovial host: welcoming and a little comic.
- **Materials:** Wool cloth, polished gold fabric and metal, skin, hair.
- **Variants:** One pose. Eight parts: body 399x414, head 218x236, waving arm 150x198, moustache, mouth, nose, one sclera and one iris.
- **Motion:** Read from the file: Character (18 bones, 10 slots) gameIntro 1.50 s and loop 1.67 s. Seen in play: he stands waving on the intro and in the opening light. On the reels screen the train takes his place; he came back for the SUPER WIN at the end of the Hold & Win, rising waving out of the coin heap above the win plate. The Conductor feature, which is named after him, was not reached.
- **Construction:** A cut-out rig of eight sprites: the body is one piece, and only the head, the arm and the face parts move. One eye is shipped and, as inference, mirrored for the other.
- **Notes:** A cheap character: one painted figure and seven small parts give a living host for the intro.
- **Measured:** mid-tone, vivid, warm, high contrast, hard-edged · brightness 44% · saturation 63% · contrast 66% · warm 96% / cool 0% · brighter towards: top-right (2), top-left (1), top (1)
- **Palette (measured):** #924335 red 33%, #cd993f orange 22%, #431721 dark red 17%, #de9683 red 10%, #ae7033 orange 7%, #eed4a2 light orange 6%


## Logo and title

The game's own wordmark.

### Logo, flat copy for the help pages

`help-logo` · atlas · 1 parts · largest 552×120 · sheet `sheets/help-logo.webp`

- **Role:** The logo as one picture at the top of the shell's help panel.
- **Subject:** The same wordmark as the logo unit, composed and flattened.
- **Style:** As the logo.
- **Rendering:** As the logo.
- **Colour:** Measured: silver #bbc5cc 22%, near-black #0f0704 15%, white-blue #ecf1f3 12%, brown #78421e 10%, gold #ebc456 9%, orange #cf8045 9%.
- **Lighting:** From above.
- **Ambience:** As the logo.
- **Materials:** Chrome, gold.
- **Variants:** One picture, 552x120.
- **Motion:** Still.
- **Construction:** One flattened sprite served from the provider's asset store, apart from the game's atlas.
- **Notes:** Seen on the first help page.
- **Measured:** mid-tone, saturated, warm, high contrast · brightness 54% · saturation 40% · contrast 96% · warm 95% / cool 5% · brighter towards: top (1)
- **Palette (measured):** #bbc5cc light blue 22%, #0f0704 black 15%, #ecf1f3 light cyan 12%, #8c8983 grey 10%, #78421e brown 10%, #ebc456 orange 9%

### Logo: MAINLINE RICHES HOLD & WIN

`logo` · atlas · 8 parts · largest 765×90 · sheet `sheets/logo.webp`

- **Role:** The game's wordmark, large on the intro and small above the reels.
- **Subject:** MAINLINE RICHES in chrome-white slab capitals with the A replaced by a gold five-point star, over HOLD & WIN in orange-gold, between two thin silver rules.
- **Style:** Western railway poster lettering: a heavy slab serif with a blue-grey chrome gradient.
- **Rendering:** Chrome with a horizon line through each letter, a dark brown outline and a drop shadow; the star is a faceted bevelled gold.
- **Colour:** Measured: silver grey #b5bec5 21%, near-black #0c0503 17%, white-blue #eef3f5 14%, brown #6d3c18 10%, gold #f0be43 9%, orange #d17a3c 8%.
- **Lighting:** Lit from above (chrome horizon, bright top facets on the star).
- **Ambience:** A nameplate on an engine.
- **Materials:** Chrome, gold.
- **Variants:** Two sizes, each in parts: big (765x90 and 459x69 words, a 117 px star, a rule) and small (497x58, 298x44, a 76 px star, a rule).
- **Motion:** Read from the file: Logo (8 bones, skins logoBig and logoSmall) idle 2.33 s and loopSplash 2.33 s. In stills the logo sits half buried in the coin heap.
- **Construction:** Words, star and rules are separate sprites so the star can move alone; the M and the rest of the first word are one sprite with a gap for the star.
- **Notes:** The star in place of the A is the one custom idea; it returns as the Wild.
- **Measured:** mid-tone, saturated, warm, high contrast, strong highlights · brightness 54% · saturation 40% · contrast 94% · warm 88% / cool 12% · brighter towards: top (6)
- **Palette (measured):** #b5bec5 grey 21%, #0c0503 black 17%, #eef3f5 light cyan 14%, #6d3c18 brown 10%, #7a7971 grey 9%, #f0be43 orange 9%


## Win celebrations and banners

Big-win tiers, feature intro and outro banners, prize bursts.

### Bonus Game splash and feature announcements

`feature-splashes` · atlas · 12 parts · largest 1100×175 · sheet `sheets/feature-splashes.webp`

- **Role:** The Hold & Win splash and the words that announce each train feature.
- **Subject:** A tall red sunset panel with gold filigree corners; BONUS GAME and CASH TRAINS COLLECT CASH PRIZES in white slab capitals; the feature names STEAM, TUNNEL, STORM and CONDUCTOR and four lines "… FEATURE CAN TRIGGER".
- **Style:** Poster titles in the logo's face.
- **Rendering:** White-silver slab capitals with a red-orange lower edge and shadow; the panel is the painted red sky.
- **Colour:** Measured: white #f9fafa 42%, grey #c1c5c9 18%, dusty red #993e47 14%, red-orange #f16242 14%.
- **Lighting:** The panel glows from its lower centre.
- **Ambience:** A curtain-up.
- **Materials:** Painted sky, chrome lettering.
- **Variants:** Panel 293x427 (stretched), a corner 120x121, ten word pictures about 1100 px wide.
- **Motion:** Read from the files: HoldAndWinSplash (15 bones) show 0.98 s; FeatureUnlockedSplash show 2.80 s. Seen in play: the Bonus Game splash, with the five jackpot medallions around the Cash Train, gold coins falling and the shell's START button; then white smoke and coins sweep the board. The feature announcements were not seen.
- **Construction:** Localised word pictures (en-GB) over a stretched panel; the medallions and the train are the symbol art.
- **Notes:** The splash teaches the rule in one line and shows every prize.
- **Measured:** bright, muted, warm and cool mixed, medium contrast, strong highlights · brightness 70% · saturation 21% · contrast 52% · warm 29% / cool 21% · brighter towards: top (4), bottom-right (1)
- **Palette (measured):** #f9fafa white 42%, #c1c5c9 grey 18%, #993e47 red 14%, #f16242 red 14%, #485055 grey 4%, #898c8f grey 3%

### Win tiers and TOTAL WIN

`win-tiers` · atlas · 7 parts · largest 997×439 · sheet `sheets/win-tiers.webp`

- **Role:** The big-win headings and the end-of-bonus total.
- **Subject:** BIG WIN, SUPER WIN, MEGA WIN and TOTAL WIN in silver slab capitals with a gold lower edge; a long heap of gold coins; a fan of white rays; a large faceted gold star.
- **Style:** The logo's lettering, used as headings.
- **Rendering:** Chrome-white gradient with a gold underside and a dark outline; coins as a painted heap; rays as soft white streaks.
- **Colour:** Measured: gold #eab63e 31%, cream #fbf9f3 22%, grey #a69f92 16%. The words are silver and gold for every tier; the tier's colour comes from the engine: the SUPER WIN seen was washed green, with a green band, green rays and green gems. Inference from the red and purple gems shipped: the other tiers are tinted in those colours.
- **Lighting:** From above.
- **Ambience:** A payout in bullion.
- **Materials:** Chrome, gold coin.
- **Variants:** Three tier words (486 to 670 px wide), TOTAL WIN (1100x114), coins 878x154, rays 997x439, star 384x357.
- **Motion:** Read from the files: WinBig (21 bones, skins label1 to label3) showLabel 1.08 s, sumShow 0.92 s; WinTotal (23 bones, 34 slots) show 0.93 s; WinNormal sumShow 0.83 s. Seen in play: the Hold & Win ended in a SUPER WIN of 55.00: the word over a dark plate with a gold rim holding the sum in large gold numerals, a coin heap along the plate's top, the conductor behind it, the whole board tinted green, gold coins and green gems falling, and green rays at the end of the count. BIG WIN, MEGA WIN and TOTAL WIN were not seen.
- **Construction:** Words are separate pictures so they can be translated; the plate behind the sum is borrowed from the jackpot win.
- **Notes:** The sum plate and the coin heap are shared with the jackpot win and the total win.
- **Measured:** bright, saturated, warm, high contrast, strong highlights · brightness 70% · saturation 45% · contrast 69% · warm 91% / cool 0% · brighter towards: top (5)
- **Palette (measured):** #eab63e orange 31%, #fbf9f3 light orange 22%, #a69f92 grey 16%, #d3cbb8 light orange 5%, #f9e27c gold 4%, #080402 black 3%

### Jackpot win medallion

`jackpot-win` · atlas · 16 parts · largest 593×591 · sheet `sheets/jackpot-win.webp`

- **Role:** The screen shown when a jackpot is collected.
- **Subject:** A large globe medallion (white map on a tinted disc) in a copper-gold ring, CONGRATS! above, a wide plate with the jackpot's name in chrome capitals across it and a pale plate for the sum; five plate colours as on the ladder.
- **Style:** The Jackpot Coin enlarged to a trophy.
- **Rendering:** White base art tinted per jackpot (inference: the disc and map are shipped white); glossy plates; chrome words.
- **Colour:** Measured: white #f5f6f6 28%, dark plum #302630 19%, grey #c9cfd3 16%, red #8b1d12 9%, orange #e28d1f 5%, blue #165d8f 5%, green #1d7c13 4%, purple #58285a 2%.
- **Lighting:** From above, with halo and rays behind.
- **Ambience:** A medal ceremony.
- **Materials:** Enamel, gold, chrome.
- **Variants:** Ring 593x591, disc 496x494, map 385x389, five name plates (about 674x188), five words, CONGRATS! (1020x158), a sum plate.
- **Motion:** Read from the file: WinJackpot (37 bones, 34 slots, skins jackpot0 to jackpot4) show 0.92 s, sumUpdate 0.42 s, with a multiplier track; WinJackpotEffects loop 2.00 s. No jackpot was won in the play captured.
- **Construction:** One white medallion and five plate and word sets under one skin-switched rig.
- **Notes:** Read from files only.
- **Measured:** mid-tone, saturated, warm and cool mixed, medium contrast, hard-edged, strong highlights · brightness 58% · saturation 36% · contrast 54% · warm 47% / cool 19% · brighter towards: top (4), top-right (3)
- **Palette (measured):** #f5f6f6 white 28%, #302630 grey 19%, #c9cfd3 grey 16%, #8b1d12 red 9%, #e28d1f orange 5%, #165d8f blue 5%


## Effects

Frame sequences, glows, particles and transitions.

### Light, rays and sparkles

`light-and-particles` · atlas · 21 parts · largest 582×578 · sheet `sheets/light-and-particles.webp`

- **Role:** Shared white light sprites tinted and scaled by the engine.
- **Subject:** A halo ring, round glows, two ray bursts, a shock ring, a four-point glint, spark fields, a small gold star and a few helper textures (noise, displacement).
- **Style:** Standard effect stock.
- **Rendering:** White on clear with soft falloff. Measured: soft-edge share 0.527.
- **Colour:** Measured: white #fcfcfc 65%, greys. Colour comes from tint at run time.
- **Lighting:** They are the light.
- **Ambience:** Shine and emphasis.
- **Materials:** Light.
- **Variants:** 21 sprites, the largest 582x578.
- **Motion:** Seen in play: two large soft suns of light behind the board in the Hold & Win, sparkles on the win sum, a white wash on a reel when a Cash Train lands, glints on coins.
- **Construction:** Single sprites used by many rigs (whiteGlow is named in 17 of the 45 skeletons).
- **Notes:** Most are the provider's usual light kit; nothing here is specific to trains.
- **Measured:** bright, muted, neutral, medium contrast, strong highlights · brightness 78% · saturation 0% · contrast 26% · warm 0% / cool 0%
- **Palette (measured):** #fcfcfc white 65%, #494949 grey 18%, #868686 grey 5%, #cacaca grey 5%, #0e0e0e black 5%

### Lightning (the Storm feature)

`lightning` · atlas · 87 parts · largest 188×184 · sheet `sheets/lightning.webp`

- **Role:** Electric effects for the Storm feature's multipliers.
- **Subject:** White-blue forked bolts, a straight bolt with a glow copy, an impact burst, and a thin cyan line that runs round a cell.
- **Style:** Hand-animated cartoon electricity.
- **Rendering:** White cores with a pale blue glow, drawn frame by frame. Measured glow or soft effect.
- **Colour:** Measured: pale blue #ecf6fb 53%, light blue #9cc0ee 35%, cyan #2ab8f9 4%. The only cool effect of the game.
- **Lighting:** Self-lit.
- **Ambience:** A sudden cold flash in a warm game.
- **Materials:** Electricity.
- **Variants:** Five sequences: bolts 16 frames, hit 27, straight bolt 12 with an 11-frame glow, cell outline 21.
- **Motion:** Read from the files: FeatureMultiplier activate 0.85 s, loop 1.33 s; FeatureMultiplierBackplate activate 0.82 s. SlotTransition (show 2.05 s) also uses the bolts with the train and mist. Seen in play only in the transition into the Hold & Win, where blue-white bolts flicker in the mist around the train. The Storm feature itself was not unlocked.
- **Construction:** Frame sequences on small rigs; the bolt sequence is split over both atlas pages.
- **Notes:** The game's one cool accent, kept for the storm and the bonus transition.
- **Measured:** bright, muted, cool, medium contrast, glow or soft effect, strong highlights · brightness 85% · saturation 20% · contrast 28% · warm 2% / cool 90% · brighter towards: top-right (1)
- **Palette (measured):** #ecf6fb light blue 53%, #9cc0ee light blue 35%, #bcbcbc grey 5%, #2ab8f9 cyan 4%

### Coin and gem showers

`coins-and-diamonds` · atlas · 120 parts · largest 129×129 · sheet `sheets/coins-and-diamonds.webp`

- **Role:** Particles for wins: a turning gold coin and three cut gems.
- **Subject:** A gold coin with the world map turning through a full spin; a faceted round-cut gem in green, red and purple, tumbling.
- **Style:** Rendered 3D turnarounds.
- **Rendering:** Crisp rendered frames with real facets and speculars. Measured hard-edged.
- **Colour:** Measured: gold #fdcb52 20%, pale gold #f6ef9e 16%, deep orange #c15a16 16%, purple #881ec8 8%, green #8bc82b 8%. The gem colours match MAJOR, MAXI and MINI.
- **Lighting:** Fixed studio light as the object turns.
- **Ambience:** Riches raining.
- **Materials:** Gold, cut gemstone.
- **Variants:** Four sequences of 30 frames; coin up to 129x129, gems about 90x75.
- **Motion:** Read from the files: ParticleCoin loop 0.50 s, the three ParticleDiamond rigs loop 1.00 s. Seen in play: coins fall across the Bonus Game splash and burst from the board. Green gems fell with gold coins through the SUPER WIN. Inference from that and the WinBigEffects skins label1 to label3: each big win tier has its gem colour; the red and purple gems were not seen.
- **Construction:** Frame sequences played by one-slot rigs and emitted as particles.
- **Notes:** The 120 frames are the largest group in the atlas by count.
- **Measured:** bright, vivid, warm and cool mixed, medium contrast, hard-edged, strong highlights · brightness 65% · saturation 66% · contrast 54% · warm 66% / cool 25% · brighter towards: top (18), top-right (17), right (8)
- **Palette (measured):** #fdcb52 orange 20%, #f6ef9e light gold 16%, #c15a16 orange 16%, #881ec8 purple 8%, #8bc82b green 8%, #f48731 orange 7%

### Steam, smoke and fire ring

`fire-and-smoke` · atlas · 27 parts · largest 360×456 · sheet `sheets/fire-and-smoke.webp`

- **Role:** The engine's steam, the smoke trails and bursts, and a ring of fire for the progress dial.
- **Subject:** Billowing white smoke clouds, a long mist band, a 13-frame ring of orange flame and a 10-frame white burst that breaks into sparks.
- **Style:** Painted soft clouds; cartoon flame.
- **Rendering:** Soft-edged white sprites for tinting; the fire ring has yellow cores and orange edges. Measured glow or soft effect.
- **Colour:** Measured: off-white #f9f6f0 67%, yellow #feec75 19%, orange #fca851 6%, deep orange #f04a06 3%.
- **Lighting:** Self-lit fire; smoke takes the engine's tint.
- **Ambience:** A working engine: steam everywhere.
- **Materials:** Steam, smoke, flame.
- **Variants:** Smoke 360x456 and 191x193, puff 148x113, mist 335x100, fire ring 13 frames, burst 10 frames.
- **Motion:** Seen in play: white steam rises from the funnel all the time; grey mist banks fill the darkened screen around the train on the way into the Hold & Win and a white cloud then clears from the board; a pale smoke trail runs from a landed symbol to the counter. The fire ring belongs to the progress dial (read from ProgressBar and SceneCollector) and was not seen.
- **Construction:** Single sprites emitted as particles, and two short frame sequences.
- **Notes:** Steam is the game's transition material, where other games use fire or light.
- **Measured:** bright, muted, warm, low contrast, glow or soft effect, strong highlights · brightness 90% · saturation 21% · contrast 16% · warm 75% / cool 0%
- **Palette (measured):** #f9f6f0 light orange 67%, #feec75 gold 19%, #fca851 orange 6%, #9a9a9a grey 3%, #f04a06 orange 3%


## Game interface

Buttons, counters and panels drawn for this game.

### Train Progress: the unlock dial and four feature lamps

`train-progress` · atlas · 17 parts · largest 172×173 · sheet `sheets/train-progress.webp`

- **Role:** The meter at the upper right that counts down spins to the next unlocked feature (10, 25, 50 and 100 spins, help text).
- **Subject:** A round red dial in a gold ring with tick marks and a gold needle, a black plate under it reading SPINS TO UNLOCK, and four small red lamps with an icon each: steam cloud, tunnel arch, storm cloud with lightning, and chevrons for the Conductor. Words for later states: MAX and GOOD LUCK! between stars.
- **Style:** A locomotive pressure gauge.
- **Rendering:** Deep red radial gradient under a bevelled gold ring; icons as flat cream (active) or dark red (inactive) silhouettes; lettering in the chrome slab of the logo, MAX in black with a red and gold edge.
- **Colour:** Measured: near-black #150504 27%, dark red #830301 18%, grey #353433 9%, cream #f7f8f1 9%, copper #c37a1b 7%.
- **Lighting:** A highlight on the ring from the upper right.
- **Ambience:** Anticipation on a slow fuse: the dial is always in view.
- **Materials:** Enamel, brass, glass.
- **Variants:** Dial 172x173, plate 239x73, needle, lamp plate 62x66, eight icons (four active, four inactive), three word pictures, a filigree corner (118x120) for the strip's frame.
- **Motion:** Read from the files: ProgressBar (22 bones) progress 1.67 s, activate 1.40 s, with a fire ring and sparks; ProgressBarFeature activate 0.85 s, loopActive 1.33 s. Seen in play: the dial read 10, then 9 and 8 with all four lamps dark. No feature was unlocked in the play captured.
- **Construction:** Dial, needle, plate and lamps are separate sprites; the count is a bitmap font.
- **Notes:** A saved meter (help text: kept between sessions) is the game's long-term hook, and it is drawn as part of the engine.
- **Measured:** mid-tone, saturated, warm, high contrast, hard-edged, strong highlights · brightness 36% · saturation 59% · contrast 80% · warm 86% / cool 14% · brighter towards: top-right (2), top-left (1)
- **Palette (measured):** #150504 black 27%, #830301 dark red 18%, #353433 grey 9%, #f7f8f1 light green 9%, #c37a1b orange 7%, #490803 dark red 6%

### Hold & Win respin counter

`spin-counter` · atlas · 4 parts · largest 173×173 · sheet `sheets/spin-counter.webp`

- **Role:** The 1 2 3 counter that takes the dial's place during the Hold & Win.
- **Subject:** A round wine-red plate in a gold ring, divided by two gold bars into three fields, with the numerals 1, 2 and 3 in black with a cream and gold edge.
- **Style:** The same gauge as the progress dial.
- **Rendering:** Radial red gradient, bevelled gold ring, numerals in a fat Western face.
- **Colour:** Measured: dark wine #370b08 42%, red-brown #89311e 22%, copper #c57619 15%, gold #ecb823 6%, cream #fbeda7 6%.
- **Lighting:** From the upper left.
- **Ambience:** A countdown.
- **Materials:** Enamel and brass.
- **Variants:** One plate (173x173) and three numerals.
- **Motion:** Read from the file: SpinCounter (15 bones) show 1.17 s, reset0 to reset2 0.73 to 1.32 s, regress 0.17 s. Seen in play: it shows 1 2 3 at the upper right and a white smoke trail shoots from a landed coin to it when the respins reset.
- **Construction:** A plate and three numeral sprites lit in turn.
- **Notes:** It replaces the progress dial in the same place, so the layout does not change between base game and bonus.
- **Measured:** mid-tone, vivid, warm, high contrast, hard-edged · brightness 33% · saturation 79% · contrast 83% · warm 100% / cool 0% · brighter towards: top-right (1)
- **Palette (measured):** #370b08 dark red 42%, #89311e red 22%, #c57619 orange 15%, #ecb823 orange 6%, #fbeda7 light gold 6%, #f4d669 gold 5%


## Typography

Embedded fonts and lettering.

### Numerals: Ultra, gold with a red extrusion

`UltraRegularGold` · atlas · 15 parts · largest 143×185 · sheet `sheets/UltraRegularGold.webp`

- **Role:** A bitmap numeral font of the provider's shared font store (digits, x, +, comma, hyphen, full stop).
- **Subject:** Fat slab numerals in bright gold with a horizontal sheen band and a dark red lower extrusion.
- **Style:** Western poster numerals, matching the logo's slab.
- **Rendering:** Banded gold gradient, hard dark red outline and extrusion. Measured hard-edged, high contrast.
- **Colour:** Measured: gold #f0c232 45%, near-black #230703 22%, pale gold #f3ef70 15%, dark red #7c210f 13%.
- **Lighting:** From the top (measured on all 15 glyphs).
- **Ambience:** Loud: prize money.
- **Materials:** Gold.
- **Variants:** 15 glyphs up to 143x185, the largest of the three fonts.
- **Motion:** Still glyphs. Seen in play: the sum of the SUPER WIN is set in it. Inference from colour and shape: the jackpot values (500x and the others) too.
- **Construction:** A packed glyph page with a descriptor.
- **Notes:** Which font sets which number is an inference from comparing glyphs with screens.
- **Measured:** mid-tone, vivid, warm, high contrast, hard-edged, strong highlights · brightness 55% · saturation 78% · contrast 91% · warm 100% / cool 0% · brighter towards: top (15)
- **Palette (measured):** #f0c232 gold 45%, #230703 black 22%, #f3ef70 gold 15%, #7c210f dark red 13%, #f9f7b5 light gold 2%

### Numerals: Ultra, red with a gold edge

`UltraGoldRed` · atlas · 15 parts · largest 52×66 · sheet `sheets/UltraGoldRed.webp`

- **Role:** A small bitmap numeral font of the shared store.
- **Subject:** The same fat numerals in red with a gold outline.
- **Style:** As above.
- **Rendering:** Flat red fill with a gold rim and a dark edge.
- **Colour:** Measured: red #b70e16 35%, gold #f3c839 32%, dark red #7b1106 16%, light gold #fcd76c 10%.
- **Lighting:** None measured.
- **Ambience:** A marker.
- **Materials:** Enamel.
- **Variants:** 15 glyphs up to 52x66.
- **Motion:** Still glyphs. Where it is used was not established from the screens captured.
- **Construction:** A packed glyph page with a descriptor.
- **Notes:** Its use is open.
- **Measured:** mid-tone, vivid, warm, high contrast, hard-edged · brightness 46% · saturation 85% · contrast 75% · warm 100% / cool 0%
- **Palette (measured):** #b70e16 red 35%, #f3c839 gold 32%, #7b1106 dark red 16%, #fcd76c orange 10%

### Numerals: Ultra, black with a gold edge

`UltraBlackBrown` · atlas · 15 parts · largest 91×95 · sheet `sheets/UltraBlackBrown.webp`

- **Role:** A bitmap numeral font of the shared store.
- **Subject:** The same fat numerals in black with a cream-gold rim and a dark red outer edge.
- **Style:** As above.
- **Rendering:** Flat black fill, bevelled gold rim.
- **Colour:** Measured: near-black #100502 39%, gold #eabe61 21%, dark red #631505 20%, pale gold #fbe897 10%.
- **Lighting:** From the top (measured on 12 glyphs).
- **Ambience:** A stamped value.
- **Materials:** Enamel and gilt.
- **Variants:** 15 glyphs up to 91x95.
- **Motion:** Still glyphs. Inference from the screens: it sets the value on every Golden Coin and the sum on the Cash Train.
- **Construction:** A packed glyph page with a descriptor.
- **Notes:** Black on gold is the one place the game uses dark numerals, so a coin's value reads against the gold.
- **Measured:** mid-tone, vivid, warm, high contrast, hard-edged · brightness 33% · saturation 75% · contrast 90% · warm 100% / cool 0% · brighter towards: top (12)
- **Palette (measured):** #100502 black 39%, #eabe61 orange 21%, #631505 dark red 20%, #fbe897 light gold 10%, #b5783e orange 5%, #7a481d brown 4%


## Provider interface (shared)

The provider's common controls, lobby and promotion art, the same in all its games. Not this game's art direction.

- `buyChances2x`: 1 parts

## Typography

Typefaces embedded in the bundles (specimen: `sheets/_fonts.webp`): Poppins (Bold); Poppins (Regular); Poppins (SemiBold).

## How this was made, and its limits

- The demo was opened in a browser at 1280×720 and every art file it loaded was kept (capture.mjs). No session key was stored.
- The files were read as the images the game loaded, split where a sprite sheet description was found (extract.py): 644 components cut from 48 textures, upright and unscaled.
- The art is at the size this client shipped it. Atlases carry a resize percentage (many are 50 to 69% of the source art), so the studio's working files are larger than what is here.
- Only the layout this viewport loaded was captured. A phone in portrait may load other backgrounds and sizes.
- Skeleton pictures are frames of the skeleton's own animations, drawn from the shipped parts (render_spine.py): bones, constraints, mesh deformation, clipping, colour and draw order are applied. Path constraints and two-colour tint are not, so a few effects can sit slightly off.
- Measures (palette, brightness, saturation, contrast, warm and cool, where the light sits) come from the pixels with fixed thresholds (measure.py), so two runs can be compared. Style, mood and technique are a reading by eye.
- The real game screens come from play of the same demo (the Game-GDDs capture of the same day, where one exists); they are the reference for how a character or a scene looks, and the skeleton frames are the reference for what it is built from.
- The blueprint of the whole package, piece by piece, is Art-package.md and art-package.json in the run folder.
- This is a competitor's art, kept for study inside the studio. It is a reference for direction and production method, not material to reuse.
