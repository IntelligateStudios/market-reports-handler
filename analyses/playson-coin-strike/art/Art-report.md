# Coin Strike: art report

playson · run `2026-11-29-1827-playson-coin-strike` · captured 2026-11-29

Source: the provider's free-play demo, https://xplatformwl-lrs.box-int-54f2g.com/launch?partner=playsonsite-prod&gameName=coin_strike&lang=en&wl=pl_gate

**Extracted:** 5160 named components from 960 textures in 960 atlases; 120 Spine skeletons; 162 frame sequences (3402 frames); 12 fonts. Grouped into 556 units of art.

What is **measured** is computed from the pixels by `measure.py`. What is **read** is the analyst's reading of the sheets, with inference marked.

## Art direction (read)

A classic fruit machine charged with electricity: glossy doubled fruits, bells, BARs and sevens on a steel-framed 3x3 board under a lightning-struck blue night, where everything that pays is a gold lightning coin and a blue plasma orb, crowned by four lacquered jackpot plates.

**Style.** Glossy casual-game 3D-look painting of classic fruit-machine icons (each symbol a pair of objects: two cherries pairs, two plums, two bells), set against a sci-fi electric kit of plasma orbs and lightning. Lettering (jackpots, wins, digits) is chunky bevelled casino type.

**Rendering.** Smooth painted render with hard silhouettes and no outlines; glossy speculars on fruit and gold. Effects are additive frame sequences (fire bursts, lightning arcs, plasma) swapped by Spine 3.7 rigs; symbols carry a warm glow sequence for their win.

**Colour.** Measured over the game's own art: blue owns it (blue 63% of hue, cool 67% against warm 32%): #1524c3 blue 24%, #0c0e64 dark blue 18%, #1171f7 blue 8%, near-black #05041e; the warm side is the orange-gold of coins, bells and digits (#f69e0d 11%, #f65606 6%). Vivid (saturation 0.84), mid-tone to dark (brightness 0.36). Jackpots are colour-coded: GRAND red, MAJOR green, MINOR blue, MINI violet.

**Lighting.** Emitted light rules: lightning in the sky, the lit middle reel, cyan paylines, plasma orbs and glows behind coins. Objects are lit from the top and right (measured light direction) with bright speculars.

**Ambience.** Bright, lucky and electric; a storm that feels festive rather than threatening.

**Shape language.** Round for everything of value (coins, orbs, fruit); rectangles with bevelled steel or gold frames for the board and plates; jagged lightning for energy.

**Materials.** Glossy fruit skins, polished gold (coins, bells, BAR plates), lacquered coloured plates in silver frames, blue glass reel panels, plasma and lightning.

**Typography and lettering.** Bevelled gold-to-yellow digits with a dark red outline for every value; jackpot names in gold capitals; BIG/MEGA/SUPER WIN in gold with red outlines. The platform's interface uses Roboto and Barlow Condensed (embedded web fonts).

**Motion.** Symbols play a one-second win glow; coins and the Strike Bonus orb have full state sets (appearance, fall, idle, disabled, win); lightning columns run over spinning reels; the coin pile grows in ten steps; the background flashes with lightning.

**Variants and themes.** One art set; the bonus swaps the steel board frame for a gold one and adds a respin counter. Win banners have turbo versions.

**How it is built.** Spine 3.7.94 rigs over atlas pages, several rigs sharing one atlas; frame sequences for fire, lightning and coins; bitmap fonts for values; one landscape and one portrait loading picture.

**Consistency.** Tight: two worlds (classic fruit and electric blue) kept apart by colour, the warm fruit and gold reading strongly against the blue scene. Coin Strike 2 and XXL reuse this kit (see their runs).

**What to take from it.** (1) A classic fruit set made premium by doubling every symbol and painting it glossy. (2) Keep the scene in one cool colour so the warm symbols and gold coins pop: measured 67% cool against 32% warm. (3) Colour-code jackpots on lacquered plates that sit on top of the board, framing the logo. (4) Make the feature symbol a light source (plasma orb in a gold rim): the bonus reads as energy. (5) Effects as additive frame sequences on light rigs keep the board readable on a small screen.

## Colour, measured

The game's own art (provider interface left out): mid-tone, vivid, warm and cool mixed, medium contrast · brightness 36% · saturation 84% · contrast 33% · warm 32% / cool 67% · brighter towards: top (42), right (36), top-right (34)

Palette: #1524c3 blue 24%, #0c0e64 dark blue 18%, #f69e0d orange 11%, #1171f7 blue 8%, #f65606 orange 6%, #05041e black 3%

| Art component | Units | Brightness | Saturation | Contrast | Warm / cool | Leading colours |
| --- | --- | --- | --- | --- | --- | --- |
| Backgrounds and environment | 1 | 14% | 88% | 0% | 0% / 100% | #1b24bb blue 55%, #0b0d4d dark blue 37%, #161887 blue 6% |
| Reel board | 8 | 19% | 88% | 34% | 3% / 97% | #0e0e72 dark blue 68%, #0567ec blue 10%, #0712ee blue 6% |
| Symbols | 14 | 53% | 84% | 48% | 65% / 32% | #f8a60a orange 29%, #fae953 gold 8%, #c96b0b orange 7% |
| Logo and title | 4 | 38% | 79% | 49% | 27% / 73% | #0d38f1 blue 18%, #060965 dark blue 13%, #0c18b0 blue 12% |
| Win celebrations and banners | 7 | 47% | 82% | 57% | 63% / 36% | #eab332 orange 29%, #c45f19 orange 14%, #0a0265 dark blue 12% |
| Effects | 21 | 54% | 87% | 37% | 62% / 37% | #fd6403 orange 43%, #136ff8 blue 17%, #f8a408 orange 11% |
| Game interface | 5 | 41% | 84% | 40% | 60% / 32% | #f10c01 red 13%, #0f7103 dark green 10%, #0e0269 dark blue 8% |
| Typography | 5 | 54% | 85% | 82% | 100% / 0% | #fde538 gold 34%, #7e0904 dark red 28%, #f7ab17 orange 13% |
| Provider interface (shared) | 491 | 33% | 75% | 46% | 41% / 53% | #31144c dark purple 42%, #f6b40d orange 8%, #670f08 dark red 6% |

## Backgrounds and environment

Full-screen scenes and the animated layers that sit on them.

### Night storm sky

`background` · skeleton · 93 parts · largest 2000×2000 · sheet `sheets/background.webp`

- **Role:** The backdrop behind the board.
- **Subject:** A deep blue night with lightning crackling across it.
- **Style:** Painted abstract storm.
- **Rendering:** Soft painterly background.
- **Colour:** Measured: #1b24bb, #0b0d4d, #161887 (dark, vivid, cool).
- **Lighting:** Night light: lightning flashes and blue glow light the sky.
- **Ambience:** Electric and charged.
- **Materials:** Sky, lightning.
- **Variants:** One.
- **Motion:** Idle and action: lightning flashes (motion sheet).
- **Construction:** Spine 3.7.94 rig, 23 bones, over 93 pictures.
- **Skeleton (from the file):** Spine 3.7.94 · 23 bones · 17 slots · animations: action (1.97 s), idle (25.0 s)
- **Measured:** dark, vivid, cool, low contrast, hard-edged · brightness 14% · saturation 88% · contrast 0% · warm 0% / cool 100%
- **Palette (measured):** #1b24bb blue 55%, #0b0d4d dark blue 37%, #161887 blue 6%


## Reel board

The frame, the reel backing, dividers, win lines and what holds the symbols.

### Paylines

`paylines-0` · atlas · 5 parts · largest 942×432 · sheet `sheets/paylines-0.webp`

- **Role:** The five lines drawn over the board.
- **Subject:** Thin cyan neon lines.
- **Style:** Hand-painted VFX.
- **Rendering:** Pre-rendered frame sequences and glows, additive.
- **Colour:** Measured: #67f0fb, #0accf9 (bright, vivid, cool).
- **Lighting:** Self-lit.
- **Ambience:** Lively.
- **Materials:** Light, fire, sparkle.
- **Variants:** Five lines.
- **Motion:** None of its own.
- **Construction:** 5 picture(s).
- **Measured:** bright, vivid, cool, low contrast, glow or soft effect · brightness 74% · saturation 76% · contrast 16% · warm 0% / cool 100%
- **Palette (measured):** #67f0fb cyan 52%, #0accf9 cyan 47%

### Payline (stepped)

`paylines-1` · atlas · 1 parts · largest 942×432 · sheet `sheets/paylines-1.webp`

- **Role:** One payline shape.
- **Subject:** A stepped cyan neon line.
- **Style:** Hand-painted VFX.
- **Rendering:** Pre-rendered frame sequences and glows, additive.
- **Colour:** Measured: #5fecfb, #0acefb (bright, vivid, cool).
- **Lighting:** Self-lit.
- **Ambience:** Lively.
- **Materials:** Light, fire, sparkle.
- **Variants:** One.
- **Motion:** None of its own.
- **Construction:** 1 picture(s).
- **Measured:** bright, vivid, cool, low contrast, glow or soft effect · brightness 75% · saturation 76% · contrast 12% · warm 0% / cool 100%
- **Palette (measured):** #5fecfb cyan 58%, #0acefb cyan 42%

### Active reel

`active_reel` · atlas · 1 parts · largest 293×526 · sheet `sheets/active_reel.webp`

- **Role:** The lit reel (the middle one in the screens).
- **Subject:** A blue gradient column brightening to cyan at the bottom.
- **Style:** Clean bevelled casino game interface.
- **Rendering:** Painted bevel and lettering.
- **Colour:** Measured: #0710f0, #0500a3, #045bf4 (dark, vivid, cool).
- **Lighting:** Rim glow.
- **Ambience:** Functional.
- **Materials:** Lacquer, gold.
- **Variants:** One.
- **Motion:** None of its own.
- **Construction:** 1 picture(s).
- **Measured:** dark, vivid, cool, medium contrast, hard-edged · brightness 20% · saturation 99% · contrast 57% · warm 0% / cool 100% · brighter towards: bottom (1)
- **Palette (measured):** #0710f0 blue 51%, #0500a3 blue 22%, #045bf4 blue 14%, #029dfe blue 8%, #01e1fe cyan 5%

### Reel panels

`reels` · atlas · 2 parts · largest 1080×720 · sheet `sheets/reels.webp`

- **Role:** Reel backs.
- **Subject:** Dark blue glass panels.
- **Style:** Clean bevelled casino game interface.
- **Rendering:** Painted bevel and lettering.
- **Colour:** Measured: #0e0e72, #0168e9, #0240cb (dark, vivid, cool).
- **Lighting:** Rim glow.
- **Ambience:** Functional.
- **Materials:** Lacquer, gold.
- **Variants:** One.
- **Motion:** None of its own.
- **Construction:** 2 picture(s).
- **Measured:** dark, vivid, cool, medium contrast · brightness 11% · saturation 91% · contrast 32% · warm 0% / cool 100%
- **Palette (measured):** #0e0e72 dark blue 89%, #0168e9 blue 9%, #0240cb blue 2%

### Board frame

`reels_frame` · atlas · 1 parts · largest 1080×720 · sheet `sheets/reels_frame.webp`

- **Role:** The frame of the 3x3 board.
- **Subject:** A silver metal frame with three blue grilles under the reels and side tabs.
- **Style:** Clean bevelled casino game interface.
- **Rendering:** Painted bevel and lettering.
- **Colour:** Measured: #5f6a7e, #282f50, #899daf (mid-tone, saturated, cool).
- **Lighting:** Rim glow.
- **Ambience:** Functional.
- **Materials:** Brushed steel and blue glass.
- **Variants:** One.
- **Motion:** None of its own.
- **Construction:** 1 picture(s).
- **Measured:** mid-tone, saturated, cool, medium contrast · brightness 37% · saturation 36% · contrast 49% · warm 0% / cool 100%
- **Palette (measured):** #5f6a7e blue 53%, #282f50 dark blue 20%, #899daf blue 12%, #19379b blue 7%, #2f56b8 blue 7%

### Reel panel (small)

`reels_small_mid` · atlas · 1 parts · largest 294×176 · sheet `sheets/reels_small_mid.webp`

- **Role:** A small reel back.
- **Subject:** A blue glass panel.
- **Style:** Clean bevelled casino game interface.
- **Rendering:** Painted bevel and lettering.
- **Colour:** Measured: #1863eb (mid-tone, vivid, cool).
- **Lighting:** Rim glow.
- **Ambience:** Functional.
- **Materials:** Lacquer, gold.
- **Variants:** One.
- **Motion:** None of its own.
- **Construction:** 1 picture(s).
- **Measured:** mid-tone, vivid, cool, low contrast, glow or soft effect · brightness 36% · saturation 89% · contrast 1% · warm 0% / cool 100%
- **Palette (measured):** #1863eb blue 100%

### Bonus board frame

`reels_up` · atlas · 1 parts · largest 1080×720 · sheet `sheets/reels_up.webp`

- **Role:** The board frame in the bonus (inference).
- **Subject:** A gold frame divided into nine cells.
- **Style:** Clean bevelled casino game interface.
- **Rendering:** Painted bevel and lettering.
- **Colour:** Measured: #d68110, #edc13e, #a04404 (mid-tone, vivid, warm).
- **Lighting:** Rim glow.
- **Ambience:** Functional.
- **Materials:** Gold.
- **Variants:** One.
- **Motion:** None of its own.
- **Construction:** 1 picture(s).
- **Measured:** mid-tone, vivid, warm, medium contrast, glow or soft effect · brightness 57% · saturation 87% · contrast 39% · warm 93% / cool 7% · brighter towards: bottom (1)
- **Palette (measured):** #d68110 orange 58%, #edc13e orange 26%, #a04404 brown 7%, #123bf7 blue 5%, #1e06d8 blue 2%

### Side tab

`side` · atlas · 1 parts · largest 113×48 · sheet `sheets/side.webp`

- **Role:** A small gold tab on the board frame.
- **Subject:** A gold-orange bar.
- **Style:** Clean bevelled casino game interface.
- **Rendering:** Painted bevel and lettering.
- **Colour:** Measured: #f9c404, #d86c04, #df1700 (bright, vivid, warm).
- **Lighting:** Rim glow.
- **Ambience:** Functional.
- **Materials:** Lacquer, gold.
- **Variants:** One.
- **Motion:** None of its own.
- **Construction:** 1 picture(s).
- **Measured:** bright, vivid, warm, medium contrast, hard-edged · brightness 74% · saturation 98% · contrast 28% · warm 100% / cool 0%
- **Palette (measured):** #f9c404 gold 94%, #d86c04 orange 4%, #df1700 red 2%


## Symbols

Every reel symbol: its still picture and its animated skeleton.

### Symbol page

`faces-c-0` · atlas · 139 parts · largest 843×411 · sheet `sheets/faces-c-0.webp`

- **Role:** The atlas page that holds every reel symbol still and its win frames.
- **Subject:** The fruits, bells, BAR, 777 and the 777 WILD, coloured jackpot rings, MAJOR/GRAND/MINOR/MINI words, red/green/blue/violet plates, and gold light streaks.
- **Style:** Glossy casual-game 3D-look painting, chunky and readable.
- **Rendering:** Smooth painted render with a hard silhouette, no outline, glossy speculars.
- **Colour:** Measured: #f1a80f, #faeb55, #c86b0b (mid-tone, vivid, warm).
- **Lighting:** Top light with a bright rim.
- **Ambience:** Bright and lucky.
- **Variants:** Each symbol once, with its win glow frames.
- **Motion:** Drawn by the symbol rigs.
- **Construction:** 139 picture(s).
- **Measured:** mid-tone, vivid, warm, medium contrast · brightness 50% · saturation 82% · contrast 57% · warm 73% / cool 22% · brighter towards: top-right (22), right (17), bottom-right (12)
- **Palette (measured):** #f1a80f orange 22%, #faeb55 gold 11%, #c86b0b orange 10%, #93370a brown 8%, #c50e0c red 5%, #246606 dark green 4%

### Strike Bonus symbol

`collect` · skeleton · 194 parts · largest 300×300 · sheet `sheets/collect.webp`

- **Role:** The Strike Bonus symbol: with Bonus coins on the board it starts the Coin Strike Feature, which collects all coin values (the paytable).
- **Subject:** A blue plasma orb in a gold coin rim with a gold lightning bolt over it.
- **Style:** Glossy treasure.
- **Rendering:** Painted gold with strong specular; additive flares.
- **Colour:** Measured: #0ab8fc, #045bfa, #f9bb33 (mid-tone, vivid, cool).
- **Lighting:** Top light; self-lit flares.
- **Ambience:** Rewarding.
- **Materials:** Gold rim around a blue electric orb.
- **Variants:** Counter, boost and disabled states.
- **Motion:** Many animations: appearance, fall, activation, activation_boost, idle_counter, idle_disable, idle_null and transitions (motion sheet).
- **Construction:** Spine 3.7.94 rig, 21 bones, over 194 pictures.
- **Skeleton (from the file):** Spine 3.7.94 · 21 bones · 23 slots · animations: activation (0.67 s), activation_boost (0.67 s), appearance (1.33 s), fall (1.0 s), idle_counter (3.33 s), idle_disable (3.33 s), idle_null (3.33 s), idle_null_disable (3.33 s), null_to_disable (1.0 s), win (1.0 s), win_disable (1.0 s)
- **Measured:** mid-tone, vivid, cool, medium contrast · brightness 57% · saturation 86% · contrast 55% · warm 19% / cool 81%
- **Palette (measured):** #0ab8fc cyan 33%, #045bfa blue 25%, #f9bb33 orange 13%, #43ecfe cyan 9%, #437df9 blue 6%, #daf2fe light cyan 2%

### Bonus coin

`coin` · skeleton · 38 parts · largest 352×352 · sheet `sheets/coin.webp`

- **Role:** The Bonus symbol: a coin that carries a cash value or a jackpot name; Bonus symbols on all three reels start the Bonus Game (the intro screen).
- **Subject:** A gold coin embossed with a lightning bolt, with blue glow rings and sparks.
- **Style:** Glossy treasure.
- **Rendering:** Painted gold with strong specular; additive flares.
- **Colour:** Measured: #6177fc, #172dfb, #89c8fe (mid-tone, vivid, cool).
- **Lighting:** Top light; self-lit flares.
- **Ambience:** Rewarding.
- **Materials:** Polished gold, enamel.
- **Variants:** States for appearance, fall, idle, disabled and win (and win in bonus).
- **Motion:** Seven animations: appearance, fall, idle, idle_disable, win, win_bonus, win_disable (motion sheet).
- **Construction:** Spine 3.7.94 rig, 14 bones, over 38 pictures.
- **Skeleton (from the file):** Spine 3.7.94 · 14 bones · 17 slots · animations: appearance (1.33 s), fall (1.0 s), idle (3.33 s), idle_disable (3.33 s), win (1.0 s), win_bonus (1.0 s), win_disable (1.0 s)
- **Measured:** mid-tone, vivid, cool, medium contrast · brightness 47% · saturation 67% · contrast 52% · warm 6% / cool 94%
- **Palette (measured):** #6177fc blue 46%, #172dfb blue 29%, #89c8fe light blue 11%, #8c9bfe light blue 5%, #fcec4d gold 3%, #f7f2fc light purple 2%

### WILD

`wild` · skeleton · 2 parts · largest 263×100 · sheet `sheets/wild.webp`

- **Role:** Wild symbol.
- **Subject:** The word WILD in bevelled gold on a dark red band.
- **Style:** Glossy casual-game 3D-look painting, chunky and readable.
- **Rendering:** Smooth painted render with a hard silhouette, no outline, glossy speculars.
- **Colour:** Measured: #82050b, #fee855, #fcc920 (mid-tone, vivid, warm).
- **Lighting:** Top light with a bright rim.
- **Ambience:** Bright and lucky.
- **Variants:** One.
- **Motion:** A short "win" animation.
- **Construction:** Spine 3.7.94 rig, 3 bones, over 2 pictures.
- **Notes:** The wild on the reels is the triple seven lettered WILD on the symbols page (faces-c-0); this rig carries the word and band.
- **Skeleton (from the file):** Spine 3.7.94 · 3 bones · 4 slots · animations: win (0.83 s)
- **Measured:** mid-tone, vivid, warm, medium contrast, strong highlights · brightness 39% · saturation 88% · contrast 44% · warm 100% / cool 0%
- **Palette (measured):** #82050b dark red 60%, #fee855 gold 26%, #fcc920 gold 8%, #3d0802 dark red 3%, #b17c35 orange 2%

### BAR BAR

`bar` · skeleton · 22 parts · largest 164×87 · sheet `sheets/bar.webp`

- **Role:** Classic mid-paying symbol.
- **Subject:** Two stacked gold ingot plates lettered BAR in black.
- **Style:** Glossy casual-game 3D-look painting, chunky and readable.
- **Rendering:** Smooth painted render with a hard silhouette, no outline, glossy speculars.
- **Colour:** Measured: #febe04, #fd7d02, #3c1f0c (bright, vivid, warm).
- **Lighting:** Top light with a bright rim.
- **Ambience:** Bright and lucky.
- **Materials:** Polished gold with engraved black lettering.
- **Variants:** One still; a lit win state.
- **Motion:** A "win" animation with a light sweep across the plates.
- **Construction:** Spine 3.7.94 rig, 5 bones, over 22 pictures.
- **Skeleton (from the file):** Spine 3.7.94 · 5 bones · 4 slots · animations: win (1.0 s)
- **Measured:** bright, vivid, warm, medium contrast · brightness 64% · saturation 89% · contrast 42% · warm 100% / cool 0% · brighter towards: top (1), top-left (1)
- **Palette (measured):** #febe04 orange 57%, #fd7d02 orange 13%, #3c1f0c brown 11%, #f3e073 gold 8%, #a56e25 orange 4%, #dbb040 orange 3%

### Golden bells

`bell` · skeleton · 22 parts · largest 185×178 · sheet `sheets/bell.webp`

- **Role:** Classic mid-paying symbol.
- **Subject:** Two polished gold bells with clappers.
- **Style:** Glossy casual-game 3D-look painting, chunky and readable.
- **Rendering:** Smooth painted render with a hard silhouette, no outline, glossy speculars.
- **Colour:** Measured: #fea503, #c08828, #5b2906 (bright, vivid, warm).
- **Lighting:** Top light with a bright rim.
- **Ambience:** Bright and lucky.
- **Materials:** Polished gold.
- **Variants:** One still; a glow state.
- **Motion:** A "win" animation: the bells swing a little and glow (motion sheet).
- **Construction:** Spine 3.7.94 rig, 5 bones, over 22 pictures.
- **Skeleton (from the file):** Spine 3.7.94 · 5 bones · 4 slots · animations: win (1.0 s)
- **Measured:** bright, vivid, warm, low contrast, glow or soft effect · brightness 63% · saturation 92% · contrast 23% · warm 100% / cool 0% · brighter towards: top (2)
- **Palette (measured):** #fea503 orange 70%, #c08828 orange 10%, #5b2906 brown 6%, #eace54 gold 6%, #8b4e10 brown 5%, #faf283 gold 2%

### Plums

`plum` · skeleton · 22 parts · largest 174×166 · sheet `sheets/plum.webp`

- **Role:** Low-to-mid paying fruit-machine symbol.
- **Subject:** Two violet plums with a dusty bloom and brown stalks.
- **Style:** Glossy casual-game 3D-look painting, chunky and readable.
- **Rendering:** Smooth painted render with a hard silhouette, no outline, glossy speculars.
- **Colour:** Measured: #fea503, #30196f, #5030a1 (mid-tone, vivid, warm).
- **Lighting:** Top light with a bright rim.
- **Ambience:** Bright and lucky.
- **Variants:** One still; a lit win state.
- **Motion:** A single "win" animation (1 s): a warm glow sequence flares behind the fruit and it pulses (motion sheet).
- **Construction:** Spine 3.7.94 rig, 5 bones, over 22 pictures.
- **Notes:** A doubled glossy fruit painted with a warm orange win glow (frame sequence) behind it.
- **Skeleton (from the file):** Spine 3.7.94 · 5 bones · 4 slots · animations: win (1.0 s)
- **Measured:** mid-tone, vivid, warm, low contrast, glow or soft effect · brightness 55% · saturation 89% · contrast 18% · warm 71% / cool 29% · brighter towards: top-right (2)
- **Palette (measured):** #fea503 orange 70%, #30196f dark purple 11%, #5030a1 purple 11%, #7c56d2 purple 5%

### Triple seven

`seven` · skeleton · 25 parts · largest 156×153 · sheet `sheets/seven.webp`

- **Role:** The top-paying classic symbol (inference from slot convention).
- **Subject:** Three red 7s with gold rims, overlapping.
- **Style:** Glossy casual-game 3D-look painting, chunky and readable.
- **Rendering:** Smooth painted render with a hard silhouette, no outline, glossy speculars.
- **Colour:** Measured: #fea503, #730a09, #c30b0b (mid-tone, vivid, warm).
- **Lighting:** Top light with a bright rim.
- **Ambience:** Bright and lucky.
- **Variants:** One still; a lit win state with a red glow.
- **Motion:** A "win" animation (1 s) flaring a warm glow behind the sevens (motion sheet).
- **Construction:** Spine 3.7.94 rig, 7 bones, over 25 pictures.
- **Skeleton (from the file):** Spine 3.7.94 · 7 bones · 8 slots · animations: win (1.0 s)
- **Measured:** mid-tone, vivid, warm, low contrast, glow or soft effect · brightness 52% · saturation 95% · contrast 20% · warm 100% / cool 0% · brighter towards: top (1), top-left (1), left (1)
- **Palette (measured):** #fea503 orange 64%, #730a09 dark red 14%, #c30b0b red 11%

### Cherries

`cherry` · skeleton · 22 parts · largest 161×166 · sheet `sheets/cherry.webp`

- **Role:** Low-to-mid paying fruit-machine symbol.
- **Subject:** Two pairs of deep red cherries on green stalks, water-drop speculars.
- **Style:** Glossy casual-game 3D-look painting, chunky and readable.
- **Rendering:** Smooth painted render with a hard silhouette, no outline, glossy speculars.
- **Colour:** Measured: #fea503, #9c1135, #e02b54 (mid-tone, vivid, warm).
- **Lighting:** Top light with a bright rim.
- **Ambience:** Bright and lucky.
- **Variants:** One still; a lit win state.
- **Motion:** A single "win" animation (1 s): a warm glow sequence flares behind the fruit and it pulses (motion sheet).
- **Construction:** Spine 3.7.94 rig, 5 bones, over 22 pictures.
- **Notes:** A doubled glossy fruit painted with a warm orange win glow (frame sequence) behind it.
- **Skeleton (from the file):** Spine 3.7.94 · 5 bones · 4 slots · animations: win (1.0 s)
- **Measured:** mid-tone, vivid, warm, low contrast, glow or soft effect · brightness 56% · saturation 92% · contrast 20% · warm 98% / cool 1% · brighter towards: top (2)
- **Palette (measured):** #fea503 orange 68%, #9c1135 red 15%, #e02b54 red 7%

### Grapes

`grape` · skeleton · 22 parts · largest 205×164 · sheet `sheets/grape.webp`

- **Role:** Low-to-mid paying fruit-machine symbol.
- **Subject:** Two bunches of magenta grapes with green leaves.
- **Style:** Glossy casual-game 3D-look painting, chunky and readable.
- **Rendering:** Smooth painted render with a hard silhouette, no outline, glossy speculars.
- **Colour:** Measured: #fea503, #670942, #9e1979 (mid-tone, vivid, warm).
- **Lighting:** Top light with a bright rim.
- **Ambience:** Bright and lucky.
- **Variants:** One still; a lit win state.
- **Motion:** A single "win" animation (1 s): a warm glow sequence flares behind the fruit and it pulses (motion sheet).
- **Construction:** Spine 3.7.94 rig, 5 bones, over 22 pictures.
- **Notes:** A doubled glossy fruit painted with a warm orange win glow (frame sequence) behind it.
- **Skeleton (from the file):** Spine 3.7.94 · 5 bones · 4 slots · animations: win (1.0 s)
- **Measured:** mid-tone, vivid, warm, low contrast, glow or soft effect · brightness 58% · saturation 91% · contrast 22% · warm 82% / cool 3% · brighter towards: top-left (2)
- **Palette (measured):** #fea503 orange 69%, #670942 dark magenta 7%, #9e1979 magenta 6%, #ce30ab magenta 4%, #f163df magenta 3%, #aada54 green 2%

### Lemons

`lemon` · skeleton · 23 parts · largest 177×169 · sheet `sheets/lemon.webp`

- **Role:** Low-to-mid paying fruit-machine symbol.
- **Subject:** Two whole lemons and a cut slice.
- **Style:** Glossy casual-game 3D-look painting, chunky and readable.
- **Rendering:** Smooth painted render with a hard silhouette, no outline, glossy speculars.
- **Colour:** Measured: #f7a606, #f2dd4a, #b88607 (bright, vivid, warm).
- **Lighting:** Top light with a bright rim.
- **Ambience:** Bright and lucky.
- **Variants:** One still; a lit win state.
- **Motion:** A single "win" animation (1 s): a warm glow sequence flares behind the fruit and it pulses (motion sheet).
- **Construction:** Spine 3.7.94 rig, 6 bones, over 23 pictures.
- **Notes:** A doubled glossy fruit painted with a warm orange win glow (frame sequence) behind it.
- **Skeleton (from the file):** Spine 3.7.94 · 6 bones · 6 slots · animations: win (1.0 s)
- **Measured:** bright, vivid, warm, low contrast, glow or soft effect · brightness 69% · saturation 92% · contrast 14% · warm 100% / cool 0% · brighter towards: top-left (1), top (1)
- **Palette (measured):** #f7a606 orange 79%, #f2dd4a gold 11%, #b88607 brown 6%, #fcf3a8 light gold 3%

### Oranges

`orange` · skeleton · 25 parts · largest 202×135 · sheet `sheets/orange.webp`

- **Role:** Low-to-mid paying fruit-machine symbol.
- **Subject:** Whole oranges and a cut half.
- **Style:** Glossy casual-game 3D-look painting, chunky and readable.
- **Rendering:** Smooth painted render with a hard silhouette, no outline, glossy speculars.
- **Colour:** Measured: #fda305, #e35602, #f6c452 (bright, vivid, warm).
- **Lighting:** Top light with a bright rim.
- **Ambience:** Bright and lucky.
- **Variants:** One still; a lit win state.
- **Motion:** A single "win" animation (1 s): a warm glow sequence flares behind the fruit and it pulses (motion sheet).
- **Construction:** Spine 3.7.94 rig, 6 bones, over 25 pictures.
- **Notes:** A doubled glossy fruit painted with a warm orange win glow (frame sequence) behind it.
- **Skeleton (from the file):** Spine 3.7.94 · 6 bones · 8 slots · animations: win (1.0 s)
- **Measured:** bright, vivid, warm, low contrast, glow or soft effect · brightness 63% · saturation 96% · contrast 13% · warm 100% / cool 0% · brighter towards: top (2)
- **Palette (measured):** #fda305 orange 79%, #e35602 orange 17%, #f6c452 orange 2%, #fef2b1 light gold 2%

### Watermelon

`watermelon` · skeleton · 22 parts · largest 193×178 · sheet `sheets/watermelon.webp`

- **Role:** Low-to-mid paying fruit-machine symbol.
- **Subject:** A whole striped melon and a cut red half with seeds.
- **Style:** Glossy casual-game 3D-look painting, chunky and readable.
- **Rendering:** Smooth painted render with a hard silhouette, no outline, glossy speculars.
- **Colour:** Measured: #fea502, #29500c, #61972d (bright, vivid, warm).
- **Lighting:** Top light with a bright rim.
- **Ambience:** Bright and lucky.
- **Variants:** One still; a lit win state.
- **Motion:** A single "win" animation (1 s): a warm glow sequence flares behind the fruit and it pulses (motion sheet).
- **Construction:** Spine 3.7.94 rig, 5 bones, over 22 pictures.
- **Notes:** A doubled glossy fruit painted with a warm orange win glow (frame sequence) behind it.
- **Skeleton (from the file):** Spine 3.7.94 · 5 bones · 4 slots · animations: win (1.0 s)
- **Measured:** bright, vivid, warm, low contrast, glow or soft effect · brightness 63% · saturation 91% · contrast 22% · warm 81% / cool 9% · brighter towards: top (1), top-left (1)
- **Palette (measured):** #fea502 orange 71%, #29500c dark green 8%, #61972d green 6%, #f9462d red 6%, #c8ef6e green 3%, #f4fab0 light gold 2%

### Hidden symbol mask

`hidden` · atlas · 1 parts · largest 292×176 · sheet `sheets/hidden.webp`

- **Role:** A placeholder shape for a symbol not yet revealed (inference).
- **Subject:** A flat dark blue lightning bolt silhouette.
- **Style:** None (technical piece).
- **Rendering:** Flat.
- **Colour:** Measured: #060678 (dark, vivid, cool).
- **Lighting:** None.
- **Ambience:** Neutral.
- **Materials:** None.
- **Variants:** One.
- **Motion:** None of its own.
- **Construction:** 1 picture(s).
- **Measured:** dark, vivid, cool, low contrast, hard-edged · brightness 6% · saturation 96% · contrast 1% · warm 0% / cool 100%
- **Palette (measured):** #060678 dark blue 100%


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
- **Measured:** mid-tone, vivid, warm and cool mixed, high contrast, hard-edged · brightness 46% · saturation 63% · contrast 63% · warm 40% / cool 37%
- **Palette (measured):** #262f0b black 10%, #31813e green 9%, #644648 red 8%, #6f6e8c blue 6%, #16bc11 green 5%, #9179d7 purple 5%

### Coin Strike logo

`logo` · skeleton · 63 parts · largest 342×350 · sheet `sheets/logo.webp`

- **Role:** The title over the board.
- **Subject:** COIN in gold and STRIKE in blue chrome with a lightning bolt for the I, over a gold lightning coin.
- **Style:** Bevelled casino title.
- **Rendering:** Painted gold with strong specular; additive flares.
- **Colour:** Measured: #23bafa, #54e1fb, #fbc51d (mid-tone, vivid, cool).
- **Lighting:** Top light; self-lit flares.
- **Ambience:** Rewarding.
- **Materials:** Gold and blue chrome.
- **Variants:** One, with a small icon.
- **Motion:** Idle and action: a light glint runs over the letters.
- **Construction:** Spine 3.7.94 rig, 9 bones, over 63 pictures.
- **Skeleton (from the file):** Spine 3.7.94 · 9 bones · 9 slots · animations: action (1.0 s), idle (10.0 s)
- **Measured:** mid-tone, vivid, cool, medium contrast, glow or soft effect · brightness 62% · saturation 75% · contrast 40% · warm 25% / cool 75% · brighter towards: top-left (1), top-right (1)
- **Palette (measured):** #23bafa cyan 41%, #54e1fb cyan 18%, #fbc51d gold 6%, #bf1311 red 4%

### Loading picture (landscape)

`content_landscape` · atlas · 1 parts · largest 2000×2000 · sheet `sheets/content_landscape.webp`

- **Role:** The key art shown while the game loads.
- **Subject:** The logo, three reels with lightning coins and coins with values on a deep blue burst.
- **Style:** Promotional key art.
- **Rendering:** Painted composite.
- **Colour:** Measured: #0c1dc6, #060a64, #d7a936 (mid-tone, vivid, cool).
- **Lighting:** Radiant.
- **Ambience:** Inviting.
- **Materials:** Gold and colour.
- **Variants:** One.
- **Motion:** None of its own.
- **Construction:** 1 picture(s).
- **Measured:** mid-tone, vivid, cool, medium contrast, hard-edged · brightness 33% · saturation 82% · contrast 47% · warm 22% / cool 78%
- **Palette (measured):** #0c1dc6 blue 27%, #060a64 dark blue 16%, #d7a936 orange 12%, #0d4cfa blue 8%, #02011b black 4%, #1988f1 blue 4%

### Loading picture (portrait)

`content_portrait` · atlas · 1 parts · largest 2000×2000 · sheet `sheets/content_portrait.webp`

- **Role:** The same key art for a phone held upright.
- **Subject:** The logo with a 7, reels with lightning coins and a value coin on a blue burst.
- **Style:** Promotional key art.
- **Rendering:** Painted composite.
- **Colour:** Measured: #0e3cf3, #d69926, #070c7b (mid-tone, vivid, warm and cool mixed).
- **Lighting:** Radiant.
- **Ambience:** Inviting.
- **Materials:** Gold and colour.
- **Variants:** One.
- **Motion:** None of its own.
- **Construction:** 1 picture(s).
- **Measured:** mid-tone, vivid, warm and cool mixed, medium contrast, hard-edged · brightness 43% · saturation 76% · contrast 51% · warm 32% / cool 67%
- **Palette (measured):** #0e3cf3 blue 18%, #d69926 orange 14%, #070c7b dark blue 12%, #1b86f3 blue 7%, #f2d746 gold 6%, #0f1abe blue 4%


## Win celebrations and banners

Big-win tiers, feature intro and outro banners, prize bursts.

### Big win banners

`big_win` · skeleton · 80 parts · largest 369×369 · sheet `sheets/big_win.webp`

- **Role:** The big, mega, super and grand win celebration.
- **Subject:** BIG WIN, MEGA WIN, SUPER WIN and GRAND in gold with red outline, letters, rings and a blue burst.
- **Style:** Casino win lettering over a blue light burst.
- **Rendering:** Pre-rendered frame sequences and glows, additive.
- **Colour:** Measured: #5379fb, #fce00e, #d00d06 (mid-tone, vivid, warm).
- **Lighting:** Self-lit.
- **Ambience:** Lively.
- **Materials:** Light, fire, sparkle.
- **Variants:** Big, mega, super, grand and total win, each with a turbo version.
- **Motion:** Nine animations: big_win, mega_win, super_win, grand_win, total_win1/2 and turbo versions (motion sheet).
- **Construction:** Spine 3.7.94 rig, 30 bones, over 80 pictures.
- **Skeleton (from the file):** Spine 3.7.94 · 30 bones · 31 slots · animations: big_win (14.0 s), grand_win (10.0 s), mega_win (30.0 s), super_win (21.33 s), total_win1 (6.0 s), total_win2 (11.33 s), turbo_big_win (4.67 s), turbo_mega_win (4.67 s), turbo_super_win (4.67 s)
- **Measured:** mid-tone, vivid, warm, medium contrast, strong highlights · brightness 56% · saturation 79% · contrast 60% · warm 71% / cool 29% · brighter towards: top (3)
- **Palette (measured):** #5379fb blue 20%, #fce00e gold 19%, #d00d06 red 14%, #fae37f gold 10%, #8c0d07 dark red 9%, #ed9a12 orange 6%

### Coin pile

`jp_coins_collection_back` · skeleton · 46 parts · largest 916×240 · sheet `sheets/jp_coins_collection_back.webp`

- **Role:** The heap of gold coins that grows as coins are collected (inference from its activation_0… animations).
- **Subject:** A wide mound of gold coins with flares.
- **Style:** Glossy treasure.
- **Rendering:** Painted gold with strong specular; additive flares.
- **Colour:** Measured: #e7b136, #c25d1a, #f5e074 (mid-tone, vivid, warm).
- **Lighting:** Top light; self-lit flares.
- **Ambience:** Rewarding.
- **Materials:** Polished gold, enamel.
- **Variants:** Activation states 0 to 9.
- **Motion:** Ten-plus activation animations, the pile growing step by step.
- **Construction:** Spine 3.7.94 rig, 16 bones, over 46 pictures.
- **Skeleton (from the file):** Spine 3.7.94 · 16 bones · 18 slots · animations: activation_0 (0.83 s), activation_1 (0.83 s), activation_2 (0.83 s), activation_3 (0.83 s), activation_4 (0.83 s), activation_5 (0.83 s), activation_6 (0.83 s), activation_7 (0.83 s), activation_8 (0.83 s), activation_9 (0.83 s), deactivation_0 (5.67 s), deactivation_1 (5.67 s), deactivation_2 (5.67 s), deactivation_3 (5.67 s), deactivation_4 (5.67 s), deactivation_5 (5.67 s), deactivation_6 (5.67 s), deactivation_7 (5.67 s), deactivation_8 (5.67 s), deactivation_9 (5.67 s), idle_0 (7.33 s), idle_1 (7.33 s), idle_2 (7.33 s), idle_3 (7.33 s), idle_4 (7.33 s), idle_5 (7.33 s), idle_6 (7.33 s), idle_7 (7.33 s), idle_8 (7.33 s), idle_9 (7.33 s)
- **Measured:** mid-tone, vivid, warm, medium contrast · brightness 60% · saturation 79% · contrast 53% · warm 98% / cool 2% · brighter towards: bottom-left (1), bottom (1)
- **Palette (measured):** #e7b136 orange 60%, #c25d1a orange 31%, #f5e074 gold 2%

### Jackpot collect pop-up

`bonus_collection_popup` · skeleton · 22 parts · largest 500×234 · sheet `sheets/bonus_collection_popup.webp`

- **Role:** Pop-up for a collected jackpot (inference).
- **Subject:** Blue light streaks and a glow.
- **Style:** Hand-painted VFX.
- **Rendering:** Pre-rendered frame sequences and glows, additive.
- **Colour:** Measured: #0617f7, #435aed, #7a94ef (mid-tone, vivid, cool).
- **Lighting:** Self-lit.
- **Ambience:** Lively.
- **Materials:** Light, fire, sparkle.
- **Variants:** One per jackpot (grand, major, minor, mini).
- **Motion:** Four animations, one per jackpot.
- **Construction:** Spine 3.7.94 rig, 6 bones, over 22 pictures.
- **Skeleton (from the file):** Spine 3.7.94 · 6 bones · 6 slots · animations: grand (10.33 s), major (4.33 s), mini (3.67 s), minor (3.67 s)
- **Measured:** mid-tone, vivid, cool, high contrast, glow or soft effect · brightness 32% · saturation 78% · contrast 76% · warm 0% / cool 100% · brighter towards: left (3)
- **Palette (measured):** #0617f7 blue 59%, #435aed blue 16%, #7a94ef blue 11%, #d5eafd light blue 8%, #a7c0f3 light blue 5%

### Bonus start picture

`start_bonus_game` · skeleton · 9 parts · largest 820×500 · sheet `sheets/start_bonus_game.webp`

- **Role:** The board shown when the Hold and Win starts (inference from its name).
- **Subject:** The 3x3 board with gold coins carrying values and jackpot names around a blue orb.
- **Style:** Promotional key art.
- **Rendering:** Painted composite.
- **Colour:** Measured: #0a0265, #246101, #1408b6 (dark, vivid, cool).
- **Lighting:** Radiant.
- **Ambience:** Inviting.
- **Materials:** Gold and colour.
- **Variants:** One.
- **Motion:** One animation that builds the picture.
- **Construction:** Spine 3.7.94 rig, 43 bones, over 9 pictures.
- **Skeleton (from the file):** Spine 3.7.94 · 43 bones · 46 slots · animations: animation (4.77 s)
- **Measured:** dark, vivid, cool, medium contrast, hard-edged · brightness 20% · saturation 94% · contrast 50% · warm 18% / cool 76% · brighter towards: top (3), bottom (1)
- **Palette (measured):** #0a0265 dark blue 54%, #246101 dark green 11%, #1408b6 blue 8%, #ecaf20 orange 7%

### Total win plate

`total_win` · skeleton · 5 parts · largest 381×127 · sheet `sheets/total_win.webp`

- **Role:** The banner behind the total win.
- **Subject:** A glowing orange-gold plate with TOTAL WIN lettering.
- **Style:** Hand-painted VFX.
- **Rendering:** Pre-rendered frame sequences and glows, additive.
- **Colour:** Measured: #f7c338, #e18c15, #f0f0fd (bright, vivid, warm).
- **Lighting:** Self-lit.
- **Ambience:** Lively.
- **Materials:** Light, fire, sparkle.
- **Variants:** Activation and win.
- **Motion:** Activation and win animations.
- **Construction:** Spine 3.7.94 rig, 12 bones, over 5 pictures.
- **Skeleton (from the file):** Spine 3.7.94 · 12 bones · 11 slots · animations: activation (1.0 s), win (0.67 s)
- **Measured:** bright, vivid, warm, medium contrast, hard-edged · brightness 66% · saturation 75% · contrast 45% · warm 83% / cool 16% · brighter towards: top (1)
- **Palette (measured):** #f7c338 orange 42%, #e18c15 orange 36%, #f0f0fd light blue 9%, #070b40 dark blue 2%, #b85305 brown 2%, #0a10cd blue 2%

### TOTAL WIN title

`totalwin` · atlas · 1 parts · largest 934×138 · sheet `sheets/totalwin.webp`

- **Role:** The heading of the total win summary.
- **Subject:** The words TOTAL WIN in bevelled gold with a dark outline.
- **Style:** Casino title lettering.
- **Rendering:** Bevelled glyphs with gloss and outline.
- **Colour:** Measured: #671313, #fdd715, #f2960c (mid-tone, vivid, warm).
- **Lighting:** Top highlight.
- **Ambience:** Celebratory.
- **Materials:** Coloured lacquer and gold.
- **Variants:** One.
- **Motion:** None of its own.
- **Construction:** 1 picture(s).
- **Measured:** mid-tone, vivid, warm, high contrast · brightness 49% · saturation 88% · contrast 75% · warm 100% / cool 0% · brighter towards: top (1)
- **Palette (measured):** #671313 dark red 39%, #fdd715 gold 26%, #f2960c orange 17%, #b06c21 orange 9%, #fadd47 gold 8%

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
- **Measured:** dark, vivid, neutral, low contrast, hard-edged · brightness 2% · saturation 100% · contrast 1% · warm 0% / cool 0%
- **Palette (measured):** #1e0000 black 100%


## Effects

Frame sequences, glows, particles and transitions.

### Fire and lightning frames

`faces-b-0` · atlas · 100 parts · largest 310×218 · sheet `sheets/faces-b-0.webp`

- **Role:** Frame sequences played by the effect rigs.
- **Subject:** Frames of orange flame bursts and blue lightning arcs.
- **Style:** Hand-painted VFX.
- **Rendering:** Pre-rendered frame sequences and glows, additive.
- **Colour:** Measured: #fe7702, #febe04, #1563f8 (mid-tone, vivid, warm).
- **Lighting:** Self-lit.
- **Ambience:** Lively.
- **Materials:** Light, fire, sparkle.
- **Variants:** Many frames.
- **Motion:** Played as sequences by the rigs.
- **Construction:** 100 picture(s).
- **Measured:** mid-tone, vivid, warm, medium contrast, glow or soft effect · brightness 55% · saturation 96% · contrast 31% · warm 90% / cool 10% · brighter towards: bottom (5), right (4), top (3)
- **Palette (measured):** #fe7702 orange 80%, #febe04 orange 5%, #1563f8 blue 5%, #fd330d red 3%

### Effect page A

`faces-a-0` · atlas · 3 parts · largest 177×294 · sheet `sheets/faces-a-0.webp`

- **Role:** Loose effect pieces.
- **Subject:** A blue panel frame, a red glow and a light streak.
- **Style:** Hand-painted VFX.
- **Rendering:** Pre-rendered frame sequences and glows, additive.
- **Colour:** Measured: #158dfd, #ff0101, #22c3fc (mid-tone, vivid, cool).
- **Lighting:** Self-lit.
- **Ambience:** Lively.
- **Materials:** Light, fire, sparkle.
- **Variants:** One.
- **Motion:** None of its own.
- **Construction:** 3 picture(s).
- **Measured:** mid-tone, vivid, cool, medium contrast, glow or soft effect · brightness 51% · saturation 86% · contrast 40% · warm 15% / cool 85%
- **Palette (measured):** #158dfd blue 62%, #ff0101 red 15%, #22c3fc cyan 12%, #b8edfb light cyan 10%, #4ee0f8 cyan 2%

### Fire and lightning frames

`faces-b-1` · atlas · 102 parts · largest 315×238 · sheet `sheets/faces-b-1.webp`

- **Role:** Frame sequences played by the effect rigs.
- **Subject:** Frames of orange flame bursts and blue lightning arcs.
- **Style:** Hand-painted VFX.
- **Rendering:** Pre-rendered frame sequences and glows, additive.
- **Colour:** Measured: #fe5b03, #fea407, #0c5bee (mid-tone, vivid, warm).
- **Lighting:** Self-lit.
- **Ambience:** Lively.
- **Materials:** Light, fire, sparkle.
- **Variants:** Many frames.
- **Motion:** Played as sequences by the rigs.
- **Construction:** 102 picture(s).
- **Measured:** mid-tone, vivid, warm, medium contrast, glow or soft effect · brightness 50% · saturation 96% · contrast 29% · warm 92% / cool 8% · brighter towards: right (11), left (4), top-right (2)
- **Palette (measured):** #fe5b03 orange 80%, #fea407 orange 7%, #0c5bee blue 5%

### Fire and lightning frames

`faces-b-2` · atlas · 83 parts · largest 253×237 · sheet `sheets/faces-b-2.webp`

- **Role:** Frame sequences played by the effect rigs.
- **Subject:** Frames of orange flame bursts and blue lightning arcs.
- **Style:** Hand-painted VFX.
- **Rendering:** Pre-rendered frame sequences and glows, additive.
- **Colour:** Measured: #fc7502, #0c5ff0, #fe320f (mid-tone, vivid, warm).
- **Lighting:** Self-lit.
- **Ambience:** Lively.
- **Materials:** Light, fire, sparkle.
- **Variants:** Many frames.
- **Motion:** Played as sequences by the rigs.
- **Construction:** 83 picture(s).
- **Measured:** mid-tone, vivid, warm, medium contrast, glow or soft effect · brightness 54% · saturation 94% · contrast 38% · warm 83% / cool 17% · brighter towards: bottom (14), top-right (6), left (5)
- **Palette (measured):** #fc7502 orange 70%, #0c5ff0 blue 9%, #fe320f red 6%, #fbbd06 orange 5%, #fef373 gold 2%, #d2f4fe light cyan 2%

### Reel anticipation

`reels_feature_fx` · skeleton · 4 parts · largest 564×175 · sheet `sheets/reels_feature_fx.webp`

- **Role:** The light on a reel while the feature may land.
- **Subject:** A cyan light bar and glints.
- **Style:** Hand-painted VFX.
- **Rendering:** Pre-rendered frame sequences and glows, additive.
- **Colour:** Measured: #249bfc, #0ee8fe, #7da7fd (mid-tone, vivid, cool).
- **Lighting:** Self-lit.
- **Ambience:** Lively.
- **Materials:** Light, fire, sparkle.
- **Variants:** In, loop, out, anticipation.
- **Motion:** Five animations.
- **Construction:** Spine 3.7.94 rig, 8 bones, over 4 pictures.
- **Skeleton (from the file):** Spine 3.7.94 · 8 bones · 35 slots · animations: anticipation (0.5 s), in (0.5 s), loop (0.97 s), loop_lt (0.97 s), out (0.2 s)
- **Measured:** mid-tone, vivid, cool, medium contrast, glow or soft effect · brightness 61% · saturation 82% · contrast 31% · warm 0% / cool 100%
- **Palette (measured):** #249bfc blue 65%, #0ee8fe cyan 24%, #7da7fd blue 6%, #bdd3fd light blue 4%, #ecf2fe light blue 2%

### Boost frame

`boost_feature_fx` · skeleton · 25 parts · largest 640×256 · sheet `sheets/boost_feature_fx.webp`

- **Role:** Lightning frame around a cell when coins are boosted (inference).
- **Subject:** A square frame of blue lightning.
- **Style:** Hand-painted VFX.
- **Rendering:** Pre-rendered frame sequences and glows, additive.
- **Colour:** Measured: #1481f9, #47c3fa, #d7f3fe (mid-tone, vivid, cool).
- **Lighting:** Self-lit.
- **Ambience:** Lively.
- **Materials:** Light, fire, sparkle.
- **Variants:** Collect left or right from 1, 2 or 3 cells.
- **Motion:** Six animations.
- **Construction:** Spine 3.7.94 rig, 9 bones, over 25 pictures.
- **Skeleton (from the file):** Spine 3.7.94 · 9 bones · 8 slots · animations: 1_collect_left (1.0 s), 1_collect_right (1.0 s), 2_collect_left (1.0 s), 2_collect_right (1.0 s), 3_collect_left (1.0 s), 3_collect_right (1.0 s)
- **Measured:** mid-tone, vivid, cool, medium contrast, glow or soft effect, strong highlights · brightness 61% · saturation 69% · contrast 47% · warm 0% / cool 100%
- **Palette (measured):** #1481f9 blue 52%, #47c3fa cyan 16%, #d7f3fe light cyan 16%, #91dcfb light cyan 13%

### Feature reel frame

`reels_feature_frame_fx` · skeleton · 61 parts · largest 300×320 · sheet `sheets/reels_feature_frame_fx.webp`

- **Role:** The glowing frame over two or three reels in the feature.
- **Subject:** A blue neon rectangle with bright edges.
- **Style:** Hand-painted VFX.
- **Rendering:** Pre-rendered frame sequences and glows, additive.
- **Colour:** Measured: #1259f6, #74bbf9, #b9f2ff (mid-tone, vivid, cool).
- **Lighting:** Self-lit.
- **Ambience:** Lively.
- **Materials:** Light, fire, sparkle.
- **Variants:** Two-reel and three-reel sizes.
- **Motion:** In, loop and out for each.
- **Construction:** Spine 3.7.94 rig, 11 bones, over 61 pictures.
- **Skeleton (from the file):** Spine 3.7.94 · 11 bones · 9 slots · animations: 2_reel_in (0.5 s), 2_reel_loop (0.97 s), 2_reel_out (0.5 s), 3_reel_in (0.5 s), 3_reel_loop (0.97 s), 3_reel_out (0.5 s)
- **Measured:** mid-tone, vivid, cool, medium contrast, glow or soft effect · brightness 44% · saturation 80% · contrast 42% · warm 0% / cool 100%
- **Palette (measured):** #1259f6 blue 69%, #74bbf9 blue 18%, #b9f2ff light cyan 7%, #3983f0 blue 6%

### Coin collection beam

`jp_coins_collection_feature` · skeleton · 14 parts · largest 418×551 · sheet `sheets/jp_coins_collection_feature.webp`

- **Role:** The light that runs to the pile on collection (inference).
- **Subject:** Violet and blue light shafts and frames.
- **Style:** Hand-painted VFX.
- **Rendering:** Pre-rendered frame sequences and glows, additive.
- **Colour:** Measured: #a226c7, #0a6bfd, #8715a7 (mid-tone, vivid, cool).
- **Lighting:** Self-lit.
- **Ambience:** Lively.
- **Materials:** Light, fire, sparkle.
- **Variants:** One.
- **Motion:** A deactivation animation.
- **Construction:** Spine 3.7.94 rig, 5 bones, over 14 pictures.
- **Skeleton (from the file):** Spine 3.7.94 · 5 bones · 7 slots · animations: deactivation_fx (5.67 s)
- **Measured:** mid-tone, vivid, cool, low contrast, glow or soft effect · brightness 33% · saturation 86% · contrast 16% · warm 0% / cool 99%
- **Palette (measured):** #a226c7 purple 39%, #0a6bfd blue 33%, #8715a7 purple 12%, #0432f3 blue 8%, #87a3f7 blue 4%

### Collected coin

`jp_coins_collection_coin` · skeleton · 59 parts · largest 260×260 · sheet `sheets/jp_coins_collection_coin.webp`

- **Role:** A coin flying to the pile.
- **Subject:** Gold lightning coin seen face-on and edge-on with sparks.
- **Style:** Glossy treasure.
- **Rendering:** Painted gold with strong specular; additive flares.
- **Colour:** Measured: #3379fd, #f9e634, #e7aa19 (mid-tone, vivid, warm and cool mixed).
- **Lighting:** Top light; self-lit flares.
- **Ambience:** Rewarding.
- **Materials:** Polished gold, enamel.
- **Variants:** Idle, hit, deactivation.
- **Motion:** Idle, hit_fx and deactivation_fx; spinning-coin frames.
- **Construction:** Spine 3.7.94 rig, 17 bones, over 59 pictures.
- **Skeleton (from the file):** Spine 3.7.94 · 17 bones · 23 slots · animations: deactivation_fx (5.67 s), hit_fx (0.5 s), idle (6.67 s)
- **Measured:** mid-tone, vivid, warm and cool mixed, medium contrast, strong highlights · brightness 60% · saturation 81% · contrast 54% · warm 68% / cool 32% · brighter towards: top-left (3)
- **Palette (measured):** #3379fd blue 28%, #f9e634 gold 23%, #e7aa19 orange 14%, #be670f orange 12%, #7e3107 brown 8%, #fcf88a light gold 3%

### Bonus collection

`bonus_collection` · skeleton · 130 parts · largest 300×300 · sheet `sheets/bonus_collection.webp`

- **Role:** The collect animation of coins and jackpot labels in the bonus.
- **Subject:** Gold coin, coloured jackpot rings, blue orbs and the four jackpot words.
- **Style:** Glossy treasure.
- **Rendering:** Painted gold with strong specular; additive flares.
- **Colour:** Measured: #0c4afa, #6272fd, #e4a222 (mid-tone, vivid, warm and cool mixed).
- **Lighting:** Top light; self-lit flares.
- **Ambience:** Rewarding.
- **Materials:** Polished gold, enamel.
- **Variants:** One per prize (coin, grand, major, minor, mini).
- **Motion:** Five animations.
- **Construction:** Spine 3.7.94 rig, 21 bones, over 130 pictures.
- **Skeleton (from the file):** Spine 3.7.94 · 21 bones · 23 slots · animations: coin (0.53 s), grand (10.33 s), major (4.33 s), mini (3.67 s), minor (3.67 s)
- **Measured:** mid-tone, vivid, warm and cool mixed, medium contrast · brightness 46% · saturation 78% · contrast 48% · warm 31% / cool 67% · brighter towards: bottom-right (4)
- **Palette (measured):** #0c4afa blue 31%, #6272fd blue 21%, #e4a222 orange 15%, #9b9cfd light blue 4%, #f9ecfa light magenta 2%

### Transition

`transition_screen` · skeleton · 6 parts · largest 369×369 · sheet `sheets/transition_screen.webp`

- **Role:** The flash between base game and bonus.
- **Subject:** A blue plasma ball bursting in the middle of a blue field.
- **Style:** Hand-painted VFX.
- **Rendering:** Pre-rendered frame sequences and glows, additive.
- **Colour:** Measured: #0458fe, #4285fc (mid-tone, vivid, cool).
- **Lighting:** Self-lit.
- **Ambience:** Lively.
- **Materials:** Light, fire, sparkle.
- **Variants:** One.
- **Motion:** One animation.
- **Construction:** Spine 3.7.94 rig, 13 bones, over 6 pictures.
- **Skeleton (from the file):** Spine 3.7.94 · 13 bones · 16 slots · animations: animation (2.0 s)
- **Measured:** mid-tone, vivid, cool, low contrast, glow or soft effect · brightness 35% · saturation 94% · contrast 13% · warm 0% / cool 100%
- **Palette (measured):** #0458fe blue 86%, #4285fc blue 11%

### Lightning reel

`spinification_fx` · skeleton · 145 parts · largest 200×400 · sheet `sheets/spinification_fx.webp`

- **Role:** Electric column over a spinning reel.
- **Subject:** A tall reel-sized frame of crackling blue lightning.
- **Style:** Hand-painted VFX.
- **Rendering:** Pre-rendered frame sequences and glows, additive.
- **Colour:** Measured: #5fb4fa, #0c81f8, #eefcfe (bright, vivid, cool).
- **Lighting:** Self-lit.
- **Ambience:** Lively.
- **Materials:** Light, fire, sparkle.
- **Variants:** In, loop, out.
- **Motion:** Three animations on lightning frame sequences (motion sheet).
- **Construction:** Spine 3.7.94 rig, 16 bones, over 145 pictures.
- **Skeleton (from the file):** Spine 3.7.94 · 16 bones · 11 slots · animations: in (0.67 s), loop (0.97 s), out (0.67 s)
- **Measured:** bright, vivid, cool, medium contrast, glow or soft effect, strong highlights · brightness 66% · saturation 61% · contrast 40% · warm 0% / cool 100%
- **Palette (measured):** #5fb4fa blue 43%, #0c81f8 blue 31%, #eefcfe light cyan 19%, #a8e6fb light cyan 5%

### Bonus reel spin

`bonus_reels_spin_fx` · skeleton · 4 parts · largest 540×360 · sheet `sheets/bonus_reels_spin_fx.webp`

- **Role:** The cell flash at a bonus spin start.
- **Subject:** A blue glass panel with a gold edge and streaks.
- **Style:** Hand-painted VFX.
- **Rendering:** Pre-rendered frame sequences and glows, additive.
- **Colour:** Measured: #016698, #019fed, #febd58 (mid-tone, vivid, cool).
- **Lighting:** Self-lit.
- **Ambience:** Lively.
- **Materials:** Light, fire, sparkle.
- **Variants:** One.
- **Motion:** spin_start.
- **Construction:** Spine 3.7.94 rig, 1 bones, over 4 pictures.
- **Skeleton (from the file):** Spine 3.7.94 · 1 bones · 7 slots · animations: spin_start (0.67 s)
- **Measured:** mid-tone, vivid, cool, medium contrast, glow or soft effect · brightness 48% · saturation 92% · contrast 25% · warm 26% / cool 74% · brighter towards: bottom (1)
- **Palette (measured):** #016698 dark cyan 47%, #019fed cyan 26%, #febd58 orange 18%, #fd9804 orange 6%

### Coin back light

`coin_back_light` · skeleton · 1 parts · largest 154×154 · sheet `sheets/coin_back_light.webp`

- **Role:** A glow behind a coin.
- **Subject:** A soft blue disc.
- **Style:** Hand-painted VFX.
- **Rendering:** Pre-rendered frame sequences and glows, additive.
- **Colour:** Measured: #004fec (mid-tone, vivid, cool).
- **Lighting:** Self-lit.
- **Ambience:** Lively.
- **Materials:** Light, fire, sparkle.
- **Variants:** With the coin states.
- **Motion:** Seven animations, following the coin.
- **Construction:** Spine 3.7.94 rig, 2 bones, over 1 pictures.
- **Skeleton (from the file):** Spine 3.7.94 · 2 bones · 1 slots · animations: appearance (1.33 s), fall (1.0 s), idle (3.33 s), idle_disable (3.33 s), win (1.0 s), win_bonus (1.0 s), win_disable (1.0 s)
- **Measured:** mid-tone, vivid, cool, low contrast · brightness 29% · saturation 100% · contrast 1% · warm 0% / cool 100%
- **Palette (measured):** #004fec blue 100%

### Effect page C

`faces-c-1` · atlas · 11 parts · largest 192×63 · sheet `sheets/faces-c-1.webp`

- **Role:** Loose plate frames and sparks.
- **Subject:** Gold and silver plate outlines, blue streaks and lightning flecks.
- **Style:** Hand-painted VFX.
- **Rendering:** Pre-rendered frame sequences and glows, additive.
- **Colour:** Measured: #0717f4, #59576e, #a6a6b7 (mid-tone, saturated, warm and cool mixed).
- **Lighting:** Self-lit.
- **Ambience:** Lively.
- **Materials:** Light, fire, sparkle.
- **Variants:** One.
- **Motion:** None of its own.
- **Construction:** 11 picture(s).
- **Measured:** mid-tone, saturated, warm and cool mixed, medium contrast · brightness 50% · saturation 56% · contrast 55% · warm 36% / cool 64% · brighter towards: right (2), top (1)
- **Palette (measured):** #0717f4 blue 19%, #59576e grey 15%, #a6a6b7 grey 14%, #f2ad28 orange 11%, #fcdc69 gold 11%, #c36912 orange 10%

### Coin glow (grand)

`coin_grand_back` · skeleton · 2 parts · largest 160×160 · sheet `sheets/coin_grand_back.webp`

- **Role:** Back light behind a jackpot coin.
- **Subject:** A blue plasma glow.
- **Style:** Hand-painted VFX.
- **Rendering:** Pre-rendered frame sequences and glows, additive.
- **Colour:** Measured: #666ffd, #0a19f8, #979bfe (mid-tone, vivid, cool).
- **Lighting:** Self-lit.
- **Ambience:** Lively.
- **Materials:** Light, fire, sparkle.
- **Variants:** Fall and idle.
- **Motion:** Fall and idle.
- **Construction:** Spine 3.7.94 rig, 2 bones, over 2 pictures.
- **Skeleton (from the file):** Spine 3.7.94 · 2 bones · 1 slots · animations: fall (1.0 s), idle (3.33 s)
- **Measured:** mid-tone, vivid, cool, medium contrast · brightness 42% · saturation 65% · contrast 55% · warm 0% / cool 100%
- **Palette (measured):** #666ffd blue 63%, #0a19f8 blue 24%, #979bfe light blue 10%, #f9f0fe light purple 2%

### Collect back light

`collect_back_light` · skeleton · 30 parts · largest 160×160 · sheet `sheets/collect_back_light.webp`

- **Role:** The plasma glow behind the collect orb.
- **Subject:** A violet-blue plasma disc and rings.
- **Style:** Hand-painted VFX.
- **Rendering:** Pre-rendered frame sequences and glows, additive.
- **Colour:** Measured: #b4e6fb, #77c3ea (bright, saturated, cool).
- **Lighting:** Self-lit.
- **Ambience:** Lively.
- **Materials:** Light, fire, sparkle.
- **Variants:** With the collect states.
- **Motion:** Follows the collect rig.
- **Construction:** Spine 3.7.94 rig, 4 bones, over 30 pictures.
- **Skeleton (from the file):** Spine 3.7.94 · 4 bones · 3 slots · animations: activation (0.67 s), activation_boost (0.67 s), appearance (1.33 s), fall (1.0 s), idle_counter (3.33 s), idle_disable (3.33 s), idle_null (3.33 s), idle_null_disable (3.33 s), null_to_disable (1.0 s), win (1.0 s), win_disable (1.0 s)
- **Measured:** bright, saturated, cool, low contrast, glow or soft effect, strong highlights · brightness 85% · saturation 30% · contrast 16% · warm 0% / cool 100%
- **Palette (measured):** #b4e6fb light cyan 93%, #77c3ea blue 6%

### Back light (bonus)

`back_light_bonus` · atlas · 1 parts · largest 278×287 · sheet `sheets/back_light_bonus.webp`

- **Role:** Glow under a cell in the bonus.
- **Subject:** A blue glow.
- **Style:** Hand-painted VFX.
- **Rendering:** Pre-rendered frame sequences and glows, additive.
- **Colour:** Measured: #1b7efe (mid-tone, vivid, cool).
- **Lighting:** Self-lit.
- **Ambience:** Lively.
- **Materials:** Light, fire, sparkle.
- **Variants:** One.
- **Motion:** None of its own.
- **Construction:** 1 picture(s).
- **Measured:** mid-tone, vivid, cool, low contrast, glow or soft effect · brightness 45% · saturation 89% · contrast 2% · warm 0% / cool 100%
- **Palette (measured):** #1b7efe blue 100%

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
- **Measured:** mid-tone, vivid, cool, low contrast, glow or soft effect · brightness 36% · saturation 98% · contrast 2% · warm 0% / cool 100%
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
- **Measured:** bright, muted, neutral, low contrast, glow or soft effect, strong highlights · brightness 81% · saturation 0% · contrast 17% · warm 0% / cool 0%
- **Palette (measured):** #fdfdfd white 76%, #000000 black 15%, #7b7b7b grey 3%, #d5d5d5 grey 3%, #ababab grey 2%


## Game interface

Buttons, counters and panels drawn for this game.

### GRAND jackpot plate

`grand` · skeleton · 44 parts · largest 366×180 · sheet `sheets/grand.webp`

- **Role:** The top jackpot meter above the reels.
- **Subject:** GRAND in gold on a red lacquered plate with a silver frame.
- **Style:** Clean bevelled casino game interface.
- **Rendering:** Painted bevel and lettering.
- **Colour:** Measured: #f20c01, #9b0302, #fffab4 (mid-tone, vivid, warm).
- **Lighting:** Rim glow.
- **Ambience:** Functional.
- **Materials:** Lacquer, gold.
- **Variants:** Idle and win.
- **Motion:** Idle and win animations: a flare runs across the plate on a win.
- **Construction:** Spine 3.7.94 rig, 15 bones, over 44 pictures.
- **Skeleton (from the file):** Spine 3.7.94 · 15 bones · 18 slots · animations: idle (3.0 s), win (1.0 s)
- **Measured:** mid-tone, vivid, warm, medium contrast, glow or soft effect, strong highlights · brightness 50% · saturation 80% · contrast 49% · warm 98% / cool 0% · brighter towards: bottom (1)
- **Palette (measured):** #f20c01 red 28%, #9b0302 red 17%, #fffab4 light gold 14%, #fedb63 gold 11%, #f99817 orange 10%, #fa6007 orange 9%

### Respin counter

`respin_panel` · skeleton · 52 parts · largest 481×184 · sheet `sheets/respin_panel.webp`

- **Role:** The Hold and Win respins-left panel.
- **Subject:** A blue glass bar in a gold frame with digits 1–3 and lightning sparks.
- **Style:** Clean bevelled casino game interface.
- **Rendering:** Painted bevel and lettering.
- **Colour:** Measured: #0d006a, #713a1d, #057cfa (mid-tone, vivid, warm and cool mixed).
- **Lighting:** Rim glow.
- **Ambience:** Functional.
- **Materials:** Lacquer, gold.
- **Variants:** States per respin count (1, 2, 3).
- **Motion:** Start, static and end animations for each count (motion sheet).
- **Construction:** Spine 3.7.94 rig, 14 bones, over 52 pictures.
- **Skeleton (from the file):** Spine 3.7.94 · 14 bones · 21 slots · animations: 1_end (0.5 s), 1_start (1.0 s), 1_static (0.0 s), 2_end (0.5 s), 2_start (1.0 s), 2_static (0.0 s), 3_end (0.5 s), 3_start (1.0 s), 3_static (0.0 s), end (0.5 s), start (0.5 s)
- **Measured:** mid-tone, vivid, warm and cool mixed, medium contrast · brightness 36% · saturation 81% · contrast 33% · warm 45% / cool 51% · brighter towards: top (1)
- **Palette (measured):** #0d006a dark blue 26%, #713a1d brown 16%, #057cfa blue 14%, #f1ae37 orange 11%, #3e0638 dark magenta 8%, #a7643c orange 5%

### MAJOR jackpot plate

`major` · skeleton · 4 parts · largest 366×180 · sheet `sheets/major.webp`

- **Role:** Second jackpot meter.
- **Subject:** MAJOR in gold on a green plate.
- **Style:** Clean bevelled casino game interface.
- **Rendering:** Painted bevel and lettering.
- **Colour:** Measured: #0f7103, #dea020, #052205 (mid-tone, vivid, warm and cool mixed).
- **Lighting:** Rim glow.
- **Ambience:** Functional.
- **Materials:** Lacquer, gold.
- **Variants:** Idle and win.
- **Motion:** Idle and win.
- **Construction:** Spine 3.7.94 rig, 14 bones, over 4 pictures.
- **Skeleton (from the file):** Spine 3.7.94 · 14 bones · 16 slots · animations: idle (3.0 s), win (1.0 s)
- **Measured:** mid-tone, vivid, warm and cool mixed, medium contrast · brightness 36% · saturation 94% · contrast 33% · warm 17% / cool 42%
- **Palette (measured):** #0f7103 dark green 79%, #dea020 orange 4%, #052205 black 3%, #e70102 red 2%, #b4570d brown 2%

### MINI jackpot plate

`mini` · skeleton · 4 parts · largest 366×180 · sheet `sheets/mini.webp`

- **Role:** Smallest jackpot meter.
- **Subject:** MINI in gold on a violet plate.
- **Style:** Clean bevelled casino game interface.
- **Rendering:** Painted bevel and lettering.
- **Colour:** Measured: #8302b4, #030127, #510e6a (dark, vivid, cool).
- **Lighting:** Rim glow.
- **Ambience:** Functional.
- **Materials:** Lacquer, gold.
- **Variants:** Idle and win.
- **Motion:** Idle and win.
- **Construction:** Spine 3.7.94 rig, 14 bones, over 4 pictures.
- **Skeleton (from the file):** Spine 3.7.94 · 14 bones · 14 slots · animations: idle (3.0 s), win (1.0 s)
- **Measured:** dark, vivid, cool, low contrast · brightness 20% · saturation 92% · contrast 24% · warm 10% / cool 84%
- **Palette (measured):** #8302b4 purple 75%, #030127 black 8%, #510e6a dark purple 6%

### MINOR jackpot plate

`minor` · skeleton · 4 parts · largest 366×180 · sheet `sheets/minor.webp`

- **Role:** Third jackpot meter.
- **Subject:** MINOR in gold on a blue plate.
- **Style:** Clean bevelled casino game interface.
- **Rendering:** Painted bevel and lettering.
- **Colour:** Measured: #133cc7, #0446f9, #01012f (mid-tone, vivid, cool).
- **Lighting:** Rim glow.
- **Ambience:** Functional.
- **Materials:** Lacquer, gold.
- **Variants:** Idle and win.
- **Motion:** Idle and win.
- **Construction:** Spine 3.7.94 rig, 14 bones, over 4 pictures.
- **Skeleton (from the file):** Spine 3.7.94 · 14 bones · 14 slots · animations: idle (3.0 s), win (1.0 s)
- **Measured:** mid-tone, vivid, cool, medium contrast · brightness 29% · saturation 87% · contrast 39% · warm 16% / cool 83% · brighter towards: bottom (1), top (1)
- **Palette (measured):** #133cc7 blue 59%, #0446f9 blue 10%, #01012f black 6%, #0f1f78 dark blue 4%, #b15516 orange 3%, #406476 blue 2%


## Typography

Embedded fonts and lettering.

### Orb counter font

`font_ball` · atlas · 12 parts · largest 55×68 · sheet `sheets/font_ball.webp`

- **Role:** Bitmap digits for values shown in play.
- **Subject:** Digits 0–9 with comma and point, gold to yellow fill with a dark red outline.
- **Style:** Casino bitmap font.
- **Rendering:** Bevelled glyphs with gloss and outline.
- **Colour:** Measured: #fde422, #6a160b, #f3ab1a (mid-tone, vivid, warm).
- **Lighting:** Top highlight.
- **Ambience:** Celebratory.
- **Materials:** Coloured lacquer and gold.
- **Variants:** One set.
- **Motion:** None of its own.
- **Construction:** 12 picture(s).
- **Measured:** mid-tone, vivid, warm, high contrast, strong highlights · brightness 56% · saturation 87% · contrast 80% · warm 100% / cool 0%
- **Palette (measured):** #fde422 gold 41%, #6a160b dark red 33%, #f3ab1a orange 10%, #af4b0a brown 6%, #fccc4f orange 6%

### Big win font

`font_bw` · atlas · 12 parts · largest 119×181 · sheet `sheets/font_bw.webp`

- **Role:** Bitmap digits for values shown in play.
- **Subject:** Digits 0–9 with comma and point, gold to yellow fill with a dark red outline.
- **Style:** Casino bitmap font.
- **Rendering:** Bevelled glyphs with gloss and outline.
- **Colour:** Measured: #fdeb4c, #860503, #fac01c (mid-tone, vivid, warm).
- **Lighting:** Top highlight.
- **Ambience:** Celebratory.
- **Materials:** Coloured lacquer and gold.
- **Variants:** One set.
- **Motion:** None of its own.
- **Construction:** 12 picture(s).
- **Measured:** mid-tone, vivid, warm, high contrast, strong highlights · brightness 55% · saturation 86% · contrast 82% · warm 100% / cool 0% · brighter towards: top (2)
- **Palette (measured):** #fdeb4c gold 30%, #860503 dark red 29%, #fac01c orange 21%, #e80704 red 8%, #f29713 orange 5%, #b70705 red 2%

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
- **Measured:** mid-tone, vivid, warm, high contrast, strong highlights · brightness 54% · saturation 82% · contrast 86% · warm 100% / cool 0%
- **Palette (measured):** #6d0c05 dark red 39%, #fded47 gold 37%, #f8bd15 orange 9%, #fff197 light gold 8%, #280103 black 3%, #d3924a orange 2%

### Total win font

`font_total` · atlas · 12 parts · largest 110×134 · sheet `sheets/font_total.webp`

- **Role:** Bitmap digits for values shown in play.
- **Subject:** Digits 0–9 with comma and point, gold to yellow fill with a dark red outline.
- **Style:** Casino bitmap font.
- **Rendering:** Bevelled glyphs with gloss and outline.
- **Colour:** Measured: #feea3c, #720806, #fcaa0d (mid-tone, vivid, warm).
- **Lighting:** Top highlight.
- **Ambience:** Celebratory.
- **Materials:** Coloured lacquer and gold.
- **Variants:** One set.
- **Motion:** None of its own.
- **Construction:** 12 picture(s).
- **Measured:** mid-tone, vivid, warm, high contrast, hard-edged, strong highlights · brightness 60% · saturation 82% · contrast 86% · warm 100% / cool 0%
- **Palette (measured):** #feea3c gold 44%, #720806 dark red 32%, #fcaa0d orange 12%, #fef49e light gold 6%, #fff6cc light gold 2%, #b54408 brown 2%

### Coin value font

`royal_coin` · atlas · 12 parts · largest 82×100 · sheet `sheets/royal_coin.webp`

- **Role:** Bitmap digits for values shown in play.
- **Subject:** Digits 0–9 with comma and point, gold to yellow fill with a dark red outline.
- **Style:** Casino bitmap font.
- **Rendering:** Bevelled glyphs with gloss and outline.
- **Colour:** Measured: #df050e, #ae1309, #fdcd19 (mid-tone, vivid, warm).
- **Lighting:** Top highlight.
- **Ambience:** Celebratory.
- **Materials:** Coloured lacquer and gold.
- **Variants:** One set.
- **Motion:** None of its own.
- **Construction:** 12 picture(s).
- **Measured:** mid-tone, vivid, warm, high contrast · brightness 42% · saturation 90% · contrast 72% · warm 100% / cool 0% · brighter towards: top (8)
- **Palette (measured):** #df050e red 31%, #ae1309 red 19%, #fdcd19 gold 16%, #fedc62 gold 12%, #c25f0d orange 8%, #6d0901 dark red 6%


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
- `00`: 4 parts
- `01`: 4 parts
- `02`: 2 parts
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
- `disabled`: 56 parts
- `down`: 56 parts
- `over`: 56 parts
- `up`: 56 parts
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
- `03`: 1 parts
- `04`: 1 parts
- `05`: 1 parts
- `06`: 1 parts
- `07`: 1 parts
- `08`: 1 parts
- `09`: 1 parts
- `10`: 1 parts
- `11`: 1 parts
- `12`: 1 parts
- `13`: 1 parts
- `14`: 1 parts
- `15`: 1 parts
- `16`: 1 parts
- `17`: 1 parts
- `18`: 1 parts
- `19`: 1 parts
- `20`: 1 parts
- `21`: 1 parts
- `22`: 1 parts
- `23`: 1 parts
- `24`: 1 parts
- `25`: 1 parts
- `26`: 1 parts
- `27`: 1 parts
- `28`: 1 parts
- `29`: 1 parts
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
- `32`: 1 parts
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
- The files were read as the images the game loaded, split where a sprite sheet description was found (extract.py): 5160 components cut from 960 textures, upright and unscaled.
- The art is at the size this client shipped it. Atlases carry a resize percentage (many are 50 to 69% of the source art), so the studio's working files are larger than what is here.
- Only the layout this viewport loaded was captured. A phone in portrait may load other backgrounds and sizes.
- Skeleton pictures are frames of the skeleton's own animations, drawn from the shipped parts (render_spine.py): bones, constraints, mesh deformation, clipping, colour and draw order are applied. Path constraints and two-colour tint are not, so a few effects can sit slightly off.
- Measures (palette, brightness, saturation, contrast, warm and cool, where the light sits) come from the pixels with fixed thresholds (measure.py), so two runs can be compared. Style, mood and technique are a reading by eye.
- The real game screens come from play of the same demo (the Game-GDDs capture of the same day, where one exists); they are the reference for how a character or a scene looks, and the skeleton frames are the reference for what it is built from.
- The blueprint of the whole package, piece by piece, is Art-package.md and art-package.json in the run folder.
- This is a competitor's art, kept for study inside the studio. It is a reference for direction and production method, not material to reuse.
