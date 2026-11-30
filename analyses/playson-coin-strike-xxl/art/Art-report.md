# Coin Strike XXL: art report

playson · run `2026-11-29-1827-playson-coin-strike-xxl` · captured 2026-11-29

Source: the provider's free-play demo, https://xplatformwl-lrs.box-int-54f2g.com/launch?partner=playsonsite-prod&gameName=coin_strike_xxl_mob&lang=en&wl=pl_gate

**Extracted:** 7216 named components from 1319 textures in 1319 atlases; 129 Spine skeletons; 212 frame sequences (4893 frames); 12 fonts. Grouped into 613 units of art.

What is **measured** is computed from the pixels by `measure.py`. What is **read** is the analyst's reading of the sheets, with inference marked.

## Art direction (read)

Coin Strike's electric fruit machine made bigger: the same glossy doubled fruits, bells, BARs and sevens on a 3x5 board with 15 lines, a blue light-burst sky crossed by lightning, a gold lightning Strike Coin that collects every coin, and a buy-bonus window, with the jackpot plates stacked beside the board instead of above it.

**Style.** The Coin Strike style unchanged: glossy casual-game 3D-look painting of classic fruit icons, each doubled, against a sci-fi kit of plasma, lightning and gold coins; chunky bevelled casino lettering.

**Rendering.** Smooth painted render with hard silhouettes and no outlines; additive frame sequences (lightning, smoke puffs, fire streaks) driven by Spine 3.7 rigs; bitmap fonts per jackpot colour.

**Colour.** Measured over the game's own art: blue 61% of hue, cool 63% against warm 29%: #0b1185 dark blue 18%, near-black #050528 12%, #0c5ef0 blue 10%, with orange-gold #f0a618 10% on coins and digits and light cyan #f2f7f8 6% in lightning and smoke. Mid-tone (0.43), vivid (0.76). Jackpots colour-coded as in Coin Strike: GRAND red, MAJOR green, MINOR blue, MINI violet.

**Lighting.** Emitted: a central blue sunburst in the backdrop, lightning strikes, lit reels and plasma; objects top-lit (measured light from the top) with bright speculars.

**Ambience.** Louder than Coin Strike: more lightning, a bigger board, more coins; lucky and electric.

**Shape language.** Round coins and orbs, rectangular steel-framed board and lacquered plates, jagged lightning.

**Materials.** Glossy fruit, polished gold coins and bells, lacquered coloured plates, blue glass reels, plasma, smoke and lightning.

**Typography and lettering.** Gold-yellow digits with dark outlines, a font per jackpot colour; BONUS in white-blue chrome, SUPER in gold; the logo adds a red XXL tag.

**Motion.** Symbols play one-second win glows; coins and the Strike Coin have full state sets; lightning columns and cell frames; smoke-puff and fire-streak sequences; the coin pile grows; a turning B button.

**Variants and themes.** Landscape (_ls) versions of the jackpot plates and total win panel; a normal and a super bonus offer in the buy window.

**How it is built.** Spine 3.7.94 rigs over shared atlas pages; long numbered frame sequences (30 smoke pages, fire pages); fourteen paytable pictures; bitmap fonts.

**Consistency.** Built from the Coin Strike kit: symbols, coins, jackpots and effects are the same designs (compared by eye), with a new logo, backdrop, wider board and buy window.

**What to take from it.** (1) A sequel can reuse the whole symbol and coin kit and still read as new through a wider board, a new logo tag and a louder backdrop. (2) Stack jackpot plates beside a wide board to keep the top of the screen free for the logo. (3) Smoke and fire frame sequences add punch to lightning without new rigs. (4) Keep the scene cool (measured 63% cool) so the gold coins and warm fruit carry the eye.

## Colour, measured

The game's own art (provider interface left out): mid-tone, vivid, warm and cool mixed, medium contrast · brightness 43% · saturation 76% · contrast 37% · warm 29% / cool 63% · brighter towards: top (63), top-right (26), bottom-right (22)

Palette: #0b1185 dark blue 18%, #050528 black 12%, #f0a618 orange 10%, #0c5ef0 blue 10%, #f2f7f8 light cyan 6%, #cfcfd0 grey 4%, #090f59 dark blue 3%

| Art component | Units | Brightness | Saturation | Contrast | Warm / cool | Leading colours |
| --- | --- | --- | --- | --- | --- | --- |
| Backgrounds and environment | 1 | 8% | 95% | 11% | 0% / 100% | #071289 dark blue 54%, #040732 black 42%, #092bf7 blue 2% |
| Reel board | 6 | 12% | 87% | 11% | 3% / 97% | #110f6f dark blue 81%, #080cf0 blue 8%, #0602b1 blue 3% |
| Symbols | 16 | 55% | 82% | 46% | 53% / 45% | #f8a509 orange 26%, #0b4cf9 blue 15%, #4376fb blue 9% |
| Logo and title | 8 | 39% | 77% | 47% | 39% / 60% | #060424 black 23%, #e8b62e orange 18%, #08116e dark blue 12% |
| Win celebrations and banners | 7 | 52% | 80% | 50% | 67% / 33% | #e9b534 orange 38%, #c15918 orange 12%, #150e85 dark blue 10% |
| Effects | 67 | 61% | 54% | 35% | 15% / 56% | #dad8d7 grey 32%, #0c70f9 blue 21%, #6085fb blue 15% |
| Game interface | 42 | 59% | 64% | 43% | 24% / 57% | #f8fcfd light blue 22%, #075adc blue 16%, #5697f2 blue 10% |
| Typography | 11 | 55% | 82% | 83% | 97% / 2% | #fde736 gold 30%, #810b07 dark red 26%, #f6aa15 orange 12% |
| Provider interface (shared) | 455 | 32% | 76% | 47% | 42% / 54% | #31144c dark purple 42%, #f6b40d orange 8%, #670f08 dark red 6% |

## Backgrounds and environment

Full-screen scenes and the animated layers that sit on them.

### Blue burst

`background` · skeleton · 30 parts · largest 2650×2300 · sheet `sheets/background.webp`

- **Role:** The backdrop behind the board.
- **Subject:** A deep blue field with a bright cyan-blue sunburst in the middle.
- **Style:** Painted abstract light burst.
- **Rendering:** Soft painterly background.
- **Colour:** Measured: #071289, #040732, #092bf7 (dark, vivid, cool).
- **Lighting:** Emitted: a bright cyan-blue burst from the centre.
- **Ambience:** Electric and charged.
- **Materials:** Light.
- **Variants:** One.
- **Motion:** Idle and action.
- **Construction:** Spine 3.7.94 rig, 67 bones, over 30 pictures.
- **Skeleton (from the file):** Spine 3.7.94 · 67 bones · 40 slots · animations: loop (0.0 s), loop_ (23.83 s)
- **Measured:** dark, vivid, cool, low contrast, hard-edged · brightness 8% · saturation 95% · contrast 11% · warm 0% / cool 100% · brighter towards: top (1), top-left (1)
- **Palette (measured):** #071289 dark blue 54%, #040732 black 42%, #092bf7 blue 2%


## Reel board

The frame, the reel backing, dividers, win lines and what holds the symbols.

### Active reel

`active_reel` · atlas · 1 parts · largest 293×880 · sheet `sheets/active_reel.webp`

- **Role:** The lit reel (the middle one in the screens).
- **Subject:** A blue gradient column brightening to cyan at the bottom.
- **Style:** Clean bevelled casino game interface.
- **Rendering:** Painted bevel and lettering.
- **Colour:** Measured: #070cf0, #0501a3, #045cf6 (dark, vivid, cool).
- **Lighting:** Rim glow.
- **Ambience:** Functional.
- **Materials:** Lacquer, gold.
- **Variants:** One.
- **Motion:** None of its own.
- **Construction:** 1 picture(s).
- **Notes:** Read on Coin Strike XXL's own sheet; the same design as in Coin Strike (compared by eye).
- **Measured:** dark, vivid, cool, medium contrast, hard-edged · brightness 15% · saturation 98% · contrast 49% · warm 0% / cool 100% · brighter towards: bottom (1)
- **Palette (measured):** #070cf0 blue 57%, #0501a3 blue 26%, #045cf6 blue 8%, #039dfe blue 5%, #02e1ff cyan 3%

### Reel panels

`reels` · atlas · 2 parts · largest 895×879 · sheet `sheets/reels.webp`

- **Role:** Reel backs.
- **Subject:** Dark blue glass panels.
- **Style:** Clean bevelled casino game interface.
- **Rendering:** Painted bevel and lettering.
- **Colour:** Measured: #110f6f (dark, vivid, cool).
- **Lighting:** Rim glow.
- **Ambience:** Functional.
- **Materials:** Lacquer, gold.
- **Variants:** One.
- **Motion:** None of its own.
- **Construction:** 2 picture(s).
- **Notes:** Read on Coin Strike XXL's own sheet; the same design as in Coin Strike (compared by eye).
- **Measured:** dark, vivid, cool, low contrast, hard-edged · brightness 9% · saturation 87% · contrast 3% · warm 0% / cool 100%
- **Palette (measured):** #110f6f dark blue 100%

### Board frame

`reels_frame` · atlas · 1 parts · largest 914×928 · sheet `sheets/reels_frame.webp`

- **Role:** The frame of the 3x5 board (three reels, five rows; game screen 02-base).
- **Subject:** A silver metal frame with three blue grilles under the reels and side tabs.
- **Style:** Clean bevelled casino game interface.
- **Rendering:** Painted bevel and lettering.
- **Colour:** Measured: #5b6574, #17287a, #7380b6 (mid-tone, saturated, cool).
- **Lighting:** Rim glow.
- **Ambience:** Functional.
- **Materials:** Brushed steel and blue glass.
- **Variants:** One.
- **Motion:** None of its own.
- **Construction:** 1 picture(s).
- **Notes:** Read on Coin Strike XXL's own sheet; the same design as in Coin Strike (compared by eye).
- **Measured:** mid-tone, saturated, cool, medium contrast · brightness 36% · saturation 35% · contrast 39% · warm 0% / cool 100% · brighter towards: top (1)
- **Palette (measured):** #5b6574 blue 64%, #17287a dark blue 15%, #7380b6 blue 11%, #373c42 grey 4%, #1746b8 blue 4%

### Reel panel (small)

`reels_small_mid` · atlas · 1 parts · largest 294×176 · sheet `sheets/reels_small_mid.webp`

- **Role:** A small reel back.
- **Subject:** A blue glass panel.
- **Style:** Clean bevelled casino game interface.
- **Rendering:** Painted bevel and lettering.
- **Colour:** Measured: #0602b5 (dark, vivid, cool).
- **Lighting:** Rim glow.
- **Ambience:** Functional.
- **Materials:** Lacquer, gold.
- **Variants:** One.
- **Motion:** None of its own.
- **Construction:** 1 picture(s).
- **Notes:** Read on Coin Strike XXL's own sheet; the same design as in Coin Strike (compared by eye).
- **Measured:** dark, vivid, cool, low contrast, glow or soft effect · brightness 6% · saturation 99% · contrast 1% · warm 0% / cool 100%
- **Palette (measured):** #0602b5 blue 100%

### Bonus board frame

`reels_up` · atlas · 1 parts · largest 916×923 · sheet `sheets/reels_up.webp`

- **Role:** The board frame in the bonus (inference).
- **Subject:** A gold frame divided into fifteen cells, three columns by five rows.
- **Style:** Clean bevelled casino game interface.
- **Rendering:** Painted bevel and lettering.
- **Colour:** Measured: #df8d12, #f2d24e, #af5106 (mid-tone, vivid, warm).
- **Lighting:** Rim glow.
- **Ambience:** Functional.
- **Materials:** Gold.
- **Variants:** One.
- **Motion:** None of its own.
- **Construction:** 1 picture(s).
- **Notes:** Read on Coin Strike XXL's own sheet; the same design as in Coin Strike (compared by eye).
- **Measured:** mid-tone, vivid, warm, medium contrast · brightness 54% · saturation 90% · contrast 40% · warm 88% / cool 12% · brighter towards: bottom (1)
- **Palette (measured):** #df8d12 orange 67%, #f2d24e gold 10%, #af5106 brown 10%, #1a14e1 blue 8%, #0d43fd blue 4%

### Side tab

`side` · atlas · 1 parts · largest 113×48 · sheet `sheets/side.webp`

- **Role:** A small gold tab on the board frame.
- **Subject:** A gold-orange bar.
- **Style:** Clean bevelled casino game interface.
- **Rendering:** Painted bevel and lettering.
- **Colour:** Measured: #fac304, #d76904, #de1700 (bright, vivid, warm).
- **Lighting:** Rim glow.
- **Ambience:** Functional.
- **Materials:** Lacquer, gold.
- **Variants:** One.
- **Motion:** None of its own.
- **Construction:** 1 picture(s).
- **Notes:** Read on Coin Strike XXL's own sheet; the same design as in Coin Strike (compared by eye).
- **Measured:** bright, vivid, warm, medium contrast, hard-edged · brightness 74% · saturation 98% · contrast 27% · warm 100% / cool 0%
- **Palette (measured):** #fac304 gold 94%, #d76904 orange 3%, #de1700 red 2%


## Symbols

Every reel symbol: its still picture and its animated skeleton.

### Symbol page

`faces` · atlas · 57 parts · largest 266×249 · sheet `sheets/faces.webp`

- **Role:** The atlas page of the reel symbol stills.
- **Subject:** Lightning coin, gold coin, fruits, bells, 777, BAR and a dark lightning mask, with gold light streaks.
- **Style:** Glossy casual-game 3D-look painting, chunky and readable.
- **Rendering:** Smooth painted render with a hard silhouette, no outline, glossy speculars.
- **Colour:** Measured: #e58b08, #fcec43, #a54e05 (mid-tone, vivid, warm).
- **Lighting:** Top light with a bright rim.
- **Ambience:** Bright and lucky.
- **Variants:** One.
- **Motion:** None of its own.
- **Construction:** 57 picture(s).
- **Measured:** mid-tone, vivid, warm, high contrast, hard-edged, strong highlights · brightness 58% · saturation 86% · contrast 63% · warm 89% / cool 7% · brighter towards: top-right (20), right (15), bottom-right (11)
- **Palette (measured):** #e58b08 orange 35%, #fcec43 gold 19%, #a54e05 brown 11%, #facc11 gold 7%, #6c2608 brown 4%, #faf89a light gold 3%

### Symbol page (second)

`other` · atlas · 59 parts · largest 278×197 · sheet `sheets/other.webp`

- **Role:** A second symbol page with blur frames and lightning.
- **Subject:** The fruits, bells, 777 and BAR again and blue lightning strokes.
- **Style:** Glossy casual-game 3D-look painting, chunky and readable.
- **Rendering:** Smooth painted render with a hard silhouette, no outline, glossy speculars.
- **Colour:** Measured: #075feb, #07ccfc, #e4fcfc (mid-tone, vivid, warm and cool mixed).
- **Lighting:** Top light with a bright rim.
- **Ambience:** Bright and lucky.
- **Variants:** One.
- **Motion:** None of its own.
- **Construction:** 59 picture(s).
- **Measured:** mid-tone, vivid, warm and cool mixed, medium contrast, glow or soft effect · brightness 56% · saturation 74% · contrast 47% · warm 34% / cool 62% · brighter towards: top (2), top-left (2), top-right (2)
- **Palette (measured):** #075feb blue 17%, #07ccfc cyan 16%, #e4fcfc light cyan 8%, #edcd56 gold 7%, #a0effa light cyan 6%, #d4911a orange 6%

### Triple seven

`seven` · skeleton · 25 parts · largest 156×153 · sheet `sheets/seven.webp`

- **Role:** The top-paying classic symbol (inference from slot convention).
- **Subject:** Three red 7s with gold rims, overlapping.
- **Style:** Glossy casual-game 3D-look painting, chunky and readable.
- **Rendering:** Smooth painted render with a hard silhouette, no outline, glossy speculars.
- **Colour:** Measured: #ffa402, #740a08, #c20b0a (mid-tone, vivid, warm).
- **Lighting:** Top light with a bright rim.
- **Ambience:** Bright and lucky.
- **Variants:** One still; a lit win state with a red glow.
- **Motion:** A "win" animation (1 s) flaring a warm glow behind the sevens (motion sheet).
- **Construction:** Spine 3.7.94 rig, 7 bones, over 25 pictures.
- **Notes:** Read on Coin Strike XXL's own sheet; the same design as in Coin Strike (compared by eye).
- **Skeleton (from the file):** Spine 3.7.94 · 7 bones · 8 slots · animations: win (1.0 s)
- **Measured:** mid-tone, vivid, warm, low contrast, glow or soft effect · brightness 52% · saturation 96% · contrast 20% · warm 100% / cool 0% · brighter towards: left (1), top-left (1), top (1)
- **Palette (measured):** #ffa402 orange 64%, #740a08 dark red 14%, #c20b0a red 11%

### WILD

`wild` · skeleton · 2 parts · largest 263×100 · sheet `sheets/wild.webp`

- **Role:** Wild symbol.
- **Subject:** The word WILD in bevelled gold on a dark red band.
- **Style:** Glossy casual-game 3D-look painting, chunky and readable.
- **Rendering:** Smooth painted render with a hard silhouette, no outline, glossy speculars.
- **Colour:** Measured: #82040b, #fee856, #fbca21 (mid-tone, vivid, warm).
- **Lighting:** Top light with a bright rim.
- **Ambience:** Bright and lucky.
- **Variants:** One.
- **Motion:** A short "win" animation.
- **Construction:** Spine 3.7.94 rig, 3 bones, over 2 pictures.
- **Notes:** This rig carries the word and band; in Coin Strike the wild on the reels is the triple seven lettered WILD (its symbols page faces-c-0). Read on Coin Strike XXL's own sheet; the same design as in Coin Strike (compared by eye).
- **Skeleton (from the file):** Spine 3.7.94 · 3 bones · 4 slots · animations: win (0.83 s)
- **Measured:** mid-tone, vivid, warm, medium contrast, strong highlights · brightness 39% · saturation 88% · contrast 44% · warm 100% / cool 0%
- **Palette (measured):** #82040b dark red 58%, #fee856 gold 26%, #fbca21 gold 9%, #420e04 dark red 4%, #b07b35 orange 2%

### BAR BAR

`bar` · skeleton · 22 parts · largest 164×87 · sheet `sheets/bar.webp`

- **Role:** Classic mid-paying symbol.
- **Subject:** Two stacked gold ingot plates lettered BAR in black.
- **Style:** Glossy casual-game 3D-look painting, chunky and readable.
- **Rendering:** Smooth painted render with a hard silhouette, no outline, glossy speculars.
- **Colour:** Measured: #febe04, #fd7d02, #3b1f0c (bright, vivid, warm).
- **Lighting:** Top light with a bright rim.
- **Ambience:** Bright and lucky.
- **Materials:** Polished gold with engraved black lettering.
- **Variants:** One still; a lit win state.
- **Motion:** A "win" animation with a light sweep across the plates.
- **Construction:** Spine 3.7.94 rig, 5 bones, over 22 pictures.
- **Notes:** Read on Coin Strike XXL's own sheet; the same design as in Coin Strike (compared by eye).
- **Skeleton (from the file):** Spine 3.7.94 · 5 bones · 4 slots · animations: win (1.0 s)
- **Measured:** bright, vivid, warm, medium contrast · brightness 64% · saturation 90% · contrast 42% · warm 100% / cool 0% · brighter towards: top (1), top-left (1)
- **Palette (measured):** #febe04 orange 57%, #fd7d02 orange 13%, #3b1f0c brown 11%, #f4e072 gold 8%, #a36c22 orange 4%, #6d3e0e brown 2%

### Golden bells

`bell` · skeleton · 22 parts · largest 185×178 · sheet `sheets/bell.webp`

- **Role:** Classic mid-paying symbol.
- **Subject:** Two polished gold bells with clappers.
- **Style:** Glossy casual-game 3D-look painting, chunky and readable.
- **Rendering:** Smooth painted render with a hard silhouette, no outline, glossy speculars.
- **Colour:** Measured: #fea502, #c08928, #643007 (bright, vivid, warm).
- **Lighting:** Top light with a bright rim.
- **Ambience:** Bright and lucky.
- **Materials:** Polished gold.
- **Variants:** One still; a glow state.
- **Motion:** A "win" animation: the bells swing a little and glow (motion sheet).
- **Construction:** Spine 3.7.94 rig, 5 bones, over 22 pictures.
- **Notes:** Read on Coin Strike XXL's own sheet; the same design as in Coin Strike (compared by eye).
- **Skeleton (from the file):** Spine 3.7.94 · 5 bones · 4 slots · animations: win (1.0 s)
- **Measured:** bright, vivid, warm, low contrast, glow or soft effect · brightness 63% · saturation 92% · contrast 23% · warm 100% / cool 0% · brighter towards: top (2)
- **Palette (measured):** #fea502 orange 70%, #c08928 orange 10%, #643007 brown 8%, #eace55 gold 6%, #925412 brown 3%, #faf27e gold 2%

### Cherries

`cherry` · skeleton · 22 parts · largest 161×166 · sheet `sheets/cherry.webp`

- **Role:** Low-to-mid paying fruit-machine symbol.
- **Subject:** Two pairs of deep red cherries on green stalks, water-drop speculars.
- **Style:** Glossy casual-game 3D-look painting, chunky and readable.
- **Rendering:** Smooth painted render with a hard silhouette, no outline, glossy speculars.
- **Colour:** Measured: #fea501, #920f32, #d92750 (mid-tone, vivid, warm).
- **Lighting:** Top light with a bright rim.
- **Ambience:** Bright and lucky.
- **Variants:** One still; a lit win state.
- **Motion:** A single "win" animation (1 s): a warm glow sequence flares behind the fruit and it pulses (motion sheet).
- **Construction:** Spine 3.7.94 rig, 5 bones, over 22 pictures.
- **Notes:** A doubled glossy fruit painted with a warm orange win glow (frame sequence) behind it. Read on Coin Strike XXL's own sheet; the same design as in Coin Strike (compared by eye).
- **Skeleton (from the file):** Spine 3.7.94 · 5 bones · 4 slots · animations: win (1.0 s)
- **Measured:** mid-tone, vivid, warm, low contrast, glow or soft effect · brightness 56% · saturation 92% · contrast 20% · warm 98% / cool 1% · brighter towards: top (2)
- **Palette (measured):** #fea501 orange 68%, #920f32 red 14%, #d92750 red 9%, #e76586 red 3%

### Grapes

`grape` · skeleton · 22 parts · largest 205×164 · sheet `sheets/grape.webp`

- **Role:** Low-to-mid paying fruit-machine symbol.
- **Subject:** Two bunches of magenta grapes with green leaves.
- **Style:** Glossy casual-game 3D-look painting, chunky and readable.
- **Rendering:** Smooth painted render with a hard silhouette, no outline, glossy speculars.
- **Colour:** Measured: #ffa502, #a41b7e, #670942 (mid-tone, vivid, warm).
- **Lighting:** Top light with a bright rim.
- **Ambience:** Bright and lucky.
- **Variants:** One still; a lit win state.
- **Motion:** A single "win" animation (1 s): a warm glow sequence flares behind the fruit and it pulses (motion sheet).
- **Construction:** Spine 3.7.94 rig, 5 bones, over 22 pictures.
- **Notes:** A doubled glossy fruit painted with a warm orange win glow (frame sequence) behind it. Read on Coin Strike XXL's own sheet; the same design as in Coin Strike (compared by eye).
- **Skeleton (from the file):** Spine 3.7.94 · 5 bones · 4 slots · animations: win (1.0 s)
- **Measured:** mid-tone, vivid, warm, low contrast, glow or soft effect · brightness 58% · saturation 92% · contrast 22% · warm 82% / cool 3% · brighter towards: top-left (2)
- **Palette (measured):** #ffa502 orange 69%, #a41b7e magenta 8%, #670942 dark magenta 7%, #d93ab9 magenta 4%, #f162df magenta 3%, #a5d650 green 3%

### Lemons

`lemon` · skeleton · 23 parts · largest 177×169 · sheet `sheets/lemon.webp`

- **Role:** Low-to-mid paying fruit-machine symbol.
- **Subject:** Two whole lemons and a cut slice.
- **Style:** Glossy casual-game 3D-look painting, chunky and readable.
- **Rendering:** Smooth painted render with a hard silhouette, no outline, glossy speculars.
- **Colour:** Measured: #f8a605, #f3de4a, #b88506 (bright, vivid, warm).
- **Lighting:** Top light with a bright rim.
- **Ambience:** Bright and lucky.
- **Variants:** One still; a lit win state.
- **Motion:** A single "win" animation (1 s): a warm glow sequence flares behind the fruit and it pulses (motion sheet).
- **Construction:** Spine 3.7.94 rig, 6 bones, over 23 pictures.
- **Notes:** A doubled glossy fruit painted with a warm orange win glow (frame sequence) behind it. Read on Coin Strike XXL's own sheet; the same design as in Coin Strike (compared by eye).
- **Skeleton (from the file):** Spine 3.7.94 · 6 bones · 6 slots · animations: win (1.0 s)
- **Measured:** bright, vivid, warm, low contrast, glow or soft effect · brightness 69% · saturation 93% · contrast 14% · warm 100% / cool 0% · brighter towards: top-left (1), top (1)
- **Palette (measured):** #f8a605 orange 80%, #f3de4a gold 11%, #b88506 brown 6%, #fdf3a8 light gold 3%

### Oranges

`orange` · skeleton · 25 parts · largest 202×135 · sheet `sheets/orange.webp`

- **Role:** Low-to-mid paying fruit-machine symbol.
- **Subject:** Whole oranges and a cut half.
- **Style:** Glossy casual-game 3D-look painting, chunky and readable.
- **Rendering:** Smooth painted render with a hard silhouette, no outline, glossy speculars.
- **Colour:** Measured: #fea204, #e25602, #fef2b1 (bright, vivid, warm).
- **Lighting:** Top light with a bright rim.
- **Ambience:** Bright and lucky.
- **Variants:** One still; a lit win state.
- **Motion:** A single "win" animation (1 s): a warm glow sequence flares behind the fruit and it pulses (motion sheet).
- **Construction:** Spine 3.7.94 rig, 6 bones, over 25 pictures.
- **Notes:** A doubled glossy fruit painted with a warm orange win glow (frame sequence) behind it. Read on Coin Strike XXL's own sheet; the same design as in Coin Strike (compared by eye).
- **Skeleton (from the file):** Spine 3.7.94 · 6 bones · 8 slots · animations: win (1.0 s)
- **Measured:** bright, vivid, warm, low contrast, glow or soft effect · brightness 63% · saturation 97% · contrast 13% · warm 100% / cool 0% · brighter towards: top (2)
- **Palette (measured):** #fea204 orange 79%, #e25602 orange 17%, #fef2b1 light gold 2%

### Plums

`plum` · skeleton · 22 parts · largest 174×166 · sheet `sheets/plum.webp`

- **Role:** Low-to-mid paying fruit-machine symbol.
- **Subject:** Two violet plums with a dusty bloom and brown stalks.
- **Style:** Glossy casual-game 3D-look painting, chunky and readable.
- **Rendering:** Smooth painted render with a hard silhouette, no outline, glossy speculars.
- **Colour:** Measured: #ffa502, #5030a1, #30196e (mid-tone, vivid, warm).
- **Lighting:** Top light with a bright rim.
- **Ambience:** Bright and lucky.
- **Variants:** One still; a lit win state.
- **Motion:** A single "win" animation (1 s): a warm glow sequence flares behind the fruit and it pulses (motion sheet).
- **Construction:** Spine 3.7.94 rig, 5 bones, over 22 pictures.
- **Notes:** A doubled glossy fruit painted with a warm orange win glow (frame sequence) behind it. Read on Coin Strike XXL's own sheet; the same design as in Coin Strike (compared by eye).
- **Skeleton (from the file):** Spine 3.7.94 · 5 bones · 4 slots · animations: win (1.0 s)
- **Measured:** mid-tone, vivid, warm, low contrast, glow or soft effect · brightness 56% · saturation 90% · contrast 18% · warm 71% / cool 29% · brighter towards: top-right (2)
- **Palette (measured):** #ffa502 orange 70%, #5030a1 purple 11%, #30196e dark purple 11%, #7c55d2 purple 5%, #c7a2ee light purple 2%

### Watermelon

`watermelon` · skeleton · 22 parts · largest 193×178 · sheet `sheets/watermelon.webp`

- **Role:** Low-to-mid paying fruit-machine symbol.
- **Subject:** A whole striped melon and a cut red half with seeds.
- **Style:** Glossy casual-game 3D-look painting, chunky and readable.
- **Rendering:** Smooth painted render with a hard silhouette, no outline, glossy speculars.
- **Colour:** Measured: #ffa502, #29500c, #60982d (bright, vivid, warm).
- **Lighting:** Top light with a bright rim.
- **Ambience:** Bright and lucky.
- **Variants:** One still; a lit win state.
- **Motion:** A single "win" animation (1 s): a warm glow sequence flares behind the fruit and it pulses (motion sheet).
- **Construction:** Spine 3.7.94 rig, 5 bones, over 22 pictures.
- **Notes:** A doubled glossy fruit painted with a warm orange win glow (frame sequence) behind it. Read on Coin Strike XXL's own sheet; the same design as in Coin Strike (compared by eye).
- **Skeleton (from the file):** Spine 3.7.94 · 5 bones · 4 slots · animations: win (1.0 s)
- **Measured:** bright, vivid, warm, low contrast, glow or soft effect · brightness 63% · saturation 92% · contrast 22% · warm 81% / cool 9% · brighter towards: top (1), top-left (1)
- **Palette (measured):** #ffa502 orange 72%, #29500c dark green 8%, #60982d green 6%, #f9462d red 6%, #c7ef6f green 3%, #f4fbaf light gold 2%

### Bonus coin

`coin` · skeleton · 150 parts · largest 352×352 · sheet `sheets/coin.webp`

- **Role:** The Bonus symbol: a coin with a cash value or a jackpot name.
- **Subject:** A gold coin embossed with a lightning bolt, with blue glow rings and sparks.
- **Style:** Glossy treasure.
- **Rendering:** Painted gold with strong specular; additive flares.
- **Colour:** Measured: #5b6efc, #092efa, #979bfd (mid-tone, vivid, cool).
- **Lighting:** Top light; self-lit flares.
- **Ambience:** Rewarding.
- **Materials:** Polished gold, enamel.
- **Variants:** States for appearance, fall, idle, disabled and win (and win in bonus).
- **Motion:** Seven animations: appearance, fall, idle, idle_disable, win, win_bonus, win_disable (motion sheet).
- **Construction:** Spine 3.7.94 rig, 14 bones, over 150 pictures.
- **Notes:** Read on Coin Strike XXL's own sheet; the same design as in Coin Strike (compared by eye).
- **Skeleton (from the file):** Spine 3.7.94 · 14 bones · 17 slots · animations: appearance (1.33 s), fall (1.0 s), idle (3.33 s), idle_disable (3.33 s), win (1.0 s), win_bonus (1.0 s), win_disable (1.0 s)
- **Measured:** mid-tone, vivid, cool, medium contrast · brightness 48% · saturation 69% · contrast 50% · warm 17% / cool 83% · brighter towards: bottom-right (4)
- **Palette (measured):** #5b6efc blue 40%, #092efa blue 24%, #979bfd light blue 6%, #0f5afc blue 5%, #fbf3f7 light magenta 5%, #89c8ff light blue 4%

### Strike Coin

`collect` · skeleton · 272 parts · largest 352×352 · sheet `sheets/collect.webp`

- **Role:** The Strike Coin: with any Bonus symbol it triggers the Collect Feature, which collects all Bonus values including the jackpots (paytable); up to 5 Strike Coins in the Bonus Game (intro).
- **Subject:** A blue plasma orb in a gold coin rim with a gold lightning bolt over it.
- **Style:** Glossy treasure.
- **Rendering:** Painted gold with strong specular; additive flares.
- **Colour:** Measured: #0a54fb, #3180fc, #0cc6fc (mid-tone, vivid, cool).
- **Lighting:** Top light; self-lit flares.
- **Ambience:** Rewarding.
- **Materials:** Gold rim around a blue electric orb.
- **Variants:** Counter, boost and disabled states.
- **Motion:** Many animations: appearance, fall, activation, activation_boost, idle_counter, idle_disable, idle_null and transitions (motion sheet).
- **Construction:** Spine 3.7.94 rig, 21 bones, over 272 pictures.
- **Notes:** Read on Coin Strike XXL's own sheet; the same design as in Coin Strike (compared by eye).
- **Skeleton (from the file):** Spine 3.7.94 · 21 bones · 23 slots · animations: activation (0.67 s), activation_boost (0.67 s), appearance (1.33 s), fall (1.0 s), idle_counter (3.33 s), idle_disable (3.33 s), idle_null (3.33 s), idle_null_disable (3.33 s), null_to_disable (1.0 s), win (1.0 s), win_disable (1.0 s)
- **Measured:** mid-tone, vivid, cool, medium contrast · brightness 53% · saturation 83% · contrast 50% · warm 13% / cool 87% · brighter towards: bottom-right (5), bottom-left (1)
- **Palette (measured):** #0a54fb blue 31%, #3180fc blue 22%, #0cc6fc cyan 16%, #f9bc33 orange 9%, #81dbfe cyan 7%, #3ae8fe cyan 4%

### Triple seven (paytable)

`slide_1` · atlas · 1 parts · largest 288×153 · sheet `sheets/slide_1.webp`

- **Role:** The triple seven as the paytable shows it.
- **Subject:** Three red 7s with gold rims.
- **Style:** Glossy casual-game 3D-look painting, chunky and readable.
- **Rendering:** Smooth painted render with a hard silhouette, no outline, glossy speculars.
- **Colour:** Measured: #b90b0a, #6e0c08, #db9054 (dark, vivid, warm).
- **Lighting:** Top light with a bright rim.
- **Ambience:** Bright and lucky.
- **Variants:** One.
- **Motion:** None of its own.
- **Construction:** 1 picture(s).
- **Measured:** dark, vivid, warm, medium contrast, hard-edged · brightness 27% · saturation 88% · contrast 55% · warm 100% / cool 0% · brighter towards: top (1)
- **Palette (measured):** #b90b0a red 51%, #6e0c08 dark red 16%, #db9054 orange 11%, #ba393b red 8%, #f22428 red 5%, #94421c brown 4%

### Seven WILD (paytable)

`slide_2` · atlas · 1 parts · largest 288×153 · sheet `sheets/slide_2.webp`

- **Role:** The wild as the paytable shows it.
- **Subject:** The triple seven lettered WILD in gold.
- **Style:** Glossy casual-game 3D-look painting, chunky and readable.
- **Rendering:** Smooth painted render with a hard silhouette, no outline, glossy speculars.
- **Colour:** Measured: #7f0f0b, #ce0d0d, #fee757 (mid-tone, vivid, warm).
- **Lighting:** Top light with a bright rim.
- **Ambience:** Bright and lucky.
- **Variants:** One.
- **Motion:** None of its own.
- **Construction:** 1 picture(s).
- **Measured:** mid-tone, vivid, warm, high contrast, hard-edged · brightness 39% · saturation 84% · contrast 81% · warm 100% / cool 0% · brighter towards: bottom (1)
- **Palette (measured):** #7f0f0b dark red 33%, #ce0d0d red 20%, #fee757 gold 16%, #c63439 red 11%, #be733c orange 9%, #fac721 gold 6%


## Logo and title

The game's own wordmark.

### Game icon

`icon` · atlas · 1 parts · largest 16×16 · sheet `sheets/icon.webp`

- **Role:** The small icon of the game.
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
- **Notes:** Read on Coin Strike XXL's own sheet; the same design as in Coin Strike (compared by eye).
- **Measured:** mid-tone, vivid, warm and cool mixed, high contrast, hard-edged · brightness 46% · saturation 63% · contrast 63% · warm 40% / cool 37%
- **Palette (measured):** #262f0b black 10%, #31813e green 9%, #644648 red 8%, #6f6e8c blue 6%, #16bc11 green 5%, #9179d7 purple 5%

### Coin Strike XXL logo

`logo` · skeleton · 51 parts · largest 400×400 · sheet `sheets/logo.webp`

- **Role:** The title over the board.
- **Subject:** COIN in gold over STRIKE in blue chrome and a red XXL tag tilted on a navy plate, with lightning and a 7 icon.
- **Style:** Bevelled casino title.
- **Rendering:** Painted gold with strong specular; additive flares.
- **Colour:** Measured: #046af9, #1b2f65, #d0f2fb (mid-tone, vivid, cool).
- **Lighting:** Top light; self-lit flares.
- **Ambience:** Rewarding.
- **Materials:** Gold, blue chrome, red lacquer.
- **Variants:** One.
- **Motion:** Idle and action with lightning crackling over the letters.
- **Construction:** Spine 3.7.94 rig, 78 bones, over 51 pictures.
- **Skeleton (from the file):** Spine 3.7.94 · 78 bones · 39 slots · animations: action (0.83 s), appear (1.63 s), idle (10.3 s)
- **Measured:** mid-tone, vivid, cool, medium contrast, strong highlights · brightness 46% · saturation 70% · contrast 44% · warm 19% / cool 80% · brighter towards: top (1), top-right (1)
- **Palette (measured):** #046af9 blue 28%, #1b2f65 dark blue 24%, #d0f2fb light cyan 12%, #589cf4 blue 8%, #91c5f3 light blue 4%

### Loading picture (landscape)

`content_landscape` · atlas · 1 parts · largest 2000×2000 · sheet `sheets/content_landscape.webp`

- **Role:** Key art while loading.
- **Subject:** Reels of lightning coins and the logo on a deep blue burst.
- **Style:** Promotional key art.
- **Rendering:** Painted composite.
- **Colour:** Measured: #040735, #081489, #efcd40 (mid-tone, vivid, warm and cool mixed).
- **Lighting:** Radiant.
- **Ambience:** Inviting.
- **Materials:** Gold and colour.
- **Variants:** One.
- **Motion:** None of its own.
- **Construction:** 1 picture(s).
- **Measured:** mid-tone, vivid, warm and cool mixed, medium contrast, hard-edged · brightness 37% · saturation 78% · contrast 52% · warm 36% / cool 63%
- **Palette (measured):** #040735 black 22%, #081489 dark blue 22%, #efcd40 gold 12%, #cd861f orange 11%

### Loading picture (portrait)

`content_portrait` · atlas · 1 parts · largest 2000×2000 · sheet `sheets/content_portrait.webp`

- **Role:** Key art for upright phones.
- **Subject:** The logo over a tall board of gold coins with GRAND and 1000.
- **Style:** Promotional key art.
- **Rendering:** Painted composite.
- **Colour:** Measured: #e7b52d, #040734, #bf701c (mid-tone, vivid, warm and cool mixed).
- **Lighting:** Radiant.
- **Ambience:** Inviting.
- **Materials:** Gold and colour.
- **Variants:** One.
- **Motion:** None of its own.
- **Construction:** 1 picture(s).
- **Measured:** mid-tone, vivid, warm and cool mixed, medium contrast, hard-edged · brightness 49% · saturation 73% · contrast 53% · warm 53% / cool 46%
- **Palette (measured):** #e7b52d orange 26%, #040734 black 14%, #bf701c orange 9%, #0a137a dark blue 8%, #59b5ed blue 7%, #206de4 blue 6%

### Portrait top strip

`content_portrait_top` · atlas · 1 parts · largest 2000×500 · sheet `sheets/content_portrait_top.webp`

- **Role:** The top band of the portrait loading picture.
- **Subject:** A dark band with violet light rays.
- **Style:** Promotional key art.
- **Rendering:** Painted composite.
- **Colour:** Measured: #090217, #020d4f (dark, vivid, cool).
- **Lighting:** Radiant.
- **Ambience:** Inviting.
- **Materials:** Gold and colour.
- **Variants:** One.
- **Motion:** None of its own.
- **Construction:** 1 picture(s).
- **Measured:** dark, vivid, cool, low contrast, hard-edged · brightness 2% · saturation 95% · contrast 2% · warm 0% / cool 100%
- **Palette (measured):** #090217 black 94%, #020d4f dark blue 6%

### BONUS title (small)

`popup_title` · atlas · 1 parts · largest 226×57 · sheet `sheets/popup_title.webp`

- **Role:** Title of the bonus window.
- **Subject:** BONUS in white-blue chrome lettering.
- **Style:** Casino bitmap font.
- **Rendering:** Bevelled glyphs with gloss and outline.
- **Colour:** Measured: #e8fdfe, #425c7b, #162e41 (bright, saturated, cool).
- **Lighting:** Top highlight.
- **Ambience:** Celebratory.
- **Materials:** Coloured lacquer and gold.
- **Variants:** One.
- **Motion:** None of its own.
- **Construction:** 1 picture(s).
- **Measured:** bright, saturated, cool, high contrast, hard-edged, strong highlights · brightness 68% · saturation 32% · contrast 78% · warm 0% / cool 100% · brighter towards: top (1)
- **Palette (measured):** #e8fdfe light cyan 48%, #425c7b blue 27%, #162e41 dark blue 5%, #9ccde7 light blue 5%, #6c94b4 blue 5%, #08437e dark blue 3%

### BONUS title

`bonus_popup_title` · atlas · 1 parts · largest 374×92 · sheet `sheets/bonus_popup_title.webp`

- **Role:** Title of the buy-bonus window.
- **Subject:** BONUS in white-blue chrome lettering.
- **Style:** Casino bitmap font.
- **Rendering:** Bevelled glyphs with gloss and outline.
- **Colour:** Measured: #ebfdfe, #455b79, #a3d8ee (bright, saturated, cool).
- **Lighting:** Top highlight.
- **Ambience:** Celebratory.
- **Materials:** Coloured lacquer and gold.
- **Variants:** One.
- **Motion:** None of its own.
- **Construction:** 1 picture(s).
- **Measured:** bright, saturated, cool, high contrast, hard-edged, strong highlights · brightness 68% · saturation 32% · contrast 78% · warm 0% / cool 100% · brighter towards: top (1)
- **Palette (measured):** #ebfdfe light cyan 47%, #455b79 blue 26%, #a3d8ee light cyan 6%, #172e42 dark blue 5%, #2294e4 blue 5%, #6994b5 blue 4%

### SUPER title

`bonus_popup_title_extra` · atlas · 1 parts · largest 438×118 · sheet `sheets/bonus_popup_title_extra.webp`

- **Role:** Title of the super bonus offer.
- **Subject:** SUPER in gold with a dark edge.
- **Style:** Casino bitmap font.
- **Rendering:** Bevelled glyphs with gloss and outline.
- **Colour:** Measured: #fbe030, #485367, #a3310c (mid-tone, vivid, warm).
- **Lighting:** Top highlight.
- **Ambience:** Celebratory.
- **Materials:** Coloured lacquer and gold.
- **Variants:** One.
- **Motion:** None of its own.
- **Construction:** 1 picture(s).
- **Measured:** mid-tone, vivid, warm, high contrast, hard-edged, strong highlights · brightness 61% · saturation 63% · contrast 74% · warm 71% / cool 28% · brighter towards: top (1)
- **Palette (measured):** #fbe030 gold 42%, #485367 blue 28%, #a3310c red 6%, #fbf078 gold 5%, #222f3f dark blue 3%, #ea9f1e orange 3%


## Win celebrations and banners

Big-win tiers, feature intro and outro banners, prize bursts.

### Total win plate

`totalwin_panel_ls` · skeleton · 78 parts · largest 381×127 · sheet `sheets/totalwin_panel_ls.webp`

- **Role:** The banner behind the total win (landscape).
- **Subject:** A glowing orange-gold plate with flares, lightning and sparks.
- **Style:** Hand-painted VFX.
- **Rendering:** Pre-rendered frame sequences and glows, additive.
- **Colour:** Measured: #ee9516, #facc41, #fff395 (bright, vivid, warm).
- **Lighting:** Self-lit.
- **Ambience:** Lively.
- **Materials:** Light, fire, sparkle.
- **Variants:** Activation and win.
- **Motion:** Several animations (motion sheet).
- **Construction:** Spine 3.7.94 rig, 14 bones, over 78 pictures.
- **Notes:** Read on Coin Strike XXL's own sheet; the same design as in Coin Strike (its total_win) (compared by eye).
- **Skeleton (from the file):** Spine 3.7.94 · 14 bones · 13 slots · animations: activation (1.0 s), win (0.67 s)
- **Measured:** bright, vivid, warm, medium contrast · brightness 67% · saturation 81% · contrast 37% · warm 100% / cool 0%
- **Palette (measured):** #ee9516 orange 51%, #facc41 gold 28%, #fff395 light gold 9%, #fe1001 red 6%, #c15e09 orange 3%

### Bonus start picture

`start_bonus_game` · skeleton · 57 parts · largest 720×711 · sheet `sheets/start_bonus_game.webp`

- **Role:** The board shown when the Hold and Win starts (inference from its name).
- **Subject:** A 3x5 board with gold coins carrying red values (5, 6, 10) around a blue orb with 21, and the digit glyphs used on it.
- **Style:** Promotional key art.
- **Rendering:** Painted composite.
- **Colour:** Measured: #150e85, #075fea, #de951a (mid-tone, vivid, cool).
- **Lighting:** Radiant.
- **Ambience:** Inviting.
- **Materials:** Gold and colour.
- **Variants:** One.
- **Motion:** One animation that builds the picture.
- **Construction:** Spine 3.7.94 rig, 51 bones, over 57 pictures.
- **Skeleton (from the file):** Spine 3.7.94 · 51 bones · 50 slots · animations: animation (4.53 s)
- **Measured:** mid-tone, vivid, cool, medium contrast · brightness 28% · saturation 86% · contrast 49% · warm 25% / cool 75% · brighter towards: top (8)
- **Palette (measured):** #150e85 dark blue 48%, #075fea blue 12%, #de951a orange 9%, #0d115c dark blue 8%, #fae146 gold 5%, #e2040e red 2%

### Coin pile

`jp_coins_collection_back` · skeleton · 109 parts · largest 936×252 · sheet `sheets/jp_coins_collection_back.webp`

- **Role:** The heap of gold coins that grows as coins are collected (inference from its activation_0… animations).
- **Subject:** A wide mound of gold coins with flares.
- **Style:** Glossy treasure.
- **Rendering:** Painted gold with strong specular; additive flares.
- **Colour:** Measured: #e8b437, #c55f1a, #f7e37a (bright, vivid, warm).
- **Lighting:** Top light; self-lit flares.
- **Ambience:** Rewarding.
- **Materials:** Polished gold, enamel.
- **Variants:** Activation states 0 to 9.
- **Motion:** Ten-plus activation animations, the pile growing step by step.
- **Construction:** Spine 3.7.94 rig, 40 bones, over 109 pictures.
- **Notes:** Read on Coin Strike XXL's own sheet; the same design as in Coin Strike (compared by eye).
- **Skeleton (from the file):** Spine 3.7.94 · 40 bones · 42 slots · animations: activation0 (1.0 s), activation1 (1.0 s), activation2 (1.0 s), activation3 (1.0 s), activation4 (1.0 s), activation5 (1.0 s), activation6 (1.0 s), activation7 (1.0 s), activation8 (1.0 s), activation9 (1.0 s), deactivation0 (5.67 s), deactivation1 (5.67 s), deactivation2 (5.67 s), deactivation3 (5.67 s), deactivation4 (5.67 s), deactivation5 (5.67 s), deactivation6 (5.67 s), deactivation7 (5.67 s), deactivation8 (5.67 s), deactivation9 (5.67 s), hit0 (0.0 s), hit1 (0.0 s), hit2 (0.0 s), hit3 (0.0 s), hit4 (0.0 s), hit5 (0.0 s), hit6 (0.0 s), hit7 (0.0 s), hit8 (0.0 s), hit9 (0.0 s), hit_fx (0.5 s), idle0 (7.0 s), idle0_add (0.0 s), idle1 (7.0 s), idle1_add (0.0 s), idle2 (7.0 s), idle2_add (0.0 s), idle3 (7.0 s), idle3_add (0.0 s), idle4 (7.0 s), idle4_add (0.0 s), idle5 (7.0 s), idle5_add (0.0 s), idle6 (7.0 s), idle6_add (0.0 s), idle7 (7.0 s), idle7_add (0.0 s), idle8 (7.0 s), idle8_add (0.0 s), idle9 (7.0 s), idle9_add (0.0 s)
- **Measured:** bright, vivid, warm, medium contrast · brightness 64% · saturation 78% · contrast 48% · warm 99% / cool 1% · brighter towards: bottom-left (1), bottom (1)
- **Palette (measured):** #e8b437 orange 65%, #c55f1a orange 25%, #f7e37a gold 3%, #fd9402 orange 2%

### Jackpot collect pop-up

`bonus_collection_popup` · skeleton · 23 parts · largest 400×400 · sheet `sheets/bonus_collection_popup.webp`

- **Role:** Pop-up for a collected jackpot (inference).
- **Subject:** Blue light streaks and a glow.
- **Style:** Hand-painted VFX.
- **Rendering:** Pre-rendered frame sequences and glows, additive.
- **Colour:** Measured: #0617f8, #0268fc, #435bed (mid-tone, vivid, cool).
- **Lighting:** Self-lit.
- **Ambience:** Lively.
- **Materials:** Light, fire, sparkle.
- **Variants:** One per jackpot (grand, major, minor, mini).
- **Motion:** Four animations, one per jackpot.
- **Construction:** Spine 3.7.94 rig, 6 bones, over 23 pictures.
- **Notes:** Read on Coin Strike XXL's own sheet; the same design as in Coin Strike (compared by eye).
- **Skeleton (from the file):** Spine 3.7.94 · 6 bones · 6 slots · animations: grand (10.33 s), major (4.33 s), mini (3.67 s), minor (3.67 s)
- **Measured:** mid-tone, vivid, cool, high contrast, glow or soft effect · brightness 33% · saturation 81% · contrast 65% · warm 0% / cool 100% · brighter towards: left (3)
- **Palette (measured):** #0617f8 blue 51%, #0268fc blue 14%, #435bed blue 14%, #7a94ee blue 10%, #d5eafc light blue 7%, #a7c0f3 light blue 4%

### Big win banners

`big_win` · skeleton · 195 parts · largest 400×400 · sheet `sheets/big_win.webp`

- **Role:** The big, mega, super and grand win celebration.
- **Subject:** BIG WIN, MEGA WIN, SUPER WIN and GRAND in gold with red outline, letters, rings and a blue burst.
- **Style:** Casino win lettering over a blue light burst.
- **Rendering:** Pre-rendered frame sequences and glows, additive.
- **Colour:** Measured: #5f7dfa, #fce00d, #098dfd (mid-tone, vivid, warm and cool mixed).
- **Lighting:** Self-lit.
- **Ambience:** Lively.
- **Materials:** Light, fire, sparkle.
- **Variants:** Big, mega, super, grand and total win, each with a turbo version.
- **Motion:** Nine animations: big_win, mega_win, super_win, grand_win, total_win1/2 and turbo versions (motion sheet).
- **Construction:** Spine 3.7.94 rig, 30 bones, over 195 pictures.
- **Notes:** Read on Coin Strike XXL's own sheet; the same design as in Coin Strike (compared by eye).
- **Skeleton (from the file):** Spine 3.7.94 · 30 bones · 31 slots · animations: big_win (14.0 s), big_win_turbo (4.67 s), mega_win (30.0 s), mega_win_turbo (4.67 s), super_win (21.33 s), super_win_turbo (4.67 s), total_win1 (6.0 s), total_win2 (6.67 s), total_win3 (9.33 s)
- **Measured:** mid-tone, vivid, warm and cool mixed, medium contrast · brightness 53% · saturation 77% · contrast 52% · warm 42% / cool 57% · brighter towards: top (3), bottom-right (1), left (1)
- **Palette (measured):** #5f7dfa blue 30%, #fce00d gold 15%, #098dfd blue 11%, #970b07 red 10%, #0919f4 blue 7%, #a3c1fc light blue 6%

### TOTAL WIN title

`totalwin` · atlas · 1 parts · largest 894×316 · sheet `sheets/totalwin.webp`

- **Role:** The heading of the total win summary.
- **Subject:** The words TOTAL WIN in bevelled gold with a dark outline.
- **Style:** Casino title lettering.
- **Rendering:** Bevelled glyphs with gloss and outline.
- **Colour:** Measured: #990c08, #fbe00b, #f4b110 (mid-tone, vivid, warm).
- **Lighting:** Top highlight.
- **Ambience:** Celebratory.
- **Materials:** Coloured lacquer and gold.
- **Variants:** One.
- **Motion:** None of its own.
- **Construction:** 1 picture(s).
- **Notes:** Read on Coin Strike XXL's own sheet; the same design as in Coin Strike (compared by eye).
- **Measured:** mid-tone, vivid, warm, high contrast · brightness 47% · saturation 90% · contrast 79% · warm 99% / cool 0%
- **Palette (measured):** #990c08 red 42%, #fbe00b gold 24%, #f4b110 orange 11%, #f1cf4f gold 7%, #bb5819 orange 5%, #5f0f16 dark red 5%

### Win pop-up shade

`win_popup` · atlas · 1 parts · largest 2×2 · sheet `sheets/win_popup.webp`

- **Role:** A dark overlay under the win pop-up (inference).
- **Subject:** A flat near-black panel.
- **Style:** None (technical piece).
- **Rendering:** Flat.
- **Colour:** Measured: #1e0000 (dark, vivid, neutral).
- **Lighting:** None.
- **Ambience:** Neutral.
- **Materials:** None.
- **Variants:** One.
- **Motion:** None of its own.
- **Construction:** 1 picture(s).
- **Notes:** Read on Coin Strike XXL's own sheet; the same design as in Coin Strike (compared by eye).
- **Measured:** dark, vivid, neutral, low contrast, hard-edged · brightness 2% · saturation 100% · contrast 1% · warm 0% / cool 0%
- **Palette (measured):** #1e0000 black 100%


## Effects

Frame sequences, glows, particles and transitions.

### Gold streaks

`other-0` · atlas · 22 parts · largest 54×58 · sheet `sheets/other-0.webp`

- **Role:** Loose glints.
- **Subject:** Gold light streaks and small blue sparks.
- **Style:** Hand-painted VFX.
- **Rendering:** Pre-rendered frame sequences and glows, additive.
- **Colour:** Measured: #d77e07, #fbc819, #fef151 (bright, vivid, warm).
- **Lighting:** Self-lit.
- **Ambience:** Lively.
- **Materials:** Light, fire, sparkle.
- **Variants:** One.
- **Motion:** None of its own.
- **Construction:** 22 picture(s).
- **Measured:** bright, vivid, warm, medium contrast, hard-edged, strong highlights · brightness 64% · saturation 89% · contrast 58% · warm 98% / cool 2%
- **Palette (measured):** #d77e07 orange 45%, #fbc819 gold 23%, #fef151 gold 18%, #944401 brown 10%

### Transition

`transition_screen` · skeleton · 38 parts · largest 369×369 · sheet `sheets/transition_screen.webp`

- **Role:** The flash between base game and bonus.
- **Subject:** A blue plasma ball bursting in the middle of a blue field.
- **Style:** Hand-painted VFX.
- **Rendering:** Pre-rendered frame sequences and glows, additive.
- **Colour:** Measured: #5478fc, #105ffd, #86a7fc (mid-tone, vivid, cool).
- **Lighting:** Self-lit.
- **Ambience:** Lively.
- **Materials:** Light, fire, sparkle.
- **Variants:** One.
- **Motion:** One animation.
- **Construction:** Spine 3.7.94 rig, 13 bones, over 38 pictures.
- **Notes:** Read on Coin Strike XXL's own sheet; the same design as in Coin Strike (compared by eye).
- **Skeleton (from the file):** Spine 3.7.94 · 13 bones · 16 slots · animations: animation (2.0 s)
- **Measured:** mid-tone, vivid, cool, medium contrast, glow or soft effect · brightness 46% · saturation 73% · contrast 28% · warm 0% / cool 100%
- **Palette (measured):** #5478fc blue 46%, #105ffd blue 35%, #86a7fc light blue 14%, #b0cdff light blue 3%

### Bonus reel spin

`bonus_reels_spin_fx` · skeleton · 3 parts · largest 486×394 · sheet `sheets/bonus_reels_spin_fx.webp`

- **Role:** The cell flash at a bonus spin start.
- **Subject:** A blue glass panel with a gold edge and streaks.
- **Style:** Hand-painted VFX.
- **Rendering:** Pre-rendered frame sequences and glows, additive.
- **Colour:** Measured: #036dde, #fe9901 (mid-tone, vivid, warm and cool mixed).
- **Lighting:** Self-lit.
- **Ambience:** Lively.
- **Materials:** Light, fire, sparkle.
- **Variants:** One.
- **Motion:** spin_start.
- **Construction:** Spine 3.7.94 rig, 4 bones, over 3 pictures.
- **Notes:** Read on Coin Strike XXL's own sheet; the same design as in Coin Strike (compared by eye).
- **Skeleton (from the file):** Spine 3.7.94 · 4 bones · 3 slots · animations: spin_start (0.67 s)
- **Measured:** mid-tone, vivid, warm and cool mixed, low contrast, glow or soft effect · brightness 47% · saturation 99% · contrast 10% · warm 36% / cool 64%
- **Palette (measured):** #036dde blue 64%, #fe9901 orange 36%

### Boost frame

`boost_feature_fx` · skeleton · 54 parts · largest 640×256 · sheet `sheets/boost_feature_fx.webp`

- **Role:** Lightning frame around a cell when coins are boosted (inference).
- **Subject:** A square frame of blue lightning.
- **Style:** Hand-painted VFX.
- **Rendering:** Pre-rendered frame sequences and glows, additive.
- **Colour:** Measured: #0f81fd, #4d70f7, #7baffb (mid-tone, vivid, cool).
- **Lighting:** Self-lit.
- **Ambience:** Lively.
- **Materials:** Light, fire, sparkle.
- **Variants:** Collect left or right from 1, 2 or 3 cells.
- **Motion:** Six animations.
- **Construction:** Spine 3.7.94 rig, 9 bones, over 54 pictures.
- **Notes:** Read on Coin Strike XXL's own sheet; the same design as in Coin Strike (compared by eye).
- **Skeleton (from the file):** Spine 3.7.94 · 9 bones · 8 slots · animations: 1_collect_left (1.0 s), 1_collect_right (1.0 s), 2_collect_left (1.0 s), 2_collect_right (1.0 s), 3_collect_left (1.0 s), 3_collect_right (1.0 s), 4_collect_left (1.0 s), 4_collect_right (1.0 s), 5_collect_left (1.0 s), 5_collect_right (1.0 s)
- **Measured:** mid-tone, vivid, cool, medium contrast, glow or soft effect · brightness 57% · saturation 71% · contrast 42% · warm 0% / cool 100%
- **Palette (measured):** #0f81fd blue 37%, #4d70f7 blue 25%, #7baffb blue 11%, #d6f2fe light cyan 9%, #95ddfc light cyan 7%, #31bbfa cyan 7%

### Coin collection beam

`jp_coins_collection_feature` · skeleton · 82 parts · largest 418×551 · sheet `sheets/jp_coins_collection_feature.webp`

- **Role:** The light that runs to the pile on collection (inference).
- **Subject:** Violet and blue light shafts and frames.
- **Style:** Hand-painted VFX.
- **Rendering:** Pre-rendered frame sequences and glows, additive.
- **Colour:** Measured: #a3a3a3, #a227c7, #0568df (mid-tone, saturated, warm and cool mixed).
- **Lighting:** Self-lit.
- **Ambience:** Lively.
- **Materials:** Light, fire, sparkle.
- **Variants:** One.
- **Motion:** A deactivation animation.
- **Construction:** Spine 3.7.94 rig, 20 bones, over 82 pictures.
- **Notes:** Read on Coin Strike XXL's own sheet; the same design as in Coin Strike (compared by eye).
- **Skeleton (from the file):** Spine 3.7.94 · 20 bones · 18 slots · animations: deactivation_fx (5.67 s)
- **Measured:** mid-tone, saturated, warm and cool mixed, low contrast, glow or soft effect · brightness 52% · saturation 34% · contrast 25% · warm 8% / cool 47% · brighter towards: left (1)
- **Palette (measured):** #a3a3a3 grey 44%, #a227c7 purple 14%, #0568df blue 14%, #626262 grey 8%, #d1d2d4 grey 7%, #8714a7 purple 5%

### Lightning cell frame

`reel_fx` · skeleton · 82 parts · largest 486×394 · sheet `sheets/reel_fx.webp`

- **Role:** Electric frame around a cell.
- **Subject:** A square frame of crackling blue lightning with glows.
- **Style:** Hand-painted VFX.
- **Rendering:** Pre-rendered frame sequences and glows, additive.
- **Colour:** Measured: #0958f9, #5188f7, #8bbef4 (mid-tone, vivid, cool).
- **Lighting:** Self-lit.
- **Ambience:** Lively.
- **Materials:** Light, fire, sparkle.
- **Variants:** Several.
- **Motion:** Animations on lightning frame sequences.
- **Construction:** Spine 3.7.94 rig, 38 bones, over 82 pictures.
- **Skeleton (from the file):** Spine 3.7.94 · 38 bones · 30 slots · animations: empty (0.0 s), level1 (5.97 s), level2 (6.0 s), level3 (6.0 s), logo_start (1.4 s), main (5.97 s)
- **Measured:** mid-tone, vivid, cool, medium contrast, glow or soft effect · brightness 50% · saturation 71% · contrast 50% · warm 0% / cool 100%
- **Palette (measured):** #0958f9 blue 42%, #5188f7 blue 32%, #8bbef4 light blue 17%, #e7f7fd light cyan 7%, #bbe3fa light blue 2%

### Feature reel frame

`reels_feature_frame_fx` · skeleton · 61 parts · largest 147×440 · sheet `sheets/reels_feature_frame_fx.webp`

- **Role:** The glowing frame over two or three reels in the feature.
- **Subject:** A blue neon rectangle with bright edges.
- **Style:** Hand-painted VFX.
- **Rendering:** Pre-rendered frame sequences and glows, additive.
- **Colour:** Measured: #0e51f8, #aae6fe, #347eed (mid-tone, vivid, cool).
- **Lighting:** Self-lit.
- **Ambience:** Lively.
- **Materials:** Light, fire, sparkle.
- **Variants:** Two-reel and three-reel sizes.
- **Motion:** In, loop and out for each.
- **Construction:** Spine 3.7.94 rig, 24 bones, over 61 pictures.
- **Notes:** Read on Coin Strike XXL's own sheet; the same design as in Coin Strike (compared by eye).
- **Skeleton (from the file):** Spine 3.7.94 · 24 bones · 11 slots · animations: 2_reel_in (0.5 s), 2_reel_loop (0.97 s), 2_reel_out (0.5 s), 3_reel_in (0.5 s), 3_reel_loop (0.97 s), 3_reel_out (0.5 s)
- **Measured:** mid-tone, vivid, cool, medium contrast, glow or soft effect · brightness 39% · saturation 85% · contrast 48% · warm 0% / cool 100%
- **Palette (measured):** #0e51f8 blue 74%, #aae6fe light cyan 10%, #347eed blue 8%, #67b4fb blue 5%, #0001ff blue 3%

### Reel anticipation

`reels_feature_fx` · skeleton · 18 parts · largest 564×175 · sheet `sheets/reels_feature_fx.webp`

- **Role:** The light on a reel while the feature may land.
- **Subject:** A cyan light bar and glints.
- **Style:** Hand-painted VFX.
- **Rendering:** Pre-rendered frame sequences and glows, additive.
- **Colour:** Measured: #2295fa, #09eafd, #75aefe (mid-tone, vivid, cool).
- **Lighting:** Self-lit.
- **Ambience:** Lively.
- **Materials:** Light, fire, sparkle.
- **Variants:** In, loop, out, anticipation.
- **Motion:** Five animations.
- **Construction:** Spine 3.7.94 rig, 9 bones, over 18 pictures.
- **Notes:** Read on Coin Strike XXL's own sheet; the same design as in Coin Strike (compared by eye).
- **Skeleton (from the file):** Spine 3.7.94 · 9 bones · 35 slots · animations: anticipation (0.5 s), in (0.5 s), loop (0.97 s), loop_lt (0.97 s), out (0.2 s)
- **Measured:** mid-tone, vivid, cool, medium contrast, glow or soft effect · brightness 60% · saturation 82% · contrast 34% · warm 0% / cool 100%
- **Palette (measured):** #2295fa blue 62%, #09eafd cyan 22%, #75aefe blue 9%, #b1d6fe light blue 5%, #eaf2fe light blue 2%

### Collected coin

`jp_coins_collection_coin` · skeleton · 220 parts · largest 418×551 · sheet `sheets/jp_coins_collection_coin.webp`

- **Role:** A coin flying to the pile.
- **Subject:** Gold lightning coin seen face-on and edge-on with sparks.
- **Style:** Glossy treasure.
- **Rendering:** Painted gold with strong specular; additive flares.
- **Colour:** Measured: #0578f9, #f3bd33, #0fcdfc (mid-tone, vivid, warm and cool mixed).
- **Lighting:** Top light; self-lit flares.
- **Ambience:** Rewarding.
- **Materials:** Polished gold, enamel.
- **Variants:** Idle, hit, deactivation.
- **Motion:** Idle, hit_fx and deactivation_fx; spinning-coin frames.
- **Construction:** Spine 3.7.94 rig, 31 bones, over 220 pictures.
- **Notes:** Read on Coin Strike XXL's own sheet; the same design as in Coin Strike (compared by eye).
- **Skeleton (from the file):** Spine 3.7.94 · 31 bones · 34 slots · animations: deactivation_fx (5.67 s), hit_fx (0.5 s), idle (6.0 s)
- **Measured:** mid-tone, vivid, warm and cool mixed, medium contrast · brightness 59% · saturation 73% · contrast 48% · warm 35% / cool 59% · brighter towards: top-left (1)
- **Palette (measured):** #0578f9 blue 21%, #f3bd33 orange 19%, #0fcdfc cyan 12%, #a2a2a2 grey 9%, #5c98fb blue 7%, #244fc7 blue 6%

### Coin collection sparks

`jp_coins_collection_particle` · skeleton · 29 parts · largest 260×260 · sheet `sheets/jp_coins_collection_particle.webp`

- **Role:** Particles as a coin goes to the pile.
- **Subject:** A coin seen edge-on and face-on with blue and gold sparks.
- **Style:** Glossy treasure.
- **Rendering:** Painted gold with strong specular; additive flares.
- **Colour:** Measured: #e39d20, #fde536, #127af8 (mid-tone, vivid, warm).
- **Lighting:** Top light; self-lit flares.
- **Ambience:** Rewarding.
- **Materials:** Polished gold, enamel.
- **Variants:** One.
- **Motion:** Particle animation.
- **Construction:** Spine 3.7.94 rig, 9 bones, over 29 pictures.
- **Skeleton (from the file):** Spine 3.7.94 · 9 bones · 9 slots · animations: loop (0.23 s)
- **Measured:** mid-tone, vivid, warm, medium contrast, strong highlights · brightness 61% · saturation 80% · contrast 53% · warm 72% / cool 28% · brighter towards: top-left (1)
- **Palette (measured):** #e39d20 orange 28%, #fde536 gold 22%, #127af8 blue 12%, #a9580e brown 10%, #f94b03 orange 5%, #2135fc blue 4%

### Bonus collection

`bonus_collection` · skeleton · 129 parts · largest 300×300 · sheet `sheets/bonus_collection.webp`

- **Role:** The collect animation of coins and jackpot labels in the bonus.
- **Subject:** Gold coin, coloured jackpot rings, blue orbs and the four jackpot words.
- **Style:** Glossy treasure.
- **Rendering:** Painted gold with strong specular; additive flares.
- **Colour:** Measured: #156ffc, #646efc, #e4a221 (mid-tone, vivid, warm and cool mixed).
- **Lighting:** Top light; self-lit flares.
- **Ambience:** Rewarding.
- **Materials:** Polished gold, enamel.
- **Variants:** One per prize (coin, grand, major, minor, mini).
- **Motion:** Five animations.
- **Construction:** Spine 3.7.94 rig, 21 bones, over 129 pictures.
- **Notes:** Read on Coin Strike XXL's own sheet; the same design as in Coin Strike (compared by eye).
- **Skeleton (from the file):** Spine 3.7.94 · 21 bones · 23 slots · animations: coin (0.53 s), grand (10.33 s), major (4.33 s), mini (3.67 s), minor (3.67 s)
- **Measured:** mid-tone, vivid, warm and cool mixed, medium contrast · brightness 49% · saturation 74% · contrast 45% · warm 27% / cool 70% · brighter towards: bottom-left (1)
- **Palette (measured):** #156ffc blue 29%, #646efc blue 20%, #e4a221 orange 11%, #0c23f3 blue 6%, #9ea1fd light blue 5%, #fbf4f7 light magenta 5%

### Coin back light

`coin_back_light` · skeleton · 1 parts · largest 154×154 · sheet `sheets/coin_back_light.webp`

- **Role:** A glow behind a coin.
- **Subject:** A soft blue disc.
- **Style:** Hand-painted VFX.
- **Rendering:** Pre-rendered frame sequences and glows, additive.
- **Colour:** Measured: #004feb (mid-tone, vivid, cool).
- **Lighting:** Self-lit.
- **Ambience:** Lively.
- **Materials:** Light, fire, sparkle.
- **Variants:** With the coin states.
- **Motion:** Seven animations, following the coin.
- **Construction:** Spine 3.7.94 rig, 2 bones, over 1 pictures.
- **Notes:** Read on Coin Strike XXL's own sheet; the same design as in Coin Strike (compared by eye).
- **Skeleton (from the file):** Spine 3.7.94 · 2 bones · 1 slots · animations: appearance (1.33 s), fall (1.0 s), idle (3.33 s), idle_disable (3.33 s), win (1.0 s), win_bonus (1.0 s), win_disable (1.0 s)
- **Measured:** mid-tone, vivid, cool, low contrast · brightness 29% · saturation 100% · contrast 1% · warm 0% / cool 100%
- **Palette (measured):** #004feb blue 100%

### Coin glow (grand)

`coin_grand_back` · skeleton · 32 parts · largest 160×160 · sheet `sheets/coin_grand_back.webp`

- **Role:** Back light behind a jackpot coin.
- **Subject:** A blue plasma glow.
- **Style:** Hand-painted VFX.
- **Rendering:** Pre-rendered frame sequences and glows, additive.
- **Colour:** Measured: #656efd, #0b1af8, #989cfe (mid-tone, vivid, cool).
- **Lighting:** Self-lit.
- **Ambience:** Lively.
- **Materials:** Light, fire, sparkle.
- **Variants:** Fall and idle.
- **Motion:** Fall and idle.
- **Construction:** Spine 3.7.94 rig, 2 bones, over 32 pictures.
- **Notes:** Read on Coin Strike XXL's own sheet; the same design as in Coin Strike (compared by eye).
- **Skeleton (from the file):** Spine 3.7.94 · 2 bones · 1 slots · animations: fall (1.0 s), idle (3.33 s)
- **Measured:** mid-tone, vivid, cool, medium contrast · brightness 42% · saturation 66% · contrast 56% · warm 0% / cool 100%
- **Palette (measured):** #656efd blue 61%, #0b1af8 blue 26%, #989cfe light blue 10%, #f9f1fe light purple 2%

### Collect back plasma

`collect_back` · skeleton · 43 parts · largest 160×160 · sheet `sheets/collect_back.webp`

- **Role:** Plasma behind the Strike Bonus orb.
- **Subject:** A blue plasma disc, rings and small lightning.
- **Style:** Hand-painted VFX.
- **Rendering:** Pre-rendered frame sequences and glows, additive.
- **Colour:** Measured: #0863f7, #6efbfb, #d8f7ff (mid-tone, vivid, cool).
- **Lighting:** Self-lit.
- **Ambience:** Lively.
- **Materials:** Light, fire, sparkle.
- **Variants:** With the orb states.
- **Motion:** Follows the orb.
- **Construction:** Spine 3.7.94 rig, 12 bones, over 43 pictures.
- **Skeleton (from the file):** Spine 3.7.94 · 12 bones · 7 slots · animations: activation (0.67 s), activation_boost (1.0 s), appearance (1.33 s), fall (1.0 s), idle_counter (3.33 s), idle_disable (3.33 s), idle_null (3.33 s), idle_null_disable (3.33 s), null_to_disable (1.0 s), win (1.0 s), win_disable (1.0 s)
- **Measured:** mid-tone, vivid, cool, medium contrast, glow or soft effect · brightness 51% · saturation 76% · contrast 59% · warm 0% / cool 100%
- **Palette (measured):** #0863f7 blue 60%, #6efbfb cyan 10%, #d8f7ff light cyan 10%

### Background lightning

`background_lightnings` · skeleton · 91 parts · largest 400×400 · sheet `sheets/background_lightnings.webp`

- **Role:** Lightning over the backdrop.
- **Subject:** Blue lightning strokes and a glow.
- **Style:** Hand-painted VFX.
- **Rendering:** Pre-rendered frame sequences and glows, additive.
- **Colour:** Measured: #6c84fb, #009dfd, #a8c1fd (mid-tone, vivid, cool).
- **Lighting:** Self-lit.
- **Ambience:** Lively.
- **Materials:** Light, fire, sparkle.
- **Variants:** One.
- **Motion:** Lightning strikes (motion sheet).
- **Construction:** Spine 3.7.94 rig, 23 bones, over 91 pictures.
- **Skeleton (from the file):** Spine 3.7.94 · 23 bones · 17 slots · animations: action (1.97 s), loop (25.0 s), loop_bonus (25.0 s)
- **Measured:** mid-tone, vivid, cool, low contrast, glow or soft effect · brightness 56% · saturation 67% · contrast 21% · warm 0% / cool 100%
- **Palette (measured):** #6c84fb blue 55%, #009dfd blue 31%, #a8c1fd light blue 13%

### Lightning reel

`spinification` · skeleton · 159 parts · largest 200×400 · sheet `sheets/spinification.webp`

- **Role:** Electric column over a spinning reel.
- **Subject:** A tall reel-sized frame of crackling blue lightning.
- **Style:** Hand-painted VFX.
- **Rendering:** Pre-rendered frame sequences and glows, additive.
- **Colour:** Measured: #5eb4fa, #0981f9, #edfcff (bright, vivid, cool).
- **Lighting:** Self-lit.
- **Ambience:** Lively.
- **Materials:** Light, fire, sparkle.
- **Variants:** In, loop, out.
- **Motion:** Lightning frame sequences.
- **Construction:** Spine 3.7.94 rig, 16 bones, over 159 pictures.
- **Skeleton (from the file):** Spine 3.7.94 · 16 bones · 11 slots · animations: in (0.67 s), loop (0.97 s), out (0.67 s)
- **Measured:** bright, vivid, cool, medium contrast, glow or soft effect, strong highlights · brightness 64% · saturation 64% · contrast 42% · warm 0% / cool 100%
- **Palette (measured):** #5eb4fa blue 38%, #0981f9 blue 36%, #edfcff light cyan 17%, #a7e4fc light cyan 5%, #09fafe cyan 2%

### Line

`line` · atlas · 2 parts · largest 364×17 · sheet `sheets/line.webp`

- **Role:** A thin technical line.
- **Subject:** A thin multicoloured line.
- **Style:** None (technical piece).
- **Rendering:** Flat.
- **Colour:** Measured: #db6b48, #9bbc3b, #2ba4cf (mid-tone, vivid, warm and cool mixed).
- **Lighting:** None.
- **Ambience:** Neutral.
- **Materials:** None.
- **Variants:** One.
- **Motion:** None of its own.
- **Construction:** 2 picture(s).
- **Measured:** mid-tone, vivid, warm and cool mixed, high contrast · brightness 57% · saturation 69% · contrast 62% · warm 59% / cool 25% · brighter towards: left (2)
- **Palette (measured):** #db6b48 red 28%, #9bbc3b green 17%, #2ba4cf cyan 16%, #e6e263 gold 16%, #cb2589 magenta 16%, #db7271 red 6%

### Glows

`glow` · atlas · 3 parts · largest 75×75 · sheet `sheets/glow.webp`

- **Role:** Small glows.
- **Subject:** Faint cyan glows.
- **Style:** Hand-painted VFX.
- **Rendering:** Pre-rendered frame sequences and glows, additive.
- **Colour:** Measured: #04d7f4 (bright, vivid, cool).
- **Lighting:** Self-lit.
- **Ambience:** Lively.
- **Materials:** Light, fire, sparkle.
- **Variants:** One.
- **Motion:** None of its own.
- **Construction:** 3 picture(s).
- **Measured:** bright, vivid, cool, low contrast, glow or soft effect · brightness 67% · saturation 98% · contrast 1% · warm 0% / cool 100%
- **Palette (measured):** #04d7f4 cyan 100%

### Smoke puff frames 00

`00` · atlas · 14 parts · largest 128×128 · sheet `sheets/00.webp`

- **Role:** One step of a smoke puff sequence (the numbered pages make one long sequence, inference).
- **Subject:** A soft white-grey smoke ball, frame after frame.
- **Style:** Hand-painted VFX.
- **Rendering:** Pre-rendered frame sequences and glows, additive.
- **Colour:** Measured: #dad6d4 (bright, muted, neutral).
- **Lighting:** Self-lit.
- **Ambience:** Lively.
- **Materials:** Light, fire, sparkle.
- **Variants:** Many frames.
- **Motion:** A frame sequence.
- **Construction:** 14 picture(s).
- **Measured:** bright, muted, neutral, low contrast, strong highlights · brightness 84% · saturation 3% · contrast 18% · warm 0% / cool 0%
- **Palette (measured):** #dad6d4 grey 100%

### Smoke puff frames 01

`01` · atlas · 14 parts · largest 128×128 · sheet `sheets/01.webp`

- **Role:** One step of a smoke puff sequence (the numbered pages make one long sequence, inference).
- **Subject:** A soft white-grey smoke ball, frame after frame.
- **Style:** Hand-painted VFX.
- **Rendering:** Pre-rendered frame sequences and glows, additive.
- **Colour:** Measured: #dad6d3 (bright, muted, neutral).
- **Lighting:** Self-lit.
- **Ambience:** Lively.
- **Materials:** Light, fire, sparkle.
- **Variants:** Many frames.
- **Motion:** A frame sequence.
- **Construction:** 14 picture(s).
- **Measured:** bright, muted, neutral, low contrast, strong highlights · brightness 84% · saturation 3% · contrast 18% · warm 0% / cool 0%
- **Palette (measured):** #dad6d3 grey 100%

### Smoke puff frames 02

`02` · atlas · 12 parts · largest 128×128 · sheet `sheets/02.webp`

- **Role:** One step of a smoke puff sequence (the numbered pages make one long sequence, inference).
- **Subject:** A soft white-grey smoke ball, frame after frame.
- **Style:** Hand-painted VFX.
- **Rendering:** Pre-rendered frame sequences and glows, additive.
- **Colour:** Measured: #dad6d3 (bright, muted, neutral).
- **Lighting:** Self-lit.
- **Ambience:** Lively.
- **Materials:** Light, fire, sparkle.
- **Variants:** Many frames.
- **Motion:** A frame sequence.
- **Construction:** 12 picture(s).
- **Measured:** bright, muted, neutral, low contrast, strong highlights · brightness 84% · saturation 3% · contrast 18% · warm 0% / cool 0%
- **Palette (measured):** #dad6d3 grey 100%

### Smoke puff frames 03

`03` · atlas · 11 parts · largest 128×128 · sheet `sheets/03.webp`

- **Role:** One step of a smoke puff sequence (the numbered pages make one long sequence, inference).
- **Subject:** A soft white-grey smoke ball, frame after frame.
- **Style:** Hand-painted VFX.
- **Rendering:** Pre-rendered frame sequences and glows, additive.
- **Colour:** Measured: #dad5d3 (bright, muted, neutral).
- **Lighting:** Self-lit.
- **Ambience:** Lively.
- **Materials:** Light, fire, sparkle.
- **Variants:** Many frames.
- **Motion:** A frame sequence.
- **Construction:** 11 picture(s).
- **Measured:** bright, muted, neutral, low contrast, strong highlights · brightness 84% · saturation 3% · contrast 18% · warm 0% / cool 0%
- **Palette (measured):** #dad5d3 grey 100%

### Smoke puff frames 04

`04` · atlas · 11 parts · largest 128×128 · sheet `sheets/04.webp`

- **Role:** One step of a smoke puff sequence (the numbered pages make one long sequence, inference).
- **Subject:** A soft white-grey smoke ball, frame after frame.
- **Style:** Hand-painted VFX.
- **Rendering:** Pre-rendered frame sequences and glows, additive.
- **Colour:** Measured: #d9d5d2 (bright, muted, neutral).
- **Lighting:** Self-lit.
- **Ambience:** Lively.
- **Materials:** Light, fire, sparkle.
- **Variants:** Many frames.
- **Motion:** A frame sequence.
- **Construction:** 11 picture(s).
- **Measured:** bright, muted, neutral, low contrast, strong highlights · brightness 84% · saturation 3% · contrast 18% · warm 0% / cool 0%
- **Palette (measured):** #d9d5d2 grey 100%

### Smoke puff frames 05

`05` · atlas · 11 parts · largest 128×128 · sheet `sheets/05.webp`

- **Role:** One step of a smoke puff sequence (the numbered pages make one long sequence, inference).
- **Subject:** A soft white-grey smoke ball, frame after frame.
- **Style:** Hand-painted VFX.
- **Rendering:** Pre-rendered frame sequences and glows, additive.
- **Colour:** Measured: #d9d5d2 (bright, muted, neutral).
- **Lighting:** Self-lit.
- **Ambience:** Lively.
- **Materials:** Light, fire, sparkle.
- **Variants:** Many frames.
- **Motion:** A frame sequence.
- **Construction:** 11 picture(s).
- **Measured:** bright, muted, neutral, low contrast, strong highlights · brightness 84% · saturation 3% · contrast 18% · warm 0% / cool 0%
- **Palette (measured):** #d9d5d2 grey 100%

### Smoke puff frames 06

`06` · atlas · 11 parts · largest 128×128 · sheet `sheets/06.webp`

- **Role:** One step of a smoke puff sequence (the numbered pages make one long sequence, inference).
- **Subject:** A soft white-grey smoke ball, frame after frame.
- **Style:** Hand-painted VFX.
- **Rendering:** Pre-rendered frame sequences and glows, additive.
- **Colour:** Measured: #d9d4d1 (bright, muted, neutral).
- **Lighting:** Self-lit.
- **Ambience:** Lively.
- **Materials:** Light, fire, sparkle.
- **Variants:** Many frames.
- **Motion:** A frame sequence.
- **Construction:** 11 picture(s).
- **Measured:** bright, muted, neutral, low contrast, strong highlights · brightness 84% · saturation 4% · contrast 18% · warm 0% / cool 0%
- **Palette (measured):** #d9d4d1 grey 100%

### Smoke puff frames 07

`07` · atlas · 11 parts · largest 128×128 · sheet `sheets/07.webp`

- **Role:** One step of a smoke puff sequence (the numbered pages make one long sequence, inference).
- **Subject:** A soft white-grey smoke ball, frame after frame.
- **Style:** Hand-painted VFX.
- **Rendering:** Pre-rendered frame sequences and glows, additive.
- **Colour:** Measured: #d8d4d1 (bright, muted, neutral).
- **Lighting:** Self-lit.
- **Ambience:** Lively.
- **Materials:** Light, fire, sparkle.
- **Variants:** Many frames.
- **Motion:** A frame sequence.
- **Construction:** 11 picture(s).
- **Measured:** bright, muted, neutral, low contrast, strong highlights · brightness 83% · saturation 3% · contrast 18% · warm 0% / cool 0%
- **Palette (measured):** #d8d4d1 grey 100%

### Smoke puff frames 08

`08` · atlas · 11 parts · largest 128×128 · sheet `sheets/08.webp`

- **Role:** One step of a smoke puff sequence (the numbered pages make one long sequence, inference).
- **Subject:** A soft white-grey smoke ball, frame after frame.
- **Style:** Hand-painted VFX.
- **Rendering:** Pre-rendered frame sequences and glows, additive.
- **Colour:** Measured: #d8d4d1 (bright, muted, neutral).
- **Lighting:** Self-lit.
- **Ambience:** Lively.
- **Materials:** Light, fire, sparkle.
- **Variants:** Many frames.
- **Motion:** A frame sequence.
- **Construction:** 11 picture(s).
- **Measured:** bright, muted, neutral, low contrast, strong highlights · brightness 83% · saturation 4% · contrast 17% · warm 0% / cool 0%
- **Palette (measured):** #d8d4d1 grey 100%

### Smoke puff frames 09

`09` · atlas · 11 parts · largest 128×128 · sheet `sheets/09.webp`

- **Role:** One step of a smoke puff sequence (the numbered pages make one long sequence, inference).
- **Subject:** A soft white-grey smoke ball, frame after frame.
- **Style:** Hand-painted VFX.
- **Rendering:** Pre-rendered frame sequences and glows, additive.
- **Colour:** Measured: #d7d2cf, #f2f2f2 (bright, muted, neutral).
- **Lighting:** Self-lit.
- **Ambience:** Lively.
- **Materials:** Light, fire, sparkle.
- **Variants:** Many frames.
- **Motion:** A frame sequence.
- **Construction:** 11 picture(s).
- **Measured:** bright, muted, neutral, low contrast, strong highlights · brightness 83% · saturation 4% · contrast 17% · warm 0% / cool 0%
- **Palette (measured):** #d7d2cf grey 96%, #f2f2f2 white 4%

### Smoke puff frames 10

`10` · atlas · 8 parts · largest 128×128 · sheet `sheets/10.webp`

- **Role:** One step of a smoke puff sequence (the numbered pages make one long sequence, inference).
- **Subject:** A soft white-grey smoke ball, frame after frame.
- **Style:** Hand-painted VFX.
- **Rendering:** Pre-rendered frame sequences and glows, additive.
- **Colour:** Measured: #d8d3d0 (bright, muted, neutral).
- **Lighting:** Self-lit.
- **Ambience:** Lively.
- **Materials:** Light, fire, sparkle.
- **Variants:** Many frames.
- **Motion:** A frame sequence.
- **Construction:** 8 picture(s).
- **Measured:** bright, muted, neutral, low contrast, strong highlights · brightness 83% · saturation 3% · contrast 17% · warm 0% / cool 0%
- **Palette (measured):** #d8d3d0 grey 100%

### Smoke puff frames 11

`11` · atlas · 8 parts · largest 128×128 · sheet `sheets/11.webp`

- **Role:** One step of a smoke puff sequence (the numbered pages make one long sequence, inference).
- **Subject:** A soft white-grey smoke ball, frame after frame.
- **Style:** Hand-painted VFX.
- **Rendering:** Pre-rendered frame sequences and glows, additive.
- **Colour:** Measured: #d7d2cf, #f1f1f1 (bright, muted, neutral).
- **Lighting:** Self-lit.
- **Ambience:** Lively.
- **Materials:** Light, fire, sparkle.
- **Variants:** Many frames.
- **Motion:** A frame sequence.
- **Construction:** 8 picture(s).
- **Measured:** bright, muted, neutral, low contrast, strong highlights · brightness 83% · saturation 4% · contrast 17% · warm 0% / cool 0%
- **Palette (measured):** #d7d2cf grey 97%, #f1f1f1 white 3%

### Smoke puff frames 12

`12` · atlas · 8 parts · largest 128×128 · sheet `sheets/12.webp`

- **Role:** One step of a smoke puff sequence (the numbered pages make one long sequence, inference).
- **Subject:** A soft white-grey smoke ball, frame after frame.
- **Style:** Hand-painted VFX.
- **Rendering:** Pre-rendered frame sequences and glows, additive.
- **Colour:** Measured: #d7d3d0 (bright, muted, neutral).
- **Lighting:** Self-lit.
- **Ambience:** Lively.
- **Materials:** Light, fire, sparkle.
- **Variants:** Many frames.
- **Motion:** A frame sequence.
- **Construction:** 8 picture(s).
- **Measured:** bright, muted, neutral, low contrast, strong highlights · brightness 83% · saturation 3% · contrast 16% · warm 0% / cool 0%
- **Palette (measured):** #d7d3d0 grey 100%

### Smoke puff frames 13

`13` · atlas · 8 parts · largest 128×128 · sheet `sheets/13.webp`

- **Role:** One step of a smoke puff sequence (the numbered pages make one long sequence, inference).
- **Subject:** A soft white-grey smoke ball, frame after frame.
- **Style:** Hand-painted VFX.
- **Rendering:** Pre-rendered frame sequences and glows, additive.
- **Colour:** Measured: #d7d3d0 (bright, muted, neutral).
- **Lighting:** Self-lit.
- **Ambience:** Lively.
- **Materials:** Light, fire, sparkle.
- **Variants:** Many frames.
- **Motion:** A frame sequence.
- **Construction:** 8 picture(s).
- **Measured:** bright, muted, neutral, low contrast, strong highlights · brightness 83% · saturation 4% · contrast 16% · warm 0% / cool 0%
- **Palette (measured):** #d7d3d0 grey 100%

### Smoke puff frames 14

`14` · atlas · 8 parts · largest 128×128 · sheet `sheets/14.webp`

- **Role:** One step of a smoke puff sequence (the numbered pages make one long sequence, inference).
- **Subject:** A soft white-grey smoke ball, frame after frame.
- **Style:** Hand-painted VFX.
- **Rendering:** Pre-rendered frame sequences and glows, additive.
- **Colour:** Measured: #d7d3d0 (bright, muted, neutral).
- **Lighting:** Self-lit.
- **Ambience:** Lively.
- **Materials:** Light, fire, sparkle.
- **Variants:** Many frames.
- **Motion:** A frame sequence.
- **Construction:** 8 picture(s).
- **Measured:** bright, muted, neutral, low contrast, strong highlights · brightness 83% · saturation 4% · contrast 16% · warm 0% / cool 0%
- **Palette (measured):** #d7d3d0 grey 100%

### Smoke puff frames 15

`15` · atlas · 8 parts · largest 128×128 · sheet `sheets/15.webp`

- **Role:** One step of a smoke puff sequence (the numbered pages make one long sequence, inference).
- **Subject:** A soft white-grey smoke ball, frame after frame.
- **Style:** Hand-painted VFX.
- **Rendering:** Pre-rendered frame sequences and glows, additive.
- **Colour:** Measured: #d7d3d0 (bright, muted, neutral).
- **Lighting:** Self-lit.
- **Ambience:** Lively.
- **Materials:** Light, fire, sparkle.
- **Variants:** Many frames.
- **Motion:** A frame sequence.
- **Construction:** 8 picture(s).
- **Measured:** bright, muted, neutral, low contrast, strong highlights · brightness 83% · saturation 3% · contrast 16% · warm 0% / cool 0%
- **Palette (measured):** #d7d3d0 grey 100%

### Smoke puff frames 16

`16` · atlas · 8 parts · largest 128×128 · sheet `sheets/16.webp`

- **Role:** One step of a smoke puff sequence (the numbered pages make one long sequence, inference).
- **Subject:** A soft white-grey smoke ball, frame after frame.
- **Style:** Hand-painted VFX.
- **Rendering:** Pre-rendered frame sequences and glows, additive.
- **Colour:** Measured: #d8d4d1 (bright, muted, neutral).
- **Lighting:** Self-lit.
- **Ambience:** Lively.
- **Materials:** Light, fire, sparkle.
- **Variants:** Many frames.
- **Motion:** A frame sequence.
- **Construction:** 8 picture(s).
- **Measured:** bright, muted, neutral, low contrast, strong highlights · brightness 83% · saturation 3% · contrast 16% · warm 0% / cool 0%
- **Palette (measured):** #d8d4d1 grey 100%

### Smoke puff frames 17

`17` · atlas · 8 parts · largest 128×128 · sheet `sheets/17.webp`

- **Role:** One step of a smoke puff sequence (the numbered pages make one long sequence, inference).
- **Subject:** A soft white-grey smoke ball, frame after frame.
- **Style:** Hand-painted VFX.
- **Rendering:** Pre-rendered frame sequences and glows, additive.
- **Colour:** Measured: #d8d4d1 (bright, muted, neutral).
- **Lighting:** Self-lit.
- **Ambience:** Lively.
- **Materials:** Light, fire, sparkle.
- **Variants:** Many frames.
- **Motion:** A frame sequence.
- **Construction:** 8 picture(s).
- **Measured:** bright, muted, neutral, low contrast, strong highlights · brightness 83% · saturation 3% · contrast 16% · warm 0% / cool 0%
- **Palette (measured):** #d8d4d1 grey 100%

### Smoke puff frames 18

`18` · atlas · 8 parts · largest 128×128 · sheet `sheets/18.webp`

- **Role:** One step of a smoke puff sequence (the numbered pages make one long sequence, inference).
- **Subject:** A soft white-grey smoke ball, frame after frame.
- **Style:** Hand-painted VFX.
- **Rendering:** Pre-rendered frame sequences and glows, additive.
- **Colour:** Measured: #d8d4d1 (bright, muted, neutral).
- **Lighting:** Self-lit.
- **Ambience:** Lively.
- **Materials:** Light, fire, sparkle.
- **Variants:** Many frames.
- **Motion:** A frame sequence.
- **Construction:** 8 picture(s).
- **Measured:** bright, muted, neutral, low contrast, strong highlights · brightness 84% · saturation 3% · contrast 16% · warm 0% / cool 0%
- **Palette (measured):** #d8d4d1 grey 100%

### Smoke puff frames 19

`19` · atlas · 8 parts · largest 128×128 · sheet `sheets/19.webp`

- **Role:** One step of a smoke puff sequence (the numbered pages make one long sequence, inference).
- **Subject:** A soft white-grey smoke ball, frame after frame.
- **Style:** Hand-painted VFX.
- **Rendering:** Pre-rendered frame sequences and glows, additive.
- **Colour:** Measured: #d9d5d2 (bright, muted, neutral).
- **Lighting:** Self-lit.
- **Ambience:** Lively.
- **Materials:** Light, fire, sparkle.
- **Variants:** Many frames.
- **Motion:** A frame sequence.
- **Construction:** 8 picture(s).
- **Measured:** bright, muted, neutral, low contrast, strong highlights · brightness 84% · saturation 3% · contrast 16% · warm 0% / cool 0%
- **Palette (measured):** #d9d5d2 grey 100%

### Smoke puff frames 20

`20` · atlas · 8 parts · largest 128×128 · sheet `sheets/20.webp`

- **Role:** One step of a smoke puff sequence (the numbered pages make one long sequence, inference).
- **Subject:** A soft white-grey smoke ball, frame after frame.
- **Style:** Hand-painted VFX.
- **Rendering:** Pre-rendered frame sequences and glows, additive.
- **Colour:** Measured: #d9d5d2 (bright, muted, neutral).
- **Lighting:** Self-lit.
- **Ambience:** Lively.
- **Materials:** Light, fire, sparkle.
- **Variants:** Many frames.
- **Motion:** A frame sequence.
- **Construction:** 8 picture(s).
- **Measured:** bright, muted, neutral, low contrast, strong highlights · brightness 84% · saturation 3% · contrast 15% · warm 0% / cool 0%
- **Palette (measured):** #d9d5d2 grey 100%

### Smoke puff frames 21

`21` · atlas · 8 parts · largest 128×128 · sheet `sheets/21.webp`

- **Role:** One step of a smoke puff sequence (the numbered pages make one long sequence, inference).
- **Subject:** A soft white-grey smoke ball, frame after frame.
- **Style:** Hand-painted VFX.
- **Rendering:** Pre-rendered frame sequences and glows, additive.
- **Colour:** Measured: #dad6d3 (bright, muted, neutral).
- **Lighting:** Self-lit.
- **Ambience:** Lively.
- **Materials:** Light, fire, sparkle.
- **Variants:** Many frames.
- **Motion:** A frame sequence.
- **Construction:** 8 picture(s).
- **Measured:** bright, muted, neutral, low contrast, strong highlights · brightness 84% · saturation 3% · contrast 16% · warm 0% / cool 0%
- **Palette (measured):** #dad6d3 grey 100%

### Smoke puff frames 22

`22` · atlas · 8 parts · largest 128×128 · sheet `sheets/22.webp`

- **Role:** One step of a smoke puff sequence (the numbered pages make one long sequence, inference).
- **Subject:** A soft white-grey smoke ball, frame after frame.
- **Style:** Hand-painted VFX.
- **Rendering:** Pre-rendered frame sequences and glows, additive.
- **Colour:** Measured: #dad6d3 (bright, muted, neutral).
- **Lighting:** Self-lit.
- **Ambience:** Lively.
- **Materials:** Light, fire, sparkle.
- **Variants:** Many frames.
- **Motion:** A frame sequence.
- **Construction:** 8 picture(s).
- **Measured:** bright, muted, neutral, low contrast, strong highlights · brightness 84% · saturation 3% · contrast 16% · warm 0% / cool 0%
- **Palette (measured):** #dad6d3 grey 100%

### Smoke puff frames 23

`23` · atlas · 8 parts · largest 128×128 · sheet `sheets/23.webp`

- **Role:** One step of a smoke puff sequence (the numbered pages make one long sequence, inference).
- **Subject:** A soft white-grey smoke ball, frame after frame.
- **Style:** Hand-painted VFX.
- **Rendering:** Pre-rendered frame sequences and glows, additive.
- **Colour:** Measured: #dad6d4 (bright, muted, neutral).
- **Lighting:** Self-lit.
- **Ambience:** Lively.
- **Materials:** Light, fire, sparkle.
- **Variants:** Many frames.
- **Motion:** A frame sequence.
- **Construction:** 8 picture(s).
- **Measured:** bright, muted, neutral, low contrast, strong highlights · brightness 84% · saturation 3% · contrast 16% · warm 0% / cool 0%
- **Palette (measured):** #dad6d4 grey 100%

### Smoke puff frames 24

`24` · atlas · 8 parts · largest 128×128 · sheet `sheets/24.webp`

- **Role:** One step of a smoke puff sequence (the numbered pages make one long sequence, inference).
- **Subject:** A soft white-grey smoke ball, frame after frame.
- **Style:** Hand-painted VFX.
- **Rendering:** Pre-rendered frame sequences and glows, additive.
- **Colour:** Measured: #dbd7d4 (bright, muted, neutral).
- **Lighting:** Self-lit.
- **Ambience:** Lively.
- **Materials:** Light, fire, sparkle.
- **Variants:** Many frames.
- **Motion:** A frame sequence.
- **Construction:** 8 picture(s).
- **Measured:** bright, muted, neutral, low contrast, strong highlights · brightness 84% · saturation 3% · contrast 17% · warm 0% / cool 0%
- **Palette (measured):** #dbd7d4 grey 100%

### Smoke puff frames 25

`25` · atlas · 8 parts · largest 128×128 · sheet `sheets/25.webp`

- **Role:** One step of a smoke puff sequence (the numbered pages make one long sequence, inference).
- **Subject:** A soft white-grey smoke ball, frame after frame.
- **Style:** Hand-painted VFX.
- **Rendering:** Pre-rendered frame sequences and glows, additive.
- **Colour:** Measured: #dbd7d4 (bright, muted, neutral).
- **Lighting:** Self-lit.
- **Ambience:** Lively.
- **Materials:** Light, fire, sparkle.
- **Variants:** Many frames.
- **Motion:** A frame sequence.
- **Construction:** 8 picture(s).
- **Measured:** bright, muted, neutral, low contrast, strong highlights · brightness 84% · saturation 3% · contrast 17% · warm 0% / cool 0%
- **Palette (measured):** #dbd7d4 grey 100%

### Smoke puff frames 26

`26` · atlas · 8 parts · largest 128×128 · sheet `sheets/26.webp`

- **Role:** One step of a smoke puff sequence (the numbered pages make one long sequence, inference).
- **Subject:** A soft white-grey smoke ball, frame after frame.
- **Style:** Hand-painted VFX.
- **Rendering:** Pre-rendered frame sequences and glows, additive.
- **Colour:** Measured: #dbd7d5 (bright, muted, neutral).
- **Lighting:** Self-lit.
- **Ambience:** Lively.
- **Materials:** Light, fire, sparkle.
- **Variants:** Many frames.
- **Motion:** A frame sequence.
- **Construction:** 8 picture(s).
- **Measured:** bright, muted, neutral, low contrast, strong highlights · brightness 85% · saturation 3% · contrast 17% · warm 0% / cool 0%
- **Palette (measured):** #dbd7d5 grey 100%

### Smoke puff frames 27

`27` · atlas · 8 parts · largest 128×128 · sheet `sheets/27.webp`

- **Role:** One step of a smoke puff sequence (the numbered pages make one long sequence, inference).
- **Subject:** A soft white-grey smoke ball, frame after frame.
- **Style:** Hand-painted VFX.
- **Rendering:** Pre-rendered frame sequences and glows, additive.
- **Colour:** Measured: #dbd7d4 (bright, muted, neutral).
- **Lighting:** Self-lit.
- **Ambience:** Lively.
- **Materials:** Light, fire, sparkle.
- **Variants:** Many frames.
- **Motion:** A frame sequence.
- **Construction:** 8 picture(s).
- **Measured:** bright, muted, neutral, low contrast, strong highlights · brightness 85% · saturation 3% · contrast 18% · warm 0% / cool 0%
- **Palette (measured):** #dbd7d4 grey 100%

### Smoke puff frames 28

`28` · atlas · 8 parts · largest 128×128 · sheet `sheets/28.webp`

- **Role:** One step of a smoke puff sequence (the numbered pages make one long sequence, inference).
- **Subject:** A soft white-grey smoke ball, frame after frame.
- **Style:** Hand-painted VFX.
- **Rendering:** Pre-rendered frame sequences and glows, additive.
- **Colour:** Measured: #dbd7d4 (bright, muted, neutral).
- **Lighting:** Self-lit.
- **Ambience:** Lively.
- **Materials:** Light, fire, sparkle.
- **Variants:** Many frames.
- **Motion:** A frame sequence.
- **Construction:** 8 picture(s).
- **Measured:** bright, muted, neutral, low contrast, strong highlights · brightness 84% · saturation 3% · contrast 18% · warm 0% / cool 0%
- **Palette (measured):** #dbd7d4 grey 100%

### Smoke puff frames 29

`29` · atlas · 8 parts · largest 128×128 · sheet `sheets/29.webp`

- **Role:** One step of a smoke puff sequence (the numbered pages make one long sequence, inference).
- **Subject:** A soft white-grey smoke ball, frame after frame.
- **Style:** Hand-painted VFX.
- **Rendering:** Pre-rendered frame sequences and glows, additive.
- **Colour:** Measured: #dbd7d4 (bright, muted, neutral).
- **Lighting:** Self-lit.
- **Ambience:** Lively.
- **Materials:** Light, fire, sparkle.
- **Variants:** Many frames.
- **Motion:** A frame sequence.
- **Construction:** 8 picture(s).
- **Measured:** bright, muted, neutral, low contrast, strong highlights · brightness 84% · saturation 3% · contrast 18% · warm 0% / cool 0%
- **Palette (measured):** #dbd7d4 grey 100%

### Fire frames 30

`30` · atlas · 5 parts · largest 356×313 · sheet `sheets/30.webp`

- **Role:** One step of a flame sequence.
- **Subject:** A small orange flame burst.
- **Style:** Hand-painted VFX.
- **Rendering:** Pre-rendered frame sequences and glows, additive.
- **Colour:** Measured: #fd5401 (mid-tone, vivid, warm).
- **Lighting:** Self-lit.
- **Ambience:** Lively.
- **Materials:** Light, fire, sparkle.
- **Variants:** Five frames.
- **Motion:** A frame sequence.
- **Construction:** 5 picture(s).
- **Measured:** mid-tone, vivid, warm, low contrast, glow or soft effect · brightness 45% · saturation 100% · contrast 15% · warm 100% / cool 0%
- **Palette (measured):** #fd5401 orange 100%

### Fire frames 31

`31` · atlas · 5 parts · largest 356×313 · sheet `sheets/31.webp`

- **Role:** One step of a flame sequence.
- **Subject:** A small orange flame burst.
- **Style:** Hand-painted VFX.
- **Rendering:** Pre-rendered frame sequences and glows, additive.
- **Colour:** Measured: #fd4f01 (mid-tone, vivid, warm).
- **Lighting:** Self-lit.
- **Ambience:** Lively.
- **Materials:** Light, fire, sparkle.
- **Variants:** Five frames.
- **Motion:** A frame sequence.
- **Construction:** 5 picture(s).
- **Measured:** mid-tone, vivid, warm, low contrast, glow or soft effect · brightness 43% · saturation 100% · contrast 14% · warm 100% / cool 0%
- **Palette (measured):** #fd4f01 orange 98%

### Fire frames 32

`32` · atlas · 6 parts · largest 28×100 · sheet `sheets/32.webp`

- **Role:** One step of a flame sequence.
- **Subject:** A small orange flame burst.
- **Style:** Hand-painted VFX.
- **Rendering:** Pre-rendered frame sequences and glows, additive.
- **Colour:** Not measurable.
- **Lighting:** Self-lit.
- **Ambience:** Lively.
- **Materials:** Light, fire, sparkle.
- **Variants:** Five frames.
- **Motion:** A frame sequence.
- **Construction:** 6 picture(s).

### Fire frames 33

`33` · atlas · 5 parts · largest 356×313 · sheet `sheets/33.webp`

- **Role:** One step of a flame sequence.
- **Subject:** A small orange flame burst.
- **Style:** Hand-painted VFX.
- **Rendering:** Pre-rendered frame sequences and glows, additive.
- **Colour:** Measured: #fe5201 (mid-tone, vivid, warm).
- **Lighting:** Self-lit.
- **Ambience:** Lively.
- **Materials:** Light, fire, sparkle.
- **Variants:** Five frames.
- **Motion:** A frame sequence.
- **Construction:** 5 picture(s).
- **Measured:** mid-tone, vivid, warm, low contrast, glow or soft effect · brightness 44% · saturation 100% · contrast 14% · warm 100% / cool 0%
- **Palette (measured):** #fe5201 orange 98%

### Fire frames 34

`34` · atlas · 5 parts · largest 356×313 · sheet `sheets/34.webp`

- **Role:** One step of a flame sequence.
- **Subject:** A small orange flame burst.
- **Style:** Hand-painted VFX.
- **Rendering:** Pre-rendered frame sequences and glows, additive.
- **Colour:** Measured: #fe5401, #fe8c02 (mid-tone, vivid, warm).
- **Lighting:** Self-lit.
- **Ambience:** Lively.
- **Materials:** Light, fire, sparkle.
- **Variants:** Five frames.
- **Motion:** A frame sequence.
- **Construction:** 5 picture(s).
- **Measured:** mid-tone, vivid, warm, low contrast, glow or soft effect · brightness 45% · saturation 100% · contrast 15% · warm 100% / cool 0%
- **Palette (measured):** #fe5401 orange 98%, #fe8c02 orange 2%

### Fire streak 35

`35` · atlas · 1 parts · largest 326×275 · sheet `sheets/35.webp`

- **Role:** One frame of a fire streak, shrinking frame by frame.
- **Subject:** An orange-yellow comet streak.
- **Style:** Hand-painted VFX.
- **Rendering:** Pre-rendered frame sequences and glows, additive.
- **Colour:** Measured: #fd2e0c, #fef275, #fa7920 (mid-tone, vivid, warm).
- **Lighting:** Self-lit.
- **Ambience:** Lively.
- **Materials:** Light, fire, sparkle.
- **Variants:** One.
- **Motion:** None of its own.
- **Construction:** 1 picture(s).
- **Measured:** mid-tone, vivid, warm, high contrast, glow or soft effect, strong highlights · brightness 50% · saturation 86% · contrast 63% · warm 100% / cool 0% · brighter towards: right (1)
- **Palette (measured):** #fd2e0c red 63%, #fef275 gold 16%, #fa7920 orange 12%, #fcb539 orange 9%

### Fire streak 36

`36` · atlas · 1 parts · largest 326×275 · sheet `sheets/36.webp`

- **Role:** One frame of a fire streak, shrinking frame by frame.
- **Subject:** An orange-yellow comet streak.
- **Style:** Hand-painted VFX.
- **Rendering:** Pre-rendered frame sequences and glows, additive.
- **Colour:** Measured: #fd2908, #fee95c, #f97a21 (mid-tone, vivid, warm).
- **Lighting:** Self-lit.
- **Ambience:** Lively.
- **Materials:** Light, fire, sparkle.
- **Variants:** One.
- **Motion:** None of its own.
- **Construction:** 1 picture(s).
- **Measured:** mid-tone, vivid, warm, high contrast, glow or soft effect · brightness 46% · saturation 90% · contrast 61% · warm 100% / cool 0% · brighter towards: right (1)
- **Palette (measured):** #fd2908 red 68%, #fee95c gold 13%, #f97a21 orange 11%, #fcae41 orange 7%

### Fire streak 37

`37` · atlas · 1 parts · largest 326×275 · sheet `sheets/37.webp`

- **Role:** One frame of a fire streak, shrinking frame by frame.
- **Subject:** An orange-yellow comet streak.
- **Style:** Hand-painted VFX.
- **Rendering:** Pre-rendered frame sequences and glows, additive.
- **Colour:** Measured: #fd2706, #fdc14f, #f87928 (mid-tone, vivid, warm).
- **Lighting:** Self-lit.
- **Ambience:** Lively.
- **Materials:** Light, fire, sparkle.
- **Variants:** One.
- **Motion:** None of its own.
- **Construction:** 1 picture(s).
- **Measured:** mid-tone, vivid, warm, medium contrast, glow or soft effect · brightness 43% · saturation 91% · contrast 51% · warm 100% / cool 0%
- **Palette (measured):** #fd2706 red 71%, #fdc14f orange 19%, #f87928 orange 9%

### Fire streak 38

`38` · atlas · 1 parts · largest 326×275 · sheet `sheets/38.webp`

- **Role:** One frame of a fire streak, shrinking frame by frame.
- **Subject:** An orange-yellow comet streak.
- **Style:** Hand-painted VFX.
- **Rendering:** Pre-rendered frame sequences and glows, additive.
- **Colour:** Measured: #fd2304, #fda950, #f77228 (mid-tone, vivid, warm).
- **Lighting:** Self-lit.
- **Ambience:** Lively.
- **Materials:** Light, fire, sparkle.
- **Variants:** One.
- **Motion:** None of its own.
- **Construction:** 1 picture(s).
- **Measured:** mid-tone, vivid, warm, medium contrast, glow or soft effect · brightness 41% · saturation 91% · contrast 43% · warm 100% / cool 0%
- **Palette (measured):** #fd2304 red 71%, #fda950 orange 19%, #f77228 orange 10%

### Fire streak 39

`39` · atlas · 1 parts · largest 326×275 · sheet `sheets/39.webp`

- **Role:** One frame of a fire streak, shrinking frame by frame.
- **Subject:** An orange-yellow comet streak.
- **Style:** Hand-painted VFX.
- **Rendering:** Pre-rendered frame sequences and glows, additive.
- **Colour:** Measured: #fc2104, #fb9a4c, #f4692b (mid-tone, vivid, warm).
- **Lighting:** Self-lit.
- **Ambience:** Lively.
- **Materials:** Light, fire, sparkle.
- **Variants:** One.
- **Motion:** None of its own.
- **Construction:** 1 picture(s).
- **Measured:** mid-tone, vivid, warm, medium contrast, glow or soft effect · brightness 39% · saturation 91% · contrast 40% · warm 100% / cool 0%
- **Palette (measured):** #fc2104 red 71%, #fb9a4c orange 19%, #f4692b orange 8%, #bb3512 red 2%

### Fire streak 40

`40` · atlas · 1 parts · largest 326×275 · sheet `sheets/40.webp`

- **Role:** One frame of a fire streak, shrinking frame by frame.
- **Subject:** An orange-yellow comet streak.
- **Style:** Hand-painted VFX.
- **Rendering:** Pre-rendered frame sequences and glows, additive.
- **Colour:** Measured: #fb2305, #f98842, #d05521 (mid-tone, vivid, warm).
- **Lighting:** Self-lit.
- **Ambience:** Lively.
- **Materials:** Light, fire, sparkle.
- **Variants:** One.
- **Motion:** None of its own.
- **Construction:** 1 picture(s).
- **Measured:** mid-tone, vivid, warm, medium contrast, glow or soft effect · brightness 39% · saturation 91% · contrast 37% · warm 100% / cool 0%
- **Palette (measured):** #fb2305 red 69%, #f98842 orange 26%, #d05521 orange 4%

### Fire streak 41

`41` · atlas · 1 parts · largest 326×275 · sheet `sheets/41.webp`

- **Role:** One frame of a fire streak, shrinking frame by frame.
- **Subject:** An orange-yellow comet streak.
- **Style:** Hand-painted VFX.
- **Rendering:** Pre-rendered frame sequences and glows, additive.
- **Colour:** Measured: #ce8541, #f74b04, #a54c16 (mid-tone, vivid, warm).
- **Lighting:** Self-lit.
- **Ambience:** Lively.
- **Materials:** Light, fire, sparkle.
- **Variants:** One.
- **Motion:** None of its own.
- **Construction:** 1 picture(s).
- **Measured:** mid-tone, vivid, warm, low contrast, glow or soft effect · brightness 45% · saturation 83% · contrast 23% · warm 100% / cool 0%
- **Palette (measured):** #ce8541 orange 36%, #f74b04 orange 29%, #a54c16 brown 25%, #7b4515 brown 6%, #a36b33 orange 2%

### Fire streak 42

`42` · atlas · 1 parts · largest 326×275 · sheet `sheets/42.webp`

- **Role:** One frame of a fire streak, shrinking frame by frame.
- **Subject:** An orange-yellow comet streak.
- **Style:** Hand-painted VFX.
- **Rendering:** Pre-rendered frame sequences and glows, additive.
- **Colour:** Measured: #ae7137, #86370e, #f94203 (mid-tone, vivid, warm).
- **Lighting:** Self-lit.
- **Ambience:** Lively.
- **Materials:** Light, fire, sparkle.
- **Variants:** One.
- **Motion:** None of its own.
- **Construction:** 1 picture(s).
- **Measured:** mid-tone, vivid, warm, low contrast, glow or soft effect · brightness 41% · saturation 81% · contrast 20% · warm 100% / cool 0%
- **Palette (measured):** #ae7137 orange 50%, #86370e brown 26%, #f94203 orange 19%, #ba3510 red 2%, #ff7f00 orange 2%

### Orb top flare

`collect_back_fire_top_fx` · atlas · 1 parts · largest 256×205 · sheet `sheets/collect_back_fire_top_fx.webp`

- **Role:** A flare over the orb.
- **Subject:** A thin blue light streak.
- **Style:** Hand-painted VFX.
- **Rendering:** Pre-rendered frame sequences and glows, additive.
- **Colour:** Measured: #127afd, #37b6fb, #7ee4fb (mid-tone, vivid, cool).
- **Lighting:** Self-lit.
- **Ambience:** Lively.
- **Materials:** Light, fire, sparkle.
- **Variants:** One.
- **Motion:** None of its own.
- **Construction:** 1 picture(s).
- **Measured:** mid-tone, vivid, cool, medium contrast, glow or soft effect · brightness 52% · saturation 84% · contrast 45% · warm 0% / cool 100%
- **Palette (measured):** #127afd blue 65%, #37b6fb blue 23%, #7ee4fb cyan 9%, #ccfeff light cyan 2%

### Reel glow

`spinification_glow_fx` · atlas · 1 parts · largest 173×468 · sheet `sheets/spinification_glow_fx.webp`

- **Role:** The glow of a lit reel.
- **Subject:** A tall cyan glowing frame.
- **Style:** Hand-painted VFX.
- **Rendering:** Pre-rendered frame sequences and glows, additive.
- **Colour:** Measured: #1888fd, #1ec4fc, #b8eefc (mid-tone, vivid, cool).
- **Lighting:** Self-lit.
- **Ambience:** Lively.
- **Materials:** Light, fire, sparkle.
- **Variants:** One.
- **Motion:** None of its own.
- **Construction:** 1 picture(s).
- **Measured:** mid-tone, vivid, cool, medium contrast, glow or soft effect · brightness 53% · saturation 83% · contrast 48% · warm 0% / cool 100%
- **Palette (measured):** #1888fd blue 77%, #1ec4fc cyan 10%, #b8eefc light cyan 9%, #68aceb blue 3%

### Back light (bonus)

`back_light_bonus` · atlas · 1 parts · largest 278×287 · sheet `sheets/back_light_bonus.webp`

- **Role:** Glow under a cell in the bonus.
- **Subject:** A blue glow.
- **Style:** Hand-painted VFX.
- **Rendering:** Pre-rendered frame sequences and glows, additive.
- **Colour:** Measured: #1b7dfe (mid-tone, vivid, cool).
- **Lighting:** Self-lit.
- **Ambience:** Lively.
- **Materials:** Light, fire, sparkle.
- **Variants:** One.
- **Motion:** None of its own.
- **Construction:** 1 picture(s).
- **Notes:** Read on Coin Strike XXL's own sheet; the same design as in Coin Strike (compared by eye).
- **Measured:** mid-tone, vivid, cool, low contrast, glow or soft effect · brightness 45% · saturation 89% · contrast 2% · warm 0% / cool 100%
- **Palette (measured):** #1b7dfe blue 100%

### Back light (base)

`back_light_main` · atlas · 1 parts · largest 278×287 · sheet `sheets/back_light_main.webp`

- **Role:** Glow under a cell in the base game.
- **Subject:** A cyan glow.
- **Style:** Hand-painted VFX.
- **Rendering:** Pre-rendered frame sequences and glows, additive.
- **Colour:** Measured: #52eefe (bright, vivid, cool).
- **Lighting:** Self-lit.
- **Ambience:** Lively.
- **Materials:** Light, fire, sparkle.
- **Variants:** One.
- **Motion:** None of its own.
- **Construction:** 1 picture(s).
- **Notes:** Read on Coin Strike XXL's own sheet; the same design as in Coin Strike (compared by eye).
- **Measured:** bright, vivid, cool, low contrast, glow or soft effect · brightness 81% · saturation 68% · contrast 3% · warm 0% / cool 100%
- **Palette (measured):** #52eefe cyan 100%

### Reel light

`light` · atlas · 1 parts · largest 292×176 · sheet `sheets/light.webp`

- **Role:** A light band on a reel.
- **Subject:** A blue gradient strip.
- **Style:** Hand-painted VFX.
- **Rendering:** Pre-rendered frame sequences and glows, additive.
- **Colour:** Measured: #0565fb (mid-tone, vivid, cool).
- **Lighting:** Self-lit.
- **Ambience:** Lively.
- **Materials:** Light, fire, sparkle.
- **Variants:** One.
- **Motion:** None of its own.
- **Construction:** 1 picture(s).
- **Notes:** Read on Coin Strike XXL's own sheet; the same design as in Coin Strike (compared by eye).
- **Measured:** mid-tone, vivid, cool, low contrast, glow or soft effect · brightness 36% · saturation 98% · contrast 3% · warm 0% / cool 100%
- **Palette (measured):** #0565fb blue 100%

### Centre points

`center` · atlas · 2 parts · largest 20×20 · sheet `sheets/center.webp`

- **Role:** Technical anchor pieces.
- **Subject:** Tiny white dots.
- **Style:** None (technical piece).
- **Rendering:** Flat.
- **Colour:** Measured: #fdfdfd, #000000, #7b7b7b (bright, muted, neutral).
- **Lighting:** None.
- **Ambience:** Neutral.
- **Materials:** None.
- **Variants:** One.
- **Motion:** None of its own.
- **Construction:** 2 picture(s).
- **Notes:** Read on Coin Strike XXL's own sheet; the same design as in Coin Strike (compared by eye).
- **Measured:** bright, muted, neutral, low contrast, glow or soft effect, strong highlights · brightness 81% · saturation 0% · contrast 17% · warm 0% / cool 0%
- **Palette (measured):** #fdfdfd white 76%, #000000 black 15%, #7b7b7b grey 3%, #d5d5d5 grey 3%, #ababab grey 2%


## Game interface

Buttons, counters and panels drawn for this game.

### Respin counter

`respin_panel` · skeleton · 115 parts · largest 481×184 · sheet `sheets/respin_panel.webp`

- **Role:** The Hold and Win respins-left panel.
- **Subject:** A blue glass bar in a gold frame with digits 1–3 and lightning sparks.
- **Style:** Clean bevelled casino game interface.
- **Rendering:** Painted bevel and lettering.
- **Colour:** Measured: #faa313, #0e006b, #fcd062 (mid-tone, vivid, warm and cool mixed).
- **Lighting:** Rim glow.
- **Ambience:** Functional.
- **Materials:** Lacquer, gold.
- **Variants:** States per respin count (1, 2, 3).
- **Motion:** Start, static and end animations for each count (motion sheet).
- **Construction:** Spine 3.7.94 rig, 20 bones, over 115 pictures.
- **Notes:** Read on Coin Strike XXL's own sheet; the same design as in Coin Strike (compared by eye).
- **Skeleton (from the file):** Spine 3.7.94 · 20 bones · 26 slots · animations: 1_end (0.5 s), 1_start (1.0 s), 1_static (0.33 s), 2_end (0.5 s), 2_start (1.0 s), 2_static (0.33 s), 3_end (0.5 s), 3_start (1.0 s), 3_static (0.33 s), end (0.5 s), start (0.5 s)
- **Measured:** mid-tone, vivid, warm and cool mixed, low contrast, glow or soft effect · brightness 59% · saturation 82% · contrast 25% · warm 60% / cool 39% · brighter towards: top (1)
- **Palette (measured):** #faa313 orange 40%, #0e006b dark blue 15%, #fcd062 orange 14%, #037cfb blue 10%, #4ac2fb cyan 8%, #fff39f light gold 4%

### GRAND jackpot plate

`grand` · skeleton · 76 parts · largest 640×256 · sheet `sheets/grand.webp`

- **Role:** The top jackpot meter, first of the plates stacked left of the board (game screen 02-base).
- **Subject:** GRAND in gold on a red lacquered plate with a silver frame.
- **Style:** Clean bevelled casino game interface.
- **Rendering:** Painted bevel and lettering.
- **Colour:** Measured: #065ed4, #fc9907, #498df0 (mid-tone, vivid, warm and cool mixed).
- **Lighting:** Rim glow.
- **Ambience:** Functional.
- **Materials:** Lacquer, gold.
- **Variants:** Idle and win.
- **Motion:** Idle and win animations: a flare runs across the plate on a win.
- **Construction:** Spine 3.7.94 rig, 11 bones, over 76 pictures.
- **Notes:** Read on Coin Strike XXL's own sheet; the same design as in Coin Strike (compared by eye).
- **Skeleton (from the file):** Spine 3.7.94 · 11 bones · 17 slots · animations: hit_feature (0.67 s), idle (10.0 s), win (1.0 s), win_feature (1.5 s)
- **Measured:** mid-tone, vivid, warm and cool mixed, medium contrast, glow or soft effect, strong highlights · brightness 56% · saturation 71% · contrast 53% · warm 39% / cool 60% · brighter towards: top (1), bottom (1)
- **Palette (measured):** #065ed4 blue 21%, #fc9907 orange 16%, #498df0 blue 16%, #d2e6fc light blue 16%, #a20302 red 10%, #88b9f7 blue 8%

### GRAND jackpot plate (landscape)

`grand_ls` · skeleton · 75 parts · largest 640×256 · sheet `sheets/grand_ls.webp`

- **Role:** The top jackpot meter, first of the plates stacked left of the board (game screen 02-base).
- **Subject:** GRAND in gold on a red lacquered plate with a silver frame.
- **Style:** Clean bevelled casino game interface.
- **Rendering:** Painted bevel and lettering.
- **Colour:** Measured: #065ed4, #fc9907, #498df0 (mid-tone, vivid, warm and cool mixed).
- **Lighting:** Rim glow.
- **Ambience:** Functional.
- **Materials:** Lacquer, gold.
- **Variants:** Idle and win.
- **Motion:** Idle and win animations: a flare runs across the plate on a win.
- **Construction:** Spine 3.7.94 rig, 13 bones, over 75 pictures.
- **Notes:** The landscape version of the GRAND plate; the same parts laid out for the wide screen (inference from the _ls name). Read on Coin Strike XXL's own sheet; the same design as in the grand plate (compared by eye).
- **Skeleton (from the file):** Spine 3.7.94 · 13 bones · 17 slots · animations: hit_feature (0.67 s), idle (10.0 s), win (1.0 s), win_feature (1.5 s)
- **Measured:** mid-tone, vivid, warm and cool mixed, medium contrast, glow or soft effect, strong highlights · brightness 54% · saturation 72% · contrast 53% · warm 44% / cool 56% · brighter towards: bottom (1)
- **Palette (measured):** #065ed4 blue 20%, #fc9907 orange 16%, #498df0 blue 15%, #d1e6fc light blue 15%, #a40202 red 14%, #87b9f7 blue 7%

### MAJOR jackpot plate

`major` · skeleton · 76 parts · largest 640×256 · sheet `sheets/major.webp`

- **Role:** Second jackpot meter.
- **Subject:** MAJOR in gold on a green plate.
- **Style:** Clean bevelled casino game interface.
- **Rendering:** Painted bevel and lettering.
- **Colour:** Measured: #065ed4, #fc9907, #498df0 (mid-tone, vivid, warm and cool mixed).
- **Lighting:** Rim glow.
- **Ambience:** Functional.
- **Materials:** Lacquer, gold.
- **Variants:** Idle and win.
- **Motion:** Idle and win.
- **Construction:** Spine 3.7.94 rig, 12 bones, over 76 pictures.
- **Notes:** Read on Coin Strike XXL's own sheet; the same design as in Coin Strike (compared by eye).
- **Skeleton (from the file):** Spine 3.7.94 · 12 bones · 17 slots · animations: hit_feature (0.67 s), idle (10.0 s), win (1.0 s), win_feature (1.5 s)
- **Measured:** mid-tone, vivid, warm and cool mixed, medium contrast, glow or soft effect, strong highlights · brightness 58% · saturation 71% · contrast 52% · warm 28% / cool 66% · brighter towards: top (1)
- **Palette (measured):** #065ed4 blue 21%, #fc9907 orange 16%, #498df0 blue 16%, #d0e6fd light blue 15%, #0c6f03 dark green 10%, #87b9f7 blue 8%

### MAJOR jackpot plate (landscape)

`major_ls` · skeleton · 76 parts · largest 640×256 · sheet `sheets/major_ls.webp`

- **Role:** Second jackpot meter.
- **Subject:** MAJOR in gold on a green plate.
- **Style:** Clean bevelled casino game interface.
- **Rendering:** Painted bevel and lettering.
- **Colour:** Measured: #065ed4, #0b7003, #fc9907 (mid-tone, vivid, warm and cool mixed).
- **Lighting:** Rim glow.
- **Ambience:** Functional.
- **Materials:** Lacquer, gold.
- **Variants:** Idle and win.
- **Motion:** Idle and win.
- **Construction:** Spine 3.7.94 rig, 14 bones, over 76 pictures.
- **Notes:** The landscape version of the MAJOR plate; the same parts laid out for the wide screen (inference from the _ls name). Read on Coin Strike XXL's own sheet; the same design as in the major plate (compared by eye).
- **Skeleton (from the file):** Spine 3.7.94 · 14 bones · 18 slots · animations: hit_feature (0.67 s), idle (10.0 s), win (1.0 s), win_feature (1.5 s)
- **Measured:** mid-tone, vivid, warm and cool mixed, medium contrast, glow or soft effect, strong highlights · brightness 56% · saturation 72% · contrast 51% · warm 25% / cool 65% · brighter towards: top (3)
- **Palette (measured):** #065ed4 blue 19%, #0b7003 dark green 17%, #fc9907 orange 15%, #498df0 blue 15%, #d1e6fc light blue 14%, #87b9f7 blue 7%

### MINI jackpot plate

`mini` · skeleton · 72 parts · largest 640×256 · sheet `sheets/mini.webp`

- **Role:** Smallest jackpot meter.
- **Subject:** MINI in gold on a violet plate.
- **Style:** Clean bevelled casino game interface.
- **Rendering:** Painted bevel and lettering.
- **Colour:** Measured: #065ed4, #498df0, #fd9906 (mid-tone, vivid, cool).
- **Lighting:** Rim glow.
- **Ambience:** Functional.
- **Materials:** Lacquer, gold.
- **Variants:** Idle and win.
- **Motion:** Idle and win.
- **Construction:** Spine 3.7.94 rig, 12 bones, over 72 pictures.
- **Notes:** Read on Coin Strike XXL's own sheet; the same design as in Coin Strike (compared by eye).
- **Skeleton (from the file):** Spine 3.7.94 · 12 bones · 15 slots · animations: hit_feature (0.67 s), idle (10.0 s), win (1.0 s), win_feature (1.5 s)
- **Measured:** mid-tone, vivid, cool, medium contrast, glow or soft effect, strong highlights · brightness 59% · saturation 69% · contrast 52% · warm 28% / cool 72% · brighter towards: top (1)
- **Palette (measured):** #065ed4 blue 22%, #498df0 blue 17%, #fd9906 orange 17%, #d1e6fc light blue 17%, #87b9f7 blue 9%, #fde785 light gold 7%

### MINI jackpot plate (landscape)

`mini_ls` · skeleton · 71 parts · largest 640×256 · sheet `sheets/mini_ls.webp`

- **Role:** Smallest jackpot meter.
- **Subject:** MINI in gold on a violet plate.
- **Style:** Clean bevelled casino game interface.
- **Rendering:** Painted bevel and lettering.
- **Colour:** Measured: #065ed4, #b9d8fb, #498df0 (mid-tone, vivid, cool).
- **Lighting:** Rim glow.
- **Ambience:** Functional.
- **Materials:** Lacquer, gold.
- **Variants:** Idle and win.
- **Motion:** Idle and win.
- **Construction:** Spine 3.7.94 rig, 12 bones, over 71 pictures.
- **Notes:** The landscape version of the MINI plate; the same parts laid out for the wide screen (inference from the _ls name). Read on Coin Strike XXL's own sheet; the same design as in the mini plate (compared by eye).
- **Skeleton (from the file):** Spine 3.7.94 · 12 bones · 15 slots · animations: hit_feature (0.67 s), idle (10.0 s), win (1.0 s), win_feature (1.5 s)
- **Measured:** mid-tone, vivid, cool, medium contrast, glow or soft effect, strong highlights · brightness 58% · saturation 70% · contrast 52% · warm 28% / cool 72% · brighter towards: top (2)
- **Palette (measured):** #065ed4 blue 22%, #b9d8fb light blue 19%, #498df0 blue 17%, #fd9906 orange 17%, #8302b6 purple 7%, #fde785 light gold 7%

### MINOR jackpot plate

`minor` · skeleton · 72 parts · largest 640×256 · sheet `sheets/minor.webp`

- **Role:** Third jackpot meter.
- **Subject:** MINOR in gold on a blue plate.
- **Style:** Clean bevelled casino game interface.
- **Rendering:** Painted bevel and lettering.
- **Colour:** Measured: #0957d3, #498df0, #fd9906 (mid-tone, vivid, cool).
- **Lighting:** Rim glow.
- **Ambience:** Functional.
- **Materials:** Lacquer, gold.
- **Variants:** Idle and win.
- **Motion:** Idle and win.
- **Construction:** Spine 3.7.94 rig, 12 bones, over 72 pictures.
- **Notes:** Read on Coin Strike XXL's own sheet; the same design as in Coin Strike (compared by eye).
- **Skeleton (from the file):** Spine 3.7.94 · 12 bones · 15 slots · animations: hit_feature (0.67 s), idle (8.8 s), win (1.0 s), win_feature (1.5 s)
- **Measured:** mid-tone, vivid, cool, medium contrast, glow or soft effect, strong highlights · brightness 59% · saturation 69% · contrast 52% · warm 28% / cool 72% · brighter towards: top (1), bottom (1)
- **Palette (measured):** #0957d3 blue 28%, #498df0 blue 17%, #fd9906 orange 17%, #d1e6fc light blue 17%, #88b9f6 blue 8%, #fde785 light gold 7%

### MINOR jackpot plate (landscape)

`minor_ls` · skeleton · 71 parts · largest 640×256 · sheet `sheets/minor_ls.webp`

- **Role:** Third jackpot meter.
- **Subject:** MINOR in gold on a blue plate.
- **Style:** Clean bevelled casino game interface.
- **Rendering:** Painted bevel and lettering.
- **Colour:** Measured: #0b55d2, #fd9906, #498df0 (mid-tone, vivid, cool).
- **Lighting:** Rim glow.
- **Ambience:** Functional.
- **Materials:** Lacquer, gold.
- **Variants:** Idle and win.
- **Motion:** Idle and win.
- **Construction:** Spine 3.7.94 rig, 12 bones, over 71 pictures.
- **Notes:** The landscape version of the MINOR plate; the same parts laid out for the wide screen (inference from the _ls name). Read on Coin Strike XXL's own sheet; the same design as in the minor plate (compared by eye).
- **Skeleton (from the file):** Spine 3.7.94 · 12 bones · 15 slots · animations: hit_feature (0.67 s), idle (8.8 s), win (1.0 s), win_feature (1.5 s)
- **Measured:** mid-tone, vivid, cool, medium contrast, glow or soft effect, strong highlights · brightness 58% · saturation 69% · contrast 52% · warm 28% / cool 72% · brighter towards: top (2), bottom (1)
- **Palette (measured):** #0b55d2 blue 30%, #fd9906 orange 17%, #498df0 blue 17%, #d1e6fc light blue 16%, #87b9f7 blue 8%, #feee93 light gold 6%

### Bet control panel

`bet_controll` · skeleton · 35 parts · largest 749×135 · sheet `sheets/bet_controll.webp`

- **Role:** The game's own bet panel (inference from its name).
- **Subject:** A dark blue glass bar with a square frame.
- **Style:** Clean bevelled casino game interface.
- **Rendering:** Painted bevel and lettering.
- **Colour:** Measured: #0b1d3b, #0003fa, #010ca4 (dark, vivid, cool).
- **Lighting:** Rim glow.
- **Ambience:** Functional.
- **Materials:** Lacquer, gold.
- **Variants:** One.
- **Motion:** None of its own.
- **Construction:** Spine 3.7.94 rig, 7 bones, over 35 pictures.
- **Skeleton (from the file):** Spine 3.7.94 · 7 bones · 6 slots · animations: attentions (5.0 s), idle (2.0 s)
- **Measured:** dark, vivid, cool, low contrast, glow or soft effect · brightness 11% · saturation 90% · contrast 10% · warm 0% / cool 100% · brighter towards: right (1)
- **Palette (measured):** #0b1d3b dark blue 50%, #0003fa blue 37%, #010ca4 blue 6%, #165df2 blue 4%, #334564 dark blue 2%

### Buy bonus window

`buy_bonus_popup` · skeleton · 345 parts · largest 312×593 · sheet `sheets/buy_bonus_popup.webp`

- **Role:** The window that sells the bonus.
- **Subject:** A tall blue card with a gold lightning coin, SUPER lettering, orbs and many lightning frames.
- **Style:** Clean bevelled casino game interface.
- **Rendering:** Painted bevel and lettering.
- **Colour:** Measured: #26ccfc, #0473f7, #0a3eeb (mid-tone, vivid, cool).
- **Lighting:** Rim glow.
- **Ambience:** Functional.
- **Materials:** Lacquer, gold.
- **Variants:** Normal and super (inference from the SUPER title).
- **Motion:** A long set of animations with lightning frame sequences.
- **Construction:** Spine 3.7.94 rig, 66 bones, over 345 pictures.
- **Skeleton (from the file):** Spine 3.7.94 · 66 bones · 71 slots · animations: disabled1 (6.0 s), disabled2 (6.0 s), idle1 (6.0 s), idle2 (6.0 s)
- **Measured:** mid-tone, vivid, cool, medium contrast · brightness 55% · saturation 82% · contrast 42% · warm 11% / cool 89% · brighter towards: bottom (2), top-left (1), top (1)
- **Palette (measured):** #26ccfc cyan 31%, #0473f7 blue 26%, #0a3eeb blue 13%, #6295f6 blue 8%, #f9bf35 orange 8%, #a7e8fc light cyan 4%

### Paytable picture 1

`paytable_mob-01` · atlas · 1 parts · largest 675×347 · sheet `sheets/paytable_mob-01.webp`

- **Role:** A picture on the paytable pages.
- **Subject:** The Coin Strike feature: the Strike Bonus orb with 1108 among MAJOR, GRAND and value coins.
- **Style:** Clean bevelled casino game interface.
- **Rendering:** Painted bevel and lettering.
- **Colour:** Measured: #dd9d18, #a33b0d, #f7df2e (mid-tone, vivid, warm and cool mixed).
- **Lighting:** Rim glow.
- **Ambience:** Functional.
- **Materials:** Lacquer, gold.
- **Variants:** One.
- **Motion:** None of its own.
- **Construction:** 1 picture(s).
- **Measured:** mid-tone, vivid, warm and cool mixed, high contrast · brightness 55% · saturation 76% · contrast 73% · warm 69% / cool 28%
- **Palette (measured):** #dd9d18 orange 28%, #a33b0d brown 9%, #f7df2e gold 9%, #0d3ebb blue 8%, #f9ef74 gold 5%, #db080d red 5%

### Paytable picture 2

`paytable_mob-02` · atlas · 1 parts · largest 184×176 · sheet `sheets/paytable_mob-02.webp`

- **Role:** A picture on the paytable pages.
- **Subject:** The GRAND coin.
- **Style:** Clean bevelled casino game interface.
- **Rendering:** Painted bevel and lettering.
- **Colour:** Measured: #fae147, #bb0503, #c9820f (mid-tone, vivid, warm).
- **Lighting:** Rim glow.
- **Ambience:** Functional.
- **Materials:** Lacquer, gold.
- **Variants:** One.
- **Motion:** None of its own.
- **Construction:** 1 picture(s).
- **Measured:** mid-tone, vivid, warm, high contrast, hard-edged, strong highlights · brightness 52% · saturation 70% · contrast 84% · warm 100% / cool 0%
- **Palette (measured):** #fae147 gold 22%, #bb0503 red 18%, #c9820f orange 16%, #720905 dark red 11%, #b7b1b2 grey 8%, #e9b61e orange 5%

### Paytable picture 3

`paytable_mob-03` · atlas · 1 parts · largest 203×202 · sheet `sheets/paytable_mob-03.webp`

- **Role:** A picture on the paytable pages.
- **Subject:** The MAJOR coin.
- **Style:** Clean bevelled casino game interface.
- **Rendering:** Painted bevel and lettering.
- **Colour:** Measured: #177c07, #d99c17, #fbf367 (mid-tone, vivid, warm and cool mixed).
- **Lighting:** Rim glow.
- **Ambience:** Functional.
- **Materials:** Lacquer, gold.
- **Variants:** One.
- **Motion:** None of its own.
- **Construction:** 1 picture(s).
- **Measured:** mid-tone, vivid, warm and cool mixed, high contrast · brightness 59% · saturation 71% · contrast 69% · warm 52% / cool 24%
- **Palette (measured):** #177c07 dark green 22%, #d99c17 orange 19%, #fbf367 gold 11%, #0fd306 green 7%, #f2d934 gold 7%, #a45d09 brown 4%

### Paytable picture 4

`paytable_mob-04` · atlas · 1 parts · largest 204×205 · sheet `sheets/paytable_mob-04.webp`

- **Role:** A picture on the paytable pages.
- **Subject:** The MINOR coin.
- **Style:** Clean bevelled casino game interface.
- **Rendering:** Painted bevel and lettering.
- **Colour:** Measured: #0675d5, #0b4b6c, #faf167 (mid-tone, vivid, warm and cool mixed).
- **Lighting:** Rim glow.
- **Ambience:** Functional.
- **Materials:** Lacquer, gold.
- **Variants:** One.
- **Motion:** None of its own.
- **Construction:** 1 picture(s).
- **Measured:** mid-tone, vivid, warm and cool mixed, high contrast · brightness 55% · saturation 68% · contrast 74% · warm 50% / cool 48%
- **Palette (measured):** #0675d5 blue 16%, #0b4b6c dark blue 14%, #faf167 gold 11%, #f1c82c gold 11%, #d59113 orange 10%, #848889 grey 9%

### Paytable picture 5

`paytable_mob-05` · atlas · 1 parts · largest 201×201 · sheet `sheets/paytable_mob-05.webp`

- **Role:** A picture on the paytable pages.
- **Subject:** The MINI coin.
- **Style:** Clean bevelled casino game interface.
- **Rendering:** Painted bevel and lettering.
- **Colour:** Measured: #8a40a2, #c8820f, #f8e048 (mid-tone, saturated, warm and cool mixed).
- **Lighting:** Rim glow.
- **Ambience:** Functional.
- **Materials:** Lacquer, gold.
- **Variants:** One.
- **Motion:** None of its own.
- **Construction:** 1 picture(s).
- **Measured:** mid-tone, saturated, warm and cool mixed, high contrast · brightness 52% · saturation 59% · contrast 78% · warm 60% / cool 33%
- **Palette (measured):** #8a40a2 purple 18%, #c8820f orange 16%, #f8e048 gold 16%, #5c3065 dark magenta 11%, #8e8589 grey 10%, #ac06cc magenta 4%

### Paytable picture 6

`paytable_mob-06` · atlas · 1 parts · largest 871×157 · sheet `sheets/paytable_mob-06.webp`

- **Role:** A picture on the paytable pages.
- **Subject:** The pile of gold coins.
- **Style:** Clean bevelled casino game interface.
- **Rendering:** Painted bevel and lettering.
- **Colour:** Measured: #dcaa32, #834f18, #bd661c (mid-tone, vivid, warm).
- **Lighting:** Rim glow.
- **Ambience:** Functional.
- **Materials:** Lacquer, gold.
- **Variants:** One.
- **Motion:** None of its own.
- **Construction:** 1 picture(s).
- **Measured:** mid-tone, vivid, warm, high contrast · brightness 44% · saturation 80% · contrast 67% · warm 100% / cool 0%
- **Palette (measured):** #dcaa32 orange 32%, #834f18 brown 24%, #bd661c orange 23%, #321c09 black 16%, #a68747 orange 2%

### Paytable picture 7

`paytable_mob-07` · atlas · 1 parts · largest 194×194 · sheet `sheets/paytable_mob-07.webp`

- **Role:** A picture on the paytable pages.
- **Subject:** The Bonus coin.
- **Style:** Clean bevelled casino game interface.
- **Rendering:** Painted bevel and lettering.
- **Colour:** Measured: #e5a224, #bb6212, #fded4d (bright, vivid, warm).
- **Lighting:** Rim glow.
- **Ambience:** Functional.
- **Materials:** Lacquer, gold.
- **Variants:** One.
- **Motion:** None of its own.
- **Construction:** 1 picture(s).
- **Measured:** bright, vivid, warm, high contrast, hard-edged, strong highlights · brightness 64% · saturation 82% · contrast 61% · warm 100% / cool 0%
- **Palette (measured):** #e5a224 orange 56%, #bb6212 orange 18%, #fded4d gold 17%, #88400e brown 5%, #fffd92 light gold 3%

### Paytable picture 8

`paytable_mob-08` · atlas · 1 parts · largest 193×191 · sheet `sheets/paytable_mob-08.webp`

- **Role:** A picture on the paytable pages.
- **Subject:** The Strike Bonus coin.
- **Style:** Clean bevelled casino game interface.
- **Rendering:** Painted bevel and lettering.
- **Colour:** Measured: #f5c22a, #c2740e, #0a4ed7 (mid-tone, vivid, warm and cool mixed).
- **Lighting:** Rim glow.
- **Ambience:** Functional.
- **Materials:** Lacquer, gold.
- **Variants:** One.
- **Motion:** None of its own.
- **Construction:** 1 picture(s).
- **Measured:** mid-tone, vivid, warm and cool mixed, high contrast, hard-edged · brightness 58% · saturation 82% · contrast 71% · warm 69% / cool 30% · brighter towards: top (1)
- **Palette (measured):** #f5c22a orange 30%, #c2740e orange 23%, #0a4ed7 blue 17%, #fcf076 gold 8%, #3097f4 blue 7%, #8c3b05 brown 5%

### Paytable picture 9

`paytable_mob-09` · atlas · 1 parts · largest 251×161 · sheet `sheets/paytable_mob-09.webp`

- **Role:** A picture on the paytable pages.
- **Subject:** The bells.
- **Style:** Clean bevelled casino game interface.
- **Rendering:** Painted bevel and lettering.
- **Colour:** Measured: #c18928, #ebcd54, #582605 (mid-tone, vivid, warm).
- **Lighting:** Rim glow.
- **Ambience:** Functional.
- **Materials:** Lacquer, gold.
- **Variants:** One.
- **Motion:** None of its own.
- **Construction:** 1 picture(s).
- **Measured:** mid-tone, vivid, warm, high contrast, hard-edged · brightness 56% · saturation 75% · contrast 80% · warm 100% / cool 0% · brighter towards: top-right (1)
- **Palette (measured):** #c18928 orange 36%, #ebcd54 gold 23%, #582605 brown 18%, #8a4e11 brown 13%, #fbf385 light gold 7%, #f2e9c0 light gold 3%

### Paytable picture 10

`paytable_mob-10` · atlas · 1 parts · largest 277×161 · sheet `sheets/paytable_mob-10.webp`

- **Role:** A picture on the paytable pages.
- **Subject:** BAR BAR.
- **Style:** Clean bevelled casino game interface.
- **Rendering:** Painted bevel and lettering.
- **Colour:** Measured: #3b200e, #f3e072, #e7b738 (mid-tone, vivid, warm).
- **Lighting:** Rim glow.
- **Ambience:** Functional.
- **Materials:** Lacquer, gold.
- **Variants:** One.
- **Motion:** None of its own.
- **Construction:** 1 picture(s).
- **Measured:** mid-tone, vivid, warm, high contrast, hard-edged, strong highlights · brightness 52% · saturation 67% · contrast 85% · warm 100% / cool 0%
- **Palette (measured):** #3b200e brown 32%, #f3e072 gold 26%, #e7b738 orange 16%, #744815 brown 10%, #f8f4d0 light gold 4%

### Paytable picture 11

`paytable_mob-11` · atlas · 1 parts · largest 377×168 · sheet `sheets/paytable_mob-11.webp`

- **Role:** A picture on the paytable pages.
- **Subject:** Watermelon and grapes.
- **Style:** Clean bevelled casino game interface.
- **Rendering:** Painted bevel and lettering.
- **Colour:** Measured: #f7472f, #a71c81, #3a6e13 (mid-tone, vivid, warm and cool mixed).
- **Lighting:** Rim glow.
- **Ambience:** Functional.
- **Materials:** Lacquer, gold.
- **Variants:** One.
- **Motion:** None of its own.
- **Construction:** 1 picture(s).
- **Measured:** mid-tone, vivid, warm and cool mixed, high contrast, hard-edged · brightness 46% · saturation 72% · contrast 78% · warm 44% / cool 17% · brighter towards: top-left (1)
- **Palette (measured):** #f7472f red 14%, #a71c81 magenta 14%, #3a6e13 dark green 13%, #680b42 dark magenta 12%, #acdd5c green 10%, #73aa36 green 10%

### Paytable picture 12

`paytable_mob-12` · atlas · 1 parts · largest 321×185 · sheet `sheets/paytable_mob-12.webp`

- **Role:** A picture on the paytable pages.
- **Subject:** Plums, oranges and lemons.
- **Style:** Clean bevelled casino game interface.
- **Rendering:** Painted bevel and lettering.
- **Colour:** Measured: #ec970f, #f4d949, #492a96 (mid-tone, vivid, warm).
- **Lighting:** Rim glow.
- **Ambience:** Functional.
- **Materials:** Lacquer, gold.
- **Variants:** One.
- **Motion:** None of its own.
- **Construction:** 1 picture(s).
- **Measured:** mid-tone, vivid, warm, high contrast, hard-edged · brightness 57% · saturation 78% · contrast 76% · warm 74% / cool 25% · brighter towards: bottom-right (1)
- **Palette (measured):** #ec970f orange 34%, #f4d949 gold 18%, #492a96 purple 16%, #e74e03 orange 8%, #be7f0a orange 6%, #fbee9b light gold 6%

### Paytable picture 13

`paytable_mob-13` · atlas · 1 parts · largest 293×182 · sheet `sheets/paytable_mob-13.webp`

- **Role:** A picture on the paytable pages.
- **Subject:** Cherries.
- **Style:** Clean bevelled casino game interface.
- **Rendering:** Painted bevel and lettering.
- **Colour:** Measured: #950e33, #d61f47, #de5073 (mid-tone, vivid, warm).
- **Lighting:** Rim glow.
- **Ambience:** Functional.
- **Materials:** Lacquer, gold.
- **Variants:** One.
- **Motion:** None of its own.
- **Construction:** 1 picture(s).
- **Measured:** mid-tone, vivid, warm, medium contrast, hard-edged · brightness 33% · saturation 77% · contrast 57% · warm 95% / cool 2% · brighter towards: top-left (1)
- **Palette (measured):** #950e33 red 42%, #d61f47 red 22%, #de5073 red 14%, #f283a1 red 6%, #fee1ed light red 3%

### Paytable picture 14

`paytable_mob-14` · atlas · 1 parts · largest 845×724 · sheet `sheets/paytable_mob-14.webp`

- **Role:** A picture on the paytable pages.
- **Subject:** The 15 paylines on a 3x5 grid.
- **Style:** Clean bevelled casino game interface.
- **Rendering:** Painted bevel and lettering.
- **Colour:** Measured: #09068a, #02b4fd, #0284f5 (dark, vivid, cool).
- **Lighting:** Rim glow.
- **Ambience:** Functional.
- **Materials:** Lacquer, gold.
- **Variants:** One.
- **Motion:** None of its own.
- **Construction:** 1 picture(s).
- **Measured:** dark, vivid, cool, medium contrast · brightness 17% · saturation 97% · contrast 58% · warm 0% / cool 100%
- **Palette (measured):** #09068a dark blue 76%, #02b4fd cyan 17%, #0284f5 blue 4%, #071fcc blue 3%

### Close button

`close_btn` · atlas · 1 parts · largest 60×60 · sheet `sheets/close_btn.webp`

- **Role:** Closes a window.
- **Subject:** A grey round button with a cross.
- **Style:** Clean bevelled casino game interface.
- **Rendering:** Painted bevel and lettering.
- **Colour:** Measured: #c2b8c3, #020003 (bright, muted, neutral).
- **Lighting:** Rim glow.
- **Ambience:** Functional.
- **Materials:** Lacquer, gold.
- **Variants:** One.
- **Motion:** None of its own.
- **Construction:** 1 picture(s).
- **Measured:** bright, muted, neutral, low contrast, glow or soft effect · brightness 67% · saturation 11% · contrast 5% · warm 0% / cool 0%
- **Palette (measured):** #c2b8c3 grey 90%, #020003 black 9%

### Bonus button (disabled)

`disabled` · atlas · 61 parts · largest 150×150 · sheet `sheets/disabled.webp`

- **Role:** The round button lettered B with circling arrows (inference: the buy-bonus button).
- **Subject:** A white B inside two circling arrows.
- **Style:** Clean bevelled casino game interface.
- **Rendering:** Painted bevel and lettering.
- **Colour:** Measured: #fefefe (bright, muted, neutral).
- **Lighting:** Rim glow.
- **Ambience:** Functional.
- **Materials:** Lacquer, gold.
- **Variants:** 61 frames of a turning animation in this state.
- **Motion:** The arrows turn, frame by frame.
- **Construction:** 61 picture(s).
- **Measured:** bright, muted, neutral, high contrast, glow or soft effect, strong highlights · brightness 100% · saturation 0% · contrast 100% · warm 0% / cool 0%
- **Palette (measured):** #fefefe white 100%

### Bonus button (pressed)

`down` · atlas · 61 parts · largest 150×150 · sheet `sheets/down.webp`

- **Role:** The round button lettered B with circling arrows (inference: the buy-bonus button).
- **Subject:** A white B inside two circling arrows.
- **Style:** Clean bevelled casino game interface.
- **Rendering:** Painted bevel and lettering.
- **Colour:** Measured: #ffffff (bright, muted, neutral).
- **Lighting:** Rim glow.
- **Ambience:** Functional.
- **Materials:** Lacquer, gold.
- **Variants:** 61 frames of a turning animation in this state.
- **Motion:** The arrows turn, frame by frame.
- **Construction:** 61 picture(s).
- **Measured:** bright, muted, neutral, low contrast, strong highlights · brightness 100% · saturation 0% · contrast 0% · warm 0% / cool 0%
- **Palette (measured):** #ffffff white 100%

### Bonus button (hovered)

`over` · atlas · 61 parts · largest 150×150 · sheet `sheets/over.webp`

- **Role:** The round button lettered B with circling arrows (inference: the buy-bonus button).
- **Subject:** A white B inside two circling arrows.
- **Style:** Clean bevelled casino game interface.
- **Rendering:** Painted bevel and lettering.
- **Colour:** Measured: #ffffff (bright, muted, neutral).
- **Lighting:** Rim glow.
- **Ambience:** Functional.
- **Materials:** Lacquer, gold.
- **Variants:** 61 frames of a turning animation in this state.
- **Motion:** The arrows turn, frame by frame.
- **Construction:** 61 picture(s).
- **Measured:** bright, muted, neutral, low contrast, strong highlights · brightness 100% · saturation 0% · contrast 0% · warm 0% / cool 0%
- **Palette (measured):** #ffffff white 100%

### Bonus button (normal)

`up` · atlas · 61 parts · largest 150×150 · sheet `sheets/up.webp`

- **Role:** The round button lettered B with circling arrows (inference: the buy-bonus button).
- **Subject:** A white B inside two circling arrows.
- **Style:** Clean bevelled casino game interface.
- **Rendering:** Painted bevel and lettering.
- **Colour:** Measured: #ffffff (bright, muted, neutral).
- **Lighting:** Rim glow.
- **Ambience:** Functional.
- **Materials:** Lacquer, gold.
- **Variants:** 61 frames of a turning animation in this state.
- **Motion:** The arrows turn, frame by frame.
- **Construction:** 61 picture(s).
- **Measured:** bright, muted, neutral, low contrast, strong highlights · brightness 100% · saturation 0% · contrast 0% · warm 0% / cool 0%
- **Palette (measured):** #ffffff white 100%

### GRAND back

`grand_back` · atlas · 1 parts · largest 292×246 · sheet `sheets/grand_back.webp`

- **Role:** A loose part of the jackpot set (plate, coin ring or word).
- **Subject:** The red plate ground.
- **Style:** Clean bevelled casino game interface.
- **Rendering:** Painted bevel and lettering.
- **Colour:** Measured: #ae1701, #6f1805 (dark, vivid, warm).
- **Lighting:** Rim glow.
- **Ambience:** Functional.
- **Materials:** Lacquer, gold.
- **Variants:** One.
- **Motion:** None of its own.
- **Construction:** 1 picture(s).
- **Measured:** dark, vivid, warm, low contrast, hard-edged · brightness 20% · saturation 99% · contrast 7% · warm 100% / cool 0%
- **Palette (measured):** #ae1701 red 88%, #6f1805 dark red 12%

### GRAND round

`grand_round` · atlas · 1 parts · largest 203×203 · sheet `sheets/grand_round.webp`

- **Role:** A loose part of the jackpot set (plate, coin ring or word).
- **Subject:** A red ring for the jackpot coin.
- **Style:** Clean bevelled casino game interface.
- **Rendering:** Painted bevel and lettering.
- **Colour:** Measured: #6d0304, #b90407, #2b0101 (dark, vivid, warm).
- **Lighting:** Rim glow.
- **Ambience:** Functional.
- **Materials:** Lacquer, gold.
- **Variants:** One.
- **Motion:** None of its own.
- **Construction:** 1 picture(s).
- **Measured:** dark, vivid, warm, low contrast, hard-edged · brightness 12% · saturation 96% · contrast 15% · warm 100% / cool 0%
- **Palette (measured):** #6d0304 dark red 70%, #b90407 red 23%, #2b0101 black 2%, #e60208 red 2%, #973e40 red 2%

### GRAND text

`grand_text` · atlas · 1 parts · largest 292×246 · sheet `sheets/grand_text.webp`

- **Role:** A loose part of the jackpot set (plate, coin ring or word).
- **Subject:** The word grand in gold-lined red lettering.
- **Style:** Clean bevelled casino game interface.
- **Rendering:** Painted bevel and lettering.
- **Colour:** Measured: #bf0602, #f4d227, #c8771f (mid-tone, vivid, warm).
- **Lighting:** Rim glow.
- **Ambience:** Functional.
- **Materials:** Lacquer, gold.
- **Variants:** One.
- **Motion:** None of its own.
- **Construction:** 1 picture(s).
- **Measured:** mid-tone, vivid, warm, high contrast, hard-edged · brightness 46% · saturation 88% · contrast 76% · warm 100% / cool 0%
- **Palette (measured):** #bf0602 red 41%, #f4d227 gold 25%, #c8771f orange 13%, #f7e361 gold 10%, #690a02 dark red 6%, #a63c09 brown 3%

### MAJOR back

`major_back` · atlas · 1 parts · largest 292×246 · sheet `sheets/major_back.webp`

- **Role:** A loose part of the jackpot set (plate, coin ring or word).
- **Subject:** The green plate ground.
- **Style:** Clean bevelled casino game interface.
- **Rendering:** Painted bevel and lettering.
- **Colour:** Measured: #246101 (mid-tone, vivid, warm and cool mixed).
- **Lighting:** Rim glow.
- **Ambience:** Functional.
- **Materials:** Lacquer, gold.
- **Variants:** One.
- **Motion:** None of its own.
- **Construction:** 1 picture(s).
- **Measured:** mid-tone, vivid, warm and cool mixed, low contrast, hard-edged · brightness 30% · saturation 98% · contrast 15% · warm 0% / cool 50%
- **Palette (measured):** #246101 dark green 100%

### MAJOR round

`major_round` · atlas · 1 parts · largest 203×203 · sheet `sheets/major_round.webp`

- **Role:** A loose part of the jackpot set (plate, coin ring or word).
- **Subject:** A green ring for the jackpot coin.
- **Style:** Clean bevelled casino game interface.
- **Rendering:** Painted bevel and lettering.
- **Colour:** Measured: #085e0a, #0ba90c (mid-tone, vivid, warm and cool mixed).
- **Lighting:** Rim glow.
- **Ambience:** Functional.
- **Materials:** Lacquer, gold.
- **Variants:** One.
- **Motion:** None of its own.
- **Construction:** 1 picture(s).
- **Measured:** mid-tone, vivid, warm and cool mixed, medium contrast, hard-edged · brightness 34% · saturation 91% · contrast 41% · warm 0% / cool 50%
- **Palette (measured):** #085e0a dark green 70%, #0ba90c green 25%

### MAJOR text

`major_text` · atlas · 1 parts · largest 292×246 · sheet `sheets/major_text.webp`

- **Role:** A loose part of the jackpot set (plate, coin ring or word).
- **Subject:** The word major in gold-lined green lettering.
- **Style:** Clean bevelled casino game interface.
- **Rendering:** Painted bevel and lettering.
- **Colour:** Measured: #108104, #f0df4d, #edc913 (mid-tone, vivid, warm and cool mixed).
- **Lighting:** Rim glow.
- **Ambience:** Functional.
- **Materials:** Lacquer, gold.
- **Variants:** One.
- **Motion:** None of its own.
- **Construction:** 1 picture(s).
- **Measured:** mid-tone, vivid, warm and cool mixed, high contrast, hard-edged · brightness 53% · saturation 88% · contrast 70% · warm 51% / cool 25%
- **Palette (measured):** #108104 dark green 42%, #f0df4d gold 17%, #edc913 gold 10%, #d38814 orange 7%, #a74f10 brown 6%, #650f02 dark red 6%

### MINI back

`mini_back` · atlas · 1 parts · largest 292×246 · sheet `sheets/mini_back.webp`

- **Role:** A loose part of the jackpot set (plate, coin ring or word).
- **Subject:** The violet plate ground.
- **Style:** Clean bevelled casino game interface.
- **Rendering:** Painted bevel and lettering.
- **Colour:** Measured: #57018b (dark, vivid, cool).
- **Lighting:** Rim glow.
- **Ambience:** Functional.
- **Materials:** Lacquer, gold.
- **Variants:** One.
- **Motion:** None of its own.
- **Construction:** 1 picture(s).
- **Measured:** dark, vivid, cool, low contrast, hard-edged · brightness 11% · saturation 99% · contrast 5% · warm 0% / cool 100%
- **Palette (measured):** #57018b dark purple 99%

### MINI round

`mini_round` · atlas · 1 parts · largest 203×203 · sheet `sheets/mini_round.webp`

- **Role:** A loose part of the jackpot set (plate, coin ring or word).
- **Subject:** A violet ring for the jackpot coin.
- **Style:** Clean bevelled casino game interface.
- **Rendering:** Painted bevel and lettering.
- **Colour:** Measured: #4e296a, #8441a8, #ae54d3 (dark, vivid, cool).
- **Lighting:** Rim glow.
- **Ambience:** Functional.
- **Materials:** Lacquer, gold.
- **Variants:** One.
- **Motion:** None of its own.
- **Construction:** 1 picture(s).
- **Measured:** dark, vivid, cool, medium contrast, hard-edged · brightness 28% · saturation 61% · contrast 32% · warm 0% / cool 100%
- **Palette (measured):** #4e296a dark purple 57%, #8441a8 purple 30%, #ae54d3 purple 11%

### MINI text

`mini_text` · atlas · 1 parts · largest 292×246 · sheet `sheets/mini_text.webp`

- **Role:** A loose part of the jackpot set (plate, coin ring or word).
- **Subject:** The word mini in gold-lined violet lettering.
- **Style:** Clean bevelled casino game interface.
- **Rendering:** Painted bevel and lettering.
- **Colour:** Measured: #aa09ca, #f2d123, #871497 (mid-tone, vivid, warm and cool mixed).
- **Lighting:** Rim glow.
- **Ambience:** Functional.
- **Materials:** Lacquer, gold.
- **Variants:** One.
- **Motion:** None of its own.
- **Construction:** 1 picture(s).
- **Measured:** mid-tone, vivid, warm and cool mixed, high contrast, hard-edged · brightness 46% · saturation 84% · contrast 73% · warm 66% / cool 22%
- **Palette (measured):** #aa09ca magenta 32%, #f2d123 gold 22%, #871497 magenta 11%, #f5dc63 gold 9%, #c08b46 orange 6%, #d1860c orange 5%

### MINOR back

`minor_back` · atlas · 1 parts · largest 292×246 · sheet `sheets/minor_back.webp`

- **Role:** A loose part of the jackpot set (plate, coin ring or word).
- **Subject:** The blue plate ground.
- **Style:** Clean bevelled casino game interface.
- **Rendering:** Painted bevel and lettering.
- **Colour:** Measured: #03079e, #0b0761 (dark, vivid, cool).
- **Lighting:** Rim glow.
- **Ambience:** Functional.
- **Materials:** Lacquer, gold.
- **Variants:** One.
- **Motion:** None of its own.
- **Construction:** 1 picture(s).
- **Measured:** dark, vivid, cool, low contrast, hard-edged · brightness 7% · saturation 98% · contrast 2% · warm 0% / cool 100%
- **Palette (measured):** #03079e blue 93%, #0b0761 dark blue 7%

### MINOR round

`minor_round` · atlas · 1 parts · largest 203×203 · sheet `sheets/minor_round.webp`

- **Role:** A loose part of the jackpot set (plate, coin ring or word).
- **Subject:** A blue ring for the jackpot coin.
- **Style:** Clean bevelled casino game interface.
- **Rendering:** Painted bevel and lettering.
- **Colour:** Measured: #094163, #0b6eaa, #0d94d8 (dark, vivid, cool).
- **Lighting:** Rim glow.
- **Ambience:** Functional.
- **Materials:** Lacquer, gold.
- **Variants:** One.
- **Motion:** None of its own.
- **Construction:** 1 picture(s).
- **Measured:** dark, vivid, cool, medium contrast, hard-edged · brightness 28% · saturation 91% · contrast 32% · warm 0% / cool 100%
- **Palette (measured):** #094163 dark blue 61%, #0b6eaa blue 35%, #0d94d8 blue 2%

### MINOR text

`minor_text` · atlas · 1 parts · largest 292×246 · sheet `sheets/minor_text.webp`

- **Role:** A loose part of the jackpot set (plate, coin ring or word).
- **Subject:** The word minor in gold-lined blue lettering.
- **Style:** Clean bevelled casino game interface.
- **Rendering:** Painted bevel and lettering.
- **Colour:** Measured: #0568c8, #f2d025, #d4bb4b (mid-tone, vivid, warm and cool mixed).
- **Lighting:** Rim glow.
- **Ambience:** Functional.
- **Materials:** Lacquer, gold.
- **Variants:** One.
- **Motion:** None of its own.
- **Construction:** 1 picture(s).
- **Measured:** mid-tone, vivid, warm and cool mixed, high contrast, hard-edged · brightness 51% · saturation 82% · contrast 66% · warm 46% / cool 50%
- **Palette (measured):** #0568c8 blue 38%, #f2d025 gold 18%, #d4bb4b gold 9%, #bc5d10 orange 8%, #155a88 blue 6%, #f5f26c gold 6%


## Typography

Embedded fonts and lettering.

### Buy button font

`bb_button` · atlas · 12 parts · largest 62×74 · sheet `sheets/bb_button.webp`

- **Role:** Bitmap digits for values shown in play.
- **Subject:** Digits 0–9 with comma and point in gold-yellow with a dark outline, coloured to their jackpot where named.
- **Style:** Casino bitmap font.
- **Rendering:** Bevelled glyphs with gloss and outline.
- **Colour:** Measured: #ad2704, #feffe1, #fffc98 (bright, saturated, warm).
- **Lighting:** Top highlight.
- **Ambience:** Celebratory.
- **Materials:** Coloured lacquer and gold.
- **Variants:** One.
- **Motion:** None of its own.
- **Construction:** 12 picture(s).
- **Measured:** bright, saturated, warm, high contrast, hard-edged, strong highlights · brightness 70% · saturation 56% · contrast 80% · warm 100% / cool 0%
- **Palette (measured):** #ad2704 red 32%, #feffe1 light gold 28%, #fffc98 light gold 24%, #fbd046 gold 11%, #d17a0f orange 3%

### Orb counter font

`font_ball` · atlas · 16 parts · largest 55×79 · sheet `sheets/font_ball.webp`

- **Role:** Bitmap digits for values shown in play.
- **Subject:** Digits 0–9 with comma and point, gold to yellow fill with a dark red outline.
- **Style:** Casino bitmap font.
- **Rendering:** Bevelled glyphs with gloss and outline.
- **Colour:** Measured: #fcd40e, #7a0e04, #fee441 (mid-tone, vivid, warm).
- **Lighting:** Top highlight.
- **Ambience:** Celebratory.
- **Materials:** Coloured lacquer and gold.
- **Variants:** One set.
- **Motion:** None of its own.
- **Construction:** 16 picture(s).
- **Notes:** Read on Coin Strike XXL's own sheet; the same design as in Coin Strike (compared by eye).
- **Measured:** mid-tone, vivid, warm, high contrast, strong highlights · brightness 57% · saturation 92% · contrast 83% · warm 100% / cool 0% · brighter towards: top (8)
- **Palette (measured):** #fcd40e gold 45%, #7a0e04 dark red 28%, #fee441 gold 13%, #b34705 brown 5%, #e3912d orange 5%, #37010e black 3%

### Big win font

`font_bw` · atlas · 12 parts · largest 119×181 · sheet `sheets/font_bw.webp`

- **Role:** Bitmap digits for values shown in play.
- **Subject:** Digits 0–9 with comma and point, gold to yellow fill with a dark red outline.
- **Style:** Casino bitmap font.
- **Rendering:** Bevelled glyphs with gloss and outline.
- **Colour:** Measured: #fdeb4c, #860603, #f9bb1b (mid-tone, vivid, warm).
- **Lighting:** Top highlight.
- **Ambience:** Celebratory.
- **Materials:** Coloured lacquer and gold.
- **Variants:** One set.
- **Motion:** None of its own.
- **Construction:** 12 picture(s).
- **Notes:** Read on Coin Strike XXL's own sheet; the same design as in Coin Strike (compared by eye).
- **Measured:** mid-tone, vivid, warm, high contrast, strong highlights · brightness 55% · saturation 86% · contrast 82% · warm 100% / cool 0% · brighter towards: top (1)
- **Palette (measured):** #fdeb4c gold 30%, #860603 dark red 29%, #f9bb1b orange 25%, #e80705 red 8%, #b70605 red 2%, #fef4a3 light gold 2%

### Common value font

`font_common` · atlas · 12 parts · largest 124×150 · sheet `sheets/font_common.webp`

- **Role:** Bitmap digits for values shown in play.
- **Subject:** Digits 0–9 with comma and point in gold-yellow with a dark outline, coloured to their jackpot where named.
- **Style:** Casino bitmap font.
- **Rendering:** Bevelled glyphs with gloss and outline.
- **Colour:** Measured: #830f12, #feee32, #c0120f (mid-tone, vivid, warm).
- **Lighting:** Top highlight.
- **Ambience:** Celebratory.
- **Materials:** Coloured lacquer and gold.
- **Variants:** One.
- **Motion:** None of its own.
- **Construction:** 12 picture(s).
- **Measured:** mid-tone, vivid, warm, high contrast, hard-edged, strong highlights · brightness 54% · saturation 79% · contrast 86% · warm 97% / cool 3%
- **Palette (measured):** #830f12 dark red 32%, #feee32 gold 26%, #c0120f red 10%, #f7a614 orange 10%, #fefdc6 light gold 10%, #fefd88 light gold 5%

### GRAND value font

`font_grand` · atlas · 12 parts · largest 50×60 · sheet `sheets/font_grand.webp`

- **Role:** Bitmap digits for values shown in play.
- **Subject:** Digits 0–9 with comma and point in gold-yellow with a dark outline, coloured to their jackpot where named.
- **Style:** Casino bitmap font.
- **Rendering:** Bevelled glyphs with gloss and outline.
- **Colour:** Measured: #b00e06, #feef2d, #fffdd7 (mid-tone, vivid, warm).
- **Lighting:** Top highlight.
- **Ambience:** Celebratory.
- **Materials:** Coloured lacquer and gold.
- **Variants:** One.
- **Motion:** None of its own.
- **Construction:** 12 picture(s).
- **Measured:** mid-tone, vivid, warm, high contrast, hard-edged, strong highlights · brightness 55% · saturation 76% · contrast 86% · warm 100% / cool 0%
- **Palette (measured):** #b00e06 red 38%, #feef2d gold 19%, #fffdd7 light gold 15%, #fff891 light gold 8%, #7b0e09 dark red 8%, #c8660e orange 4%

### Line win font

`font_line` · atlas · 12 parts · largest 50×61 · sheet `sheets/font_line.webp`

- **Role:** Bitmap digits for values shown in play.
- **Subject:** Digits 0–9 with comma and point, gold to yellow fill with a dark red outline.
- **Style:** Casino bitmap font.
- **Rendering:** Bevelled glyphs with gloss and outline.
- **Colour:** Measured: #6d0c05, #fded47, #f8bd15 (mid-tone, vivid, warm).
- **Lighting:** Top highlight.
- **Ambience:** Celebratory.
- **Materials:** Coloured lacquer and gold.
- **Variants:** One set.
- **Motion:** None of its own.
- **Construction:** 12 picture(s).
- **Notes:** Read on Coin Strike XXL's own sheet; the same design as in Coin Strike (compared by eye).
- **Measured:** mid-tone, vivid, warm, high contrast, strong highlights · brightness 54% · saturation 82% · contrast 86% · warm 100% / cool 0%
- **Palette (measured):** #6d0c05 dark red 39%, #fded47 gold 37%, #f8bd15 orange 9%, #fff197 light gold 8%, #280103 black 3%, #d3924a orange 2%

### MAJOR value font

`font_major` · atlas · 12 parts · largest 30×38 · sheet `sheets/font_major.webp`

- **Role:** Bitmap digits for values shown in play.
- **Subject:** Digits 0–9 with comma and point in gold-yellow with a dark outline, coloured to their jackpot where named.
- **Style:** Casino bitmap font.
- **Rendering:** Bevelled glyphs with gloss and outline.
- **Colour:** Measured: #103b05, #f9ee30, #fcfec6 (mid-tone, vivid, warm and cool mixed).
- **Lighting:** Top highlight.
- **Ambience:** Celebratory.
- **Materials:** Coloured lacquer and gold.
- **Variants:** One.
- **Motion:** None of its own.
- **Construction:** 12 picture(s).
- **Measured:** mid-tone, vivid, warm and cool mixed, high contrast, strong highlights · brightness 56% · saturation 74% · contrast 85% · warm 46% / cool 27%
- **Palette (measured):** #103b05 dark green 42%, #f9ee30 gold 18%, #fcfec6 light gold 14%, #f7fb82 gold 11%, #5a7112 dark green 7%, #afb425 gold 2%

### MINI value font

`font_mini` · atlas · 12 parts · largest 30×38 · sheet `sheets/font_mini.webp`

- **Role:** Bitmap digits for values shown in play.
- **Subject:** Digits 0–9 with comma and point in gold-yellow with a dark outline, coloured to their jackpot where named.
- **Style:** Casino bitmap font.
- **Rendering:** Bevelled glyphs with gloss and outline.
- **Colour:** Measured: #37094f, #fceb30, #fef8c8 (mid-tone, vivid, warm and cool mixed).
- **Lighting:** Top highlight.
- **Ambience:** Celebratory.
- **Materials:** Coloured lacquer and gold.
- **Variants:** One.
- **Motion:** None of its own.
- **Construction:** 12 picture(s).
- **Measured:** mid-tone, vivid, warm and cool mixed, high contrast, strong highlights · brightness 51% · saturation 68% · contrast 92% · warm 59% / cool 37%
- **Palette (measured):** #37094f dark purple 40%, #fceb30 gold 18%, #fef8c8 light gold 15%, #fcf782 light gold 10%, #785651 red 5%, #c4a335 gold 3%

### MINOR value font

`font_minor` · atlas · 12 parts · largest 30×38 · sheet `sheets/font_minor.webp`

- **Role:** Bitmap digits for values shown in play.
- **Subject:** Digits 0–9 with comma and point in gold-yellow with a dark outline, coloured to their jackpot where named.
- **Style:** Casino bitmap font.
- **Rendering:** Bevelled glyphs with gloss and outline.
- **Colour:** Measured: #0d0647, #fbec30, #fbfbc8 (mid-tone, vivid, warm and cool mixed).
- **Lighting:** Top highlight.
- **Ambience:** Celebratory.
- **Materials:** Coloured lacquer and gold.
- **Variants:** One.
- **Motion:** None of its own.
- **Construction:** 12 picture(s).
- **Measured:** mid-tone, vivid, warm and cool mixed, high contrast, strong highlights · brightness 50% · saturation 67% · contrast 96% · warm 53% / cool 46%
- **Palette (measured):** #0d0647 dark blue 40%, #fbec30 gold 18%, #fbfbc8 light gold 15%, #f9f884 gold 10%, #5a5551 grey 5%

### Total win font

`font_total` · atlas · 12 parts · largest 110×134 · sheet `sheets/font_total.webp`

- **Role:** Bitmap digits for values shown in play.
- **Subject:** Digits 0–9 with comma and point, gold to yellow fill with a dark red outline.
- **Style:** Casino bitmap font.
- **Rendering:** Bevelled glyphs with gloss and outline.
- **Colour:** Measured: #feea3c, #730806, #fcaa0d (mid-tone, vivid, warm).
- **Lighting:** Top highlight.
- **Ambience:** Celebratory.
- **Materials:** Coloured lacquer and gold.
- **Variants:** One set.
- **Motion:** None of its own.
- **Construction:** 12 picture(s).
- **Notes:** Read on Coin Strike XXL's own sheet; the same design as in Coin Strike (compared by eye).
- **Measured:** mid-tone, vivid, warm, high contrast, hard-edged, strong highlights · brightness 60% · saturation 82% · contrast 86% · warm 100% / cool 0%
- **Palette (measured):** #feea3c gold 44%, #730806 dark red 32%, #fcaa0d orange 12%, #fef49d light gold 6%, #bd4a09 orange 2%, #fff6cc light gold 2%

### Coin value font

`royal_coin` · atlas · 15 parts · largest 82×100 · sheet `sheets/royal_coin.webp`

- **Role:** Bitmap digits for values shown in play.
- **Subject:** Digits 0–9 with comma and point, gold to yellow fill with a dark red outline.
- **Style:** Casino bitmap font.
- **Rendering:** Bevelled glyphs with gloss and outline.
- **Colour:** Measured: #e0050f, #fdce1e, #ad1309 (mid-tone, vivid, warm).
- **Lighting:** Top highlight.
- **Ambience:** Celebratory.
- **Materials:** Coloured lacquer and gold.
- **Variants:** One set.
- **Motion:** None of its own.
- **Construction:** 15 picture(s).
- **Notes:** Read on Coin Strike XXL's own sheet; the same design as in Coin Strike (compared by eye).
- **Measured:** mid-tone, vivid, warm, high contrast · brightness 42% · saturation 90% · contrast 72% · warm 100% / cool 0% · brighter towards: top (8)
- **Palette (measured):** #e0050f red 30%, #fdce1e gold 19%, #ad1309 red 19%, #fedc68 gold 10%, #c15e0d orange 8%, #6d0801 dark red 6%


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
- `mask`: 1 parts
- `arrow_1`: 1 parts
- `arrow_2`: 1 parts
- `dial`: 1 parts
- `grade`: 1 parts
- `grade_glow`: 1 parts
- `daily_panel`: 1 parts
- `mixed_panel`: 1 parts
- `mystery_panel`: 1 parts
- `panel_logo`: 2 parts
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
- `44`: 1 parts
- `46`: 1 parts
- `48`: 1 parts
- `49`: 1 parts
- `50`: 1 parts
- `51`: 1 parts
- `52`: 1 parts
- `53`: 1 parts
- `54`: 1 parts
- `55`: 1 parts
- `56`: 1 parts
- `57`: 1 parts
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
- The files were read as the images the game loaded, split where a sprite sheet description was found (extract.py): 7216 components cut from 1319 textures, upright and unscaled.
- The art is at the size this client shipped it. Atlases carry a resize percentage (many are 50 to 69% of the source art), so the studio's working files are larger than what is here.
- Only the layout this viewport loaded was captured. A phone in portrait may load other backgrounds and sizes.
- Skeleton pictures are frames of the skeleton's own animations, drawn from the shipped parts (render_spine.py): bones, constraints, mesh deformation, clipping, colour and draw order are applied. Path constraints and two-colour tint are not, so a few effects can sit slightly off.
- Measures (palette, brightness, saturation, contrast, warm and cool, where the light sits) come from the pixels with fixed thresholds (measure.py), so two runs can be compared. Style, mood and technique are a reading by eye.
- The real game screens come from play of the same demo (the Game-GDDs capture of the same day, where one exists); they are the reference for how a character or a scene looks, and the skeleton frames are the reference for what it is built from.
- The blueprint of the whole package, piece by piece, is Art-package.md and art-package.json in the run folder.
- This is a competitor's art, kept for study inside the studio. It is a reference for direction and production method, not material to reuse.
