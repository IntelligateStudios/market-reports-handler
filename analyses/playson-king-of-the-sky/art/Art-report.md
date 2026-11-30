# King of the Sky: art report

playson · run `2026-11-29-1852-playson-king-of-the-sky` · captured 2026-11-29

Source: the provider's free-play demo, https://xplatformwl-lrs.box-int-54f2g.com/launch?partner=playsonsite-prod&gameName=king_of_the_sky&lang=en&wl=pl_gate

**Extracted:** 5047 named components from 967 textures in 967 atlases; 108 Spine skeletons; 157 frame sequences (3148 frames); 12 fonts. Grouped into 541 units of art.

What is **measured** is computed from the pixels by `measure.py`. What is **read** is the analyst's reading of the sheets, with inference marked.

## Art direction (read)

A storm-blue coin game ruled by a realistic bald eagle: a 5x3 board of dark glass cells that holds only gold coins and eagle tiles, under thunderclouds, with the eagle spread over the gold-and-chrome logo and blue lightning on every strike.

**Style.** Realistic painted wildlife (the eagle) set in a clean casino frame: steel-blue jackpot plates, dark glass cells and polished gold coins; no low symbols and no royals.

**Rendering.** Painted render with fine feather detail on the eagle; coins glossy gold; lightning, plasma and glows as additive sprites and frame sequences; a large Spine 3.7 rig for the eagle (171 bones).

**Colour.** Measured over the game's own art: the coolest of the six Playson games, blue 80% of hue, cool 76% against warm 22%: #1c2b49 dark blue 36%, #405981 blue 11%, #1c89fc blue 8%, #6185ab and #6bbcf6 blues 6% each, white #f2f9f6 5%. Saturated (0.59), mid-tone (0.41). Gold coins and the red-gold GRAND are the only warm notes.

**Lighting.** Storm light: clouds lit from within, lightning flashes, glowing cell frames; objects top-lit (measured light from the top).

**Ambience.** Majestic and tense: a raptor over a thunderstorm, with gold breaking through.

**Shape language.** A wide wingspan across the top; round coins; a strict grid of square cells.

**Materials.** Feathers, polished gold, blue glass, steel, cloud and lightning.

**Typography and lettering.** KING in gold and SKY in blue chrome; MAX WIN and TOTAL WIN in red with gold edges; MYSTERY JACKPOT and MYSTERY PRIZE lettered on coins; many bitmap digit sets in gold, red and blue.

**Motion.** The eagle levitates, attacks and anticipates; coins and eagles appear, fall, stick and multiply; mystery coins reveal; lightning and anticipation columns on reels; the background thunders.

**Variants and themes.** Golden Bonus and Eagle Bonus (the intro); sticky and mystery states of coins and eagles; three buy tiers (BONUS, SUPER BONUS, ULTRA BONUS).

**How it is built.** Spine 3.7.94 rigs over atlas pages; a 171-bone eagle; seven bitmap fonts; two loading pictures.

**Consistency.** Tight and restrained: one cool colour world, one character, gold as the only reward colour.

**What to take from it.** (1) A coin-only board lets one realistic character carry the theme. (2) Spread the character across the top over the logo: a wingspan frames the whole game. (3) Keep the world almost all blue (measured 76% cool) so every gold coin is a reward. (4) Mystery states lettered on the coin itself read without extra UI.

## Colour, measured

The game's own art (provider interface left out): mid-tone, saturated, cool, medium contrast · brightness 41% · saturation 59% · contrast 52% · warm 22% / cool 76% · brighter towards: top (93), top-left (33), bottom-right (31)

Palette: #1c2b49 dark blue 36%, #405981 blue 11%, #1c89fc blue 8%, #6185ab blue 6%, #6bbcf6 blue 6%, #f2f9f6 light green 5%, #090708 black 3%

| Art component | Units | Brightness | Saturation | Contrast | Warm / cool | Leading colours |
| --- | --- | --- | --- | --- | --- | --- |
| Backgrounds and environment | 1 | 31% | 60% | 35% | 0% / 99% | #2d477a blue 78%, #5f7faf blue 16% |
| Reel board | 1 | 18% | 80% | 20% | 0% / 100% | #09244a dark blue 90%, #cacccd grey 6%, #374d6c blue 3% |
| Symbols | 10 | 64% | 54% | 44% | 44% / 46% | #fafcf8 light green 19%, #6bb3f9 blue 16%, #f7d44a gold 12% |
| Characters | 1 | 51% | 58% | 40% | 20% / 74% | #41a4fa blue 32%, #0d68f9 blue 20%, #2e1f23 dark red 17% |
| Logo and title | 5 | 30% | 54% | 52% | 14% / 86% | #1d2a47 dark blue 55%, #435a7c blue 14%, #6683a0 blue 7% |
| Win celebrations and banners | 4 | 48% | 78% | 58% | 40% / 59% | #0864fd blue 24%, #c07b1d orange 11%, #0fa4f9 blue 9% |
| Effects | 7 | 56% | 70% | 51% | 15% / 84% | #1c8efe blue 42%, #53c5fc cyan 13%, #ddf8f9 light cyan 8% |
| Game interface | 10 | 47% | 66% | 72% | 43% / 55% | #102a4c dark blue 16%, #3c7cba blue 11%, #e59f14 orange 9% |
| Typography | 9 | 48% | 83% | 89% | 98% / 2% | #690603 dark red 20%, #fcec5e gold 19%, #f1c51b gold 14% |
| Provider interface (shared) | 493 | 33% | 75% | 46% | 41% / 53% | #31144c dark purple 42%, #f6b40d orange 8%, #670f08 dark red 6% |

## Backgrounds and environment

Full-screen scenes and the animated layers that sit on them.

### Storm clouds

`background` · skeleton · 12 parts · largest 2007×1539 · sheet `sheets/background.webp`

- **Role:** The backdrop.
- **Subject:** Dark blue thunderclouds lit from within.
- **Style:** Painted sky.
- **Rendering:** Soft painterly background.
- **Colour:** Measured: #2d477a, #5f7faf (mid-tone, vivid, cool).
- **Lighting:** Storm light: the clouds glow from within, with lightning.
- **Ambience:** Dramatic and stormy.
- **Materials:** Clouds, lightning.
- **Variants:** One.
- **Motion:** Idle and thunder.
- **Construction:** Spine 3.7.94 rig, 23 bones, over 12 pictures.
- **Skeleton (from the file):** Spine 3.7.94 · 23 bones · 26 slots · animations: idle (15.0 s), thunder (6.67 s)
- **Measured:** mid-tone, vivid, cool, medium contrast · brightness 31% · saturation 60% · contrast 35% · warm 0% / cool 99% · brighter towards: top-left (2), top-right (1), bottom-left (1)
- **Palette (measured):** #2d477a blue 78%, #5f7faf blue 16%


## Reel board

The frame, the reel backing, dividers, win lines and what holds the symbols.

### Board

`reels_bg` · atlas · 1 parts · largest 1203×791 · sheet `sheets/reels_bg.webp`

- **Role:** The 5x3 board.
- **Subject:** Dark blue glass cells with thin lines in a silver frame.
- **Style:** Clean bevelled casino game interface.
- **Rendering:** Painted bevel and lettering.
- **Colour:** Measured: #09244a, #cacccd, #374d6c (dark, vivid, cool).
- **Lighting:** Rim glow.
- **Ambience:** Functional.
- **Materials:** Blue glass, steel.
- **Variants:** One.
- **Motion:** None of its own.
- **Construction:** 1 picture(s).
- **Measured:** dark, vivid, cool, low contrast, glow or soft effect · brightness 18% · saturation 80% · contrast 20% · warm 0% / cool 100%
- **Palette (measured):** #09244a dark blue 90%, #cacccd grey 6%, #374d6c blue 3%, #97999a grey 2%


## Symbols

Every reel symbol: its still picture and its animated skeleton.

### Symbol page

`symbols-0` · atlas · 38 parts · largest 348×238 · sheet `sheets/symbols-0.webp`

- **Role:** The atlas page of the symbol stills.
- **Subject:** Eagle tiles, gold coins, dark empty tiles, MYSTERY JACKPOT / PRIZE coins and the jackpot words GRAND, MAJOR, MINOR, MINI.
- **Style:** Glossy casual-game 3D-look painting, chunky and readable.
- **Rendering:** Smooth painted render with a hard silhouette, no outline, glossy speculars.
- **Colour:** Measured: #1b1926, #dd8d1f, #fae86e (mid-tone, vivid, warm and cool mixed).
- **Lighting:** Top light with a bright rim.
- **Ambience:** Bright and lucky.
- **Variants:** One.
- **Motion:** None of its own.
- **Construction:** 38 picture(s).
- **Measured:** mid-tone, vivid, warm and cool mixed, high contrast, strong highlights · brightness 53% · saturation 61% · contrast 69% · warm 63% / cool 33% · brighter towards: top (5), top-left (4), bottom (1)
- **Palette (measured):** #1b1926 dark blue 13%, #dd8d1f orange 12%, #fae86e gold 12%, #f1c732 gold 10%, #a76413 brown 7%, #f1f4ee light green 6%

### Coin edges

`coins-0` · atlas · 31 parts · largest 102×107 · sheet `sheets/coins-0.webp`

- **Role:** Coin seen edge-on for flips.
- **Subject:** Thin gold coin edges.
- **Style:** Glossy treasure.
- **Rendering:** Painted gold with strong specular; additive flares.
- **Colour:** Measured: #f2b70a, #734601, #b78006 (mid-tone, vivid, warm).
- **Lighting:** Top light; self-lit flares.
- **Ambience:** Rewarding.
- **Materials:** Polished gold, enamel.
- **Variants:** One.
- **Motion:** None of its own.
- **Construction:** 31 picture(s).
- **Measured:** mid-tone, vivid, warm, medium contrast, hard-edged · brightness 59% · saturation 94% · contrast 57% · warm 100% / cool 0% · brighter towards: right (8), bottom-right (2)
- **Palette (measured):** #f2b70a orange 49%, #734601 brown 23%, #b78006 brown 19%, #fbeb64 gold 4%, #fef220 gold 3%

### Boost orb

`boost` · skeleton · 79 parts · largest 596×552 · sheet `sheets/boost.webp`

- **Role:** A boost that multiplies or collects coins (inference from its animations).
- **Subject:** A blue plasma ring with gold and blue rings, smoke and flares.
- **Style:** Glossy treasure.
- **Rendering:** Painted gold with strong specular; additive flares.
- **Colour:** Measured: #010816, #5695d4, #063057 (mid-tone, vivid, cool).
- **Lighting:** Top light; self-lit flares.
- **Ambience:** Rewarding.
- **Materials:** Polished gold, enamel.
- **Variants:** Several.
- **Motion:** Appearance, burst, collect, dispatch, fall, idle, multiply, trigger.
- **Construction:** Spine 3.7.94 rig, 33 bones, over 79 pictures.
- **Skeleton (from the file):** Spine 3.7.94 · 33 bones · 30 slots · animations: appearance (1.0 s), burst (1.33 s), collect (0.83 s), dispatch (0.67 s), fall (0.67 s), idle (7.33 s), multiply (1.0 s), trigger (1.0 s)
- **Measured:** mid-tone, vivid, cool, medium contrast, glow or soft effect · brightness 33% · saturation 76% · contrast 30% · warm 12% / cool 88% · brighter towards: right (6), bottom-right (4), bottom-left (1)
- **Palette (measured):** #010816 black 38%, #5695d4 blue 12%, #063057 dark blue 10%, #1092f6 blue 10%, #81d7fa cyan 6%, #fbfbf5 light yellow 4%

### Gold coin

`coin` · skeleton · 181 parts · largest 400×334 · sheet `sheets/coin.webp`

- **Role:** The coin symbol that carries a value or a jackpot.
- **Subject:** A plain polished gold coin; parts include coloured rings, lightning and square frames.
- **Style:** Glossy treasure.
- **Rendering:** Painted gold with strong specular; additive flares.
- **Colour:** Measured: #6cb4fc, #fafdfc, #f8ad0a (bright, saturated, warm and cool mixed).
- **Lighting:** Top light; self-lit flares.
- **Ambience:** Rewarding.
- **Materials:** Polished gold, enamel.
- **Variants:** Normal and sticky states.
- **Motion:** Appear, fall, idle, trigger, multiply, dispatch and sticky animations (motion sheet).
- **Construction:** Spine 3.7.94 rig, 34 bones, over 181 pictures.
- **Skeleton (from the file):** Spine 3.7.94 · 34 bones · 39 slots · animations: appear (0.97 s), dispatch (0.8 s), fall (0.8 s), idle (3.33 s), multiply (0.8 s), sticky_appear (0.97 s), sticky_disappear (0.97 s), sticky_idle (0.97 s), trigger (1.0 s)
- **Measured:** bright, saturated, warm and cool mixed, low contrast, glow or soft effect, strong highlights · brightness 70% · saturation 52% · contrast 22% · warm 18% / cool 66% · brighter towards: bottom-right (2)
- **Palette (measured):** #6cb4fc blue 46%, #fafdfc light green 21%, #f8ad0a orange 7%, #a1e5fc light cyan 5%, #1159fc blue 5%, #fee88f light gold 4%

### Eagle

`eagle` · skeleton · 60 parts · largest 400×334 · sheet `sheets/eagle.webp`

- **Role:** The eagle symbol of the Eagle Bonus (inference from the intro card).
- **Subject:** A white-headed bald eagle head with yellow beak, on a dark tile with a blue frame; wing and feather parts.
- **Style:** Realistic painted wildlife.
- **Rendering:** Smooth painted render with a hard silhouette, no outline, glossy speculars.
- **Colour:** Measured: #6db7fd, #f4fcfe, #1a2846 (bright, saturated, cool).
- **Lighting:** Top light with a bright rim.
- **Ambience:** Bright and lucky.
- **Materials:** Feathers.
- **Variants:** Normal, sticky and mystery reveal.
- **Motion:** Appear, fall, idle, win, multiply and sticky animations.
- **Construction:** Spine 3.7.94 rig, 31 bones, over 60 pictures.
- **Skeleton (from the file):** Spine 3.7.94 · 31 bones · 38 slots · animations: appear (0.97 s), dispatch (0.9 s), fall (0.5 s), idle (10.67 s), multiply (0.9 s), mystery_reveal (1.07 s), sticky_appear (0.97 s), sticky_disappear (0.97 s), sticky_idle (0.97 s), trigger (1.5 s), win (1.37 s)
- **Measured:** bright, saturated, cool, medium contrast, glow or soft effect, strong highlights · brightness 69% · saturation 44% · contrast 28% · warm 2% / cool 83% · brighter towards: bottom-right (2), bottom (2), top-left (2)
- **Palette (measured):** #6db7fd blue 49%, #f4fcfe light cyan 23%, #1a2846 dark blue 9%, #a3e3fb light cyan 8%, #1188fa blue 3%

### Flying eagle (jackpot)

`eagle_minor` · skeleton · 144 parts · largest 400×334 · sheet `sheets/eagle_minor.webp`

- **Role:** An eagle carrying a jackpot (inference from its jp_win animation).
- **Subject:** A bald eagle with spread wings, white tiles, blue plasma bursts and clouds.
- **Style:** Glossy casual-game 3D-look painting, chunky and readable.
- **Rendering:** Smooth painted render with a hard silhouette, no outline, glossy speculars.
- **Colour:** Measured: #fafdfe, #9cd4f6, #1483fd (bright, saturated, warm and cool mixed).
- **Lighting:** Top light with a bright rim.
- **Ambience:** Bright and lucky.
- **Variants:** Several.
- **Motion:** Appear, fall, idle, jp_win, multiply, trigger, win.
- **Construction:** Spine 3.7.94 rig, 30 bones, over 144 pictures.
- **Skeleton (from the file):** Spine 3.7.94 · 30 bones · 28 slots · animations: appear (1.0 s), dispatch (0.8 s), fall (0.67 s), idle (2.4 s), jp_win (1.17 s), multiply (0.9 s), trigger (1.63 s), win (1.17 s)
- **Measured:** bright, saturated, warm and cool mixed, medium contrast, strong highlights · brightness 68% · saturation 32% · contrast 37% · warm 9% / cool 55% · brighter towards: top (6)
- **Palette (measured):** #fafdfe light cyan 42%, #9cd4f6 light blue 15%, #1483fd blue 8%

### Mystery coin

`mystery_coin` · skeleton · 94 parts · largest 431×210 · sheet `sheets/mystery_coin.webp`

- **Role:** A coin that reveals a prize.
- **Subject:** A glowing gold-orange sun coin with fire flares and blue frames.
- **Style:** Glossy treasure.
- **Rendering:** Painted gold with strong specular; additive flares.
- **Colour:** Measured: #fefef2, #f8d34e, #f18c28 (bright, saturated, warm).
- **Lighting:** Top light; self-lit flares.
- **Ambience:** Rewarding.
- **Materials:** Polished gold, enamel.
- **Variants:** Reveal states.
- **Motion:** Appear, reveal_in/loop/out and trigger.
- **Construction:** Spine 3.7.94 rig, 22 bones, over 94 pictures.
- **Skeleton (from the file):** Spine 3.7.94 · 22 bones · 21 slots · animations: appear (0.87 s), fall (0.67 s), idle (2.03 s), reveal_in (2.0 s), reveal_loop (1.17 s), reveal_out (0.33 s), trigger (0.83 s)
- **Measured:** bright, saturated, warm, medium contrast, strong highlights · brightness 82% · saturation 49% · contrast 40% · warm 90% / cool 7%
- **Palette (measured):** #fefef2 light gold 30%, #f8d34e gold 29%, #f18c28 orange 18%, #fdf598 light gold 15%

### Mystery eagle

`mystery_eagle` · skeleton · 169 parts · largest 518×482 · sheet `sheets/mystery_eagle.webp`

- **Role:** An eagle tile that reveals a prize.
- **Subject:** The eagle head with a MYSTERY tag, blue frames and lightning.
- **Style:** Glossy casual-game 3D-look painting, chunky and readable.
- **Rendering:** Smooth painted render with a hard silhouette, no outline, glossy speculars.
- **Colour:** Measured: #6baffd, #f6fafb, #1d375b (mid-tone, saturated, cool).
- **Lighting:** Top light with a bright rim.
- **Ambience:** Bright and lucky.
- **Variants:** Reveal states.
- **Motion:** Appear, reveal and trigger animations.
- **Construction:** Spine 3.7.94 rig, 44 bones, over 169 pictures.
- **Skeleton (from the file):** Spine 3.7.94 · 44 bones · 43 slots · animations: appear (0.67 s), fall (0.4 s), idle (6.0 s), reveal_in (2.0 s), reveal_loop (1.17 s), reveal_out (0.33 s), trigger (1.0 s)
- **Measured:** mid-tone, saturated, cool, medium contrast, strong highlights · brightness 60% · saturation 50% · contrast 42% · warm 6% / cool 86% · brighter towards: bottom-left (3), top-left (2), top (1)
- **Palette (measured):** #6baffd blue 36%, #f6fafb light cyan 17%, #1d375b dark blue 17%, #117efd blue 7%, #496892 blue 5%, #a4dffd light blue 5%

### MYSTERY JACKPOT coin

`mystery` · atlas · 1 parts · largest 270×236 · sheet `sheets/mystery.webp`

- **Role:** A coin that reveals a jackpot.
- **Subject:** A gold sun coin lettered MYSTERY JACKPOT in red and gold.
- **Style:** Glossy treasure.
- **Rendering:** Painted gold with strong specular; additive flares.
- **Colour:** Measured: #f6b446, #f6c411, #fdee4e (bright, vivid, warm).
- **Lighting:** Top light; self-lit flares.
- **Ambience:** Rewarding.
- **Materials:** Polished gold, enamel.
- **Variants:** One.
- **Motion:** None of its own.
- **Construction:** 1 picture(s).
- **Measured:** bright, vivid, warm, high contrast, strong highlights · brightness 70% · saturation 74% · contrast 80% · warm 100% / cool 0%
- **Palette (measured):** #f6b446 orange 31%, #f6c411 gold 19%, #fdee4e gold 14%, #fef9cc light gold 10%, #e50907 red 9%, #fdf285 light gold 6%

### MYSTERY PRIZE coin

`mystery_cert` · atlas · 1 parts · largest 270×236 · sheet `sheets/mystery_cert.webp`

- **Role:** A coin that reveals a prize.
- **Subject:** A gold sun coin lettered MYSTERY PRIZE.
- **Style:** Glossy treasure.
- **Rendering:** Painted gold with strong specular; additive flares.
- **Colour:** Measured: #f8d11d, #ef8a1c, #fbe75a (bright, vivid, warm).
- **Lighting:** Top light; self-lit flares.
- **Ambience:** Rewarding.
- **Materials:** Polished gold, enamel.
- **Variants:** One.
- **Motion:** None of its own.
- **Construction:** 1 picture(s).
- **Measured:** bright, vivid, warm, high contrast, strong highlights · brightness 70% · saturation 76% · contrast 78% · warm 100% / cool 0%
- **Palette (measured):** #f8d11d gold 29%, #ef8a1c orange 23%, #fbe75a gold 17%, #e40807 red 10%, #fefbd3 light gold 8%, #fdf398 light gold 6%


## Characters

Mascots and full-figure character art, as skeletons and as painted poses.

### King eagle

`top_eagle` · skeleton · 209 parts · largest 667×667 · sheet `sheets/top_eagle.webp`

- **Role:** The game's character: a huge bald eagle spread over the logo.
- **Subject:** A bald eagle with broad brown wings, white head and talons, with lightning, a plasma ball and feathers.
- **Style:** Realistic painted wildlife over a casino frame.
- **Rendering:** Smooth painted render with a hard silhouette, no outline, glossy speculars.
- **Colour:** Measured: #41a4fa, #0d68f9, #2e1f23 (mid-tone, saturated, cool).
- **Lighting:** Top light with a bright rim.
- **Ambience:** Bright and lucky.
- **Materials:** Feathers, lightning.
- **Variants:** One.
- **Motion:** Levitating, attack, anticipation in/loop/out, start bonus and more (motion sheet).
- **Construction:** Spine 3.7.94 rig, 171 bones, over 209 pictures.
- **Skeleton (from the file):** Spine 3.7.94 · 171 bones · 171 slots · animations: 1_levitating (15.0 s), 2_attack (1.6 s), 3_anticipation_in (1.8 s), 3_anticipation_loop (0.5 s), 3_anticipation_out (1.0 s), 4_start_bonus (4.0 s), 4_start_extra_bonus (2.9 s), 5_bonus_loop (2.17 s), 6_bonus_multiplier (3.03 s), energy_ball_idle (0.47 s), levitating_feathers (0.5 s), levitating_speedlines (6.0 s)
- **Measured:** mid-tone, saturated, cool, medium contrast, strong highlights · brightness 51% · saturation 58% · contrast 40% · warm 20% / cool 74% · brighter towards: top-left (16), bottom-right (12), bottom-left (11)
- **Palette (measured):** #41a4fa blue 32%, #0d68f9 blue 20%, #2e1f23 dark red 17%, #f2fefe light cyan 11%, #a0eafd light cyan 6%, #5e4447 red 6%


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

### King of the Sky logo

`logo` · skeleton · 44 parts · largest 342×350 · sheet `sheets/logo.webp`

- **Role:** The title under the eagle.
- **Subject:** KING in gold, OF THE in small type and SKY in blue chrome, with a crown-like flare and lightning.
- **Style:** Bevelled casino title.
- **Rendering:** Painted gold with strong specular; additive flares.
- **Colour:** Measured: #f7fcfa, #186efa, #4e83df (mid-tone, saturated, warm and cool mixed).
- **Lighting:** Top light; self-lit flares.
- **Ambience:** Rewarding.
- **Materials:** Gold, blue chrome.
- **Variants:** One.
- **Motion:** Idle, collect, transform, bonus idle, start extra bonus.
- **Construction:** Spine 3.7.94 rig, 15 bones, over 44 pictures.
- **Skeleton (from the file):** Spine 3.7.94 · 15 bones · 24 slots · animations: bonus_idle (2.33 s), collect (0.83 s), idle (4.23 s), start_extra_bonus (2.33 s), transform (3.37 s)
- **Measured:** mid-tone, saturated, warm and cool mixed, medium contrast, strong highlights · brightness 58% · saturation 55% · contrast 57% · warm 46% / cool 45% · brighter towards: bottom (7), top (2), top-right (1)
- **Palette (measured):** #f7fcfa light green 22%, #186efa blue 16%, #4e83df blue 7%, #0e080b black 7%, #93dff7 light cyan 4%, #fbf1a5 light gold 4%

### Logo lightning

`logo_lightning` · skeleton · 69 parts · largest 431×210 · sheet `sheets/logo_lightning.webp`

- **Role:** Lightning over the logo.
- **Subject:** Blue lightning strokes.
- **Style:** Hand-painted VFX.
- **Rendering:** Pre-rendered frame sequences and glows, additive.
- **Colour:** Measured: #aff5fe, #69b1fa, #1270fd (bright, saturated, cool).
- **Lighting:** Self-lit.
- **Ambience:** Lively.
- **Materials:** Light, fire, sparkle.
- **Variants:** One.
- **Motion:** Idle loop.
- **Construction:** Spine 3.7.94 rig, 10 bones, over 69 pictures.
- **Skeleton (from the file):** Spine 3.7.94 · 10 bones · 9 slots · animations: idle (11.63 s)
- **Measured:** bright, saturated, cool, medium contrast, glow or soft effect, strong highlights · brightness 67% · saturation 58% · contrast 27% · warm 0% / cool 99%
- **Palette (measured):** #aff5fe light cyan 33%, #69b1fa blue 31%, #1270fd blue 28%, #edffff light cyan 4%, #1db0fb blue 2%

### Loading picture (landscape)

`landscape` · atlas · 1 parts · largest 3076×3076 · sheet `sheets/landscape.webp`

- **Role:** Key art while loading.
- **Subject:** The eagle over the logo and two boards of coins and eagles in a storm.
- **Style:** Promotional key art.
- **Rendering:** Painted composite.
- **Colour:** Measured: #1d2a47, #465d7d, #7797b2 (mid-tone, saturated, cool).
- **Lighting:** Radiant.
- **Ambience:** Inviting.
- **Materials:** Gold and colour.
- **Variants:** One.
- **Motion:** None of its own.
- **Construction:** 1 picture(s).
- **Measured:** mid-tone, saturated, cool, medium contrast, hard-edged · brightness 29% · saturation 54% · contrast 52% · warm 12% / cool 88%
- **Palette (measured):** #1d2a47 dark blue 58%, #465d7d blue 16%, #7797b2 blue 8%, #040509 black 4%, #c28d29 orange 3%, #afc7d2 light cyan 2%

### Loading picture (portrait)

`portrait` · atlas · 1 parts · largest 3076×3076 · sheet `sheets/portrait.webp`

- **Role:** Key art for upright phones.
- **Subject:** The eagle and logo over stacked boards in a storm.
- **Style:** Promotional key art.
- **Rendering:** Painted composite.
- **Colour:** Measured: #1d2a47, #435a7d, #6783a1 (mid-tone, saturated, cool).
- **Lighting:** Radiant.
- **Ambience:** Inviting.
- **Materials:** Gold and colour.
- **Variants:** One.
- **Motion:** None of its own.
- **Construction:** 1 picture(s).
- **Measured:** mid-tone, saturated, cool, medium contrast, hard-edged · brightness 31% · saturation 54% · contrast 52% · warm 14% / cool 85%
- **Palette (measured):** #1d2a47 dark blue 54%, #435a7d blue 13%, #6783a1 blue 8%, #95b9d1 blue 6%, #040509 black 4%, #b87d24 orange 4%


## Win celebrations and banners

Big-win tiers, feature intro and outro banners, prize bursts.

### Bonus intro picture

`bonus-1` · atlas · 1 parts · largest 1871×478 · sheet `sheets/bonus-1.webp`

- **Role:** A picture of both bonuses.
- **Subject:** Coins with values, multipliers x2 x3 x5 and jackpot coins around a board, and GRAND 1000x in red-gold.
- **Style:** Promotional key art.
- **Rendering:** Painted composite.
- **Colour:** Measured: #bd7c1e, #0d264a, #e9bf32 (mid-tone, vivid, warm and cool mixed).
- **Lighting:** Radiant.
- **Ambience:** Inviting.
- **Materials:** Gold and colour.
- **Variants:** One.
- **Motion:** None of its own.
- **Construction:** 1 picture(s).
- **Measured:** mid-tone, vivid, warm and cool mixed, high contrast · brightness 50% · saturation 71% · contrast 82% · warm 66% / cool 32%
- **Palette (measured):** #bd7c1e orange 24%, #0d264a dark blue 17%, #e9bf32 gold 12%, #728c92 cyan 7%, #f7e960 gold 6%, #f7f4b6 light gold 5%

### Total win plate

`total_win` · skeleton · 80 parts · largest 380×214 · sheet `sheets/total_win.webp`

- **Role:** Banner behind the total win.
- **Subject:** A red plate in a steel-blue frame with lightning and TOTAL WIN lettering.
- **Style:** Hand-painted VFX.
- **Rendering:** Pre-rendered frame sequences and glows, additive.
- **Colour:** Measured: #6985f9, #068ffc, #b00102 (mid-tone, vivid, cool).
- **Lighting:** Self-lit.
- **Ambience:** Lively.
- **Materials:** Light, fire, sparkle.
- **Variants:** Activation and win.
- **Motion:** Two animations.
- **Construction:** Spine 3.7.94 rig, 18 bones, over 80 pictures.
- **Skeleton (from the file):** Spine 3.7.94 · 18 bones · 17 slots · animations: activation (1.0 s), win (0.67 s)
- **Measured:** mid-tone, vivid, cool, medium contrast, glow or soft effect, strong highlights · brightness 57% · saturation 62% · contrast 55% · warm 23% / cool 76% · brighter towards: top (2)
- **Palette (measured):** #6985f9 blue 19%, #068ffc blue 18%, #b00102 red 17%, #a2d4fc light blue 16%, #e6f6fe light cyan 16%, #27dcfd cyan 6%

### Big win / grand win

`big_win` · skeleton · 91 parts · largest 894×528 · sheet `sheets/big_win.webp`

- **Role:** The win celebration.
- **Subject:** GRAND in red-gold over blue lightning bursts, with gold sparks.
- **Style:** Hand-painted VFX.
- **Rendering:** Pre-rendered frame sequences and glows, additive.
- **Colour:** Measured: #0962fd, #119ffc, #a20502 (mid-tone, vivid, cool).
- **Lighting:** Self-lit.
- **Ambience:** Lively.
- **Materials:** Light, fire, sparkle.
- **Variants:** Grand win and total wins 1–3.
- **Motion:** Four animations.
- **Construction:** Spine 3.7.94 rig, 19 bones, over 91 pictures.
- **Skeleton (from the file):** Spine 3.7.94 · 19 bones · 23 slots · animations: grand_win (13.0 s), total_win1 (6.0 s), total_win2 (6.67 s), total_win3 (9.33 s)
- **Measured:** mid-tone, vivid, cool, medium contrast, glow or soft effect · brightness 43% · saturation 91% · contrast 38% · warm 24% / cool 76% · brighter towards: bottom-right (4), top (1), bottom (1)
- **Palette (measured):** #0962fd blue 51%, #119ffc blue 15%, #a20502 red 9%, #6788fb blue 6%, #f6e139 gold 5%, #eec311 gold 2%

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

### Bonus pieces

`bonus-0` · atlas · 5 parts · largest 918×1254 · sheet `sheets/bonus-0.webp`

- **Role:** Loose bonus pieces.
- **Subject:** Small eagle tiles, a strip of coins and a steel bar.
- **Style:** Hand-painted VFX.
- **Rendering:** Pre-rendered frame sequences and glows, additive.
- **Colour:** Measured: #122644, #c9861d, #4d545b (mid-tone, vivid, warm and cool mixed).
- **Lighting:** Self-lit.
- **Ambience:** Lively.
- **Materials:** Light, fire, sparkle.
- **Variants:** One.
- **Motion:** None of its own.
- **Construction:** 5 picture(s).
- **Measured:** mid-tone, vivid, warm and cool mixed, high contrast · brightness 48% · saturation 60% · contrast 85% · warm 48% / cool 51% · brighter towards: top (3)
- **Palette (measured):** #122644 dark blue 21%, #c9861d orange 14%, #4d545b grey 8%, #eaf1ed light green 7%, #f8ea62 gold 5%, #14a9f6 blue 3%

### Sticky cell frame

`reel_top_fx` · skeleton · 2 parts · largest 1653×1218 · sheet `sheets/reel_top_fx.webp`

- **Role:** Glowing frame on a sticky cell.
- **Subject:** A blue neon rectangle.
- **Style:** Hand-painted VFX.
- **Rendering:** Pre-rendered frame sequences and glows, additive.
- **Colour:** Measured: #1c88fe, #a1e5fc, #49cbfc (mid-tone, vivid, cool).
- **Lighting:** Self-lit.
- **Ambience:** Lively.
- **Materials:** Light, fire, sparkle.
- **Variants:** One.
- **Motion:** Sticky.
- **Construction:** Spine 3.7.94 rig, 4 bones, over 2 pictures.
- **Skeleton (from the file):** Spine 3.7.94 · 4 bones · 3 slots · animations: sticky (0.8 s)
- **Measured:** mid-tone, vivid, cool, medium contrast, glow or soft effect · brightness 51% · saturation 85% · contrast 38% · warm 0% / cool 100%
- **Palette (measured):** #1c88fe blue 90%, #a1e5fc light cyan 5%, #49cbfc cyan 5%

### Sticky lightning

`sticky_lightning` · skeleton · 3 parts · largest 336×269 · sheet `sheets/sticky_lightning.webp`

- **Role:** Lightning on a sticky cell.
- **Subject:** A blue-white lightning bolt.
- **Style:** Hand-painted VFX.
- **Rendering:** Pre-rendered frame sequences and glows, additive.
- **Colour:** Measured: #29367e, #407677, #224e4b (mid-tone, saturated, cool).
- **Lighting:** Self-lit.
- **Ambience:** Lively.
- **Materials:** Light, fire, sparkle.
- **Variants:** One.
- **Motion:** Sticky.
- **Construction:** Spine 3.7.94 rig, 4 bones, over 3 pictures.
- **Skeleton (from the file):** Spine 3.7.94 · 4 bones · 3 slots · animations: sticky (0.3 s)
- **Measured:** mid-tone, saturated, cool, medium contrast, glow or soft effect · brightness 35% · saturation 58% · contrast 51% · warm 1% / cool 91%
- **Palette (measured):** #29367e blue 43%, #407677 cyan 16%, #224e4b dark cyan 12%, #57b187 green 9%, #5c57b8 blue 6%, #8d8ea3 grey 5%

### Reel anticipation

`anticipation` · skeleton · 63 parts · largest 334×636 · sheet `sheets/anticipation.webp`

- **Role:** Lightning column on a reel that may land a feature.
- **Subject:** A tall frame of blue lightning.
- **Style:** Hand-painted VFX.
- **Rendering:** Pre-rendered frame sequences and glows, additive.
- **Colour:** Measured: #1d8bfe, #35befc, #86dffd (mid-tone, vivid, cool).
- **Lighting:** Self-lit.
- **Ambience:** Lively.
- **Materials:** Light, fire, sparkle.
- **Variants:** In, loop, out.
- **Motion:** Three animations.
- **Construction:** Spine 3.7.94 rig, 6 bones, over 63 pictures.
- **Skeleton (from the file):** Spine 3.7.94 · 6 bones · 5 slots · animations: in (1.07 s), loop (0.83 s), out (0.83 s)
- **Measured:** mid-tone, vivid, cool, medium contrast, glow or soft effect · brightness 55% · saturation 82% · contrast 36% · warm 0% / cool 100% · brighter towards: left (7), top (6), bottom-left (5)
- **Palette (measured):** #1d8bfe blue 72%, #35befc cyan 16%, #86dffd light cyan 10%, #d9fafd light cyan 2%

### Anticipation background

`anticipation_bg_fx` · skeleton · 23 parts · largest 550×398 · sheet `sheets/anticipation_bg_fx.webp`

- **Role:** Lightning behind the board.
- **Subject:** Blue lightning network.
- **Style:** Hand-painted VFX.
- **Rendering:** Pre-rendered frame sequences and glows, additive.
- **Colour:** Measured: #085efd, #1da4fa (mid-tone, vivid, cool).
- **Lighting:** Self-lit.
- **Ambience:** Lively.
- **Materials:** Light, fire, sparkle.
- **Variants:** One.
- **Motion:** One animation.
- **Construction:** Spine 3.7.94 rig, 5 bones, over 23 pictures.
- **Skeleton (from the file):** Spine 3.7.94 · 5 bones · 4 slots · animations: animation (0.77 s)
- **Measured:** mid-tone, vivid, cool, medium contrast, glow or soft effect · brightness 37% · saturation 95% · contrast 30% · warm 0% / cool 100% · brighter towards: bottom-right (4), bottom (1)
- **Palette (measured):** #085efd blue 86%, #1da4fa blue 10%

### GRAND anticipation

`anticipation_grand` · skeleton · 27 parts · largest 332×294 · sheet `sheets/anticipation_grand.webp`

- **Role:** Lightning cell for a near grand.
- **Subject:** Cyan lightning in square cells.
- **Style:** Hand-painted VFX.
- **Rendering:** Pre-rendered frame sequences and glows, additive.
- **Colour:** Measured: #2bc0fd, #79ccfd, #dbfcfe (bright, saturated, cool).
- **Lighting:** Self-lit.
- **Ambience:** Lively.
- **Materials:** Light, fire, sparkle.
- **Variants:** In, loop, out.
- **Motion:** Three animations.
- **Construction:** Spine 3.7.94 rig, 3 bones, over 27 pictures.
- **Skeleton (from the file):** Spine 3.7.94 · 3 bones · 2 slots · animations: in (0.83 s), loop (0.83 s), out (0.2 s)
- **Measured:** bright, saturated, cool, medium contrast, glow or soft effect, strong highlights · brightness 78% · saturation 53% · contrast 39% · warm 0% / cool 100%
- **Palette (measured):** #2bc0fd cyan 33%, #79ccfd blue 30%, #dbfcfe light cyan 24%, #82f8fd light cyan 12%

### Board glow

`glow_around_reel` · atlas · 1 parts · largest 1203×791 · sheet `sheets/glow_around_reel.webp`

- **Role:** Glow around the board.
- **Subject:** A soft blue rectangular glow.
- **Style:** Hand-painted VFX.
- **Rendering:** Pre-rendered frame sequences and glows, additive.
- **Colour:** Measured: #4ab2ff (bright, vivid, cool).
- **Lighting:** Self-lit.
- **Ambience:** Lively.
- **Materials:** Light, fire, sparkle.
- **Variants:** One.
- **Motion:** None of its own.
- **Construction:** 1 picture(s).
- **Measured:** bright, vivid, cool, low contrast, glow or soft effect · brightness 63% · saturation 71% · contrast 1% · warm 0% / cool 100%
- **Palette (measured):** #4ab2ff blue 100%


## Game interface

Buttons, counters and panels drawn for this game.

### Paytable pictures

`paytable-0` · atlas · 18 parts · largest 917×597 · sheet `sheets/paytable-0.webp`

- **Role:** Pictures on the paytable.
- **Subject:** Eagle tiles and coins.
- **Style:** Clean bevelled casino game interface.
- **Rendering:** Painted bevel and lettering.
- **Colour:** Measured: #132442, #e49f12, #f9eb63 (mid-tone, vivid, warm and cool mixed).
- **Lighting:** Rim glow.
- **Ambience:** Functional.
- **Materials:** Lacquer, gold.
- **Variants:** One.
- **Motion:** None of its own.
- **Construction:** 18 picture(s).
- **Measured:** mid-tone, vivid, warm and cool mixed, high contrast, strong highlights · brightness 50% · saturation 66% · contrast 77% · warm 58% / cool 40% · brighter towards: top (3), top-left (2)
- **Palette (measured):** #132442 dark blue 15%, #e49f12 orange 15%, #f9eb63 gold 9%, #392007 brown 9%, #9a5912 brown 9%, #f1f7f1 light green 7%

### Buy window parts

`buy_popup-0` · atlas · 17 parts · largest 559×1076 · sheet `sheets/buy_popup-0.webp`

- **Role:** The buy window.
- **Subject:** Eagle card pictures, ULTRA BONUS, SUPER BONUS and BONUS titles, plus and minus buttons in blue steel.
- **Style:** Clean bevelled casino game interface.
- **Rendering:** Painted bevel and lettering.
- **Colour:** Measured: #103963, #3979b8, #edf0ef (mid-tone, vivid, cool).
- **Lighting:** Rim glow.
- **Ambience:** Functional.
- **Materials:** Lacquer, gold.
- **Variants:** One.
- **Motion:** None of its own.
- **Construction:** 17 picture(s).
- **Measured:** mid-tone, vivid, cool, high contrast · brightness 43% · saturation 66% · contrast 76% · warm 21% / cool 79% · brighter towards: top (10), top-left (1)
- **Palette (measured):** #103963 dark blue 35%, #3979b8 blue 21%, #edf0ef white 7%, #9199a4 grey 5%, #0c649e blue 4%, #f3ca2d gold 4%

### BONUS buy button

`buy_button-0` · atlas · 8 parts · largest 201×210 · sheet `sheets/buy_button-0.webp`

- **Role:** The buy button on the left.
- **Subject:** A red square with a gold cart and BONUS, in states.
- **Style:** Clean bevelled casino game interface.
- **Rendering:** Painted bevel and lettering.
- **Colour:** Measured: #b10808, #5a0404, #f22a26 (mid-tone, vivid, warm).
- **Lighting:** Rim glow.
- **Ambience:** Functional.
- **Materials:** Lacquer, gold.
- **Variants:** Normal, hover, pressed, disabled.
- **Motion:** None of its own.
- **Construction:** 8 picture(s).
- **Measured:** mid-tone, vivid, warm, high contrast, hard-edged · brightness 33% · saturation 78% · contrast 68% · warm 98% / cool 2% · brighter towards: top (4)
- **Palette (measured):** #b10808 red 33%, #5a0404 dark red 16%, #f22a26 red 16%, #fff367 gold 6%, #fe6156 red 6%, #7c6e36 brown 5%

### Respin counter

`respin_panel` · skeleton · 66 parts · largest 519×130 · sheet `sheets/respin_panel.webp`

- **Role:** The respins-left panel.
- **Subject:** A blue steel bar with three cells and digits 1–3.
- **Style:** Clean bevelled casino game interface.
- **Rendering:** Painted bevel and lettering.
- **Colour:** Measured: #6788f7, #143063, #8cd3fb (mid-tone, vivid, cool).
- **Lighting:** Rim glow.
- **Ambience:** Functional.
- **Materials:** Lacquer, gold.
- **Variants:** Per count.
- **Motion:** Start, static and end per count.
- **Construction:** Spine 3.7.94 rig, 17 bones, over 66 pictures.
- **Skeleton (from the file):** Spine 3.7.94 · 17 bones · 23 slots · animations: 1_end (0.5 s), 1_start (1.0 s), 1_static (0.0 s), 2_end (0.5 s), 2_start (1.0 s), 2_static (0.0 s), 3_end (0.5 s), 3_start (1.0 s), 3_static (0.0 s), end (0.5 s), start (0.5 s)
- **Measured:** mid-tone, vivid, cool, medium contrast · brightness 51% · saturation 60% · contrast 40% · warm 0% / cool 93% · brighter towards: top (2), bottom (1)
- **Palette (measured):** #6788f7 blue 25%, #143063 dark blue 16%, #8cd3fb light blue 15%, #255897 blue 12%, #067dfb blue 9%, #e8f8fb light cyan 8%

### GRAND jackpot plate

`grand` · skeleton · 39 parts · largest 296×296 · sheet `sheets/grand.webp`

- **Role:** Top jackpot meter.
- **Subject:** GRAND in red-gold on a steel plate with a flare.
- **Style:** Clean bevelled casino game interface.
- **Rendering:** Painted bevel and lettering.
- **Colour:** Measured: #0e43fb, #fea316, #2684f8 (mid-tone, vivid, warm and cool mixed).
- **Lighting:** Rim glow.
- **Ambience:** Functional.
- **Materials:** Lacquer, gold.
- **Variants:** Idle, bonus, counter activation, win.
- **Motion:** Five animations.
- **Construction:** Spine 3.7.94 rig, 18 bones, over 39 pictures.
- **Skeleton (from the file):** Spine 3.7.94 · 18 bones · 19 slots · animations: counter_activation (0.5 s), idle (3.0 s), idle_bonus (3.0 s), win (1.0 s), win_bonus (1.0 s)
- **Measured:** mid-tone, vivid, warm and cool mixed, medium contrast, glow or soft effect · brightness 50% · saturation 72% · contrast 51% · warm 30% / cool 67% · brighter towards: top (3), bottom (1)
- **Palette (measured):** #0e43fb blue 30%, #fea316 orange 13%, #2684f8 blue 11%, #ffc869 orange 10%, #213e75 dark blue 10%, #e8f9f9 light cyan 7%

### MINI jackpot plate

`mini` · skeleton · 5 parts · largest 243×68 · sheet `sheets/mini.webp`

- **Role:** Jackpot meter.
- **Subject:** MINI in gold on a steel-blue plate.
- **Style:** Clean bevelled casino game interface.
- **Rendering:** Painted bevel and lettering.
- **Colour:** Measured: #203b73, #0947c5, #f4f9f7 (mid-tone, vivid, cool).
- **Lighting:** Rim glow.
- **Ambience:** Functional.
- **Materials:** Lacquer, gold.
- **Variants:** Idle and win.
- **Motion:** Idle and win.
- **Construction:** Spine 3.7.94 rig, 13 bones, over 5 pictures.
- **Skeleton (from the file):** Spine 3.7.94 · 13 bones · 12 slots · animations: idle (3.0 s), win (1.0 s)
- **Measured:** mid-tone, vivid, cool, high contrast · brightness 35% · saturation 67% · contrast 67% · warm 7% / cool 90% · brighter towards: bottom (1), top (1)
- **Palette (measured):** #203b73 dark blue 48%, #0947c5 blue 14%, #f4f9f7 light cyan 6%, #395c9f blue 6%, #bec1c3 grey 3%, #8e8c92 grey 3%

### MAJOR jackpot plate

`major` · skeleton · 2 parts · largest 156×41 · sheet `sheets/major.webp`

- **Role:** Jackpot meter.
- **Subject:** MAJOR in gold on a steel-blue plate.
- **Style:** Clean bevelled casino game interface.
- **Rendering:** Painted bevel and lettering.
- **Colour:** Measured: #0d4101, #f6f56b, #e70102 (mid-tone, vivid, warm and cool mixed).
- **Lighting:** Rim glow.
- **Ambience:** Functional.
- **Materials:** Lacquer, gold.
- **Variants:** Idle and win.
- **Motion:** Idle and win.
- **Construction:** Spine 3.7.94 rig, 13 bones, over 2 pictures.
- **Skeleton (from the file):** Spine 3.7.94 · 13 bones · 12 slots · animations: idle (3.0 s), win (1.0 s)
- **Measured:** mid-tone, vivid, warm and cool mixed, high contrast, strong highlights · brightness 46% · saturation 82% · contrast 82% · warm 63% / cool 18% · brighter towards: top (1)
- **Palette (measured):** #0d4101 dark green 26%, #f6f56b gold 18%, #e70102 red 11%, #550c00 dark red 7%, #2a6a02 dark green 6%, #aa0405 red 5%

### MINOR jackpot plate

`minor` · skeleton · 2 parts · largest 143×39 · sheet `sheets/minor.webp`

- **Role:** Jackpot meter.
- **Subject:** MINOR in gold on a steel-blue plate.
- **Style:** Clean bevelled casino game interface.
- **Rendering:** Painted bevel and lettering.
- **Colour:** Measured: #042250, #f5f58a, #08449d (mid-tone, vivid, warm and cool mixed).
- **Lighting:** Rim glow.
- **Ambience:** Functional.
- **Materials:** Lacquer, gold.
- **Variants:** Idle and win.
- **Motion:** Idle and win.
- **Construction:** Spine 3.7.94 rig, 13 bones, over 2 pictures.
- **Skeleton (from the file):** Spine 3.7.94 · 13 bones · 12 slots · animations: idle (3.0 s), win (1.0 s)
- **Measured:** mid-tone, vivid, warm and cool mixed, high contrast, hard-edged, strong highlights · brightness 47% · saturation 74% · contrast 85% · warm 57% / cool 41% · brighter towards: top (1)
- **Palette (measured):** #042250 dark blue 20%, #f5f58a light gold 18%, #08449d blue 12%, #f9dd38 gold 8%, #590b00 dark red 7%, #ea0203 red 7%

### Multiplier value

`multiplier_value` · skeleton · 19 parts · largest 332×294 · sheet `sheets/multiplier_value.webp`

- **Role:** The flash when a multiplier is applied.
- **Subject:** Blue square frames, glow and slashes.
- **Style:** Hand-painted VFX.
- **Rendering:** Pre-rendered frame sequences and glows, additive.
- **Colour:** Measured: #edf7fe, #7bb8fb, #4f82e8 (bright, saturated, cool).
- **Lighting:** Self-lit.
- **Ambience:** Lively.
- **Materials:** Light, fire, sparkle.
- **Variants:** One.
- **Motion:** Appear, increase, multiply.
- **Construction:** Spine 3.7.94 rig, 11 bones, over 19 pictures.
- **Skeleton (from the file):** Spine 3.7.94 · 11 bones · 10 slots · animations: appear (1.47 s), increase (0.9 s), multiply (1.0 s)
- **Measured:** bright, saturated, cool, low contrast, glow or soft effect, strong highlights · brightness 69% · saturation 49% · contrast 18% · warm 0% / cool 93%
- **Palette (measured):** #edf7fe light blue 30%, #7bb8fb blue 30%, #4f82e8 blue 18%, #0679fd blue 17%, #31b9fa cyan 4%, #bedcfb light blue 2%

### Total win bar

`total_win_panel` · atlas · 1 parts · largest 298×46 · sheet `sheets/total_win_panel.webp`

- **Role:** A thin bar.
- **Subject:** A light grey bar.
- **Style:** Clean bevelled casino game interface.
- **Rendering:** Painted bevel and lettering.
- **Colour:** Measured: #d1d1d1, #9d9d9d (bright, muted, neutral).
- **Lighting:** Rim glow.
- **Ambience:** Functional.
- **Materials:** Lacquer, gold.
- **Variants:** One.
- **Motion:** None of its own.
- **Construction:** 1 picture(s).
- **Measured:** bright, muted, neutral, medium contrast, hard-edged · brightness 78% · saturation 0% · contrast 28% · warm 0% / cool 0% · brighter towards: top (1)
- **Palette (measured):** #d1d1d1 grey 81%, #9d9d9d grey 19%


## Typography

Embedded fonts and lettering.

### MAX WIN title

`maxwin` · atlas · 1 parts · largest 1000×350 · sheet `sheets/maxwin.webp`

- **Role:** Shown at the top win (inference).
- **Subject:** MAX WIN in red with gold edge.
- **Style:** Casino bitmap font.
- **Rendering:** Bevelled glyphs with gloss and outline.
- **Colour:** Measured: #d50904, #740902, #fae856 (mid-tone, vivid, warm).
- **Lighting:** Top highlight.
- **Ambience:** Celebratory.
- **Materials:** Coloured lacquer and gold.
- **Variants:** One.
- **Motion:** None of its own.
- **Construction:** 1 picture(s).
- **Measured:** mid-tone, vivid, warm, high contrast, hard-edged, strong highlights · brightness 48% · saturation 83% · contrast 88% · warm 100% / cool 0% · brighter towards: top (1)
- **Palette (measured):** #d50904 red 27%, #740902 dark red 22%, #fae856 gold 21%, #efc00d gold 9%, #fefed9 light gold 7%, #da871f orange 6%

### TOTAL WIN title

`totalwin` · atlas · 1 parts · largest 1000×350 · sheet `sheets/totalwin.webp`

- **Role:** Heading of the total win.
- **Subject:** TOTAL WIN in red with gold edge.
- **Style:** Casino bitmap font.
- **Rendering:** Bevelled glyphs with gloss and outline.
- **Colour:** Measured: #e10804, #fae75b, #6b0602 (mid-tone, vivid, warm).
- **Lighting:** Top highlight.
- **Ambience:** Celebratory.
- **Materials:** Coloured lacquer and gold.
- **Variants:** One.
- **Motion:** None of its own.
- **Construction:** 1 picture(s).
- **Measured:** mid-tone, vivid, warm, high contrast, hard-edged, strong highlights · brightness 48% · saturation 83% · contrast 90% · warm 100% / cool 0% · brighter towards: top (1)
- **Palette (measured):** #e10804 red 20%, #fae75b gold 19%, #6b0602 dark red 18%, #a10903 red 9%, #f1c817 gold 9%, #d4861a orange 9%

### Coin value font

`bonus_symbols_bitmap` · atlas · 15 parts · largest 73×90 · sheet `sheets/bonus_symbols_bitmap.webp`

- **Role:** Bitmap digits for values shown in play.
- **Subject:** Digits 0–9 with x, + or point in gold, red or blue, outlined.
- **Style:** Casino bitmap font.
- **Rendering:** Bevelled glyphs with gloss and outline.
- **Colour:** Measured: #570305, #fde62d, #cb7e10 (mid-tone, vivid, warm).
- **Lighting:** Top highlight.
- **Ambience:** Celebratory.
- **Materials:** Coloured lacquer and gold.
- **Variants:** One.
- **Motion:** None of its own.
- **Construction:** 15 picture(s).
- **Measured:** mid-tone, vivid, warm, high contrast, strong highlights · brightness 48% · saturation 84% · contrast 90% · warm 100% / cool 0% · brighter towards: top (10)
- **Palette (measured):** #570305 dark red 41%, #fde62d gold 20%, #cb7e10 orange 13%, #fefcbf light gold 7%, #fde86f gold 7%, #ecb120 orange 6%

### Total win font

`font_total` · atlas · 15 parts · largest 209×257 · sheet `sheets/font_total.webp`

- **Role:** Bitmap digits for values shown in play.
- **Subject:** Digits 0–9 with x, + or point in gold, red or blue, outlined.
- **Style:** Casino bitmap font.
- **Rendering:** Bevelled glyphs with gloss and outline.
- **Colour:** Measured: #7d0504, #fbeb4a, #b16f0b (mid-tone, vivid, warm).
- **Lighting:** Top highlight.
- **Ambience:** Celebratory.
- **Materials:** Coloured lacquer and gold.
- **Variants:** One.
- **Motion:** None of its own.
- **Construction:** 15 picture(s).
- **Measured:** mid-tone, vivid, warm, high contrast, strong highlights · brightness 50% · saturation 82% · contrast 91% · warm 100% / cool 0% · brighter towards: top (12)
- **Palette (measured):** #7d0504 dark red 26%, #fbeb4a gold 22%, #b16f0b brown 15%, #eab014 orange 15%, #fefda5 light gold 8%, #0e0101 black 7%

### Jackpot value font

`jackpot_panel_bitmap` · atlas · 13 parts · largest 47×58 · sheet `sheets/jackpot_panel_bitmap.webp`

- **Role:** Bitmap digits for values shown in play.
- **Subject:** Digits 0–9 with x, + or point in gold, red or blue, outlined.
- **Style:** Casino bitmap font.
- **Rendering:** Bevelled glyphs with gloss and outline.
- **Colour:** Measured: #5c0702, #f9d835, #cb8113 (mid-tone, vivid, warm).
- **Lighting:** Top highlight.
- **Ambience:** Celebratory.
- **Materials:** Coloured lacquer and gold.
- **Variants:** One.
- **Motion:** None of its own.
- **Construction:** 13 picture(s).
- **Measured:** mid-tone, vivid, warm, high contrast, hard-edged, strong highlights · brightness 51% · saturation 83% · contrast 88% · warm 100% / cool 0%
- **Palette (measured):** #5c0702 dark red 36%, #f9d835 gold 25%, #cb8113 orange 13%, #f7d265 orange 10%, #fffaaa light gold 7%, #e3a62f orange 7%

### Line win font

`line_win_bitmap` · atlas · 14 parts · largest 50×61 · sheet `sheets/line_win_bitmap.webp`

- **Role:** Bitmap digits for values shown in play.
- **Subject:** Digits 0–9 with x, + or point in gold, red or blue, outlined.
- **Style:** Casino bitmap font.
- **Rendering:** Bevelled glyphs with gloss and outline.
- **Colour:** Measured: #5a0503, #fade5d, #c57c10 (mid-tone, vivid, warm).
- **Lighting:** Top highlight.
- **Ambience:** Celebratory.
- **Materials:** Coloured lacquer and gold.
- **Variants:** One.
- **Motion:** None of its own.
- **Construction:** 14 picture(s).
- **Measured:** mid-tone, vivid, warm, high contrast, strong highlights · brightness 47% · saturation 84% · contrast 88% · warm 100% / cool 0%
- **Palette (measured):** #5a0503 dark red 44%, #fade5d gold 26%, #c57c10 orange 9%, #f9de1d gold 9%, #fffbbb light gold 5%, #e8b41e orange 4%

### Multiplier font

`multiplier_bitmap` · atlas · 14 parts · largest 50×63 · sheet `sheets/multiplier_bitmap.webp`

- **Role:** Bitmap digits for values shown in play.
- **Subject:** Digits 0–9 with x, + or point in gold, red or blue, outlined.
- **Style:** Casino bitmap font.
- **Rendering:** Bevelled glyphs with gloss and outline.
- **Colour:** Measured: #ecfeff, #024862, #000612 (mid-tone, vivid, cool).
- **Lighting:** Top highlight.
- **Ambience:** Celebratory.
- **Materials:** Coloured lacquer and gold.
- **Variants:** One.
- **Motion:** None of its own.
- **Construction:** 14 picture(s).
- **Measured:** mid-tone, vivid, cool, high contrast, hard-edged, strong highlights · brightness 50% · saturation 68% · contrast 98% · warm 0% / cool 100%
- **Palette (measured):** #ecfeff light cyan 24%, #024862 dark cyan 23%, #000612 black 22%, #30c0de cyan 19%, #0887a7 cyan 5%, #a3f7fe light cyan 4%

### Sticky boost font

`sticky_boost_bitmap` · atlas · 15 parts · largest 73×90 · sheet `sheets/sticky_boost_bitmap.webp`

- **Role:** Bitmap digits for values shown in play.
- **Subject:** Digits 0–9 with x, + or point in gold, red or blue, outlined.
- **Style:** Casino bitmap font.
- **Rendering:** Bevelled glyphs with gloss and outline.
- **Colour:** Measured: #de070e, #fdcd1e, #af1508 (mid-tone, vivid, warm).
- **Lighting:** Top highlight.
- **Ambience:** Celebratory.
- **Materials:** Coloured lacquer and gold.
- **Variants:** One.
- **Motion:** None of its own.
- **Construction:** 15 picture(s).
- **Measured:** mid-tone, vivid, warm, high contrast · brightness 44% · saturation 89% · contrast 72% · warm 100% / cool 0% · brighter towards: top (10)
- **Palette (measured):** #de070e red 29%, #fdcd1e gold 20%, #af1508 red 16%, #ffdd69 gold 11%, #ca6a0d orange 10%, #6c0801 dark red 6%

### To-grand counter font

`symbols_to_grand_bitmap` · atlas · 13 parts · largest 45×55 · sheet `sheets/symbols_to_grand_bitmap.webp`

- **Role:** Bitmap digits for values shown in play.
- **Subject:** Digits 0–9 with x, + or point in gold, red or blue, outlined.
- **Style:** Casino bitmap font.
- **Rendering:** Bevelled glyphs with gloss and outline.
- **Colour:** Measured: #db070d, #af1607, #fed96c (mid-tone, vivid, warm).
- **Lighting:** Top highlight.
- **Ambience:** Celebratory.
- **Materials:** Coloured lacquer and gold.
- **Variants:** One.
- **Motion:** None of its own.
- **Construction:** 13 picture(s).
- **Measured:** mid-tone, vivid, warm, high contrast · brightness 42% · saturation 87% · contrast 73% · warm 100% / cool 0%
- **Palette (measured):** #db070d red 29%, #af1607 red 19%, #fed96c orange 16%, #bf6213 orange 12%, #fbc631 orange 10%, #611500 dark red 6%


## Provider interface (shared)

The provider's common controls, lobby and promotion art, the same in all its games. Not this game's art direction.

- `common-0`: 43 parts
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
- `center`: 1 parts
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
- The files were read as the images the game loaded, split where a sprite sheet description was found (extract.py): 5047 components cut from 967 textures, upright and unscaled.
- The art is at the size this client shipped it. Atlases carry a resize percentage (many are 50 to 69% of the source art), so the studio's working files are larger than what is here.
- Only the layout this viewport loaded was captured. A phone in portrait may load other backgrounds and sizes.
- Skeleton pictures are frames of the skeleton's own animations, drawn from the shipped parts (render_spine.py): bones, constraints, mesh deformation, clipping, colour and draw order are applied. Path constraints and two-colour tint are not, so a few effects can sit slightly off.
- Measures (palette, brightness, saturation, contrast, warm and cool, where the light sits) come from the pixels with fixed thresholds (measure.py), so two runs can be compared. Style, mood and technique are a reading by eye.
- The real game screens come from play of the same demo (the Game-GDDs capture of the same day, where one exists); they are the reference for how a character or a scene looks, and the skeleton frames are the reference for what it is built from.
- The blueprint of the whole package, piece by piece, is Art-package.md and art-package.json in the run folder.
- This is a competitor's art, kept for study inside the studio. It is a reference for direction and production method, not material to reuse.
