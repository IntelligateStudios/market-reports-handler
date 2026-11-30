# Coin Strike 2: art report

playson · run `2026-11-29-1827-playson-coin-strike-2` · captured 2026-11-29

Source: the provider's free-play demo, https://xplatformwl-lrs.box-int-54f2g.com/launch?partner=playsonsite-prod&gameName=coin_strike_2&lang=en&wl=pl_gate

**Extracted:** 6945 named components from 1232 textures in 1232 atlases; 130 Spine skeletons; 219 frame sequences (4794 frames); 12 fonts. Grouped into 616 units of art.

What is **measured** is computed from the pixels by `measure.py`. What is **read** is the analyst's reading of the sheets, with inference marked.

## Art direction (read)

Coin Strike's electric fruit machine turned hotter: the same glossy doubled fruits on a 3x4 board under a lightning night, with fire added to the lightning, a fiery Super Strike Coin that collects everything, a coin pile under the logo and a three-card buy window from blue Random Strike to gold Super Strike.

**Style.** The Coin Strike style: glossy casual-game 3D-look painting of doubled classic fruit icons against an electric kit; this game adds fire (flame bursts on line wins, a fireball behind the Super Strike Coin, gold lightning frames).

**Rendering.** Smooth painted render, hard silhouettes, no outlines; additive frame sequences (fire, lightning, smoke, a turning coin) driven by Spine 3.7 rigs.

**Colour.** Measured over the game's own art: blue 53% of hue and orange 29%, cool 55% against warm 38%, the warmest of the three Coin Strike games: #091287 dark blue 23%, #f3970f orange 14%, #060940 dark blue 12%, #0d77f8 blue 6%, #f35008 orange 3%. Mid-tone (0.41), vivid (0.80). Jackpots colour-coded as in Coin Strike.

**Lighting.** Emitted: full-screen lightning strikes when a Strike Coin lands, lit reels, plasma orbs and fire; objects top-lit (measured light from the top).

**Ambience.** Explosive and lucky: the strike moments flood the screen with lightning.

**Shape language.** Round coins and orbs; rectangular boards, plates and buy cards; jagged lightning and flame tongues.

**Materials.** Glossy fruit, polished gold, lacquered jackpot plates, blue glass, plasma, fire and lightning.

**Typography and lettering.** Gold-yellow digits with dark outlines; card titles (RANDOM, HIGH, SUPER STRIKE) in white and blue chrome; BUY BONUS, BONUS GAME, MAX WIN and TOTAL WIN in bevelled gold.

**Motion.** Symbols play win glows and fire on a line win; Strike Coins and the Super Strike Coin have full state sets; lightning columns and gold lightning frames; a turning-coin sequence; the coin pile grows.

**Variants and themes.** Three buy cards, blue to gold by tier; a Strike Coin and a fiery Super Strike Coin.

**How it is built.** Spine 3.7.94 rigs over shared atlas pages; numbered frame sequences (smoke 00–29, turning coin 30–44); eighteen paytable pictures; bitmap fonts.

**Consistency.** Built from the Coin Strike kit (the same fruit, jackpots and many effects, compared by eye), with a new logo, a 3x4 board, fire, and the buy window's own cards.

**What to take from it.** (1) Escalate a feature symbol by material: blue plasma Strike Coin, then a fiery gold Super Strike Coin. (2) Tier buy options by colour, cool blue for the cheap card to hot gold for the top one. (3) A full-screen lightning burst on the trigger symbol makes the moment without new board art. (4) Adding warm fire to a cool game shifts its measured balance (cool 55% here against 67% in Coin Strike) while keeping the brand.

## Colour, measured

The game's own art (provider interface left out): mid-tone, vivid, warm and cool mixed, medium contrast · brightness 41% · saturation 80% · contrast 35% · warm 38% / cool 55% · brighter towards: top (66), bottom (25), right (19)

Palette: #091287 dark blue 23%, #f3970f orange 14%, #060940 dark blue 12%, #0d77f8 blue 6%, #f7f9f8 light green 4%, #040313 black 4%, #f35008 orange 3%, #d2d0cb grey 3%

| Art component | Units | Brightness | Saturation | Contrast | Warm / cool | Leading colours |
| --- | --- | --- | --- | --- | --- | --- |
| Backgrounds and environment | 1 | 8% | 95% | 10% | 1% / 99% | #071289 dark blue 56%, #040732 black 43% |
| Reel board | 9 | 14% | 86% | 7% | 3% / 97% | #100e70 dark blue 80%, #0602b1 blue 5%, #041228 black 3% |
| Symbols | 20 | 59% | 72% | 44% | 48% / 40% | #faa30c orange 24%, #12c0fe cyan 14%, #0f60fd blue 13% |
| Logo and title | 5 | 42% | 77% | 52% | 52% / 46% | #f1c63a gold 19%, #050940 dark blue 18%, #081893 blue 16% |
| Win celebrations and banners | 9 | 53% | 82% | 49% | 69% / 30% | #eab532 orange 36%, #c05917 orange 12%, #140e85 dark blue 8% |
| Effects | 74 | 62% | 73% | 34% | 56% / 28% | #fb8b06 orange 30%, #dad9d7 grey 17%, #fc4e04 orange 12% |
| Game interface | 35 | 63% | 63% | 51% | 48% / 29% | #fdfefe light green 23%, #f19c0f orange 17%, #f6cb3f gold 8% |
| Typography | 8 | 55% | 77% | 80% | 84% / 16% | #fde536 gold 28%, #7e0905 dark red 21%, #f6ad16 orange 10% |
| Provider interface (shared) | 455 | 32% | 76% | 47% | 42% / 54% | #31144c dark purple 42%, #f6b40d orange 8%, #670f08 dark red 6% |

## Backgrounds and environment

Full-screen scenes and the animated layers that sit on them.

### Night storm sky

`background` · skeleton · 184 parts · largest 2650×2300 · sheet `sheets/background.webp`

- **Role:** The backdrop behind the board.
- **Subject:** A deep blue night with lightning strokes, glows and gold sparks.
- **Style:** Painted abstract storm.
- **Rendering:** Soft painterly background.
- **Colour:** Measured: #071289, #040732 (dark, vivid, cool).
- **Lighting:** Night light: lightning strokes and glows light the sky.
- **Ambience:** Electric and charged.
- **Materials:** Sky, lightning.
- **Variants:** One.
- **Motion:** Idle and action: lightning strikes across the sky (motion sheet and screens).
- **Construction:** Spine 3.7.94 rig, 44 bones, over 184 pictures.
- **Skeleton (from the file):** Spine 3.7.94 · 44 bones · 33 slots · animations: action (2.0 s), action_super_strike (2.0 s), idle (25.0 s)
- **Measured:** dark, vivid, cool, low contrast, hard-edged · brightness 8% · saturation 95% · contrast 10% · warm 1% / cool 99%
- **Palette (measured):** #071289 dark blue 56%, #040732 black 43%


## Reel board

The frame, the reel backing, dividers, win lines and what holds the symbols.

### Paylines

`paylines-0` · atlas · 5 parts · largest 942×432 · sheet `sheets/paylines-0.webp`

- **Role:** Line pictures drawn over the board.
- **Subject:** Thin cyan neon lines.
- **Style:** Hand-painted VFX.
- **Rendering:** Pre-rendered frame sequences and glows, additive.
- **Colour:** Measured: #67f0fb, #0accf9 (bright, vivid, cool).
- **Lighting:** Self-lit.
- **Ambience:** Lively.
- **Materials:** Light, fire, sparkle.
- **Variants:** Five lines on this sheet (three across, two diagonals), laid out for three rows; the game plays 8 lines on its 3x4 board (game screen 02-base), so this sheet looks carried over from Coin Strike (inference).
- **Motion:** None of its own.
- **Construction:** 5 picture(s).
- **Notes:** Read on Coin Strike 2's own sheet; the same design as in Coin Strike (compared by eye).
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
- **Notes:** Read on Coin Strike 2's own sheet; the same design as in Coin Strike (compared by eye).
- **Measured:** bright, vivid, cool, low contrast, glow or soft effect · brightness 75% · saturation 76% · contrast 12% · warm 0% / cool 100%
- **Palette (measured):** #5fecfb cyan 58%, #0acefb cyan 42%

### Active reel

`active_reel` · atlas · 1 parts · largest 296×702 · sheet `sheets/active_reel.webp`

- **Role:** The lit reel (the middle one in the screens).
- **Subject:** A blue gradient column brightening to cyan at the bottom.
- **Style:** Clean bevelled casino game interface.
- **Rendering:** Painted bevel and lettering.
- **Colour:** Measured: #04018b, #0603b7 (dark, vivid, cool).
- **Lighting:** Rim glow.
- **Ambience:** Functional.
- **Materials:** Lacquer, gold.
- **Variants:** One.
- **Motion:** None of its own.
- **Construction:** 1 picture(s).
- **Notes:** Read on Coin Strike 2's own sheet; the same design as in Coin Strike (compared by eye).
- **Measured:** dark, vivid, cool, low contrast, hard-edged · brightness 5% · saturation 99% · contrast 3% · warm 0% / cool 100%
- **Palette (measured):** #04018b dark blue 88%, #0603b7 blue 12%

### Reel panels

`reels` · atlas · 2 parts · largest 934×728 · sheet `sheets/reels.webp`

- **Role:** Reel backs.
- **Subject:** Dark blue glass panels.
- **Style:** Clean bevelled casino game interface.
- **Rendering:** Painted bevel and lettering.
- **Colour:** Measured: #110f6e (dark, vivid, cool).
- **Lighting:** Rim glow.
- **Ambience:** Functional.
- **Materials:** Lacquer, gold.
- **Variants:** One.
- **Motion:** None of its own.
- **Construction:** 2 picture(s).
- **Notes:** Read on Coin Strike 2's own sheet; the same design as in Coin Strike (compared by eye).
- **Measured:** dark, vivid, cool, low contrast, hard-edged · brightness 9% · saturation 87% · contrast 3% · warm 0% / cool 100%
- **Palette (measured):** #110f6e dark blue 100%

### Board frame

`reels_frame` · atlas · 1 parts · largest 914×758 · sheet `sheets/reels_frame.webp`

- **Role:** The frame of the 3x4 board (three reels, four rows; game screen 02-base).
- **Subject:** A silver metal frame with three blue grilles under the reels and side tabs.
- **Style:** Clean bevelled casino game interface.
- **Rendering:** Painted bevel and lettering.
- **Colour:** Measured: #656f81, #3d4558, #1b3ea6 (mid-tone, saturated, cool).
- **Lighting:** Rim glow.
- **Ambience:** Functional.
- **Materials:** Brushed steel and blue glass.
- **Variants:** One.
- **Motion:** None of its own.
- **Construction:** 1 picture(s).
- **Notes:** Read on Coin Strike 2's own sheet; the same design as in Coin Strike (compared by eye).
- **Measured:** mid-tone, saturated, cool, medium contrast · brightness 36% · saturation 36% · contrast 44% · warm 0% / cool 100%
- **Palette (measured):** #656f81 blue 53%, #3d4558 dark blue 16%, #1b3ea6 blue 14%, #141e59 dark blue 10%, #8f9fb9 blue 6%

### Panel frame

`frame` · atlas · 1 parts · largest 731×134 · sheet `sheets/frame.webp`

- **Role:** A small framed panel.
- **Subject:** A dark blue glass bar in a silver frame.
- **Style:** Clean bevelled casino game interface.
- **Rendering:** Painted bevel and lettering.
- **Colour:** Measured: #031228 (dark, vivid, cool).
- **Lighting:** Rim glow.
- **Ambience:** Functional.
- **Materials:** Lacquer, gold.
- **Variants:** One.
- **Motion:** None of its own.
- **Construction:** 1 picture(s).
- **Measured:** dark, vivid, cool, low contrast, glow or soft effect · brightness 6% · saturation 92% · contrast 0% · warm 0% / cool 100%
- **Palette (measured):** #031228 black 100%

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
- **Notes:** Read on Coin Strike 2's own sheet; the same design as in Coin Strike (compared by eye).
- **Measured:** dark, vivid, cool, low contrast, glow or soft effect · brightness 6% · saturation 99% · contrast 1% · warm 0% / cool 100%
- **Palette (measured):** #0602b5 blue 100%

### Bonus board frame

`reels_up` · atlas · 1 parts · largest 914×728 · sheet `sheets/reels_up.webp`

- **Role:** The board frame in the bonus (inference).
- **Subject:** A gold frame divided into twelve cells, three columns by four rows.
- **Style:** Clean bevelled casino game interface.
- **Rendering:** Painted bevel and lettering.
- **Colour:** Measured: #e08e11, #bc5d07, #f9e35b (mid-tone, vivid, warm).
- **Lighting:** Rim glow.
- **Ambience:** Functional.
- **Materials:** Gold.
- **Variants:** One.
- **Motion:** None of its own.
- **Construction:** 1 picture(s).
- **Notes:** Read on Coin Strike 2's own sheet; the same design as in Coin Strike (compared by eye).
- **Measured:** mid-tone, vivid, warm, high contrast · brightness 55% · saturation 90% · contrast 69% · warm 88% / cool 12% · brighter towards: bottom (1)
- **Palette (measured):** #e08e11 orange 61%, #bc5d07 orange 15%, #f9e35b gold 11%, #1b14e0 blue 7%, #1043fd blue 5%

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
- **Notes:** Read on Coin Strike 2's own sheet; the same design as in Coin Strike (compared by eye).
- **Measured:** bright, vivid, warm, medium contrast, hard-edged · brightness 74% · saturation 98% · contrast 28% · warm 100% / cool 0%
- **Palette (measured):** #f9c404 gold 94%, #d86c04 orange 4%, #df1700 red 2%


## Symbols

Every reel symbol: its still picture and its animated skeleton.

### Super Strike Coin

`super_collect_symbol` · skeleton · 256 parts · largest 352×352 · sheet `sheets/super_collect_symbol.webp`

- **Role:** The Super Strike Coin: it collects all coins, jackpots and other Strike Coins (the intro card).
- **Subject:** A blue plasma orb in a fiery gold rim, with lightning, rings and flares.
- **Style:** Glossy treasure.
- **Rendering:** Painted gold with strong specular; additive flares.
- **Colour:** Measured: #075bfe, #07c5fe, #a2a2a2 (mid-tone, vivid, warm and cool mixed).
- **Lighting:** Top light; self-lit flares.
- **Ambience:** Rewarding.
- **Materials:** Polished gold, enamel.
- **Variants:** Appearance, idle, activation and collect states.
- **Motion:** Many animations (motion sheet).
- **Construction:** Spine 3.7.94 rig, 24 bones, over 256 pictures.
- **Skeleton (from the file):** Spine 3.7.94 · 24 bones · 28 slots · animations: activation (0.5 s), activation_boost (0.67 s), activation_boost_counter (0.67 s), appearance (1.0 s), collect (0.5 s), collect_sc (0.5 s), counter_sc_last (0.5 s), fall (0.67 s), idle_counter (4.0 s), idle_counter_sc (4.0 s), idle_disable (4.0 s), idle_null (4.0 s), idle_null_inactive (4.0 s), idle_spin (1.0 s), multiplier_apply (1.5 s), multiplier_apply_main_game (1.5 s), super_collect_activation (0.5 s), super_collect_activation_collect (0.5 s), super_collect_activation_idle (1.0 s), super_collect_activation_in (0.5 s), super_collect_activation_null (0.5 s), win (1.0 s), win_disable (1.0 s), win_null (1.0 s)
- **Measured:** mid-tone, vivid, warm and cool mixed, medium contrast · brightness 60% · saturation 67% · contrast 47% · warm 28% / cool 53% · brighter towards: bottom-right (4), left (1), bottom (1)
- **Palette (measured):** #075bfe blue 21%, #07c5fe cyan 20%, #a2a2a2 grey 12%, #fdc83b orange 10%, #f79a0b orange 10%, #e3e4df white 6%

### Super Strike Coin back fire

`super_collect_symbol_background` · skeleton · 53 parts · largest 352×352 · sheet `sheets/super_collect_symbol_background.webp`

- **Role:** The fire behind the Super Strike Coin.
- **Subject:** An orange fireball, a gold ring and white smoke puffs.
- **Style:** Hand-painted VFX.
- **Rendering:** Pre-rendered frame sequences and glows, additive.
- **Colour:** Measured: #f8f8f7, #c9c9c9, #fc8b05 (bright, muted, warm and cool mixed).
- **Lighting:** Self-lit.
- **Ambience:** Lively.
- **Materials:** Light, fire, sparkle.
- **Variants:** With the coin states.
- **Motion:** Follows the coin.
- **Construction:** Spine 3.7.94 rig, 16 bones, over 53 pictures.
- **Skeleton (from the file):** Spine 3.7.94 · 16 bones · 15 slots · animations: activation (0.5 s), activation_boost (0.67 s), activation_boost_counter (0.67 s), appearance (1.0 s), collect (0.5 s), collect_sc (0.5 s), counter_sc_last (0.5 s), fall (0.67 s), idle_counter (4.0 s), idle_counter_sc (4.0 s), idle_disable (4.0 s), idle_null (4.0 s), idle_null_inactive (4.0 s), idle_spin (1.0 s), multiplier_apply (1.5 s), multiplier_apply_main_game (1.5 s), super_collect_activation (0.5 s), super_collect_activation_collect (0.5 s), super_collect_activation_idle (1.0 s), super_collect_activation_in (0.5 s), super_collect_activation_null (0.5 s), win (1.0 s), win_disable (1.0 s), win_null (1.0 s)
- **Measured:** bright, muted, warm and cool mixed, medium contrast, glow or soft effect, strong highlights · brightness 73% · saturation 22% · contrast 53% · warm 31% / cool 24%
- **Palette (measured):** #f8f8f7 white 33%, #c9c9c9 grey 19%, #fc8b05 orange 13%, #4b4b4c grey 10%, #9a9a9a grey 9%, #1b3bfe blue 3%

### Triple seven

`seven` · skeleton · 27 parts · largest 311×214 · sheet `sheets/seven.webp`

- **Role:** The top-paying classic symbol (inference from slot convention).
- **Subject:** Three red 7s with gold rims, overlapping.
- **Style:** Glossy casual-game 3D-look painting, chunky and readable.
- **Rendering:** Smooth painted render with a hard silhouette, no outline, glossy speculars.
- **Colour:** Measured: #fea502, #b61410, #6f100d (mid-tone, vivid, warm).
- **Lighting:** Top light with a bright rim.
- **Ambience:** Bright and lucky.
- **Variants:** One still; a lit win state with a red glow.
- **Motion:** A "win" animation (1 s) flaring a warm glow behind the sevens (motion sheet).
- **Construction:** Spine 3.7.94 rig, 7 bones, over 27 pictures.
- **Notes:** Read on Coin Strike 2's own sheet; the same design as in Coin Strike (compared by eye).
- **Skeleton (from the file):** Spine 3.7.94 · 7 bones · 8 slots · animations: win (1.0 s)
- **Measured:** mid-tone, vivid, warm, low contrast, glow or soft effect · brightness 43% · saturation 92% · contrast 24% · warm 100% / cool 0% · brighter towards: top (3), left (1)
- **Palette (measured):** #fea502 orange 40%, #b61410 red 34%, #6f100d dark red 10%, #ae472c red 9%, #db9147 orange 3%, #f12f31 red 2%

### BAR BAR

`bar` · skeleton · 24 parts · largest 266×194 · sheet `sheets/bar.webp`

- **Role:** Classic mid-paying symbol.
- **Subject:** Two stacked gold ingot plates lettered BAR in black.
- **Style:** Glossy casual-game 3D-look painting, chunky and readable.
- **Rendering:** Smooth painted render with a hard silhouette, no outline, glossy speculars.
- **Colour:** Measured: #febe04, #dbb648, #402510 (mid-tone, vivid, warm).
- **Lighting:** Top light with a bright rim.
- **Ambience:** Bright and lucky.
- **Materials:** Polished gold with engraved black lettering.
- **Variants:** One still; a lit win state.
- **Motion:** A "win" animation with a light sweep across the plates.
- **Construction:** Spine 3.7.94 rig, 5 bones, over 24 pictures.
- **Notes:** Read on Coin Strike 2's own sheet; the same design as in Coin Strike (compared by eye).
- **Skeleton (from the file):** Spine 3.7.94 · 5 bones · 4 slots · animations: win (1.0 s)
- **Measured:** mid-tone, vivid, warm, medium contrast · brightness 60% · saturation 80% · contrast 52% · warm 100% / cool 0% · brighter towards: top (1), top-left (1)
- **Palette (measured):** #febe04 orange 36%, #dbb648 orange 17%, #402510 brown 14%, #957234 orange 14%, #fa7f03 orange 8%, #f2e183 gold 5%

### Golden bells

`bell` · skeleton · 24 parts · largest 312×254 · sheet `sheets/bell.webp`

- **Role:** Classic mid-paying symbol.
- **Subject:** Two polished gold bells with clappers.
- **Style:** Glossy casual-game 3D-look painting, chunky and readable.
- **Rendering:** Smooth painted render with a hard silhouette, no outline, glossy speculars.
- **Colour:** Measured: #fda503, #bd872a, #6a340a (mid-tone, vivid, warm).
- **Lighting:** Top light with a bright rim.
- **Ambience:** Bright and lucky.
- **Materials:** Polished gold.
- **Variants:** One still; a glow state.
- **Motion:** A "win" animation: the bells swing a little and glow (motion sheet).
- **Construction:** Spine 3.7.94 rig, 5 bones, over 24 pictures.
- **Notes:** Read on Coin Strike 2's own sheet; the same design as in Coin Strike (compared by eye).
- **Skeleton (from the file):** Spine 3.7.94 · 5 bones · 4 slots · animations: win (1.0 s)
- **Measured:** mid-tone, vivid, warm, medium contrast · brightness 60% · saturation 86% · contrast 40% · warm 100% / cool 0% · brighter towards: top (2), top-right (2)
- **Palette (measured):** #fda503 orange 46%, #bd872a orange 20%, #6a340a brown 13%, #e4c554 gold 12%, #f6e87c gold 4%, #915615 brown 4%

### Cherries

`cherry` · skeleton · 24 parts · largest 313×240 · sheet `sheets/cherry.webp`

- **Role:** Low-to-mid paying fruit-machine symbol.
- **Subject:** Two pairs of deep red cherries on green stalks, water-drop speculars.
- **Style:** Glossy casual-game 3D-look painting, chunky and readable.
- **Rendering:** Smooth painted render with a hard silhouette, no outline, glossy speculars.
- **Colour:** Measured: #fea502, #9a1638, #c93455 (mid-tone, vivid, warm).
- **Lighting:** Top light with a bright rim.
- **Ambience:** Bright and lucky.
- **Variants:** One still; a lit win state.
- **Motion:** A single "win" animation (1 s): a warm glow sequence flares behind the fruit and it pulses (motion sheet).
- **Construction:** Spine 3.7.94 rig, 5 bones, over 24 pictures.
- **Notes:** A doubled glossy fruit painted with a warm orange win glow (frame sequence) behind it. Read on Coin Strike 2's own sheet; the same design as in Coin Strike (compared by eye).
- **Skeleton (from the file):** Spine 3.7.94 · 5 bones · 4 slots · animations: win (1.0 s)
- **Measured:** mid-tone, vivid, warm, medium contrast, glow or soft effect · brightness 47% · saturation 85% · contrast 28% · warm 97% / cool 1% · brighter towards: top (4)
- **Palette (measured):** #fea502 orange 42%, #9a1638 red 24%, #c93455 red 19%, #ee6a89 red 5%, #7b8a3b green 4%, #f9a6bc light red 2%

### Grapes

`grape` · skeleton · 24 parts · largest 316×247 · sheet `sheets/grape.webp`

- **Role:** Low-to-mid paying fruit-machine symbol.
- **Subject:** Two bunches of magenta grapes with green leaves.
- **Style:** Glossy casual-game 3D-look painting, chunky and readable.
- **Rendering:** Smooth painted render with a hard silhouette, no outline, glossy speculars.
- **Colour:** Measured: #fea502, #991c75, #d040b1 (mid-tone, vivid, warm and cool mixed).
- **Lighting:** Top light with a bright rim.
- **Ambience:** Bright and lucky.
- **Variants:** One still; a lit win state.
- **Motion:** A single "win" animation (1 s): a warm glow sequence flares behind the fruit and it pulses (motion sheet).
- **Construction:** Spine 3.7.94 rig, 5 bones, over 24 pictures.
- **Notes:** A doubled glossy fruit painted with a warm orange win glow (frame sequence) behind it. Read on Coin Strike 2's own sheet; the same design as in Coin Strike (compared by eye).
- **Skeleton (from the file):** Spine 3.7.94 · 5 bones · 4 slots · animations: win (1.0 s)
- **Measured:** mid-tone, vivid, warm and cool mixed, medium contrast · brightness 51% · saturation 83% · contrast 35% · warm 68% / cool 5% · brighter towards: top-left (4)
- **Palette (measured):** #fea502 orange 43%, #991c75 magenta 21%, #d040b1 magenta 11%, #94c149 green 6%, #ec72d5 magenta 5%, #5c0b36 dark magenta 5%

### Lemons

`lemon` · skeleton · 25 parts · largest 291×242 · sheet `sheets/lemon.webp`

- **Role:** Low-to-mid paying fruit-machine symbol.
- **Subject:** Two whole lemons and a cut slice.
- **Style:** Glossy casual-game 3D-look painting, chunky and readable.
- **Rendering:** Smooth painted render with a hard silhouette, no outline, glossy speculars.
- **Colour:** Measured: #f1a608, #f2dc53, #bb8908 (bright, vivid, warm).
- **Lighting:** Top light with a bright rim.
- **Ambience:** Bright and lucky.
- **Variants:** One still; a lit win state.
- **Motion:** A single "win" animation (1 s): a warm glow sequence flares behind the fruit and it pulses (motion sheet).
- **Construction:** Spine 3.7.94 rig, 6 bones, over 25 pictures.
- **Notes:** A doubled glossy fruit painted with a warm orange win glow (frame sequence) behind it. Read on Coin Strike 2's own sheet; the same design as in Coin Strike (compared by eye).
- **Skeleton (from the file):** Spine 3.7.94 · 6 bones · 6 slots · animations: win (1.0 s)
- **Measured:** bright, vivid, warm, low contrast · brightness 71% · saturation 87% · contrast 21% · warm 100% / cool 0% · brighter towards: top-left (1), top (1)
- **Palette (measured):** #f1a608 orange 64%, #f2dc53 gold 26%, #bb8908 orange 8%

### Oranges

`orange` · skeleton · 27 parts · largest 289×240 · sheet `sheets/orange.webp`

- **Role:** Low-to-mid paying fruit-machine symbol.
- **Subject:** Whole oranges and a cut half.
- **Style:** Glossy casual-game 3D-look painting, chunky and readable.
- **Rendering:** Smooth painted render with a hard silhouette, no outline, glossy speculars.
- **Colour:** Measured: #fc9f07, #e55a04, #f9bf55 (bright, vivid, warm).
- **Lighting:** Top light with a bright rim.
- **Ambience:** Bright and lucky.
- **Variants:** One still; a lit win state.
- **Motion:** A single "win" animation (1 s): a warm glow sequence flares behind the fruit and it pulses (motion sheet).
- **Construction:** Spine 3.7.94 rig, 6 bones, over 27 pictures.
- **Notes:** A doubled glossy fruit painted with a warm orange win glow (frame sequence) behind it. Read on Coin Strike 2's own sheet; the same design as in Coin Strike (compared by eye).
- **Skeleton (from the file):** Spine 3.7.94 · 6 bones · 8 slots · animations: win (1.0 s)
- **Measured:** bright, vivid, warm, low contrast · brightness 62% · saturation 95% · contrast 21% · warm 100% / cool 0% · brighter towards: top (2)
- **Palette (measured):** #fc9f07 orange 71%, #e55a04 orange 22%, #f9bf55 orange 6%

### Plums

`plum` · skeleton · 24 parts · largest 300×236 · sheet `sheets/plum.webp`

- **Role:** Low-to-mid paying fruit-machine symbol.
- **Subject:** Two violet plums with a dusty bloom and brown stalks.
- **Style:** Glossy casual-game 3D-look painting, chunky and readable.
- **Rendering:** Smooth painted render with a hard silhouette, no outline, glossy speculars.
- **Colour:** Measured: #fea502, #3f2584, #6240b5 (mid-tone, vivid, warm and cool mixed).
- **Lighting:** Top light with a bright rim.
- **Ambience:** Bright and lucky.
- **Variants:** One still; a lit win state.
- **Motion:** A single "win" animation (1 s): a warm glow sequence flares behind the fruit and it pulses (motion sheet).
- **Construction:** Spine 3.7.94 rig, 5 bones, over 24 pictures.
- **Notes:** A doubled glossy fruit painted with a warm orange win glow (frame sequence) behind it. Read on Coin Strike 2's own sheet; the same design as in Coin Strike (compared by eye).
- **Skeleton (from the file):** Spine 3.7.94 · 5 bones · 4 slots · animations: win (1.0 s)
- **Measured:** mid-tone, vivid, warm and cool mixed, low contrast, glow or soft effect · brightness 46% · saturation 80% · contrast 25% · warm 46% / cool 54% · brighter towards: top-right (4)
- **Palette (measured):** #fea502 orange 44%, #3f2584 purple 31%, #6240b5 purple 15%, #8965d2 purple 5%, #b28ed9 purple 2%

### Watermelon

`watermelon` · skeleton · 24 parts · largest 325×278 · sheet `sheets/watermelon.webp`

- **Role:** Low-to-mid paying fruit-machine symbol.
- **Subject:** A whole striped melon and a cut red half with seeds.
- **Style:** Glossy casual-game 3D-look painting, chunky and readable.
- **Rendering:** Smooth painted render with a hard silhouette, no outline, glossy speculars.
- **Colour:** Measured: #fea502, #46771d, #f3442c (mid-tone, vivid, warm and cool mixed).
- **Lighting:** Top light with a bright rim.
- **Ambience:** Bright and lucky.
- **Variants:** One still; a lit win state.
- **Motion:** A single "win" animation (1 s): a warm glow sequence flares behind the fruit and it pulses (motion sheet).
- **Construction:** Spine 3.7.94 rig, 5 bones, over 24 pictures.
- **Notes:** A doubled glossy fruit painted with a warm orange win glow (frame sequence) behind it. Read on Coin Strike 2's own sheet; the same design as in Coin Strike (compared by eye).
- **Skeleton (from the file):** Spine 3.7.94 · 5 bones · 4 slots · animations: win (1.0 s)
- **Measured:** mid-tone, vivid, warm and cool mixed, medium contrast · brightness 60% · saturation 84% · contrast 33% · warm 69% / cool 16% · brighter towards: top (3), top-left (1)
- **Palette (measured):** #fea502 orange 48%, #46771d dark green 16%, #f3442c red 12%, #86bc46 green 8%, #b6e16b green 5%, #f0f5a6 light gold 3%

### WILD

`wild` · skeleton · 2 parts · largest 263×100 · sheet `sheets/wild.webp`

- **Role:** Wild symbol.
- **Subject:** The word WILD in bevelled gold on a dark red band.
- **Style:** Glossy casual-game 3D-look painting, chunky and readable.
- **Rendering:** Smooth painted render with a hard silhouette, no outline, glossy speculars.
- **Colour:** Measured: #81060b, #fee856, #fcca20 (mid-tone, vivid, warm).
- **Lighting:** Top light with a bright rim.
- **Ambience:** Bright and lucky.
- **Variants:** One.
- **Motion:** A short "win" animation.
- **Construction:** Spine 3.7.94 rig, 3 bones, over 2 pictures.
- **Notes:** This rig carries the word and band; in Coin Strike the wild on the reels is the triple seven lettered WILD (its symbols page faces-c-0). Read on Coin Strike 2's own sheet; the same design as in Coin Strike (compared by eye).
- **Skeleton (from the file):** Spine 3.7.94 · 3 bones · 4 slots · animations: win (0.83 s)
- **Measured:** mid-tone, vivid, warm, medium contrast, strong highlights · brightness 39% · saturation 87% · contrast 44% · warm 100% / cool 0%
- **Palette (measured):** #81060b dark red 59%, #fee856 gold 26%, #fcca20 gold 9%, #400d03 dark red 3%, #af7934 orange 2%

### Bonus coin back light

`bonus_symbol_background` · skeleton · 31 parts · largest 180×180 · sheet `sheets/bonus_symbol_background.webp`

- **Role:** Blue light behind a Bonus coin.
- **Subject:** A blue disc and plasma frames.
- **Style:** Hand-painted VFX.
- **Rendering:** Pre-rendered frame sequences and glows, additive.
- **Colour:** Measured: #1faefe, #0b5bf8, #2becfe (mid-tone, vivid, cool).
- **Lighting:** Self-lit.
- **Ambience:** Lively.
- **Materials:** Light, fire, sparkle.
- **Variants:** With the coin states.
- **Motion:** Follows the coin.
- **Construction:** Spine 3.7.94 rig, 3 bones, over 31 pictures.
- **Skeleton (from the file):** Spine 3.7.94 · 3 bones · 2 slots · animations: appearance (1.0 s), appearance_additional (1.0 s), fall (1.0 s), idle (3.33 s), idle_disable (3.33 s), win (1.0 s), win_bonus (1.0 s), win_disable (1.0 s)
- **Measured:** mid-tone, vivid, cool, medium contrast, glow or soft effect · brightness 57% · saturation 88% · contrast 29% · warm 0% / cool 100%
- **Palette (measured):** #1faefe blue 82%, #0b5bf8 blue 11%, #2becfe cyan 7%

### Strike Coin

`collect_symbol` · skeleton · 224 parts · largest 360×256 · sheet `sheets/collect_symbol.webp`

- **Role:** The Strike Coin that collects coin values (inference from the intro card and the screens).
- **Subject:** A gold lightning bolt on a blue plasma orb inside a gold rim.
- **Style:** Glossy treasure.
- **Rendering:** Painted gold with strong specular; additive flares.
- **Colour:** Measured: #1c78fe, #08cbfe, #f79a0b (mid-tone, vivid, cool).
- **Lighting:** Top light; self-lit flares.
- **Ambience:** Rewarding.
- **Materials:** Polished gold, enamel.
- **Variants:** Appearance, idle, activation and collect states.
- **Motion:** Many animations (motion sheet).
- **Construction:** Spine 3.7.94 rig, 28 bones, over 224 pictures.
- **Skeleton (from the file):** Spine 3.7.94 · 28 bones · 30 slots · animations: activation (0.5 s), activation_boost (0.67 s), appearance (1.0 s), collect (0.5 s), fall (1.0 s), idle_counter (3.33 s), idle_disable (3.33 s), idle_null (3.33 s), idle_null_disable (3.33 s), null_to_disable (1.0 s), super_collect_activation_collect (0.5 s), super_collect_activation_idle (1.0 s), super_collect_activation_in (0.5 s), win (1.0 s), win_disable (1.0 s)
- **Measured:** mid-tone, vivid, cool, medium contrast · brightness 59% · saturation 84% · contrast 48% · warm 27% / cool 73%
- **Palette (measured):** #1c78fe blue 34%, #08cbfe cyan 21%, #f79a0b orange 11%, #fdc23d orange 9%, #51e8fe cyan 7%, #023ffe blue 5%

### Bonus coin

`bonus_symbol` · skeleton · 102 parts · largest 352×352 · sheet `sheets/bonus_symbol.webp`

- **Role:** The Bonus symbol: a gold coin with a cash value or a jackpot name.
- **Subject:** A gold coin with coloured jackpot rings (red, green, blue, violet), the four jackpot words and blue sparks.
- **Style:** Glossy treasure.
- **Rendering:** Painted gold with strong specular; additive flares.
- **Colour:** Measured: #e49b1f, #1247fe, #f9e239 (mid-tone, vivid, warm and cool mixed).
- **Lighting:** Top light; self-lit flares.
- **Ambience:** Rewarding.
- **Materials:** Polished gold, enamel.
- **Variants:** Coin and the four jackpot versions.
- **Motion:** Appearance, idle and win animations.
- **Construction:** Spine 3.7.94 rig, 12 bones, over 102 pictures.
- **Skeleton (from the file):** Spine 3.7.94 · 12 bones · 13 slots · animations: appearance (1.0 s), appearance_additional (1.0 s), fall (1.0 s), idle (3.33 s), idle_disable (3.33 s), win (1.0 s), win_bonus (1.0 s), win_disable (1.0 s)
- **Measured:** mid-tone, vivid, warm and cool mixed, high contrast, strong highlights · brightness 57% · saturation 77% · contrast 60% · warm 60% / cool 38% · brighter towards: bottom-right (5)
- **Palette (measured):** #e49b1f orange 20%, #1247fe blue 15%, #f9e239 gold 14%, #be6610 orange 9%, #5075fe blue 8%, #feed8e light gold 5%

### Strike Coin back plasma

`collect_symbol_background` · skeleton · 30 parts · largest 160×160 · sheet `sheets/collect_symbol_background.webp`

- **Role:** The plasma behind the Strike Coin.
- **Subject:** A blue plasma disc and faint rings.
- **Style:** Hand-painted VFX.
- **Rendering:** Pre-rendered frame sequences and glows, additive.
- **Colour:** Measured: #b6e6fe, #6bc6fe (bright, saturated, cool).
- **Lighting:** Self-lit.
- **Ambience:** Lively.
- **Materials:** Light, fire, sparkle.
- **Variants:** With the coin states.
- **Motion:** Follows the coin.
- **Construction:** Spine 3.7.94 rig, 4 bones, over 30 pictures.
- **Skeleton (from the file):** Spine 3.7.94 · 4 bones · 3 slots · animations: activation (0.5 s), activation_boost (0.67 s), appearance (1.0 s), collect (0.5 s), fall (1.0 s), idle_counter (3.33 s), idle_disable (3.33 s), idle_null (3.33 s), idle_null_disable (3.33 s), null_to_disable (1.0 s), super_collect_activation_collect (0.5 s), super_collect_activation_idle (1.0 s), super_collect_activation_in (0.5 s), win (1.0 s), win_disable (1.0 s)
- **Measured:** bright, saturated, cool, low contrast, glow or soft effect, strong highlights · brightness 86% · saturation 30% · contrast 17% · warm 0% / cool 100%
- **Palette (measured):** #b6e6fe light blue 92%, #6bc6fe blue 6%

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
- **Notes:** Read on Coin Strike 2's own sheet; the same design as in Coin Strike (compared by eye).
- **Measured:** dark, vivid, cool, low contrast, hard-edged · brightness 6% · saturation 96% · contrast 1% · warm 0% / cool 100%
- **Palette (measured):** #060678 dark blue 100%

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
- **Notes:** Read on Coin Strike 2's own sheet; the same design as in Coin Strike XXL (compared by eye).
- **Measured:** dark, vivid, warm, medium contrast, hard-edged · brightness 27% · saturation 88% · contrast 55% · warm 100% / cool 0% · brighter towards: top (1)
- **Palette (measured):** #b90b0a red 51%, #6e0c08 dark red 16%, #db9054 orange 11%, #ba393b red 8%, #f22428 red 5%, #94421c brown 4%

### Seven WILD (paytable)

`slide_2` · atlas · 1 parts · largest 288×153 · sheet `sheets/slide_2.webp`

- **Role:** The wild as the paytable shows it.
- **Subject:** The triple seven lettered WILD in gold.
- **Style:** Glossy casual-game 3D-look painting, chunky and readable.
- **Rendering:** Smooth painted render with a hard silhouette, no outline, glossy speculars.
- **Colour:** Measured: #7f0f0b, #ce0e0f, #fde048 (mid-tone, vivid, warm).
- **Lighting:** Top light with a bright rim.
- **Ambience:** Bright and lucky.
- **Variants:** One.
- **Motion:** None of its own.
- **Construction:** 1 picture(s).
- **Notes:** Read on Coin Strike 2's own sheet; the same design as in Coin Strike XXL (compared by eye).
- **Measured:** mid-tone, vivid, warm, high contrast, hard-edged · brightness 39% · saturation 84% · contrast 80% · warm 100% / cool 0% · brighter towards: bottom (1)
- **Palette (measured):** #7f0f0b dark red 33%, #ce0e0f red 20%, #fde048 gold 20%, #bd713c orange 9%, #d2353b red 9%, #963c1e red 3%

### High value coins

`high_value_symbols` · atlas · 1 parts · largest 542×200 · sheet `sheets/high_value_symbols.webp`

- **Role:** Picture of high value coins for the buy card.
- **Subject:** A 5–15 gold coin and a GRAND coin with a stack of coloured rings.
- **Style:** Glossy treasure.
- **Rendering:** Painted gold with strong specular; additive flares.
- **Colour:** Measured: #e2a627, #ae611c, #b70d05 (mid-tone, vivid, warm).
- **Lighting:** Top light; self-lit flares.
- **Ambience:** Rewarding.
- **Materials:** Polished gold, enamel.
- **Variants:** One.
- **Motion:** None of its own.
- **Construction:** 1 picture(s).
- **Measured:** mid-tone, vivid, warm, high contrast, hard-edged · brightness 54% · saturation 78% · contrast 81% · warm 91% / cool 7% · brighter towards: top-left (1)
- **Palette (measured):** #e2a627 orange 37%, #ae611c orange 19%, #b70d05 red 9%, #faea47 gold 8%, #7a1b09 dark red 5%, #fdf5d5 light gold 4%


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
- **Notes:** Read on Coin Strike 2's own sheet; the same design as in Coin Strike (compared by eye).
- **Measured:** mid-tone, vivid, warm and cool mixed, high contrast, hard-edged · brightness 46% · saturation 63% · contrast 63% · warm 40% / cool 37%
- **Palette (measured):** #262f0b black 10%, #31813e green 9%, #644648 red 8%, #6f6e8c blue 6%, #16bc11 green 5%, #9179d7 purple 5%

### Coin Strike 2 logo

`logo` · skeleton · 16 parts · largest 342×350 · sheet `sheets/logo.webp`

- **Role:** The title over the board.
- **Subject:** COIN in gold over STRIKE in blue chrome with a big red 2, on a gold lightning coin.
- **Style:** Bevelled casino title.
- **Rendering:** Painted gold with strong specular; additive flares.
- **Colour:** Measured: #f4d485, #c31111, #475774 (mid-tone, vivid, warm and cool mixed).
- **Lighting:** Top light; self-lit flares.
- **Ambience:** Rewarding.
- **Materials:** Gold, blue chrome, red lacquer.
- **Variants:** One.
- **Motion:** Idle and action glints.
- **Construction:** Spine 3.7.94 rig, 8 bones, over 16 pictures.
- **Skeleton (from the file):** Spine 3.7.94 · 8 bones · 9 slots · animations: action (1.0 s), idle (9.0 s)
- **Measured:** mid-tone, vivid, warm and cool mixed, high contrast, strong highlights · brightness 53% · saturation 65% · contrast 68% · warm 53% / cool 47% · brighter towards: top-left (1), top-right (1)
- **Palette (measured):** #f4d485 orange 13%, #c31111 red 11%, #475774 blue 10%, #de8f4f orange 8%, #0c75f0 blue 8%, #eafbf3 light green 7%

### Loading picture (landscape)

`content_landscape` · atlas · 1 parts · largest 2000×2100 · sheet `sheets/content_landscape.webp`

- **Role:** Key art while loading.
- **Subject:** The logo, a lightning coin, reels and value coins on deep blue.
- **Style:** Promotional key art.
- **Rendering:** Painted composite.
- **Colour:** Measured: #081794, #030739, #f0c741 (mid-tone, vivid, warm and cool mixed).
- **Lighting:** Radiant.
- **Ambience:** Inviting.
- **Materials:** Gold and colour.
- **Variants:** One.
- **Motion:** None of its own.
- **Construction:** 1 picture(s).
- **Measured:** mid-tone, vivid, warm and cool mixed, medium contrast, hard-edged · brightness 39% · saturation 78% · contrast 50% · warm 46% / cool 54%
- **Palette (measured):** #081794 blue 20%, #030739 black 16%, #f0c741 gold 16%, #bd803f orange 9%, #e7991b orange 8%, #070e67 dark blue 4%

### Loading picture (portrait)

`content_portrait` · atlas · 1 parts · largest 2000×2100 · sheet `sheets/content_portrait.webp`

- **Role:** Key art for upright phones.
- **Subject:** The logo over a board of coins and value coins below on deep blue.
- **Style:** Promotional key art.
- **Rendering:** Painted composite.
- **Colour:** Measured: #f2c839, #06093f, #d28827 (mid-tone, vivid, warm and cool mixed).
- **Lighting:** Radiant.
- **Ambience:** Inviting.
- **Materials:** Gold and colour.
- **Variants:** One.
- **Motion:** None of its own.
- **Construction:** 1 picture(s).
- **Measured:** mid-tone, vivid, warm and cool mixed, medium contrast, hard-edged · brightness 45% · saturation 76% · contrast 53% · warm 59% / cool 39%
- **Palette (measured):** #f2c839 gold 21%, #06093f dark blue 18%, #d28827 orange 16%, #09188c dark blue 11%, #975532 orange 7%, #0746ca blue 3%

### BONUS GAME title

`bonus_popup_title` · atlas · 1 parts · largest 916×210 · sheet `sheets/bonus_popup_title.webp`

- **Role:** Title of the bonus.
- **Subject:** BONUS GAME in gold.
- **Style:** Casino bitmap font.
- **Rendering:** Bevelled glyphs with gloss and outline.
- **Colour:** Measured: #3b4661, #fae30e, #f2ac12 (mid-tone, vivid, warm).
- **Lighting:** Top highlight.
- **Ambience:** Celebratory.
- **Materials:** Coloured lacquer and gold.
- **Variants:** One.
- **Motion:** None of its own.
- **Construction:** 1 picture(s).
- **Measured:** mid-tone, vivid, warm, high contrast, hard-edged, strong highlights · brightness 55% · saturation 70% · contrast 71% · warm 70% / cool 29%
- **Palette (measured):** #3b4661 blue 34%, #fae30e gold 30%, #f2ac12 orange 11%, #8f270e red 6%, #8c6f44 orange 6%, #f3e150 gold 5%


## Win celebrations and banners

Big-win tiers, feature intro and outro banners, prize bursts.

### Total win plate

`total_win_panel` · skeleton · 39 parts · largest 381×127 · sheet `sheets/total_win_panel.webp`

- **Role:** The banner behind the total win.
- **Subject:** A glowing orange-gold plate with flares and lightning.
- **Style:** Hand-painted VFX.
- **Rendering:** Pre-rendered frame sequences and glows, additive.
- **Colour:** Measured: #ee9516, #facc41, #fff395 (bright, vivid, warm).
- **Lighting:** Self-lit.
- **Ambience:** Lively.
- **Materials:** Light, fire, sparkle.
- **Variants:** Activation and win.
- **Motion:** Several animations (motion sheet).
- **Construction:** Spine 3.7.94 rig, 14 bones, over 39 pictures.
- **Skeleton (from the file):** Spine 3.7.94 · 14 bones · 13 slots · animations: activation (1.0 s), win (0.67 s)
- **Measured:** bright, vivid, warm, medium contrast · brightness 67% · saturation 81% · contrast 37% · warm 100% / cool 0%
- **Palette (measured):** #ee9516 orange 51%, #facc41 gold 28%, #fff395 light gold 9%, #fe1001 red 6%, #c15e09 orange 3%

### Jackpot collection

`jackpot_symbol_collection` · skeleton · 82 parts · largest 300×300 · sheet `sheets/jackpot_symbol_collection.webp`

- **Role:** The collection of a jackpot coin.
- **Subject:** A gold coin in a blue light burst with jackpot rings and words.
- **Style:** Glossy treasure.
- **Rendering:** Painted gold with strong specular; additive flares.
- **Colour:** Measured: #157efc, #b22705, #e89c16 (mid-tone, vivid, warm and cool mixed).
- **Lighting:** Top light; self-lit flares.
- **Ambience:** Rewarding.
- **Materials:** Polished gold, enamel.
- **Variants:** Per jackpot.
- **Motion:** Collection animations.
- **Construction:** Spine 3.7.94 rig, 20 bones, over 82 pictures.
- **Skeleton (from the file):** Spine 3.7.94 · 20 bones · 23 slots · animations: grand (10.33 s), major (4.33 s), mini (2.0 s), minor (2.0 s)
- **Measured:** mid-tone, vivid, warm and cool mixed, medium contrast, strong highlights · brightness 53% · saturation 81% · contrast 40% · warm 50% / cool 46% · brighter towards: top (1), top-right (1)
- **Palette (measured):** #157efc blue 33%, #b22705 red 10%, #e89c16 orange 9%, #fde88f light gold 8%, #f9db17 gold 8%, #fefcf4 light gold 6%

### Jackpot collect pop-up

`jackpot_symbol_collection_popup` · skeleton · 23 parts · largest 400×400 · sheet `sheets/jackpot_symbol_collection_popup.webp`

- **Role:** Pop-up for a collected jackpot (inference).
- **Subject:** Blue light streaks.
- **Style:** Hand-painted VFX.
- **Rendering:** Pre-rendered frame sequences and glows, additive.
- **Colour:** Measured: #0617f7, #0268fc, #435ced (mid-tone, vivid, cool).
- **Lighting:** Self-lit.
- **Ambience:** Lively.
- **Materials:** Light, fire, sparkle.
- **Variants:** Per jackpot.
- **Motion:** Pop-up animations.
- **Construction:** Spine 3.7.94 rig, 6 bones, over 23 pictures.
- **Skeleton (from the file):** Spine 3.7.94 · 6 bones · 6 slots · animations: grand (10.33 s), major (4.33 s), mini (2.0 s), minor (2.0 s)
- **Measured:** mid-tone, vivid, cool, high contrast, glow or soft effect · brightness 33% · saturation 81% · contrast 65% · warm 0% / cool 100% · brighter towards: left (3)
- **Palette (measured):** #0617f7 blue 51%, #0268fc blue 14%, #435ced blue 13%, #7a94ee blue 10%, #d6eafc light blue 7%, #a7c0f3 light blue 4%

### Bonus start picture

`start_bonus_game` · skeleton · 28 parts · largest 820×682 · sheet `sheets/start_bonus_game.webp`

- **Role:** The board shown when the Hold and Win starts (inference).
- **Subject:** A board of gold coins with values, a blue orb with 7 and a Strike Coin, and the digits, values and x5 used on it.
- **Style:** Promotional key art.
- **Rendering:** Painted composite.
- **Colour:** Measured: #140e85, #fce505, #eeaa0f (mid-tone, vivid, warm and cool mixed).
- **Lighting:** Radiant.
- **Ambience:** Inviting.
- **Materials:** Gold and colour.
- **Variants:** One.
- **Motion:** One animation that builds the picture.
- **Construction:** Spine 3.7.94 rig, 61 bones, over 28 pictures.
- **Skeleton (from the file):** Spine 3.7.94 · 61 bones · 71 slots · animations: collect_super_collect_1 (7.0 s), collect_super_collect_2 (7.0 s), super_collect (7.0 s)
- **Measured:** mid-tone, vivid, warm and cool mixed, medium contrast · brightness 37% · saturation 90% · contrast 43% · warm 41% / cool 56% · brighter towards: top (11)
- **Palette (measured):** #140e85 dark blue 36%, #fce505 gold 13%, #eeaa0f orange 9%, #0e81ee blue 8%, #226401 dark green 6%, #0e105c dark blue 5%

### Coin pile

`feature_collection_back` · skeleton · 107 parts · largest 936×252 · sheet `sheets/feature_collection_back.webp`

- **Role:** The heap of gold coins that grows behind the logo (inference from its frames and the screens).
- **Subject:** A mound of gold coins and many growth frames.
- **Style:** Glossy treasure.
- **Rendering:** Painted gold with strong specular; additive flares.
- **Colour:** Measured: #e8b337, #c15b19, #e78314 (bright, vivid, warm).
- **Lighting:** Top light; self-lit flares.
- **Ambience:** Rewarding.
- **Materials:** Polished gold, enamel.
- **Variants:** Growth steps.
- **Motion:** Activation animations, the pile growing.
- **Construction:** Spine 3.7.94 rig, 20 bones, over 107 pictures.
- **Skeleton (from the file):** Spine 3.7.94 · 20 bones · 26 slots · animations: activation_0 (1.0 s), activation_1 (1.0 s), activation_2 (1.0 s), activation_3 (1.0 s), activation_4 (1.0 s), activation_5 (1.0 s), activation_6 (1.0 s), activation_7 (1.0 s), activation_8 (1.0 s), activation_9 (1.0 s), extra_bonus_feature_0 (5.67 s), extra_bonus_feature_1 (5.67 s), extra_bonus_feature_2 (5.67 s), extra_bonus_feature_3 (5.67 s), extra_bonus_feature_4 (5.67 s), extra_bonus_feature_5 (5.67 s), extra_bonus_feature_6 (5.67 s), extra_bonus_feature_7 (5.67 s), extra_bonus_feature_8 (5.67 s), extra_bonus_feature_9 (5.67 s), hit_fx (0.5 s), idle_0 (7.0 s), idle_1 (7.0 s), idle_2 (7.0 s), idle_3 (7.0 s), idle_4 (7.0 s), idle_5 (7.0 s), idle_6 (7.0 s), idle_7 (7.0 s), idle_8 (7.0 s), idle_9 (7.0 s)
- **Measured:** bright, vivid, warm, medium contrast · brightness 64% · saturation 78% · contrast 48% · warm 99% / cool 1% · brighter towards: bottom-left (1), bottom (1)
- **Palette (measured):** #e8b337 orange 65%, #c15b19 orange 21%, #e78314 orange 6%, #f6e37a gold 3%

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
- **Notes:** Read on Coin Strike 2's own sheet; the same design as in Coin Strike (compared by eye).
- **Skeleton (from the file):** Spine 3.7.94 · 30 bones · 31 slots · animations: big_win (13.0 s), mega_win (29.0 s), super_win (20.33 s), total_win1 (5.0 s), total_win2 (5.67 s), total_win3 (8.33 s), turbo_big_win (4.0 s), turbo_mega_win (4.0 s), turbo_super_win (4.0 s)
- **Measured:** mid-tone, vivid, warm and cool mixed, medium contrast · brightness 53% · saturation 77% · contrast 52% · warm 42% / cool 57% · brighter towards: top (3), bottom-right (1), left (1)
- **Palette (measured):** #5f7dfa blue 30%, #fce00d gold 15%, #098dfd blue 11%, #970b07 red 10%, #0919f4 blue 7%, #a3c1fc light blue 6%

### MAX WIN title

`maxwin` · atlas · 1 parts · largest 894×316 · sheet `sheets/maxwin.webp`

- **Role:** Shown when the top win is reached (inference).
- **Subject:** MAX WIN in bevelled gold with a red edge.
- **Style:** Casino bitmap font.
- **Rendering:** Bevelled glyphs with gloss and outline.
- **Colour:** Measured: #990d09, #f9db08, #eba00e (mid-tone, vivid, warm).
- **Lighting:** Top highlight.
- **Ambience:** Celebratory.
- **Materials:** Coloured lacquer and gold.
- **Variants:** One.
- **Motion:** None of its own.
- **Construction:** 1 picture(s).
- **Measured:** mid-tone, vivid, warm, high contrast, hard-edged · brightness 51% · saturation 90% · contrast 78% · warm 99% / cool 0%
- **Palette (measured):** #990d09 red 38%, #f9db08 gold 34%, #eba00e orange 8%, #b9531a orange 6%, #f3d24f gold 5%, #d68b45 orange 4%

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
- **Notes:** Read on Coin Strike 2's own sheet; the same design as in Coin Strike (compared by eye).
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
- **Notes:** Read on Coin Strike 2's own sheet; the same design as in Coin Strike (compared by eye).
- **Measured:** dark, vivid, neutral, low contrast, hard-edged · brightness 2% · saturation 100% · contrast 1% · warm 0% / cool 0%
- **Palette (measured):** #1e0000 black 100%


## Effects

Frame sequences, glows, particles and transitions.

### Fire and lightning frames

`other-0` · atlas · 123 parts · largest 308×226 · sheet `sheets/other-0.webp`

- **Role:** Frame sequences for the effect rigs.
- **Subject:** Orange flame bursts, fire arcs and blue lightning strokes, frame by frame.
- **Style:** Hand-painted VFX.
- **Rendering:** Pre-rendered frame sequences and glows, additive.
- **Colour:** Measured: #fc7503, #1062f0, #4b98f4 (mid-tone, vivid, warm and cool mixed).
- **Lighting:** Self-lit.
- **Ambience:** Lively.
- **Materials:** Light, fire, sparkle.
- **Variants:** Many frames.
- **Motion:** Played as sequences by the rigs.
- **Construction:** 123 picture(s).
- **Measured:** mid-tone, vivid, warm and cool mixed, medium contrast, glow or soft effect · brightness 53% · saturation 86% · contrast 47% · warm 50% / cool 50% · brighter towards: left (8), bottom (2), top (2)
- **Palette (measured):** #fc7503 orange 38%, #1062f0 blue 30%, #4b98f4 blue 8%, #86cafa light blue 6%, #c5f2fe light cyan 5%, #fdc20a gold 4%

### Fire and lightning frames

`other-1` · atlas · 22 parts · largest 361×166 · sheet `sheets/other-1.webp`

- **Role:** Frame sequences for the effect rigs.
- **Subject:** Orange flame bursts, fire arcs and blue lightning strokes, frame by frame.
- **Style:** Hand-painted VFX.
- **Rendering:** Pre-rendered frame sequences and glows, additive.
- **Colour:** Measured: #fe7f02, #fd4401, #fec903 (mid-tone, vivid, warm).
- **Lighting:** Self-lit.
- **Ambience:** Lively.
- **Materials:** Light, fire, sparkle.
- **Variants:** Many frames.
- **Motion:** Played as sequences by the rigs.
- **Construction:** 22 picture(s).
- **Measured:** mid-tone, vivid, warm, medium contrast, glow or soft effect · brightness 56% · saturation 99% · contrast 27% · warm 100% / cool 0% · brighter towards: right (2)
- **Palette (measured):** #fe7f02 orange 89%, #fd4401 orange 8%, #fec903 gold 2%

### Fire and lightning frames

`other-2` · atlas · 22 parts · largest 315×238 · sheet `sheets/other-2.webp`

- **Role:** Frame sequences for the effect rigs.
- **Subject:** Orange flame bursts, fire arcs and blue lightning strokes, frame by frame.
- **Style:** Hand-painted VFX.
- **Rendering:** Pre-rendered frame sequences and glows, additive.
- **Colour:** Measured: #fe7302, #febd05, #fd320b (mid-tone, vivid, warm).
- **Lighting:** Self-lit.
- **Ambience:** Lively.
- **Materials:** Light, fire, sparkle.
- **Variants:** Many frames.
- **Motion:** Played as sequences by the rigs.
- **Construction:** 22 picture(s).
- **Measured:** mid-tone, vivid, warm, medium contrast, glow or soft effect · brightness 54% · saturation 98% · contrast 28% · warm 100% / cool 0% · brighter towards: right (3), bottom (1)
- **Palette (measured):** #fe7302 orange 90%, #febd05 orange 5%, #fd320b red 4%

### Fire and lightning frames

`other-3` · atlas · 15 parts · largest 316×237 · sheet `sheets/other-3.webp`

- **Role:** Frame sequences for the effect rigs.
- **Subject:** Orange flame bursts, fire arcs and blue lightning strokes, frame by frame.
- **Style:** Hand-painted VFX.
- **Rendering:** Pre-rendered frame sequences and glows, additive.
- **Colour:** Measured: #fe6601, #fea202 (mid-tone, vivid, warm).
- **Lighting:** Self-lit.
- **Ambience:** Lively.
- **Materials:** Light, fire, sparkle.
- **Variants:** Many frames.
- **Motion:** Played as sequences by the rigs.
- **Construction:** 15 picture(s).
- **Measured:** mid-tone, vivid, warm, low contrast, glow or soft effect · brightness 53% · saturation 99% · contrast 22% · warm 100% / cool 0%
- **Palette (measured):** #fe6601 orange 83%, #fea202 orange 17%

### Fire and lightning frames

`other-4` · atlas · 17 parts · largest 312×230 · sheet `sheets/other-4.webp`

- **Role:** Frame sequences for the effect rigs.
- **Subject:** Orange flame bursts, fire arcs and blue lightning strokes, frame by frame.
- **Style:** Hand-painted VFX.
- **Rendering:** Pre-rendered frame sequences and glows, additive.
- **Colour:** Measured: #fe5a03, #fd0b04, #fef472 (mid-tone, vivid, warm).
- **Lighting:** Self-lit.
- **Ambience:** Lively.
- **Materials:** Light, fire, sparkle.
- **Variants:** Many frames.
- **Motion:** Played as sequences by the rigs.
- **Construction:** 17 picture(s).
- **Measured:** mid-tone, vivid, warm, low contrast, glow or soft effect · brightness 47% · saturation 98% · contrast 20% · warm 100% / cool 0%
- **Palette (measured):** #fe5a03 orange 93%, #fd0b04 red 3%, #fef472 gold 2%, #fca62a orange 2%

### Fire and lightning frames

`other-5` · atlas · 17 parts · largest 313×226 · sheet `sheets/other-5.webp`

- **Role:** Frame sequences for the effect rigs.
- **Subject:** Orange flame bursts, fire arcs and blue lightning strokes, frame by frame.
- **Style:** Hand-painted VFX.
- **Rendering:** Pre-rendered frame sequences and glows, additive.
- **Colour:** Measured: #fd6201, #fda503 (mid-tone, vivid, warm).
- **Lighting:** Self-lit.
- **Ambience:** Lively.
- **Materials:** Light, fire, sparkle.
- **Variants:** Many frames.
- **Motion:** Played as sequences by the rigs.
- **Construction:** 17 picture(s).
- **Measured:** mid-tone, vivid, warm, low contrast, glow or soft effect · brightness 51% · saturation 99% · contrast 23% · warm 100% / cool 0% · brighter towards: right (1)
- **Palette (measured):** #fd6201 orange 87%, #fda503 orange 12%

### Fire and lightning frames

`other-6` · atlas · 22 parts · largest 309×224 · sheet `sheets/other-6.webp`

- **Role:** Frame sequences for the effect rigs.
- **Subject:** Orange flame bursts, fire arcs and blue lightning strokes, frame by frame.
- **Style:** Hand-painted VFX.
- **Rendering:** Pre-rendered frame sequences and glows, additive.
- **Colour:** Measured: #fd5306, #fe9608, #fed60b (mid-tone, vivid, warm).
- **Lighting:** Self-lit.
- **Ambience:** Lively.
- **Materials:** Light, fire, sparkle.
- **Variants:** Many frames.
- **Motion:** Played as sequences by the rigs.
- **Construction:** 22 picture(s).
- **Measured:** mid-tone, vivid, warm, medium contrast, glow or soft effect · brightness 51% · saturation 95% · contrast 34% · warm 100% / cool 0% · brighter towards: right (4), top-right (1), bottom-right (1)
- **Palette (measured):** #fd5306 orange 76%, #fe9608 orange 14%, #fed60b gold 5%, #fef373 gold 3%

### Fire and lightning frames

`other-7` · atlas · 19 parts · largest 253×229 · sheet `sheets/other-7.webp`

- **Role:** Frame sequences for the effect rigs.
- **Subject:** Orange flame bursts, fire arcs and blue lightning strokes, frame by frame.
- **Style:** Hand-painted VFX.
- **Rendering:** Pre-rendered frame sequences and glows, additive.
- **Colour:** Measured: #fc7302, #fcbc04, #fe380c (mid-tone, vivid, warm).
- **Lighting:** Self-lit.
- **Ambience:** Lively.
- **Materials:** Light, fire, sparkle.
- **Variants:** Many frames.
- **Motion:** Played as sequences by the rigs.
- **Construction:** 19 picture(s).
- **Measured:** mid-tone, vivid, warm, medium contrast, glow or soft effect · brightness 55% · saturation 98% · contrast 30% · warm 100% / cool 0% · brighter towards: bottom (6), right (1)
- **Palette (measured):** #fc7302 orange 91%, #fcbc04 orange 5%, #fe380c red 2%

### Fire and lightning frames

`other-8` · atlas · 16 parts · largest 252×236 · sheet `sheets/other-8.webp`

- **Role:** Frame sequences for the effect rigs.
- **Subject:** Orange flame bursts, fire arcs and blue lightning strokes, frame by frame.
- **Style:** Hand-painted VFX.
- **Rendering:** Pre-rendered frame sequences and glows, additive.
- **Colour:** Measured: #fc7402, #fcbc04, #fd370e (mid-tone, vivid, warm).
- **Lighting:** Self-lit.
- **Ambience:** Lively.
- **Materials:** Light, fire, sparkle.
- **Variants:** Many frames.
- **Motion:** Played as sequences by the rigs.
- **Construction:** 16 picture(s).
- **Measured:** mid-tone, vivid, warm, medium contrast, glow or soft effect · brightness 55% · saturation 98% · contrast 31% · warm 100% / cool 0% · brighter towards: bottom (7), bottom-right (1)
- **Palette (measured):** #fc7402 orange 90%, #fcbc04 orange 6%, #fd370e red 3%

### Fire and lightning frames

`other-9` · atlas · 14 parts · largest 249×222 · sheet `sheets/other-9.webp`

- **Role:** Frame sequences for the effect rigs.
- **Subject:** Orange flame bursts, fire arcs and blue lightning strokes, frame by frame.
- **Style:** Hand-painted VFX.
- **Rendering:** Pre-rendered frame sequences and glows, additive.
- **Colour:** Measured: #fd440c, #fb9109, #fef374 (mid-tone, vivid, warm).
- **Lighting:** Self-lit.
- **Ambience:** Lively.
- **Materials:** Light, fire, sparkle.
- **Variants:** Many frames.
- **Motion:** Played as sequences by the rigs.
- **Construction:** 14 picture(s).
- **Measured:** mid-tone, vivid, warm, medium contrast, glow or soft effect · brightness 54% · saturation 91% · contrast 47% · warm 100% / cool 0% · brighter towards: right (2), bottom (1), top-right (1)
- **Palette (measured):** #fd440c red 54%, #fb9109 orange 31%, #fef374 gold 8%, #fde128 gold 3%

### Transition

`transition_screen` · skeleton · 38 parts · largest 369×369 · sheet `sheets/transition_screen.webp`

- **Role:** The flash between base game and bonus.
- **Subject:** A blue plasma ball bursting in the middle of a blue field.
- **Style:** Hand-painted VFX.
- **Rendering:** Pre-rendered frame sequences and glows, additive.
- **Colour:** Measured: #5378fb, #115ffc, #85a7fc (mid-tone, vivid, cool).
- **Lighting:** Self-lit.
- **Ambience:** Lively.
- **Materials:** Light, fire, sparkle.
- **Variants:** One.
- **Motion:** One animation.
- **Construction:** Spine 3.7.94 rig, 13 bones, over 38 pictures.
- **Notes:** Read on Coin Strike 2's own sheet; the same design as in Coin Strike (compared by eye).
- **Skeleton (from the file):** Spine 3.7.94 · 13 bones · 16 slots · animations: animation (2.0 s)
- **Measured:** mid-tone, vivid, cool, medium contrast, glow or soft effect · brightness 46% · saturation 72% · contrast 28% · warm 0% / cool 100%
- **Palette (measured):** #5378fb blue 46%, #115ffc blue 35%, #85a7fc light blue 14%, #aecdfe light blue 3%

### Collection sparks

`feature_collection_particle` · skeleton · 33 parts · largest 300×300 · sheet `sheets/feature_collection_particle.webp`

- **Role:** Particles as a coin is collected.
- **Subject:** Gold coin faces and edges with blue and gold sparks.
- **Style:** Glossy treasure.
- **Rendering:** Painted gold with strong specular; additive flares.
- **Colour:** Measured: #f9e732, #e8a115, #af3d08 (bright, vivid, warm).
- **Lighting:** Top light; self-lit flares.
- **Ambience:** Rewarding.
- **Materials:** Polished gold, enamel.
- **Variants:** One.
- **Motion:** Particle animation.
- **Construction:** Spine 3.7.94 rig, 15 bones, over 33 pictures.
- **Skeleton (from the file):** Spine 3.7.94 · 15 bones · 17 slots · animations: coin (0.5 s), loop (0.23 s)
- **Measured:** bright, vivid, warm, high contrast, strong highlights · brightness 62% · saturation 83% · contrast 64% · warm 88% / cool 12% · brighter towards: top-left (3), top (1), top-right (1)
- **Palette (measured):** #f9e732 gold 27%, #e8a115 orange 21%, #af3d08 brown 12%, #eb590b orange 5%, #137cfb blue 4%, #fdf98b light gold 4%

### Super Strike frame

`super_strike_reels_fx_super_strike_reels_fx` · skeleton · 72 parts · largest 485×393 · sheet `sheets/super_strike_reels_fx_super_strike_reels_fx.webp`

- **Role:** Fire frame around the board in the Super Strike (inference from its name).
- **Subject:** A rectangle of gold-orange lightning.
- **Style:** Hand-painted VFX.
- **Rendering:** Pre-rendered frame sequences and glows, additive.
- **Colour:** Measured: #fb9a08, #fde906, #fce684 (bright, vivid, warm).
- **Lighting:** Self-lit.
- **Ambience:** Lively.
- **Materials:** Light, fire, sparkle.
- **Variants:** One.
- **Motion:** Lightning loop.
- **Construction:** Spine 3.7.94 rig, 33 bones, over 72 pictures.
- **Skeleton (from the file):** Spine 3.7.94 · 33 bones · 34 slots · animations: bonus_game_loop (6.0 s), super_collect_feature_end (0.5 s), super_collect_feature_loop (3.0 s), super_collect_feature_start (2.0 s)
- **Measured:** bright, vivid, warm, medium contrast, glow or soft effect, strong highlights · brightness 70% · saturation 92% · contrast 30% · warm 100% / cool 0% · brighter towards: bottom (1)
- **Palette (measured):** #fb9a08 orange 58%, #fde906 gold 16%, #fce684 light gold 12%, #fa5901 orange 7%, #f8bd41 orange 3%, #904801 brown 2%

### Gold lightning frame

`reels_fx` · skeleton · 73 parts · largest 486×394 · sheet `sheets/reels_fx.webp`

- **Role:** A gold electric frame around the board.
- **Subject:** A rectangle of gold lightning with blue and orange glows.
- **Style:** Hand-painted VFX.
- **Rendering:** Pre-rendered frame sequences and glows, additive.
- **Colour:** Measured: #fc9608, #f8cb5d, #557cfc (bright, vivid, warm).
- **Lighting:** Self-lit.
- **Ambience:** Lively.
- **Materials:** Light, fire, sparkle.
- **Variants:** One.
- **Motion:** Lightning loop.
- **Construction:** Spine 3.7.94 rig, 28 bones, over 73 pictures.
- **Skeleton (from the file):** Spine 3.7.94 · 28 bones · 25 slots · animations: loop_bonus_game (6.0 s), loop_main_game (6.0 s), loop_super_bonus_game (6.0 s)
- **Measured:** bright, vivid, warm, medium contrast, glow or soft effect · brightness 69% · saturation 74% · contrast 33% · warm 77% / cool 23%
- **Palette (measured):** #fc9608 orange 44%, #f8cb5d orange 27%, #557cfc blue 13%, #fcf0a2 light gold 6%, #ecf7f6 light cyan 5%, #afcaf4 light blue 2%

### Reel anticipation

`reels_feature_fx` · skeleton · 18 parts · largest 564×175 · sheet `sheets/reels_feature_fx.webp`

- **Role:** The light on a reel while the feature may land.
- **Subject:** A cyan light bar and glints.
- **Style:** Hand-painted VFX.
- **Rendering:** Pre-rendered frame sequences and glows, additive.
- **Colour:** Measured: #2295fa, #0aeafe, #79acfe (mid-tone, vivid, cool).
- **Lighting:** Self-lit.
- **Ambience:** Lively.
- **Materials:** Light, fire, sparkle.
- **Variants:** In, loop, out, anticipation.
- **Motion:** Five animations.
- **Construction:** Spine 3.7.94 rig, 8 bones, over 18 pictures.
- **Notes:** Read on Coin Strike 2's own sheet; the same design as in Coin Strike (compared by eye).
- **Skeleton (from the file):** Spine 3.7.94 · 8 bones · 35 slots · animations: anticipation (0.5 s), in (0.5 s), loop (0.97 s), loop_lt (0.97 s), out (0.2 s)
- **Measured:** mid-tone, vivid, cool, medium contrast, glow or soft effect · brightness 60% · saturation 82% · contrast 34% · warm 0% / cool 100%
- **Palette (measured):** #2295fa blue 63%, #0aeafe cyan 22%, #79acfe blue 8%, #b2d6fe light blue 5%, #ebf2ff light blue 2%

### Feature reel frame

`reels_feature_frame_fx` · skeleton · 61 parts · largest 300×320 · sheet `sheets/reels_feature_frame_fx.webp`

- **Role:** The glowing frame over two or three reels in the feature.
- **Subject:** A blue neon rectangle with bright edges.
- **Style:** Hand-painted VFX.
- **Rendering:** Pre-rendered frame sequences and glows, additive.
- **Colour:** Measured: #1158f7, #75bbfa, #b6f2ff (mid-tone, vivid, cool).
- **Lighting:** Self-lit.
- **Ambience:** Lively.
- **Materials:** Light, fire, sparkle.
- **Variants:** Two-reel and three-reel sizes.
- **Motion:** In, loop and out for each.
- **Construction:** Spine 3.7.94 rig, 11 bones, over 61 pictures.
- **Notes:** Read on Coin Strike 2's own sheet; the same design as in Coin Strike (compared by eye).
- **Skeleton (from the file):** Spine 3.7.94 · 11 bones · 9 slots · animations: 2_reel_in (0.5 s), 2_reel_loop (0.97 s), 2_reel_out (0.5 s), 3_reel_in (0.5 s), 3_reel_loop (0.97 s), 3_reel_out (0.5 s)
- **Measured:** mid-tone, vivid, cool, medium contrast, glow or soft effect · brightness 44% · saturation 81% · contrast 45% · warm 0% / cool 100%
- **Palette (measured):** #1158f7 blue 70%, #75bbfa blue 17%, #b6f2ff light cyan 6%, #3b82ed blue 6%

### Collected coin

`feature_collection_element` · skeleton · 219 parts · largest 418×551 · sheet `sheets/feature_collection_element.webp`

- **Role:** A coin flying to the pile.
- **Subject:** Gold lightning coin face-on and edge-on with sparks and plasma.
- **Style:** Glossy treasure.
- **Rendering:** Painted gold with strong specular; additive flares.
- **Colour:** Measured: #0477fc, #ee9b13, #0ad2fe (mid-tone, vivid, warm and cool mixed).
- **Lighting:** Top light; self-lit flares.
- **Ambience:** Rewarding.
- **Materials:** Polished gold, enamel.
- **Variants:** Idle, hit, deactivation.
- **Motion:** Several animations.
- **Construction:** Spine 3.7.94 rig, 29 bones, over 219 pictures.
- **Skeleton (from the file):** Spine 3.7.94 · 29 bones · 33 slots · animations: extra_bonus_feature (5.67 s), feature_trigger_end (2.0 s), feature_trigger_loop (1.0 s), feature_trigger_start (0.5 s), hit_fx (0.5 s), hit_fx_grow (0.5 s), hit_fx_super_collect (0.5 s), idle (6.0 s)
- **Measured:** mid-tone, vivid, warm and cool mixed, medium contrast · brightness 59% · saturation 76% · contrast 48% · warm 41% / cool 49%
- **Palette (measured):** #0477fc blue 20%, #ee9b13 orange 15%, #0ad2fe cyan 13%, #faca3b gold 13%, #a3a3a2 grey 9%, #b05f10 brown 7%

### Collection beam

`feature_collection_feature` · skeleton · 82 parts · largest 512×512 · sheet `sheets/feature_collection_feature.webp`

- **Role:** Light that runs to the pile.
- **Subject:** Violet and blue light shafts, rings and flares.
- **Style:** Hand-painted VFX.
- **Rendering:** Pre-rendered frame sequences and glows, additive.
- **Colour:** Measured: #a3a3a3, #a226c7, #0568df (mid-tone, saturated, warm and cool mixed).
- **Lighting:** Self-lit.
- **Ambience:** Lively.
- **Materials:** Light, fire, sparkle.
- **Variants:** One.
- **Motion:** Animations.
- **Construction:** Spine 3.7.94 rig, 19 bones, over 82 pictures.
- **Skeleton (from the file):** Spine 3.7.94 · 19 bones · 18 slots · animations: extra_bonus_feature (5.67 s), feature_multipliers_end (2.0 s), feature_multipliers_loop (1.0 s)
- **Measured:** mid-tone, saturated, warm and cool mixed, low contrast, glow or soft effect · brightness 52% · saturation 34% · contrast 24% · warm 7% / cool 47% · brighter towards: left (1)
- **Palette (measured):** #a3a3a3 grey 44%, #a226c7 purple 14%, #0568df blue 14%, #626262 grey 8%, #d1d2d4 grey 6%, #8714a6 purple 4%

### Boost frame

`boost_feature_fx` · skeleton · 54 parts · largest 640×256 · sheet `sheets/boost_feature_fx.webp`

- **Role:** Lightning frame around a cell when coins are boosted (inference).
- **Subject:** A square frame of blue lightning.
- **Style:** Hand-painted VFX.
- **Rendering:** Pre-rendered frame sequences and glows, additive.
- **Colour:** Measured: #1081fc, #4f71f9, #7aaffb (mid-tone, vivid, cool).
- **Lighting:** Self-lit.
- **Ambience:** Lively.
- **Materials:** Light, fire, sparkle.
- **Variants:** Collect left or right from 1, 2 or 3 cells.
- **Motion:** Six animations.
- **Construction:** Spine 3.7.94 rig, 9 bones, over 54 pictures.
- **Notes:** Read on Coin Strike 2's own sheet; the same design as in Coin Strike XXL (compared by eye).
- **Skeleton (from the file):** Spine 3.7.94 · 9 bones · 8 slots · animations: 1_collect_left (1.0 s), 1_collect_right (1.0 s), 2_collect_left (1.0 s), 2_collect_right (1.0 s), 3_collect_left (1.0 s), 3_collect_right (1.0 s), 4_collect_left (1.0 s), 4_collect_right (1.0 s)
- **Measured:** mid-tone, vivid, cool, medium contrast, glow or soft effect · brightness 56% · saturation 70% · contrast 42% · warm 0% / cool 100%
- **Palette (measured):** #1081fc blue 40%, #4f71f9 blue 24%, #7aaffb blue 12%, #d6f2fe light cyan 9%, #3ac5fa cyan 7%, #95ddfc light cyan 7%

### Bonus reel spin

`bonus_reels_spin_fx` · skeleton · 4 parts · largest 540×504 · sheet `sheets/bonus_reels_spin_fx.webp`

- **Role:** The cell flash at a bonus spin start.
- **Subject:** A blue glass panel with a gold edge and streaks.
- **Style:** Hand-painted VFX.
- **Rendering:** Pre-rendered frame sequences and glows, additive.
- **Colour:** Measured: #0176b0, #019fed, #015076 (mid-tone, vivid, warm and cool mixed).
- **Lighting:** Self-lit.
- **Ambience:** Lively.
- **Materials:** Light, fire, sparkle.
- **Variants:** One.
- **Motion:** spin_start.
- **Construction:** Spine 3.7.94 rig, 1 bones, over 4 pictures.
- **Notes:** Read on Coin Strike 2's own sheet; the same design as in Coin Strike (compared by eye).
- **Skeleton (from the file):** Spine 3.7.94 · 1 bones · 7 slots · animations: spin_start (0.67 s)
- **Measured:** mid-tone, vivid, warm and cool mixed, medium contrast, glow or soft effect · brightness 51% · saturation 88% · contrast 27% · warm 30% / cool 70% · brighter towards: bottom (1)
- **Palette (measured):** #0176b0 cyan 25%, #019fed cyan 24%, #015076 dark cyan 20%, #fbbb5c orange 18%, #fa9607 orange 5%, #feefc8 light orange 5%

### Super Strike frame pieces

`super_strike_reels_fx` · atlas · 76 parts · largest 485×393 · sheet `sheets/super_strike_reels_fx.webp`

- **Role:** Loose parts of the Super Strike frame.
- **Subject:** Gold lightning strokes and an orange frame.
- **Style:** Hand-painted VFX.
- **Rendering:** Pre-rendered frame sequences and glows, additive.
- **Colour:** Measured: #fde407, #fb6802, #fba80a (bright, vivid, warm).
- **Lighting:** Self-lit.
- **Ambience:** Lively.
- **Materials:** Light, fire, sparkle.
- **Variants:** One.
- **Motion:** None of its own.
- **Construction:** 76 picture(s).
- **Measured:** bright, vivid, warm, medium contrast, glow or soft effect, strong highlights · brightness 70% · saturation 97% · contrast 29% · warm 100% / cool 0%
- **Palette (measured):** #fde407 gold 42%, #fb6802 orange 32%, #fba80a orange 26%

### Lightning reel

`spinification_fx` · skeleton · 159 parts · largest 200×400 · sheet `sheets/spinification_fx.webp`

- **Role:** Electric column over a spinning reel.
- **Subject:** A tall reel-sized frame of crackling blue lightning.
- **Style:** Hand-painted VFX.
- **Rendering:** Pre-rendered frame sequences and glows, additive.
- **Colour:** Measured: #5eb4fa, #0981f9, #eefcfe (bright, vivid, cool).
- **Lighting:** Self-lit.
- **Ambience:** Lively.
- **Materials:** Light, fire, sparkle.
- **Variants:** In, loop, out.
- **Motion:** Three animations on lightning frame sequences (motion sheet).
- **Construction:** Spine 3.7.94 rig, 16 bones, over 159 pictures.
- **Notes:** Read on Coin Strike 2's own sheet; the same design as in Coin Strike (compared by eye).
- **Skeleton (from the file):** Spine 3.7.94 · 16 bones · 11 slots · animations: in (0.67 s), loop (0.97 s), out (0.67 s)
- **Measured:** bright, vivid, cool, medium contrast, glow or soft effect, strong highlights · brightness 64% · saturation 64% · contrast 42% · warm 0% / cool 100%
- **Palette (measured):** #5eb4fa blue 39%, #0981f9 blue 36%, #eefcfe light cyan 17%, #a6e4fb light cyan 6%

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
- **Notes:** Read on Coin Strike 2's own sheet; the same design as in Coin Strike XXL (compared by eye).
- **Measured:** mid-tone, vivid, warm and cool mixed, high contrast · brightness 57% · saturation 69% · contrast 62% · warm 59% / cool 25% · brighter towards: left (2)
- **Palette (measured):** #db6b48 red 28%, #9bbc3b green 17%, #2ba4cf cyan 16%, #e6e263 gold 16%, #cb2589 magenta 16%, #db7271 red 6%

### Orb top flare

`collect_back_fire_top_fx` · atlas · 2 parts · largest 256×205 · sheet `sheets/collect_back_fire_top_fx.webp`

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
- **Construction:** 2 picture(s).
- **Notes:** Read on Coin Strike 2's own sheet; the same design as in Coin Strike XXL (compared by eye).
- **Measured:** mid-tone, vivid, cool, medium contrast, glow or soft effect · brightness 52% · saturation 84% · contrast 45% · warm 0% / cool 100%
- **Palette (measured):** #127afd blue 65%, #37b6fb blue 23%, #7ee4fb cyan 9%, #ccfeff light cyan 2%

### Smoke puff frames 00

`00` · atlas · 10 parts · largest 128×128 · sheet `sheets/00.webp`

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
- **Construction:** 10 picture(s).
- **Notes:** Read on Coin Strike 2's own sheet; the same design as in Coin Strike XXL (compared by eye).
- **Measured:** bright, muted, neutral, low contrast, strong highlights · brightness 84% · saturation 3% · contrast 18% · warm 0% / cool 0%
- **Palette (measured):** #dad6d4 grey 100%

### Smoke puff frames 01

`01` · atlas · 10 parts · largest 128×128 · sheet `sheets/01.webp`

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
- **Construction:** 10 picture(s).
- **Notes:** Read on Coin Strike 2's own sheet; the same design as in Coin Strike XXL (compared by eye).
- **Measured:** bright, muted, neutral, low contrast, strong highlights · brightness 84% · saturation 3% · contrast 18% · warm 0% / cool 0%
- **Palette (measured):** #dad6d3 grey 100%

### Smoke puff frames 02

`02` · atlas · 8 parts · largest 128×128 · sheet `sheets/02.webp`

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
- **Notes:** Read on Coin Strike 2's own sheet; the same design as in Coin Strike XXL (compared by eye).
- **Measured:** bright, muted, neutral, low contrast, strong highlights · brightness 84% · saturation 3% · contrast 18% · warm 0% / cool 0%
- **Palette (measured):** #dad6d3 grey 100%

### Smoke puff frames 03

`03` · atlas · 7 parts · largest 128×128 · sheet `sheets/03.webp`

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
- **Construction:** 7 picture(s).
- **Notes:** Read on Coin Strike 2's own sheet; the same design as in Coin Strike XXL (compared by eye).
- **Measured:** bright, muted, neutral, low contrast, strong highlights · brightness 84% · saturation 3% · contrast 18% · warm 0% / cool 0%
- **Palette (measured):** #dad5d3 grey 100%

### Smoke puff frames 04

`04` · atlas · 7 parts · largest 128×128 · sheet `sheets/04.webp`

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
- **Construction:** 7 picture(s).
- **Notes:** Read on Coin Strike 2's own sheet; the same design as in Coin Strike XXL (compared by eye).
- **Measured:** bright, muted, neutral, low contrast, strong highlights · brightness 84% · saturation 3% · contrast 18% · warm 0% / cool 0%
- **Palette (measured):** #d9d5d2 grey 100%

### Smoke puff frames 05

`05` · atlas · 7 parts · largest 128×128 · sheet `sheets/05.webp`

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
- **Construction:** 7 picture(s).
- **Notes:** Read on Coin Strike 2's own sheet; the same design as in Coin Strike XXL (compared by eye).
- **Measured:** bright, muted, neutral, low contrast, strong highlights · brightness 84% · saturation 3% · contrast 18% · warm 0% / cool 0%
- **Palette (measured):** #d9d5d2 grey 100%

### Smoke puff frames 06

`06` · atlas · 7 parts · largest 128×128 · sheet `sheets/06.webp`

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
- **Construction:** 7 picture(s).
- **Notes:** Read on Coin Strike 2's own sheet; the same design as in Coin Strike XXL (compared by eye).
- **Measured:** bright, muted, neutral, low contrast, strong highlights · brightness 84% · saturation 4% · contrast 18% · warm 0% / cool 0%
- **Palette (measured):** #d9d4d1 grey 100%

### Smoke puff frames 07

`07` · atlas · 7 parts · largest 128×128 · sheet `sheets/07.webp`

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
- **Construction:** 7 picture(s).
- **Notes:** Read on Coin Strike 2's own sheet; the same design as in Coin Strike XXL (compared by eye).
- **Measured:** bright, muted, neutral, low contrast, strong highlights · brightness 83% · saturation 3% · contrast 18% · warm 0% / cool 0%
- **Palette (measured):** #d8d4d1 grey 100%

### Smoke puff frames 08

`08` · atlas · 7 parts · largest 128×128 · sheet `sheets/08.webp`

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
- **Construction:** 7 picture(s).
- **Notes:** Read on Coin Strike 2's own sheet; the same design as in Coin Strike XXL (compared by eye).
- **Measured:** bright, muted, neutral, low contrast, strong highlights · brightness 83% · saturation 4% · contrast 17% · warm 0% / cool 0%
- **Palette (measured):** #d8d4d1 grey 100%

### Smoke puff frames 09

`09` · atlas · 7 parts · largest 128×128 · sheet `sheets/09.webp`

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
- **Construction:** 7 picture(s).
- **Notes:** Read on Coin Strike 2's own sheet; the same design as in Coin Strike XXL (compared by eye).
- **Measured:** bright, muted, neutral, low contrast, strong highlights · brightness 83% · saturation 4% · contrast 17% · warm 0% / cool 0%
- **Palette (measured):** #d7d2cf grey 96%, #f2f2f2 white 4%

### Smoke puff frames 10

`10` · atlas · 7 parts · largest 128×128 · sheet `sheets/10.webp`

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
- **Construction:** 7 picture(s).
- **Notes:** Read on Coin Strike 2's own sheet; the same design as in Coin Strike XXL (compared by eye).
- **Measured:** bright, muted, neutral, low contrast, strong highlights · brightness 83% · saturation 3% · contrast 17% · warm 0% / cool 0%
- **Palette (measured):** #d8d3d0 grey 100%

### Smoke puff frames 11

`11` · atlas · 7 parts · largest 128×128 · sheet `sheets/11.webp`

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
- **Construction:** 7 picture(s).
- **Notes:** Read on Coin Strike 2's own sheet; the same design as in Coin Strike XXL (compared by eye).
- **Measured:** bright, muted, neutral, low contrast, strong highlights · brightness 83% · saturation 4% · contrast 17% · warm 0% / cool 0%
- **Palette (measured):** #d7d2cf grey 97%, #f1f1f1 white 3%

### Smoke puff frames 12

`12` · atlas · 7 parts · largest 128×128 · sheet `sheets/12.webp`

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
- **Construction:** 7 picture(s).
- **Notes:** Read on Coin Strike 2's own sheet; the same design as in Coin Strike XXL (compared by eye).
- **Measured:** bright, muted, neutral, low contrast, strong highlights · brightness 83% · saturation 3% · contrast 16% · warm 0% / cool 0%
- **Palette (measured):** #d7d3d0 grey 100%

### Smoke puff frames 13

`13` · atlas · 7 parts · largest 128×128 · sheet `sheets/13.webp`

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
- **Construction:** 7 picture(s).
- **Notes:** Read on Coin Strike 2's own sheet; the same design as in Coin Strike XXL (compared by eye).
- **Measured:** bright, muted, neutral, low contrast, strong highlights · brightness 83% · saturation 4% · contrast 16% · warm 0% / cool 0%
- **Palette (measured):** #d7d3d0 grey 100%

### Smoke puff frames 14

`14` · atlas · 7 parts · largest 128×128 · sheet `sheets/14.webp`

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
- **Construction:** 7 picture(s).
- **Notes:** Read on Coin Strike 2's own sheet; the same design as in Coin Strike XXL (compared by eye).
- **Measured:** bright, muted, neutral, low contrast, strong highlights · brightness 83% · saturation 4% · contrast 16% · warm 0% / cool 0%
- **Palette (measured):** #d7d3d0 grey 100%

### Smoke puff frames 15

`15` · atlas · 6 parts · largest 128×128 · sheet `sheets/15.webp`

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
- **Construction:** 6 picture(s).
- **Notes:** Read on Coin Strike 2's own sheet; the same design as in Coin Strike XXL (compared by eye).
- **Measured:** bright, muted, neutral, low contrast, strong highlights · brightness 83% · saturation 3% · contrast 16% · warm 0% / cool 0%
- **Palette (measured):** #d7d3d0 grey 100%

### Smoke puff frames 16

`16` · atlas · 6 parts · largest 128×128 · sheet `sheets/16.webp`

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
- **Construction:** 6 picture(s).
- **Notes:** Read on Coin Strike 2's own sheet; the same design as in Coin Strike XXL (compared by eye).
- **Measured:** bright, muted, neutral, low contrast, strong highlights · brightness 83% · saturation 3% · contrast 16% · warm 0% / cool 0%
- **Palette (measured):** #d8d4d1 grey 100%

### Smoke puff frames 17

`17` · atlas · 6 parts · largest 128×128 · sheet `sheets/17.webp`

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
- **Construction:** 6 picture(s).
- **Notes:** Read on Coin Strike 2's own sheet; the same design as in Coin Strike XXL (compared by eye).
- **Measured:** bright, muted, neutral, low contrast, strong highlights · brightness 83% · saturation 3% · contrast 16% · warm 0% / cool 0%
- **Palette (measured):** #d8d4d1 grey 100%

### Smoke puff frames 18

`18` · atlas · 6 parts · largest 128×128 · sheet `sheets/18.webp`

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
- **Construction:** 6 picture(s).
- **Notes:** Read on Coin Strike 2's own sheet; the same design as in Coin Strike XXL (compared by eye).
- **Measured:** bright, muted, neutral, low contrast, strong highlights · brightness 84% · saturation 3% · contrast 16% · warm 0% / cool 0%
- **Palette (measured):** #d8d4d1 grey 100%

### Smoke puff frames 19

`19` · atlas · 6 parts · largest 128×128 · sheet `sheets/19.webp`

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
- **Construction:** 6 picture(s).
- **Notes:** Read on Coin Strike 2's own sheet; the same design as in Coin Strike XXL (compared by eye).
- **Measured:** bright, muted, neutral, low contrast, strong highlights · brightness 84% · saturation 3% · contrast 16% · warm 0% / cool 0%
- **Palette (measured):** #d9d5d2 grey 100%

### Smoke puff frames 20

`20` · atlas · 5 parts · largest 128×128 · sheet `sheets/20.webp`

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
- **Construction:** 5 picture(s).
- **Notes:** Read on Coin Strike 2's own sheet; the same design as in Coin Strike XXL (compared by eye).
- **Measured:** bright, muted, neutral, low contrast, strong highlights · brightness 84% · saturation 3% · contrast 15% · warm 0% / cool 0%
- **Palette (measured):** #d9d5d2 grey 100%

### Smoke puff frames 21

`21` · atlas · 5 parts · largest 128×128 · sheet `sheets/21.webp`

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
- **Construction:** 5 picture(s).
- **Notes:** Read on Coin Strike 2's own sheet; the same design as in Coin Strike XXL (compared by eye).
- **Measured:** bright, muted, neutral, low contrast, strong highlights · brightness 84% · saturation 3% · contrast 16% · warm 0% / cool 0%
- **Palette (measured):** #dad6d3 grey 100%

### Smoke puff frames 22

`22` · atlas · 5 parts · largest 128×128 · sheet `sheets/22.webp`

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
- **Construction:** 5 picture(s).
- **Notes:** Read on Coin Strike 2's own sheet; the same design as in Coin Strike XXL (compared by eye).
- **Measured:** bright, muted, neutral, low contrast, strong highlights · brightness 84% · saturation 3% · contrast 16% · warm 0% / cool 0%
- **Palette (measured):** #dad6d3 grey 100%

### Smoke puff frames 23

`23` · atlas · 5 parts · largest 128×128 · sheet `sheets/23.webp`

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
- **Construction:** 5 picture(s).
- **Notes:** Read on Coin Strike 2's own sheet; the same design as in Coin Strike XXL (compared by eye).
- **Measured:** bright, muted, neutral, low contrast, strong highlights · brightness 84% · saturation 3% · contrast 16% · warm 0% / cool 0%
- **Palette (measured):** #dad6d4 grey 100%

### Smoke puff frames 24

`24` · atlas · 5 parts · largest 128×128 · sheet `sheets/24.webp`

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
- **Construction:** 5 picture(s).
- **Notes:** Read on Coin Strike 2's own sheet; the same design as in Coin Strike XXL (compared by eye).
- **Measured:** bright, muted, neutral, low contrast, strong highlights · brightness 84% · saturation 3% · contrast 17% · warm 0% / cool 0%
- **Palette (measured):** #dbd7d4 grey 100%

### Smoke puff frames 25

`25` · atlas · 5 parts · largest 128×128 · sheet `sheets/25.webp`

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
- **Construction:** 5 picture(s).
- **Notes:** Read on Coin Strike 2's own sheet; the same design as in Coin Strike XXL (compared by eye).
- **Measured:** bright, muted, neutral, low contrast, strong highlights · brightness 84% · saturation 3% · contrast 17% · warm 0% / cool 0%
- **Palette (measured):** #dbd7d4 grey 100%

### Smoke puff frames 26

`26` · atlas · 5 parts · largest 128×128 · sheet `sheets/26.webp`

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
- **Construction:** 5 picture(s).
- **Notes:** Read on Coin Strike 2's own sheet; the same design as in Coin Strike XXL (compared by eye).
- **Measured:** bright, muted, neutral, low contrast, strong highlights · brightness 85% · saturation 3% · contrast 17% · warm 0% / cool 0%
- **Palette (measured):** #dbd7d5 grey 100%

### Smoke puff frames 27

`27` · atlas · 5 parts · largest 128×128 · sheet `sheets/27.webp`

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
- **Construction:** 5 picture(s).
- **Notes:** Read on Coin Strike 2's own sheet; the same design as in Coin Strike XXL (compared by eye).
- **Measured:** bright, muted, neutral, low contrast, strong highlights · brightness 85% · saturation 3% · contrast 18% · warm 0% / cool 0%
- **Palette (measured):** #dbd7d4 grey 100%

### Smoke puff frames 28

`28` · atlas · 5 parts · largest 128×128 · sheet `sheets/28.webp`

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
- **Construction:** 5 picture(s).
- **Notes:** Read on Coin Strike 2's own sheet; the same design as in Coin Strike XXL (compared by eye).
- **Measured:** bright, muted, neutral, low contrast, strong highlights · brightness 84% · saturation 3% · contrast 18% · warm 0% / cool 0%
- **Palette (measured):** #dbd7d4 grey 100%

### Smoke puff frames 29

`29` · atlas · 5 parts · largest 128×128 · sheet `sheets/29.webp`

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
- **Construction:** 5 picture(s).
- **Notes:** Read on Coin Strike 2's own sheet; the same design as in Coin Strike XXL (compared by eye).
- **Measured:** bright, muted, neutral, low contrast, strong highlights · brightness 84% · saturation 3% · contrast 18% · warm 0% / cool 0%
- **Palette (measured):** #dbd7d4 grey 100%

### Reel glow

`spinification_glow_fx` · atlas · 1 parts · largest 209×404 · sheet `sheets/spinification_glow_fx.webp`

- **Role:** The glow of a lit reel.
- **Subject:** A tall cyan glowing frame.
- **Style:** Hand-painted VFX.
- **Rendering:** Pre-rendered frame sequences and glows, additive.
- **Colour:** Measured: #158dfe, #1fc1fd, #ade2f6 (mid-tone, vivid, cool).
- **Lighting:** Self-lit.
- **Ambience:** Lively.
- **Materials:** Light, fire, sparkle.
- **Variants:** One.
- **Motion:** None of its own.
- **Construction:** 1 picture(s).
- **Notes:** Read on Coin Strike 2's own sheet; the same design as in Coin Strike XXL (compared by eye).
- **Measured:** mid-tone, vivid, cool, medium contrast, glow or soft effect · brightness 55% · saturation 84% · contrast 46% · warm 0% / cool 100%
- **Palette (measured):** #158dfe blue 74%, #1fc1fd cyan 11%, #ade2f6 light cyan 11%, #609cef blue 2%, #56ebfa cyan 2%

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
- **Notes:** Read on Coin Strike 2's own sheet; the same design as in Coin Strike (compared by eye).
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
- **Notes:** Read on Coin Strike 2's own sheet; the same design as in Coin Strike (compared by eye).
- **Measured:** bright, vivid, cool, low contrast, glow or soft effect · brightness 81% · saturation 68% · contrast 3% · warm 0% / cool 100%
- **Palette (measured):** #52eefe cyan 100%

### Spinning coin frame 30

`30` · atlas · 1 parts · largest 150×150 · sheet `sheets/30.webp`

- **Role:** One step of a gold coin turning (the numbered pages 30–44 make the sequence, inference).
- **Subject:** A gold coin seen at a changing angle, face-on to edge-on.
- **Style:** Glossy treasure.
- **Rendering:** Painted gold with strong specular; additive flares.
- **Colour:** Measured: #e78a04, #fef544, #fdd10f (bright, vivid, warm).
- **Lighting:** Top light; self-lit flares.
- **Ambience:** Rewarding.
- **Materials:** Polished gold, enamel.
- **Variants:** One frame.
- **Motion:** A frame sequence.
- **Construction:** 1 picture(s).
- **Measured:** bright, vivid, warm, medium contrast, hard-edged, strong highlights · brightness 67% · saturation 91% · contrast 55% · warm 100% / cool 0% · brighter towards: right (1)
- **Palette (measured):** #e78a04 orange 60%, #fef544 gold 24%, #fdd10f gold 9%, #aa4b00 brown 5%

### Spinning coin frame 31

`31` · atlas · 1 parts · largest 150×150 · sheet `sheets/31.webp`

- **Role:** One step of a gold coin turning (the numbered pages 30–44 make the sequence, inference).
- **Subject:** A gold coin seen at a changing angle, face-on to edge-on.
- **Style:** Glossy treasure.
- **Rendering:** Painted gold with strong specular; additive flares.
- **Colour:** Measured: #eb9104, #fed911, #fef547 (bright, vivid, warm).
- **Lighting:** Top light; self-lit flares.
- **Ambience:** Rewarding.
- **Materials:** Polished gold, enamel.
- **Variants:** One frame.
- **Motion:** A frame sequence.
- **Construction:** 1 picture(s).
- **Measured:** bright, vivid, warm, medium contrast, hard-edged · brightness 67% · saturation 95% · contrast 49% · warm 100% / cool 0% · brighter towards: right (1)
- **Palette (measured):** #eb9104 orange 63%, #fed911 gold 27%, #fef547 gold 4%, #a94800 brown 4%

### Spinning coin frame 32

`32` · atlas · 2 parts · largest 28×100 · sheet `sheets/32.webp`

- **Role:** One step of a gold coin turning (the numbered pages 30–44 make the sequence, inference).
- **Subject:** A gold coin seen at a changing angle, face-on to edge-on.
- **Style:** Glossy treasure.
- **Rendering:** Painted gold with strong specular; additive flares.
- **Colour:** Not measurable.
- **Lighting:** Top light; self-lit flares.
- **Ambience:** Rewarding.
- **Materials:** Polished gold, enamel.
- **Variants:** One frame.
- **Motion:** A frame sequence.
- **Construction:** 2 picture(s).

### Spinning coin frame 33

`33` · atlas · 1 parts · largest 150×150 · sheet `sheets/33.webp`

- **Role:** One step of a gold coin turning (the numbered pages 30–44 make the sequence, inference).
- **Subject:** A gold coin seen at a changing angle, face-on to edge-on.
- **Style:** Glossy treasure.
- **Rendering:** Painted gold with strong specular; additive flares.
- **Colour:** Measured: #f29d05, #fee214, #b65601 (bright, vivid, warm).
- **Lighting:** Top light; self-lit flares.
- **Ambience:** Rewarding.
- **Materials:** Polished gold, enamel.
- **Variants:** One frame.
- **Motion:** A frame sequence.
- **Construction:** 1 picture(s).
- **Measured:** bright, vivid, warm, medium contrast, hard-edged · brightness 64% · saturation 96% · contrast 58% · warm 100% / cool 0% · brighter towards: bottom-right (1)
- **Palette (measured):** #f29d05 orange 60%, #fee214 gold 20%, #b65601 brown 12%, #823700 brown 5%, #fff163 gold 3%

### Spinning coin frame 34

`34` · atlas · 1 parts · largest 150×150 · sheet `sheets/34.webp`

- **Role:** One step of a gold coin turning (the numbered pages 30–44 make the sequence, inference).
- **Subject:** A gold coin seen at a changing angle, face-on to edge-on.
- **Style:** Glossy treasure.
- **Rendering:** Painted gold with strong specular; additive flares.
- **Colour:** Measured: #ef9405, #fee113, #b75601 (bright, vivid, warm).
- **Lighting:** Top light; self-lit flares.
- **Ambience:** Rewarding.
- **Materials:** Polished gold, enamel.
- **Variants:** One frame.
- **Motion:** A frame sequence.
- **Construction:** 1 picture(s).
- **Measured:** bright, vivid, warm, medium contrast, hard-edged · brightness 63% · saturation 96% · contrast 54% · warm 100% / cool 0% · brighter towards: right (1)
- **Palette (measured):** #ef9405 orange 59%, #fee113 gold 20%, #b75601 brown 16%, #fff262 gold 2%, #943b00 brown 2%

### Spinning coin frame 35

`35` · atlas · 1 parts · largest 150×150 · sheet `sheets/35.webp`

- **Role:** One step of a gold coin turning (the numbered pages 30–44 make the sequence, inference).
- **Subject:** A gold coin seen at a changing angle, face-on to edge-on.
- **Style:** Glossy treasure.
- **Rendering:** Painted gold with strong specular; additive flares.
- **Colour:** Measured: #f4a306, #b05301, #feea1d (mid-tone, vivid, warm).
- **Lighting:** Top light; self-lit flares.
- **Ambience:** Rewarding.
- **Materials:** Polished gold, enamel.
- **Variants:** One frame.
- **Motion:** A frame sequence.
- **Construction:** 1 picture(s).
- **Measured:** mid-tone, vivid, warm, medium contrast, hard-edged · brightness 60% · saturation 96% · contrast 59% · warm 100% / cool 0% · brighter towards: top-right (1)
- **Palette (measured):** #f4a306 orange 58%, #b05301 brown 28%, #feea1d gold 10%

### Spinning coin frame 36

`36` · atlas · 1 parts · largest 150×150 · sheet `sheets/36.webp`

- **Role:** One step of a gold coin turning (the numbered pages 30–44 make the sequence, inference).
- **Subject:** A gold coin seen at a changing angle, face-on to edge-on.
- **Style:** Glossy treasure.
- **Rendering:** Painted gold with strong specular; additive flares.
- **Colour:** Measured: #e78904, #aa4f01, #fdd20f (mid-tone, vivid, warm).
- **Lighting:** Top light; self-lit flares.
- **Ambience:** Rewarding.
- **Materials:** Polished gold, enamel.
- **Variants:** One frame.
- **Motion:** A frame sequence.
- **Construction:** 1 picture(s).
- **Measured:** mid-tone, vivid, warm, medium contrast, hard-edged · brightness 56% · saturation 98% · contrast 50% · warm 100% / cool 0% · brighter towards: top-right (1)
- **Palette (measured):** #e78904 orange 61%, #aa4f01 brown 24%, #fdd20f gold 12%, #fff047 gold 2%

### Spinning coin frame 37

`37` · atlas · 1 parts · largest 150×150 · sheet `sheets/37.webp`

- **Role:** One step of a gold coin turning (the numbered pages 30–44 make the sequence, inference).
- **Subject:** A gold coin seen at a changing angle, face-on to edge-on.
- **Style:** Glossy treasure.
- **Rendering:** Painted gold with strong specular; additive flares.
- **Colour:** Measured: #a94f01, #e98b07, #fee224 (mid-tone, vivid, warm).
- **Lighting:** Top light; self-lit flares.
- **Ambience:** Rewarding.
- **Materials:** Polished gold, enamel.
- **Variants:** One frame.
- **Motion:** A frame sequence.
- **Construction:** 1 picture(s).
- **Measured:** mid-tone, vivid, warm, high contrast, hard-edged · brightness 50% · saturation 96% · contrast 61% · warm 100% / cool 0% · brighter towards: bottom-right (1)
- **Palette (measured):** #a94f01 brown 52%, #e98b07 orange 34%, #fee224 gold 11%

### Spinning coin frame 38

`38` · atlas · 1 parts · largest 150×150 · sheet `sheets/38.webp`

- **Role:** One step of a gold coin turning (the numbered pages 30–44 make the sequence, inference).
- **Subject:** A gold coin seen at a changing angle, face-on to edge-on.
- **Style:** Glossy treasure.
- **Rendering:** Painted gold with strong specular; additive flares.
- **Colour:** Measured: #b95a02, #feec2d, #f29b09 (mid-tone, vivid, warm).
- **Lighting:** Top light; self-lit flares.
- **Ambience:** Rewarding.
- **Materials:** Polished gold, enamel.
- **Variants:** One frame.
- **Motion:** A frame sequence.
- **Construction:** 1 picture(s).
- **Measured:** mid-tone, vivid, warm, high contrast, hard-edged, strong highlights · brightness 58% · saturation 93% · contrast 65% · warm 100% / cool 0% · brighter towards: bottom-right (1)
- **Palette (measured):** #b95a02 brown 49%, #feec2d gold 27%, #f29b09 orange 17%, #6f2900 brown 3%, #fcc411 gold 2%

### Spinning coin frame 39

`39` · atlas · 1 parts · largest 150×150 · sheet `sheets/39.webp`

- **Role:** One step of a gold coin turning (the numbered pages 30–44 make the sequence, inference).
- **Subject:** A gold coin seen at a changing angle, face-on to edge-on.
- **Style:** Glossy treasure.
- **Rendering:** Painted gold with strong specular; additive flares.
- **Colour:** Measured: #fef542, #da7403, #f8bc0d (bright, vivid, warm).
- **Lighting:** Top light; self-lit flares.
- **Ambience:** Rewarding.
- **Materials:** Polished gold, enamel.
- **Variants:** One frame.
- **Motion:** A frame sequence.
- **Construction:** 1 picture(s).
- **Measured:** bright, vivid, warm, high contrast, hard-edged, strong highlights · brightness 69% · saturation 88% · contrast 68% · warm 100% / cool 0% · brighter towards: bottom-right (1)
- **Palette (measured):** #fef542 gold 40%, #da7403 orange 37%, #f8bc0d orange 14%, #752e00 brown 7%

### Spinning coin frame 40

`40` · atlas · 1 parts · largest 150×150 · sheet `sheets/40.webp`

- **Role:** One step of a gold coin turning (the numbered pages 30–44 make the sequence, inference).
- **Subject:** A gold coin seen at a changing angle, face-on to edge-on.
- **Style:** Glossy treasure.
- **Rendering:** Painted gold with strong specular; additive flares.
- **Colour:** Measured: #fef84e, #e27d04, #facc16 (bright, vivid, warm).
- **Lighting:** Top light; self-lit flares.
- **Ambience:** Rewarding.
- **Materials:** Polished gold, enamel.
- **Variants:** One frame.
- **Motion:** A frame sequence.
- **Construction:** 1 picture(s).
- **Measured:** bright, vivid, warm, high contrast, hard-edged, strong highlights · brightness 69% · saturation 86% · contrast 72% · warm 100% / cool 0% · brighter towards: right (1)
- **Palette (measured):** #fef84e gold 39%, #e27d04 orange 38%, #facc16 gold 12%, #813701 brown 10%

### Spinning coin frame 41

`41` · atlas · 1 parts · largest 150×150 · sheet `sheets/41.webp`

- **Role:** One step of a gold coin turning (the numbered pages 30–44 make the sequence, inference).
- **Subject:** A gold coin seen at a changing angle, face-on to edge-on.
- **Style:** Glossy treasure.
- **Rendering:** Painted gold with strong specular; additive flares.
- **Colour:** Measured: #e37f04, #fef755, #732e00 (mid-tone, vivid, warm).
- **Lighting:** Top light; self-lit flares.
- **Ambience:** Rewarding.
- **Materials:** Polished gold, enamel.
- **Variants:** One frame.
- **Motion:** A frame sequence.
- **Construction:** 1 picture(s).
- **Measured:** mid-tone, vivid, warm, high contrast, hard-edged, strong highlights · brightness 62% · saturation 90% · contrast 76% · warm 100% / cool 0% · brighter towards: top-right (1)
- **Palette (measured):** #e37f04 orange 54%, #fef755 gold 20%, #732e00 brown 11%, #fcc714 gold 10%, #fffda6 light gold 3%, #a84e02 brown 2%

### Spinning coin frame 42

`42` · atlas · 1 parts · largest 150×150 · sheet `sheets/42.webp`

- **Role:** One step of a gold coin turning (the numbered pages 30–44 make the sequence, inference).
- **Subject:** A gold coin seen at a changing angle, face-on to edge-on.
- **Style:** Glossy treasure.
- **Rendering:** Painted gold with strong specular; additive flares.
- **Colour:** Measured: #e98d07, #fef95c, #6f2c00 (bright, vivid, warm).
- **Lighting:** Top light; self-lit flares.
- **Ambience:** Rewarding.
- **Materials:** Polished gold, enamel.
- **Variants:** One frame.
- **Motion:** A frame sequence.
- **Construction:** 1 picture(s).
- **Measured:** bright, vivid, warm, high contrast, hard-edged, strong highlights · brightness 63% · saturation 89% · contrast 77% · warm 100% / cool 0% · brighter towards: right (1)
- **Palette (measured):** #e98d07 orange 54%, #fef95c gold 14%, #6f2c00 brown 12%, #fcd41e gold 12%, #b05402 brown 4%, #fdfcae light gold 4%

### Spinning coin frame 43

`43` · atlas · 1 parts · largest 150×150 · sheet `sheets/43.webp`

- **Role:** One step of a gold coin turning (the numbered pages 30–44 make the sequence, inference).
- **Subject:** A gold coin seen at a changing angle, face-on to edge-on.
- **Style:** Glossy treasure.
- **Rendering:** Painted gold with strong specular; additive flares.
- **Colour:** Measured: #fffb86, #8b3f01, #fcde34 (bright, vivid, warm).
- **Lighting:** Top light; self-lit flares.
- **Ambience:** Rewarding.
- **Materials:** Polished gold, enamel.
- **Variants:** One frame.
- **Motion:** A frame sequence.
- **Construction:** 1 picture(s).
- **Measured:** bright, vivid, warm, high contrast, hard-edged, strong highlights · brightness 70% · saturation 76% · contrast 79% · warm 100% / cool 0% · brighter towards: right (1)
- **Palette (measured):** #fffb86 light gold 36%, #8b3f01 brown 22%, #fcde34 gold 20%, #efa913 orange 10%, #cb7608 orange 10%, #461801 brown 2%

### Spinning coin frame 44

`44` · atlas · 2 parts · largest 39×100 · sheet `sheets/44.webp`

- **Role:** One step of a gold coin turning (the numbered pages 30–44 make the sequence, inference).
- **Subject:** A gold coin seen at a changing angle, face-on to edge-on.
- **Style:** Glossy treasure.
- **Rendering:** Painted gold with strong specular; additive flares.
- **Colour:** Measured: #07093c, #fbd945, #fcf6a4 (mid-tone, vivid, warm and cool mixed).
- **Lighting:** Top light; self-lit flares.
- **Ambience:** Rewarding.
- **Materials:** Polished gold, enamel.
- **Variants:** One frame.
- **Motion:** A frame sequence.
- **Construction:** 2 picture(s).
- **Measured:** mid-tone, vivid, warm and cool mixed, high contrast, hard-edged, strong highlights · brightness 44% · saturation 77% · contrast 94% · warm 62% / cool 38%
- **Palette (measured):** #07093c dark blue 35%, #fbd945 gold 23%, #fcf6a4 light gold 10%, #b05309 brown 10%, #f1ad14 orange 6%, #0b2079 dark blue 4%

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
- **Notes:** Read on Coin Strike 2's own sheet; the same design as in Coin Strike (compared by eye).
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
- **Notes:** Read on Coin Strike 2's own sheet; the same design as in Coin Strike (compared by eye).
- **Measured:** bright, muted, neutral, low contrast, glow or soft effect, strong highlights · brightness 81% · saturation 0% · contrast 17% · warm 0% / cool 0%
- **Palette (measured):** #fdfdfd white 76%, #000000 black 15%, #7b7b7b grey 3%, #d5d5d5 grey 3%, #ababab grey 2%


## Game interface

Buttons, counters and panels drawn for this game.

### Multiplier counter

`multiplier_feature_counter` · skeleton · 86 parts · largest 260×260 · sheet `sheets/multiplier_feature_counter.webp`

- **Role:** The counter of the Strike Boost multipliers (inference from its name and the intro).
- **Subject:** Gold lightning strokes, rings and flares around a counter.
- **Style:** Hand-painted VFX.
- **Rendering:** Pre-rendered frame sequences and glows, additive.
- **Colour:** Measured: #fcaf12, #696869, #fdda6b (bright, saturated, warm).
- **Lighting:** Self-lit.
- **Ambience:** Lively.
- **Materials:** Light, fire, sparkle.
- **Variants:** Several states.
- **Motion:** Animations with gold sparks.
- **Construction:** Spine 3.7.94 rig, 18 bones, over 86 pictures.
- **Skeleton (from the file):** Spine 3.7.94 · 18 bones · 16 slots · animations: multiplier_appear (1.0 s), multiplier_apply (1.5 s), multiplier_idle (1.0 s)
- **Measured:** bright, saturated, warm, medium contrast, glow or soft effect · brightness 64% · saturation 46% · contrast 34% · warm 75% / cool 6% · brighter towards: left (1)
- **Palette (measured):** #fcaf12 orange 38%, #696869 grey 27%, #fdda6b gold 15%, #a7a7a7 grey 8%, #d1d0d0 grey 5%, #2f2e2e grey 4%

### Respin counter

`respin_panel` · skeleton · 115 parts · largest 481×184 · sheet `sheets/respin_panel.webp`

- **Role:** The Hold and Win respins-left panel.
- **Subject:** A blue glass bar in a gold frame with digits 1–3 and lightning sparks.
- **Style:** Clean bevelled casino game interface.
- **Rendering:** Painted bevel and lettering.
- **Colour:** Measured: #faa313, #0d006c, #fcd062 (mid-tone, vivid, warm and cool mixed).
- **Lighting:** Rim glow.
- **Ambience:** Functional.
- **Materials:** Lacquer, gold.
- **Variants:** States per respin count (1, 2, 3).
- **Motion:** Start, static and end animations for each count (motion sheet).
- **Construction:** Spine 3.7.94 rig, 20 bones, over 115 pictures.
- **Notes:** Read on Coin Strike 2's own sheet; the same design as in Coin Strike (compared by eye).
- **Skeleton (from the file):** Spine 3.7.94 · 20 bones · 26 slots · animations: 1_end (0.5 s), 1_start (1.0 s), 1_static (0.33 s), 2_end (0.5 s), 2_start (1.0 s), 2_static (0.33 s), 3_end (0.5 s), 3_start (1.0 s), 3_static (0.33 s), end (0.5 s), start (0.5 s)
- **Measured:** mid-tone, vivid, warm and cool mixed, low contrast, glow or soft effect · brightness 59% · saturation 82% · contrast 24% · warm 60% / cool 39% · brighter towards: top (1)
- **Palette (measured):** #faa313 orange 40%, #0d006c dark blue 15%, #fcd062 orange 14%, #037cfb blue 10%, #4cc1fc blue 8%, #fff39f light gold 4%

### GRAND jackpot plate

`grand` · skeleton · 72 parts · largest 640×256 · sheet `sheets/grand.webp`

- **Role:** The top jackpot meter above the reels.
- **Subject:** GRAND in gold on a red lacquered plate with a silver frame.
- **Style:** Clean bevelled casino game interface.
- **Rendering:** Painted bevel and lettering.
- **Colour:** Measured: #075fd5, #d1e6fc, #fd9906 (mid-tone, vivid, warm and cool mixed).
- **Lighting:** Rim glow.
- **Ambience:** Functional.
- **Materials:** Lacquer, gold.
- **Variants:** Idle and win.
- **Motion:** Idle and win animations: a flare runs across the plate on a win.
- **Construction:** Spine 3.7.94 rig, 11 bones, over 72 pictures.
- **Notes:** Read on Coin Strike 2's own sheet; the same design as in Coin Strike (compared by eye).
- **Skeleton (from the file):** Spine 3.7.94 · 11 bones · 18 slots · animations: hit_feature (0.67 s), idle (10.0 s), win (1.0 s), win_feature (1.5 s)
- **Measured:** mid-tone, vivid, warm and cool mixed, medium contrast, glow or soft effect, strong highlights · brightness 58% · saturation 70% · contrast 50% · warm 35% / cool 64% · brighter towards: bottom (1)
- **Palette (measured):** #075fd5 blue 23%, #d1e6fc light blue 17%, #fd9906 orange 17%, #4a8ef0 blue 17%, #87b9f7 blue 8%, #fde785 light gold 7%

### Jackpot panel frames

`jackpot_panel` · atlas · 8 parts · largest 262×83 · sheet `sheets/jackpot_panel.webp`

- **Role:** Frames and sparks of the jackpot plates.
- **Subject:** Gold and silver plate outlines and lightning flecks.
- **Style:** Clean bevelled casino game interface.
- **Rendering:** Painted bevel and lettering.
- **Colour:** Measured: #f0a41e, #676779, #acadbb (mid-tone, saturated, warm and cool mixed).
- **Lighting:** Rim glow.
- **Ambience:** Functional.
- **Materials:** Lacquer, gold.
- **Variants:** One.
- **Motion:** None of its own.
- **Construction:** 8 picture(s).
- **Measured:** mid-tone, saturated, warm and cool mixed, medium contrast · brightness 60% · saturation 48% · contrast 51% · warm 50% / cool 48% · brighter towards: top (2)
- **Palette (measured):** #f0a41e orange 29%, #676779 grey 23%, #acadbb grey 19%, #fcde62 gold 10%, #b85b0d orange 9%, #d6d6e9 light blue 5%

### MAJOR jackpot plate

`major` · skeleton · 5 parts · largest 366×180 · sheet `sheets/major.webp`

- **Role:** Second jackpot meter.
- **Subject:** MAJOR in gold on a green plate.
- **Style:** Clean bevelled casino game interface.
- **Rendering:** Painted bevel and lettering.
- **Colour:** Measured: #0f7203, #e70102, #032402 (mid-tone, vivid, warm and cool mixed).
- **Lighting:** Rim glow.
- **Ambience:** Functional.
- **Materials:** Lacquer, gold.
- **Variants:** Idle and win.
- **Motion:** Idle and win.
- **Construction:** Spine 3.7.94 rig, 12 bones, over 5 pictures.
- **Notes:** Read on Coin Strike 2's own sheet; the same design as in Coin Strike (compared by eye).
- **Skeleton (from the file):** Spine 3.7.94 · 12 bones · 18 slots · animations: hit_feature (0.67 s), idle (10.0 s), win (1.0 s), win_feature (1.5 s)
- **Measured:** mid-tone, vivid, warm and cool mixed, medium contrast · brightness 36% · saturation 94% · contrast 34% · warm 21% / cool 39%
- **Palette (measured):** #0f7203 dark green 75%, #e70102 red 5%, #032402 black 2%, #a90505 red 2%

### MINI jackpot plate

`mini` · skeleton · 5 parts · largest 366×180 · sheet `sheets/mini.webp`

- **Role:** Smallest jackpot meter.
- **Subject:** MINI in gold on a violet plate.
- **Style:** Clean bevelled casino game interface.
- **Rendering:** Painted bevel and lettering.
- **Colour:** Measured: #8402b5, #030221, #540c6d (dark, vivid, cool).
- **Lighting:** Rim glow.
- **Ambience:** Functional.
- **Materials:** Lacquer, gold.
- **Variants:** Idle and win.
- **Motion:** Idle and win.
- **Construction:** Spine 3.7.94 rig, 12 bones, over 5 pictures.
- **Notes:** Read on Coin Strike 2's own sheet; the same design as in Coin Strike (compared by eye).
- **Skeleton (from the file):** Spine 3.7.94 · 12 bones · 16 slots · animations: hit_feature (0.67 s), idle (10.0 s), win (1.0 s), win_feature (1.5 s)
- **Measured:** dark, vivid, cool, medium contrast · brightness 21% · saturation 88% · contrast 26% · warm 10% / cool 79%
- **Palette (measured):** #8402b5 purple 70%, #030221 black 10%, #540c6d dark purple 6%, #ae05d8 purple 2%, #fdfdfc white 2%

### MINOR jackpot plate

`minor` · skeleton · 5 parts · largest 366×180 · sheet `sheets/minor.webp`

- **Role:** Third jackpot meter.
- **Subject:** MINOR in gold on a blue plate.
- **Style:** Clean bevelled casino game interface.
- **Rendering:** Painted bevel and lettering.
- **Colour:** Measured: #143cc6, #084ef3, #010230 (mid-tone, vivid, cool).
- **Lighting:** Rim glow.
- **Ambience:** Functional.
- **Materials:** Lacquer, gold.
- **Variants:** Idle and win.
- **Motion:** Idle and win.
- **Construction:** Spine 3.7.94 rig, 12 bones, over 5 pictures.
- **Notes:** Read on Coin Strike 2's own sheet; the same design as in Coin Strike (compared by eye).
- **Skeleton (from the file):** Spine 3.7.94 · 12 bones · 16 slots · animations: hit_feature (0.67 s), idle (8.8 s), win (1.0 s), win_feature (1.5 s)
- **Measured:** mid-tone, vivid, cool, medium contrast · brightness 28% · saturation 88% · contrast 40% · warm 19% / cool 80% · brighter towards: bottom (1), top (1)
- **Palette (measured):** #143cc6 blue 55%, #084ef3 blue 13%, #010230 black 6%, #101f78 dark blue 4%, #da8e1a orange 4%, #ea0203 red 4%

### Buy card: Random Strike

`buy_bonus_popup_1` · skeleton · 160 parts · largest 434×548 · sheet `sheets/buy_bonus_popup_1.webp`

- **Role:** The first card of the buy window.
- **Subject:** RANDOM STRIKE in blue chrome over a blue card with two lightning coins and a volatility mark.
- **Style:** Clean bevelled casino game interface.
- **Rendering:** Painted bevel and lettering.
- **Colour:** Measured: #0bb7fc, #055df4, #f9bd34 (mid-tone, vivid, cool).
- **Lighting:** Rim glow.
- **Ambience:** Functional.
- **Materials:** Lacquer, gold.
- **Variants:** One.
- **Motion:** Animations with lightning.
- **Construction:** Spine 3.7.94 rig, 35 bones, over 160 pictures.
- **Skeleton (from the file):** Spine 3.7.94 · 35 bones · 31 slots · animations: animation (4.0 s), disabled (0.33 s)
- **Measured:** mid-tone, vivid, cool, high contrast · brightness 52% · saturation 86% · contrast 61% · warm 26% / cool 74% · brighter towards: top (2), bottom-left (1)
- **Palette (measured):** #0bb7fc cyan 27%, #055df4 blue 17%, #f9bd34 orange 13%, #051354 dark blue 9%, #46e6fd cyan 9%, #0830a6 blue 7%

### Buy card: High Strike

`buy_bonus_popup_2` · skeleton · 11 parts · largest 430×661 · sheet `sheets/buy_bonus_popup_2.webp`

- **Role:** The second card of the buy window.
- **Subject:** HIGH STRIKE over a blue card with lightning coins, a 5–15 coin and a GRAND coin.
- **Style:** Clean bevelled casino game interface.
- **Rendering:** Painted bevel and lettering.
- **Colour:** Measured: #0544cb, #07124b, #082687 (mid-tone, vivid, cool).
- **Lighting:** Rim glow.
- **Ambience:** Functional.
- **Materials:** Lacquer, gold.
- **Variants:** One.
- **Motion:** Animations.
- **Construction:** Spine 3.7.94 rig, 37 bones, over 11 pictures.
- **Skeleton (from the file):** Spine 3.7.94 · 37 bones · 41 slots · animations: animation (4.0 s), disabled (0.33 s)
- **Measured:** mid-tone, vivid, cool, high contrast, hard-edged · brightness 38% · saturation 84% · contrast 69% · warm 24% / cool 76% · brighter towards: top (2), top-right (1), bottom-left (1)
- **Palette (measured):** #0544cb blue 27%, #07124b dark blue 17%, #082687 dark blue 10%, #4bd1f9 cyan 8%, #f88207 orange 7%, #f9e16c gold 4%

### Buy card: Super Strike

`buy_bonus_popup_3` · skeleton · 79 parts · largest 420×729 · sheet `sheets/buy_bonus_popup_3.webp`

- **Role:** The third, top card of the buy window.
- **Subject:** SUPER STRIKE over a gold card with a fiery lightning coin, multipliers x2, x5, x10 and jackpot words.
- **Style:** Clean bevelled casino game interface.
- **Rendering:** Painted bevel and lettering.
- **Colour:** Measured: #f19d08, #fadd61, #a55206 (bright, vivid, warm).
- **Lighting:** Rim glow.
- **Ambience:** Functional.
- **Materials:** Lacquer, gold.
- **Variants:** One.
- **Motion:** Animations with gold lightning.
- **Construction:** Spine 3.7.94 rig, 38 bones, over 79 pictures.
- **Skeleton (from the file):** Spine 3.7.94 · 38 bones · 47 slots · animations: animation (4.0 s), disabled (0.33 s)
- **Measured:** bright, vivid, warm, medium contrast, strong highlights · brightness 62% · saturation 84% · contrast 58% · warm 92% / cool 7% · brighter towards: top (5), top-left (1)
- **Palette (measured):** #f19d08 orange 46%, #fadd61 gold 17%, #a55206 brown 14%, #fbfcee light gold 4%, #731e04 dark red 2%

### Buy button light

`buy_bonus_popup_button_1` · skeleton · 2 parts · largest 256×256 · sheet `sheets/buy_bonus_popup_button_1.webp`

- **Role:** Light on the buy button.
- **Subject:** A green glow and a grey bar.
- **Style:** Clean bevelled casino game interface.
- **Rendering:** Painted bevel and lettering.
- **Colour:** Measured: #35f601, #14920b (bright, vivid, warm and cool mixed).
- **Lighting:** Rim glow.
- **Ambience:** Functional.
- **Materials:** Lacquer, gold.
- **Variants:** One.
- **Motion:** None of its own.
- **Construction:** Spine 3.7.94 rig, 2 bones, over 2 pictures.
- **Skeleton (from the file):** Spine 3.7.94 · 2 bones · 2 slots · animations: animation (3.33 s)
- **Measured:** bright, vivid, warm and cool mixed, low contrast, glow or soft effect · brightness 67% · saturation 98% · contrast 2% · warm 0% / cool 50%
- **Palette (measured):** #35f601 green 80%, #14920b green 19%

### Paytable picture 1

`paytable_mob-01` · atlas · 1 parts · largest 112×116 · sheet `sheets/paytable_mob-01.webp`

- **Role:** A picture on the paytable pages.
- **Subject:** A small lightning coin.
- **Style:** Clean bevelled casino game interface.
- **Rendering:** Painted bevel and lettering.
- **Colour:** Measured: #f4b522, #f66006, #fdee70 (bright, vivid, warm).
- **Lighting:** Rim glow.
- **Ambience:** Functional.
- **Materials:** Lacquer, gold.
- **Variants:** One.
- **Motion:** None of its own.
- **Construction:** 1 picture(s).
- **Measured:** bright, vivid, warm, high contrast, strong highlights · brightness 63% · saturation 79% · contrast 64% · warm 87% / cool 13%
- **Palette (measured):** #f4b522 orange 31%, #f66006 orange 22%, #fdee70 gold 17%, #b76e0a brown 9%, #0f4fce blue 5%, #8d3a0a brown 2%

### Paytable picture 2

`paytable_mob-02` · atlas · 1 parts · largest 102×102 · sheet `sheets/paytable_mob-02.webp`

- **Role:** A picture on the paytable pages.
- **Subject:** A small Strike Coin.
- **Style:** Clean bevelled casino game interface.
- **Rendering:** Painted bevel and lettering.
- **Colour:** Measured: #0761f4, #f6c22a, #f9f37b (mid-tone, vivid, warm and cool mixed).
- **Lighting:** Rim glow.
- **Ambience:** Functional.
- **Materials:** Lacquer, gold.
- **Variants:** One.
- **Motion:** None of its own.
- **Construction:** 1 picture(s).
- **Measured:** mid-tone, vivid, warm and cool mixed, high contrast, strong highlights · brightness 59% · saturation 76% · contrast 70% · warm 48% / cool 50%
- **Palette (measured):** #0761f4 blue 24%, #f6c22a orange 18%, #f9f37b gold 13%, #c5790b orange 10%, #2b9bea blue 6%, #82f1f9 cyan 4%

### Paytable picture 3

`paytable_mob-03` · atlas · 1 parts · largest 827×510 · sheet `sheets/paytable_mob-03.webp`

- **Role:** A picture on the paytable pages.
- **Subject:** The Super Strike Coin collecting a GRAND, a 15 coin and a 1015 coin into 2030.
- **Style:** Clean bevelled casino game interface.
- **Rendering:** Painted bevel and lettering.
- **Colour:** Measured: #f5c129, #e9790d, #085ff8 (mid-tone, vivid, warm).
- **Lighting:** Rim glow.
- **Ambience:** Functional.
- **Materials:** Lacquer, gold.
- **Variants:** One.
- **Motion:** None of its own.
- **Construction:** 1 picture(s).
- **Measured:** mid-tone, vivid, warm, high contrast, strong highlights · brightness 58% · saturation 78% · contrast 74% · warm 82% / cool 17%
- **Palette (measured):** #f5c129 orange 26%, #e9790d orange 14%, #085ff8 blue 9%, #f9ee6e gold 7%, #dd080e red 5%, #ac1c0f red 4%

### Paytable picture 4

`paytable_mob-04` · atlas · 1 parts · largest 748×895 · sheet `sheets/paytable_mob-04.webp`

- **Role:** A picture on the paytable pages.
- **Subject:** The logo over a board of coins with multipliers (Strike Boost).
- **Style:** Clean bevelled casino game interface.
- **Rendering:** Painted bevel and lettering.
- **Colour:** Measured: #f2be2d, #190b4c, #cd8120 (mid-tone, vivid, warm).
- **Lighting:** Rim glow.
- **Ambience:** Functional.
- **Materials:** Lacquer, gold.
- **Variants:** One.
- **Motion:** None of its own.
- **Construction:** 1 picture(s).
- **Measured:** mid-tone, vivid, warm, high contrast · brightness 50% · saturation 76% · contrast 85% · warm 75% / cool 22%
- **Palette (measured):** #f2be2d orange 27%, #190b4c dark blue 13%, #cd8120 orange 12%, #9a532d orange 10%, #582940 dark magenta 8%, #ed680c orange 8%

### Paytable picture 5

`paytable_mob-05` · atlas · 1 parts · largest 262×251 · sheet `sheets/paytable_mob-05.webp`

- **Role:** A picture on the paytable pages.
- **Subject:** The GRAND coin.
- **Style:** Clean bevelled casino game interface.
- **Rendering:** Painted bevel and lettering.
- **Colour:** Measured: #f6d438, #d48718, #bc0402 (mid-tone, vivid, warm).
- **Lighting:** Rim glow.
- **Ambience:** Functional.
- **Materials:** Lacquer, gold.
- **Variants:** One.
- **Motion:** None of its own.
- **Construction:** 1 picture(s).
- **Measured:** mid-tone, vivid, warm, high contrast, hard-edged, strong highlights · brightness 54% · saturation 86% · contrast 82% · warm 100% / cool 0%
- **Palette (measured):** #f6d438 gold 36%, #d48718 orange 24%, #bc0402 red 22%, #7b0a01 dark red 7%, #ab530f brown 6%, #fef982 light gold 5%

### Paytable picture 6

`paytable_mob-06` · atlas · 1 parts · largest 251×251 · sheet `sheets/paytable_mob-06.webp`

- **Role:** A picture on the paytable pages.
- **Subject:** The MAJOR coin.
- **Style:** Clean bevelled casino game interface.
- **Rendering:** Painted bevel and lettering.
- **Colour:** Measured: #da9319, #f7e043, #1b8504 (mid-tone, vivid, warm and cool mixed).
- **Lighting:** Rim glow.
- **Ambience:** Functional.
- **Materials:** Lacquer, gold.
- **Variants:** One.
- **Motion:** None of its own.
- **Construction:** 1 picture(s).
- **Measured:** mid-tone, vivid, warm and cool mixed, high contrast, hard-edged, strong highlights · brightness 61% · saturation 86% · contrast 65% · warm 68% / cool 16%
- **Palette (measured):** #da9319 orange 30%, #f7e043 gold 28%, #1b8504 dark green 21%, #2b5a02 dark green 6%, #a85a0c brown 6%, #42c608 green 3%

### Paytable picture 7

`paytable_mob-07` · atlas · 1 parts · largest 251×251 · sheet `sheets/paytable_mob-07.webp`

- **Role:** A picture on the paytable pages.
- **Subject:** The MINOR coin.
- **Style:** Clean bevelled casino game interface.
- **Rendering:** Painted bevel and lettering.
- **Colour:** Measured: #f7df44, #e3a11d, #056cbf (mid-tone, vivid, warm and cool mixed).
- **Lighting:** Rim glow.
- **Ambience:** Functional.
- **Materials:** Lacquer, gold.
- **Variants:** One.
- **Motion:** None of its own.
- **Construction:** 1 picture(s).
- **Measured:** mid-tone, vivid, warm and cool mixed, high contrast, hard-edged, strong highlights · brightness 57% · saturation 82% · contrast 73% · warm 68% / cool 31%
- **Palette (measured):** #f7df44 gold 27%, #e3a11d orange 20%, #056cbf blue 16%, #c26d11 orange 14%, #074865 dark cyan 11%, #f7fa92 light gold 2%

### Paytable picture 8

`paytable_mob-08` · atlas · 1 parts · largest 251×251 · sheet `sheets/paytable_mob-08.webp`

- **Role:** A picture on the paytable pages.
- **Subject:** The MINI coin.
- **Style:** Clean bevelled casino game interface.
- **Rendering:** Painted bevel and lettering.
- **Colour:** Measured: #f9de43, #e3a01d, #c36e12 (mid-tone, vivid, warm).
- **Lighting:** Rim glow.
- **Ambience:** Functional.
- **Materials:** Lacquer, gold.
- **Variants:** One.
- **Motion:** None of its own.
- **Construction:** 1 picture(s).
- **Measured:** mid-tone, vivid, warm, high contrast, hard-edged · brightness 55% · saturation 78% · contrast 77% · warm 77% / cool 17%
- **Palette (measured):** #f9de43 gold 26%, #e3a01d orange 21%, #c36e12 orange 15%, #682a75 purple 14%, #a907ca magenta 6%, #8e470e brown 4%

### Paytable picture 9

`paytable_mob-09` · atlas · 1 parts · largest 871×157 · sheet `sheets/paytable_mob-09.webp`

- **Role:** A picture on the paytable pages.
- **Subject:** The pile of gold coins.
- **Style:** Clean bevelled casino game interface.
- **Rendering:** Painted bevel and lettering.
- **Colour:** Measured: #dcaa32, #bc671c, #8c5b1d (mid-tone, vivid, warm).
- **Lighting:** Rim glow.
- **Ambience:** Functional.
- **Materials:** Lacquer, gold.
- **Variants:** One.
- **Motion:** None of its own.
- **Construction:** 1 picture(s).
- **Measured:** mid-tone, vivid, warm, high contrast · brightness 44% · saturation 80% · contrast 67% · warm 100% / cool 0%
- **Palette (measured):** #dcaa32 orange 31%, #bc671c orange 25%, #8c5b1d brown 18%, #331c0a black 17%, #6e3110 brown 6%

### Paytable picture 10

`paytable_mob-10` · atlas · 1 parts · largest 422×475 · sheet `sheets/paytable_mob-10.webp`

- **Role:** A picture on the paytable pages.
- **Subject:** The fiery Super Strike Coin.
- **Style:** Clean bevelled casino game interface.
- **Rendering:** Painted bevel and lettering.
- **Colour:** Measured: #f9bf1f, #f17b08, #fcf267 (bright, vivid, warm).
- **Lighting:** Rim glow.
- **Ambience:** Functional.
- **Materials:** Lacquer, gold.
- **Variants:** One.
- **Motion:** None of its own.
- **Construction:** 1 picture(s).
- **Measured:** bright, vivid, warm, high contrast, strong highlights · brightness 63% · saturation 84% · contrast 68% · warm 83% / cool 17%
- **Palette (measured):** #f9bf1f orange 29%, #f17b08 orange 28%, #fcf267 gold 14%, #0751f2 blue 11%, #b15c10 brown 7%, #0898f9 blue 3%

### Paytable picture 11

`paytable_mob-11` · atlas · 1 parts · largest 415×416 · sheet `sheets/paytable_mob-11.webp`

- **Role:** A picture on the paytable pages.
- **Subject:** The Strike Coin.
- **Style:** Clean bevelled casino game interface.
- **Rendering:** Painted bevel and lettering.
- **Colour:** Measured: #f9c224, #0966fb, #f3fcf4 (bright, vivid, warm and cool mixed).
- **Lighting:** Rim glow.
- **Ambience:** Functional.
- **Materials:** Lacquer, gold.
- **Variants:** One.
- **Motion:** None of its own.
- **Construction:** 1 picture(s).
- **Measured:** bright, vivid, warm and cool mixed, high contrast, strong highlights · brightness 67% · saturation 73% · contrast 65% · warm 56% / cool 44%
- **Palette (measured):** #f9c224 orange 22%, #0966fb blue 17%, #f3fcf4 light green 9%, #faf477 gold 9%, #d77c11 orange 9%, #11e8fc cyan 7%

### Paytable picture 12

`paytable_mob-12` · atlas · 1 parts · largest 298×299 · sheet `sheets/paytable_mob-12.webp`

- **Role:** A picture on the paytable pages.
- **Subject:** The Bonus coin.
- **Style:** Clean bevelled casino game interface.
- **Rendering:** Painted bevel and lettering.
- **Colour:** Measured: #e7a425, #b76114, #fded45 (bright, vivid, warm).
- **Lighting:** Rim glow.
- **Ambience:** Functional.
- **Materials:** Lacquer, gold.
- **Variants:** One.
- **Motion:** None of its own.
- **Construction:** 1 picture(s).
- **Measured:** bright, vivid, warm, medium contrast, hard-edged, strong highlights · brightness 65% · saturation 82% · contrast 60% · warm 100% / cool 0%
- **Palette (measured):** #e7a425 orange 55%, #b76114 orange 23%, #fded45 gold 14%, #fffc86 light gold 5%, #6d3711 brown 2%

### Paytable picture 13

`paytable_mob-13` · atlas · 1 parts · largest 240×154 · sheet `sheets/paytable_mob-13.webp`

- **Role:** A picture on the paytable pages.
- **Subject:** The bells.
- **Style:** Clean bevelled casino game interface.
- **Rendering:** Painted bevel and lettering.
- **Colour:** Measured: #c38b28, #612d07, #eacd55 (mid-tone, vivid, warm).
- **Lighting:** Rim glow.
- **Ambience:** Functional.
- **Materials:** Lacquer, gold.
- **Variants:** One.
- **Motion:** None of its own.
- **Construction:** 1 picture(s).
- **Measured:** mid-tone, vivid, warm, high contrast, hard-edged · brightness 56% · saturation 75% · contrast 79% · warm 100% / cool 0% · brighter towards: top-right (1)
- **Palette (measured):** #c38b28 orange 36%, #612d07 brown 22%, #eacd55 gold 21%, #925413 brown 8%, #faf383 gold 8%, #f2e9c1 light gold 2%

### Paytable picture 14

`paytable_mob-14` · atlas · 1 parts · largest 243×141 · sheet `sheets/paytable_mob-14.webp`

- **Role:** A picture on the paytable pages.
- **Subject:** BAR BAR.
- **Style:** Clean bevelled casino game interface.
- **Rendering:** Painted bevel and lettering.
- **Colour:** Measured: #3b200d, #f4e073, #e5b738 (mid-tone, vivid, warm).
- **Lighting:** Rim glow.
- **Ambience:** Functional.
- **Materials:** Lacquer, gold.
- **Variants:** One.
- **Motion:** None of its own.
- **Construction:** 1 picture(s).
- **Measured:** mid-tone, vivid, warm, high contrast, hard-edged, strong highlights · brightness 53% · saturation 67% · contrast 84% · warm 100% / cool 0%
- **Palette (measured):** #3b200d brown 33%, #f4e073 gold 27%, #e5b738 orange 17%, #734714 brown 9%, #c08b2a orange 6%, #faf6d9 light gold 4%

### Paytable picture 15

`paytable_mob-15` · atlas · 1 parts · largest 303×135 · sheet `sheets/paytable_mob-15.webp`

- **Role:** A picture on the paytable pages.
- **Subject:** Watermelon and grapes.
- **Style:** Clean bevelled casino game interface.
- **Rendering:** Painted bevel and lettering.
- **Colour:** Measured: #a41b7f, #f7472f, #69a12f (mid-tone, vivid, warm and cool mixed).
- **Lighting:** Rim glow.
- **Ambience:** Functional.
- **Materials:** Lacquer, gold.
- **Variants:** One.
- **Motion:** None of its own.
- **Construction:** 1 picture(s).
- **Measured:** mid-tone, vivid, warm and cool mixed, high contrast, hard-edged · brightness 46% · saturation 72% · contrast 78% · warm 44% / cool 17% · brighter towards: top-left (1)
- **Palette (measured):** #a41b7f magenta 14%, #f7472f red 14%, #69a12f green 14%, #680a41 dark magenta 12%, #acdc5d green 10%, #32610f dark green 9%

### Paytable picture 16

`paytable_mob-16` · atlas · 1 parts · largest 324×187 · sheet `sheets/paytable_mob-16.webp`

- **Role:** A picture on the paytable pages.
- **Subject:** Plums, oranges and lemons.
- **Style:** Clean bevelled casino game interface.
- **Rendering:** Painted bevel and lettering.
- **Colour:** Measured: #df960d, #f4d747, #492a96 (mid-tone, vivid, warm).
- **Lighting:** Rim glow.
- **Ambience:** Functional.
- **Materials:** Lacquer, gold.
- **Variants:** One.
- **Motion:** None of its own.
- **Construction:** 1 picture(s).
- **Measured:** mid-tone, vivid, warm, high contrast, hard-edged · brightness 57% · saturation 78% · contrast 75% · warm 74% / cool 25% · brighter towards: bottom-right (1)
- **Palette (measured):** #df960d orange 28%, #f4d747 gold 20%, #492a96 purple 16%, #ed5b03 orange 14%, #fdf1a6 light gold 6%, #fbb319 orange 3%

### Paytable picture 17

`paytable_mob-17` · atlas · 1 parts · largest 229×142 · sheet `sheets/paytable_mob-17.webp`

- **Role:** A picture on the paytable pages.
- **Subject:** Cherries.
- **Style:** Clean bevelled casino game interface.
- **Rendering:** Painted bevel and lettering.
- **Colour:** Measured: #950f33, #d71f48, #de5075 (mid-tone, vivid, warm).
- **Lighting:** Rim glow.
- **Ambience:** Functional.
- **Materials:** Lacquer, gold.
- **Variants:** One.
- **Motion:** None of its own.
- **Construction:** 1 picture(s).
- **Measured:** mid-tone, vivid, warm, medium contrast, hard-edged · brightness 32% · saturation 77% · contrast 58% · warm 94% / cool 3% · brighter towards: top-left (1)
- **Palette (measured):** #950f33 red 43%, #d71f48 red 21%, #de5075 red 14%, #f383a2 red 6%, #92a34c green 4%, #3b440b brown 3%

### Paytable picture 18

`paytable_mob-18` · atlas · 1 parts · largest 839×362 · sheet `sheets/paytable_mob-18.webp`

- **Role:** A picture on the paytable pages.
- **Subject:** The 8 paylines on a 3x4 grid.
- **Style:** Clean bevelled casino game interface.
- **Rendering:** Painted bevel and lettering.
- **Colour:** Measured: #352401, #eb9903 (dark, vivid, warm).
- **Lighting:** Rim glow.
- **Ambience:** Functional.
- **Materials:** Lacquer, gold.
- **Variants:** One.
- **Motion:** None of its own.
- **Construction:** 1 picture(s).
- **Measured:** dark, vivid, warm, medium contrast · brightness 27% · saturation 98% · contrast 51% · warm 100% / cool 0%
- **Palette (measured):** #352401 black 74%, #eb9903 orange 25%

### BUY BONUS title

`buy_bonus_header` · atlas · 1 parts · largest 859×136 · sheet `sheets/buy_bonus_header.webp`

- **Role:** Title of the buy window.
- **Subject:** BUY BONUS in gold with a dark edge.
- **Style:** Casino bitmap font.
- **Rendering:** Bevelled glyphs with gloss and outline.
- **Colour:** Measured: #394664, #fbe60c, #f5a90d (mid-tone, vivid, warm and cool mixed).
- **Lighting:** Top highlight.
- **Ambience:** Celebratory.
- **Materials:** Coloured lacquer and gold.
- **Variants:** One.
- **Motion:** None of its own.
- **Construction:** 1 picture(s).
- **Measured:** mid-tone, vivid, warm and cool mixed, high contrast, hard-edged, strong highlights · brightness 54% · saturation 69% · contrast 74% · warm 66% / cool 34% · brighter towards: top (1)
- **Palette (measured):** #394664 blue 36%, #fbe60c gold 27%, #f5a90d orange 9%, #f9e55b gold 5%, #af3b0d brown 5%, #581e20 dark red 4%

### Bonus button (disabled)

`disabled` · atlas · 62 parts · largest 150×150 · sheet `sheets/disabled.webp`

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
- **Construction:** 62 picture(s).
- **Notes:** Read on Coin Strike 2's own sheet; the same design as in Coin Strike XXL (compared by eye).
- **Measured:** bright, muted, neutral, high contrast, glow or soft effect, strong highlights · brightness 100% · saturation 0% · contrast 100% · warm 0% / cool 0%
- **Palette (measured):** #fefefe white 100%

### Bonus button (pressed)

`down` · atlas · 62 parts · largest 150×150 · sheet `sheets/down.webp`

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
- **Construction:** 62 picture(s).
- **Notes:** Read on Coin Strike 2's own sheet; the same design as in Coin Strike XXL (compared by eye).
- **Measured:** bright, muted, neutral, low contrast, strong highlights · brightness 100% · saturation 0% · contrast 0% · warm 0% / cool 0%
- **Palette (measured):** #ffffff white 100%

### Bonus button (hovered)

`over` · atlas · 62 parts · largest 150×150 · sheet `sheets/over.webp`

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
- **Construction:** 62 picture(s).
- **Notes:** Read on Coin Strike 2's own sheet; the same design as in Coin Strike XXL (compared by eye).
- **Measured:** bright, muted, neutral, low contrast, strong highlights · brightness 100% · saturation 0% · contrast 0% · warm 0% / cool 0%
- **Palette (measured):** #ffffff white 100%

### Bonus button (normal)

`up` · atlas · 62 parts · largest 150×150 · sheet `sheets/up.webp`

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
- **Construction:** 62 picture(s).
- **Notes:** Read on Coin Strike 2's own sheet; the same design as in Coin Strike XXL (compared by eye).
- **Measured:** bright, muted, neutral, low contrast, strong highlights · brightness 100% · saturation 0% · contrast 0% · warm 0% / cool 0%
- **Palette (measured):** #ffffff white 100%

### Strike Boost picture

`sp_img` · atlas · 1 parts · largest 726×361 · sheet `sheets/sp_img.webp`

- **Role:** A paytable or intro picture (inference).
- **Subject:** A fiery Strike Coin pointing at a column of coins with values.
- **Style:** Promotional key art.
- **Rendering:** Painted composite.
- **Colour:** Measured: #f0a722, #c46c1f, #f9de5a (mid-tone, vivid, warm).
- **Lighting:** Radiant.
- **Ambience:** Inviting.
- **Materials:** Gold and colour.
- **Variants:** One.
- **Motion:** None of its own.
- **Construction:** 1 picture(s).
- **Measured:** mid-tone, vivid, warm, high contrast · brightness 58% · saturation 75% · contrast 78% · warm 81% / cool 18%
- **Palette (measured):** #f0a722 orange 38%, #c46c1f orange 14%, #f9de5a gold 10%, #fdf3ab light gold 6%, #0d60ef blue 5%, #875c5b red 5%


## Typography

Embedded fonts and lettering.

### HIGH STRIKE title

`high_strike` · atlas · 1 parts · largest 583×101 · sheet `sheets/high_strike.webp`

- **Role:** Card title.
- **Subject:** HIGH in white over STRIKE in blue chrome.
- **Style:** Casino bitmap font.
- **Rendering:** Bevelled glyphs with gloss and outline.
- **Colour:** Measured: #4f5f78, #fae033, #0786f9 (mid-tone, saturated, cool).
- **Lighting:** Top highlight.
- **Ambience:** Celebratory.
- **Materials:** Coloured lacquer and gold.
- **Variants:** One.
- **Motion:** None of its own.
- **Construction:** 1 picture(s).
- **Measured:** mid-tone, saturated, cool, high contrast · brightness 54% · saturation 60% · contrast 72% · warm 29% / cool 71% · brighter towards: top-left (1)
- **Palette (measured):** #4f5f78 blue 26%, #fae033 gold 17%, #0786f9 blue 12%, #252d50 dark blue 9%, #cbf0fa light cyan 6%, #82bbe9 blue 5%

### SUPER STRIKE title

`super_strike_txt` · atlas · 1 parts · largest 651×101 · sheet `sheets/super_strike_txt.webp`

- **Role:** Card title.
- **Subject:** SUPER STRIKE in blue chrome.
- **Style:** Casino bitmap font.
- **Rendering:** Bevelled glyphs with gloss and outline.
- **Colour:** Measured: #495872, #fade33, #0689fb (mid-tone, vivid, warm and cool mixed).
- **Lighting:** Top highlight.
- **Ambience:** Celebratory.
- **Materials:** Coloured lacquer and gold.
- **Variants:** One.
- **Motion:** None of its own.
- **Construction:** 1 picture(s).
- **Measured:** mid-tone, vivid, warm and cool mixed, high contrast, hard-edged · brightness 55% · saturation 60% · contrast 72% · warm 36% / cool 64% · brighter towards: top-left (1)
- **Palette (measured):** #495872 blue 24%, #fade33 gold 20%, #0689fb blue 10%, #6cbcf3 blue 8%, #8195aa blue 6%, #232848 dark blue 6%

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
- **Notes:** Read on Coin Strike 2's own sheet; the same design as in Coin Strike (compared by eye).
- **Measured:** mid-tone, vivid, warm, high contrast, strong highlights · brightness 57% · saturation 92% · contrast 83% · warm 100% / cool 0% · brighter towards: top (8)
- **Palette (measured):** #fcd40e gold 45%, #7a0e04 dark red 28%, #fee441 gold 13%, #b34705 brown 5%, #e3912d orange 5%, #37010e black 3%

### Orb counter font (high value)

`font_ball_hv` · atlas · 16 parts · largest 55×79 · sheet `sheets/font_ball_hv.webp`

- **Role:** Bitmap digits for coin values.
- **Subject:** Digits with +, /, x and point in gold with a dark outline.
- **Style:** Casino bitmap font.
- **Rendering:** Bevelled glyphs with gloss and outline.
- **Colour:** Measured: #fefad8, #951818, #fef8a7 (bright, saturated, warm).
- **Lighting:** Top highlight.
- **Ambience:** Celebratory.
- **Materials:** Coloured lacquer and gold.
- **Variants:** One.
- **Motion:** None of its own.
- **Construction:** 16 picture(s).
- **Measured:** bright, saturated, warm, high contrast, strong highlights · brightness 64% · saturation 48% · contrast 88% · warm 100% / cool 0%
- **Palette (measured):** #fefad8 light gold 41%, #951818 red 26%, #fef8a7 light gold 12%, #46010a dark red 7%, #c94c42 red 6%, #f19e8d red 5%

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
- **Notes:** Read on Coin Strike 2's own sheet; the same design as in Coin Strike (compared by eye).
- **Measured:** mid-tone, vivid, warm, high contrast, strong highlights · brightness 55% · saturation 86% · contrast 82% · warm 100% / cool 0% · brighter towards: top (1)
- **Palette (measured):** #fdeb4c gold 30%, #860603 dark red 29%, #f9bb1b orange 25%, #e80705 red 8%, #b70605 red 2%, #fef4a3 light gold 2%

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
- **Notes:** Read on Coin Strike 2's own sheet; the same design as in Coin Strike (compared by eye).
- **Measured:** mid-tone, vivid, warm, high contrast, strong highlights · brightness 54% · saturation 82% · contrast 86% · warm 100% / cool 0%
- **Palette (measured):** #6d0c05 dark red 39%, #fded47 gold 37%, #f8bd15 orange 9%, #fff197 light gold 8%, #280103 black 3%, #d3924a orange 2%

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
- **Notes:** Read on Coin Strike 2's own sheet; the same design as in Coin Strike (compared by eye).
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
- **Notes:** Read on Coin Strike 2's own sheet; the same design as in Coin Strike (compared by eye).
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
- `total_win`: 1 parts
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
- The files were read as the images the game loaded, split where a sprite sheet description was found (extract.py): 6945 components cut from 1232 textures, upright and unscaled.
- The art is at the size this client shipped it. Atlases carry a resize percentage (many are 50 to 69% of the source art), so the studio's working files are larger than what is here.
- Only the layout this viewport loaded was captured. A phone in portrait may load other backgrounds and sizes.
- Skeleton pictures are frames of the skeleton's own animations, drawn from the shipped parts (render_spine.py): bones, constraints, mesh deformation, clipping, colour and draw order are applied. Path constraints and two-colour tint are not, so a few effects can sit slightly off.
- Measures (palette, brightness, saturation, contrast, warm and cool, where the light sits) come from the pixels with fixed thresholds (measure.py), so two runs can be compared. Style, mood and technique are a reading by eye.
- The real game screens come from play of the same demo (the Game-GDDs capture of the same day, where one exists); they are the reference for how a character or a scene looks, and the skeleton frames are the reference for what it is built from.
- The blueprint of the whole package, piece by piece, is Art-package.md and art-package.json in the run folder.
- This is a competitor's art, kept for study inside the studio. It is a reference for direction and production method, not material to reuse.
