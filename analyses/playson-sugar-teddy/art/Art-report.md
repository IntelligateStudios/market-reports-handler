# Sugar Teddy: art report

playson · run `2026-11-29-1907-playson-sugar-teddy` · captured 2026-11-29

Source: the provider's free-play demo, https://xplatformwl-lrs.box-int-54f2g.com/launch?partner=playsonsite-prod&gameName=sugar_teddy_mob&lang=en&wl=pl_gate

**Extracted:** 5250 named components from 1176 textures in 1176 atlases; 119 Spine skeletons; 136 frame sequences (3185 frames); 12 fonts. Grouped into 645 units of art.

What is **measured** is computed from the pixels by `measure.py`. What is **read** is the analyst's reading of the sheets, with inference marked.

## Art direction (read)

A pay-anywhere candy cascade: glossy sweets on a 6x5 board in a red-gold candy-rope frame against violet, a translucent blue gummy bear on a heap of gold beside it, gummy-bear scatters and rainbow multiplier coins, with rainbow bursts for every big moment.

**Style.** Glossy casual candy painting, close to the cascade genre's look: shiny sweets, a jelly character with bright speculars, bubbly lettering and rainbow effects.

**Rendering.** Smooth glossy render with hard silhouettes; translucent jelly with strong speculars for the bears; additive rainbow bursts, sparkles and particles; Spine 3.7 rigs, the bear built from many separate body parts.

**Colour.** Measured over the game's own art: warm 50% against cool 30%, hues spread wide (orange 19%, purple 18%, red 16%, yellow 14%): gold #f8cd0b 10%, dark purple #62057f 10%, near-black plum #310a2d 9%, white #fcfbf9 8%, orange #d98e0a 7%, red #f31006 4%. Vivid (0.77), mid-tone (0.46), medium contrast. Violet holds the scene; candy colours and gold carry the eye; rainbow marks the free spins.

**Lighting.** Flat bright studio light with top-light speculars (measured light from the top); glows and rainbow bursts are emitted.

**Ambience.** Sweet, playful and loud.

**Shape language.** Round, bubbly shapes everywhere: candies, coins, the bear, rounded lettering; the rope frame's twisted edge.

**Materials.** Hard candy and jelly, translucent gummy, polished gold, violet glass, a red-gold candy-cane rope.

**Typography and lettering.** Bubbly orange-gold numerals with red outlines; FREE SPINS and SUPER FREE SPINS in gold and red; a rounded white alphabet for game messages; SUGAR in rainbow letters and TEDDY in gold.

**Motion.** Candies land, win and burst; the board collapses; coins fly to the bear, who catches and throws coins, breathes, blinks, jumps and runs; the gold heap grows; the backdrop turns from violet to rainbow for free spins.

**Variants and themes.** The bear in blue, green and red; free spins and super free spins backdrops; multiplier coins in seven colours.

**How it is built.** Spine 3.7.94 rigs over atlas pages; the bear rig of 65 bones over 117 parts; paytable boards drawn as stills; many bitmap fonts.

**Consistency.** Consistent candy world; the violet ground and red-gold frame stay fixed while symbols and effects bring the colour.

**What to take from it.** (1) A jelly character beside the board, catching coins, gives a cascade game a personality without crowding the grid. (2) Hold the scene in one dark colour (violet) and let candies spread the hues: measured hues spread evenly across orange, purple, red and yellow. (3) Mark the feature mode by changing the backdrop (violet to rainbow) rather than the board. (4) Translucent jelly with strong speculars reads as candy at any size.

## Colour, measured

The game's own art (provider interface left out): mid-tone, vivid, warm and cool mixed, medium contrast · brightness 46% · saturation 77% · contrast 54% · warm 50% / cool 30% · brighter towards: top (187), top-left (112), top-right (98)

Palette: #f8cd0b gold 10%, #62057f dark purple 10%, #310a2d black 9%, #fcfbf9 light orange 8%, #d98e0a orange 6%, #f31006 red 4%, #700a05 dark red 4%, #040802 black 2%

| Art component | Units | Brightness | Saturation | Contrast | Warm / cool | Leading colours |
| --- | --- | --- | --- | --- | --- | --- |
| Backgrounds and environment | 4 | 30% | 92% | 39% | 23% / 69% | #620385 dark purple 38%, #bd01f7 purple 11%, #fe0d04 red 11% |
| Reel board | 8 | 47% | 60% | 47% | 51% / 9% | #390238 black 34%, #fefdfd light red 32%, #8a026a dark magenta 11% |
| Symbols | 25 | 43% | 59% | 67% | 62% / 25% | #190f10 black 12%, #664748 red 10%, #8c7c81 grey 8% |
| Characters | 2 | 43% | 80% | 54% | 35% / 43% | #ac0202 red 14%, #0674f9 blue 14%, #068508 dark green 12% |
| Logo and title | 6 | 55% | 88% | 48% | 64% / 26% | #f9d006 gold 21%, #f49318 orange 17%, #28d512 green 8% |
| Win celebrations and banners | 7 | 53% | 76% | 53% | 69% / 16% | #e6980f orange 26%, #b6490b brown 8%, #fded56 gold 6% |
| Effects | 81 | 46% | 78% | 58% | 56% / 16% | #350336 black 20%, #cf9506 orange 13%, #f5af34 orange 10% |
| Game interface | 40 | 53% | 66% | 47% | 35% / 28% | #fefefe white 27%, #360534 black 12%, #f9ca09 gold 7% |
| Typography | 23 | 53% | 57% | 87% | 68% / 0% | #fefefa light gold 26%, #660202 dark red 19%, #030101 black 14% |
| Provider interface (shared) | 449 | 32% | 76% | 47% | 41% / 54% | #31144c dark purple 42%, #f6b40d orange 8%, #670f08 dark red 6% |

## Backgrounds and environment

Full-screen scenes and the animated layers that sit on them.

### Violet and rainbow backdrop

`BG` · skeleton · 95 parts · largest 957×935 · sheet `sheets/BG.webp`

- **Role:** The backdrop in each mode.
- **Subject:** A violet radial burst for the base game; a rainbow swirl for the free spins.
- **Style:** Abstract candy-coloured gradient.
- **Rendering:** Soft painterly background.
- **Colour:** Measured: #610684, #27292c, #f90d06 (mid-tone, vivid, warm and cool mixed).
- **Lighting:** Natural daylight.
- **Ambience:** Calm.
- **Materials:** Light and colour.
- **Variants:** Base game, free spins and super free spins.
- **Motion:** Four animations including the change from base to free spins.
- **Construction:** Spine 3.7.94 rig, 10 bones, over 95 pictures.
- **Skeleton (from the file):** Spine 3.7.94 · 10 bones · 16 slots · animations: basegame_bg (6.0 s), basegame_to_sfs (6.0 s), freespin_bg (6.0 s), super_freespin_bg (6.0 s)
- **Measured:** mid-tone, vivid, warm and cool mixed, medium contrast · brightness 36% · saturation 64% · contrast 51% · warm 20% / cool 62% · brighter towards: bottom-right (21), top-right (13), top (7)
- **Palette (measured):** #610684 dark purple 19%, #27292c grey 16%, #f90d06 red 8%, #626366 grey 7%, #939497 grey 5%, #bc02f6 purple 5%

### Dark mask

`background_dark_mask` · atlas · 1 parts · largest 378×247 · sheet `sheets/background_dark_mask.webp`

- **Role:** A shade over the backdrop.
- **Subject:** A dark gradient.
- **Style:** None (technical piece).
- **Rendering:** Flat.
- **Colour:** Measured: #000000 (dark, muted, neutral).
- **Lighting:** None.
- **Ambience:** Neutral.
- **Materials:** None.
- **Variants:** One.
- **Motion:** None of its own.
- **Construction:** 1 picture(s).
- **Measured:** dark, muted, neutral, low contrast, glow or soft effect · brightness 0% · saturation 0% · contrast 0% · warm 0% / cool 0%
- **Palette (measured):** #000000 black 100%

### Base backdrop

`basegame_background` · atlas · 1 parts · largest 2000×2000 · sheet `sheets/basegame_background.webp`

- **Role:** The base game backdrop.
- **Subject:** A violet field with a magenta glow in the middle.
- **Style:** Painted environment.
- **Rendering:** Soft painterly background.
- **Colour:** Measured: #620385, #9602b5, #c101db (dark, vivid, cool).
- **Lighting:** Natural daylight.
- **Ambience:** Calm.
- **Materials:** Landscape.
- **Variants:** One.
- **Motion:** None of its own.
- **Construction:** 1 picture(s).
- **Measured:** dark, vivid, cool, low contrast, hard-edged · brightness 14% · saturation 98% · contrast 9% · warm 4% / cool 91%
- **Palette (measured):** #620385 dark purple 82%, #9602b5 purple 14%, #c101db magenta 4%

### Free spins backdrop

`freespins_background` · atlas · 1 parts · largest 2000×2000 · sheet `sheets/freespins_background.webp`

- **Role:** The free spins backdrop.
- **Subject:** A diagonal rainbow from violet to red.
- **Style:** Painted environment.
- **Rendering:** Soft painterly background.
- **Colour:** Measured: #ff0d04, #bc02ff, #fd8a04 (mid-tone, vivid, warm and cool mixed).
- **Lighting:** Natural daylight.
- **Ambience:** Calm.
- **Materials:** Landscape.
- **Variants:** One.
- **Motion:** None of its own.
- **Construction:** 1 picture(s).
- **Measured:** mid-tone, vivid, warm and cool mixed, high contrast, hard-edged · brightness 45% · saturation 94% · contrast 65% · warm 43% / cool 49% · brighter towards: bottom-right (1)
- **Palette (measured):** #ff0d04 red 23%, #bc02ff purple 19%, #fd8a04 orange 12%, #7a16fd purple 10%, #dbf002 gold 10%, #51f41d green 5%


## Reel board

The frame, the reel backing, dividers, win lines and what holds the symbols.

### Total win frame

`total_win_frame` · skeleton · 9 parts · largest 564×609 · sheet `sheets/total_win_frame.webp`

- **Role:** The frame of the win counter above the board.
- **Subject:** A dark violet bar in a red-gold rope frame with flares.
- **Style:** Clean bevelled casino game interface.
- **Rendering:** Painted bevel and lettering.
- **Colour:** Measured: #31112a, #f2eee7, #f4b771 (mid-tone, saturated, warm and cool mixed).
- **Lighting:** Rim glow.
- **Ambience:** Functional.
- **Materials:** Lacquer, gold.
- **Variants:** Static and multiply states.
- **Motion:** Six animations.
- **Construction:** Spine 3.7.94 rig, 15 bones, over 9 pictures.
- **Skeleton (from the file):** Spine 3.7.94 · 15 bones · 13 slots · animations: counter_static (0.0 s), glow (0.5 s), multiply (1.0 s), multiply_add (0.5 s), multiply_fs (1.5 s), multiply_start (1.0 s)
- **Measured:** mid-tone, saturated, warm and cool mixed, medium contrast · brightness 51% · saturation 53% · contrast 58% · warm 58% / cool 8% · brighter towards: bottom (1)
- **Palette (measured):** #31112a dark magenta 15%, #f2eee7 light orange 13%, #f4b771 orange 11%, #cec3b7 light orange 8%, #565656 grey 6%, #633007 brown 6%

### Win cell back

`win_frame_back` · skeleton · 1 parts · largest 218×180 · sheet `sheets/win_frame_back.webp`

- **Role:** Light under a winning cell.
- **Subject:** A rainbow gradient square.
- **Style:** Hand-painted VFX.
- **Rendering:** Pre-rendered frame sequences and glows, additive.
- **Colour:** Measured: #36d1e4, #f0edeb, #f326c2 (bright, vivid, warm and cool mixed).
- **Lighting:** Self-lit.
- **Ambience:** Lively.
- **Materials:** Light, fire, sparkle.
- **Variants:** One.
- **Motion:** Win.
- **Construction:** Spine 3.7.94 rig, 2 bones, over 1 pictures.
- **Skeleton (from the file):** Spine 3.7.94 · 2 bones · 1 slots · animations: win (1.0 s)
- **Measured:** bright, vivid, warm and cool mixed, high contrast, hard-edged, strong highlights · brightness 69% · saturation 60% · contrast 63% · warm 39% / cool 45% · brighter towards: top (1)
- **Palette (measured):** #36d1e4 cyan 17%, #f0edeb light orange 14%, #f326c2 magenta 14%, #fde22c gold 10%, #0ad8b1 cyan 5%, #4186d6 blue 4%

### Win cell frame

`win_frame_top` · skeleton · 1 parts · largest 218×180 · sheet `sheets/win_frame_top.webp`

- **Role:** Frame over a winning cell.
- **Subject:** An orange square outline.
- **Style:** Hand-painted VFX.
- **Rendering:** Pre-rendered frame sequences and glows, additive.
- **Colour:** Measured: #fc7707, #ffdc7f, #fdb347 (bright, vivid, warm).
- **Lighting:** Self-lit.
- **Ambience:** Lively.
- **Materials:** Light, fire, sparkle.
- **Variants:** One.
- **Motion:** Win.
- **Construction:** Spine 3.7.94 rig, 2 bones, over 1 pictures.
- **Skeleton (from the file):** Spine 3.7.94 · 2 bones · 1 slots · animations: win (1.0 s)
- **Measured:** bright, vivid, warm, medium contrast, glow or soft effect · brightness 63% · saturation 85% · contrast 36% · warm 100% / cool 0%
- **Palette (measured):** #fc7707 orange 68%, #ffdc7f orange 17%, #fdb347 orange 15%

### Reel bar

`Reel` · skeleton · 4 parts · largest 400×153 · sheet `sheets/Reel.webp`

- **Role:** A bar on the board.
- **Subject:** A violet bar in a red-gold rope frame with flares.
- **Style:** Clean bevelled casino game interface.
- **Rendering:** Painted bevel and lettering.
- **Colour:** Measured: #ee8513, #330135, #950904 (mid-tone, vivid, warm).
- **Lighting:** Rim glow.
- **Ambience:** Functional.
- **Materials:** Lacquer, gold.
- **Variants:** One.
- **Motion:** Glow.
- **Construction:** Spine 3.7.94 rig, 8 bones, over 4 pictures.
- **Skeleton (from the file):** Spine 3.7.94 · 8 bones · 6 slots · animations: glow (0.5 s)
- **Measured:** mid-tone, vivid, warm, medium contrast · brightness 40% · saturation 89% · contrast 41% · warm 84% / cool 6%
- **Palette (measured):** #ee8513 orange 36%, #330135 black 26%, #950904 red 12%, #fdd033 gold 8%, #bf4e0c orange 7%, #fff5d8 light gold 4%

### Board glow (extra bet)

`reel_bet_back` · skeleton · 2 parts · largest 1162×979 · sheet `sheets/reel_bet_back.webp`

- **Role:** Glow of the board when the extra bet is on (inference).
- **Subject:** A large white rounded panel with a magenta glow.
- **Style:** Hand-painted VFX.
- **Rendering:** Pre-rendered frame sequences and glows, additive.
- **Colour:** Measured: #fffeff, #7d0b6b, #bd45ad (bright, muted, neutral).
- **Lighting:** Self-lit.
- **Ambience:** Lively.
- **Materials:** Light, fire, sparkle.
- **Variants:** Active and static.
- **Motion:** Two animations.
- **Construction:** Spine 3.7.94 rig, 5 bones, over 2 pictures.
- **Skeleton (from the file):** Spine 3.7.94 · 5 bones · 3 slots · animations: bet_reel_active (3.0 s), bet_reel_static (3.0 s)
- **Measured:** bright, muted, neutral, high contrast, strong highlights · brightness 91% · saturation 10% · contrast 61% · warm 50% / cool 0%
- **Palette (measured):** #fffeff light magenta 88%, #7d0b6b dark magenta 4%, #bd45ad magenta 3%, #de83cf magenta 2%, #39002f black 2%

### Board frame

`basescene_reels` · atlas · 1 parts · largest 1018×805 · sheet `sheets/basescene_reels.webp`

- **Role:** The board with its top handle.
- **Subject:** A violet panel in a red-gold candy-rope frame with a tab on top.
- **Style:** Clean bevelled casino game interface.
- **Rendering:** Painted bevel and lettering.
- **Colour:** Measured: #350137, #ed8107, #93180c (dark, vivid, warm and cool mixed).
- **Lighting:** Rim glow.
- **Ambience:** Functional.
- **Materials:** Candy rope.
- **Variants:** One.
- **Motion:** None of its own.
- **Construction:** 1 picture(s).
- **Measured:** dark, vivid, warm and cool mixed, medium contrast, hard-edged · brightness 11% · saturation 98% · contrast 41% · warm 45% / cool 22% · brighter towards: top-right (1)
- **Palette (measured):** #350137 black 86%, #ed8107 orange 5%, #93180c red 3%, #590487 dark purple 2%

### Toggle ground

`toggleBackground` · atlas · 1 parts · largest 153×45 · sheet `sheets/toggleBackground.webp`

- **Role:** Ground of the extra bet switch.
- **Subject:** A small OFF/ON switch.
- **Style:** Clean bevelled casino game interface.
- **Rendering:** Painted bevel and lettering.
- **Colour:** Measured: #390261, #fdfbfd, #0a0213 (mid-tone, vivid, cool).
- **Lighting:** Rim glow.
- **Ambience:** Functional.
- **Materials:** Lacquer, gold.
- **Variants:** One.
- **Motion:** None of its own.
- **Construction:** 1 picture(s).
- **Measured:** mid-tone, vivid, cool, high contrast, glow or soft effect, strong highlights · brightness 36% · saturation 64% · contrast 98% · warm 3% / cool 94%
- **Palette (measured):** #390261 dark purple 48%, #fdfbfd light magenta 23%, #0a0213 black 12%, #e993fb light purple 7%, #979299 grey 2%, #d545f4 purple 2%

### Buy pop-up frame

`buy_bonus_popup_backframe` · atlas · 1 parts · largest 633×518 · sheet `sheets/buy_bonus_popup_backframe.webp`

- **Role:** Ground of the buy window.
- **Subject:** A magenta rounded panel with a pink neon edge.
- **Style:** Clean bevelled casino game interface.
- **Rendering:** Painted bevel and lettering.
- **Colour:** Measured: #8a0068, #580042, #b906ef (dark, vivid, warm and cool mixed).
- **Lighting:** Rim glow.
- **Ambience:** Functional.
- **Materials:** Lacquer, gold.
- **Variants:** One.
- **Motion:** None of its own.
- **Construction:** 1 picture(s).
- **Measured:** dark, vivid, warm and cool mixed, low contrast, hard-edged · brightness 15% · saturation 98% · contrast 17% · warm 48% / cool 4%
- **Palette (measured):** #8a0068 dark magenta 62%, #580042 dark magenta 28%, #b906ef purple 4%, #d807a1 magenta 3%, #dc63f1 magenta 2%


## Symbols

Every reel symbol: its still picture and its animated skeleton.

### W wild

`wild` · skeleton · 79 parts · largest 400×400 · sheet `sheets/wild.webp`

- **Role:** The wild.
- **Subject:** A big gold W covered in candy sprinkles on a gold tile with a red edge.
- **Style:** Glossy candy painting.
- **Rendering:** Smooth painted render with a hard silhouette, no outline, glossy speculars.
- **Colour:** Measured: #1c0a07, #4f190d, #ae7133 (mid-tone, vivid, warm).
- **Lighting:** Top light with a bright rim.
- **Ambience:** Bright and lucky.
- **Variants:** One.
- **Motion:** Fall, idle and win.
- **Construction:** Spine 3.7.94 rig, 3 bones, over 79 pictures.
- **Skeleton (from the file):** Spine 3.7.94 · 3 bones · 20 slots · animations: fall (0.5 s), idle (1.93 s), win (2.0 s)
- **Measured:** mid-tone, vivid, warm, medium contrast, glow or soft effect · brightness 38% · saturation 72% · contrast 58% · warm 99% / cool 0% · brighter towards: top (6), bottom-right (5), bottom (1)
- **Palette (measured):** #1c0a07 black 24%, #4f190d dark red 15%, #ae7133 orange 12%, #e1b150 orange 10%, #763d24 brown 10%, #fcc90c gold 8%

### Red lollipop

`high_1` · skeleton · 47 parts · largest 250×250 · sheet `sheets/high_1.webp`

- **Role:** High-paying candy symbol (inference from its name).
- **Subject:** A red-and-white swirl lollipop on a red tile.
- **Style:** Glossy candy painting.
- **Rendering:** Smooth painted render with a hard silhouette, no outline, glossy speculars.
- **Colour:** Measured: #220f0d, #593130, #845249 (mid-tone, saturated, warm).
- **Lighting:** Top light with a bright rim.
- **Ambience:** Bright and lucky.
- **Materials:** Glossy sugar and jelly.
- **Variants:** One; land and win states.
- **Motion:** Idle, land and win animations, with a glow and sparkles (motion sheet).
- **Construction:** Spine 3.7.94 rig, 3 bones, over 47 pictures.
- **Skeleton (from the file):** Spine 3.7.94 · 3 bones · 6 slots · animations: idle (0.0 s), land (0.0 s), win (2.0 s)
- **Measured:** mid-tone, saturated, warm, medium contrast, glow or soft effect · brightness 36% · saturation 48% · contrast 54% · warm 92% / cool 0% · brighter towards: right (6), bottom (5), top (4)
- **Palette (measured):** #220f0d black 29%, #593130 dark red 15%, #845249 red 12%, #9d7d7b red 11%, #f2cd98 light orange 10%, #cb936f orange 7%

### Green flower candy

`high_2` · skeleton · 11 parts · largest 222×196 · sheet `sheets/high_2.webp`

- **Role:** High-paying candy symbol (inference from its name).
- **Subject:** A green flower-shaped jelly candy with an orange centre.
- **Style:** Glossy candy painting.
- **Rendering:** Smooth painted render with a hard silhouette, no outline, glossy speculars.
- **Colour:** Measured: #137903, #071c02, #8a8a8a (mid-tone, vivid, warm and cool mixed).
- **Lighting:** Top light with a bright rim.
- **Ambience:** Bright and lucky.
- **Materials:** Glossy sugar and jelly.
- **Variants:** One; land and win states.
- **Motion:** Idle, land and win animations, with a glow and sparkles (motion sheet).
- **Construction:** Spine 3.7.94 rig, 3 bones, over 11 pictures.
- **Skeleton (from the file):** Spine 3.7.94 · 3 bones · 5 slots · animations: idle (0.0 s), land (0.0 s), win (2.0 s)
- **Measured:** mid-tone, vivid, warm and cool mixed, medium contrast · brightness 50% · saturation 63% · contrast 53% · warm 6% / cool 30% · brighter towards: top (2), top-right (1), bottom (1)
- **Palette (measured):** #137903 dark green 21%, #071c02 black 16%, #8a8a8a grey 15%, #1aca04 green 6%, #bdbdbc grey 6%, #4d9e0e green 5%

### Pink wrapped candy

`high_3` · skeleton · 49 parts · largest 130×113 · sheet `sheets/high_3.webp`

- **Role:** High-paying candy symbol (inference from its name).
- **Subject:** A pink striped round candy.
- **Style:** Glossy candy painting.
- **Rendering:** Smooth painted render with a hard silhouette, no outline, glossy speculars.
- **Colour:** Measured: #8d818c, #170917, #c8abc4 (mid-tone, saturated, warm and cool mixed).
- **Lighting:** Top light with a bright rim.
- **Ambience:** Bright and lucky.
- **Materials:** Glossy sugar and jelly.
- **Variants:** One; land and win states.
- **Motion:** Idle, land and win animations, with a glow and sparkles (motion sheet).
- **Construction:** Spine 3.7.94 rig, 3 bones, over 49 pictures.
- **Skeleton (from the file):** Spine 3.7.94 · 3 bones · 6 slots · animations: idle (0.0 s), land (0.0 s), win (2.0 s)
- **Measured:** mid-tone, saturated, warm and cool mixed, medium contrast · brightness 38% · saturation 47% · contrast 54% · warm 41% / cool 6% · brighter towards: top (5), top-right (4), bottom-left (3)
- **Palette (measured):** #8d818c grey 17%, #170917 black 16%, #c8abc4 magenta 10%, #593e55 dark magenta 10%, #420e42 dark magenta 9%, #f7e6f5 light magenta 6%

### Blue banana candy

`high_4` · skeleton · 51 parts · largest 150×150 · sheet `sheets/high_4.webp`

- **Role:** High-paying candy symbol (inference from its name).
- **Subject:** A blue curved jelly candy.
- **Style:** Glossy candy painting.
- **Rendering:** Smooth painted render with a hard silhouette, no outline, glossy speculars.
- **Colour:** Measured: #060d26, #11367b, #868a8e (mid-tone, saturated, cool).
- **Lighting:** Top light with a bright rim.
- **Ambience:** Bright and lucky.
- **Materials:** Glossy sugar and jelly.
- **Variants:** One; land and win states.
- **Motion:** Idle, land and win animations, with a glow and sparkles (motion sheet).
- **Construction:** Spine 3.7.94 rig, 3 bones, over 51 pictures.
- **Skeleton (from the file):** Spine 3.7.94 · 3 bones · 6 slots · animations: idle (0.0 s), land (0.0 s), win (2.0 s)
- **Measured:** mid-tone, saturated, cool, high contrast · brightness 36% · saturation 59% · contrast 62% · warm 0% / cool 83% · brighter towards: right (3), top-right (3), bottom-left (1)
- **Palette (measured):** #060d26 black 27%, #11367b dark blue 21%, #868a8e grey 11%, #c6eef9 light cyan 8%, #455261 blue 4%, #b7bdc2 grey 4%

### Red heart

`low_1` · skeleton · 2 parts · largest 107×94 · sheet `sheets/low_1.webp`

- **Role:** Low-paying candy symbol.
- **Subject:** A glossy red heart jelly.
- **Style:** Glossy candy painting.
- **Rendering:** Smooth painted render with a hard silhouette, no outline, glossy speculars.
- **Colour:** Measured: #e11a09, #870a04, #f75b3d (dark, vivid, warm).
- **Lighting:** Top light with a bright rim.
- **Ambience:** Bright and lucky.
- **Materials:** Glossy sugar.
- **Variants:** One, with a small copy.
- **Motion:** Idle, land and win.
- **Construction:** Spine 3.7.94 rig, 3 bones, over 2 pictures.
- **Skeleton (from the file):** Spine 3.7.94 · 3 bones · 2 slots · animations: idle (0.0 s), land (0.0 s), win (0.77 s)
- **Measured:** dark, vivid, warm, medium contrast, hard-edged · brightness 25% · saturation 93% · contrast 39% · warm 100% / cool 0% · brighter towards: top-left (2)
- **Palette (measured):** #e11a09 red 60%, #870a04 dark red 31%, #f75b3d red 3%, #3e0504 dark red 2%

### Green triangle

`low_2` · skeleton · 2 parts · largest 99×93 · sheet `sheets/low_2.webp`

- **Role:** Low-paying candy symbol.
- **Subject:** A green triangular gem candy.
- **Style:** Glossy candy painting.
- **Rendering:** Smooth painted render with a hard silhouette, no outline, glossy speculars.
- **Colour:** Measured: #117e0f, #2db81e, #62dc37 (mid-tone, vivid, warm and cool mixed).
- **Lighting:** Top light with a bright rim.
- **Ambience:** Bright and lucky.
- **Materials:** Glossy sugar.
- **Variants:** One, with a small copy.
- **Motion:** Idle, land and win.
- **Construction:** Spine 3.7.94 rig, 3 bones, over 2 pictures.
- **Skeleton (from the file):** Spine 3.7.94 · 3 bones · 2 slots · animations: idle (0.0 s), land (0.0 s), win (0.77 s)
- **Measured:** mid-tone, vivid, warm and cool mixed, medium contrast, hard-edged · brightness 50% · saturation 84% · contrast 58% · warm 0% / cool 50% · brighter towards: top-left (2)
- **Palette (measured):** #117e0f dark green 54%, #2db81e green 27%, #62dc37 green 10%, #a6f475 green 7%, #e1ffbe light green 2%

### Pink square

`low_3` · skeleton · 2 parts · largest 93×94 · sheet `sheets/low_3.webp`

- **Role:** Low-paying candy symbol.
- **Subject:** A magenta square candy.
- **Style:** Glossy candy painting.
- **Rendering:** Smooth painted render with a hard silhouette, no outline, glossy speculars.
- **Colour:** Measured: #e523cc, #bb1583, #830d54 (mid-tone, vivid, warm and cool mixed).
- **Lighting:** Top light with a bright rim.
- **Ambience:** Bright and lucky.
- **Materials:** Glossy sugar.
- **Variants:** One, with a small copy.
- **Motion:** Idle, land and win.
- **Construction:** Spine 3.7.94 rig, 3 bones, over 2 pictures.
- **Skeleton (from the file):** Spine 3.7.94 · 3 bones · 2 slots · animations: idle (0.0 s), land (0.0 s), win (0.77 s)
- **Measured:** mid-tone, vivid, warm and cool mixed, medium contrast, hard-edged · brightness 30% · saturation 84% · contrast 53% · warm 52% / cool 0% · brighter towards: top-left (2)
- **Palette (measured):** #e523cc magenta 37%, #bb1583 magenta 30%, #830d54 dark magenta 23%

### Blue round

`low_4` · skeleton · 2 parts · largest 92×89 · sheet `sheets/low_4.webp`

- **Role:** Low-paying candy symbol.
- **Subject:** A blue round candy with a white highlight.
- **Style:** Glossy candy painting.
- **Rendering:** Smooth painted render with a hard silhouette, no outline, glossy speculars.
- **Colour:** Measured: #184ec1, #3392ea, #5ecffb (mid-tone, vivid, cool).
- **Lighting:** Top light with a bright rim.
- **Ambience:** Bright and lucky.
- **Materials:** Glossy sugar.
- **Variants:** One, with a small copy.
- **Motion:** Idle, land and win.
- **Construction:** Spine 3.7.94 rig, 3 bones, over 2 pictures.
- **Skeleton (from the file):** Spine 3.7.94 · 3 bones · 2 slots · animations: idle (0.0 s), land (0.0 s), win (0.77 s)
- **Measured:** mid-tone, vivid, cool, high contrast, hard-edged · brightness 46% · saturation 77% · contrast 70% · warm 0% / cool 100% · brighter towards: top-left (2)
- **Palette (measured):** #184ec1 blue 48%, #3392ea blue 30%, #5ecffb cyan 10%, #d0fbff light cyan 5%, #96ecfd light cyan 5%, #041178 dark blue 2%

### Orange capsule

`low_5` · skeleton · 2 parts · largest 86×79 · sheet `sheets/low_5.webp`

- **Role:** Low-paying candy symbol.
- **Subject:** An orange jelly bean.
- **Style:** Glossy candy painting.
- **Rendering:** Smooth painted render with a hard silhouette, no outline, glossy speculars.
- **Colour:** Measured: #f34e04, #fe9b07, #a92605 (mid-tone, vivid, warm).
- **Lighting:** Top light with a bright rim.
- **Ambience:** Bright and lucky.
- **Materials:** Glossy sugar.
- **Variants:** One, with a small copy.
- **Motion:** Idle, land and win.
- **Construction:** Spine 3.7.94 rig, 3 bones, over 2 pictures.
- **Skeleton (from the file):** Spine 3.7.94 · 3 bones · 2 slots · animations: idle (0.0 s), land (0.0 s), win (0.77 s)
- **Measured:** mid-tone, vivid, warm, medium contrast, hard-edged · brightness 46% · saturation 98% · contrast 48% · warm 100% / cool 0% · brighter towards: top-left (2)
- **Palette (measured):** #f34e04 orange 73%, #fe9b07 orange 15%, #a92605 red 6%, #ffd31f gold 3%

### Blue bear scatter

`scatter` · skeleton · 94 parts · largest 150×150 · sheet `sheets/scatter.webp`

- **Role:** The scatter: a blue gummy bear head (the paytable).
- **Subject:** A smiling blue gummy bear face on a gold tile, with coloured sparkles.
- **Style:** Glossy jelly character.
- **Rendering:** Smooth painted render with a hard silhouette, no outline, glossy speculars.
- **Colour:** Measured: #5ec7f1, #2a446d, #450303 (mid-tone, vivid, cool).
- **Lighting:** Top light with a bright rim.
- **Ambience:** Bright and lucky.
- **Materials:** Translucent gummy.
- **Variants:** One.
- **Motion:** Fall, idle and win.
- **Construction:** Spine 3.7.94 rig, 19 bones, over 94 pictures.
- **Skeleton (from the file):** Spine 3.7.94 · 19 bones · 19 slots · animations: fall (0.5 s), idle (1.0 s), win (2.0 s)
- **Measured:** mid-tone, vivid, cool, medium contrast · brightness 46% · saturation 74% · contrast 56% · warm 27% / cool 73% · brighter towards: top-left (6), top (4)
- **Palette (measured):** #5ec7f1 cyan 18%, #2a446d dark blue 16%, #450303 dark red 12%, #fedb06 gold 8%, #0c68c2 blue 8%, #060b1e black 8%

### Scatter back light

`scatter_back` · skeleton · 1 parts · largest 201×286 · sheet `sheets/scatter_back.webp`

- **Role:** Rainbow light behind a scatter.
- **Subject:** A rainbow ray burst.
- **Style:** Hand-painted VFX.
- **Rendering:** Pre-rendered frame sequences and glows, additive.
- **Colour:** Measured: #ead0ee (bright, muted, neutral).
- **Lighting:** Self-lit.
- **Ambience:** Lively.
- **Materials:** Light, fire, sparkle.
- **Variants:** One.
- **Motion:** Fall, idle, idle_win, win.
- **Construction:** Spine 3.7.94 rig, 13 bones, over 1 pictures.
- **Skeleton (from the file):** Spine 3.7.94 · 13 bones · 8 slots · animations: fall (0.5 s), idle (3.0 s), idle_win (2.0 s), win (1.0 s)
- **Measured:** bright, muted, neutral, low contrast, glow or soft effect · brightness 84% · saturation 13% · contrast 7% · warm 50% / cool 0%
- **Palette (measured):** #ead0ee light magenta 100%

### Rainbow bear super scatter

`super_scatter` · skeleton · 76 parts · largest 602×268 · sheet `sheets/super_scatter.webp`

- **Role:** The super scatter: 5 or more give 25 Super Free Spins (the paytable).
- **Subject:** A rainbow-coloured gummy bear face on a gold tile.
- **Style:** Glossy jelly character.
- **Rendering:** Smooth painted render with a hard silhouette, no outline, glossy speculars.
- **Colour:** Measured: #490709, #dc1cf3, #b42a0b (mid-tone, vivid, warm and cool mixed).
- **Lighting:** Top light with a bright rim.
- **Ambience:** Bright and lucky.
- **Materials:** Rainbow gummy.
- **Variants:** One.
- **Motion:** Idle, land and win.
- **Construction:** Spine 3.7.94 rig, 19 bones, over 76 pictures.
- **Skeleton (from the file):** Spine 3.7.94 · 19 bones · 18 slots · animations: idle (1.0 s), land (0.5 s), win (2.0 s)
- **Measured:** mid-tone, vivid, warm and cool mixed, high contrast · brightness 41% · saturation 76% · contrast 60% · warm 52% / cool 35% · brighter towards: top-left (5), top (5)
- **Palette (measured):** #490709 dark red 12%, #dc1cf3 magenta 9%, #b42a0b red 7%, #fbda09 gold 7%, #3a436a blue 6%, #090618 black 3%

### Multiplier coins

`coins` · skeleton · 392 parts · largest 607×385 · sheet `sheets/coins.webp`

- **Role:** The multiplier symbols of the free spins (inference from their values x2 to x1000).
- **Subject:** Round coins in blue, gold, green, silver, red, violet and rainbow, with stars and gummy bears.
- **Style:** Glossy treasure.
- **Rendering:** Painted gold with strong specular; additive flares.
- **Colour:** Measured: #452b2d, #674e4d, #1c1212 (mid-tone, saturated, warm and cool mixed).
- **Lighting:** Top light; self-lit flares.
- **Ambience:** Rewarding.
- **Materials:** Polished gold, enamel.
- **Variants:** One per colour; disabled states.
- **Motion:** Appear, collect, fall, idle, idle_disable and win (motion sheet).
- **Construction:** Spine 3.7.94 rig, 2 bones, over 392 pictures.
- **Skeleton (from the file):** Spine 3.7.94 · 2 bones · 18 slots · animations: appear (1.0 s), collect (0.5 s), fall (0.5 s), idle (1.97 s), idle_disable (0.0 s), win (2.0 s)
- **Measured:** mid-tone, saturated, warm and cool mixed, high contrast · brightness 41% · saturation 52% · contrast 72% · warm 66% / cool 22% · brighter towards: left (39), right (35), top-right (15)
- **Palette (measured):** #452b2d dark red 18%, #674e4d red 15%, #1c1212 black 13%, #927678 grey 10%, #f4f2ea light yellow 4%, #fbd00c gold 3%

### Multiplier coin

`multiplier` · skeleton · 30 parts · largest 220×220 · sheet `sheets/multiplier.webp`

- **Role:** A coin carrying a multiplier value.
- **Subject:** Coloured coins with gold rims and light streaks.
- **Style:** Glossy treasure.
- **Rendering:** Painted gold with strong specular; additive flares.
- **Colour:** Measured: #f0a80a, #bc2903, #fffefe (mid-tone, vivid, warm and cool mixed).
- **Lighting:** Top light; self-lit flares.
- **Ambience:** Rewarding.
- **Materials:** Polished gold, enamel.
- **Variants:** Several colours.
- **Motion:** Appear, collect, fall, idle, idle_disable.
- **Construction:** Spine 3.7.94 rig, 14 bones, over 30 pictures.
- **Skeleton (from the file):** Spine 3.7.94 · 14 bones · 15 slots · animations: appear (1.0 s), collect (0.5 s), fall (0.5 s), idle (4.0 s), idle_disable (0.0 s)
- **Measured:** mid-tone, vivid, warm and cool mixed, medium contrast, hard-edged, strong highlights · brightness 57% · saturation 82% · contrast 59% · warm 66% / cool 20% · brighter towards: top (1), top-right (1)
- **Palette (measured):** #f0a80a orange 29%, #bc2903 red 14%, #fffefe light orange 10%, #fde620 gold 8%, #289306 dark green 7%, #9130db purple 6%

### Multiplier back light

`multiplier_back` · skeleton · 2 parts · largest 230×229 · sheet `sheets/multiplier_back.webp`

- **Role:** Glow behind a multiplier coin.
- **Subject:** A rainbow disc and a pale glow.
- **Style:** Hand-painted VFX.
- **Rendering:** Pre-rendered frame sequences and glows, additive.
- **Colour:** Measured: #e0d2e4, #fdfc1a, #fdfdfb (bright, saturated, warm and cool mixed).
- **Lighting:** Self-lit.
- **Ambience:** Lively.
- **Materials:** Light, fire, sparkle.
- **Variants:** With the coin.
- **Motion:** Follows the coin.
- **Construction:** Spine 3.7.94 rig, 3 bones, over 2 pictures.
- **Skeleton (from the file):** Spine 3.7.94 · 3 bones · 2 slots · animations: appear (1.0 s), collect (0.5 s), fall (0.5 s), idle (4.0 s), idle_disable (0.0 s)
- **Measured:** bright, saturated, warm and cool mixed, medium contrast, glow or soft effect, strong highlights · brightness 84% · saturation 36% · contrast 30% · warm 47% / cool 36%
- **Palette (measured):** #e0d2e4 light purple 52%, #fdfc1a gold 16%, #fdfdfb light yellow 6%, #fdfc53 gold 5%, #74fcfb cyan 4%, #adfaf8 light cyan 2%

### Blue coin

`blue` · atlas · 1 parts · largest 180×180 · sheet `sheets/blue.webp`

- **Role:** A multiplier coin still.
- **Subject:** A blue coin with a gold rim and a star.
- **Style:** Glossy treasure.
- **Rendering:** Painted gold with strong specular; additive flares.
- **Colour:** Measured: #126de4, #fada28, #e8a80c (mid-tone, vivid, warm and cool mixed).
- **Lighting:** Top light; self-lit flares.
- **Ambience:** Rewarding.
- **Materials:** Polished gold, enamel.
- **Variants:** One.
- **Motion:** None of its own.
- **Construction:** 1 picture(s).
- **Measured:** mid-tone, vivid, warm and cool mixed, high contrast, hard-edged · brightness 49% · saturation 85% · contrast 64% · warm 33% / cool 66%
- **Palette (measured):** #126de4 blue 51%, #fada28 gold 15%, #e8a80c orange 7%, #0e4ba2 blue 3%, #be7f14 orange 3%, #981700 dark red 3%

### Green coin

`green` · atlas · 1 parts · largest 180×180 · sheet `sheets/green.webp`

- **Role:** A multiplier coin still.
- **Subject:** A green coin with a gold rim and a star.
- **Style:** Glossy treasure.
- **Rendering:** Painted gold with strong specular; additive flares.
- **Colour:** Measured: #289306, #fbda25, #dda30b (mid-tone, vivid, warm and cool mixed).
- **Lighting:** Top light; self-lit flares.
- **Ambience:** Rewarding.
- **Materials:** Polished gold, enamel.
- **Variants:** One.
- **Motion:** None of its own.
- **Construction:** 1 picture(s).
- **Measured:** mid-tone, vivid, warm and cool mixed, high contrast, hard-edged · brightness 52% · saturation 94% · contrast 63% · warm 36% / cool 32%
- **Palette (measured):** #289306 dark green 54%, #fbda25 gold 15%, #dda30b orange 11%, #174e00 dark green 5%, #81d217 green 4%, #6b6e03 brown 3%

### Grey coin

`grey` · atlas · 1 parts · largest 180×180 · sheet `sheets/grey.webp`

- **Role:** A multiplier coin still.
- **Subject:** A grey coin with a gold rim and a star.
- **Style:** Glossy treasure.
- **Rendering:** Painted gold with strong specular; additive flares.
- **Colour:** Measured: #f0a408, #cb5a03, #fee431 (bright, vivid, warm).
- **Lighting:** Top light; self-lit flares.
- **Ambience:** Rewarding.
- **Materials:** Polished gold, enamel.
- **Variants:** One.
- **Motion:** None of its own.
- **Construction:** 1 picture(s).
- **Measured:** bright, vivid, warm, medium contrast, hard-edged · brightness 63% · saturation 95% · contrast 57% · warm 100% / cool 0%
- **Palette (measured):** #f0a408 orange 68%, #cb5a03 orange 14%, #fee431 gold 12%, #981f00 dark red 5%

### Silver coin

`mult` · atlas · 1 parts · largest 156×156 · sheet `sheets/mult.webp`

- **Role:** A multiplier coin still.
- **Subject:** A silver coin with a clover-like mark.
- **Style:** Glossy treasure.
- **Rendering:** Painted gold with strong specular; additive flares.
- **Colour:** Measured: #848b90, #b9bec3, #e7b00b (mid-tone, saturated, warm).
- **Lighting:** Top light; self-lit flares.
- **Ambience:** Rewarding.
- **Materials:** Polished gold, enamel.
- **Variants:** One.
- **Motion:** None of its own.
- **Construction:** 1 picture(s).
- **Measured:** mid-tone, saturated, warm, medium contrast, hard-edged · brightness 59% · saturation 28% · contrast 49% · warm 92% / cool 4%
- **Palette (measured):** #848b90 grey 50%, #b9bec3 grey 14%, #e7b00b gold 12%, #5e6159 grey 8%, #dbdee2 white 5%, #a77b19 brown 3%

### Red coin

`red` · atlas · 1 parts · largest 180×180 · sheet `sheets/red.webp`

- **Role:** A multiplier coin still.
- **Subject:** A red coin with a gold rim and a star.
- **Style:** Glossy treasure.
- **Rendering:** Painted gold with strong specular; additive flares.
- **Colour:** Measured: #dc1109, #fcd826, #f94d30 (mid-tone, vivid, warm).
- **Lighting:** Top light; self-lit flares.
- **Ambience:** Rewarding.
- **Materials:** Polished gold, enamel.
- **Variants:** One.
- **Motion:** None of its own.
- **Construction:** 1 picture(s).
- **Measured:** mid-tone, vivid, warm, high contrast, hard-edged · brightness 43% · saturation 90% · contrast 70% · warm 100% / cool 0% · brighter towards: top-right (1)
- **Palette (measured):** #dc1109 red 44%, #fcd826 gold 16%, #f94d30 red 15%, #e49c11 orange 11%, #921700 dark red 5%, #fa8655 orange 4%

### Rainbow bear coin

`super` · atlas · 1 parts · largest 130×153 · sheet `sheets/super.webp`

- **Role:** The super coin still.
- **Subject:** A rainbow gummy bear face coin.
- **Style:** Glossy treasure.
- **Rendering:** Painted gold with strong specular; additive flares.
- **Colour:** Measured: #580b06, #c2280a, #fbeb12 (mid-tone, vivid, warm and cool mixed).
- **Lighting:** Top light; self-lit flares.
- **Ambience:** Rewarding.
- **Materials:** Polished gold, enamel.
- **Variants:** One.
- **Motion:** None of its own.
- **Construction:** 1 picture(s).
- **Measured:** mid-tone, vivid, warm and cool mixed, high contrast, hard-edged, strong highlights · brightness 46% · saturation 78% · contrast 85% · warm 64% / cool 28% · brighter towards: top (1)
- **Palette (measured):** #580b06 dark red 15%, #c2280a red 13%, #fbeb12 gold 8%, #f25d0d orange 5%, #f8f2ee light orange 4%, #42d6f5 cyan 4%

### Violet coin

`violet` · atlas · 1 parts · largest 180×180 · sheet `sheets/violet.webp`

- **Role:** A multiplier coin still.
- **Subject:** A violet coin with a gold rim and a star.
- **Style:** Glossy treasure.
- **Rendering:** Painted gold with strong specular; additive flares.
- **Colour:** Measured: #8e2dd7, #fcda2c, #e5a80e (mid-tone, vivid, warm and cool mixed).
- **Lighting:** Top light; self-lit flares.
- **Ambience:** Rewarding.
- **Materials:** Polished gold, enamel.
- **Variants:** One.
- **Motion:** None of its own.
- **Construction:** 1 picture(s).
- **Measured:** mid-tone, vivid, warm and cool mixed, high contrast, hard-edged · brightness 44% · saturation 78% · contrast 69% · warm 37% / cool 60%
- **Palette (measured):** #8e2dd7 purple 48%, #fcda2c gold 13%, #e5a80e orange 8%, #bd63f8 purple 5%, #691792 purple 5%, #951904 dark red 4%

### Coin set

`coins_super` · atlas · 1 parts · largest 473×301 · sheet `sheets/coins_super.webp`

- **Role:** Picture of the multiplier coins.
- **Subject:** Coins marked x15, x20, x50, x1000 and x500 in violet, green, gold, rainbow and silver.
- **Style:** Glossy treasure.
- **Rendering:** Painted gold with strong specular; additive flares.
- **Colour:** Measured: #f8cb0b, #700c08, #e88a0c (mid-tone, vivid, warm and cool mixed).
- **Lighting:** Top light; self-lit flares.
- **Ambience:** Rewarding.
- **Materials:** Polished gold, enamel.
- **Variants:** One.
- **Motion:** None of its own.
- **Construction:** 1 picture(s).
- **Measured:** mid-tone, vivid, warm and cool mixed, high contrast · brightness 50% · saturation 78% · contrast 82% · warm 70% / cool 22% · brighter towards: right (1)
- **Palette (measured):** #f8cb0b gold 18%, #700c08 dark red 9%, #e88a0c orange 9%, #ebf0f0 light cyan 6%, #ac1e0b red 6%, #4b4c78 blue 5%

### Three bear scatters

`regular_scatter` · atlas · 1 parts · largest 602×269 · sheet `sheets/regular_scatter.webp`

- **Role:** Picture of the scatters (paytable or pop-up).
- **Subject:** Three smiling blue gummy bear heads.
- **Style:** Glossy jelly character.
- **Rendering:** Smooth painted render with a hard silhouette, no outline, glossy speculars.
- **Colour:** Measured: #0cb5f6, #076cd7, #5f110c (mid-tone, vivid, cool).
- **Lighting:** Top light with a bright rim.
- **Ambience:** Bright and lucky.
- **Variants:** One.
- **Motion:** None of its own.
- **Construction:** 1 picture(s).
- **Measured:** mid-tone, vivid, cool, high contrast, hard-edged · brightness 51% · saturation 84% · contrast 74% · warm 28% / cool 72% · brighter towards: top (1)
- **Palette (measured):** #0cb5f6 cyan 34%, #076cd7 blue 13%, #5f110c dark red 9%, #b43507 brown 8%, #1df7fc cyan 7%, #5cf1f9 cyan 4%


## Characters

Mascots and full-figure character art, as skeletons and as painted poses.

### Sugar Teddy

`Teddy_Character` · skeleton · 117 parts · largest 300×315 · sheet `sheets/Teddy_Character.webp`

- **Role:** The game's character: a gummy bear left of the board, on a heap of gold and candy.
- **Subject:** A translucent blue gummy bear; the sheet holds its body parts in blue, green and red (three colour versions) and a gold coin.
- **Style:** Glossy jelly character.
- **Rendering:** Smooth painted render with a hard silhouette, no outline, glossy speculars.
- **Colour:** Measured: #ac0202, #0674f9, #068508 (mid-tone, vivid, warm and cool mixed).
- **Lighting:** Top light with a bright rim.
- **Ambience:** Bright and lucky.
- **Materials:** Translucent gummy with bright speculars.
- **Variants:** Three colours (blue, green, red: the paytable shows all three).
- **Motion:** Coin receive, coin throw, breathing, blinking, idles, jumps and runs (motion sheet).
- **Construction:** Spine 3.7.94 rig, 65 bones, over 117 pictures.
- **Skeleton (from the file):** Spine 3.7.94 · 65 bones · 29 slots · animations: coin_receive (1.5 s), coin_throw (1.5 s), idle_01_breathe (2.0 s), idle_01_breathe+blink (2.0 s), idle_02 (2.0 s), idle_03 (2.0 s), jump_1 (1.0 s), jump_2 (1.0 s), run (1.0 s), run_fast (0.67 s), skin_transition (0.5 s), win_01 (2.0 s), win_02 (2.0 s)
- **Measured:** mid-tone, vivid, warm and cool mixed, medium contrast, hard-edged · brightness 43% · saturation 80% · contrast 54% · warm 34% / cool 43% · brighter towards: top-left (39), top (10), bottom-left (9)
- **Palette (measured):** #ac0202 red 14%, #0674f9 blue 14%, #068508 dark green 13%, #f5f7f6 white 7%, #f40f05 red 6%, #0ce60f green 6%

### Rainbow Teddy

`popup_teddy_character` · atlas · 1 parts · largest 309×363 · sheet `sheets/popup_teddy_character.webp`

- **Role:** The bear on the buy pop-up.
- **Subject:** A rainbow gummy bear standing.
- **Style:** Glossy jelly character.
- **Rendering:** Smooth painted render with a hard silhouette, no outline, glossy speculars.
- **Colour:** Measured: #f87e06, #e42507, #fae50d (mid-tone, vivid, warm and cool mixed).
- **Lighting:** Top light with a bright rim.
- **Ambience:** Bright and lucky.
- **Materials:** Rainbow gummy.
- **Variants:** One.
- **Motion:** None of its own.
- **Construction:** 1 picture(s).
- **Measured:** mid-tone, vivid, warm and cool mixed, high contrast · brightness 50% · saturation 88% · contrast 71% · warm 57% / cool 35%
- **Palette (measured):** #f87e06 orange 19%, #e42507 red 12%, #fae50d gold 10%, #0c98f1 blue 8%, #0953b6 blue 7%, #1f0a11 black 2%


## Logo and title

The game's own wordmark.

### Game icon

`icon` · atlas · 1 parts · largest 16×16 · sheet `sheets/icon.webp`

- **Role:** Small icon.
- **Subject:** A tiny thumbnail.
- **Style:** Promotional key art.
- **Rendering:** Painted composite.
- **Colour:** Measured: #262f0b, #31813e, #644648 (mid-tone, vivid, warm and cool mixed).
- **Lighting:** Radiant.
- **Ambience:** Inviting.
- **Materials:** Gold and colour.
- **Variants:** One.
- **Motion:** None of its own.
- **Construction:** 1 picture(s).
- **Measured:** mid-tone, vivid, warm and cool mixed, high contrast, hard-edged · brightness 46% · saturation 63% · contrast 63% · warm 40% / cool 37%
- **Palette (measured):** #262f0b black 10%, #31813e green 9%, #644648 red 8%, #6f6e8c blue 6%, #16bc11 green 5%, #9179d7 purple 5%

### Sugar Teddy logo

`logo` · skeleton · 219 parts · largest 342×350 · sheet `sheets/logo.webp`

- **Role:** The title.
- **Subject:** SUGAR in rainbow letters over TEDDY in gold on a coloured plate, with sparkles.
- **Style:** Bubbly candy title.
- **Rendering:** Painted gold with strong specular; additive flares.
- **Colour:** Measured: #fae9f4, #d7bdca, #a46e94 (mid-tone, saturated, warm and cool mixed).
- **Lighting:** Top light; self-lit flares.
- **Ambience:** Rewarding.
- **Materials:** Candy, gold.
- **Variants:** One.
- **Motion:** Idle and action.
- **Construction:** Spine 3.7.94 rig, 2 bones, over 219 pictures.
- **Skeleton (from the file):** Spine 3.7.94 · 2 bones · 3 slots · animations: action (1.9 s), idle (1.9 s)
- **Measured:** mid-tone, saturated, warm and cool mixed, high contrast, glow or soft effect, strong highlights · brightness 59% · saturation 42% · contrast 66% · warm 60% / cool 8% · brighter towards: left (5), top (2), bottom (2)
- **Palette (measured):** #fae9f4 light magenta 22%, #d7bdca light magenta 19%, #a46e94 magenta 8%, #160512 black 8%, #46113d dark magenta 7%, #712d62 magenta 5%

### Loading picture (landscape)

`fp_landscape` · atlas · 1 parts · largest 2000×2000 · sheet `sheets/fp_landscape.webp`

- **Role:** Key art while loading.
- **Subject:** The logo, multiplier coins and the WIN UP TO x20,000 board on a rainbow swirl.
- **Style:** Promotional key art.
- **Rendering:** Painted composite.
- **Colour:** Measured: #f9d206, #f79719, #29d712 (mid-tone, vivid, warm and cool mixed).
- **Lighting:** Radiant.
- **Ambience:** Inviting.
- **Materials:** Gold and colour.
- **Variants:** One.
- **Motion:** None of its own.
- **Construction:** 1 picture(s).
- **Measured:** mid-tone, vivid, warm and cool mixed, medium contrast, hard-edged · brightness 59% · saturation 91% · contrast 46% · warm 67% / cool 23%
- **Palette (measured):** #f9d206 gold 28%, #f79719 orange 17%, #29d712 green 11%, #f21308 red 5%, #412b87 blue 4%, #029bef blue 4%

### Loading picture (portrait)

`fp_portret` · atlas · 1 parts · largest 2000×2000 · sheet `sheets/fp_portret.webp`

- **Role:** Key art for upright phones.
- **Subject:** The logo, coins and board on a rainbow swirl.
- **Style:** Promotional key art.
- **Rendering:** Painted composite.
- **Colour:** Measured: #f9c609, #ef8c17, #0293e7 (mid-tone, vivid, warm and cool mixed).
- **Lighting:** Radiant.
- **Ambience:** Inviting.
- **Materials:** Gold and colour.
- **Variants:** One.
- **Motion:** None of its own.
- **Construction:** 1 picture(s).
- **Measured:** mid-tone, vivid, warm and cool mixed, medium contrast, hard-edged · brightness 50% · saturation 91% · contrast 47% · warm 60% / cool 32%
- **Palette (measured):** #f9c609 gold 20%, #ef8c17 orange 15%, #0293e7 blue 8%, #0574a9 cyan 8%, #23cd16 green 6%, #e61408 red 5%

### Logo still (landscape)

`game_logo_landscape` · atlas · 1 parts · largest 195×168 · sheet `sheets/game_logo_landscape.webp`

- **Role:** The logo as a picture.
- **Subject:** SUGAR TEDDY with x1000 below.
- **Style:** Promotional key art.
- **Rendering:** Painted composite.
- **Colour:** Measured: #da5d57, #fccd11, #feeab9 (mid-tone, vivid, warm).
- **Lighting:** Radiant.
- **Ambience:** Inviting.
- **Materials:** Gold and colour.
- **Variants:** One.
- **Motion:** None of its own.
- **Construction:** 1 picture(s).
- **Measured:** mid-tone, vivid, warm, high contrast, hard-edged, strong highlights · brightness 53% · saturation 75% · contrast 85% · warm 82% / cool 10% · brighter towards: top (1)
- **Palette (measured):** #da5d57 red 16%, #fccd11 gold 16%, #feeab9 light orange 13%, #6e0b0a dark red 12%, #e45d09 orange 7%, #ae1068 magenta 6%

### Logo still (portrait)

`game_logo_portrait` · atlas · 1 parts · largest 389×158 · sheet `sheets/game_logo_portrait.webp`

- **Role:** The logo as a picture.
- **Subject:** x1000 over SUGAR TEDDY in one line.
- **Style:** Promotional key art.
- **Rendering:** Painted composite.
- **Colour:** Measured: #fbcd0f, #fbe7b7, #d45956 (mid-tone, vivid, warm).
- **Lighting:** Radiant.
- **Ambience:** Inviting.
- **Materials:** Gold and colour.
- **Variants:** One.
- **Motion:** None of its own.
- **Construction:** 1 picture(s).
- **Measured:** mid-tone, vivid, warm, high contrast, hard-edged, strong highlights · brightness 56% · saturation 72% · contrast 82% · warm 85% / cool 8% · brighter towards: top (1)
- **Palette (measured):** #fbcd0f gold 16%, #fbe7b7 light orange 16%, #d45956 red 13%, #831713 dark red 11%, #ee770c orange 5%, #e2a086 orange 5%


## Win celebrations and banners

Big-win tiers, feature intro and outro banners, prize bursts.

### Burst

`burst_fx` · skeleton · 15 parts · largest 161×167 · sheet `sheets/burst_fx.webp`

- **Role:** A pop as candies are removed (inference).
- **Subject:** A violet sparkle ring.
- **Style:** Hand-painted VFX.
- **Rendering:** Pre-rendered frame sequences and glows, additive.
- **Colour:** Measured: #9e429c, #441a44, #f1c8f2 (mid-tone, saturated, warm and cool mixed).
- **Lighting:** Self-lit.
- **Ambience:** Lively.
- **Materials:** Light, fire, sparkle.
- **Variants:** One.
- **Motion:** One animation.
- **Construction:** Spine 3.7.94 rig, 2 bones, over 15 pictures.
- **Skeleton (from the file):** Spine 3.7.94 · 2 bones · 1 slots · animations: burst_fx (1.0 s)
- **Measured:** mid-tone, saturated, warm and cool mixed, medium contrast, glow or soft effect · brightness 34% · saturation 52% · contrast 52% · warm 50% / cool 0% · brighter towards: top-left (3), left (1)
- **Palette (measured):** #9e429c magenta 35%, #441a44 dark magenta 32%, #f1c8f2 light magenta 11%, #d18dcf magenta 10%, #0f050f black 7%, #763675 magenta 5%

### +5 pop-up

`respin_popup` · skeleton · 8 parts · largest 512×256 · sheet `sheets/respin_popup.webp`

- **Role:** The burst for extra spins.
- **Subject:** A golden +5 in a white light burst with a ring.
- **Style:** Hand-painted VFX.
- **Rendering:** Pre-rendered frame sequences and glows, additive.
- **Colour:** Measured: #fffbe4, #fff004, #fd9c52 (bright, saturated, warm).
- **Lighting:** Self-lit.
- **Ambience:** Lively.
- **Materials:** Light, fire, sparkle.
- **Variants:** One.
- **Motion:** Start.
- **Construction:** Spine 3.7.94 rig, 12 bones, over 8 pictures.
- **Skeleton (from the file):** Spine 3.7.94 · 12 bones · 14 slots · animations: start (2.0 s)
- **Measured:** bright, saturated, warm, medium contrast, glow or soft effect, strong highlights · brightness 78% · saturation 57% · contrast 34% · warm 100% / cool 0%
- **Palette (measured):** #fffbe4 light gold 34%, #fff004 gold 19%, #fd9c52 orange 16%, #f99208 orange 9%, #a5261a red 8%, #ffeba2 light gold 7%

### +5 FREE SPINS burst

`retrigger` · skeleton · 3 parts · largest 957×935 · sheet `sheets/retrigger.webp`

- **Role:** The retrigger celebration.
- **Subject:** +5 FREE SPINS in gold and red over a rainbow star burst.
- **Style:** Hand-painted VFX.
- **Rendering:** Pre-rendered frame sequences and glows, additive.
- **Colour:** Measured: #640507, #0f050c, #af03ae (mid-tone, vivid, warm and cool mixed).
- **Lighting:** Self-lit.
- **Ambience:** Lively.
- **Materials:** Light, fire, sparkle.
- **Variants:** One.
- **Motion:** Retrigger.
- **Construction:** Spine 3.7.94 rig, 7 bones, over 3 pictures.
- **Skeleton (from the file):** Spine 3.7.94 · 7 bones · 7 slots · animations: retrigger (2.0 s)
- **Measured:** mid-tone, vivid, warm and cool mixed, high contrast, glow or soft effect · brightness 36% · saturation 83% · contrast 65% · warm 56% / cool 32% · brighter towards: top (1), bottom-left (1)
- **Palette (measured):** #640507 dark red 10%, #0f050c black 9%, #af03ae magenta 7%, #ba0e0c red 6%, #fde911 gold 5%, #ed9d0b orange 4%

### Treasure heap

`Growing_Feature` · skeleton · 94 parts · largest 906×318 · sheet `sheets/Growing_Feature.webp`

- **Role:** The heap of gold and candy under the bear that grows (inference from its hit/receive animations by step).
- **Subject:** A mound of gold coins and coloured gems with sparkles.
- **Style:** Glossy treasure.
- **Rendering:** Painted gold with strong specular; additive flares.
- **Colour:** Measured: #e5980f, #fde84c, #b44b09 (mid-tone, vivid, warm).
- **Lighting:** Top light; self-lit flares.
- **Ambience:** Rewarding.
- **Materials:** Polished gold, enamel.
- **Variants:** Growth steps for landscape and portrait.
- **Motion:** Hit, idle and receive per step.
- **Construction:** Spine 3.7.94 rig, 59 bones, over 94 pictures.
- **Skeleton (from the file):** Spine 3.7.94 · 59 bones · 71 slots · animations: landscape_0_hit (1.0 s), landscape_0_idle (1.0 s), landscape_0_receive (1.0 s), landscape_1_hit (1.0 s), landscape_1_idle (1.0 s), landscape_1_receive (1.0 s), landscape_2_hit (1.0 s), landscape_2_idle (1.0 s), landscape_2_receive (1.0 s), landscape_3_hit (1.0 s), landscape_3_idle (1.0 s), landscape_3_receive (1.0 s), landscape_4_hit (1.0 s), landscape_4_idle (1.0 s), landscape_4_receive (1.0 s), landscape_5_hit (1.0 s), landscape_5_idle (1.0 s), landscape_5_receive (1.0 s), landscape_6_hit (1.0 s), landscape_6_idle (1.0 s), landscape_6_receive (1.0 s), landscape_7_idle (1.0 s), landscape_7_receive (1.0 s), portrait_0_hit (1.0 s), portrait_0_idle (1.0 s), portrait_0_receive (1.0 s), portrait_1_hit (1.0 s), portrait_1_idle (1.0 s), portrait_1_receive (1.0 s), portrait_2_hit (1.0 s), portrait_2_idle (1.0 s), portrait_2_receive (1.0 s), portrait_3_hit (1.0 s), portrait_3_idle (1.0 s), portrait_3_receive (1.0 s), portrait_4_hit (1.0 s), portrait_4_idle (1.0 s), portrait_4_receive (1.0 s), portrait_5_hit (1.0 s), portrait_5_idle (1.0 s), portrait_5_receive (1.0 s), portrait_6_hit (1.0 s), portrait_6_idle (1.0 s), portrait_6_receive (1.0 s), portrait_7_idle (1.0 s), portrait_7_receive (1.0 s)
- **Measured:** mid-tone, vivid, warm, medium contrast, strong highlights · brightness 62% · saturation 84% · contrast 48% · warm 88% / cool 10% · brighter towards: top (3)
- **Palette (measured):** #e5980f orange 44%, #fde84c gold 15%, #b44b09 brown 13%, #fbd513 gold 3%, #f9ae4e orange 3%, #fef899 light gold 2%

### Big win

`bigwin` · skeleton · 14 parts · largest 957×935 · sheet `sheets/bigwin.webp`

- **Role:** The win celebration.
- **Subject:** TOTAL WIN, EPIC WIN, MEGA WIN, SUPER WIN and BIG WIN lettering over a rainbow burst.
- **Style:** Candy win lettering on a rainbow burst.
- **Rendering:** Pre-rendered frame sequences and glows, additive.
- **Colour:** Measured: #0f0e0b, #dfdedd, #888887 (mid-tone, vivid, warm and cool mixed).
- **Lighting:** Self-lit.
- **Ambience:** Lively.
- **Materials:** Light, fire, sparkle.
- **Variants:** Big, super, mega, epic and total, each with a turbo version.
- **Motion:** Ten animations.
- **Construction:** Spine 3.7.94 rig, 22 bones, over 14 pictures.
- **Skeleton (from the file):** Spine 3.7.94 · 22 bones · 19 slots · animations: big_win (7.0 s), epic_win (10.0 s), mega_win (10.0 s), super_win (8.0 s), total_win (10.0 s), turbo_big_win (4.0 s), turbo_epic_win (4.0 s), turbo_mega_win (4.0 s), turbo_super_win (4.0 s), turbo_total_win (4.0 s)
- **Measured:** mid-tone, vivid, warm and cool mixed, medium contrast · brightness 40% · saturation 62% · contrast 59% · warm 36% / cool 26% · brighter towards: top (5), bottom-left (1)
- **Palette (measured):** #0f0e0b black 9%, #dfdedd white 9%, #888887 grey 8%, #600407 dark red 8%, #333335 grey 7%, #b40a08 red 4%

### Particle big win dust particles

`particle_big_win_dust_particles` · atlas · 1 parts · largest 64×64 · sheet `sheets/particle_big_win_dust_particles.webp`

- **Role:** A particle sprite.
- **Subject:** A small soft dot or bubble of light.
- **Style:** Hand-painted VFX.
- **Rendering:** Pre-rendered frame sequences and glows, additive.
- **Colour:** Measured: #9e9e9e, #cfcfcf (bright, muted, neutral).
- **Lighting:** Self-lit.
- **Ambience:** Lively.
- **Materials:** Light, fire, sparkle.
- **Variants:** One.
- **Motion:** None of its own.
- **Construction:** 1 picture(s).
- **Measured:** bright, muted, neutral, low contrast, glow or soft effect · brightness 62% · saturation 0% · contrast 14% · warm 0% / cool 0%
- **Palette (measured):** #9e9e9e grey 97%, #cfcfcf grey 3%

### Win pop-up shade

`win_popup` · atlas · 1 parts · largest 2×2 · sheet `sheets/win_popup.webp`

- **Role:** A dark overlay (inference).
- **Subject:** A flat dark panel.
- **Style:** None (technical piece).
- **Rendering:** Flat.
- **Colour:** Measured: #1e0000 (dark, vivid, neutral).
- **Lighting:** None.
- **Ambience:** Neutral.
- **Materials:** None.
- **Variants:** One.
- **Motion:** None of its own.
- **Construction:** 1 picture(s).
- **Measured:** dark, vivid, neutral, low contrast, hard-edged · brightness 2% · saturation 100% · contrast 1% · warm 0% / cool 0%
- **Palette (measured):** #1e0000 black 100%


## Effects

Frame sequences, glows, particles and transitions.

### Coin shower transition

`transitions` · skeleton · 26 parts · largest 957×935 · sheet `sheets/transitions.webp`

- **Role:** The transition into the free spins.
- **Subject:** Gold coins showering over a gold gradient, with flares.
- **Style:** Hand-painted VFX.
- **Rendering:** Pre-rendered frame sequences and glows, additive.
- **Colour:** Measured: #f4ac31, #d5bc4e, #322a1a (bright, vivid, warm).
- **Lighting:** Self-lit.
- **Ambience:** Lively.
- **Materials:** Light, fire, sparkle.
- **Variants:** Landscape and portrait.
- **Motion:** Two animations.
- **Construction:** Spine 3.7.94 rig, 136 bones, over 26 pictures.
- **Skeleton (from the file):** Spine 3.7.94 · 136 bones · 125 slots · animations: transition_landscape (2.17 s), transition_portrait (2.17 s)
- **Measured:** bright, vivid, warm, medium contrast, hard-edged · brightness 63% · saturation 74% · contrast 34% · warm 91% / cool 0%
- **Palette (measured):** #f4ac31 orange 59%, #d5bc4e gold 10%, #322a1a brown 7%, #f9de0a gold 6%

### Free spins panel light

`free_spins_panel_fx` · skeleton · 2 parts · largest 164×164 · sheet `sheets/free_spins_panel_fx.webp`

- **Role:** Light on the free spins panel.
- **Subject:** Gold streaks and flares.
- **Style:** Hand-painted VFX.
- **Rendering:** Pre-rendered frame sequences and glows, additive.
- **Colour:** Measured: #fe9d13, #feeb32, #fd4e03 (bright, vivid, warm).
- **Lighting:** Self-lit.
- **Ambience:** Lively.
- **Materials:** Light, fire, sparkle.
- **Variants:** One.
- **Motion:** One animation.
- **Construction:** Spine 3.7.94 rig, 5 bones, over 2 pictures.
- **Skeleton (from the file):** Spine 3.7.94 · 5 bones · 4 slots · animations: animation (0.67 s)
- **Measured:** bright, vivid, warm, medium contrast, glow or soft effect, strong highlights · brightness 70% · saturation 88% · contrast 32% · warm 100% / cool 0%
- **Palette (measured):** #fe9d13 orange 71%, #feeb32 gold 18%, #fd4e03 orange 5%, #fdee7d gold 3%

### Board

`reel_glow` · skeleton · 3 parts · largest 963×723 · sheet `sheets/reel_glow.webp`

- **Role:** The 6x5 board.
- **Subject:** A violet panel with thin columns in a red-gold rope frame.
- **Style:** Clean bevelled casino game interface.
- **Rendering:** Painted bevel and lettering.
- **Colour:** Measured: #c69701, #350137, #a81b08 (mid-tone, vivid, warm).
- **Lighting:** Rim glow.
- **Ambience:** Functional.
- **Materials:** Violet glass, candy-cane rope.
- **Variants:** One.
- **Motion:** Glow.
- **Construction:** Spine 3.7.94 rig, 4 bones, over 3 pictures.
- **Skeleton (from the file):** Spine 3.7.94 · 4 bones · 3 slots · animations: glow (1.0 s)
- **Measured:** mid-tone, vivid, warm, medium contrast, hard-edged · brightness 34% · saturation 99% · contrast 32% · warm 74% / cool 10%
- **Palette (measured):** #c69701 gold 48%, #350137 black 42%, #a81b08 red 3%, #fdc007 gold 2%

### Cell marker

`cell` · atlas · 1 parts · largest 152×128 · sheet `sheets/cell.webp`

- **Role:** A technical cell mark.
- **Subject:** A dark square with a red cross.
- **Style:** None (technical piece).
- **Rendering:** Flat.
- **Colour:** Measured: #030000, #e40a0c, #680101 (dark, vivid, warm).
- **Lighting:** None.
- **Ambience:** Neutral.
- **Materials:** None.
- **Variants:** One.
- **Motion:** None of its own.
- **Construction:** 1 picture(s).
- **Measured:** dark, vivid, warm, low contrast, hard-edged · brightness 3% · saturation 67% · contrast 23% · warm 100% / cool 0%
- **Palette (measured):** #030000 black 86%, #e40a0c red 10%, #680101 dark red 2%, #b51012 red 2%

### Smoke puff frames 00

`00` · atlas · 6 parts · largest 128×128 · sheet `sheets/00.webp`

- **Role:** One step of a smoke puff sequence (inference).
- **Subject:** A soft white smoke ball.
- **Style:** Hand-painted VFX.
- **Rendering:** Pre-rendered frame sequences and glows, additive.
- **Colour:** Measured: #dad6d4 (bright, muted, neutral).
- **Lighting:** Self-lit.
- **Ambience:** Lively.
- **Materials:** Light, fire, sparkle.
- **Variants:** A few frames.
- **Motion:** A frame sequence.
- **Construction:** 6 picture(s).
- **Measured:** bright, muted, neutral, low contrast, strong highlights · brightness 84% · saturation 3% · contrast 18% · warm 0% / cool 0%
- **Palette (measured):** #dad6d4 grey 100%

### Smoke puff frames 01

`01` · atlas · 6 parts · largest 128×128 · sheet `sheets/01.webp`

- **Role:** One step of a smoke puff sequence (inference).
- **Subject:** A soft white smoke ball.
- **Style:** Hand-painted VFX.
- **Rendering:** Pre-rendered frame sequences and glows, additive.
- **Colour:** Measured: #dad6d3 (bright, muted, neutral).
- **Lighting:** Self-lit.
- **Ambience:** Lively.
- **Materials:** Light, fire, sparkle.
- **Variants:** A few frames.
- **Motion:** A frame sequence.
- **Construction:** 6 picture(s).
- **Measured:** bright, muted, neutral, low contrast, strong highlights · brightness 84% · saturation 3% · contrast 18% · warm 0% / cool 0%
- **Palette (measured):** #dad6d3 grey 100%

### Smoke puff frames 02

`02` · atlas · 4 parts · largest 128×128 · sheet `sheets/02.webp`

- **Role:** One step of a smoke puff sequence (inference).
- **Subject:** A soft white smoke ball.
- **Style:** Hand-painted VFX.
- **Rendering:** Pre-rendered frame sequences and glows, additive.
- **Colour:** Measured: #dad6d3 (bright, muted, neutral).
- **Lighting:** Self-lit.
- **Ambience:** Lively.
- **Materials:** Light, fire, sparkle.
- **Variants:** A few frames.
- **Motion:** A frame sequence.
- **Construction:** 4 picture(s).
- **Measured:** bright, muted, neutral, low contrast, strong highlights · brightness 84% · saturation 3% · contrast 18% · warm 0% / cool 0%
- **Palette (measured):** #dad6d3 grey 100%

### Smoke puff frames 03

`03` · atlas · 3 parts · largest 128×128 · sheet `sheets/03.webp`

- **Role:** One step of a smoke puff sequence (inference).
- **Subject:** A soft white smoke ball.
- **Style:** Hand-painted VFX.
- **Rendering:** Pre-rendered frame sequences and glows, additive.
- **Colour:** Measured: #dad5d3 (bright, muted, neutral).
- **Lighting:** Self-lit.
- **Ambience:** Lively.
- **Materials:** Light, fire, sparkle.
- **Variants:** A few frames.
- **Motion:** A frame sequence.
- **Construction:** 3 picture(s).
- **Measured:** bright, muted, neutral, low contrast, strong highlights · brightness 84% · saturation 3% · contrast 18% · warm 0% / cool 0%
- **Palette (measured):** #dad5d3 grey 100%

### Smoke puff frames 04

`04` · atlas · 3 parts · largest 128×128 · sheet `sheets/04.webp`

- **Role:** One step of a smoke puff sequence (inference).
- **Subject:** A soft white smoke ball.
- **Style:** Hand-painted VFX.
- **Rendering:** Pre-rendered frame sequences and glows, additive.
- **Colour:** Measured: #d9d5d2 (bright, muted, neutral).
- **Lighting:** Self-lit.
- **Ambience:** Lively.
- **Materials:** Light, fire, sparkle.
- **Variants:** A few frames.
- **Motion:** A frame sequence.
- **Construction:** 3 picture(s).
- **Measured:** bright, muted, neutral, low contrast, strong highlights · brightness 84% · saturation 3% · contrast 18% · warm 0% / cool 0%
- **Palette (measured):** #d9d5d2 grey 100%

### Smoke puff frames 05

`05` · atlas · 3 parts · largest 128×128 · sheet `sheets/05.webp`

- **Role:** One step of a smoke puff sequence (inference).
- **Subject:** A soft white smoke ball.
- **Style:** Hand-painted VFX.
- **Rendering:** Pre-rendered frame sequences and glows, additive.
- **Colour:** Measured: #d9d5d2 (bright, muted, neutral).
- **Lighting:** Self-lit.
- **Ambience:** Lively.
- **Materials:** Light, fire, sparkle.
- **Variants:** A few frames.
- **Motion:** A frame sequence.
- **Construction:** 3 picture(s).
- **Measured:** bright, muted, neutral, low contrast, strong highlights · brightness 84% · saturation 3% · contrast 18% · warm 0% / cool 0%
- **Palette (measured):** #d9d5d2 grey 100%

### Smoke puff frames 06

`06` · atlas · 3 parts · largest 128×128 · sheet `sheets/06.webp`

- **Role:** One step of a smoke puff sequence (inference).
- **Subject:** A soft white smoke ball.
- **Style:** Hand-painted VFX.
- **Rendering:** Pre-rendered frame sequences and glows, additive.
- **Colour:** Measured: #d9d4d1 (bright, muted, neutral).
- **Lighting:** Self-lit.
- **Ambience:** Lively.
- **Materials:** Light, fire, sparkle.
- **Variants:** A few frames.
- **Motion:** A frame sequence.
- **Construction:** 3 picture(s).
- **Measured:** bright, muted, neutral, low contrast, strong highlights · brightness 84% · saturation 4% · contrast 18% · warm 0% / cool 0%
- **Palette (measured):** #d9d4d1 grey 100%

### Smoke puff frames 07

`07` · atlas · 3 parts · largest 128×128 · sheet `sheets/07.webp`

- **Role:** One step of a smoke puff sequence (inference).
- **Subject:** A soft white smoke ball.
- **Style:** Hand-painted VFX.
- **Rendering:** Pre-rendered frame sequences and glows, additive.
- **Colour:** Measured: #d8d4d1 (bright, muted, neutral).
- **Lighting:** Self-lit.
- **Ambience:** Lively.
- **Materials:** Light, fire, sparkle.
- **Variants:** A few frames.
- **Motion:** A frame sequence.
- **Construction:** 3 picture(s).
- **Measured:** bright, muted, neutral, low contrast, strong highlights · brightness 83% · saturation 3% · contrast 18% · warm 0% / cool 0%
- **Palette (measured):** #d8d4d1 grey 100%

### Smoke puff frames 08

`08` · atlas · 3 parts · largest 128×128 · sheet `sheets/08.webp`

- **Role:** One step of a smoke puff sequence (inference).
- **Subject:** A soft white smoke ball.
- **Style:** Hand-painted VFX.
- **Rendering:** Pre-rendered frame sequences and glows, additive.
- **Colour:** Measured: #d8d4d1 (bright, muted, neutral).
- **Lighting:** Self-lit.
- **Ambience:** Lively.
- **Materials:** Light, fire, sparkle.
- **Variants:** A few frames.
- **Motion:** A frame sequence.
- **Construction:** 3 picture(s).
- **Measured:** bright, muted, neutral, low contrast, strong highlights · brightness 83% · saturation 4% · contrast 17% · warm 0% / cool 0%
- **Palette (measured):** #d8d4d1 grey 100%

### Smoke puff frames 09

`09` · atlas · 3 parts · largest 128×128 · sheet `sheets/09.webp`

- **Role:** One step of a smoke puff sequence (inference).
- **Subject:** A soft white smoke ball.
- **Style:** Hand-painted VFX.
- **Rendering:** Pre-rendered frame sequences and glows, additive.
- **Colour:** Measured: #d7d2cf, #f2f2f2 (bright, muted, neutral).
- **Lighting:** Self-lit.
- **Ambience:** Lively.
- **Materials:** Light, fire, sparkle.
- **Variants:** A few frames.
- **Motion:** A frame sequence.
- **Construction:** 3 picture(s).
- **Measured:** bright, muted, neutral, low contrast, strong highlights · brightness 83% · saturation 4% · contrast 17% · warm 0% / cool 0%
- **Palette (measured):** #d7d2cf grey 96%, #f2f2f2 white 4%

### Smoke puff frames 10

`10` · atlas · 3 parts · largest 128×128 · sheet `sheets/10.webp`

- **Role:** One step of a smoke puff sequence (inference).
- **Subject:** A soft white smoke ball.
- **Style:** Hand-painted VFX.
- **Rendering:** Pre-rendered frame sequences and glows, additive.
- **Colour:** Measured: #d8d3d0 (bright, muted, neutral).
- **Lighting:** Self-lit.
- **Ambience:** Lively.
- **Materials:** Light, fire, sparkle.
- **Variants:** A few frames.
- **Motion:** A frame sequence.
- **Construction:** 3 picture(s).
- **Measured:** bright, muted, neutral, low contrast, strong highlights · brightness 83% · saturation 3% · contrast 17% · warm 0% / cool 0%
- **Palette (measured):** #d8d3d0 grey 100%

### Smoke puff frames 11

`11` · atlas · 3 parts · largest 128×128 · sheet `sheets/11.webp`

- **Role:** One step of a smoke puff sequence (inference).
- **Subject:** A soft white smoke ball.
- **Style:** Hand-painted VFX.
- **Rendering:** Pre-rendered frame sequences and glows, additive.
- **Colour:** Measured: #d7d2cf, #f1f1f1 (bright, muted, neutral).
- **Lighting:** Self-lit.
- **Ambience:** Lively.
- **Materials:** Light, fire, sparkle.
- **Variants:** A few frames.
- **Motion:** A frame sequence.
- **Construction:** 3 picture(s).
- **Measured:** bright, muted, neutral, low contrast, strong highlights · brightness 83% · saturation 4% · contrast 17% · warm 0% / cool 0%
- **Palette (measured):** #d7d2cf grey 97%, #f1f1f1 white 3%

### Smoke puff frames 12

`12` · atlas · 3 parts · largest 128×128 · sheet `sheets/12.webp`

- **Role:** One step of a smoke puff sequence (inference).
- **Subject:** A soft white smoke ball.
- **Style:** Hand-painted VFX.
- **Rendering:** Pre-rendered frame sequences and glows, additive.
- **Colour:** Measured: #d7d3d0 (bright, muted, neutral).
- **Lighting:** Self-lit.
- **Ambience:** Lively.
- **Materials:** Light, fire, sparkle.
- **Variants:** A few frames.
- **Motion:** A frame sequence.
- **Construction:** 3 picture(s).
- **Measured:** bright, muted, neutral, low contrast, strong highlights · brightness 83% · saturation 3% · contrast 16% · warm 0% / cool 0%
- **Palette (measured):** #d7d3d0 grey 100%

### Smoke puff frames 13

`13` · atlas · 3 parts · largest 128×128 · sheet `sheets/13.webp`

- **Role:** One step of a smoke puff sequence (inference).
- **Subject:** A soft white smoke ball.
- **Style:** Hand-painted VFX.
- **Rendering:** Pre-rendered frame sequences and glows, additive.
- **Colour:** Measured: #d7d3d0 (bright, muted, neutral).
- **Lighting:** Self-lit.
- **Ambience:** Lively.
- **Materials:** Light, fire, sparkle.
- **Variants:** A few frames.
- **Motion:** A frame sequence.
- **Construction:** 3 picture(s).
- **Measured:** bright, muted, neutral, low contrast, strong highlights · brightness 83% · saturation 4% · contrast 16% · warm 0% / cool 0%
- **Palette (measured):** #d7d3d0 grey 100%

### Smoke puff frames 14

`14` · atlas · 3 parts · largest 128×128 · sheet `sheets/14.webp`

- **Role:** One step of a smoke puff sequence (inference).
- **Subject:** A soft white smoke ball.
- **Style:** Hand-painted VFX.
- **Rendering:** Pre-rendered frame sequences and glows, additive.
- **Colour:** Measured: #d7d3d0 (bright, muted, neutral).
- **Lighting:** Self-lit.
- **Ambience:** Lively.
- **Materials:** Light, fire, sparkle.
- **Variants:** A few frames.
- **Motion:** A frame sequence.
- **Construction:** 3 picture(s).
- **Measured:** bright, muted, neutral, low contrast, strong highlights · brightness 83% · saturation 4% · contrast 16% · warm 0% / cool 0%
- **Palette (measured):** #d7d3d0 grey 100%

### Smoke puff frames 15

`15` · atlas · 3 parts · largest 128×128 · sheet `sheets/15.webp`

- **Role:** One step of a smoke puff sequence (inference).
- **Subject:** A soft white smoke ball.
- **Style:** Hand-painted VFX.
- **Rendering:** Pre-rendered frame sequences and glows, additive.
- **Colour:** Measured: #d7d3d0 (bright, muted, neutral).
- **Lighting:** Self-lit.
- **Ambience:** Lively.
- **Materials:** Light, fire, sparkle.
- **Variants:** A few frames.
- **Motion:** A frame sequence.
- **Construction:** 3 picture(s).
- **Measured:** bright, muted, neutral, low contrast, strong highlights · brightness 83% · saturation 3% · contrast 16% · warm 0% / cool 0%
- **Palette (measured):** #d7d3d0 grey 100%

### Smoke puff frames 16

`16` · atlas · 3 parts · largest 128×128 · sheet `sheets/16.webp`

- **Role:** One step of a smoke puff sequence (inference).
- **Subject:** A soft white smoke ball.
- **Style:** Hand-painted VFX.
- **Rendering:** Pre-rendered frame sequences and glows, additive.
- **Colour:** Measured: #d8d4d1 (bright, muted, neutral).
- **Lighting:** Self-lit.
- **Ambience:** Lively.
- **Materials:** Light, fire, sparkle.
- **Variants:** A few frames.
- **Motion:** A frame sequence.
- **Construction:** 3 picture(s).
- **Measured:** bright, muted, neutral, low contrast, strong highlights · brightness 83% · saturation 3% · contrast 16% · warm 0% / cool 0%
- **Palette (measured):** #d8d4d1 grey 100%

### Smoke puff frames 17

`17` · atlas · 3 parts · largest 128×128 · sheet `sheets/17.webp`

- **Role:** One step of a smoke puff sequence (inference).
- **Subject:** A soft white smoke ball.
- **Style:** Hand-painted VFX.
- **Rendering:** Pre-rendered frame sequences and glows, additive.
- **Colour:** Measured: #d8d4d1 (bright, muted, neutral).
- **Lighting:** Self-lit.
- **Ambience:** Lively.
- **Materials:** Light, fire, sparkle.
- **Variants:** A few frames.
- **Motion:** A frame sequence.
- **Construction:** 3 picture(s).
- **Measured:** bright, muted, neutral, low contrast, strong highlights · brightness 83% · saturation 3% · contrast 16% · warm 0% / cool 0%
- **Palette (measured):** #d8d4d1 grey 100%

### Smoke puff frames 18

`18` · atlas · 3 parts · largest 128×128 · sheet `sheets/18.webp`

- **Role:** One step of a smoke puff sequence (inference).
- **Subject:** A soft white smoke ball.
- **Style:** Hand-painted VFX.
- **Rendering:** Pre-rendered frame sequences and glows, additive.
- **Colour:** Measured: #d8d4d1 (bright, muted, neutral).
- **Lighting:** Self-lit.
- **Ambience:** Lively.
- **Materials:** Light, fire, sparkle.
- **Variants:** A few frames.
- **Motion:** A frame sequence.
- **Construction:** 3 picture(s).
- **Measured:** bright, muted, neutral, low contrast, strong highlights · brightness 84% · saturation 3% · contrast 16% · warm 0% / cool 0%
- **Palette (measured):** #d8d4d1 grey 100%

### Smoke puff frames 19

`19` · atlas · 3 parts · largest 128×128 · sheet `sheets/19.webp`

- **Role:** One step of a smoke puff sequence (inference).
- **Subject:** A soft white smoke ball.
- **Style:** Hand-painted VFX.
- **Rendering:** Pre-rendered frame sequences and glows, additive.
- **Colour:** Measured: #d9d5d2 (bright, muted, neutral).
- **Lighting:** Self-lit.
- **Ambience:** Lively.
- **Materials:** Light, fire, sparkle.
- **Variants:** A few frames.
- **Motion:** A frame sequence.
- **Construction:** 3 picture(s).
- **Measured:** bright, muted, neutral, low contrast, strong highlights · brightness 84% · saturation 3% · contrast 16% · warm 0% / cool 0%
- **Palette (measured):** #d9d5d2 grey 100%

### Smoke puff frames 20

`20` · atlas · 3 parts · largest 128×128 · sheet `sheets/20.webp`

- **Role:** One step of a smoke puff sequence (inference).
- **Subject:** A soft white smoke ball.
- **Style:** Hand-painted VFX.
- **Rendering:** Pre-rendered frame sequences and glows, additive.
- **Colour:** Measured: #d9d5d2 (bright, muted, neutral).
- **Lighting:** Self-lit.
- **Ambience:** Lively.
- **Materials:** Light, fire, sparkle.
- **Variants:** A few frames.
- **Motion:** A frame sequence.
- **Construction:** 3 picture(s).
- **Measured:** bright, muted, neutral, low contrast, strong highlights · brightness 84% · saturation 3% · contrast 15% · warm 0% / cool 0%
- **Palette (measured):** #d9d5d2 grey 100%

### Smoke puff frames 21

`21` · atlas · 2 parts · largest 128×128 · sheet `sheets/21.webp`

- **Role:** One step of a smoke puff sequence (inference).
- **Subject:** A soft white smoke ball.
- **Style:** Hand-painted VFX.
- **Rendering:** Pre-rendered frame sequences and glows, additive.
- **Colour:** Measured: #dad6d3 (bright, muted, neutral).
- **Lighting:** Self-lit.
- **Ambience:** Lively.
- **Materials:** Light, fire, sparkle.
- **Variants:** A few frames.
- **Motion:** A frame sequence.
- **Construction:** 2 picture(s).
- **Measured:** bright, muted, neutral, low contrast, strong highlights · brightness 84% · saturation 3% · contrast 16% · warm 0% / cool 0%
- **Palette (measured):** #dad6d3 grey 100%

### Smoke puff frames 22

`22` · atlas · 2 parts · largest 128×128 · sheet `sheets/22.webp`

- **Role:** One step of a smoke puff sequence (inference).
- **Subject:** A soft white smoke ball.
- **Style:** Hand-painted VFX.
- **Rendering:** Pre-rendered frame sequences and glows, additive.
- **Colour:** Measured: #dad6d3 (bright, muted, neutral).
- **Lighting:** Self-lit.
- **Ambience:** Lively.
- **Materials:** Light, fire, sparkle.
- **Variants:** A few frames.
- **Motion:** A frame sequence.
- **Construction:** 2 picture(s).
- **Measured:** bright, muted, neutral, low contrast, strong highlights · brightness 84% · saturation 3% · contrast 16% · warm 0% / cool 0%
- **Palette (measured):** #dad6d3 grey 100%

### Smoke puff frames 23

`23` · atlas · 2 parts · largest 128×128 · sheet `sheets/23.webp`

- **Role:** One step of a smoke puff sequence (inference).
- **Subject:** A soft white smoke ball.
- **Style:** Hand-painted VFX.
- **Rendering:** Pre-rendered frame sequences and glows, additive.
- **Colour:** Measured: #dad6d4 (bright, muted, neutral).
- **Lighting:** Self-lit.
- **Ambience:** Lively.
- **Materials:** Light, fire, sparkle.
- **Variants:** A few frames.
- **Motion:** A frame sequence.
- **Construction:** 2 picture(s).
- **Measured:** bright, muted, neutral, low contrast, strong highlights · brightness 84% · saturation 3% · contrast 16% · warm 0% / cool 0%
- **Palette (measured):** #dad6d4 grey 100%

### Smoke puff frames 24

`24` · atlas · 2 parts · largest 128×128 · sheet `sheets/24.webp`

- **Role:** One step of a smoke puff sequence (inference).
- **Subject:** A soft white smoke ball.
- **Style:** Hand-painted VFX.
- **Rendering:** Pre-rendered frame sequences and glows, additive.
- **Colour:** Measured: #dbd7d4 (bright, muted, neutral).
- **Lighting:** Self-lit.
- **Ambience:** Lively.
- **Materials:** Light, fire, sparkle.
- **Variants:** A few frames.
- **Motion:** A frame sequence.
- **Construction:** 2 picture(s).
- **Measured:** bright, muted, neutral, low contrast, strong highlights · brightness 84% · saturation 3% · contrast 17% · warm 0% / cool 0%
- **Palette (measured):** #dbd7d4 grey 100%

### Smoke puff frames 25

`25` · atlas · 2 parts · largest 128×128 · sheet `sheets/25.webp`

- **Role:** One step of a smoke puff sequence (inference).
- **Subject:** A soft white smoke ball.
- **Style:** Hand-painted VFX.
- **Rendering:** Pre-rendered frame sequences and glows, additive.
- **Colour:** Measured: #dbd7d4 (bright, muted, neutral).
- **Lighting:** Self-lit.
- **Ambience:** Lively.
- **Materials:** Light, fire, sparkle.
- **Variants:** A few frames.
- **Motion:** A frame sequence.
- **Construction:** 2 picture(s).
- **Measured:** bright, muted, neutral, low contrast, strong highlights · brightness 84% · saturation 3% · contrast 17% · warm 0% / cool 0%
- **Palette (measured):** #dbd7d4 grey 100%

### Smoke puff frames 26

`26` · atlas · 2 parts · largest 128×128 · sheet `sheets/26.webp`

- **Role:** One step of a smoke puff sequence (inference).
- **Subject:** A soft white smoke ball.
- **Style:** Hand-painted VFX.
- **Rendering:** Pre-rendered frame sequences and glows, additive.
- **Colour:** Measured: #dbd7d5 (bright, muted, neutral).
- **Lighting:** Self-lit.
- **Ambience:** Lively.
- **Materials:** Light, fire, sparkle.
- **Variants:** A few frames.
- **Motion:** A frame sequence.
- **Construction:** 2 picture(s).
- **Measured:** bright, muted, neutral, low contrast, strong highlights · brightness 85% · saturation 3% · contrast 17% · warm 0% / cool 0%
- **Palette (measured):** #dbd7d5 grey 100%

### Smoke puff frames 27

`27` · atlas · 2 parts · largest 128×128 · sheet `sheets/27.webp`

- **Role:** One step of a smoke puff sequence (inference).
- **Subject:** A soft white smoke ball.
- **Style:** Hand-painted VFX.
- **Rendering:** Pre-rendered frame sequences and glows, additive.
- **Colour:** Measured: #dbd7d4 (bright, muted, neutral).
- **Lighting:** Self-lit.
- **Ambience:** Lively.
- **Materials:** Light, fire, sparkle.
- **Variants:** A few frames.
- **Motion:** A frame sequence.
- **Construction:** 2 picture(s).
- **Measured:** bright, muted, neutral, low contrast, strong highlights · brightness 85% · saturation 3% · contrast 18% · warm 0% / cool 0%
- **Palette (measured):** #dbd7d4 grey 100%

### Smoke puff frames 28

`28` · atlas · 2 parts · largest 128×128 · sheet `sheets/28.webp`

- **Role:** One step of a smoke puff sequence (inference).
- **Subject:** A soft white smoke ball.
- **Style:** Hand-painted VFX.
- **Rendering:** Pre-rendered frame sequences and glows, additive.
- **Colour:** Measured: #dbd7d4 (bright, muted, neutral).
- **Lighting:** Self-lit.
- **Ambience:** Lively.
- **Materials:** Light, fire, sparkle.
- **Variants:** A few frames.
- **Motion:** A frame sequence.
- **Construction:** 2 picture(s).
- **Measured:** bright, muted, neutral, low contrast, strong highlights · brightness 84% · saturation 3% · contrast 18% · warm 0% / cool 0%
- **Palette (measured):** #dbd7d4 grey 100%

### Smoke puff frames 29

`29` · atlas · 2 parts · largest 128×128 · sheet `sheets/29.webp`

- **Role:** One step of a smoke puff sequence (inference).
- **Subject:** A soft white smoke ball.
- **Style:** Hand-painted VFX.
- **Rendering:** Pre-rendered frame sequences and glows, additive.
- **Colour:** Measured: #dbd7d4 (bright, muted, neutral).
- **Lighting:** Self-lit.
- **Ambience:** Lively.
- **Materials:** Light, fire, sparkle.
- **Variants:** A few frames.
- **Motion:** A frame sequence.
- **Construction:** 2 picture(s).
- **Measured:** bright, muted, neutral, low contrast, strong highlights · brightness 84% · saturation 3% · contrast 18% · warm 0% / cool 0%
- **Palette (measured):** #dbd7d4 grey 100%

### Paytable board 30

`30` · atlas · 1 parts · largest 600×437 · sheet `sheets/30.webp`

- **Role:** A step of the paytable's collapse picture (inference: the frames show candies collapsing).
- **Subject:** A 6x5 board of candies, some highlighted, in the rope frame.
- **Style:** Promotional key art.
- **Rendering:** Painted composite.
- **Colour:** Measured: #370733, #14810d, #7b086d (mid-tone, vivid, warm and cool mixed).
- **Lighting:** Radiant.
- **Ambience:** Inviting.
- **Materials:** Gold and colour.
- **Variants:** One.
- **Motion:** None of its own.
- **Construction:** 1 picture(s).
- **Measured:** mid-tone, vivid, warm and cool mixed, high contrast, hard-edged · brightness 33% · saturation 85% · contrast 69% · warm 51% / cool 19%
- **Palette (measured):** #370733 dark magenta 18%, #14810d dark green 13%, #7b086d dark magenta 9%, #a60f0a red 8%, #35b719 green 6%, #f39309 orange 5%

### Paytable board 31

`31` · atlas · 1 parts · largest 600×437 · sheet `sheets/31.webp`

- **Role:** A step of the paytable's collapse picture (inference: the frames show candies collapsing).
- **Subject:** A 6x5 board of candies, some highlighted, in the rope frame.
- **Style:** Promotional key art.
- **Rendering:** Painted composite.
- **Colour:** Measured: #350632, #14810d, #810871 (mid-tone, vivid, warm and cool mixed).
- **Lighting:** Radiant.
- **Ambience:** Inviting.
- **Materials:** Gold and colour.
- **Variants:** One.
- **Motion:** None of its own.
- **Construction:** 1 picture(s).
- **Measured:** mid-tone, vivid, warm and cool mixed, high contrast, hard-edged · brightness 35% · saturation 85% · contrast 69% · warm 52% / cool 19%
- **Palette (measured):** #350632 black 17%, #14810d dark green 14%, #810871 dark magenta 10%, #a60f0a red 8%, #ed9711 orange 7%, #b3782f orange 4%

### Punctuation 32

`32` · atlas · 2 parts · largest 28×100 · sheet `sheets/32.webp`

- **Role:** A glyph of a numeral set (inference).
- **Subject:** A small gold comma or point.
- **Style:** Casino bitmap font.
- **Rendering:** Bevelled glyphs with gloss and outline.
- **Colour:** Not measurable.
- **Lighting:** Top highlight.
- **Ambience:** Celebratory.
- **Materials:** Coloured lacquer and gold.
- **Variants:** One.
- **Motion:** None of its own.
- **Construction:** 2 picture(s).

### Paytable board 33

`33` · atlas · 1 parts · largest 600×437 · sheet `sheets/33.webp`

- **Role:** A step of the paytable's collapse picture (inference: the frames show candies collapsing).
- **Subject:** A 6x5 board of candies, some highlighted, in the rope frame.
- **Style:** Promotional key art.
- **Rendering:** Painted composite.
- **Colour:** Measured: #1b9610, #350731, #a70e08 (mid-tone, vivid, warm and cool mixed).
- **Lighting:** Radiant.
- **Ambience:** Inviting.
- **Materials:** Gold and colour.
- **Variants:** One.
- **Motion:** None of its own.
- **Construction:** 1 picture(s).
- **Measured:** mid-tone, vivid, warm and cool mixed, high contrast, hard-edged · brightness 38% · saturation 84% · contrast 71% · warm 51% / cool 20%
- **Palette (measured):** #1b9610 green 16%, #350731 black 15%, #a70e08 red 8%, #ed9612 orange 7%, #860a77 dark magenta 6%, #e94b15 orange 3%

### Paytable board 34

`34` · atlas · 1 parts · largest 600×437 · sheet `sheets/34.webp`

- **Role:** A step of the paytable's collapse picture (inference: the frames show candies collapsing).
- **Subject:** A 6x5 board of candies, some highlighted, in the rope frame.
- **Style:** Promotional key art.
- **Rendering:** Painted composite.
- **Colour:** Measured: #1ca611, #360732, #a60e08 (mid-tone, vivid, warm and cool mixed).
- **Lighting:** Radiant.
- **Ambience:** Inviting.
- **Materials:** Gold and colour.
- **Variants:** One.
- **Motion:** None of its own.
- **Construction:** 1 picture(s).
- **Measured:** mid-tone, vivid, warm and cool mixed, high contrast, hard-edged · brightness 41% · saturation 82% · contrast 74% · warm 50% / cool 20%
- **Palette (measured):** #1ca611 green 14%, #360732 black 14%, #a60e08 red 8%, #ee9612 orange 7%, #ea23c2 magenta 7%, #890d7c dark magenta 5%

### Paytable board 35

`35` · atlas · 1 parts · largest 600×437 · sheet `sheets/35.webp`

- **Role:** A step of the paytable's collapse picture (inference: the frames show candies collapsing).
- **Subject:** A 6x5 board of candies, some highlighted, in the rope frame.
- **Style:** Promotional key art.
- **Rendering:** Painted composite.
- **Colour:** Measured: #360731, #21bc15, #ee28cb (mid-tone, vivid, warm and cool mixed).
- **Lighting:** Radiant.
- **Ambience:** Inviting.
- **Materials:** Gold and colour.
- **Variants:** One.
- **Motion:** None of its own.
- **Construction:** 1 picture(s).
- **Measured:** mid-tone, vivid, warm and cool mixed, high contrast, hard-edged · brightness 44% · saturation 80% · contrast 76% · warm 50% / cool 21%
- **Palette (measured):** #360731 black 13%, #21bc15 green 12%, #ee28cb magenta 8%, #a60e08 red 7%, #ee9713 orange 7%, #136b0c dark green 5%

### Paytable board 36

`36` · atlas · 1 parts · largest 600×437 · sheet `sheets/36.webp`

- **Role:** A step of the paytable's collapse picture (inference: the frames show candies collapsing).
- **Subject:** A 6x5 board of candies, some highlighted, in the rope frame.
- **Style:** Promotional key art.
- **Rendering:** Painted composite.
- **Colour:** Measured: #370632, #4bf32b, #1dca17 (mid-tone, vivid, warm and cool mixed).
- **Lighting:** Radiant.
- **Ambience:** Inviting.
- **Materials:** Gold and colour.
- **Variants:** One.
- **Motion:** None of its own.
- **Construction:** 1 picture(s).
- **Measured:** mid-tone, vivid, warm and cool mixed, high contrast, hard-edged · brightness 48% · saturation 77% · contrast 81% · warm 48% / cool 22% · brighter towards: right (1)
- **Palette (measured):** #370632 black 11%, #4bf32b green 10%, #1dca17 green 8%, #f83be2 magenta 7%, #9c0c08 red 7%, #ee9815 orange 7%

### Paytable board 37

`37` · atlas · 1 parts · largest 600×437 · sheet `sheets/37.webp`

- **Role:** A step of the paytable's collapse picture (inference: the frames show candies collapsing).
- **Subject:** A 6x5 board of candies, some highlighted, in the rope frame.
- **Style:** Promotional key art.
- **Rendering:** Painted composite.
- **Colour:** Measured: #2af026, #370632, #a60e09 (mid-tone, vivid, warm and cool mixed).
- **Lighting:** Radiant.
- **Ambience:** Inviting.
- **Materials:** Gold and colour.
- **Variants:** One.
- **Motion:** None of its own.
- **Construction:** 1 picture(s).
- **Measured:** mid-tone, vivid, warm and cool mixed, high contrast, hard-edged · brightness 50% · saturation 75% · contrast 84% · warm 48% / cool 22% · brighter towards: top-right (1)
- **Palette (measured):** #2af026 green 10%, #370632 black 10%, #a60e09 red 7%, #f841ea magenta 7%, #ee9914 orange 6%, #fcecf4 light magenta 5%

### Paytable board 38

`38` · atlas · 1 parts · largest 600×437 · sheet `sheets/38.webp`

- **Role:** A step of the paytable's collapse picture (inference: the frames show candies collapsing).
- **Subject:** A 6x5 board of candies, some highlighted, in the rope frame.
- **Style:** Promotional key art.
- **Rendering:** Painted composite.
- **Colour:** Measured: #2af427, #370632, #a60e0a (mid-tone, vivid, warm and cool mixed).
- **Lighting:** Radiant.
- **Ambience:** Inviting.
- **Materials:** Gold and colour.
- **Variants:** One.
- **Motion:** None of its own.
- **Construction:** 1 picture(s).
- **Measured:** mid-tone, vivid, warm and cool mixed, high contrast, hard-edged · brightness 51% · saturation 74% · contrast 85% · warm 47% / cool 23% · brighter towards: top-right (1)
- **Palette (measured):** #2af427 green 10%, #370632 black 9%, #a60e0a red 8%, #f94aec magenta 7%, #fcecf4 light magenta 6%, #ee9813 orange 6%

### Paytable board 39

`39` · atlas · 1 parts · largest 600×437 · sheet `sheets/39.webp`

- **Role:** A step of the paytable's collapse picture (inference: the frames show candies collapsing).
- **Subject:** A 6x5 board of candies, some highlighted, in the rope frame.
- **Style:** Promotional key art.
- **Rendering:** Painted composite.
- **Colour:** Measured: #2bf427, #370632, #a70e0a (mid-tone, vivid, warm and cool mixed).
- **Lighting:** Radiant.
- **Ambience:** Inviting.
- **Materials:** Gold and colour.
- **Variants:** One.
- **Motion:** None of its own.
- **Construction:** 1 picture(s).
- **Measured:** mid-tone, vivid, warm and cool mixed, high contrast, hard-edged · brightness 51% · saturation 75% · contrast 85% · warm 47% / cool 23% · brighter towards: top-right (1)
- **Palette (measured):** #2bf427 green 11%, #370632 black 9%, #a70e0a red 8%, #fcebf4 light magenta 6%, #ef9713 orange 5%, #67f332 green 5%

### Paytable board 40

`40` · atlas · 1 parts · largest 600×437 · sheet `sheets/40.webp`

- **Role:** A step of the paytable's collapse picture (inference: the frames show candies collapsing).
- **Subject:** A 6x5 board of candies, some highlighted, in the rope frame.
- **Style:** Promotional key art.
- **Rendering:** Painted composite.
- **Colour:** Measured: #2bf527, #370632, #a60e0b (mid-tone, vivid, warm and cool mixed).
- **Lighting:** Radiant.
- **Ambience:** Inviting.
- **Materials:** Gold and colour.
- **Variants:** One.
- **Motion:** None of its own.
- **Construction:** 1 picture(s).
- **Measured:** mid-tone, vivid, warm and cool mixed, high contrast, hard-edged · brightness 50% · saturation 76% · contrast 84% · warm 47% / cool 23% · brighter towards: right (1)
- **Palette (measured):** #2bf527 green 11%, #370632 dark magenta 9%, #a60e0b red 8%, #ef9813 orange 6%, #fcecf2 light magenta 5%, #66f432 green 5%

### Paytable board 41

`41` · atlas · 1 parts · largest 600×437 · sheet `sheets/41.webp`

- **Role:** A step of the paytable's collapse picture (inference: the frames show candies collapsing).
- **Subject:** A 6x5 board of candies, some highlighted, in the rope frame.
- **Style:** Promotional key art.
- **Rendering:** Painted composite.
- **Colour:** Measured: #2bf527, #380632, #a60f0a (mid-tone, vivid, warm and cool mixed).
- **Lighting:** Radiant.
- **Ambience:** Inviting.
- **Materials:** Gold and colour.
- **Variants:** One.
- **Motion:** None of its own.
- **Construction:** 1 picture(s).
- **Measured:** mid-tone, vivid, warm and cool mixed, high contrast, hard-edged · brightness 50% · saturation 78% · contrast 83% · warm 47% / cool 23% · brighter towards: right (1)
- **Palette (measured):** #2bf527 green 11%, #380632 dark magenta 9%, #a60f0a red 8%, #66f331 green 5%, #fbecf1 light red 5%, #116c09 dark green 4%

### Paytable board 42

`42` · atlas · 1 parts · largest 600×437 · sheet `sheets/42.webp`

- **Role:** A step of the paytable's collapse picture (inference: the frames show candies collapsing).
- **Subject:** A 6x5 board of candies, some highlighted, in the rope frame.
- **Style:** Promotional key art.
- **Rendering:** Painted composite.
- **Colour:** Measured: #2bf527, #370532, #a70f0b (mid-tone, vivid, warm and cool mixed).
- **Lighting:** Radiant.
- **Ambience:** Inviting.
- **Materials:** Gold and colour.
- **Variants:** One.
- **Motion:** None of its own.
- **Construction:** 1 picture(s).
- **Measured:** mid-tone, vivid, warm and cool mixed, high contrast, hard-edged · brightness 49% · saturation 79% · contrast 82% · warm 46% / cool 23%
- **Palette (measured):** #2bf527 green 12%, #370532 black 8%, #a70f0b red 8%, #67f331 green 6%, #eb6011 orange 5%, #0f6b08 dark green 4%

### Paytable board 43

`43` · atlas · 1 parts · largest 600×437 · sheet `sheets/43.webp`

- **Role:** A step of the paytable's collapse picture (inference: the frames show candies collapsing).
- **Subject:** A 6x5 board of candies, some highlighted, in the rope frame.
- **Style:** Promotional key art.
- **Rendering:** Painted composite.
- **Colour:** Measured: #2bf527, #360632, #a50f0b (mid-tone, vivid, warm and cool mixed).
- **Lighting:** Radiant.
- **Ambience:** Inviting.
- **Materials:** Gold and colour.
- **Variants:** One.
- **Motion:** None of its own.
- **Construction:** 1 picture(s).
- **Measured:** mid-tone, vivid, warm and cool mixed, high contrast, hard-edged · brightness 47% · saturation 82% · contrast 81% · warm 46% / cool 24%
- **Palette (measured):** #2bf527 green 12%, #360632 black 8%, #a50f0b red 8%, #8a0b75 dark magenta 7%, #ed9612 orange 6%, #67f230 green 6%

### Punctuation 44

`44` · atlas · 2 parts · largest 39×100 · sheet `sheets/44.webp`

- **Role:** A glyph of a numeral set (inference).
- **Subject:** A small gold comma or point.
- **Style:** Casino bitmap font.
- **Rendering:** Bevelled glyphs with gloss and outline.
- **Colour:** Measured: #07093c, #fbd945, #fcf6a4 (mid-tone, vivid, warm and cool mixed).
- **Lighting:** Top highlight.
- **Ambience:** Celebratory.
- **Materials:** Coloured lacquer and gold.
- **Variants:** One.
- **Motion:** None of its own.
- **Construction:** 2 picture(s).
- **Measured:** mid-tone, vivid, warm and cool mixed, high contrast, hard-edged, strong highlights · brightness 44% · saturation 77% · contrast 94% · warm 62% / cool 38%
- **Palette (measured):** #07093c dark blue 35%, #fbd945 gold 23%, #fcf6a4 light gold 10%, #b05309 brown 10%, #f1ad14 orange 6%, #0b2079 dark blue 4%

### Paytable board 45

`45` · atlas · 1 parts · largest 600×437 · sheet `sheets/45.webp`

- **Role:** A step of the paytable's collapse picture (inference: the frames show candies collapsing).
- **Subject:** A 6x5 board of candies, some highlighted, in the rope frame.
- **Style:** Promotional key art.
- **Rendering:** Painted composite.
- **Colour:** Measured: #39f022, #380632, #7a066b (mid-tone, vivid, warm and cool mixed).
- **Lighting:** Radiant.
- **Ambience:** Inviting.
- **Materials:** Gold and colour.
- **Variants:** One.
- **Motion:** None of its own.
- **Construction:** 1 picture(s).
- **Measured:** mid-tone, vivid, warm and cool mixed, high contrast, hard-edged · brightness 44% · saturation 82% · contrast 79% · warm 47% / cool 23%
- **Palette (measured):** #39f022 green 13%, #380632 dark magenta 8%, #7a066b dark magenta 8%, #a50f0a red 8%, #ec9611 orange 6%, #0f6b08 dark green 4%

### Punctuation 46

`46` · atlas · 2 parts · largest 37×100 · sheet `sheets/46.webp`

- **Role:** A glyph of a numeral set (inference).
- **Subject:** A small gold comma or point.
- **Style:** Casino bitmap font.
- **Rendering:** Bevelled glyphs with gloss and outline.
- **Colour:** Measured: #07093b, #facb27, #fbf39e (mid-tone, vivid, warm and cool mixed).
- **Lighting:** Top highlight.
- **Ambience:** Celebratory.
- **Materials:** Coloured lacquer and gold.
- **Variants:** One.
- **Motion:** None of its own.
- **Construction:** 2 picture(s).
- **Measured:** mid-tone, vivid, warm and cool mixed, high contrast, hard-edged, strong highlights · brightness 43% · saturation 77% · contrast 94% · warm 59% / cool 41%
- **Palette (measured):** #07093b dark blue 39%, #facb27 gold 18%, #fbf39e light gold 14%, #b8600f orange 10%, #f9db61 gold 6%, #0d1f78 dark blue 4%

### Paytable board 47

`47` · atlas · 1 parts · largest 600×437 · sheet `sheets/47.webp`

- **Role:** A step of the paytable's collapse picture (inference: the frames show candies collapsing).
- **Subject:** A 6x5 board of candies, some highlighted, in the rope frame.
- **Style:** Promotional key art.
- **Rendering:** Painted composite.
- **Colour:** Measured: #dca1d7, #3b0636, #a60e08 (mid-tone, vivid, warm and cool mixed).
- **Lighting:** Radiant.
- **Ambience:** Inviting.
- **Materials:** Gold and colour.
- **Variants:** One.
- **Motion:** None of its own.
- **Construction:** 1 picture(s).
- **Measured:** mid-tone, vivid, warm and cool mixed, high contrast, hard-edged · brightness 44% · saturation 73% · contrast 77% · warm 52% / cool 18%
- **Palette (measured):** #dca1d7 magenta 12%, #3b0636 dark magenta 10%, #a60e08 red 7%, #7a0870 dark magenta 7%, #ed9610 orange 6%, #106b08 dark green 5%

### Digit 0

`48` · atlas · 2 parts · largest 89×100 · sheet `sheets/48.webp`

- **Role:** A digit of a numeral set (the pages 48–57 hold 0–9).
- **Subject:** The digit 0 in gold italic with a dark edge.
- **Style:** Casino bitmap font.
- **Rendering:** Bevelled glyphs with gloss and outline.
- **Colour:** Measured: #fbc019, #fcf172, #080938 (mid-tone, vivid, warm).
- **Lighting:** Top highlight.
- **Ambience:** Celebratory.
- **Materials:** Coloured lacquer and gold.
- **Variants:** One.
- **Motion:** None of its own.
- **Construction:** 2 picture(s).
- **Measured:** mid-tone, vivid, warm, high contrast, hard-edged, strong highlights · brightness 61% · saturation 76% · contrast 92% · warm 80% / cool 20% · brighter towards: top (2)
- **Palette (measured):** #fbc019 orange 31%, #fcf172 gold 28%, #080938 dark blue 22%, #fbf9c7 light gold 3%

### Digit 1

`49` · atlas · 2 parts · largest 51×100 · sheet `sheets/49.webp`

- **Role:** A digit of a numeral set (the pages 48–57 hold 0–9).
- **Subject:** The digit 1 in gold italic with a dark edge.
- **Style:** Casino bitmap font.
- **Rendering:** Bevelled glyphs with gloss and outline.
- **Colour:** Measured: #fbbd15, #fcf073, #080939 (mid-tone, vivid, warm).
- **Lighting:** Top highlight.
- **Ambience:** Celebratory.
- **Materials:** Coloured lacquer and gold.
- **Variants:** One.
- **Motion:** None of its own.
- **Construction:** 2 picture(s).
- **Measured:** mid-tone, vivid, warm, high contrast, hard-edged, strong highlights · brightness 57% · saturation 75% · contrast 93% · warm 76% / cool 24% · brighter towards: top (2)
- **Palette (measured):** #fbbd15 orange 27%, #fcf073 gold 26%, #080939 dark blue 25%, #8b4305 brown 4%, #fdf9c6 light gold 4%, #ca7110 orange 3%

### Digit 2

`50` · atlas · 2 parts · largest 87×100 · sheet `sheets/50.webp`

- **Role:** A digit of a numeral set (the pages 48–57 hold 0–9).
- **Subject:** The digit 2 in gold italic with a dark edge.
- **Style:** Casino bitmap font.
- **Rendering:** Bevelled glyphs with gloss and outline.
- **Colour:** Measured: #fcf276, #fac31f, #08093d (mid-tone, vivid, warm).
- **Lighting:** Top highlight.
- **Ambience:** Celebratory.
- **Materials:** Coloured lacquer and gold.
- **Variants:** One.
- **Motion:** None of its own.
- **Construction:** 2 picture(s).
- **Measured:** mid-tone, vivid, warm, high contrast, hard-edged, strong highlights · brightness 59% · saturation 74% · contrast 94% · warm 78% / cool 22% · brighter towards: top (2)
- **Palette (measured):** #fcf276 gold 28%, #fac31f orange 26%, #08093d dark blue 24%, #b95c09 brown 8%, #fbf9c6 light gold 5%

### Digit 3

`51` · atlas · 2 parts · largest 87×100 · sheet `sheets/51.webp`

- **Role:** A digit of a numeral set (the pages 48–57 hold 0–9).
- **Subject:** The digit 3 in gold italic with a dark edge.
- **Style:** Casino bitmap font.
- **Rendering:** Bevelled glyphs with gloss and outline.
- **Colour:** Measured: #fdf174, #fbc31a, #090939 (mid-tone, vivid, warm).
- **Lighting:** Top highlight.
- **Ambience:** Celebratory.
- **Materials:** Coloured lacquer and gold.
- **Variants:** One.
- **Motion:** None of its own.
- **Construction:** 2 picture(s).
- **Measured:** mid-tone, vivid, warm, high contrast, hard-edged, strong highlights · brightness 61% · saturation 74% · contrast 94% · warm 81% / cool 19% · brighter towards: top (2)
- **Palette (measured):** #fdf174 gold 29%, #fbc31a gold 27%, #090939 dark blue 22%, #ba5f0c orange 7%, #faf8c5 light gold 5%

### Digit 4

`52` · atlas · 2 parts · largest 85×100 · sheet `sheets/52.webp`

- **Role:** A digit of a numeral set (the pages 48–57 hold 0–9).
- **Subject:** The digit 4 in gold italic with a dark edge.
- **Style:** Casino bitmap font.
- **Rendering:** Bevelled glyphs with gloss and outline.
- **Colour:** Measured: #fbc217, #fcf071, #080a3c (mid-tone, vivid, warm).
- **Lighting:** Top highlight.
- **Ambience:** Celebratory.
- **Materials:** Coloured lacquer and gold.
- **Variants:** One.
- **Motion:** None of its own.
- **Construction:** 2 picture(s).
- **Measured:** mid-tone, vivid, warm, high contrast, hard-edged, strong highlights · brightness 61% · saturation 76% · contrast 93% · warm 80% / cool 20% · brighter towards: top (2)
- **Palette (measured):** #fbc217 gold 33%, #fcf071 gold 25%, #080a3c dark blue 21%, #f9f6ca light gold 4%, #f4c646 orange 2%

### Digit 5

`53` · atlas · 2 parts · largest 87×100 · sheet `sheets/53.webp`

- **Role:** A digit of a numeral set (the pages 48–57 hold 0–9).
- **Subject:** The digit 5 in gold italic with a dark edge.
- **Style:** Casino bitmap font.
- **Rendering:** Bevelled glyphs with gloss and outline.
- **Colour:** Measured: #fac21b, #fdf175, #090938 (mid-tone, vivid, warm).
- **Lighting:** Top highlight.
- **Ambience:** Celebratory.
- **Materials:** Coloured lacquer and gold.
- **Variants:** One.
- **Motion:** None of its own.
- **Construction:** 2 picture(s).
- **Measured:** mid-tone, vivid, warm, high contrast, hard-edged, strong highlights · brightness 60% · saturation 74% · contrast 94% · warm 79% / cool 21% · brighter towards: top (2)
- **Palette (measured):** #fac21b orange 28%, #fdf175 gold 26%, #090938 dark blue 23%, #c16308 orange 6%, #f8f6c6 light gold 6%

### Digit 6

`54` · atlas · 2 parts · largest 86×100 · sheet `sheets/54.webp`

- **Role:** A digit of a numeral set (the pages 48–57 hold 0–9).
- **Subject:** The digit 6 in gold italic with a dark edge.
- **Style:** Casino bitmap font.
- **Rendering:** Bevelled glyphs with gloss and outline.
- **Colour:** Measured: #fbc11a, #fdf174, #09093a (mid-tone, vivid, warm).
- **Lighting:** Top highlight.
- **Ambience:** Celebratory.
- **Materials:** Coloured lacquer and gold.
- **Variants:** One.
- **Motion:** None of its own.
- **Construction:** 2 picture(s).
- **Measured:** mid-tone, vivid, warm, high contrast, hard-edged, strong highlights · brightness 61% · saturation 75% · contrast 93% · warm 80% / cool 20% · brighter towards: top (2)
- **Palette (measured):** #fbc11a orange 32%, #fdf174 gold 26%, #09093a dark blue 21%, #af5606 brown 5%, #f8f7c7 light gold 4%

### Digit 7

`55` · atlas · 2 parts · largest 79×100 · sheet `sheets/55.webp`

- **Role:** A digit of a numeral set (the pages 48–57 hold 0–9).
- **Subject:** The digit 7 in gold italic with a dark edge.
- **Style:** Casino bitmap font.
- **Rendering:** Bevelled glyphs with gloss and outline.
- **Colour:** Measured: #fcf276, #080b43, #faba15 (mid-tone, vivid, warm).
- **Lighting:** Top highlight.
- **Ambience:** Celebratory.
- **Materials:** Coloured lacquer and gold.
- **Variants:** One.
- **Motion:** None of its own.
- **Construction:** 2 picture(s).
- **Measured:** mid-tone, vivid, warm, high contrast, hard-edged, strong highlights · brightness 58% · saturation 73% · contrast 94% · warm 74% / cool 26% · brighter towards: top (2)
- **Palette (measured):** #fcf276 gold 28%, #080b43 dark blue 26%, #faba15 orange 21%, #fbf9c8 light gold 7%, #c96c0d orange 5%, #1b0e05 black 2%

### Digit 8

`56` · atlas · 2 parts · largest 87×100 · sheet `sheets/56.webp`

- **Role:** A digit of a numeral set (the pages 48–57 hold 0–9).
- **Subject:** The digit 8 in gold italic with a dark edge.
- **Style:** Casino bitmap font.
- **Rendering:** Bevelled glyphs with gloss and outline.
- **Colour:** Measured: #fdf072, #fbbe16, #09093b (bright, vivid, warm).
- **Lighting:** Top highlight.
- **Ambience:** Celebratory.
- **Materials:** Coloured lacquer and gold.
- **Variants:** One.
- **Motion:** None of its own.
- **Construction:** 2 picture(s).
- **Measured:** bright, vivid, warm, high contrast, hard-edged, strong highlights · brightness 63% · saturation 75% · contrast 93% · warm 82% / cool 18% · brighter towards: top (2)
- **Palette (measured):** #fdf072 gold 30%, #fbbe16 orange 27%, #09093b dark blue 19%, #f7cc3e gold 5%, #faf9ce light gold 4%

### Digit 9

`57` · atlas · 2 parts · largest 87×100 · sheet `sheets/57.webp`

- **Role:** A digit of a numeral set (the pages 48–57 hold 0–9).
- **Subject:** The digit 9 in gold italic with a dark edge.
- **Style:** Casino bitmap font.
- **Rendering:** Bevelled glyphs with gloss and outline.
- **Colour:** Measured: #fbc41b, #fcf072, #090939 (mid-tone, vivid, warm).
- **Lighting:** Top highlight.
- **Ambience:** Celebratory.
- **Materials:** Coloured lacquer and gold.
- **Variants:** One.
- **Motion:** None of its own.
- **Construction:** 2 picture(s).
- **Measured:** mid-tone, vivid, warm, high contrast, hard-edged, strong highlights · brightness 62% · saturation 75% · contrast 93% · warm 81% / cool 19% · brighter towards: top (2)
- **Palette (measured):** #fbc41b gold 31%, #fcf072 gold 27%, #090939 dark blue 20%, #f9f8c6 light gold 4%

### Paytable board 58

`58` · atlas · 1 parts · largest 600×437 · sheet `sheets/58.webp`

- **Role:** A step of the paytable's collapse picture (inference: the frames show candies collapsing).
- **Subject:** A 6x5 board of candies, some highlighted, in the rope frame.
- **Style:** Promotional key art.
- **Rendering:** Painted composite.
- **Colour:** Measured: #360239, #a3110a, #0f6e07 (dark, vivid, warm and cool mixed).
- **Lighting:** Radiant.
- **Ambience:** Inviting.
- **Materials:** Gold and colour.
- **Variants:** One.
- **Motion:** None of its own.
- **Construction:** 1 picture(s).
- **Measured:** dark, vivid, warm and cool mixed, high contrast, hard-edged · brightness 20% · saturation 94% · contrast 62% · warm 45% / cool 25% · brighter towards: bottom-left (1)
- **Palette (measured):** #360239 black 60%, #a3110a red 8%, #0f6e07 dark green 4%, #ea650b orange 4%, #19a608 green 3%, #f7ac0b orange 2%

### Paytable board 59

`59` · atlas · 1 parts · largest 600×437 · sheet `sheets/59.webp`

- **Role:** A step of the paytable's collapse picture (inference: the frames show candies collapsing).
- **Subject:** A 6x5 board of candies, some highlighted, in the rope frame.
- **Style:** Promotional key art.
- **Rendering:** Painted composite.
- **Colour:** Measured: #360139, #a4120a, #107e06 (dark, vivid, warm and cool mixed).
- **Lighting:** Radiant.
- **Ambience:** Inviting.
- **Materials:** Gold and colour.
- **Variants:** One.
- **Motion:** None of its own.
- **Construction:** 1 picture(s).
- **Measured:** dark, vivid, warm and cool mixed, high contrast, hard-edged · brightness 20% · saturation 94% · contrast 62% · warm 45% / cool 27% · brighter towards: bottom-left (1)
- **Palette (measured):** #360139 black 61%, #a4120a red 8%, #107e06 dark green 6%, #f39409 orange 5%, #093a97 blue 2%, #e44910 orange 2%

### Paytable board 60

`60` · atlas · 1 parts · largest 600×437 · sheet `sheets/60.webp`

- **Role:** A step of the paytable's collapse picture (inference: the frames show candies collapsing).
- **Subject:** A 6x5 board of candies, some highlighted, in the rope frame.
- **Style:** Promotional key art.
- **Rendering:** Painted composite.
- **Colour:** Measured: #350138, #a41109, #f39409 (dark, vivid, warm and cool mixed).
- **Lighting:** Radiant.
- **Ambience:** Inviting.
- **Materials:** Gold and colour.
- **Variants:** One.
- **Motion:** None of its own.
- **Construction:** 1 picture(s).
- **Measured:** dark, vivid, warm and cool mixed, high contrast, hard-edged · brightness 20% · saturation 95% · contrast 62% · warm 45% / cool 26% · brighter towards: bottom-left (1)
- **Palette (measured):** #350138 black 61%, #a41109 red 8%, #f39409 orange 5%, #0d6f05 dark green 4%, #1aa808 green 4%, #e5490f orange 2%

### Paytable board 61

`61` · atlas · 1 parts · largest 600×437 · sheet `sheets/61.webp`

- **Role:** A step of the paytable's collapse picture (inference: the frames show candies collapsing).
- **Subject:** A 6x5 board of candies, some highlighted, in the rope frame.
- **Style:** Promotional key art.
- **Rendering:** Painted composite.
- **Colour:** Measured: #350138, #a41109, #f39409 (dark, vivid, warm and cool mixed).
- **Lighting:** Radiant.
- **Ambience:** Inviting.
- **Materials:** Gold and colour.
- **Variants:** One.
- **Motion:** None of its own.
- **Construction:** 1 picture(s).
- **Measured:** dark, vivid, warm and cool mixed, high contrast, hard-edged · brightness 20% · saturation 95% · contrast 62% · warm 45% / cool 26% · brighter towards: bottom-left (1)
- **Palette (measured):** #350138 black 61%, #a41109 red 8%, #f39409 orange 5%, #0d6f05 dark green 4%, #1aa808 green 4%, #e5490f orange 2%

### Particle boost feature bubbles

`particle_boost_feature_bubbles` · atlas · 1 parts · largest 128×128 · sheet `sheets/particle_boost_feature_bubbles.webp`

- **Role:** A particle sprite.
- **Subject:** A small soft dot or bubble of light.
- **Style:** Hand-painted VFX.
- **Rendering:** Pre-rendered frame sequences and glows, additive.
- **Colour:** Measured: #43d8f8 (bright, vivid, cool).
- **Lighting:** Self-lit.
- **Ambience:** Lively.
- **Materials:** Light, fire, sparkle.
- **Variants:** One.
- **Motion:** None of its own.
- **Construction:** 1 picture(s).
- **Measured:** bright, vivid, cool, low contrast, glow or soft effect · brightness 73% · saturation 73% · contrast 13% · warm 0% / cool 100%
- **Palette (measured):** #43d8f8 cyan 100%

### Particle deactivation fx reels particles

`particle_deactivation_fx_reels_particles` · atlas · 1 parts · largest 128×128 · sheet `sheets/particle_deactivation_fx_reels_particles.webp`

- **Role:** A particle sprite.
- **Subject:** A small soft dot or bubble of light.
- **Style:** Hand-painted VFX.
- **Rendering:** Pre-rendered frame sequences and glows, additive.
- **Colour:** Measured: #b3b3b3, #dbdbdb (bright, muted, neutral).
- **Lighting:** Self-lit.
- **Ambience:** Lively.
- **Materials:** Light, fire, sparkle.
- **Variants:** One.
- **Motion:** None of its own.
- **Construction:** 1 picture(s).
- **Measured:** bright, muted, neutral, low contrast, glow or soft effect · brightness 74% · saturation 0% · contrast 19% · warm 0% / cool 0%
- **Palette (measured):** #b3b3b3 grey 73%, #dbdbdb white 26%

### Emitter coinsparkles particle

`emitter_coinsparkles_particle` · atlas · 1 parts · largest 40×40 · sheet `sheets/emitter_coinsparkles_particle.webp`

- **Role:** A particle sprite.
- **Subject:** A small soft dot or bubble of light.
- **Style:** Hand-painted VFX.
- **Rendering:** Pre-rendered frame sequences and glows, additive.
- **Colour:** Measured: #e7ba4d, #fdf2cf, #f0d38e (bright, saturated, warm).
- **Lighting:** Self-lit.
- **Ambience:** Lively.
- **Materials:** Light, fire, sparkle.
- **Variants:** One.
- **Motion:** None of its own.
- **Construction:** 1 picture(s).
- **Measured:** bright, saturated, warm, medium contrast, glow or soft effect, strong highlights · brightness 79% · saturation 54% · contrast 28% · warm 100% / cool 0%
- **Palette (measured):** #e7ba4d orange 64%, #fdf2cf light gold 22%, #f0d38e orange 11%, #d4920b orange 2%

### Light particle

`light_particle` · atlas · 1 parts · largest 70×70 · sheet `sheets/light_particle.webp`

- **Role:** A particle sprite.
- **Subject:** A small soft dot or bubble of light.
- **Style:** Hand-painted VFX.
- **Rendering:** Pre-rendered frame sequences and glows, additive.
- **Colour:** Measured: #fad1fb (bright, muted, neutral).
- **Lighting:** Self-lit.
- **Ambience:** Lively.
- **Materials:** Light, fire, sparkle.
- **Variants:** One.
- **Motion:** None of its own.
- **Construction:** 1 picture(s).
- **Measured:** bright, muted, neutral, low contrast, glow or soft effect · brightness 87% · saturation 17% · contrast 0% · warm 0% / cool 0%
- **Palette (measured):** #fad1fb light magenta 100%

### Orange particle

`orange_particle` · atlas · 1 parts · largest 70×70 · sheet `sheets/orange_particle.webp`

- **Role:** A particle sprite.
- **Subject:** A small soft dot or bubble of light.
- **Style:** Hand-painted VFX.
- **Rendering:** Pre-rendered frame sequences and glows, additive.
- **Colour:** Measured: #ffef0f (bright, vivid, warm).
- **Lighting:** Self-lit.
- **Ambience:** Lively.
- **Materials:** Light, fire, sparkle.
- **Variants:** One.
- **Motion:** None of its own.
- **Construction:** 1 picture(s).
- **Measured:** bright, vivid, warm, low contrast, glow or soft effect, strong highlights · brightness 89% · saturation 94% · contrast 0% · warm 100% / cool 0%
- **Palette (measured):** #ffef0f gold 100%

### Particle trail fx 1

`particle_trail_fx_1` · atlas · 1 parts · largest 128×128 · sheet `sheets/particle_trail_fx_1.webp`

- **Role:** A particle sprite.
- **Subject:** A small soft dot or bubble of light.
- **Style:** Hand-painted VFX.
- **Rendering:** Pre-rendered frame sequences and glows, additive.
- **Colour:** Measured: #31ceea (bright, vivid, cool).
- **Lighting:** Self-lit.
- **Ambience:** Lively.
- **Materials:** Light, fire, sparkle.
- **Variants:** One.
- **Motion:** None of its own.
- **Construction:** 1 picture(s).
- **Measured:** bright, vivid, cool, low contrast, glow or soft effect · brightness 69% · saturation 79% · contrast 8% · warm 0% / cool 100%
- **Palette (measured):** #31ceea cyan 100%

### Particle trail fx 2

`particle_trail_fx_2` · atlas · 1 parts · largest 128×128 · sheet `sheets/particle_trail_fx_2.webp`

- **Role:** A particle sprite.
- **Subject:** A small soft dot or bubble of light.
- **Style:** Hand-painted VFX.
- **Rendering:** Pre-rendered frame sequences and glows, additive.
- **Colour:** Measured: #43d8f8 (bright, vivid, cool).
- **Lighting:** Self-lit.
- **Ambience:** Lively.
- **Materials:** Light, fire, sparkle.
- **Variants:** One.
- **Motion:** None of its own.
- **Construction:** 1 picture(s).
- **Measured:** bright, vivid, cool, low contrast, glow or soft effect · brightness 73% · saturation 73% · contrast 13% · warm 0% / cool 100%
- **Palette (measured):** #43d8f8 cyan 100%

### Rainbow particle

`rainbow_particle` · atlas · 1 parts · largest 144×144 · sheet `sheets/rainbow_particle.webp`

- **Role:** A particle sprite.
- **Subject:** A small soft dot or bubble of light.
- **Style:** Hand-painted VFX.
- **Rendering:** Pre-rendered frame sequences and glows, additive.
- **Colour:** Measured: #fea765, #cdfc45, #aa4cfe (bright, vivid, warm and cool mixed).
- **Lighting:** Self-lit.
- **Ambience:** Lively.
- **Materials:** Light, fire, sparkle.
- **Variants:** One.
- **Motion:** None of its own.
- **Construction:** 1 picture(s).
- **Measured:** bright, vivid, warm and cool mixed, medium contrast, glow or soft effect, strong highlights · brightness 68% · saturation 62% · contrast 52% · warm 32% / cool 49% · brighter towards: bottom (1)
- **Palette (measured):** #fea765 orange 9%, #cdfc45 green 8%, #aa4cfe purple 8%, #ff4caa magenta 8%, #40eef1 cyan 8%, #b5fdb1 light green 7%

### Rainbow particle dark

`rainbow_particle_dark` · atlas · 1 parts · largest 144×144 · sheet `sheets/rainbow_particle_dark.webp`

- **Role:** A particle sprite.
- **Subject:** A small soft dot or bubble of light.
- **Style:** Hand-painted VFX.
- **Rendering:** Pre-rendered frame sequences and glows, additive.
- **Colour:** Measured: #1817fe, #ff1616, #15ff18 (mid-tone, vivid, warm and cool mixed).
- **Lighting:** Self-lit.
- **Ambience:** Lively.
- **Materials:** Light, fire, sparkle.
- **Variants:** One.
- **Motion:** None of its own.
- **Construction:** 1 picture(s).
- **Measured:** mid-tone, vivid, warm and cool mixed, high contrast, glow or soft effect · brightness 50% · saturation 90% · contrast 71% · warm 32% / cool 50% · brighter towards: bottom-left (1)
- **Palette (measured):** #1817fe blue 11%, #ff1616 red 10%, #15ff18 green 10%, #fe7211 orange 6%, #156afe blue 6%, #64ff12 green 5%

### Red particle

`red_particle` · atlas · 1 parts · largest 70×70 · sheet `sheets/red_particle.webp`

- **Role:** A particle sprite.
- **Subject:** A small soft dot or bubble of light.
- **Style:** Hand-painted VFX.
- **Rendering:** Pre-rendered frame sequences and glows, additive.
- **Colour:** Measured: #dd0001 (dark, vivid, warm).
- **Lighting:** Self-lit.
- **Ambience:** Lively.
- **Materials:** Light, fire, sparkle.
- **Variants:** One.
- **Motion:** None of its own.
- **Construction:** 1 picture(s).
- **Measured:** dark, vivid, warm, low contrast, glow or soft effect · brightness 18% · saturation 100% · contrast 0% · warm 100% / cool 0%
- **Palette (measured):** #dd0001 red 100%

### Violet particle

`violet_particle` · atlas · 1 parts · largest 70×70 · sheet `sheets/violet_particle.webp`

- **Role:** A particle sprite.
- **Subject:** A small soft dot or bubble of light.
- **Style:** Hand-painted VFX.
- **Rendering:** Pre-rendered frame sequences and glows, additive.
- **Colour:** Measured: #ea00f8 (dark, vivid, warm and cool mixed).
- **Lighting:** Self-lit.
- **Ambience:** Lively.
- **Materials:** Light, fire, sparkle.
- **Variants:** One.
- **Motion:** None of its own.
- **Construction:** 1 picture(s).
- **Measured:** dark, vivid, warm and cool mixed, low contrast, glow or soft effect · brightness 26% · saturation 100% · contrast 0% · warm 50% / cool 0%
- **Palette (measured):** #ea00f8 magenta 100%

### White particle

`white_particle` · atlas · 1 parts · largest 70×70 · sheet `sheets/white_particle.webp`

- **Role:** A particle sprite.
- **Subject:** A small soft dot or bubble of light.
- **Style:** Hand-painted VFX.
- **Rendering:** Pre-rendered frame sequences and glows, additive.
- **Colour:** Measured: #ffffff (bright, muted, neutral).
- **Lighting:** Self-lit.
- **Ambience:** Lively.
- **Materials:** Light, fire, sparkle.
- **Variants:** One.
- **Motion:** None of its own.
- **Construction:** 1 picture(s).
- **Measured:** bright, muted, neutral, low contrast, glow or soft effect, strong highlights · brightness 100% · saturation 0% · contrast 0% · warm 0% / cool 0%
- **Palette (measured):** #ffffff white 100%

### Bubble

`bubble` · atlas · 1 parts · largest 23×24 · sheet `sheets/bubble.webp`

- **Role:** A particle sprite.
- **Subject:** A small soft dot or bubble of light.
- **Style:** Hand-painted VFX.
- **Rendering:** Pre-rendered frame sequences and glows, additive.
- **Colour:** Measured: #eaeef5, #b6bac7, #3e070b (bright, muted, warm).
- **Lighting:** Self-lit.
- **Ambience:** Lively.
- **Materials:** Light, fire, sparkle.
- **Variants:** One.
- **Motion:** None of its own.
- **Construction:** 1 picture(s).
- **Measured:** bright, muted, warm, medium contrast, glow or soft effect, strong highlights · brightness 69% · saturation 22% · contrast 52% · warm 75% / cool 24%
- **Palette (measured):** #eaeef5 light blue 39%, #b6bac7 blue 35%, #3e070b dark red 14%, #69677f grey 6%, #928490 grey 4%, #482f3e dark magenta 2%

### Particle buy bonus back particles

`particle_buy_bonus_back_particles` · atlas · 1 parts · largest 64×64 · sheet `sheets/particle_buy_bonus_back_particles.webp`

- **Role:** A particle sprite.
- **Subject:** A small soft dot or bubble of light.
- **Style:** Hand-painted VFX.
- **Rendering:** Pre-rendered frame sequences and glows, additive.
- **Colour:** Measured: #feed27 (bright, vivid, warm).
- **Lighting:** Self-lit.
- **Ambience:** Lively.
- **Materials:** Light, fire, sparkle.
- **Variants:** One.
- **Motion:** None of its own.
- **Construction:** 1 picture(s).
- **Measured:** bright, vivid, warm, low contrast, glow or soft effect, strong highlights · brightness 89% · saturation 85% · contrast 0% · warm 100% / cool 0%
- **Palette (measured):** #feed27 gold 100%

### Particle ambient bubbles

`particle_ambient_bubbles` · atlas · 1 parts · largest 128×128 · sheet `sheets/particle_ambient_bubbles.webp`

- **Role:** A particle sprite.
- **Subject:** A small soft dot or bubble of light.
- **Style:** Hand-painted VFX.
- **Rendering:** Pre-rendered frame sequences and glows, additive.
- **Colour:** Measured: #43d8f8 (bright, vivid, cool).
- **Lighting:** Self-lit.
- **Ambience:** Lively.
- **Materials:** Light, fire, sparkle.
- **Variants:** One.
- **Motion:** None of its own.
- **Construction:** 1 picture(s).
- **Measured:** bright, vivid, cool, low contrast, glow or soft effect · brightness 73% · saturation 73% · contrast 13% · warm 0% / cool 100%
- **Palette (measured):** #43d8f8 cyan 100%


## Game interface

Buttons, counters and panels drawn for this game.

### Total win panel

`total_win_panel` · skeleton · 6 parts · largest 256×512 · sheet `sheets/total_win_panel.webp`

- **Role:** The win counter.
- **Subject:** Light parts and a counter ground.
- **Style:** Clean bevelled casino game interface.
- **Rendering:** Painted bevel and lettering.
- **Colour:** Not measurable.
- **Lighting:** Rim glow.
- **Ambience:** Functional.
- **Materials:** Lacquer, gold.
- **Variants:** Static and multiply states.
- **Motion:** Five animations.
- **Construction:** Spine 3.7.94 rig, 13 bones, over 6 pictures.
- **Skeleton (from the file):** Spine 3.7.94 · 13 bones · 18 slots · animations: counter_static (0.0 s), multiply (1.0 s), multiply_add (0.5 s), multiply_fs (1.5 s), multiply_start (0.5 s)

### Extra bet glow

`ante_bet_back` · skeleton · 2 parts · largest 365×364 · sheet `sheets/ante_bet_back.webp`

- **Role:** Glow when the Extra Bet is on.
- **Subject:** A white square with a magenta glow.
- **Style:** Clean bevelled casino game interface.
- **Rendering:** Painted bevel and lettering.
- **Colour:** Measured: #fffeff, #650557, #c757b6 (bright, saturated, warm and cool mixed).
- **Lighting:** Rim glow.
- **Ambience:** Functional.
- **Materials:** Lacquer, gold.
- **Variants:** Active and static.
- **Motion:** Two animations.
- **Construction:** Spine 3.7.94 rig, 5 bones, over 2 pictures.
- **Skeleton (from the file):** Spine 3.7.94 · 5 bones · 3 slots · animations: bet_active (3.0 s), bet_active_static (3.0 s)
- **Measured:** bright, saturated, warm and cool mixed, high contrast, glow or soft effect, strong highlights · brightness 71% · saturation 30% · contrast 79% · warm 50% / cool 0%
- **Palette (measured):** #fffeff light magenta 58%, #650557 dark magenta 15%, #c757b6 magenta 10%, #1f001a black 6%, #ebafe2 light magenta 5%, #9f228b magenta 4%

### Total multiplier box

`Multiplier_Box` · skeleton · 65 parts · largest 220×161 · sheet `sheets/Multiplier_Box.webp`

- **Role:** The box showing the total multiplier.
- **Subject:** A rainbow-filled rounded box in a red-gold frame with x20.
- **Style:** Clean bevelled casino game interface.
- **Rendering:** Painted bevel and lettering.
- **Colour:** Measured: #029e94, #bd9207, #2e322f (mid-tone, vivid, warm and cool mixed).
- **Lighting:** Rim glow.
- **Ambience:** Functional.
- **Materials:** Lacquer, gold.
- **Variants:** One.
- **Motion:** Hit and idle.
- **Construction:** Spine 3.7.94 rig, 10 bones, over 65 pictures.
- **Skeleton (from the file):** Spine 3.7.94 · 10 bones · 9 slots · animations: hit (1.0 s), idle (8.0 s)
- **Measured:** mid-tone, vivid, warm and cool mixed, medium contrast, glow or soft effect · brightness 34% · saturation 85% · contrast 47% · warm 39% / cool 42% · brighter towards: top-left (20), top-right (15), top (9)
- **Palette (measured):** #029e94 cyan 13%, #bd9207 gold 9%, #2e322f grey 9%, #7c1310 dark red 7%, #9f4b0e brown 6%, #100f10 black 6%

### Buy bonus cards

`buy_bonus` · skeleton · 72 parts · largest 559×776 · sheet `sheets/buy_bonus.webp`

- **Role:** Cards of the buy window.
- **Subject:** A tall blue card in a red-gold rope frame, a rainbow card and gold frames.
- **Style:** Clean bevelled casino game interface.
- **Rendering:** Painted bevel and lettering.
- **Colour:** Measured: #0126a0, #0146eb, #f9cd05 (mid-tone, vivid, warm and cool mixed).
- **Lighting:** Rim glow.
- **Ambience:** Functional.
- **Materials:** Lacquer, gold.
- **Variants:** Blue and rainbow, active or not.
- **Motion:** Four animations.
- **Construction:** Spine 3.7.94 rig, 3 bones, over 72 pictures.
- **Skeleton (from the file):** Spine 3.7.94 · 3 bones · 12 slots · animations: blue_de-activated (0.0 s), blue_idle (2.0 s), rainbow_de-activated (0.0 s), rainbow_idle (2.0 s)
- **Measured:** mid-tone, vivid, warm and cool mixed, medium contrast, hard-edged · brightness 38% · saturation 95% · contrast 46% · warm 40% / cool 54% · brighter towards: top-right (20), bottom (12), bottom-left (12)
- **Palette (measured):** #0126a0 blue 23%, #0146eb blue 17%, #f9cd05 gold 17%, #f47304 orange 10%, #0c0505 black 5%, #06f00d green 5%

### Paytable picture 1

`paytable_mob-01` · atlas · 1 parts · largest 506×348 · sheet `sheets/paytable_mob-01.webp`

- **Role:** A picture on the paytable pages.
- **Subject:** Multiplier coins x2, x10, x20, x50, x1000.
- **Style:** Clean bevelled casino game interface.
- **Rendering:** Painted bevel and lettering.
- **Colour:** Measured: #f9ca09, #8a1007, #ea8b09 (mid-tone, vivid, warm and cool mixed).
- **Lighting:** Rim glow.
- **Ambience:** Functional.
- **Materials:** Lacquer, gold.
- **Variants:** One.
- **Motion:** None of its own.
- **Construction:** 1 picture(s).
- **Measured:** mid-tone, vivid, warm and cool mixed, high contrast · brightness 47% · saturation 88% · contrast 81% · warm 70% / cool 23%
- **Palette (measured):** #f9ca09 gold 23%, #8a1007 dark red 14%, #ea8b09 orange 10%, #5b098c dark purple 7%, #c1510d orange 7%, #0e6605 dark green 3%

### Paytable picture 2

`paytable_mob-02` · atlas · 1 parts · largest 709×517 · sheet `sheets/paytable_mob-02.webp`

- **Role:** A picture on the paytable pages.
- **Subject:** A board with multiplier coins.
- **Style:** Clean bevelled casino game interface.
- **Rendering:** Painted bevel and lettering.
- **Colour:** Measured: #360337, #f5ab09, #a5130a (mid-tone, vivid, warm and cool mixed).
- **Lighting:** Rim glow.
- **Ambience:** Functional.
- **Materials:** Lacquer, gold.
- **Variants:** One.
- **Motion:** None of its own.
- **Construction:** 1 picture(s).
- **Measured:** mid-tone, vivid, warm and cool mixed, high contrast, hard-edged · brightness 30% · saturation 90% · contrast 73% · warm 51% / cool 28% · brighter towards: top-left (1)
- **Palette (measured):** #360337 black 33%, #f5ab09 orange 11%, #a5130a red 9%, #1143bd blue 7%, #ed5308 orange 5%, #11780b dark green 5%

### Paytable picture 3

`paytable_mob-03` · atlas · 1 parts · largest 709×512 · sheet `sheets/paytable_mob-03.webp`

- **Role:** A picture on the paytable pages.
- **Subject:** A board with blue bear scatters.
- **Style:** Clean bevelled casino game interface.
- **Rendering:** Painted bevel and lettering.
- **Colour:** Measured: #370337, #a7150a, #f0750a (mid-tone, vivid, warm and cool mixed).
- **Lighting:** Rim glow.
- **Ambience:** Functional.
- **Materials:** Lacquer, gold.
- **Variants:** One.
- **Motion:** None of its own.
- **Construction:** 1 picture(s).
- **Measured:** mid-tone, vivid, warm and cool mixed, high contrast, hard-edged · brightness 32% · saturation 88% · contrast 73% · warm 50% / cool 30%
- **Palette (measured):** #370337 black 30%, #a7150a red 9%, #f0750a orange 8%, #126ecc blue 8%, #700774 dark magenta 4%, #f7cd0f gold 4%

### Paytable picture 4

`paytable_mob-04` · atlas · 1 parts · largest 709×512 · sheet `sheets/paytable_mob-04.webp`

- **Role:** A picture on the paytable pages.
- **Subject:** A board with blue bears and a rainbow bear.
- **Style:** Clean bevelled casino game interface.
- **Rendering:** Painted bevel and lettering.
- **Colour:** Measured: #360337, #a7150b, #f0760a (mid-tone, vivid, warm and cool mixed).
- **Lighting:** Rim glow.
- **Ambience:** Functional.
- **Materials:** Lacquer, gold.
- **Variants:** One.
- **Motion:** None of its own.
- **Construction:** 1 picture(s).
- **Measured:** mid-tone, vivid, warm and cool mixed, high contrast, hard-edged · brightness 33% · saturation 87% · contrast 73% · warm 49% / cool 30%
- **Palette (measured):** #360337 black 30%, #a7150b red 8%, #f0760a orange 8%, #1656bd blue 6%, #710775 dark magenta 4%, #188ce1 blue 4%

### Paytable picture 5

`paytable_mob-05` · atlas · 1 parts · largest 737×414 · sheet `sheets/paytable_mob-05.webp`

- **Role:** A picture on the paytable pages.
- **Subject:** The three gummy bears, blue, green and red, on a heap of gold.
- **Style:** Clean bevelled casino game interface.
- **Rendering:** Painted bevel and lettering.
- **Colour:** Measured: #e3990f, #0257f8, #c60805 (mid-tone, vivid, warm and cool mixed).
- **Lighting:** Rim glow.
- **Ambience:** Functional.
- **Materials:** Lacquer, gold.
- **Variants:** One.
- **Motion:** None of its own.
- **Construction:** 1 picture(s).
- **Measured:** mid-tone, vivid, warm and cool mixed, high contrast · brightness 42% · saturation 92% · contrast 62% · warm 49% / cool 40% · brighter towards: bottom-left (1)
- **Palette (measured):** #e3990f orange 17%, #0257f8 blue 14%, #c60805 red 14%, #04c609 green 11%, #048205 dark green 7%, #0897f9 blue 7%

### Paytable picture 6

`paytable_mob-06` · atlas · 1 parts · largest 323×94 · sheet `sheets/paytable_mob-06.webp`

- **Role:** A picture on the paytable pages.
- **Subject:** The Extra Bet ON switch.
- **Style:** Clean bevelled casino game interface.
- **Rendering:** Painted bevel and lettering.
- **Colour:** Measured: #f9cb08, #06810b, #f18f04 (mid-tone, vivid, warm and cool mixed).
- **Lighting:** Rim glow.
- **Ambience:** Functional.
- **Materials:** Lacquer, gold.
- **Variants:** One.
- **Motion:** None of its own.
- **Construction:** 1 picture(s).
- **Measured:** mid-tone, vivid, warm and cool mixed, high contrast, hard-edged · brightness 59% · saturation 85% · contrast 78% · warm 68% / cool 16% · brighter towards: top-right (1)
- **Palette (measured):** #f9cb08 gold 30%, #06810b dark green 18%, #f18f04 orange 12%, #09c005 green 8%, #7a4808 brown 8%, #fbfbfa white 7%

### Paytable picture 7

`paytable_mob-07` · atlas · 1 parts · largest 152×132 · sheet `sheets/paytable_mob-07.webp`

- **Role:** A picture on the paytable pages.
- **Subject:** The W wild.
- **Style:** Clean bevelled casino game interface.
- **Rendering:** Painted bevel and lettering.
- **Colour:** Measured: #fbbd0a, #900c06, #e46a0a (mid-tone, vivid, warm).
- **Lighting:** Rim glow.
- **Ambience:** Functional.
- **Materials:** Lacquer, gold.
- **Variants:** One.
- **Motion:** None of its own.
- **Construction:** 1 picture(s).
- **Measured:** mid-tone, vivid, warm, high contrast, hard-edged, strong highlights · brightness 58% · saturation 91% · contrast 82% · warm 97% / cool 2% · brighter towards: top (1)
- **Palette (measured):** #fbbd0a orange 41%, #900c06 dark red 20%, #e46a0a orange 9%, #fef11f gold 9%, #fdf056 gold 4%, #500301 dark red 2%

### Paytable picture 8

`paytable_mob-08` · atlas · 1 parts · largest 152×200 · sheet `sheets/paytable_mob-08.webp`

- **Role:** A picture on the paytable pages.
- **Subject:** The blue bear scatter.
- **Style:** Clean bevelled casino game interface.
- **Rendering:** Painted bevel and lettering.
- **Colour:** Measured: #0db5f3, #0663c6, #580d09 (mid-tone, vivid, warm and cool mixed).
- **Lighting:** Rim glow.
- **Ambience:** Functional.
- **Materials:** Lacquer, gold.
- **Variants:** One.
- **Motion:** None of its own.
- **Construction:** 1 picture(s).
- **Measured:** mid-tone, vivid, warm and cool mixed, high contrast, hard-edged · brightness 50% · saturation 85% · contrast 84% · warm 34% / cool 65% · brighter towards: top (1)
- **Palette (measured):** #0db5f3 cyan 28%, #0663c6 blue 18%, #580d09 dark red 10%, #fbea0f gold 7%, #c22f06 red 6%, #56f0fb cyan 6%

### Paytable picture 9

`paytable_mob-09` · atlas · 1 parts · largest 152×170 · sheet `sheets/paytable_mob-09.webp`

- **Role:** A picture on the paytable pages.
- **Subject:** The rainbow bear super scatter.
- **Style:** Clean bevelled casino game interface.
- **Rendering:** Painted bevel and lettering.
- **Colour:** Measured: #580b06, #c1290b, #faeb12 (mid-tone, vivid, warm and cool mixed).
- **Lighting:** Rim glow.
- **Ambience:** Functional.
- **Materials:** Lacquer, gold.
- **Variants:** One.
- **Motion:** None of its own.
- **Construction:** 1 picture(s).
- **Measured:** mid-tone, vivid, warm and cool mixed, high contrast, hard-edged · brightness 46% · saturation 78% · contrast 85% · warm 64% / cool 29% · brighter towards: top (1)
- **Palette (measured):** #580b06 dark red 14%, #c1290b red 13%, #faeb12 gold 8%, #f7f0ec light orange 4%

### Paytable picture 10

`paytable_mob-10` · atlas · 1 parts · largest 152×132 · sheet `sheets/paytable_mob-10.webp`

- **Role:** A picture on the paytable pages.
- **Subject:** The red lollipop.
- **Style:** Clean bevelled casino game interface.
- **Rendering:** Painted bevel and lettering.
- **Colour:** Measured: #e10b0d, #6a0203, #ae0809 (mid-tone, vivid, warm).
- **Lighting:** Rim glow.
- **Ambience:** Functional.
- **Materials:** Lacquer, gold.
- **Variants:** One.
- **Motion:** None of its own.
- **Construction:** 1 picture(s).
- **Measured:** mid-tone, vivid, warm, high contrast, hard-edged · brightness 34% · saturation 79% · contrast 85% · warm 100% / cool 0% · brighter towards: top (1)
- **Palette (measured):** #e10b0d red 29%, #6a0203 dark red 21%, #ae0809 red 14%, #fde7d6 light orange 10%, #e63f3e red 7%, #f17c7a red 7%

### Paytable picture 11

`paytable_mob-11` · atlas · 1 parts · largest 152×132 · sheet `sheets/paytable_mob-11.webp`

- **Role:** A picture on the paytable pages.
- **Subject:** The green gumdrops.
- **Style:** Clean bevelled casino game interface.
- **Rendering:** Painted bevel and lettering.
- **Colour:** Measured: #0d8302, #13e705, #42c808 (mid-tone, vivid, warm and cool mixed).
- **Lighting:** Rim glow.
- **Ambience:** Functional.
- **Materials:** Lacquer, gold.
- **Variants:** One.
- **Motion:** None of its own.
- **Construction:** 1 picture(s).
- **Measured:** mid-tone, vivid, warm and cool mixed, high contrast, hard-edged · brightness 51% · saturation 95% · contrast 67% · warm 10% / cool 45% · brighter towards: top (1)
- **Palette (measured):** #0d8302 dark green 51%, #13e705 green 14%, #42c808 green 8%, #7be20b green 6%, #cbf814 green 6%, #053d02 dark green 5%

### Paytable picture 12

`paytable_mob-12` · atlas · 1 parts · largest 153×132 · sheet `sheets/paytable_mob-12.webp`

- **Role:** A picture on the paytable pages.
- **Subject:** The pink candy.
- **Style:** Clean bevelled casino game interface.
- **Rendering:** Painted bevel and lettering.
- **Colour:** Measured: #870578, #f308e8, #d40cac (mid-tone, vivid, warm and cool mixed).
- **Lighting:** Rim glow.
- **Ambience:** Functional.
- **Materials:** Lacquer, gold.
- **Variants:** One.
- **Motion:** None of its own.
- **Construction:** 1 picture(s).
- **Measured:** mid-tone, vivid, warm and cool mixed, high contrast, hard-edged · brightness 29% · saturation 87% · contrast 66% · warm 61% / cool 0% · brighter towards: top-right (1)
- **Palette (measured):** #870578 dark magenta 33%, #f308e8 magenta 13%, #d40cac magenta 12%, #57024b dark magenta 10%, #f44421 red 6%, #970c13 red 4%

### Paytable picture 13

`paytable_mob-13` · atlas · 1 parts · largest 152×132 · sheet `sheets/paytable_mob-13.webp`

- **Role:** A picture on the paytable pages.
- **Subject:** The blue banana candy.
- **Style:** Clean bevelled casino game interface.
- **Rendering:** Painted bevel and lettering.
- **Colour:** Measured: #032eb2, #35adf7, #0c62ed (mid-tone, vivid, cool).
- **Lighting:** Rim glow.
- **Ambience:** Functional.
- **Materials:** Lacquer, gold.
- **Variants:** One.
- **Motion:** None of its own.
- **Construction:** 1 picture(s).
- **Measured:** mid-tone, vivid, cool, high contrast, hard-edged · brightness 32% · saturation 91% · contrast 67% · warm 0% / cool 100%
- **Palette (measured):** #032eb2 blue 56%, #35adf7 blue 18%, #0c62ed blue 17%, #62edfd cyan 4%, #011273 dark blue 2%, #bdfdff light cyan 2%

### Paytable picture 14

`paytable_mob-14` · atlas · 1 parts · largest 125×109 · sheet `sheets/paytable_mob-14.webp`

- **Role:** A picture on the paytable pages.
- **Subject:** The red heart.
- **Style:** Clean bevelled casino game interface.
- **Rendering:** Painted bevel and lettering.
- **Colour:** Measured: #e71b08, #7c0803, #af0e04 (dark, vivid, warm).
- **Lighting:** Rim glow.
- **Ambience:** Functional.
- **Materials:** Lacquer, gold.
- **Variants:** One.
- **Motion:** None of its own.
- **Construction:** 1 picture(s).
- **Measured:** dark, vivid, warm, medium contrast, hard-edged · brightness 25% · saturation 94% · contrast 42% · warm 100% / cool 0% · brighter towards: top-left (1)
- **Palette (measured):** #e71b08 red 53%, #7c0803 dark red 27%, #af0e04 red 13%

### Paytable picture 15

`paytable_mob-15` · atlas · 1 parts · largest 116×108 · sheet `sheets/paytable_mob-15.webp`

- **Role:** A picture on the paytable pages.
- **Subject:** The green triangle.
- **Style:** Clean bevelled casino game interface.
- **Rendering:** Painted bevel and lettering.
- **Colour:** Measured: #0e7d0e, #30ba1e, #72e342 (mid-tone, vivid, warm and cool mixed).
- **Lighting:** Rim glow.
- **Ambience:** Functional.
- **Materials:** Lacquer, gold.
- **Variants:** One.
- **Motion:** None of its own.
- **Construction:** 1 picture(s).
- **Measured:** mid-tone, vivid, warm and cool mixed, medium contrast, hard-edged · brightness 50% · saturation 84% · contrast 58% · warm 0% / cool 50% · brighter towards: top-left (1)
- **Palette (measured):** #0e7d0e dark green 52%, #30ba1e green 32%, #72e342 green 8%, #b3f77e green 6%, #ebfed0 light green 2%

### Paytable picture 16

`paytable_mob-16` · atlas · 1 parts · largest 109×109 · sheet `sheets/paytable_mob-16.webp`

- **Role:** A picture on the paytable pages.
- **Subject:** The pink square.
- **Style:** Clean bevelled casino game interface.
- **Rendering:** Painted bevel and lettering.
- **Colour:** Measured: #c71895, #f127e4, #7c0954 (mid-tone, vivid, warm and cool mixed).
- **Lighting:** Rim glow.
- **Ambience:** Functional.
- **Materials:** Lacquer, gold.
- **Variants:** One.
- **Motion:** None of its own.
- **Construction:** 1 picture(s).
- **Measured:** mid-tone, vivid, warm and cool mixed, medium contrast, hard-edged · brightness 30% · saturation 84% · contrast 54% · warm 52% / cool 0% · brighter towards: top-left (1)
- **Palette (measured):** #c71895 magenta 48%, #f127e4 magenta 20%, #7c0954 dark magenta 19%, #aa1152 magenta 6%, #fd8dfb light magenta 4%, #ffe3ff light magenta 3%

### Paytable picture 17

`paytable_mob-17` · atlas · 1 parts · largest 108×104 · sheet `sheets/paytable_mob-17.webp`

- **Role:** A picture on the paytable pages.
- **Subject:** The blue round candy.
- **Style:** Clean bevelled casino game interface.
- **Rendering:** Painted bevel and lettering.
- **Colour:** Measured: #184ec2, #3292ea, #5ed0fb (mid-tone, vivid, cool).
- **Lighting:** Rim glow.
- **Ambience:** Functional.
- **Materials:** Lacquer, gold.
- **Variants:** One.
- **Motion:** None of its own.
- **Construction:** 1 picture(s).
- **Measured:** mid-tone, vivid, cool, high contrast, hard-edged · brightness 46% · saturation 77% · contrast 72% · warm 0% / cool 100% · brighter towards: top-left (1)
- **Palette (measured):** #184ec2 blue 47%, #3292ea blue 30%, #5ed0fb cyan 10%, #d1fafe light cyan 5%, #96edfe light cyan 4%, #030edf blue 3%

### Paytable picture 18

`paytable_mob-18` · atlas · 1 parts · largest 100×92 · sheet `sheets/paytable_mob-18.webp`

- **Role:** A picture on the paytable pages.
- **Subject:** The orange bean.
- **Style:** Clean bevelled casino game interface.
- **Rendering:** Painted bevel and lettering.
- **Colour:** Measured: #f44e04, #fe9a07, #be1d00 (mid-tone, vivid, warm).
- **Lighting:** Rim glow.
- **Ambience:** Functional.
- **Materials:** Lacquer, gold.
- **Variants:** One.
- **Motion:** None of its own.
- **Construction:** 1 picture(s).
- **Measured:** mid-tone, vivid, warm, medium contrast, hard-edged · brightness 46% · saturation 98% · contrast 50% · warm 100% / cool 0% · brighter towards: top-left (1)
- **Palette (measured):** #f44e04 orange 71%, #fe9a07 orange 16%, #be1d00 red 9%, #ffd018 gold 3%

### Paytable picture 19

`paytable_mob-19` · atlas · 1 parts · largest 224×157 · sheet `sheets/paytable_mob-19.webp`

- **Role:** A picture on the paytable pages.
- **Subject:** A win formation on a grid (green).
- **Style:** Clean bevelled casino game interface.
- **Rendering:** Painted bevel and lettering.
- **Colour:** Measured: #692d08, #0bab03, #0ad803 (mid-tone, vivid, warm and cool mixed).
- **Lighting:** Rim glow.
- **Ambience:** Functional.
- **Materials:** Lacquer, gold.
- **Variants:** One.
- **Motion:** None of its own.
- **Construction:** 1 picture(s).
- **Measured:** mid-tone, vivid, warm and cool mixed, medium contrast · brightness 38% · saturation 96% · contrast 42% · warm 46% / cool 27% · brighter towards: bottom (1)
- **Palette (measured):** #692d08 brown 46%, #0bab03 green 43%, #0ad803 green 11%

### Paytable picture 20

`paytable_mob-20` · atlas · 1 parts · largest 224×157 · sheet `sheets/paytable_mob-20.webp`

- **Role:** A picture on the paytable pages.
- **Subject:** A no-win formation on a grid (brown and gold).
- **Style:** Clean bevelled casino game interface.
- **Rendering:** Painted bevel and lettering.
- **Colour:** Measured: #6a2d08, #fbd104 (mid-tone, vivid, warm).
- **Lighting:** Rim glow.
- **Ambience:** Functional.
- **Materials:** Lacquer, gold.
- **Variants:** One.
- **Motion:** None of its own.
- **Construction:** 1 picture(s).
- **Measured:** mid-tone, vivid, warm, high contrast · brightness 35% · saturation 94% · contrast 66% · warm 100% / cool 0% · brighter towards: bottom-left (1)
- **Palette (measured):** #6a2d08 brown 76%, #fbd104 gold 23%

### Win panel

`win_panel` · atlas · 1 parts · largest 238×60 · sheet `sheets/win_panel.webp`

- **Role:** A small win plate.
- **Subject:** A dark bar in a red-gold frame.
- **Style:** Clean bevelled casino game interface.
- **Rendering:** Painted bevel and lettering.
- **Colour:** Measured: #360135, #f67f0b, #920907 (dark, vivid, warm and cool mixed).
- **Lighting:** Rim glow.
- **Ambience:** Functional.
- **Materials:** Lacquer, gold.
- **Variants:** One.
- **Motion:** None of its own.
- **Construction:** 1 picture(s).
- **Measured:** dark, vivid, warm and cool mixed, high contrast, hard-edged · brightness 24% · saturation 97% · contrast 67% · warm 68% / cool 12%
- **Palette (measured):** #360135 black 56%, #f67f0b orange 23%, #920907 dark red 10%, #fed311 gold 5%, #ca3a13 red 5%

### Win panel (large)

`win_panel_large` · atlas · 1 parts · largest 238×60 · sheet `sheets/win_panel_large.webp`

- **Role:** A large win plate.
- **Subject:** A dark bar in a red-gold frame.
- **Style:** Clean bevelled casino game interface.
- **Rendering:** Painted bevel and lettering.
- **Colour:** Measured: #360135, #f57e0a, #930806 (dark, vivid, warm and cool mixed).
- **Lighting:** Rim glow.
- **Ambience:** Functional.
- **Materials:** Lacquer, gold.
- **Variants:** One.
- **Motion:** None of its own.
- **Construction:** 1 picture(s).
- **Measured:** dark, vivid, warm and cool mixed, high contrast, hard-edged · brightness 23% · saturation 98% · contrast 67% · warm 66% / cool 14%
- **Palette (measured):** #360135 black 58%, #f57e0a orange 23%, #930806 red 10%, #fed512 gold 4%, #d13f11 red 4%

### History box

`history_pannal_box` · atlas · 1 parts · largest 225×207 · sheet `sheets/history_pannal_box.webp`

- **Role:** A box for past wins (inference).
- **Subject:** A violet box with a gold-violet edge.
- **Style:** Clean bevelled casino game interface.
- **Rendering:** Painted bevel and lettering.
- **Colour:** Measured: #36013c, #c51bef, #5c027b (dark, vivid, warm and cool mixed).
- **Lighting:** Rim glow.
- **Ambience:** Functional.
- **Materials:** Lacquer, gold.
- **Variants:** One.
- **Motion:** None of its own.
- **Construction:** 1 picture(s).
- **Measured:** dark, vivid, warm and cool mixed, medium contrast, hard-edged · brightness 11% · saturation 97% · contrast 28% · warm 28% / cool 43%
- **Palette (measured):** #36013c black 79%, #c51bef purple 9%, #5c027b dark purple 5%, #9311b7 purple 5%, #e75dfa magenta 2%

### B button (disabled)

`disabled` · atlas · 63 parts · largest 150×150 · sheet `sheets/disabled.webp`

- **Role:** A round button lettered B with circling arrows (the same button as in the other Playson games; its use is inference).
- **Subject:** A white B inside two circling arrows.
- **Style:** Clean bevelled casino game interface.
- **Rendering:** Painted bevel and lettering.
- **Colour:** Measured: #fefefe (bright, muted, neutral).
- **Lighting:** Rim glow.
- **Ambience:** Functional.
- **Materials:** Lacquer, gold.
- **Variants:** 63 frames in this state.
- **Motion:** The arrows turn.
- **Construction:** 63 picture(s).
- **Measured:** bright, muted, neutral, high contrast, glow or soft effect, strong highlights · brightness 100% · saturation 0% · contrast 100% · warm 0% / cool 0%
- **Palette (measured):** #fefefe white 100%

### B button (pressed)

`down` · atlas · 63 parts · largest 150×150 · sheet `sheets/down.webp`

- **Role:** A round button lettered B with circling arrows (the same button as in the other Playson games; its use is inference).
- **Subject:** A white B inside two circling arrows.
- **Style:** Clean bevelled casino game interface.
- **Rendering:** Painted bevel and lettering.
- **Colour:** Measured: #ffffff (bright, muted, neutral).
- **Lighting:** Rim glow.
- **Ambience:** Functional.
- **Materials:** Lacquer, gold.
- **Variants:** 63 frames in this state.
- **Motion:** The arrows turn.
- **Construction:** 63 picture(s).
- **Measured:** bright, muted, neutral, low contrast, strong highlights · brightness 100% · saturation 0% · contrast 0% · warm 0% / cool 0%
- **Palette (measured):** #ffffff white 100%

### B button (hovered)

`over` · atlas · 63 parts · largest 150×150 · sheet `sheets/over.webp`

- **Role:** A round button lettered B with circling arrows (the same button as in the other Playson games; its use is inference).
- **Subject:** A white B inside two circling arrows.
- **Style:** Clean bevelled casino game interface.
- **Rendering:** Painted bevel and lettering.
- **Colour:** Measured: #ffffff (bright, muted, neutral).
- **Lighting:** Rim glow.
- **Ambience:** Functional.
- **Materials:** Lacquer, gold.
- **Variants:** 63 frames in this state.
- **Motion:** The arrows turn.
- **Construction:** 63 picture(s).
- **Measured:** bright, muted, neutral, low contrast, strong highlights · brightness 100% · saturation 0% · contrast 0% · warm 0% / cool 0%
- **Palette (measured):** #ffffff white 100%

### B button (normal)

`up` · atlas · 63 parts · largest 150×150 · sheet `sheets/up.webp`

- **Role:** A round button lettered B with circling arrows (the same button as in the other Playson games; its use is inference).
- **Subject:** A white B inside two circling arrows.
- **Style:** Clean bevelled casino game interface.
- **Rendering:** Painted bevel and lettering.
- **Colour:** Measured: #ffffff (bright, muted, neutral).
- **Lighting:** Rim glow.
- **Ambience:** Functional.
- **Materials:** Lacquer, gold.
- **Variants:** 63 frames in this state.
- **Motion:** The arrows turn.
- **Construction:** 63 picture(s).
- **Measured:** bright, muted, neutral, low contrast, strong highlights · brightness 100% · saturation 0% · contrast 0% · warm 0% / cool 0%
- **Palette (measured):** #ffffff white 100%

### Total multiplier ground

`total_multi_box` · atlas · 1 parts · largest 207×154 · sheet `sheets/total_multi_box.webp`

- **Role:** Ground of the multiplier box.
- **Subject:** A rainbow gradient rounded square in a red frame.
- **Style:** Clean bevelled casino game interface.
- **Rendering:** Painted bevel and lettering.
- **Colour:** Measured: #02e4f0, #fb8410, #f9d70b (mid-tone, vivid, warm and cool mixed).
- **Lighting:** Rim glow.
- **Ambience:** Functional.
- **Materials:** Lacquer, gold.
- **Variants:** One.
- **Motion:** None of its own.
- **Construction:** 1 picture(s).
- **Measured:** mid-tone, vivid, warm and cool mixed, high contrast, hard-edged · brightness 51% · saturation 88% · contrast 74% · warm 59% / cool 32% · brighter towards: top (1)
- **Palette (measured):** #02e4f0 cyan 15%, #fb8410 orange 13%, #f9d70b gold 10%, #7f0408 dark red 10%, #296bfc blue 6%, #ffa8f6 light magenta 3%

### Centre points

`center` · atlas · 2 parts · largest 20×20 · sheet `sheets/center.webp`

- **Role:** A technical piece.
- **Subject:** Centre points.
- **Style:** None (technical piece).
- **Rendering:** Flat.
- **Colour:** Measured: #fdfdfd, #000000, #7b7b7b (bright, muted, neutral).
- **Lighting:** None.
- **Ambience:** Neutral.
- **Materials:** None.
- **Variants:** One.
- **Motion:** None of its own.
- **Construction:** 2 picture(s).
- **Measured:** bright, muted, neutral, low contrast, glow or soft effect, strong highlights · brightness 81% · saturation 0% · contrast 17% · warm 0% / cool 0%
- **Palette (measured):** #fdfdfd white 76%, #000000 black 15%, #7b7b7b grey 3%, #d5d5d5 grey 3%, #ababab grey 2%

### Left end of a bar

`left` · atlas · 1 parts · largest 54×96 · sheet `sheets/left.webp`

- **Role:** A technical piece.
- **Subject:** Left end of a bar.
- **Style:** None (technical piece).
- **Rendering:** Flat.
- **Colour:** Measured: #590101, #f4870a, #fed405 (dark, vivid, warm).
- **Lighting:** None.
- **Ambience:** Neutral.
- **Materials:** None.
- **Variants:** One.
- **Motion:** None of its own.
- **Construction:** 1 picture(s).
- **Measured:** dark, vivid, warm, high contrast · brightness 27% · saturation 98% · contrast 75% · warm 100% / cool 0% · brighter towards: left (1)
- **Palette (measured):** #590101 dark red 52%, #f4870a orange 16%, #fed405 gold 10%, #a40e01 red 10%, #e24e08 orange 10%, #080000 black 3%

### Right end of a bar

`right` · atlas · 1 parts · largest 53×96 · sheet `sheets/right.webp`

- **Role:** A technical piece.
- **Subject:** Right end of a bar.
- **Style:** None (technical piece).
- **Rendering:** Flat.
- **Colour:** Measured: #580102, #f48709, #fed306 (dark, vivid, warm).
- **Lighting:** None.
- **Ambience:** Neutral.
- **Materials:** None.
- **Variants:** One.
- **Motion:** None of its own.
- **Construction:** 1 picture(s).
- **Measured:** dark, vivid, warm, high contrast · brightness 27% · saturation 97% · contrast 75% · warm 100% / cool 0% · brighter towards: right (1)
- **Palette (measured):** #580102 dark red 52%, #f48709 orange 16%, #fed306 gold 10%, #a10e03 red 10%, #e14d06 orange 10%, #070000 black 3%

### Extra bet panel

`ante_bet_pannal` · atlas · 1 parts · largest 220×223 · sheet `sheets/ante_bet_pannal.webp`

- **Role:** The extra bet button ground.
- **Subject:** A violet candy square.
- **Style:** Clean bevelled casino game interface.
- **Rendering:** Painted bevel and lettering.
- **Colour:** Measured: #860ac6, #bf1dec, #e83cf2 (dark, vivid, cool).
- **Lighting:** Rim glow.
- **Ambience:** Functional.
- **Materials:** Lacquer, gold.
- **Variants:** One.
- **Motion:** None of its own.
- **Construction:** 1 picture(s).
- **Measured:** dark, vivid, cool, medium contrast, hard-edged · brightness 27% · saturation 87% · contrast 49% · warm 12% / cool 75% · brighter towards: top-left (1)
- **Palette (measured):** #860ac6 purple 49%, #bf1dec purple 29%, #e83cf2 magenta 8%, #3d0464 dark purple 5%, #ef80f3 magenta 5%, #07000d black 3%

### History base

`history_pannal_base` · atlas · 1 parts · largest 178×137 · sheet `sheets/history_pannal_base.webp`

- **Role:** Ground of the history panel.
- **Subject:** A dark violet panel.
- **Style:** Clean bevelled casino game interface.
- **Rendering:** Painted bevel and lettering.
- **Colour:** Measured: #340037 (dark, vivid, warm and cool mixed).
- **Lighting:** Rim glow.
- **Ambience:** Functional.
- **Materials:** Lacquer, gold.
- **Variants:** One.
- **Motion:** None of its own.
- **Construction:** 1 picture(s).
- **Measured:** dark, vivid, warm and cool mixed, low contrast, hard-edged · brightness 6% · saturation 100% · contrast 1% · warm 36% / cool 29%
- **Palette (measured):** #340037 black 100%

### Switch OFF

`off` · atlas · 1 parts · largest 175×60 · sheet `sheets/off.webp`

- **Role:** The Extra Bet switch (the paytable shows it).
- **Subject:** An OFF switch with an orange arrow.
- **Style:** Clean bevelled casino game interface.
- **Rendering:** Painted bevel and lettering.
- **Colour:** Measured: #f9c50b, #504d48, #7e3f04 (mid-tone, vivid, warm).
- **Lighting:** Rim glow.
- **Ambience:** Functional.
- **Materials:** Lacquer, gold.
- **Variants:** One.
- **Motion:** None of its own.
- **Construction:** 1 picture(s).
- **Measured:** mid-tone, vivid, warm, high contrast, hard-edged, strong highlights · brightness 57% · saturation 61% · contrast 86% · warm 100% / cool 0% · brighter towards: top-left (1)
- **Palette (measured):** #f9c50b gold 34%, #504d48 grey 18%, #7e3f04 brown 10%, #fdfcfd light magenta 9%, #eb8604 orange 8%, #777775 grey 7%

### Switch ON

`on` · atlas · 1 parts · largest 175×60 · sheet `sheets/on.webp`

- **Role:** The Extra Bet switch (the paytable shows it).
- **Subject:** An ON switch with a gold tick on green.
- **Style:** Clean bevelled casino game interface.
- **Rendering:** Painted bevel and lettering.
- **Colour:** Measured: #f9ca0b, #09760c, #09b207 (mid-tone, vivid, warm and cool mixed).
- **Lighting:** Rim glow.
- **Ambience:** Functional.
- **Materials:** Lacquer, gold.
- **Variants:** One.
- **Motion:** None of its own.
- **Construction:** 1 picture(s).
- **Measured:** mid-tone, vivid, warm and cool mixed, high contrast, hard-edged, strong highlights · brightness 59% · saturation 86% · contrast 79% · warm 68% / cool 16% · brighter towards: top-right (1)
- **Palette (measured):** #f9ca0b gold 32%, #09760c dark green 13%, #09b207 green 13%, #f08c03 orange 11%, #fdfdfc light yellow 7%, #7d4105 brown 6%

### Bet button

`bet_win_button` · atlas · 1 parts · largest 241×87 · sheet `sheets/bet_win_button.webp`

- **Role:** A button ground.
- **Subject:** A blue rounded bar with a gold edge.
- **Style:** Clean bevelled casino game interface.
- **Rendering:** Painted bevel and lettering.
- **Colour:** Measured: #0111a3, #010768, #fcdd15 (dark, vivid, cool).
- **Lighting:** Rim glow.
- **Ambience:** Functional.
- **Materials:** Lacquer, gold.
- **Variants:** One.
- **Motion:** None of its own.
- **Construction:** 1 picture(s).
- **Measured:** dark, vivid, cool, high contrast, hard-edged · brightness 20% · saturation 97% · contrast 80% · warm 28% / cool 72%
- **Palette (measured):** #0111a3 blue 44%, #010768 dark blue 27%, #fcdd15 gold 10%, #b00b01 red 9%, #d55707 orange 4%, #c6bc37 gold 2%


## Typography

Embedded fonts and lettering.

### WIN UP TO x20,000

`game_feature_txt` · atlas · 1 parts · largest 641×231 · sheet `sheets/game_feature_txt.webp`

- **Role:** A lettered message.
- **Subject:** WIN UP TO x20,000 in white and gold.
- **Style:** Casino bitmap font.
- **Rendering:** Bevelled glyphs with gloss and outline.
- **Colour:** Measured: #6a0303, #fefef7, #070202 (mid-tone, vivid, warm).
- **Lighting:** Top highlight.
- **Ambience:** Celebratory.
- **Materials:** Coloured lacquer and gold.
- **Variants:** One.
- **Motion:** None of its own.
- **Construction:** 1 picture(s).
- **Measured:** mid-tone, vivid, warm, high contrast, strong highlights · brightness 49% · saturation 61% · contrast 100% · warm 100% / cool 0% · brighter towards: top (1)
- **Palette (measured):** #6a0303 dark red 21%, #fefef7 light gold 17%, #070202 black 14%, #fce60e gold 12%, #f6a408 orange 10%, #b60903 red 9%

### Increase wins with Multipliers

`increase_wins_txt` · atlas · 1 parts · largest 1730×102 · sheet `sheets/increase_wins_txt.webp`

- **Role:** A lettered message.
- **Subject:** Increase wins with Multipliers in white.
- **Style:** Casino bitmap font.
- **Rendering:** Bevelled glyphs with gloss and outline.
- **Colour:** Measured: #080808, #c2c2c2, #f5f5f5 (mid-tone, muted, neutral).
- **Lighting:** Top highlight.
- **Ambience:** Celebratory.
- **Materials:** Coloured lacquer and gold.
- **Variants:** One.
- **Motion:** None of its own.
- **Construction:** 1 picture(s).
- **Measured:** mid-tone, muted, neutral, high contrast, strong highlights · brightness 53% · saturation 0% · contrast 100% · warm 0% / cool 0%
- **Palette (measured):** #080808 black 26%, #c2c2c2 grey 25%, #f5f5f5 white 22%, #6c6c6c grey 20%, #979797 grey 5%, #303030 grey 2%

### Increase wins with Multipliers on two lines.

`increase_wins_txt_portrait` · atlas · 1 parts · largest 1088×160 · sheet `sheets/increase_wins_txt_portrait.webp`

- **Role:** A lettered message.
- **Subject:** Increase wins with Multipliers on two lines.
- **Style:** Casino bitmap font.
- **Rendering:** Bevelled glyphs with gloss and outline.
- **Colour:** Measured: #fafafa, #050505, #c2c2c2 (mid-tone, muted, neutral).
- **Lighting:** Top highlight.
- **Ambience:** Celebratory.
- **Materials:** Coloured lacquer and gold.
- **Variants:** One.
- **Motion:** None of its own.
- **Construction:** 1 picture(s).
- **Measured:** mid-tone, muted, neutral, high contrast, strong highlights · brightness 54% · saturation 0% · contrast 100% · warm 0% / cool 0%
- **Palette (measured):** #fafafa white 34%, #050505 black 26%, #c2c2c2 grey 15%, #7f7f7f grey 12%, #353535 grey 10%, #575757 grey 2%

### MAX WIN

`maxwin` · atlas · 1 parts · largest 902×187 · sheet `sheets/maxwin.webp`

- **Role:** A lettered message.
- **Subject:** MAX WIN in orange-gold with a red edge.
- **Style:** Casino bitmap font.
- **Rendering:** Bevelled glyphs with gloss and outline.
- **Colour:** Measured: #600302, #b50502, #fce409 (mid-tone, vivid, warm).
- **Lighting:** Top highlight.
- **Ambience:** Celebratory.
- **Materials:** Coloured lacquer and gold.
- **Variants:** One.
- **Motion:** None of its own.
- **Construction:** 1 picture(s).
- **Measured:** mid-tone, vivid, warm, high contrast, strong highlights · brightness 43% · saturation 86% · contrast 95% · warm 100% / cool 0% · brighter towards: top (1)
- **Palette (measured):** #600302 dark red 22%, #b50502 red 21%, #fce409 gold 21%, #060000 black 11%, #f7ac06 orange 9%, #fcfb60 gold 6%

### TOTAL WIN

`totalwin` · atlas · 1 parts · largest 902×187 · sheet `sheets/totalwin.webp`

- **Role:** A lettered message.
- **Subject:** TOTAL WIN in orange-gold with a red edge.
- **Style:** Casino bitmap font.
- **Rendering:** Bevelled glyphs with gloss and outline.
- **Colour:** Measured: #b40502, #600302, #fce409 (mid-tone, vivid, warm).
- **Lighting:** Top highlight.
- **Ambience:** Celebratory.
- **Materials:** Coloured lacquer and gold.
- **Variants:** One.
- **Motion:** None of its own.
- **Construction:** 1 picture(s).
- **Measured:** mid-tone, vivid, warm, high contrast, strong highlights · brightness 43% · saturation 84% · contrast 96% · warm 100% / cool 0% · brighter towards: top (1)
- **Palette (measured):** #b40502 red 22%, #600302 dark red 20%, #fce409 gold 18%, #070000 black 10%, #f8aa06 orange 10%, #fcfb9a light gold 8%

### +5 FREE SPINS

`retrigger_text` · atlas · 1 parts · largest 1449×660 · sheet `sheets/retrigger_text.webp`

- **Role:** A lettered message.
- **Subject:** +5 FREE SPINS in gold and red.
- **Style:** Casino bitmap font.
- **Rendering:** Bevelled glyphs with gloss and outline.
- **Colour:** Measured: #b20702, #fce80e, #600403 (mid-tone, vivid, warm).
- **Lighting:** Top highlight.
- **Ambience:** Celebratory.
- **Materials:** Coloured lacquer and gold.
- **Variants:** One.
- **Motion:** None of its own.
- **Construction:** 1 picture(s).
- **Measured:** mid-tone, vivid, warm, high contrast, strong highlights · brightness 46% · saturation 83% · contrast 94% · warm 100% / cool 0% · brighter towards: top (1)
- **Palette (measured):** #b20702 red 20%, #fce80e gold 18%, #600403 dark red 17%, #f29a06 orange 16%, #0f0101 black 9%, #fdfcd4 light gold 9%

### 3+ SCATTERS TRIGGER 5 ADDITIONAL FREE SPINS

`3_plus_retrigger_txt` · atlas · 1 parts · largest 780×90 · sheet `sheets/3_plus_retrigger_txt.webp`

- **Role:** A lettered message.
- **Subject:** 3+ SCATTERS TRIGGER 5 ADDITIONAL FREE SPINS in white.
- **Style:** Casino bitmap font.
- **Rendering:** Bevelled glyphs with gloss and outline.
- **Colour:** Measured: #fbfbfb, #797979, #b7b7b7 (bright, muted, neutral).
- **Lighting:** Top highlight.
- **Ambience:** Celebratory.
- **Materials:** Coloured lacquer and gold.
- **Variants:** One.
- **Motion:** None of its own.
- **Construction:** 1 picture(s).
- **Measured:** bright, muted, neutral, high contrast, strong highlights · brightness 67% · saturation 0% · contrast 92% · warm 0% / cool 0%
- **Palette (measured):** #fbfbfb white 44%, #797979 grey 19%, #b7b7b7 grey 12%, #383838 grey 11%, #0a0a0a black 10%, #d8d8d8 grey 4%

### FREE SPINS

`free_spins_text` · atlas · 1 parts · largest 390×77 · sheet `sheets/free_spins_text.webp`

- **Role:** A lettered message.
- **Subject:** FREE SPINS in gold.
- **Style:** Casino bitmap font.
- **Rendering:** Bevelled glyphs with gloss and outline.
- **Colour:** Measured: #610403, #ac0c02, #fce20e (mid-tone, vivid, warm).
- **Lighting:** Top highlight.
- **Ambience:** Celebratory.
- **Materials:** Coloured lacquer and gold.
- **Variants:** One.
- **Motion:** None of its own.
- **Construction:** 1 picture(s).
- **Measured:** mid-tone, vivid, warm, high contrast, strong highlights · brightness 44% · saturation 81% · contrast 97% · warm 100% / cool 0% · brighter towards: top (1)
- **Palette (measured):** #610403 dark red 19%, #ac0c02 red 18%, #fce20e gold 17%, #0d0101 black 13%, #f6a608 orange 11%, #fefbcb light gold 9%

### INCREASE TOTAL MULTIPLIER

`increase_multiplier_text` · atlas · 1 parts · largest 695×33 · sheet `sheets/increase_multiplier_text.webp`

- **Role:** A lettered message.
- **Subject:** INCREASE TOTAL MULTIPLIER in white.
- **Style:** Casino bitmap font.
- **Rendering:** Bevelled glyphs with gloss and outline.
- **Colour:** Measured: #ffffff (bright, muted, neutral).
- **Lighting:** Top highlight.
- **Ambience:** Celebratory.
- **Materials:** Coloured lacquer and gold.
- **Variants:** One.
- **Motion:** None of its own.
- **Construction:** 1 picture(s).
- **Measured:** bright, muted, neutral, low contrast, strong highlights · brightness 100% · saturation 0% · contrast 0% · warm 0% / cool 0%
- **Palette (measured):** #ffffff white 100%

### 15

`number_15` · atlas · 1 parts · largest 250×228 · sheet `sheets/number_15.webp`

- **Role:** A lettered message.
- **Subject:** 15 in gold.
- **Style:** Casino bitmap font.
- **Rendering:** Bevelled glyphs with gloss and outline.
- **Colour:** Measured: #650101, #b80402, #fdeb0f (mid-tone, vivid, warm).
- **Lighting:** Top highlight.
- **Ambience:** Celebratory.
- **Materials:** Coloured lacquer and gold.
- **Variants:** One.
- **Motion:** None of its own.
- **Construction:** 1 picture(s).
- **Measured:** mid-tone, vivid, warm, high contrast, strong highlights · brightness 43% · saturation 83% · contrast 99% · warm 100% / cool 0% · brighter towards: top (1)
- **Palette (measured):** #650101 dark red 30%, #b80402 red 18%, #fdeb0f gold 15%, #fc9a03 orange 12%, #fffee9 light gold 9%, #040000 black 8%

### 20

`number_20` · atlas · 1 parts · largest 302×228 · sheet `sheets/number_20.webp`

- **Role:** A lettered message.
- **Subject:** 20 in gold.
- **Style:** Casino bitmap font.
- **Rendering:** Bevelled glyphs with gloss and outline.
- **Colour:** Measured: #660201, #fde80e, #b80401 (mid-tone, vivid, warm).
- **Lighting:** Top highlight.
- **Ambience:** Celebratory.
- **Materials:** Coloured lacquer and gold.
- **Variants:** One.
- **Motion:** None of its own.
- **Construction:** 1 picture(s).
- **Measured:** mid-tone, vivid, warm, high contrast, hard-edged, strong highlights · brightness 46% · saturation 83% · contrast 98% · warm 100% / cool 0% · brighter towards: top (1)
- **Palette (measured):** #660201 dark red 27%, #fde80e gold 16%, #b80401 red 15%, #fc9804 orange 15%, #040000 black 7%, #fefee8 light gold 7%

### 25

`number_25` · atlas · 1 parts · largest 284×228 · sheet `sheets/number_25.webp`

- **Role:** A lettered message.
- **Subject:** 25 in gold.
- **Style:** Casino bitmap font.
- **Rendering:** Bevelled glyphs with gloss and outline.
- **Colour:** Measured: #660201, #b80401, #fc9803 (mid-tone, vivid, warm).
- **Lighting:** Top highlight.
- **Ambience:** Celebratory.
- **Materials:** Coloured lacquer and gold.
- **Variants:** One.
- **Motion:** None of its own.
- **Construction:** 1 picture(s).
- **Measured:** mid-tone, vivid, warm, high contrast, strong highlights · brightness 44% · saturation 84% · contrast 99% · warm 100% / cool 0% · brighter towards: top (1)
- **Palette (measured):** #660201 dark red 28%, #b80401 red 17%, #fc9803 orange 15%, #fcea0e gold 15%, #ffffe9 light gold 8%, #040001 black 8%

### SUPER FREE SPINS

`super_free_spins_text` · atlas · 1 parts · largest 423×187 · sheet `sheets/super_free_spins_text.webp`

- **Role:** A lettered message.
- **Subject:** SUPER FREE SPINS in gold.
- **Style:** Casino bitmap font.
- **Rendering:** Bevelled glyphs with gloss and outline.
- **Colour:** Measured: #660302, #fde60d, #b50902 (mid-tone, vivid, warm).
- **Lighting:** Top highlight.
- **Ambience:** Celebratory.
- **Materials:** Coloured lacquer and gold.
- **Variants:** One.
- **Motion:** None of its own.
- **Construction:** 1 picture(s).
- **Measured:** mid-tone, vivid, warm, high contrast, hard-edged, strong highlights · brightness 51% · saturation 83% · contrast 91% · warm 100% / cool 0% · brighter towards: top (1)
- **Palette (measured):** #660302 dark red 25%, #fde60d gold 20%, #b50902 red 15%, #f9a506 orange 13%, #fefee4 light gold 9%, #fdfb94 light gold 7%

### CLICK TO CONTINUE

`tap_to_continue` · atlas · 1 parts · largest 416×27 · sheet `sheets/tap_to_continue.webp`

- **Role:** A lettered message.
- **Subject:** CLICK TO CONTINUE in white.
- **Style:** Casino bitmap font.
- **Rendering:** Bevelled glyphs with gloss and outline.
- **Colour:** Measured: #ffffff (bright, muted, neutral).
- **Lighting:** Top highlight.
- **Ambience:** Celebratory.
- **Materials:** Coloured lacquer and gold.
- **Variants:** One.
- **Motion:** None of its own.
- **Construction:** 1 picture(s).
- **Measured:** bright, muted, neutral, low contrast, strong highlights · brightness 100% · saturation 0% · contrast 0% · warm 0% / cool 0%
- **Palette (measured):** #ffffff white 100%

### FREE SPINS small.

`text` · atlas · 1 parts · largest 196×35 · sheet `sheets/text.webp`

- **Role:** A lettered message.
- **Subject:** FREE SPINS small.
- **Style:** Casino bitmap font.
- **Rendering:** Bevelled glyphs with gloss and outline.
- **Colour:** Measured: #f9c40d, #af0b00, #fdf51e (bright, vivid, warm).
- **Lighting:** Top highlight.
- **Ambience:** Celebratory.
- **Materials:** Coloured lacquer and gold.
- **Variants:** One.
- **Motion:** None of its own.
- **Construction:** 1 picture(s).
- **Measured:** bright, vivid, warm, high contrast, hard-edged, strong highlights · brightness 68% · saturation 82% · contrast 82% · warm 100% / cool 0% · brighter towards: top (1)
- **Palette (measured):** #f9c40d gold 34%, #af0b00 red 22%, #fdf51e gold 13%, #fefdc8 light gold 12%, #fcf470 gold 12%

### FREE SPINS

`popup_text_1` · atlas · 1 parts · largest 452×450 · sheet `sheets/popup_text_1.webp`

- **Role:** A lettered message.
- **Subject:** FREE SPINS in gold and red.
- **Style:** Casino bitmap font.
- **Rendering:** Bevelled glyphs with gloss and outline.
- **Colour:** Measured: #660202, #fde60c, #b80701 (mid-tone, vivid, warm).
- **Lighting:** Top highlight.
- **Ambience:** Celebratory.
- **Materials:** Coloured lacquer and gold.
- **Variants:** One.
- **Motion:** None of its own.
- **Construction:** 1 picture(s).
- **Measured:** mid-tone, vivid, warm, high contrast, strong highlights · brightness 45% · saturation 80% · contrast 98% · warm 100% / cool 0% · brighter towards: top (1)
- **Palette (measured):** #660202 dark red 24%, #fde60c gold 20%, #b80701 red 16%, #050000 black 12%, #f9a406 orange 9%, #fefee2 light gold 7%

### SUPER FREE SPINS

`popup_text_2` · atlas · 1 parts · largest 452×450 · sheet `sheets/popup_text_2.webp`

- **Role:** A lettered message.
- **Subject:** SUPER FREE SPINS in gold and red.
- **Style:** Casino bitmap font.
- **Rendering:** Bevelled glyphs with gloss and outline.
- **Colour:** Measured: #660202, #fde60b, #b80701 (mid-tone, vivid, warm).
- **Lighting:** Top highlight.
- **Ambience:** Celebratory.
- **Materials:** Coloured lacquer and gold.
- **Variants:** One.
- **Motion:** None of its own.
- **Construction:** 1 picture(s).
- **Measured:** mid-tone, vivid, warm, high contrast, strong highlights · brightness 45% · saturation 80% · contrast 98% · warm 100% / cool 0% · brighter towards: top (1)
- **Palette (measured):** #660202 dark red 23%, #fde60b gold 20%, #b80701 red 16%, #040000 black 12%, #faa605 orange 9%, #fefee4 light gold 7%

### Big win font

`font_bw` · atlas · 17 parts · largest 239×349 · sheet `sheets/font_bw.webp`

- **Role:** Bitmap digits for values shown in play.
- **Subject:** Digits with +, x, / and points in orange-gold with a red outline, bubbly and rounded.
- **Style:** Casino bitmap font.
- **Rendering:** Bevelled glyphs with gloss and outline.
- **Colour:** Measured: #660101, #fde80c, #ba0301 (mid-tone, vivid, warm).
- **Lighting:** Top highlight.
- **Ambience:** Celebratory.
- **Materials:** Coloured lacquer and gold.
- **Variants:** One.
- **Motion:** None of its own.
- **Construction:** 17 picture(s).
- **Measured:** mid-tone, vivid, warm, high contrast, strong highlights · brightness 42% · saturation 84% · contrast 98% · warm 100% / cool 0% · brighter towards: top (13), top-right (2), top-left (1)
- **Palette (measured):** #660101 dark red 30%, #fde80c gold 17%, #ba0301 red 17%, #fc9c03 orange 11%, #030000 black 9%, #feffe8 light gold 7%

### Value font

`font_jackpot` · atlas · 17 parts · largest 239×349 · sheet `sheets/font_jackpot.webp`

- **Role:** Bitmap digits for values shown in play.
- **Subject:** Digits with +, x, / and points in orange-gold with a red outline, bubbly and rounded.
- **Style:** Casino bitmap font.
- **Rendering:** Bevelled glyphs with gloss and outline.
- **Colour:** Measured: #660101, #fde80c, #ba0301 (mid-tone, vivid, warm).
- **Lighting:** Top highlight.
- **Ambience:** Celebratory.
- **Materials:** Coloured lacquer and gold.
- **Variants:** One.
- **Motion:** None of its own.
- **Construction:** 17 picture(s).
- **Measured:** mid-tone, vivid, warm, high contrast, strong highlights · brightness 42% · saturation 84% · contrast 98% · warm 100% / cool 0% · brighter towards: top (13), top-right (2), top-left (1)
- **Palette (measured):** #660101 dark red 30%, #fde80c gold 17%, #ba0301 red 17%, #fc9c03 orange 11%, #030000 black 9%, #feffe8 light gold 7%

### Value font (small)

`font_jackpot_85` · atlas · 17 parts · largest 58×85 · sheet `sheets/font_jackpot_85.webp`

- **Role:** Bitmap digits for values shown in play.
- **Subject:** Digits with +, x, / and points in orange-gold with a red outline, bubbly and rounded.
- **Style:** Casino bitmap font.
- **Rendering:** Bevelled glyphs with gloss and outline.
- **Colour:** Measured: #660403, #fde811, #b10903 (mid-tone, vivid, warm).
- **Lighting:** Top highlight.
- **Ambience:** Celebratory.
- **Materials:** Coloured lacquer and gold.
- **Variants:** One.
- **Motion:** None of its own.
- **Construction:** 17 picture(s).
- **Measured:** mid-tone, vivid, warm, high contrast, strong highlights · brightness 42% · saturation 86% · contrast 96% · warm 100% / cool 0% · brighter towards: top (10), top-right (1), top-left (1)
- **Palette (measured):** #660403 dark red 33%, #fde811 gold 15%, #b10903 red 13%, #f89a05 orange 12%, #0a0000 black 8%, #fefcdd light gold 8%

### Multiplier font

`font_mult` · atlas · 17 parts · largest 239×349 · sheet `sheets/font_mult.webp`

- **Role:** Bitmap digits for values shown in play.
- **Subject:** Digits with +, x, / and points in orange-gold with a red outline, bubbly and rounded.
- **Style:** Casino bitmap font.
- **Rendering:** Bevelled glyphs with gloss and outline.
- **Colour:** Measured: #660101, #fde80c, #ba0301 (mid-tone, vivid, warm).
- **Lighting:** Top highlight.
- **Ambience:** Celebratory.
- **Materials:** Coloured lacquer and gold.
- **Variants:** One.
- **Motion:** None of its own.
- **Construction:** 17 picture(s).
- **Measured:** mid-tone, vivid, warm, high contrast, strong highlights · brightness 42% · saturation 84% · contrast 98% · warm 100% / cool 0% · brighter towards: top (13), top-right (2), top-left (1)
- **Palette (measured):** #660101 dark red 30%, #fde80c gold 17%, #ba0301 red 17%, #fc9c03 orange 11%, #030000 black 9%, #feffe8 light gold 7%

### Multiplier font (small)

`font_mult_85` · atlas · 17 parts · largest 58×85 · sheet `sheets/font_mult_85.webp`

- **Role:** Bitmap digits for values shown in play.
- **Subject:** Digits with +, x, / and points in orange-gold with a red outline, bubbly and rounded.
- **Style:** Casino bitmap font.
- **Rendering:** Bevelled glyphs with gloss and outline.
- **Colour:** Measured: #660403, #fde811, #b10903 (mid-tone, vivid, warm).
- **Lighting:** Top highlight.
- **Ambience:** Celebratory.
- **Materials:** Coloured lacquer and gold.
- **Variants:** One.
- **Motion:** None of its own.
- **Construction:** 17 picture(s).
- **Measured:** mid-tone, vivid, warm, high contrast, strong highlights · brightness 42% · saturation 86% · contrast 96% · warm 100% / cool 0% · brighter towards: top (10), top-right (1), top-left (1)
- **Palette (measured):** #660403 dark red 33%, #fde811 gold 15%, #b10903 red 13%, #f89a05 orange 12%, #0a0000 black 8%, #fefcdd light gold 8%

### Game lettering font

`gameText` · atlas · 68 parts · largest 282×349 · sheet `sheets/gameText.webp`

- **Role:** Bitmap letters for the game's own messages.
- **Subject:** A full alphabet and digits in white with a dark outline, rounded and chunky.
- **Style:** Casino bitmap font.
- **Rendering:** Bevelled glyphs with gloss and outline.
- **Colour:** Measured: #ffffff, #000000 (bright, muted, neutral).
- **Lighting:** Top highlight.
- **Ambience:** Celebratory.
- **Materials:** Coloured lacquer and gold.
- **Variants:** One.
- **Motion:** None of its own.
- **Construction:** 68 picture(s).
- **Measured:** bright, muted, neutral, high contrast, hard-edged, strong highlights · brightness 74% · saturation 0% · contrast 63% · warm 0% / cool 0%
- **Palette (measured):** #ffffff white 73%, #000000 black 24%


## Provider interface (shared)

The provider's common controls, lobby and promotion art, the same in all its games. Not this game's art direction.

- `popup_hbanner`: 3 parts
- `popup_vbanner`: 3 parts
- `logo_toolbar`: 1 parts
- `menu_bg_landscape`: 3 parts
- `menu_bg_portrait`: 3 parts
- `panel_logo_bg_portrait_default`: 3 parts
- `panel_logo_bg_portrait_prize`: 2 parts
- `panel_logo_bg_portrait_with-icon`: 2 parts
- `win_bg_landscape`: 3 parts
- `win_bg_portrait`: 3 parts
- `popup2`: 32 parts
- `win_popup_popup`: 25 parts
- `popup3`: 49 parts
- `popup5`: 3 parts
- `popup4`: 25 parts
- `turbo_races_win_popup_coin_spin`: 151 parts
- `placeholder_speed_lines`: 2 parts
- `widget_progress_m`: 296 parts
- `widget_intro_m`: 38 parts
- `finalizing`: 30 parts
- `info_panel_grey_m`: 50 parts
- `info_panel_yellow`: 2 parts
- `info_panel_grey_s`: 1 parts
- `widget_intro_s`: 2 parts
- `widget_progress_s`: 32 parts
- `turbo_races_popup_coin_spin`: 40 parts
- `speedometr`: 68 parts
- `tournaments_win_popup_cup`: 66 parts
- `flag`: 69 parts
- `tournaments_widget_widget_m`: 82 parts
- `tournaments_widget_cup`: 106 parts
- `tournaments_widget_widget_s`: 34 parts
- `fire_frame`: 90 parts
- `tournaments_widget_info_panel`: 4 parts
- `tournaments_popup_cup`: 59 parts
- `tournaments_popup_top_positions`: 8 parts
- `power_blast_xmas_widget_bomb`: 115 parts
- `power_blast_xmas_widget_multipliers`: 6 parts
- `power_blast_xmas_widget_widget_m`: 13 parts
- `power_blast_xmas_widget_widget_s`: 1 parts
- `power_blast_xmas_widget_cash`: 48 parts
- `power_blast_xmas_widget_btn_join`: 4 parts
- `power_blast_xmas_widget_bomb_info`: 33 parts
- `power_blast_xmas_widget_info_panel`: 3 parts
- `power_blast_xmas_widget_max_win`: 1 parts
- `power_blast_xmas_widget_cloud_widget`: 1 parts
- `power_blast_xmas_widget_cloud_info`: 1 parts
- `power_blast_xmas_widget_cloud_win`: 1 parts
- `power_blast_xmas_widget_free_spins`: 2 parts
- `power_blast_default_widget_bomb`: 81 parts
- `power_blast_default_widget_multipliers`: 7 parts
- `power_blast_default_widget_widget_m`: 11 parts
- `power_blast_default_widget_widget_s`: 1 parts
- `power_blast_default_widget_bomb_info`: 61 parts
- `power_blast_default_widget_cash`: 90 parts
- `power_blast_default_widget_btn_join`: 3 parts
- `power_blast_default_widget_info_panel`: 3 parts
- `power_blast_default_widget_max_win`: 1 parts
- `power_blast_default_widget_cloud_widget`: 1 parts
- `power_blast_default_widget_cloud_info`: 1 parts
- `power_blast_default_widget_cloud_win`: 1 parts
- `power_blast_default_widget_free_spins`: 2 parts
- `fs`: 66 parts
- `free_spins_win`: 9 parts
- `giftspins_summary_popup_rays_skeleton`: 2 parts
- `giftspins_start_static_bet_free_spins_popup`: 17 parts
- `giftspins_start_static_bet_qty_free_spins`: 2 parts
- `giftspins_start_static_bet_rays_skeleton`: 2 parts
- `giftspins_start_choose_bet_free_spins_popup`: 50 parts
- `giftspins_start_choose_bet_qty_free_spins`: 2 parts
- `giftspins_start_choose_bet_rays_skeleton`: 2 parts
- `giftspins_free_bonus_game_free_spins_popup`: 16 parts
- `free`: 1 parts
- `giftspins_free_bonus_game_rays_skeleton`: 3 parts
- `daily_drops_default_popup`: 54 parts
- `fx_shine_bet`: 30 parts
- `bg_blue`: 2 parts
- `blitz_main_popup`: 48 parts
- `free_spins_panel`: 1 parts
- `placeholders`: 5 parts
- `btn`: 32 parts
- `overllay_orange`: 2 parts
- `clouds_blue`: 11 parts
- `clouds_orange`: 11 parts
- `fx_only`: 1 parts
- `sweep_extra`: 1 parts
- `bg_orange`: 1 parts
- `logo_toolbar_blue`: 1 parts
- `logo_toolbar_orange`: 1 parts
- `panel_logo_bg_portrait_orange`: 1 parts
- `panel_logo_bg_portrait_red`: 1 parts
- `panel_logo_bg_portrait_with_icon`: 1 parts
- `debug_button`: 1 parts
- `gc_txt_double`: 1 parts
- `gc_txt_normal`: 1 parts
- `mini_paytable_icon`: 1 parts
- `spinner`: 1 parts
- `auto_play`: 1 parts
- `bet_button`: 1 parts
- `bet_decrease`: 1 parts
- `bet_increase`: 1 parts
- `delimiter`: 1 parts
- `history`: 1 parts
- `horizontal_delimiter`: 1 parts
- `info`: 1 parts
- `lobby`: 1 parts
- `menu`: 1 parts
- `slider_music`: 1 parts
- `slider_sound`: 1 parts
- `sound_settings_button`: 1 parts
- `spin_button`: 1 parts
- `bg`: 5 parts
- `cs`: 4 parts
- `da`: 4 parts
- `de`: 4 parts
- `el`: 4 parts
- `en`: 4 parts
- `en_s`: 4 parts
- `es`: 4 parts
- `es_s`: 4 parts
- `fi`: 4 parts
- `fil`: 4 parts
- `fr`: 4 parts
- `fr_s`: 4 parts
- `hr`: 4 parts
- `hu`: 4 parts
- `id`: 4 parts
- `it`: 4 parts
- `ja`: 4 parts
- `kk`: 4 parts
- `ko`: 4 parts
- `lt`: 4 parts
- `mk`: 4 parts
- `nl`: 4 parts
- `no`: 4 parts
- `pt`: 4 parts
- `pt_br`: 4 parts
- `ro`: 4 parts
- `ru`: 4 parts
- `sk`: 4 parts
- `sr`: 4 parts
- `sv`: 4 parts
- `th`: 4 parts
- `tr`: 4 parts
- `ua`: 4 parts
- `vi`: 4 parts
- `zh`: 4 parts
- `bg_bottom`: 4 parts
- `bg_category_games`: 4 parts
- `bg_header`: 4 parts
- `bg_info_confirm`: 4 parts
- `bg_landscape`: 4 parts
- `bg_mechanics`: 4 parts
- `bg_rtp`: 4 parts
- `bg_rtp_confirm`: 4 parts
- `brief_rules`: 4 parts
- `ic_back`: 4 parts
- `ic_close`: 5 parts
- `ic_leaderboard_place`: 2 parts
- `ic_leaderboard_user`: 2 parts
- `ic_mech_bets`: 2 parts
- `ic_mech_bets_white`: 2 parts
- `ic_mech_high`: 2 parts
- `ic_mech_high_white`: 2 parts
- `ic_mech_multi`: 2 parts
- `ic_mech_multi_white`: 2 parts
- `ic_mech_spins`: 2 parts
- `ic_mech_spins_white`: 2 parts
- `ic_mech_wins`: 2 parts
- `ic_mech_wins_white`: 2 parts
- `ic_prizes`: 2 parts
- `ic_race`: 1 parts
- `ic_race_blue`: 1 parts
- `ic_rules_default`: 4 parts
- `ic_rules_selected`: 1 parts
- `ic_spins`: 2 parts
- `ic_time_race`: 1 parts
- `leaderboard_line1`: 2 parts
- `leaderboard_line2`: 2 parts
- `leaderboard_line_me`: 2 parts
- `my_score_panel`: 2 parts
- `placeholder`: 3 parts
- `table_header`: 4 parts
- `table_rules_line1`: 4 parts
- `table_rules_line2`: 4 parts
- `topline_1`: 2 parts
- `topline_1me`: 2 parts
- `topline_2`: 2 parts
- `topline_2me`: 2 parts
- `topline_3`: 2 parts
- `topline_3me`: 2 parts
- `btn_optout`: 8 parts
- `tab_bg`: 8 parts
- `particle_lines_particles`: 1 parts
- `particle_lines_particles2`: 1 parts
- `particle_lines_particles3`: 1 parts
- `ic_widget_spins`: 2 parts
- `ic_widget_timer`: 2 parts
- `100_joker_staxx`: 1 parts
- `25_cookies`: 1 parts
- `3_chillies_and_joker`: 1 parts
- `3_fruits_win_10`: 1 parts
- `3_luxor_pots`: 1 parts
- `3_magic_lamps`: 1 parts
- `3_pirate_barrels`: 1 parts
- `3_royal_coins`: 1 parts
- `3carts_of_gold`: 1 parts
- `3pots_extra`: 1 parts
- `3pots_riches`: 1 parts
- `3xcatch`: 1 parts
- `4_pots_riches`: 2 parts
- `4_pots_riches_jp`: 1 parts
- `4_scarab_coins`: 1 parts
- `4_supercharged_clovers`: 2 parts
- `4_supercharged_clovers_jp`: 1 parts
- `5_fortunator`: 1 parts
- `5_super_sevens_n_fruits`: 1 parts
- `777sizzling_wins`: 1 parts
- `Sugar-Piggy_400x400`: 1 parts
- `arizona_heist`: 1 parts
- `beez_turn_wild`: 1 parts
- `betano_coins`: 1 parts
- `blazing_wins`: 1 parts
- `book_del_sol`: 1 parts
- `book_of_gold`: 1 parts
- `book_of_gold_classic`: 1 parts
- `book_of_gold_multichance`: 1 parts
- `buffalo_megaways`: 1 parts
- `buffalo_power`: 1 parts
- `buffalo_power_2`: 1 parts
- `buffalo_xmas`: 1 parts
- `burning_fort`: 1 parts
- `burning_wins`: 2 parts
- `burning_wins_jp`: 1 parts
- `burning_wins_x2`: 1 parts
- `charge_clovers`: 2 parts
- `charge_clovers_jp`: 1 parts
- `chili_amigos_4`: 1 parts
- `clover_charm`: 1 parts
- `clover_smash`: 1 parts
- `clover_strike`: 1 parts
- `coin_strike`: 2 parts
- `coin_strike_2`: 2 parts
- `coin_strike_2_jp`: 1 parts
- `coin_strike_jp`: 1 parts
- `coin_strike_xxl`: 1 parts
- `coin_strike_xxl_multicoin`: 1 parts
- `crown_n_diamonds`: 1 parts
- `crown_strike`: 1 parts
- `crystal_land_2`: 1 parts
- `diabolik`: 1 parts
- `diamond_fort`: 1 parts
- `diamond_wins`: 1 parts
- `diamonds_pow_jp`: 1 parts
- `diamonds_power`: 2 parts
- `diamonds_power_xxl`: 1 parts
- `eagle_power`: 1 parts
- `empire_gold`: 1 parts
- `energy_coins`: 2 parts
- `energy_coins_jp`: 1 parts
- `energy_joker`: 2 parts
- `energy_joker_jp`: 1 parts
- `fire_coins`: 1 parts
- `fire_temple`: 1 parts
- `flaming_bells`: 1 parts
- `four_chili_pots`: 1 parts
- `four_pots_riches_halloween_jp`: 1 parts
- `four_pots_riches_super_wheel`: 2 parts
- `four_pots_riches_super_wheel_jp`: 1 parts
- `four_pots_riches_xmas_super_wheel_jp`: 1 parts
- `four_scharged_clovers_super_wheel`: 1 parts
- `four_supershiny_diamonds`: 1 parts
- `fruits_and_jokers_100`: 1 parts
- `fruits_and_jokers_20`: 1 parts
- `fruits_and_jokers_40`: 1 parts
- `giza_nights`: 1 parts
- `golden_penny`: 2 parts
- `golden_penny_2`: 1 parts
- `golden_penny_jp`: 1 parts
- `golden_penny_super_wheel`: 1 parts
- `hot_burning_wins`: 1 parts
- `hot_coins`: 1 parts
- `imperial_fruits_100`: 1 parts
- `imperial_fruits_5`: 1 parts
- `jingle_coins`: 2 parts
- `jingle_coins_jp`: 1 parts
- `joker_expand`: 1 parts
- `jokers_coins`: 1 parts
- `king_of_sky_jp`: 1 parts
- `king_of_the_sky`: 2 parts
- `kong_crush`: 1 parts
- `legend_of_cleopatra`: 1 parts
- `legend_of_cleopatra_megaways`: 1 parts
- `light_clovers`: 1 parts
- `lion_gems`: 1 parts
- `lion_gems_3pots`: 1 parts
- `lucky_pots`: 1 parts
- `luxor_gold`: 1 parts
- `mammoth_peak`: 1 parts
- `merry_giftmas`: 1 parts
- `moreenergycoins`: 1 parts
- `mostcoins_jp`: 1 parts
- `multidiamond_xxl_spins_plus`: 1 parts
- `paddy_star`: 1 parts
- `piggy_power`: 1 parts
- `pink_clovers_xxxl`: 1 parts
- `pink_joker`: 2 parts
- `pink_joker_jp`: 1 parts
- `pirate_chest`: 1 parts
- `power_crown`: 2 parts
- `power_crown_jp`: 1 parts
- `rc2_jp`: 1 parts
- `rhino_coins`: 2 parts
- `rhino_coins_jp`: 1 parts
- `rise_of_egypt`: 1 parts
- `rockin_joker`: 1 parts
- `royal_coins`: 1 parts
- `royal_coins_2`: 1 parts
- `royal_express`: 2 parts
- `royal_express_jp`: 1 parts
- `royal_fort`: 1 parts
- `royal_joker`: 2 parts
- `royal_joker_jp`: 1 parts
- `ruby_hit`: 1 parts
- `scharged_clovers`: 1 parts
- `schrgd_clvrs_jp`: 1 parts
- `sevens_n_fruits`: 1 parts
- `sevens_n_fruits_20`: 1 parts
- `sherwood_coins`: 1 parts
- `solar_king`: 1 parts
- `solar_queen`: 1 parts
- `solar_temple`: 1 parts
- `sugar_piggy`: 1 parts
- `sugar_teddy`: 1 parts
- `sugar_teddy_two`: 1 parts
- `sunny_fruits`: 1 parts
- `sunny_fruits_2`: 1 parts
- `super_burning_wins`: 1 parts
- `super_pink_joker`: 1 parts
- `supercharged_diamonds_3`: 1 parts
- `thndr_coins_jp`: 1 parts
- `thndr_xxl_jp`: 1 parts
- `three_chillies_and_joker_jp`: 1 parts
- `three_gems_vegas`: 1 parts
- `three_roaring_bells`: 1 parts
- `thunder_coins`: 2 parts
- `thunder_coins_three`: 1 parts
- `thunder_coins_xxl`: 2 parts
- `thunder_coins_xxl_booster_cells`: 1 parts
- `thunder_coins_xxl_multicoin`: 2 parts
- `thunder_coins_xxl_multicoin_jp`: 1 parts
- `thunder_coins_xxl_pincoin`: 1 parts
- `thunder_coins_xxxl`: 1 parts
- `timeless_diamonds`: 1 parts
- `tornado_power`: 1 parts
- `treasures_fire`: 1 parts
- `vegas_glitz`: 1 parts
- `wolf_land`: 1 parts
- `wolf_power`: 1 parts
- `wolf_power_mega`: 1 parts
- `wonder_sugar_jp`: 1 parts
- `xmas_teddy`: 1 parts
- `four_pots_riches_halloween`: 1 parts
- `four_pots_riches_xmas_super_wheel`: 1 parts
- `mostcoins`: 1 parts
- `royal_coins2`: 1 parts
- `supercharged_clovers`: 1 parts
- `three_chillies_and_joker`: 1 parts
- `wonder_sugar`: 1 parts
- `bg_prize_line`: 2 parts
- `bg_prize_line_optin`: 2 parts
- `bg_table_1`: 2 parts
- `bg_table_2`: 2 parts
- `bg_table_you`: 2 parts
- `divider_last_land`: 2 parts
- `ic_bombs`: 2 parts
- `ic_mech_blasts`: 2 parts
- `ic_mech_blasts_white`: 2 parts
- `tab_last`: 2 parts
- `tab_top`: 2 parts
- `particle_line_hit_fx`: 1 parts
- `particle_tw_rays_fx`: 1 parts
- `line`: 1 parts
- `mask`: 1 parts
- `arrow_1`: 1 parts
- `arrow_2`: 1 parts
- `dial`: 1 parts
- `glow`: 1 parts
- `grade`: 1 parts
- `grade_glow`: 1 parts
- `daily_panel`: 1 parts
- `mixed_panel`: 1 parts
- `mystery_panel`: 1 parts
- `panel_logo`: 2 parts
- `grand`: 1 parts
- `major`: 1 parts
- `mini`: 1 parts
- `minor`: 1 parts
- `ft_banner`: 1 parts
- `gs_banner`: 1 parts
- `ic_done`: 1 parts
- `label_wagering`: 1 parts
- `placeholder_bonus_game`: 1 parts
- `placeholder_fbg`: 1 parts
- `placeholder_free`: 1 parts
- `placeholder_title_fs`: 1 parts
- `placeholder_title_shine_fs`: 1 parts
- `placeholder_title_total_win`: 1 parts
- `ffs_card_active_blue`: 1 parts
- `ffs_card_active_orange`: 1 parts
- `ffs_card_active_red`: 1 parts
- `ffs_card_active_violet`: 1 parts
- `ffs_card_idle_blue`: 1 parts
- `ffs_card_idle_orange`: 1 parts
- `ffs_card_idle_red`: 1 parts
- `ffs_card_idle_violet`: 1 parts
- `bet_bg`: 1 parts
- `bg_bonus`: 1 parts
- `bg_extra_popup`: 1 parts
- `bg_features_setup_1`: 1 parts
- `bg_features_setup_2`: 1 parts
- `bg_fs_left`: 1 parts
- `bg_fs_mid`: 1 parts
- `bg_fs_right`: 1 parts
- `bg_popup`: 1 parts
- `bg_stats`: 1 parts
- `bg_stats_land`: 1 parts
- `bonus_game`: 1 parts
- `line_extra_default`: 1 parts
- `line_extra_selected`: 1 parts
- `switch_off`: 1 parts
- `switch_on`: 1 parts
- `total_win`: 1 parts
- `logo_blitz`: 1 parts
- `tooltip`: 1 parts
- `tooltip_land`: 1 parts
- `loader_bottom`: 1 parts
- `loader_top`: 1 parts
- `BOMB_mini`: 1 parts
- `cb_logo`: 1 parts
- `alphabet`: 39 parts
- `tnt_position`: 10 parts
- `numbers_qty_xmas`: 12 parts
- `win_popup_xmas`: 39 parts
- `numbers_qty_default`: 12 parts
- `win_popup_default`: 39 parts
- `giftspin_numbers`: 13 parts
- `new_cash_blast`: 10 parts
- `blitz_numbers`: 13 parts

## Typography

Typefaces embedded in the bundles (specimen: `sheets/_fonts.webp`): Barlow Condensed (Bold); Roboto (Bold); Roboto (Regular); Roboto Black (Italic); Roboto Black (Regular); Roboto ExtraBold (Regular); SF Pro Display (Regular); Saira (Bold Italic); Saira ExtraBold (Italic).

## How this was made, and its limits

- The demo was opened in a browser at 1280×720 and every art file it loaded was kept (capture.mjs). No session key was stored.
- The files were read as the images the game loaded, split where a sprite sheet description was found (extract.py): 5250 components cut from 1176 textures, upright and unscaled.
- The art is at the size this client shipped it. Atlases carry a resize percentage (many are 50 to 69% of the source art), so the studio's working files are larger than what is here.
- Only the layout this viewport loaded was captured. A phone in portrait may load other backgrounds and sizes.
- Skeleton pictures are frames of the skeleton's own animations, drawn from the shipped parts (render_spine.py): bones, constraints, mesh deformation, clipping, colour and draw order are applied. Path constraints and two-colour tint are not, so a few effects can sit slightly off.
- Measures (palette, brightness, saturation, contrast, warm and cool, where the light sits) come from the pixels with fixed thresholds (measure.py), so two runs can be compared. Style, mood and technique are a reading by eye.
- The real game screens come from play of the same demo (the Game-GDDs capture of the same day, where one exists); they are the reference for how a character or a scene looks, and the skeleton frames are the reference for what it is built from.
- The blueprint of the whole package, piece by piece, is Art-package.md and art-package.json in the run folder.
- This is a competitor's art, kept for study inside the studio. It is a reference for direction and production method, not material to reuse.
