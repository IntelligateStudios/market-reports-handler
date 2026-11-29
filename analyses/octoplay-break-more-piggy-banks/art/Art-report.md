# Break More Piggy Banks: art report

octoplay · run `2026-11-27-1521-octoplay-break-more-piggy-banks` · captured 2026-11-27

Source: the provider's free-play demo, https://lobby-api.octoplay.com/platform/public/launch/break-more-piggy-banks

**Extracted:** 736 named components from 33 textures in 33 atlases; 48 Spine skeletons; 21 frame sequences (442 frames); 3 fonts. Grouped into 25 units of art.

What is **measured** is computed from the pixels by `measure.py`. What is **read** is the analyst's reading of the sheets, with inference marked.

## Art direction (read)

A rich pig's country estate in lavender, pink and gold: a rose-marble reel board in a thin gold frame on a garden path, five smiling piggy banks above the reels waiting to crack, five quilted jackpot plates at the left, and a red velvet salon kept for the top-hatted Collector and the Hold & Win.

**Style.** Bright 3D-look cartoon in the manner of a family animation film. One caricature pig in a tailcoat and top hat owns the game; around him everything is a polished, plump, toy-like object. One motif brands everything: the pig's snout, on the royals, the coin's back, the frame's crest, the cushions, the cane and the statues.

**Rendering.** Smooth airbrushed volumes with hard cut edges for every object (soft edge: backdrops 0.013, reel board 0.055, Wild 0.057, piggy banks 0.068, jackpot plates 0.072, high symbols 0.094, the Collector 0.113), quilted leaf-pattern fills inside letters, plates and counters, and soft white light for every effect (bursts 0.886, glows 0.949). Lettering is flat two-tone with a thick outline.

**Colour.** Lavender purple, rose pink and grass green as the ground, gold as the money, and saturated enamel colours for whatever must be told apart. Measured over the art files: pale rose #dbb3a7 11% (the board and the path), near-black #18130f 9%, dark red #561c16 9% (the salon), near-white #f6f3ed 8% (effect sprites and haze), sky blue #77b1ea 5%, grey #33373d 5%, purple #7e56b9 3%, cyan #79e5fc 2%. The board is light (rose #dfaca3, brightness 0.69) under dark, saturated symbols. One five-colour scale (gold, red, green, violet, magenta) ranks the jackpot plates and rings the Jackpot Coins; the royals use a similar set. Money is purple here: banknotes, hat band and lavender share it.

**Lighting.** High afternoon sun in the garden, from the upper right, with pink-lit clouds and a pale bloom where the board sits; objects are lit from the top or upper right with warm core shadows and white glints. The salon reverses it: a dark red room lit from its tall glass doors, with yellow shafts across the floor.

**Ambience.** Carefree old money with a wink: a country house, a gramophone, cocktails with diamonds for ice, and piggy banks that keep smiling while they crack. Day in the garden for the base game; the plush salon for the intro and the Hold & Win.

**Shape language.** Round and fat throughout: piggy banks, coins, snouts, the shell sofa, the hills, inflated letters. The counter-shapes are the shield-like jackpot plates and the arched doors. Frames are thin with Art Nouveau scrolls at the corners and a snout crest on the top rail.

**Materials.** Polished gold, glazed ceramic, cut glass and gems, quilted satin, velvet, leather, wool cloth, brass, weathered stone, marble, lavender and grass.

**Typography and lettering.** Four voices. The logo: fat cartoon capitals, one colour per word (magenta, black, green) on a gold-framed wooden board. Jackpot names: black slab capitals with a gold rim. Feature captions and WILD: rounded yellow capitals with a dark violet outline. Win tiers: flared two-tone capitals in blue, magenta and yellow. Numbers are the provider's bitmap fonts: Ultra, black with a gold rim on coins, plates and win amounts and cream with a wine outline; and Korolev Blaze, cream with a gold edge. The low symbols are quilted inflated letters with a snout. Small interface text is the shell's Poppins (Regular, SemiBold, Bold).

**Motion.** All rigged motion is Spine: 48 skeletons in one bundle file, 47 in version 4.2.43 and one (Foregrounds) in 4.1.24. The largest are the Collector (144 bones, with loops named for the intro, the reel, the collect and each win tier), the intro's hall of doors (100), the backdrop effects (48, with a 50 s airship loop), the piggy bank (40 bones and 18 skins) and the big-win and total-win scenes (38 each). Beside them 21 frame sequences (442 frames): 172 frames of white glints that run over symbols and frames, 90 of a banknote and two diamonds turning, 83 of white bursts and reel anticipation, 67 of birds, a butterfly and sparkle on the mansion, 30 of the snout coin turning. Seen in play: reels of quilted letters and framed objects on the rose board; Golden Coins landing on edge and turning to show a number, then throwing a large turning snout coin up at the piggy bank over their reel; Wild money bags in stacks with gold win lines; the middle piggy bank flashing white and changing from blue with x2 to pink with x3. At spin 80 a bank burst in a yellow flash and left a heap of coins and diamonds; BONUS GAME came up over a shrunken board; the Collector stepped in front of the reels fanning purple banknotes and threw them up, the garden changed to the salon, and the Hold & Win ran with him reel-high on reel 1, pink lozenges in the empty cells, coins landing and sending snout coins up, a three-window SPINS counter lighting red, and his sum growing at his feet. The total (19.00) left him for the middle of the board and BIG WIN followed, with the Collector raising a glass in an arched gold window. No skeleton frame is shown in this report, because the project's renderer is written for Spine 3.7.

**Variants and themes.** Two scenes: the garden as one tall picture, the salon as a left part with a patch for the right side; rigs carry skins normal and special. Each piggy bank exists in 18 paintings (six stages of cracking in three looks: gold, blue-violet for x2, pink for x3) with six shards per look. One character, with spare parts for a big-win pose and two pairs of glasses. Five jackpot plates from one shape in five colours, in two sizes; four Jackpot Coin faces from one coin. Landscape and portrait cuts for logo, counter, lettering and positions (only landscape at 1280x720 was captured).

**How it is built.** Two packed 4096 px atlas pages hold 658 sprites, 442 of them animation frames, with five localised lettering files (en-GB), three loose textures and one skeleton bundle. The garden backdrop is a single 2750x2510 painting that covers landscape and portrait; the salon is 1375x2510 plus a 677x958 patch. The Collector and the high symbols are layered cut-outs on bones; coins are face, back and edge pictures flipped by a rig; the piggy bank is repainted per stage and broken into pre-cut shards. Every glint and burst is a white sprite or sequence tinted in the game. Paytable pictures, the one-line logo, the numeral fonts and the interface come from the provider's shared services.

**Consistency.** High. Gold scrollwork, the snout motif, the quilted fill and the same top-lit airbrushed finish run from the backdrop to the counter. Seams: the win-tier lettering and the yellow captions are flatter and more generic than the painted world; the white birds are plain silhouettes; and the Collector is drawn with more grit (cigar, heavy jaw, half-closed eyes) than the toy-like piggy banks beside him.

**What to take from it.** (1) Put the mechanic on screen as an object with a face. Five piggy banks over five reels say, without a word, which reel is close and what a coin does; the multiplier is not a number on a meter but a change of the bank's whole look (gold, blue with sunglasses for x2, pink for x3). (2) Paint anticipation, not only results. One piggy bank is painted 18 times (six stages of cracks in three looks) although, as the rules state, the cracks do not change the odds. It is the kind of work image generation does well: one object, many controlled states. (3) A pale board is possible, twice. This game's rose marble (#dfaca3) and its sibling's cream both carry dark, saturated symbols cleanly and set the series apart from dark-cabinet slots. High symbols bring their own coloured tile; low symbols float. (4) Give each high symbol a ground that contrasts with its object (blue glass on purple, gold on blue, purple on green, gold on orange) and let the object break the frame: four symbols read at a glance from one frame design. (5) Theme the royals with one detail. A snout worked into 10, J, Q, K and A, plus an 18-frame white glint each, makes the cheapest symbols belong to the game. (6) One character can carry a game if he is built once at reel height: the Collector's 144-bone rig is the full-reel symbol, the intro figure and, by its animation names, the big-win presenter. (7) One tall backdrop instead of two: the garden is a single 2750x2510 painting, so landscape and portrait are crops of the same picture. (8) A sequel can keep the skeleton and change the skin. Against Break The Diamond Piggy (run 2026-11-27-0958): 535 of this game's 658 atlas sprite names are also in that game's atlas and 42 of its 48 skeleton names in its bundle; the royals and the piggy-bank drawings are reused (the banks recoloured blue and pink for x2 and x3), as are, by name, the coin, the particles and the win titles. New here: the place (estate instead of cruise ship), the palette (lavender and rose instead of white and pool blue), one character instead of two, the high symbols, the Wild, the jackpot plates and the reel frame. Dropped: the unlock ladder and the second bonus (48 skeletons against 64, 5 lettering files against 13).

## Colour, measured

The game's own art (provider interface left out): mid-tone, saturated, warm and cool mixed, high contrast, hard-edged · brightness 49% · saturation 54% · contrast 71% · warm 57% / cool 33% · brighter towards: top (102), top-right (43), top-left (27)

Palette: #dbb3a7 light red 11%, #18130f black 9%, #561c16 dark red 9%, #f6f3ed light orange 8%, #77b1ea blue 5%, #33373d grey 5%, #7e56b9 purple 3%, #79e5fc cyan 2%

| Art component | Units | Brightness | Saturation | Contrast | Warm / cool | Leading colours |
| --- | --- | --- | --- | --- | --- | --- |
| Backgrounds and environment | 3 | 47% | 51% | 78% | 48% / 43% | #321813 dark red 19%, #d7bdb6 light red 13%, #7f2a21 red 8% |
| Reel board | 1 | 69% | 37% | 26% | 90% / 2% | #dfaca3 light red 72%, #b6774a orange 13%, #2afe01 green 5% |
| Symbols | 6 | 51% | 72% | 61% | 62% / 24% | #893509 brown 16%, #f2c00e gold 15%, #fdfcfb light orange 10% |
| Characters | 1 | 36% | 49% | 59% | 75% / 20% | #2a1f27 dark magenta 31%, #7e2620 red 20%, #d28f6b orange 13% |
| Logo and title | 2 | 48% | 69% | 60% | 68% / 14% | #8c6849 orange 24%, #75bf1d green 21%, #c49938 orange 15% |
| Win celebrations and banners | 2 | 43% | 75% | 70% | 64% / 30% | #f8d00f gold 17%, #4b2a32 dark red 13%, #976325 brown 10% |
| Effects | 3 | 78% | 26% | 23% | 7% / 33% | #fffeff light purple 55%, #cbbcf7 light purple 12%, #844eb8 purple 12% |
| Game interface | 3 | 50% | 70% | 70% | 75% / 20% | #e8b315 orange 13%, #713613 brown 13%, #f3dc58 gold 8% |
| Typography | 2 | 50% | 51% | 93% | 100% / 0% | #0c0302 black 33%, #fdf6c7 light gold 31%, #f4e385 gold 10% |
| Provider interface (shared) | 2 | 52% | 96% | 74% | 100% / 0% | #e48305 orange 50%, #b13a02 brown 17%, #fbd812 gold 17% |

## Backgrounds and environment

Full-screen scenes and the animated layers that sit on them.

### The two scenes: lavender garden and red salon

`backgrounds` · atlas · 9 parts · largest 2750×2510 · sheet `sheets/backgrounds.webp`

- **Role:** Backdrops of the base game (bgNormal) and of the Hold & Win and the intro (bgSpecialL with its patch for the right side), with the loose props that sit on them: a pig-shaped airship, two heaps of coins, a stack of purple banknotes and pink diamonds.
- **Subject:** By day, a stone path winding up between lavender hills to a red-brick mansion with a turquoise roof, flanked by stone statues of pigs in top hats blowing brass trumpets, with a gramophone, a park bench and a round table of pink cocktails in the foreground. Indoors, a red salon: velvet curtains with gold tassels, tall arched gold-framed glass doors with sunlight pouring in, an orange shell-shaped sofa with a snout cushion, coins spilled on a polished floor, a chandelier and the same trumpet statue.
- **Style:** Painted cartoon scenery in the manner of an animated family film: rounded hills, toy-like architecture, everything clean and plump. The pig is in every prop (statues, cushion, airship).
- **Rendering:** Digital painting with soft gradients inside hard, clear silhouettes (soft edge 0.013 over the unit). The garden is brushier (grass tufts, lavender dabs, cloud edges); the salon is smoother, with airbrushed velvet and glassy floor reflections.
- **Colour:** Measured over the unit: dark red-brown #321813 20%, pale rose #d7bdb6 13%, red #802a21 8%, sky blue #76b2ea 8%, grey-green #313c3a 7%, orange #cf863f 7%, cyan #73e6fc 4%; warm 0.47 against cool 0.44. Read: the garden is lavender purple, grass green and sky blue with a pale pink-grey path; the salon is red, orange and gold. The two scenes are near-complementary.
- **Lighting:** The garden is in full afternoon sun from the upper right, with pink-lit clouds and a pale bloom on the path where the board sits. The salon is lit from the doors: warm yellow shafts fall across the floor and rim the sofa, and the corners fall to dark red.
- **Ambience:** Old-money country estate, cheerful outside and plush inside. The day garden is calm; the salon feels like the room where the money is kept.
- **Materials:** Lavender, grass, flagstone, weathered stone, brass, brick and painted metal roof outside; velvet, gilded wood, glass, leather, polished stone floor and gold coins inside.
- **Variants:** Two scenes, each with rig skins named normal and special. The salon ships as its left part (1375x2510) plus a patch for the right side (677x958) that adds a gramophone, a framed pig portrait and a view of the airship; that the rest of the right side is the left part mirrored is inference. The garden is one whole picture (2750x2510), not mirrored. Portrait placements exist in the rigs; only landscape was captured.
- **Motion:** Not seen as a drawn rig (Spine 4.2.43). From the skeleton files: Backgrounds has landscape and portrait placements; BackgroundEffects (48 bones) has a loop of 11.67 s and a separate airship loop of 50 s (zepelinLoop). In play the garden was still apart from drifting petals, birds and sparkle; when the Hold & Win began it changed to the salon behind a fall of banknotes.
- **Construction:** The garden is a single painted picture taller than the screen (2750x2510 for a 1280x720 view), so one file serves landscape and portrait. Props that move or overlap the board (airship, coin heaps, banknotes, diamonds) are separate cut-outs.
- **Notes:** The right-side patch has a small corner of leftover edge pixels at its lower left, which the game covers. In the Hold & Win the salon showed its sofas with snout cushions, banknotes and pink diamonds at both lower corners and coin heaps along the floor.
- **Measured:** mid-tone, saturated, warm and cool mixed, high contrast, hard-edged · brightness 46% · saturation 51% · contrast 78% · warm 47% / cool 44% · brighter towards: top (3), top-right (2), bottom-left (1)
- **Palette (measured):** #321813 dark red 20%, #d7bdb6 light red 13%, #802a21 red 8%, #76b2ea blue 8%, #313c3a grey 7%, #cf863f orange 7%

### Intro: the gilded double door

`intro-doors` · atlas · 2 parts · largest 539×1099 · sheet `sheets/intro-doors.webp`

- **Role:** The door that the intro screen and (by the rig's name, GameSplash) the opening transition are built on: one arched glass leaf with the garden seen through it, and its gold frame seen edge-on.
- **Subject:** A tall arched door leaf of glass in a gold and violet frame; through it the lavender path and the mansion. The second picture is the same frame in steep perspective.
- **Style:** The same painted cartoon scenery as the backdrops, with Art Nouveau curves in the glazing bars.
- **Rendering:** Smooth painted gradients, hard outer edge (soft edge 0.12), a pale sheen over the glass.
- **Colour:** Measured: orange-brown #ad7034 14%, dark plum #492e3f 14%, pale gold #e7c596 12%, gold #eeba33 12%, lavender #996aae 11%, pale sky #e7ece9 7%.
- **Lighting:** Backlit: the garden behind the glass is the light source, and the frame catches it on its inner edges.
- **Ambience:** An invitation: the estate seen from inside the house before the game begins.
- **Materials:** Gilded wood or brass, glass.
- **Variants:** One leaf and one edge view; the intro screen shows several leaves at different angles, so the rig reuses and skews them (read from the intro screenshot).
- **Motion:** From the skeleton file: GameSplash has 100 bones and 92 slots, with landscape and portrait animations of 4.5 s and a hide of 1.67 s for each. Seen in play: the intro holds with the doors open; after START it flashes gold, the figure and the plates leave an empty hall of doors, and the hall dissolves into the garden while the piggy banks arrive in bursts of gold sparkle.
- **Construction:** Two pictures give a hall of doors: the rig places the leaf and its edge view several times. The view through the glass is painted into the leaf, not a window onto the real backdrop.
- **Notes:** The intro also uses the Collector's parts, the piggy banks and the jackpot plates from their own units.
- **Measured:** mid-tone, saturated, warm and cool mixed, high contrast, hard-edged · brightness 54% · saturation 51% · contrast 74% · warm 69% / cool 23% · brighter towards: right (1), top-right (1)
- **Palette (measured):** #ad7034 orange 14%, #492e3f dark magenta 14%, #e7c596 orange 12%, #eeba33 orange 12%, #996aae purple 11%, #75593b brown 8%

### Life in the garden: birds, butterflies, petals, sparkle

`scene-life` · atlas · 73 parts · largest 93×135 · sheet `sheets/scene-life.webp`

- **Role:** Small moving things over the backdrop: two birds, a butterfly, six petals and a 40-frame sparkle on the mansion.
- **Subject:** White silhouettes of a bird in flight (two wing cycles) and of a butterfly; six single petals in lavender, violet, pink and yellow; a cloud of white-blue glitter.
- **Style:** Minimal: flat white shapes meant to be tinted and seen small, beside painted petals.
- **Rendering:** Birds and butterflies are flat with clean edges; the sparkle is soft dots (soft edge 0.69 over the unit); petals are tiny paintings with a light and a dark side.
- **Colour:** Measured: near-white #f2fcfe 70%, cyan #8ad2ef 22%, pale cyan #bae5f7 6%. Petals, which are too small to weigh in the measure, are lavender, violet, pink and yellow as read.
- **Lighting:** None on the silhouettes; the petals are lit from above.
- **Ambience:** A breeze: they keep the still garden from looking like a poster.
- **Materials:** Not applicable to the silhouettes; petals as soft matte petals.
- **Variants:** Bird 1 (11 frames), bird 2 (10 frames), butterfly (6 frames), sparkle (40 frames), six petal stills.
- **Motion:** Frame sequences: ParticleBird1 x11, ParticleBird2 x10, butterflyParticleNormal x6 (wings from open to edge-on), bgBuildingMagicEffect x40 (glitter rising and thinning). They ride on small particle rigs (ParticleBird1, ParticleBird2, ParticleButterfly: 1 to 2 bones each, as the files state).
- **Construction:** Drawn frames for what bones cannot do (a wing beat, a glitter cloud); tint and path are set in the game.
- **Notes:** Same approach as Break The Diamond Piggy: the building sparkle has the same name there, and the birds the same frame counts under names spelt with a small p (particleBird1, particleBird2); not compared pixel for pixel. The butterfly is new in this game.
- **Measured:** bright, muted, warm and cool mixed, low contrast, glow or soft effect, strong highlights · brightness 92% · saturation 15% · contrast 7% · warm 1% / cool 57%
- **Palette (measured):** #f2fcfe light cyan 70%, #8ad2ef cyan 22%, #bae5f7 light cyan 6%


## Reel board

The frame, the reel backing, dividers, win lines and what holds the symbols.

### Reel board: pink marble in a thin gold frame

`reel-board` · atlas · 10 parts · largest 988×593 · sheet `sheets/reel-board.webp`

- **Role:** The 5x3 board, its frame, the cell highlight and the win line.
- **Subject:** A pale pink marbled panel divided into fifteen cells by thin lines; a gold top rail with a central snout crest and scrolls; plain thin gold rails for the sides and bottom; a short gold bar and end cap for win lines.
- **Style:** Light and restrained: the board is a pale stage, and the only ornament is the crest of the top rail.
- **Rendering:** Flat marbling with faint veining and no shading; the rails are polished gold with a hard edge (soft edge 0.055).
- **Colour:** Measured: pale rose #dfaca3 72%, orange-brown #b6774a 13%, brown #703d0f 3% (the green #2afe01 and white are the engine's guide square and highlight, not art). Brightness 0.69: a light board.
- **Lighting:** Even on the panel; the rails carry a top highlight.
- **Ambience:** Powder-pink and gold: a jewellery-box or boudoir feel rather than a cabinet.
- **Materials:** Pink marble or plaster, polished gold.
- **Variants:** One board; side rails are named Normal, and the slot background rig has normal and special skins, so the Hold & Win may tint or swap them (inference from names).
- **Motion:** From the skeleton files: SlotFrame has an idle of 1.72 s; ReelEffect and SpinEffect each have one show animation (0.67 s and 1.25 s). Seen in play: reels fall with a slight blur and stop left to right.
- **Construction:** One panel picture plus four rails; the win line is a 16x25 strip stretched between end caps. The green tileGuide and the white squares are layout and tint helpers.
- **Notes:** Break The Diamond Piggy uses a cream board in the same thin gold frame; here it is rose.
- **Measured:** bright, saturated, warm, medium contrast, hard-edged · brightness 69% · saturation 37% · contrast 26% · warm 90% / cool 2% · brighter towards: top (1), top-left (1), top-right (1)
- **Palette (measured):** #dfaca3 light red 72%, #b6774a orange 13%, #2afe01 green 5%, #ffffff light green 5%, #703d0f brown 3%


## Symbols

Every reel symbol: its still picture and its animated skeleton.

### Symbols as the paytable shows them

`help-symbol-pictures` · atlas · 14 parts · largest 225×225 · sheet `sheets/help-symbol-pictures.webp`

- **Role:** The fourteen flattened symbol pictures (225x225) that the provider's asset service gives the help pages.
- **Subject:** 10, J, Q, K, A; cocktail, cane, top hat, scales; the Wild money bag; the Golden Coin; the Collector as a head-and-shoulders portrait in a gold frame; the Jackpot Coin; the small gem marker.
- **Style:** As the symbols in the game, composed and flattened.
- **Rendering:** Hard-edged (soft edge 0.048), high contrast (0.73).
- **Colour:** Measured: gold #f3c313 14%, brown #73260a 12%, orange #ca8116 11%, red-brown #a4430f 8%, dark purple #3c1e62 6%, pale gold #f9ea7e 6%, purple #a125cb 4%.
- **Lighting:** From above (6 of 9 measured parts).
- **Ambience:** As in the game.
- **Materials:** As in the game.
- **Variants:** Fourteen pictures, tile1 to tile14.
- **Motion:** None: stills.
- **Construction:** Pre-composed pictures kept outside the game's atlas, so the help pages and the lobby need no rig. The Collector's picture is a crop of the reel-high figure, the only place he appears as a square tile.
- **Notes:** These are the best single pictures of each assembled symbol in the run, since no skeleton frame is drawn.
- **Measured:** mid-tone, vivid, warm, high contrast, hard-edged · brightness 47% · saturation 76% · contrast 73% · warm 71% / cool 25% · brighter towards: top (6), top-right (2), top-left (1)
- **Palette (measured):** #f3c313 gold 14%, #73260a brown 12%, #ca8116 orange 11%, #a4430f brown 8%, #3c1e62 dark purple 6%, #f9ea7e gold 6%

### Golden Coin: the Cash Prize

`symbol-golden-coin` · atlas · 24 parts · largest 380×378 · sheet `sheets/symbol-golden-coin.webp`

- **Role:** The Cash Prize symbol (1x to 10x, as the rules state), which throws a coin up at the piggy bank above its reel.
- **Subject:** A plain polished gold coin with a raised rim, its back stamped with a pig's snout, an edge-on disc for the turn, a small flying coin and white flashes.
- **Style:** Simple and bright: a coin as an icon, without a tile.
- **Rendering:** Smooth gold gradient with a streaked sheen and a hard rim; the flashes are soft white (soft edge 0.40 over the unit).
- **Colour:** Measured (white 55% is the flash and mask sprites): gold #f6bf06 26%, brown-gold #a65c06 13%, orange #d88f08 4%.
- **Lighting:** Lit from above with a broad sheen across the face.
- **Ambience:** Reward.
- **Materials:** Gold.
- **Variants:** Face, back and side of one coin; the value is set in the Ultra numerals (see font-ultra).
- **Motion:** From the skeleton file TileCash (12 bones): onLand 0.42 s, loop 2 s, collect 0.87 s. An 18-frame glint (tile11CoinHighlight) crosses the face. Seen in play: the coin lands on its edge, turns to show its value in black and gold numerals, and a large coin stamped with the snout rises from it, turning, to the piggy bank above the reel.
- **Construction:** Three flat pictures flipped by the rig make a turning coin; a white circle is the mask for the glint.
- **Notes:** The same three-picture coin as the sibling's Golden Coin, by name and by look; not compared pixel for pixel.
- **Measured:** bright, saturated, warm and cool mixed, medium contrast, strong highlights · brightness 82% · saturation 44% · contrast 26% · warm 45% / cool 0% · brighter towards: top (1)
- **Palette (measured):** #fffdfa light orange 55%, #f6bf06 gold 26%, #a65c06 brown 13%, #d88f08 orange 4%

### Jackpot Coin and the empty marker

`symbol-jackpot-coin` · atlas · 12 parts · largest 238×209 · sheet `sheets/symbol-jackpot-coin.webp`

- **Role:** The Jackpot Coin of the Hold & Win, which reveals one of four jackpot names, and a small gem marker (tile 14).
- **Subject:** A coin of black and iridescent blue-pink rings round a faceted gem, with JACKPOT in yellow capitals on its back; four gold faces ringed in magenta (Mini), violet (Minor), green (Major) and red (Maxi); the four names in black slab capitals rimmed in gold; a spin-blurred copy of the back; and a small pale pink lozenge in a thin frame.
- **Style:** The plain coin dressed up: holographic rings mark it as the special one.
- **Rendering:** Hard-edged polished metal (soft edge 0.078) with painted iridescence; the blur frame is a smeared copy.
- **Colour:** Measured: gold-orange #ebad05 28%, brown #9e5007 11%, black #090608 9%, with red #dc0502, green #276f01 and the violet and magenta rings in small shares. The ring colours repeat the jackpot plates' colours.
- **Lighting:** Lit from above (8 of 9 parts).
- **Ambience:** Mystery, then a named prize.
- **Materials:** Gold, black enamel, holographic foil, cut gem.
- **Variants:** One back, four faces, four name labels plus the JACKPOT label; the Grand has no coin (it is won by breaking all five piggy banks, as the game's description states).
- **Motion:** From the skeleton file TileMystery (18 bones, skins jackpot0 to jackpot3): onLand 0.42 s, loop 2 s, activate 2.17 s. Seen in play once, landing back-up in the Hold & Win with JACKPOT across its rings; its face was not caught. The blur picture says the coin spins fast before it shows its face (inference).
- **Construction:** One coin shape recoloured by a ring; names are separate lettering pictures laid over the face.
- **Notes:** Tile 14 is the Hold & Win's Empty symbol: in the played bonus every cell without a coin held this lozenge.
- **Measured:** mid-tone, vivid, warm and cool mixed, high contrast, hard-edged · brightness 46% · saturation 77% · contrast 75% · warm 66% / cool 29% · brighter towards: top (8), top-right (1)
- **Palette (measured):** #ebad05 orange 28%, #9e5007 brown 11%, #090608 black 9%, #fee916 gold 3%, #6f0705 dark red 3%, #dc0502 red 2%

### Wild: the money bag

`symbol-wild` · atlas · 26 parts · largest 190×190 · sheet `sheets/symbol-wild.webp`

- **Role:** The Wild symbol, which lands stacked.
- **Subject:** An open brown leather doctor's bag with a gold clasp and a snout medallion, gold coins spilling from it, on a dark red and purple ground with two bursts of light, in the gold frame, with WILD in yellow capitals outlined in dark violet across the bottom.
- **Style:** The same polished cartoon object style as the high symbols, darker and richer.
- **Rendering:** Airbrushed leather with a glossy highlight, hard edges (soft edge 0.057), flat two-tone lettering.
- **Colour:** Measured: dark red #470b0c 35%, red-brown #9a2c0a 12%, orange #cb761b 12%, gold #f2c616 11% and #f8de63 9%, dark purple #320343 8%. The warmest and darkest tile on the board (brightness 0.36, warm 0.85).
- **Lighting:** Lit from above; the ground has its own fiery glow behind the bag.
- **Ambience:** Loot.
- **Materials:** Leather, gold, coins.
- **Variants:** One symbol.
- **Motion:** From the skeleton file TileWild (23 bones): onLand 0.42 s, loop and loopWins 1.33 s, win 0.6 s. An 18-frame glint (tileWildHighlight) runs across the lettering. In play the Wilds stood in stacks of two and three and showed gold win lines over them.
- **Construction:** Frame, ground, bag in three parts (body, back flap, handle), the coins, the snout medallion and the lettering as separate pictures on one rig.
- **Notes:** The sibling's Wild is a blue diamond, its one cold symbol; here blue is not reserved for the Wild.
- **Measured:** mid-tone, vivid, warm, high contrast, hard-edged · brightness 36% · saturation 86% · contrast 66% · warm 85% / cool 10% · brighter towards: top (3), top-right (1)
- **Palette (measured):** #470b0c dark red 35%, #9a2c0a red 12%, #cb761b orange 12%, #f2c616 gold 11%, #f8de63 gold 9%, #320343 dark purple 8%

### Low symbols: 10, J, Q, K, A with a snout

`symbols-royals` · atlas · 95 parts · largest 150×132 · sheet `sheets/symbols-royals.webp`

- **Role:** The five low-paying symbols and the white glint that runs over each.
- **Subject:** Inflated capitals, each with a pig's snout worked into the letter (the 0 of the 10 is a snout; J, Q, K and A carry one as a serif or a foot): 10 in blue, J in green, Q in magenta, K in red-orange, A in yellow-gold. They float on the board with no tile.
- **Style:** Balloon lettering with a gold rim, the game's own motif added to a standard set.
- **Rendering:** A quilted fabric pattern inside each letter, a thick polished gold rim and a soft inner shadow; the glint frames are soft white streaks (soft edge 0.36 over the unit, most of it the glints).
- **Colour:** Measured (white 39% is the glint frames): brown #9d5218 13%, gold-orange #eab23c 11%, pale gold #fbec83 10%, magenta #e310dc 4%, red-orange #f5420e 4%. Read: one saturated colour per letter in a five-step scale, all in the same gold setting.
- **Lighting:** Lit from above with a white glint at the upper left of each rim.
- **Ambience:** Cheerful and soft; the letters look like padded cushions.
- **Materials:** Quilted satin or enamel, polished gold.
- **Variants:** Five letters, one picture each (80x147 to 150x132).
- **Motion:** Frame sequences juniorHighlightX, J, Q, K and A, 18 frames each: a white sheen in the shape of the letter sweeping across it. From the skeleton file TileContainerJuniors: onLand 0.42 s and win 0.6 s, with one skin per letter. In play the letters dropped in and settled with a small bounce.
- **Construction:** One flat picture per letter on a five-bone rig shared by all five through skins; the glint is a separate white sequence masked to the letter's shape.
- **Notes:** The five letters have the same names, sizes (150x132, 80x147, 112x154, 110x146, 108x139) and look as Break The Diamond Piggy's royals: the series reuses them. The files are not identical byte for byte (each game's atlas page is compressed on its own), so that they are the same drawings is read from the two sheets side by side.
- **Measured:** bright, saturated, warm and cool mixed, medium contrast, strong highlights · brightness 72% · saturation 45% · contrast 47% · warm 48% / cool 9% · brighter towards: top (2), right (1)
- **Palette (measured):** #ffffff light gold 39%, #9d5218 brown 13%, #eab23c orange 11%, #fbec83 gold 10%, #e310dc magenta 4%, #f5420e red 4%

### High symbols: cocktail, cane, top hat, scales

`symbols-premium` · atlas · 39 parts · largest 181×200 · sheet `sheets/symbols-premium.webp`

- **Role:** The four high-paying symbols, each a still life of the gentleman's belongings on its own coloured tile in a gold frame.
- **Subject:** A blue glass coupe holding a pink drink with pink diamonds for ice (tile 6, purple ground); the head of a cane, a golden pig's head with pink gem eyes (tile 7, blue ground); a purple top hat with a magenta band (tile 8, green ground); golden scales topped by a small golden pig, with coins in both pans (tile 9, orange ground).
- **Style:** Polished toy-like objects, plump and slightly tilted, breaking out of their frames.
- **Rendering:** Airbrushed volumes with sharp speculars and hard silhouettes (soft edge 0.094); the tile grounds are soft radial bursts of one colour.
- **Colour:** Measured: brown-orange #872f05 21%, violet #6013b8 12%, dark violet #382063 8%, purple #a628d0 6%, blue #37adee 5%, green #86dd3e 4% and #5faf2d 4%. Each symbol pairs its object with a contrasting ground: blue glass on purple, gold on blue, purple on green, gold on orange.
- **Lighting:** Lit from the upper right (9 of 16 parts) with strong white glints on gold and glass; each ground glows from its centre.
- **Ambience:** Luxury accessories laid out for show.
- **Materials:** Cut glass, liquid, gems, polished gold, satin, brass chains.
- **Variants:** Four symbols from one frame design (190x190 with scroll corners) and four coloured grounds (186x186).
- **Motion:** From the skeleton file TileContainerSeniors (33 bones, one skin per symbol): onLand 0.42 s and win 0.6 s. The parts say what moves: the drink has a side and a top surface and loose ice, the scales have separate pans, the hat a front and a back, the cane a top and a shaft. An 18-frame white glint (seniorsHighlights) runs over the frame corner. In play the scales and the cane were seen overlapping the cells above and below.
- **Construction:** Each symbol is frame + ground + two to six object parts, all four on one shared rig. The objects are deliberately larger than the cell.
- **Notes:** The sibling's high symbols are holiday objects (hat, passport, cocktail, suitcase) built the same way; here they are the gentleman's objects.
- **Measured:** mid-tone, vivid, warm and cool mixed, medium contrast, hard-edged · brightness 42% · saturation 79% · contrast 52% · warm 48% / cool 43% · brighter towards: top-right (9), top (6), right (1)
- **Palette (measured):** #872f05 brown 21%, #6013b8 purple 12%, #382063 dark purple 8%, #a628d0 purple 6%, #37adee blue 5%, #86dd3e green 4%


## Characters

Mascots and full-figure character art, as skeletons and as painted poses.

### The Collector: a pig gentleman, reel-high

`piggy-duke-collector` · atlas · 64 parts · largest 305×618 · sheet `sheets/piggy-duke-collector.webp`

- **Role:** The game's one character. He is the Collector symbol that covers a whole reel in the Hold & Win, the figure of the intro and, by his animation names, the presenter of the big wins. The game's text calls the Collectors Piggy Dukes.
- **Subject:** A stout red-pink pig in a black tailcoat and waistcoat with a white shirt and black bow tie, a black top hat with a purple satin band, gold round spectacles with blue lenses (and a second, dark-lens pair), a waxed moustache, a cigar, and a brown cane topped with a golden pig head. His own tile shows the red salon behind him, in a tall gold frame.
- **Style:** Caricature in the manner of a film cartoon villain turned host: heavy jaw, big snout, half-closed eyes, smug grin. Grittier than the toy-like objects around him.
- **Rendering:** Painted cut-out parts with airbrushed volume and visible brush texture on cloth and skin; hard edges for layering (soft edge 0.11).
- **Colour:** Measured: dark plum-black #2a1f27 31% (suit and hat), red #7e2620 20%, skin orange-pink #d28f6b 13%, dusky red #734e4a 10%, red-orange #b7543f 8%, white #f8fbfd 5%, gold #e5b31c 3%. His only cool accents are the purple hat band and the blue lenses.
- **Lighting:** Lit from the upper right (9 of 14 parts measured so), with a warm rim on the snout and hat brim and deep shadow under the jaw.
- **Ambience:** Rich, pleased with himself, a little shady: the owner of the estate counting the takings.
- **Materials:** Wool cloth, satin, skin, gold wire, glass, polished wood, tobacco, coins.
- **Variants:** One character. Alternative parts for a big-win pose (a raised right arm, forearm, hand and thumb named WinBig), two pairs of glasses each with a front and a back side, an open eye with iris and lids and a closed eye, a coin heap for his feet, and a second background for the jackpot splash.
- **Motion:** Not drawn here (Spine 4.2.43). From the skeleton file TileBig: 144 bones and 118 slots; animations intro, show, loop, loopEmpty, loopGs, collect, win, loopWinBig, loopWinSuper, loopWinMega and a transition. A 28-frame white glint (tile12FrameHighlight) runs round his frame. Seen in play: on the intro screen in the middle door; at the start of the bonus, in front of the reels, fanning purple banknotes and throwing them up; through the Hold & Win, reel-high in his frame on reel 1, pointing at new coins with his sum at his feet; and in the BIG WIN, raising a cocktail in an arched window.
- **Construction:** About 35 body parts layered on a large bone rig, with face parts split finely (jaw, back of head, ears, lids, brows, moustache halves, cigar and its patch) so that expression is animated, not redrawn. The same rig serves the reel symbol, the intro and the win presenter.
- **Notes:** The sibling game has two characters (Mr. Piggy, 118 bones, and Ms. Piggy, 144 bones); this game has one, on a rig of the same size as Ms. Piggy's. Which loop belongs to which screen is inference from the names.
- **Measured:** mid-tone, saturated, warm, medium contrast, hard-edged · brightness 36% · saturation 49% · contrast 59% · warm 75% / cool 20% · brighter towards: top-right (9), top (3), bottom-right (2)
- **Palette (measured):** #2a1f27 dark magenta 31%, #7e2620 red 20%, #d28f6b orange 13%, #734e4a red 10%, #b7543f red 8%, #f8fbfd light cyan 5%


## Logo and title

The game's own wordmark.

### Logo as the help pages show it

`help-logo` · atlas · 1 parts · largest 761×123 · sheet `sheets/help-logo.webp`

- **Role:** The one-line logo served by the provider's asset service for the help pages and the lobby.
- **Subject:** The same title on one line with the Collector's head at the left.
- **Style:** As the logo.
- **Rendering:** As the logo, at 761x123.
- **Colour:** Measured: brown #845e44 25%, green #8bc81e 14% and #34bb12 10%, gold-brown #b4894f 11% and #d1a937 11%, magenta #d908c6 7%.
- **Lighting:** As the logo.
- **Ambience:** As the logo.
- **Materials:** As the logo.
- **Variants:** One picture.
- **Motion:** None.
- **Construction:** A reduced copy of the portrait logo, kept outside the game's own atlas.
- **Notes:** It was also the title strip of the intro screen.
- **Measured:** mid-tone, vivid, warm and cool mixed, medium contrast, hard-edged · brightness 48% · saturation 69% · contrast 55% · warm 66% / cool 15% · brighter towards: right (1)
- **Palette (measured):** #845e44 orange 25%, #8bc81e green 14%, #b4894f orange 11%, #d1a937 orange 11%, #34bb12 green 10%, #d908c6 magenta 7%

### Logo

`logo` · atlas · 2 parts · largest 1206×196 · sheet `sheets/logo.webp`

- **Role:** The game's title, in a stacked form for landscape and a one-line strip for portrait.
- **Subject:** BREAK in magenta, MORE in black on a wood plank, PIGGY BANKS in green, all fat cartoon capitals with gold outlines on a gold-framed wooden board; the Collector's head in a purple top hat leans over the top left corner.
- **Style:** Loud cartoon title, each word its own colour, lettering slightly tilted and uneven as if cut out by hand.
- **Rendering:** Flat fills with a quilted pattern, a pale inner bevel and a thick gold rim; painted head (soft edge 0.086).
- **Colour:** Measured: wood brown #8c6949 24%, green #76c01d 22%, gold-brown #c49837 14%, magenta #d606ca 6%, black #170f0f 3%.
- **Lighting:** A top highlight inside each letter; the gold rim has its own sheen.
- **Ambience:** Playful and brash.
- **Materials:** Enamel-like letters, gold, wood.
- **Variants:** default (624x341, two lines) and defaultPortrait (1206x196, one line). The provider's help service carries a flattened one-line copy (see help-logo).
- **Motion:** From the skeleton file Logo: show (0.33 s), idle (0.83 s) and hide (0.33 s), with landscape and portrait skins. In play it sat still at the top left.
- **Construction:** A single flattened picture per layout; the head is painted into it, not the rig.
- **Notes:** The sibling's logo uses the same lettering style with four word colours on a purple strip.
- **Measured:** mid-tone, vivid, warm and cool mixed, high contrast, hard-edged · brightness 49% · saturation 69% · contrast 62% · warm 68% / cool 14% · brighter towards: right (1), bottom (1)
- **Palette (measured):** #8c6949 orange 24%, #76c01d green 22%, #c49837 orange 14%, #d606ca magenta 6%, #170f0f black 3%


## Win celebrations and banners

Big-win tiers, feature intro and outro banners, prize bursts.

### Feature and total-win lettering (en-GB)

`feature-lettering` · atlas · 5 parts · largest 977×216 · sheet `sheets/feature-lettering.webp`

- **Role:** The localised captions: BONUS GAME, EACH BROKEN PIGGY BANK AWARDS A COLLECTOR, MORE FOR THE GRAND JACKPOT (landscape and portrait cuts) and TOTAL WIN.
- **Subject:** Rounded yellow capitals with a dark violet outline for the bonus captions; black slab capitals with a gold rim for the Grand Jackpot line; purple capitals with a pale top for TOTAL WIN.
- **Style:** Three lettering voices, each tied to a job: yellow for features, black-and-gold for jackpots, purple for the total.
- **Rendering:** Flat two-tone fills with an outline and a soft drop shadow (soft edge 0.22).
- **Colour:** Measured: gold-yellow #f9d40a 19%, dark red-brown #4a2f2e 12%, black #170c13 11%, brown #865838 10%, purple #4a2087 9% and #8e38f4 8%.
- **Lighting:** A lighter band across the top of the letters.
- **Ambience:** Announcements.
- **Materials:** Flat enamel.
- **Variants:** Five pictures; the Grand Jackpot line on two lines in a landscape cut (652x162, set left) and a portrait cut (1020x150, centred).
- **Motion:** From the skeleton files: FreeSpinsSplash show 1 s and hide 0.58 s; WinTotal show 1.25 s, showGrand 1.43 s. Seen in play: BONUS GAME and the Collector caption over the shrunken board before the Hold & Win; TOTAL WIN and the Grand Jackpot line were not seen.
- **Construction:** Text is baked into pictures per language (the folder is en-GB), so each language needs its own set.
- **Notes:** The sibling ships 13 such files (four feature-unlock captions among them); this game ships five, because it has one bonus and no unlock levels.
- **Measured:** mid-tone, vivid, warm, high contrast · brightness 44% · saturation 71% · contrast 72% · warm 71% / cool 27% · brighter towards: top (1)
- **Palette (measured):** #f9d40a gold 19%, #4a2f2e dark red 12%, #170c13 black 11%, #865838 brown 10%, #4a2087 purple 9%, #8e38f4 purple 8%

### BIG WIN, SUPER WIN, MEGA WIN

`win-tiers` · atlas · 10 parts · largest 899×123 · sheet `sheets/win-tiers.webp`

- **Role:** The three win-tier titles and the props of the big-win scene.
- **Subject:** BIG WIN in blue and cyan, SUPER WIN in magenta and pink, MEGA WIN in yellow with a magenta shadow, all flared capitals with a dark violet outline; half of an arched gold window frame; half of a gold scrolled bracket for the amount; three small heaps of gold coins; a blue cut diamond.
- **Style:** Flat, bright lettering of a generic arcade kind, beside props in the game's painted gold.
- **Rendering:** Two-tone flat letters with a thick outline; props airbrushed with hard edges (soft edge 0.15 over the unit).
- **Colour:** Measured: dark purple #321340 18%, gold #f5c514 14%, orange-brown #a16924 12%, magenta #fc0bc0 9%, cyan #0dc1fa 9%, pale gold #fdeb4f 3%, pink #fc72e5 2%.
- **Lighting:** A highlight band across the top of each letter; props lit from the upper right.
- **Ambience:** Showtime.
- **Materials:** Enamel lettering, gold, coins, cut gem.
- **Variants:** Three titles (653, 899 and 839 px wide). The window frame and the bracket ship as halves; that they are mirrored is inference.
- **Motion:** From the skeleton file WinBig (38 bones, skins label1 to label3): labelShow 1.25 s, sumShow 0.58 s, hide 0.58 s. The Collector's rig has loops named for the three tiers. Seen in play: BIG WIN (19.00, after the Hold & Win) on the gold bracket under an arched gold window in which the Collector raises a glass, over coin heaps and blue diamonds, with light rays behind; SUPER and MEGA were not reached.
- **Construction:** A scene assembled from an arched window frame (the window of the salon, by its shape), the Collector's rig, a title picture and the amount in numerals; black totalWinFade is the dimmer behind it.
- **Notes:** By name the same three title files as the sibling (winTxt1 to winTxt3); not compared pixel for pixel.
- **Measured:** mid-tone, vivid, warm and cool mixed, high contrast · brightness 42% · saturation 79% · contrast 68% · warm 56% / cool 32% · brighter towards: top-right (3), top (2), bottom-right (2)
- **Palette (measured):** #321340 dark purple 18%, #f5c514 gold 14%, #a16924 orange 12%, #fc0bc0 magenta 9%, #0dc1fa cyan 9%, #fdeb4f gold 3%


## Effects

Frame sequences, glows, particles and transitions.

### Glows, rays and sparkles

`light-and-particles` · atlas · 20 parts · largest 494×494 · sheet `sheets/light-and-particles.webp`

- **Role:** The stock of light sprites behind symbols, plates, banks and wins.
- **Subject:** Round glows, starbursts of rays, a ring halo, a scalloped ornamental burst with a matching cloud of sparks, a soft ring wave, a cone of light, a vertical ray, two four-point glints, a scatter of specks and three tiny coloured dots (two yellow, one blue).
- **Style:** Pure light, no drawing style of its own.
- **Rendering:** Soft throughout (soft edge 0.95).
- **Colour:** Measured: white #ffffff 98%; the three dot particles are yellow and cyan.
- **Lighting:** They are the light.
- **Ambience:** Shine.
- **Materials:** None.
- **Variants:** 20 sprites, the largest 494x494.
- **Motion:** None in the files; the rigs spin, pulse and fade them (inference from their use as rig attachments).
- **Construction:** White sprites tinted in the game: one small set lights everything.
- **Notes:** circularWhiteRays2 is in every other Octoplay run of this project, whiteGlow in all but one and radialShine in five; ornamentalGlow and its sparks only in Break The Diamond Piggy. Of these 20 sprites, only circularWhiteRays1 and glowCircle are not in that sibling's atlas (both are in other Octoplay runs). By name only; not compared pixel for pixel.
- **Measured:** bright, muted, neutral, low contrast, glow or soft effect, strong highlights · brightness 100% · saturation 0% · contrast 0% · warm 0% / cool 0%
- **Palette (measured):** #ffffff white 98%

### Bursts, sparks and reel anticipation

`bursts-and-fireworks` · atlas · 86 parts · largest 390×376 · sheet `sheets/bursts-and-fireworks.webp`

- **Role:** White effect sprites and sequences: explosions when a bank breaks or a symbol wins, fireworks, and the shimmer along a reel that may still land a coin.
- **Subject:** A radial blur of streaks, a 10-frame puff that opens into scattered sparks, a 12-frame spark burst, a 25-frame firework twinkle, hard white debris chips, and a 36-frame horizontal band of dust; one yellow band of light.
- **Style:** Pure light: white shapes to be tinted.
- **Rendering:** Soft throughout (soft edge 0.89) except the debris chips, which are hard.
- **Colour:** Measured: white #ffffff 99%; one sprite (anticipationLightT) is yellow.
- **Lighting:** They are the light.
- **Ambience:** Impact and sparkle.
- **Materials:** None.
- **Variants:** Four sequences (83 frames) and three stills.
- **Motion:** Frame sequences explosionEffect x10, SparksExplosionEffect x12, fireworkEffects x25, anticipationEffect x36.
- **Construction:** White on clear, tinted and scaled by the game; drawn frames rather than a particle system for the bursts.
- **Notes:** By name the same families as in the sibling run (its spark burst is spelt sparksExplosionEffect, with a small s); not compared pixel for pixel.
- **Measured:** bright, muted, neutral, low contrast, glow or soft effect, strong highlights · brightness 100% · saturation 1% · contrast 1% · warm 1% / cool 0%
- **Palette (measured):** #ffffff white 99%

### Flying money: banknote and diamonds

`coins-diamonds-and-bills` · atlas · 90 parts · largest 135×135 · sheet `sheets/coins-diamonds-and-bills.webp`

- **Role:** The particles of wins and celebrations.
- **Subject:** A purple banknote with a white roundel, tumbling and folding; a blue cut diamond and a pink cut diamond, each turning.
- **Style:** Flat cartoon banknote; glassy faceted gems.
- **Rendering:** The note is flat two-tone with a white edge; the gems are faceted with white glints; hard edges (soft edge 0.13).
- **Colour:** Measured: pale lilac #cdbdf9 26%, purple #844eb8 26%, blue #1f7ec9 14%, magenta #c91fbc 13%, light blue #63acf2 8%, pink #f480e5 5% and #f14be0 4%. The unit is 71% cool: the game's money is purple, not green.
- **Lighting:** From above and the upper right (27 of 28 measured frames).
- **Ambience:** Confetti of wealth.
- **Materials:** Paper, cut gems.
- **Variants:** Three objects, 30 frames each.
- **Motion:** Frame sequences billParticle x30 (a note flipping end over end), blueDiamond x30 and pinkDiamond x30 (a full turn each). Small rigs carry them (ParticleDollarBill, ParticleDiamond1, ParticleDiamond3, ParticleCoin: 1 s loops). Seen in play: the Collector fans and throws the banknotes at the start of the bonus, and they fall across the screen as the scene changes.
- **Construction:** Pre-rendered turns as drawn frames, 90 frames in all, for what a flat rig cannot fake.
- **Notes:** By name the same three sequences as the sibling's, with the same frame counts; here the note is purple, matching the banknote stacks in the salon.
- **Measured:** mid-tone, saturated, cool, medium contrast, hard-edged · brightness 53% · saturation 56% · contrast 48% · warm 14% / cool 71% · brighter towards: top (17), top-right (10), left (1)
- **Palette (measured):** #cdbdf9 light purple 26%, #844eb8 purple 26%, #1f7ec9 blue 14%, #c91fbc magenta 13%, #63acf2 blue 8%, #f480e5 magenta 5%


## Game interface

Buttons, counters and panels drawn for this game.

### Five jackpot plates

`jackpot-panel` · atlas · 21 parts · largest 370×312 · sheet `sheets/jackpot-panel.webp`

- **Role:** The jackpot ladder at the left of the reels (Grand 2500x, Maxi 250x, Major 100x, Minor 50x, Mini 20x, as the rules state), in a desktop and a smaller mobile cut, with the plates of the jackpot win.
- **Subject:** Shield-like plates with a gold scrolled rim and a small crest on top, filled with one quilted colour each: gold (Grand), red (Maxi), green (Major), violet (Minor) and magenta (Mini). The names are black slab capitals with a gold rim and a faint diagonal stripe; the figure 2500x is in the same lettering.
- **Style:** Fairground-luxury signage: one shape, five colours, heavy lettering.
- **Rendering:** Polished gold rims with hard edges (soft edge 0.072), a leaf-pattern quilting inside the fill, flat black letters with a gold bevel.
- **Colour:** Measured: brown-gold #6c3516 22%, gold #e0ae2d 15%, black #0d0806 10%, pale gold #f1dd5e 8%, green #63c209 6%, red #d72616 6%, magenta #ad11cb 6%, violet #6a42de 5%. The same five colours rank the royals and ring the Jackpot Coins.
- **Lighting:** From above on every part (12 of 14).
- **Ambience:** Prizes on a shelf, always in view.
- **Materials:** Gold, enamel or quilted satin.
- **Variants:** Five plates in two sets (jackpotMobile… about 500x220, and jackpotWin… frames about 350x290 that are half plates), with ten name labels in two sizes. The win frames ship as the left half; that they are mirrored for the right is inference.
- **Motion:** From the skeleton files: Jackpot (15 bones, one skin per jackpot) has idle 1.33 s, win 0.82 s, winLoop and gsLoop 1.5 s and reset 0.5 s; WinJackpot (32 bones) shows, updates, collects and hides; JackpotAnticipationSplash (28 bones) has a 4.33 s show. In play the plates sat still, in the base game and through the Hold & Win. No jackpot was won.
- **Construction:** One plate drawing recoloured five times, with the name and the amount as separate layers; the amounts are set in the Ultra numerals except the Grand's 2500x, which is a picture.
- **Notes:** The sibling uses hexagonal enamel plates with the same lettering and the same five ranks; the plate shape is this game's own.
- **Measured:** mid-tone, vivid, warm, high contrast, hard-edged · brightness 42% · saturation 74% · contrast 71% · warm 79% / cool 14% · brighter towards: top (12), right (1), top-left (1)
- **Palette (measured):** #6c3516 brown 22%, #e0ae2d orange 15%, #0d0806 black 10%, #f1dd5e gold 8%, #63c209 green 6%, #d72616 red 6%

### SPINS counter of the Hold & Win

`spin-counter` · atlas · 4 parts · largest 219×210 · sheet `sheets/spin-counter.webp`

- **Role:** The respin counter (three spins, reset by each new coin, as the rules state).
- **Subject:** A small gold-framed signboard with SPINS in blue capitals outlined in yellow on a purple strip above three empty mauve windows; a one-line version for portrait; a red quilted fill for a lit window.
- **Style:** A shop-sign in the same gold scrollwork as the reel frame.
- **Rendering:** Hard-edged (soft edge 0.054), flat fills with a leaf-pattern quilting, a painted gold frame.
- **Colour:** Measured: mauve #744664 20%, pale rose #c7aea9 19%, orange-gold #bd752a 19%, brown #7e3c17 14%, red #bf2705 6%, blue #0c5dd9 5%.
- **Lighting:** A light from the right on the frame.
- **Ambience:** A countdown kept small and tidy.
- **Materials:** Gold, enamel, quilted satin.
- **Variants:** Landscape base (219x210) and portrait base (560x61); one fill pattern in two crops.
- **Motion:** From the skeleton files: SpinCounter activate 0.83 s, loop 1.33 s, deactivate 0.33 s; SpinCounterPiece show 0.92 s. Seen in play: it appears at the top left when the bonus starts, its windows lit red with 1 2 3 in black numerals with a pale gold rim (the look of UltraBlack), emptying as spins pass.
- **Construction:** A base picture with three windows and one red fill reused per window; the digits come from a numeral font.
- **Notes:** The sibling shows the same idea on a help page (SPINS 1 2 3).
- **Measured:** mid-tone, saturated, warm, medium contrast, hard-edged · brightness 44% · saturation 58% · contrast 50% · warm 80% / cool 9% · brighter towards: right (2)
- **Palette (measured):** #744664 magenta 20%, #c7aea9 red 19%, #bd752a orange 19%, #7e3c17 brown 14%, #bf2705 red 6%, #e3a448 orange 6%

### The five piggy banks above the reels

`golden-piggy-banks` · atlas · 74 parts · largest 393×330 · sheet `sheets/golden-piggy-banks.webp`

- **Role:** The game's central device: one piggy bank over each reel, which coins crack and finally break to start the Hold & Win, and which carries the reel's multiplier.
- **Subject:** A round smiling piggy bank with a coin slot, in three looks: plain gold; blue-violet with gold sunglasses; pink with gold sunglasses. Each is painted in six stages, from whole to covered in glowing cracks, growing larger from stage to stage. With them: the shards of each (six pieces per look, the largest a face fragment), a turning coin stamped with a snout, small heaps of coins, two blue diamonds, and three snout-shaped tokens in pink, red and blue.
- **Style:** Glossy toy: a fat, friendly object with a face, drawn to be loved before it is smashed.
- **Rendering:** Airbrushed with strong speculars and a hard silhouette (soft edge 0.068); cracks are thin dark lines with a hot glow inside on the later stages.
- **Colour:** Measured: gold #eab40d 17%, brown-gold #ab5b07 14%, rose red #cb4a62 10%, pale gold #f8df6a 9%, dark violet #36097c 7%, pink #f9b2be 7%, pale cyan #a3e5fc 5%. Read: gold means no multiplier, blue-violet x2 and pink x3 (the x2 and x3 labels on the intro and base screens sit on the blue and the pink bank).
- **Lighting:** From the upper left on most parts (20 of 34), with a white glint on the brow and snout.
- **Ambience:** Suspense played as comedy: the banks swell and crack while still smiling.
- **Materials:** Polished gold, glazed ceramic or crystal for the coloured banks, gold wire and tinted lenses.
- **Variants:** 3 looks x 6 stages = 18 paintings of the bank, 3 x 6 shards, a 30-frame coin, two coin heaps and two diamonds. The rig's skins are named multiplier1 to multiplier3 with progress0 to progress5.
- **Motion:** From the skeleton file ProgressCollector (40 bones, 18 skins): loop 1.33 s, progressUpdate 0.67 s, multiplierUpdate 1 s, multiplierReset 0.67 s, activate 1.33 s, activeLoop 2 s, collect 0.33 s, reform 0.5 s. The frame sequence coinPiggy x30 is the snout coin turning a full circle. Seen in play: a coin flies up from a landed Golden Coin to the bank over its reel; the middle bank started blue with x2 and later turned pink with x3.
- **Construction:** The bank is repainted per stage and per look rather than cracked by overlay, and its break is a set of six pre-cut shards per look. The rules state that the cracks are for show and do not change the chance of a break.
- **Notes:** The same device and the same drawings as Break The Diamond Piggy's banks, read from the two sheets side by side (same names, same stage sizes, same faces and sunglasses): there all three looks are gold, here looks 2 and 3 are recoloured blue-violet and pink and have their own shards. In the played session the bank over reel 1 broke at spin 80, in a yellow-white flash, and a heap of coins with blue diamonds took its place for the bonus.
- **Measured:** mid-tone, vivid, warm, high contrast, hard-edged · brightness 57% · saturation 68% · contrast 70% · warm 72% / cool 26% · brighter towards: top-left (20), top (11), top-right (3)
- **Palette (measured):** #eab40d gold 17%, #ab5b07 brown 14%, #cb4a62 red 10%, #f8df6a gold 9%, #36097c dark purple 7%, #f9b2be light red 7%


## Typography

Embedded fonts and lettering.

### Ultra numerals

`font-ultra` · atlas · 34 parts · largest 219×731 · sheet `sheets/font-ultra.webp`

- **Role:** The provider's bitmap numerals for coin values, jackpot amounts and win amounts, in two cuts.
- **Subject:** Fat slab-serif figures 0 to 9 with a small x and a capital X: one cut black with a pale gold double rim and a red-brown drop edge (UltraBlack, also with +, comma, period, slash, asterisk, minus and question mark), one cut cream-white with a wine-red outline (UltraActiveBig, also with +, comma and period).
- **Style:** Circus or Wild West poster numerals, heavy and round.
- **Rendering:** Hard-edged (soft edge 0.046), flat face with a bevelled metallic rim; contrast 0.95.
- **Colour:** Measured: black #0c0302 44%, pale gold #fcf3b9 20%, dark red #510e0e 9%, gold #f2e47b 8% and #e7be47 8%, red #a3141a 4%.
- **Lighting:** A top highlight along each rim.
- **Ambience:** Loud and legible against gold.
- **Materials:** Black enamel in gold; cream enamel in red.
- **Variants:** Two cuts, 34 glyphs kept: 19 of UltraBlack and 15 of UltraActiveBig, each with its capital X (code 58) on a page of its own.
- **Motion:** None in the files; amounts count up in play.
- **Construction:** Bitmap glyph pages served by the provider's font service, shared across its games. The descriptors also list glyphs on pages this game did not load; the reader cut those wrongly and they were removed (see the record).
- **Notes:** The same two cuts as in the sibling run and other Octoplay runs.
- **Measured:** mid-tone, saturated, warm, high contrast, hard-edged, strong highlights · brightness 38% · saturation 56% · contrast 94% · warm 99% / cool 0% · brighter towards: top (10), top-left (2), top-right (1)
- **Palette (measured):** #0c0302 black 44%, #fcf3b9 light gold 20%, #510e0e dark red 9%, #f2e47b gold 8%, #e7be47 orange 8%, #a3141a red 4%

### Korolev Blaze numerals

`font-korolev-blaze` · atlas · 19 parts · largest 154×340 · sheet `sheets/font-korolev-blaze.webp`

- **Role:** A third numeral cut from the provider's font service, loaded by this game; where it is used was not identified in play.
- **Subject:** Condensed sans-serif figures 0 to 9 with a small x and a capital X, +, asterisk, slash, question mark, comma, minus and period, cream with a gold extruded edge to the lower left and a thin dark outline.
- **Style:** Sports-poster numerals: tall, plain and solid.
- **Rendering:** Hard-edged (soft edge 0.039), flat cream face with a two-tone gold side.
- **Colour:** Measured: cream #fef6cb 65%, gold-brown #c7921b 13%, gold #f6d574 11%, black #0d0602 6%.
- **Lighting:** Top-lit on every glyph (16 of 16).
- **Ambience:** Clean and bright.
- **Materials:** Cream enamel on gold.
- **Variants:** 19 glyphs kept, the capital X (code 58) on a page of its own.
- **Motion:** None in the files.
- **Construction:** As the Ultra pages: a shared bitmap font. Glyphs listed on pages this game did not load were removed.
- **Notes:** Not among the fonts of the sibling run, which loaded only the two Ultra cuts. Where it is used is not known: the x2 and x3 on the banks were seen in cream with a wine outline (the look of UltraActiveBig) and the Collector's sums in black with a gold rim (UltraBlack).
- **Measured:** bright, saturated, warm, high contrast, hard-edged, strong highlights · brightness 81% · saturation 38% · contrast 90% · warm 100% / cool 0% · brighter towards: top (16)
- **Palette (measured):** #fef6cb light gold 65%, #c7921b orange 13%, #f6d574 orange 11%, #0d0602 black 6%, #8a7140 orange 4%


## Provider interface (shared)

The provider's common controls, lobby and promotion art, the same in all its games. Not this game's art direction.

- `buyChances2x`: 1 parts
- `shared-tile0`: 1 parts

## Typography

Typefaces embedded in the bundles (specimen: `sheets/_fonts.webp`): Poppins (Bold); Poppins (Regular); Poppins (SemiBold).

## How this was made, and its limits

- The demo was opened in a browser at 1280×720 and every art file it loaded was kept (capture.mjs). No session key was stored.
- The files were read as the images the game loaded, split where a sprite sheet description was found (extract.py): 736 components cut from 33 textures, upright and unscaled.
- The art is at the size this client shipped it. Atlases carry a resize percentage (many are 50 to 69% of the source art), so the studio's working files are larger than what is here.
- Only the layout this viewport loaded was captured. A phone in portrait may load other backgrounds and sizes.
- Skeleton pictures are frames of the skeleton's own animations, drawn from the shipped parts (render_spine.py): bones, constraints, mesh deformation, clipping, colour and draw order are applied. Path constraints and two-colour tint are not, so a few effects can sit slightly off.
- Measures (palette, brightness, saturation, contrast, warm and cool, where the light sits) come from the pixels with fixed thresholds (measure.py), so two runs can be compared. Style, mood and technique are a reading by eye.
- The real game screens come from play of the same demo (the Game-GDDs capture of the same day, where one exists); they are the reference for how a character or a scene looks, and the skeleton frames are the reference for what it is built from.
- The blueprint of the whole package, piece by piece, is Art-package.md and art-package.json in the run folder.
- This is a competitor's art, kept for study inside the studio. It is a reference for direction and production method, not material to reuse.
