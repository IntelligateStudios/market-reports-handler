# 4 Pots Riches: art report

playson · run `2026-11-29-1844-playson-4-pots-riches` · captured 2026-11-29

Source: the provider's free-play demo, https://xplatformwl-lrs.box-int-54f2g.com/launch?partner=playsonsite-prod&gameName=4_pots_riches_mob&lang=en&wl=pl_gate

**Extracted:** 7505 named components from 997 textures in 997 atlases; 130 Spine skeletons; 267 frame sequences (5531 frames); 12 fonts. Grouped into 578 units of art.

What is **measured** is computed from the pixels by `measure.py`. What is **read** is the analyst's reading of the sheets, with inference marked.

## Art direction (read)

A sunny Irish luck slot: a 5x3 board of gold-framed tiles (horseshoe, harp, ale, pouch, royals) on a green valley, a grinning leprechaun as the wild, and above the board three enamel pots, blue COLLECT, violet MULTI and red MYSTERY, crowned by a glass Super Pot full of gold, all tied together by rainbows and flying coins.

**Style.** Glossy casual-game 3D-look painting with a cartoon character (the leprechaun) and a painted landscape backdrop; symbols sit on coloured tiles in gold frames; casino lettering in red and gold.

**Rendering.** Smooth painted render with hard silhouettes and glossy speculars; additive rainbow, sparkle and fire effects; long frame sequences of coin fountains and heaps; Spine 3.7 rigs.

**Colour.** Measured over the game's own art: warm 50% against cool 33%, orange 28%, green 26%, yellow 16%, blue 16% of hue: #f29110 orange 12%, #78a20d green 8%, near-black green #071b12 14%, light yellow #faf8f3 and light gold #f7e289 7% each, gold #f9d71b 5%, red #ee1808. Mid-tone (0.50), vivid (0.75), strong highlights. Each pot owns one hue (blue, violet, red), echoed on its coins and label.

**Lighting.** Bright daylight on the valley, objects top-lit (measured light from the top and top-right); gold and glass get strong speculars; rainbows and sparkles are emitted.

**Ambience.** Cheerful, sunny and generous: gold everywhere and rainbows on every win.

**Shape language.** Round pots and coins; square tiles in gold frames; the arc of the rainbow; the leprechaun's tall hat.

**Materials.** Gold coins and frames, coloured enamel cauldrons, clear glass, green felt, wood (logo plank), grass and sky.

**Typography and lettering.** A big red 4 and gold POTS RICHES on a plank; pot labels COLLECT, MULTI, MYSTERY on coloured ribbons; MAX WIN and TOTAL WIN in red with gold edges; gold-yellow digits with red-brown outlines.

**Motion.** Royals bounce; mid symbols glint; the leprechaun animates on a win; coins fly from the board to the pots, which fill, glow and pour; a rainbow beam activates a pot; the Super Pot fills.

**Variants and themes.** Three pots by colour and one Super Pot; plain and multiplier wild; two buy cards.

**How it is built.** Spine 3.7.94 rigs over atlas pages; large frame sequences for coin fountains (five collector pages); bitmap fonts; landscape and portrait loading pictures.

**Consistency.** Strong: the pot colours run through coins, labels and buy cards; gold and rainbow tie the feature art to the theme.

**What to take from it.** (1) Put the feature meters on the screen as objects (pots that fill) instead of numbers. (2) Give each feature a colour and repeat it on its coin, its pot and its label. (3) A glass Super Pot above coloured pots reads instantly as the top prize. (4) A warm palette (measured 50% warm) on a green landscape keeps a luck theme sunny.

## Colour, measured

The game's own art (provider interface left out): mid-tone, vivid, warm and cool mixed, medium contrast, strong highlights · brightness 50% · saturation 75% · contrast 48% · warm 50% / cool 33% · brighter towards: top (219), top-right (108), right (88)

Palette: #071b12 black 14%, #f29110 orange 12%, #78a20d green 8%, #faf8f3 light yellow 7%, #f7e289 light gold 7%, #f9d71b gold 5%, #ee1808 red 3%, #610f0c dark red 2%

| Art component | Units | Brightness | Saturation | Contrast | Warm / cool | Leading colours |
| --- | --- | --- | --- | --- | --- | --- |
| Backgrounds and environment | 3 | 32% | 89% | 56% | 19% / 57% | #072425 black 34%, #7b9f0e green 26%, #395d10 dark green 16% |
| Reel board | 9 | 64% | 75% | 22% | 88% / 0% | #fdb307 orange 67%, #f2dd9b light gold 15%, #000000 black 12% |
| Symbols | 14 | 55% | 71% | 40% | 57% / 35% | #f7c415 gold 13%, #f8f6f0 light orange 10%, #ae690b brown 9% |
| Characters | 1 | 47% | 84% | 37% | 84% / 8% | #a67005 brown 28%, #741c04 dark red 23%, #f9c04a orange 14% |
| Logo and title | 6 | 39% | 80% | 57% | 25% / 51% | #07120b black 26%, #659909 green 16%, #2b510c dark green 9% |
| Win celebrations and banners | 7 | 52% | 78% | 50% | 77% / 19% | #f19e32 orange 14%, #fce288 light gold 11%, #e80f08 red 8% |
| Effects | 18 | 59% | 71% | 37% | 74% / 18% | #f58e0e orange 20%, #f7e38c light gold 15%, #072502 black 10% |
| Game interface | 17 | 62% | 64% | 50% | 62% / 14% | #f3a713 orange 22%, #fefefd light yellow 21%, #da5c11 orange 8% |
| Typography | 11 | 48% | 86% | 65% | 98% / 0% | #902c0d red 19%, #fce113 gold 15%, #cc621e orange 14% |
| Provider interface (shared) | 488 | 32% | 76% | 47% | 41% / 54% | #31144c dark purple 42%, #f6b40d orange 8%, #670f08 dark red 6% |
| Other | 4 | 63% | 41% | 40% | 35% / 56% | #fdfdfc light yellow 32%, #695d5b grey 12%, #295cd5 blue 7% |

## Backgrounds and environment

Full-screen scenes and the animated layers that sit on them.

### Bonus board fire

`bonus_background` · skeleton · 37 parts · largest 432×389 · sheet `sheets/bonus_background.webp`

- **Role:** Fire glow around the board in the bonus.
- **Subject:** A rectangular frame of orange fire.
- **Style:** Hand-painted VFX.
- **Rendering:** Pre-rendered frame sequences and glows, additive.
- **Colour:** Measured: #ff1201, #fe5d06, #fea90b (mid-tone, vivid, warm).
- **Lighting:** Self-lit.
- **Ambience:** Lively.
- **Materials:** Light, fire, sparkle.
- **Variants:** One.
- **Motion:** Loop.
- **Construction:** Spine 3.7.94 rig, 8 bones, over 37 pictures.
- **Skeleton (from the file):** Spine 3.7.94 · 8 bones · 11 slots · animations: expand (0.43 s), feature_symbol_fall (1.0 s), idle (1.0 s), win (1.0 s)
- **Measured:** mid-tone, vivid, warm, medium contrast, glow or soft effect · brightness 43% · saturation 94% · contrast 50% · warm 99% / cool 1% · brighter towards: top-right (21), top (9), right (1)
- **Palette (measured):** #ff1201 red 55%, #fe5d06 orange 19%, #fea90b orange 16%, #fee790 light gold 5%, #fdc852 orange 3%, #fe8930 orange 2%

### Main background light

`main_background` · skeleton · 4 parts · largest 432×389 · sheet `sheets/main_background.webp`

- **Role:** Light over the backdrop.
- **Subject:** A gold flare and a frame.
- **Style:** Hand-painted VFX.
- **Rendering:** Pre-rendered frame sequences and glows, additive.
- **Colour:** Measured: #ffb301, #fdb544, #fff8a5 (bright, vivid, warm).
- **Lighting:** Self-lit.
- **Ambience:** Lively.
- **Materials:** Light, fire, sparkle.
- **Variants:** One.
- **Motion:** Idle.
- **Construction:** Spine 3.7.94 rig, 3 bones, over 4 pictures.
- **Skeleton (from the file):** Spine 3.7.94 · 3 bones · 4 slots · animations: idle (4.0 s), win (1.0 s)
- **Measured:** bright, vivid, warm, low contrast, glow or soft effect · brightness 73% · saturation 95% · contrast 6% · warm 100% / cool 0%
- **Palette (measured):** #ffb301 orange 88%, #fdb544 orange 7%, #fff8a5 light gold 3%

### Green valley

`background` · atlas · 1 parts · largest 2500×2500 · sheet `sheets/background.webp`

- **Role:** The backdrop behind the board.
- **Subject:** A sunlit green Irish valley with a path, hills and trees under a blue sky.
- **Style:** Painted landscape.
- **Rendering:** Soft painterly background.
- **Colour:** Measured: #072425, #7b9f0e, #395d10 (mid-tone, vivid, warm and cool mixed).
- **Lighting:** Natural daylight.
- **Ambience:** Calm.
- **Materials:** Grass, sky, trees.
- **Variants:** One.
- **Motion:** None of its own.
- **Construction:** 1 picture(s).
- **Measured:** mid-tone, vivid, warm and cool mixed, medium contrast, hard-edged · brightness 31% · saturation 88% · contrast 57% · warm 13% / cool 62% · brighter towards: top-right (1)
- **Palette (measured):** #072425 black 37%, #7b9f0e green 28%, #395d10 dark green 17%, #023af1 blue 8%, #1c7fef blue 3%


## Reel board

The frame, the reel backing, dividers, win lines and what holds the symbols.

### Payline set 0

`lines-0` · atlas · 6 parts · largest 1000×350 · sheet `sheets/lines-0.webp`

- **Role:** Payline strokes over the board.
- **Subject:** Thin coloured line strokes.
- **Style:** None (technical piece).
- **Rendering:** Flat.
- **Colour:** Measured: #f1dfa1, #ccc095 (bright, saturated, warm).
- **Lighting:** None.
- **Ambience:** Neutral.
- **Materials:** None.
- **Variants:** One.
- **Motion:** None of its own.
- **Construction:** 6 picture(s).
- **Measured:** bright, saturated, warm, high contrast, glow or soft effect, strong highlights · brightness 85% · saturation 32% · contrast 60% · warm 100% / cool 0% · brighter towards: top (1)
- **Palette (measured):** #f1dfa1 light gold 86%, #ccc095 yellow 13%

### Payline set 1

`lines-1` · atlas · 3 parts · largest 1000×347 · sheet `sheets/lines-1.webp`

- **Role:** Payline strokes over the board.
- **Subject:** Thin coloured line strokes.
- **Style:** None (technical piece).
- **Rendering:** Flat.
- **Colour:** Measured: #f4dd99 (bright, saturated, warm).
- **Lighting:** None.
- **Ambience:** Neutral.
- **Materials:** None.
- **Variants:** One.
- **Motion:** None of its own.
- **Construction:** 3 picture(s).
- **Measured:** bright, saturated, warm, high contrast, glow or soft effect, strong highlights · brightness 86% · saturation 37% · contrast 96% · warm 100% / cool 0%
- **Palette (measured):** #f4dd99 light orange 99%

### Payline set 2

`lines-2` · atlas · 3 parts · largest 1000×338 · sheet `sheets/lines-2.webp`

- **Role:** Payline strokes over the board.
- **Subject:** Thin coloured line strokes.
- **Style:** None (technical piece).
- **Rendering:** Flat.
- **Colour:** Measured: #f3dd9a (bright, saturated, warm).
- **Lighting:** None.
- **Ambience:** Neutral.
- **Materials:** None.
- **Variants:** One.
- **Motion:** None of its own.
- **Construction:** 3 picture(s).
- **Measured:** bright, saturated, warm, high contrast, glow or soft effect, strong highlights · brightness 86% · saturation 36% · contrast 98% · warm 100% / cool 0%
- **Palette (measured):** #f3dd9a light gold 99%

### Payline set 3

`lines-3` · atlas · 3 parts · largest 1000×330 · sheet `sheets/lines-3.webp`

- **Role:** Payline strokes over the board.
- **Subject:** Thin coloured line strokes.
- **Style:** None (technical piece).
- **Rendering:** Flat.
- **Colour:** Measured: #f4de9b (bright, saturated, warm).
- **Lighting:** None.
- **Ambience:** Neutral.
- **Materials:** None.
- **Variants:** One.
- **Motion:** None of its own.
- **Construction:** 3 picture(s).
- **Measured:** bright, saturated, warm, high contrast, glow or soft effect, strong highlights · brightness 86% · saturation 36% · contrast 97% · warm 100% / cool 0%
- **Palette (measured):** #f4de9b light gold 99%

### Payline set 4

`lines-4` · atlas · 3 parts · largest 1000×319 · sheet `sheets/lines-4.webp`

- **Role:** Payline strokes over the board.
- **Subject:** Thin coloured line strokes.
- **Style:** None (technical piece).
- **Rendering:** Flat.
- **Colour:** Measured: #f3df9c (bright, saturated, warm).
- **Lighting:** None.
- **Ambience:** Neutral.
- **Materials:** None.
- **Variants:** One.
- **Motion:** None of its own.
- **Construction:** 3 picture(s).
- **Measured:** bright, saturated, warm, high contrast, glow or soft effect, strong highlights · brightness 87% · saturation 35% · contrast 62% · warm 100% / cool 0%
- **Palette (measured):** #f3df9c light gold 99%

### Payline set 5

`lines-5` · atlas · 4 parts · largest 1000×302 · sheet `sheets/lines-5.webp`

- **Role:** Payline strokes over the board.
- **Subject:** Thin coloured line strokes.
- **Style:** None (technical piece).
- **Rendering:** Flat.
- **Colour:** Measured: #f3dd99 (bright, saturated, warm).
- **Lighting:** None.
- **Ambience:** Neutral.
- **Materials:** None.
- **Variants:** One.
- **Motion:** None of its own.
- **Construction:** 4 picture(s).
- **Measured:** bright, saturated, warm, high contrast, glow or soft effect, strong highlights · brightness 86% · saturation 37% · contrast 98% · warm 100% / cool 0%
- **Palette (measured):** #f3dd99 light gold 99%

### Payline set 6

`lines-6` · atlas · 3 parts · largest 1000×168 · sheet `sheets/lines-6.webp`

- **Role:** Payline strokes over the board.
- **Subject:** Thin coloured line strokes.
- **Style:** None (technical piece).
- **Rendering:** Flat.
- **Colour:** Measured: #f4dd9b (bright, saturated, warm).
- **Lighting:** None.
- **Ambience:** Neutral.
- **Materials:** None.
- **Variants:** One.
- **Motion:** None of its own.
- **Construction:** 3 picture(s).
- **Measured:** bright, saturated, warm, high contrast, glow or soft effect, strong highlights · brightness 86% · saturation 36% · contrast 95% · warm 100% / cool 0%
- **Palette (measured):** #f4dd9b light orange 99%

### Expanding reels

`expanding_reels` · skeleton · 31 parts · largest 506×88 · sheet `sheets/expanding_reels.webp`

- **Role:** Rows added to the board in the bonus (inference from its name).
- **Subject:** A wide band and gold strips.
- **Style:** Clean bevelled casino game interface.
- **Rendering:** Painted bevel and lettering.
- **Colour:** Measured: #fdb307, #ff600c, #fed538 (bright, vivid, warm).
- **Lighting:** Rim glow.
- **Ambience:** Functional.
- **Materials:** Lacquer, gold.
- **Variants:** One.
- **Motion:** Expansion animation.
- **Construction:** Spine 3.7.94 rig, 2 bones, over 31 pictures.
- **Skeleton (from the file):** Spine 3.7.94 · 2 bones · 3 slots · animations: opening_bot (3.57 s), opening_top (3.57 s)
- **Measured:** bright, vivid, warm, low contrast, glow or soft effect · brightness 71% · saturation 96% · contrast 12% · warm 100% / cool 0% · brighter towards: bottom (1), bottom-right (1)
- **Palette (measured):** #fdb307 orange 92%, #ff600c orange 5%, #fed538 gold 2%

### Central bar

`central` · atlas · 1 parts · largest 625×119 · sheet `sheets/central.webp`

- **Role:** A bar on the board.
- **Subject:** A dark rounded bar.
- **Style:** Clean bevelled casino game interface.
- **Rendering:** Painted bevel and lettering.
- **Colour:** Measured: #000000 (dark, muted, neutral).
- **Lighting:** Rim glow.
- **Ambience:** Functional.
- **Materials:** Lacquer, gold.
- **Variants:** One.
- **Motion:** None of its own.
- **Construction:** 1 picture(s).
- **Measured:** dark, muted, neutral, low contrast, glow or soft effect · brightness 0% · saturation 0% · contrast 0% · warm 0% / cool 0%
- **Palette (measured):** #000000 black 100%


## Symbols

Every reel symbol: its still picture and its animated skeleton.

### Symbol page

`symbols-0` · atlas · 33 parts · largest 235×179 · sheet `sheets/symbols-0.webp`

- **Role:** The atlas page of reel symbol stills.
- **Subject:** Pots, horseshoe, harp, ale mug, pouch, coloured tile backs, the royals A K Q J and jackpot words.
- **Style:** Glossy casual-game 3D-look painting, chunky and readable.
- **Rendering:** Smooth painted render with a hard silhouette, no outline, glossy speculars.
- **Colour:** Measured: #dc962d, #36064e, #063a04 (mid-tone, vivid, warm and cool mixed).
- **Lighting:** Top light with a bright rim.
- **Ambience:** Bright and lucky.
- **Variants:** One.
- **Motion:** None of its own.
- **Construction:** 33 picture(s).
- **Measured:** mid-tone, vivid, warm and cool mixed, medium contrast, hard-edged · brightness 35% · saturation 82% · contrast 37% · warm 48% / cool 37% · brighter towards: bottom-right (7), bottom (6), right (2)
- **Palette (measured):** #dc962d orange 15%, #36064e dark purple 15%, #063a04 dark green 13%, #5a0303 dark red 11%, #462079 purple 6%, #972209 red 5%

### Royal A

`low_1` · skeleton · 1 parts · largest 234×250 · sheet `sheets/low_1.webp`

- **Role:** Low-paying card royal.
- **Subject:** A gold letter A with a dark edge.
- **Style:** Card royal letter as ornate carved lettering.
- **Rendering:** Bevelled painted letter with gloss.
- **Colour:** Measured: #f2b614, #c9740d, #f3ba4f (bright, vivid, warm).
- **Lighting:** Top light.
- **Ambience:** Plain, the low layer of the board.
- **Materials:** Lacquered colour with a gold edge.
- **Variants:** One, with a small copy.
- **Motion:** A short bounce (rig of 2 bones).
- **Construction:** Spine 3.7.94 rig, 2 bones, over 1 pictures.
- **Skeleton (from the file):** Spine 3.7.94 · 2 bones · 2 slots · animations: win (1.0 s)
- **Measured:** bright, vivid, warm, medium contrast · brightness 64% · saturation 86% · contrast 48% · warm 99% / cool 0%
- **Palette (measured):** #f2b614 orange 55%, #c9740d orange 24%, #f3ba4f orange 11%, #893a55 red 4%, #933f14 brown 2%

### Royal K

`low_2` · skeleton · 1 parts · largest 234×250 · sheet `sheets/low_2.webp`

- **Role:** Low-paying card royal.
- **Subject:** A red letter K.
- **Style:** Card royal letter as ornate carved lettering.
- **Rendering:** Bevelled painted letter with gloss.
- **Colour:** Measured: #b80b0d, #f6bc3d, #cc3c33 (mid-tone, vivid, warm).
- **Lighting:** Top light.
- **Ambience:** Plain, the low layer of the board.
- **Materials:** Lacquered colour with a gold edge.
- **Variants:** One, with a small copy.
- **Motion:** A short bounce (rig of 2 bones).
- **Construction:** Spine 3.7.94 rig, 2 bones, over 1 pictures.
- **Skeleton (from the file):** Spine 3.7.94 · 2 bones · 2 slots · animations: win (1.0 s)
- **Measured:** mid-tone, vivid, warm, high contrast · brightness 38% · saturation 83% · contrast 66% · warm 98% / cool 0%
- **Palette (measured):** #b80b0d red 40%, #f6bc3d orange 17%, #cc3c33 red 11%, #d5873c orange 10%, #e60e10 red 8%, #893253 red 5%

### Royal Q

`low_3` · skeleton · 1 parts · largest 234×250 · sheet `sheets/low_3.webp`

- **Role:** Low-paying card royal.
- **Subject:** A green letter Q.
- **Style:** Card royal letter as ornate carved lettering.
- **Rendering:** Bevelled painted letter with gloss.
- **Colour:** Measured: #0f9215, #e2ac34, #3eac3a (mid-tone, vivid, warm and cool mixed).
- **Lighting:** Top light.
- **Ambience:** Plain, the low layer of the board.
- **Materials:** Lacquered colour with a gold edge.
- **Variants:** One, with a small copy.
- **Motion:** A short bounce (rig of 2 bones).
- **Construction:** Spine 3.7.94 rig, 2 bones, over 1 pictures.
- **Skeleton (from the file):** Spine 3.7.94 · 2 bones · 2 slots · animations: win (1.0 s)
- **Measured:** mid-tone, vivid, warm and cool mixed, medium contrast · brightness 52% · saturation 78% · contrast 51% · warm 35% / cool 32%
- **Palette (measured):** #0f9215 green 44%, #e2ac34 orange 16%, #3eac3a green 12%, #863953 red 5%

### Royal J

`low_4` · skeleton · 1 parts · largest 234×250 · sheet `sheets/low_4.webp`

- **Role:** Low-paying card royal.
- **Subject:** A blue letter J.
- **Style:** Card royal letter as ornate carved lettering.
- **Rendering:** Bevelled painted letter with gloss.
- **Colour:** Measured: #0d88f2, #e2aa37, #0956ed (mid-tone, vivid, warm and cool mixed).
- **Lighting:** Top light.
- **Ambience:** Plain, the low layer of the board.
- **Materials:** Lacquered colour with a gold edge.
- **Variants:** One, with a small copy.
- **Motion:** A short bounce (rig of 2 bones).
- **Construction:** Spine 3.7.94 rig, 2 bones, over 1 pictures.
- **Skeleton (from the file):** Spine 3.7.94 · 2 bones · 2 slots · animations: win (1.0 s)
- **Measured:** mid-tone, vivid, warm and cool mixed, medium contrast · brightness 48% · saturation 79% · contrast 51% · warm 39% / cool 59%
- **Palette (measured):** #0d88f2 blue 28%, #e2aa37 orange 17%, #0956ed blue 16%, #2078b0 blue 7%, #ba9268 orange 6%, #823755 red 5%

### Golden horseshoe

`mid_1` · skeleton · 23 parts · largest 202×170 · sheet `sheets/mid_1.webp`

- **Role:** Mid-paying symbol.
- **Subject:** A gold horseshoe on a red tile with a gold frame.
- **Style:** Glossy casual-game 3D-look painting, chunky and readable.
- **Rendering:** Smooth painted render with a hard silhouette, no outline, glossy speculars.
- **Colour:** Measured: #971b02, #fefaf3, #c64006 (mid-tone, vivid, warm).
- **Lighting:** Top light with a bright rim.
- **Ambience:** Bright and lucky.
- **Variants:** One; a glint.
- **Motion:** A win animation with a glint.
- **Construction:** Spine 3.7.94 rig, 5 bones, over 23 pictures.
- **Skeleton (from the file):** Spine 3.7.94 · 5 bones · 7 slots · animations: win (1.0 s)
- **Measured:** mid-tone, vivid, warm, medium contrast, strong highlights · brightness 46% · saturation 80% · contrast 42% · warm 94% / cool 1% · brighter towards: bottom-right (1)
- **Palette (measured):** #971b02 dark red 45%, #fefaf3 light orange 16%, #c64006 orange 14%, #f6ca32 gold 10%, #ea811a orange 7%, #ce8b20 orange 2%

### Golden harp

`mid_2` · skeleton · 22 parts · largest 202×170 · sheet `sheets/mid_2.webp`

- **Role:** Mid-paying symbol.
- **Subject:** A gold Irish harp on a green tile.
- **Style:** Glossy casual-game 3D-look painting, chunky and readable.
- **Rendering:** Smooth painted render with a hard silhouette, no outline, glossy speculars.
- **Colour:** Measured: #0b5909, #fef9f2, #f0ad30 (mid-tone, vivid, warm and cool mixed).
- **Lighting:** Top light with a bright rim.
- **Ambience:** Bright and lucky.
- **Variants:** One.
- **Motion:** A win animation.
- **Construction:** Spine 3.7.94 rig, 5 bones, over 22 pictures.
- **Skeleton (from the file):** Spine 3.7.94 · 5 bones · 7 slots · animations: win (1.0 s)
- **Measured:** mid-tone, vivid, warm and cool mixed, medium contrast, strong highlights · brightness 48% · saturation 76% · contrast 45% · warm 41% / cool 28% · brighter towards: bottom-right (1)
- **Palette (measured):** #0b5909 dark green 46%, #fef9f2 light orange 16%, #f0ad30 orange 12%, #c26b17 orange 7%, #20a127 green 7%, #85340a brown 5%

### Mug of ale

`mid_3` · skeleton · 22 parts · largest 202×170 · sheet `sheets/mid_3.webp`

- **Role:** Mid-paying symbol.
- **Subject:** A foaming wooden-handled mug on a blue tile.
- **Style:** Glossy casual-game 3D-look painting, chunky and readable.
- **Rendering:** Smooth painted render with a hard silhouette, no outline, glossy speculars.
- **Colour:** Measured: #1d3988, #fdf7f0, #6f4829 (mid-tone, saturated, warm and cool mixed).
- **Lighting:** Top light with a bright rim.
- **Ambience:** Bright and lucky.
- **Variants:** One.
- **Motion:** A win animation.
- **Construction:** Spine 3.7.94 rig, 5 bones, over 22 pictures.
- **Skeleton (from the file):** Spine 3.7.94 · 5 bones · 7 slots · animations: win (1.0 s)
- **Measured:** mid-tone, saturated, warm and cool mixed, medium contrast, strong highlights · brightness 45% · saturation 59% · contrast 45% · warm 41% / cool 55% · brighter towards: bottom-right (1), top (1)
- **Palette (measured):** #1d3988 blue 48%, #fdf7f0 light orange 18%, #6f4829 brown 9%, #b47532 orange 6%, #e9a041 orange 5%, #d6bd97 orange 5%

### Coin pouch

`mid_4` · skeleton · 2 parts · largest 202×170 · sheet `sheets/mid_4.webp`

- **Role:** Mid-paying symbol.
- **Subject:** A red-brown pouch tied with gold on a violet tile (what it is, inference).
- **Style:** Glossy casual-game 3D-look painting, chunky and readable.
- **Rendering:** Smooth painted render with a hard silhouette, no outline, glossy speculars.
- **Colour:** Measured: #55187e, #93301a, #f09c49 (mid-tone, vivid, warm and cool mixed).
- **Lighting:** Top light with a bright rim.
- **Ambience:** Bright and lucky.
- **Variants:** One.
- **Motion:** A win animation.
- **Construction:** Spine 3.7.94 rig, 4 bones, over 2 pictures.
- **Skeleton (from the file):** Spine 3.7.94 · 4 bones · 5 slots · animations: win (1.0 s)
- **Measured:** mid-tone, vivid, warm and cool mixed, medium contrast, hard-edged · brightness 30% · saturation 77% · contrast 56% · warm 38% / cool 59% · brighter towards: bottom-right (1), right (1)
- **Palette (measured):** #55187e dark purple 48%, #93301a red 15%, #f09c49 orange 10%, #8b3ab3 purple 9%, #cb5dda magenta 8%, #cd662c orange 7%

### Pot of gold

`feature_symbol` · skeleton · 135 parts · largest 300×256 · sheet `sheets/feature_symbol.webp`

- **Role:** The feature symbol (inference from its name and pot art).
- **Subject:** A black pot heaped with gold under a rainbow arc.
- **Style:** Glossy treasure.
- **Rendering:** Painted gold with strong specular; additive flares.
- **Colour:** Measured: #d7850d, #f8ea1b, #f9c070 (bright, vivid, warm).
- **Lighting:** Top light; self-lit flares.
- **Ambience:** Rewarding.
- **Materials:** Polished gold, enamel.
- **Variants:** Idle and activation.
- **Motion:** Many animations with rainbow rings.
- **Construction:** Spine 3.7.94 rig, 8 bones, over 135 pictures.
- **Skeleton (from the file):** Spine 3.7.94 · 8 bones · 13 slots · animations: activation (3.33 s), fall (1.0 s), idle (3.0 s)
- **Measured:** bright, vivid, warm, medium contrast · brightness 65% · saturation 82% · contrast 47% · warm 79% / cool 15% · brighter towards: top-right (8), bottom-left (6), bottom-right (5)
- **Palette (measured):** #d7850d orange 40%, #f8ea1b gold 14%, #f9c070 orange 10%, #f4b829 orange 5%, #06f5f9 cyan 4%, #f969f7 magenta 4%

### Clover coin

`bonus_symbol` · skeleton · 109 parts · largest 276×276 · sheet `sheets/bonus_symbol.webp`

- **Role:** The Bonus coin that carries a value.
- **Subject:** A gold coin embossed with a four-leaf clover, with fire flares.
- **Style:** Glossy treasure.
- **Rendering:** Painted gold with strong specular; additive flares.
- **Colour:** Measured: #fcc615, #fffaf2, #f8410a (bright, vivid, warm).
- **Lighting:** Top light; self-lit flares.
- **Ambience:** Rewarding.
- **Materials:** Polished gold, enamel.
- **Variants:** Idle, landing and win states.
- **Motion:** Several animations (motion sheet).
- **Construction:** Spine 3.7.94 rig, 24 bones, over 109 pictures.
- **Skeleton (from the file):** Spine 3.7.94 · 24 bones · 32 slots · animations: appearance (1.0 s), collect (1.0 s), fall (1.0 s), idle (3.0 s), idle_disable (3.0 s), jp_to_amount (1.33 s), multiplier_collect (0.67 s), multiplier_idle (1.33 s), multiplier_in (0.33 s), speedup (0.67 s), win (1.0 s), win_disable (1.0 s)
- **Measured:** bright, vivid, warm, medium contrast, glow or soft effect, strong highlights · brightness 76% · saturation 65% · contrast 27% · warm 92% / cool 3% · brighter towards: top (1)
- **Palette (measured):** #fcc615 gold 44%, #fffaf2 light orange 30%, #f8410a red 10%, #e88007 orange 9%, #ae2d03 red 3%

### Pot coins

`feature_bonus_symbol` · skeleton · 206 parts · largest 264×264 · sheet `sheets/feature_bonus_symbol.webp`

- **Role:** Coins that feed the three pots: blue, violet and red (inference from their colours and the pot names).
- **Subject:** Coloured coins (blue, violet, red) with COLLECT, MULTI and MYSTERY tags.
- **Style:** Glossy treasure.
- **Rendering:** Painted gold with strong specular; additive flares.
- **Colour:** Measured: #a86e04, #f4c212, #fef5f6 (mid-tone, vivid, warm).
- **Lighting:** Top light; self-lit flares.
- **Ambience:** Rewarding.
- **Materials:** Polished gold, enamel.
- **Variants:** One per pot.
- **Motion:** Many animations.
- **Construction:** Spine 3.7.94 rig, 44 bones, over 206 pictures.
- **Skeleton (from the file):** Spine 3.7.94 · 44 bones · 55 slots · animations: activation (3.73 s), appearance (1.0 s), collect_feature (3.0 s), fall (1.0 s), idle (3.0 s), idle_bonus (3.0 s), idle_bonus_disable (3.0 s), jp_to_amount (1.33 s), multiplier_collect_active (0.5 s), multiplier_collect_end (0.5 s), multiplier_end (1.5 s), multiplier_event_start (3.87 s), multiplier_feature (3.0 s), multiplier_idle (1.33 s), multiplier_idle_bonus (1.33 s), multiplier_in (0.33 s), multiplier_in_bonus (0.33 s), mystery_feature (4.5 s), speedup (0.67 s), win (1.0 s), win_bonus (1.0 s), win_bonus_disable (1.0 s), win_disable (1.0 s)
- **Measured:** mid-tone, vivid, warm, medium contrast · brightness 51% · saturation 79% · contrast 49% · warm 70% / cool 23% · brighter towards: top (5)
- **Palette (measured):** #a86e04 brown 20%, #f4c212 gold 10%, #fef5f6 light red 10%, #d80e06 red 9%, #1066c7 blue 9%, #af10d7 purple 6%

### Super coin

`feature_master_symbol` · skeleton · 243 parts · largest 264×264 · sheet `sheets/feature_master_symbol.webp`

- **Role:** The coin of the Super Pot (inference from its SUPER tag).
- **Subject:** A silver-blue coin with a white clover, rings and lightning streaks.
- **Style:** Glossy treasure.
- **Rendering:** Painted gold with strong specular; additive flares.
- **Colour:** Measured: #9ab6e8, #eef6f8, #04c3fb (bright, saturated, cool).
- **Lighting:** Top light; self-lit flares.
- **Ambience:** Rewarding.
- **Materials:** Polished gold, enamel.
- **Variants:** Several states.
- **Motion:** Many animations.
- **Construction:** Spine 3.7.94 rig, 40 bones, over 243 pictures.
- **Skeleton (from the file):** Spine 3.7.94 · 40 bones · 45 slots · animations: activation (5.27 s), appearance (1.0 s), collect_feature (3.0 s), fall (1.0 s), idle (2.97 s), idle_bonus (3.0 s), idle_bonus_disable (3.0 s), master_feature (3.0 s), multiplier_collect_active (0.5 s), multiplier_collect_end (0.5 s), multiplier_end (1.5 s), multiplier_feature (3.0 s), multiplier_idle (1.33 s), multiplier_idle_bonus (1.33 s), multiplier_in (0.33 s), multiplier_in_bonus (0.33 s), mystery_feature (6.0 s), speedup (0.67 s), win (1.0 s), win_bonus (1.0 s), win_bonus_disable (1.0 s), win_disable (1.0 s)
- **Measured:** bright, saturated, cool, medium contrast, strong highlights · brightness 69% · saturation 48% · contrast 35% · warm 28% / cool 71% · brighter towards: top (3)
- **Palette (measured):** #9ab6e8 light blue 39%, #eef6f8 light cyan 14%, #04c3fb cyan 10%, #f9ca13 gold 9%, #727dba blue 8%, #f0cc52 gold 3%

### Coin shadow

`bonus_symbol_shadow` · skeleton · 1 parts · largest 132×132 · sheet `sheets/bonus_symbol_shadow.webp`

- **Role:** Shadow under a coin.
- **Subject:** A soft magenta disc.
- **Style:** None (technical piece).
- **Rendering:** Flat.
- **Colour:** Measured: #7d2b5a (dark, vivid, warm and cool mixed).
- **Lighting:** None.
- **Ambience:** Neutral.
- **Materials:** None.
- **Variants:** One.
- **Motion:** None of its own.
- **Construction:** Spine 3.7.94 rig, 3 bones, over 1 pictures.
- **Skeleton (from the file):** Spine 3.7.94 · 3 bones · 1 slots · animations: appearance (1.0 s), collect (1.0 s), fall (1.0 s), idle (3.0 s), idle_disable (3.0 s), jp_to_amount (0.9 s), multiplier_collect (0.67 s), multiplier_idle (0.67 s), multiplier_in (0.33 s), speedup (0.67 s), win (1.0 s), win_disable (1.0 s)
- **Measured:** dark, vivid, warm and cool mixed, low contrast, hard-edged · brightness 25% · saturation 65% · contrast 0% · warm 50% / cool 0%
- **Palette (measured):** #7d2b5a magenta 100%


## Characters

Mascots and full-figure character art, as skeletons and as painted poses.

### Leprechaun WILD

`wild` · skeleton · 121 parts · largest 260×550 · sheet `sheets/wild.webp`

- **Role:** The wild: the game's one character.
- **Subject:** A ginger-bearded leprechaun in a green top hat with a clover, grinning, with WILD in gold below; x2 multiplier parts.
- **Style:** Glossy cartoon character painting.
- **Rendering:** Smooth painted render with a hard silhouette, no outline, glossy speculars.
- **Colour:** Measured: #a67005, #741c04, #f9c04a (mid-tone, vivid, warm).
- **Lighting:** Top light with a bright rim.
- **Ambience:** Bright and lucky.
- **Materials:** Green felt, ginger hair, gold.
- **Variants:** Plain and with a multiplier (x2 pieces on the sheet).
- **Motion:** Win and multiplier animations: the leprechaun moves and sparkles (motion sheet).
- **Construction:** Spine 3.7.94 rig, 15 bones, over 121 pictures.
- **Skeleton (from the file):** Spine 3.7.94 · 15 bones · 27 slots · animations: idle (6.67 s), win (1.0 s), x2 (2.0 s)
- **Measured:** mid-tone, vivid, warm, medium contrast · brightness 47% · saturation 84% · contrast 37% · warm 84% / cool 8% · brighter towards: top-right (5), bottom-left (2), bottom (1)
- **Palette (measured):** #a67005 brown 28%, #741c04 dark red 23%, #f9c04a orange 14%, #124610 dark green 8%, #e79713 orange 4%, #fefce4 light gold 3%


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

### 4 Pots Riches logo

`logo` · skeleton · 133 parts · largest 342×350 · sheet `sheets/logo.webp`

- **Role:** The title above the jackpots.
- **Subject:** A big red 4 with gold edge beside POTS and RICHES in gold on a brown plank, with clovers.
- **Style:** Bevelled casino title.
- **Rendering:** Painted gold with strong specular; additive flares.
- **Colour:** Measured: #fbb930, #932b08, #f7cf74 (mid-tone, vivid, warm).
- **Lighting:** Top light; self-lit flares.
- **Ambience:** Rewarding.
- **Materials:** Gold, red lacquer, wood.
- **Variants:** One.
- **Motion:** Idle and action: glints and clovers.
- **Construction:** Spine 3.7.94 rig, 19 bones, over 133 pictures.
- **Skeleton (from the file):** Spine 3.7.94 · 19 bones · 18 slots · animations: activation (0.83 s), idle (16.67 s)
- **Measured:** mid-tone, vivid, warm, medium contrast · brightness 53% · saturation 82% · contrast 47% · warm 82% / cool 16% · brighter towards: top-left (1), bottom (1), top-right (1)
- **Palette (measured):** #fbb930 orange 25%, #932b08 red 21%, #f7cf74 orange 11%, #f26b0b orange 7%, #e41208 red 6%, #0ac2fe cyan 6%

### Portrait top strip

`content_portrait_top` · atlas · 1 parts · largest 2000×500 · sheet `sheets/content_portrait_top.webp`

- **Role:** Top band of the portrait picture.
- **Subject:** A dark blue band with a faint glow.
- **Style:** Promotional key art.
- **Rendering:** Painted composite.
- **Colour:** Measured: #0351da, #02358b, #031126 (dark, vivid, cool).
- **Lighting:** Radiant.
- **Ambience:** Inviting.
- **Materials:** Gold and colour.
- **Variants:** One.
- **Motion:** None of its own.
- **Construction:** 1 picture(s).
- **Measured:** dark, vivid, cool, low contrast, hard-edged · brightness 21% · saturation 97% · contrast 3% · warm 0% / cool 100%
- **Palette (measured):** #0351da blue 49%, #02358b dark blue 24%, #031126 black 22%, #022357 dark blue 4%

### Loading picture (landscape)

`fp_landscape` · atlas · 1 parts · largest 2000×2000 · sheet `sheets/fp_landscape.webp`

- **Role:** Key art while loading.
- **Subject:** The logo, the Super Pot and the three coloured pots on a dark green valley.
- **Style:** Promotional key art.
- **Rendering:** Painted composite.
- **Colour:** Measured: #68aa0c, #0b1d09, #23a0de (mid-tone, vivid, warm and cool mixed).
- **Lighting:** Radiant.
- **Ambience:** Inviting.
- **Materials:** Gold and colour.
- **Variants:** One.
- **Motion:** None of its own.
- **Construction:** 1 picture(s).
- **Measured:** mid-tone, vivid, warm and cool mixed, medium contrast, hard-edged · brightness 49% · saturation 81% · contrast 51% · warm 26% / cool 49%
- **Palette (measured):** #68aa0c green 18%, #0b1d09 black 15%, #23a0de cyan 11%, #265b07 dark green 10%, #add817 green 9%, #e59921 orange 7%

### Loading picture (portrait)

`fp_portret` · atlas · 1 parts · largest 2000×2000 · sheet `sheets/fp_portret.webp`

- **Role:** Key art for upright phones.
- **Subject:** The logo over SUPER POT and the three pots on a green valley.
- **Style:** Promotional key art.
- **Rendering:** Painted composite.
- **Colour:** Measured: #070f0a, #6a9209, #314d0e (mid-tone, vivid, warm and cool mixed).
- **Lighting:** Radiant.
- **Ambience:** Inviting.
- **Materials:** Gold and colour.
- **Variants:** One.
- **Motion:** None of its own.
- **Construction:** 1 picture(s).
- **Measured:** mid-tone, vivid, warm and cool mixed, high contrast, hard-edged · brightness 31% · saturation 74% · contrast 78% · warm 27% / cool 44% · brighter towards: top (1)
- **Palette (measured):** #070f0a black 41%, #6a9209 green 20%, #314d0e dark green 12%, #a6cb11 green 4%, #ea981a orange 3%, #0771f5 blue 3%

### BONUS GAME title

`bonus_popup_title` · atlas · 2 parts · largest 1040×360 · sheet `sheets/bonus_popup_title.webp`

- **Role:** Title of the bonus.
- **Subject:** BONUS GAME in gold.
- **Style:** Casino bitmap font.
- **Rendering:** Bevelled glyphs with gloss and outline.
- **Colour:** Measured: #fbe41b, #c15d2a, #eea621 (bright, vivid, warm).
- **Lighting:** Top highlight.
- **Ambience:** Celebratory.
- **Materials:** Coloured lacquer and gold.
- **Variants:** One.
- **Motion:** None of its own.
- **Construction:** 2 picture(s).
- **Measured:** bright, vivid, warm, medium contrast, strong highlights · brightness 67% · saturation 83% · contrast 56% · warm 100% / cool 0%
- **Palette (measured):** #fbe41b gold 35%, #c15d2a orange 25%, #eea621 orange 24%, #f1c655 orange 8%, #d3944b orange 4%, #971d13 red 4%


## Win celebrations and banners

Big-win tiers, feature intro and outro banners, prize bursts.

### Total win plate

`total_win` · skeleton · 10 parts · largest 702×182 · sheet `sheets/total_win.webp`

- **Role:** Banner behind the total win.
- **Subject:** A rainbow glowing plate with TOTAL WIN lettering.
- **Style:** Hand-painted VFX.
- **Rendering:** Pre-rendered frame sequences and glows, additive.
- **Colour:** Measured: #52190d, #faa03b, #fce907 (mid-tone, vivid, warm).
- **Lighting:** Self-lit.
- **Ambience:** Lively.
- **Materials:** Light, fire, sparkle.
- **Variants:** Activation and win.
- **Motion:** Animations.
- **Construction:** Spine 3.7.94 rig, 28 bones, over 10 pictures.
- **Skeleton (from the file):** Spine 3.7.94 · 28 bones · 32 slots · animations: activation (1.0 s), loop (1.0 s), win (0.67 s)
- **Measured:** mid-tone, vivid, warm, medium contrast · brightness 40% · saturation 79% · contrast 50% · warm 83% / cool 16% · brighter towards: top (2), bottom-right (1)
- **Palette (measured):** #52190d dark red 44%, #faa03b orange 17%, #fce907 gold 7%, #f58404 orange 6%, #9c9c9c grey 4%, #b16034 orange 4%

### Jackpot plates page

`jackpots_totalwin_panel-0` · atlas · 38 parts · largest 400×109 · sheet `sheets/jackpots_totalwin_panel-0.webp`

- **Role:** The plate grounds of the jackpot meters.
- **Subject:** Gold, red, green, violet and blue bars and frames.
- **Style:** Clean bevelled casino game interface.
- **Rendering:** Painted bevel and lettering.
- **Colour:** Measured: #ec0c03, #f29b0e, #fceb15 (mid-tone, vivid, warm).
- **Lighting:** Rim glow.
- **Ambience:** Functional.
- **Materials:** Lacquer, gold.
- **Variants:** One.
- **Motion:** None of its own.
- **Construction:** 38 picture(s).
- **Measured:** mid-tone, vivid, warm, medium contrast · brightness 41% · saturation 94% · contrast 52% · warm 75% / cool 20% · brighter towards: top (6), top-left (1)
- **Palette (measured):** #ec0c03 red 23%, #f29b0e orange 15%, #fceb15 gold 10%, #a90301 red 9%, #017602 dark green 9%, #f45a1e orange 8%

### COLLECT label

`feature_coins_collection_collect_pot_text` · skeleton · 94 parts · largest 382×174 · sheet `sheets/feature_coins_collection_collect_pot_text.webp`

- **Role:** The label over the blue pot.
- **Subject:** COLLECT in bold lettering on a blue ribbon with a gold edge.
- **Style:** Casino bitmap font.
- **Rendering:** Bevelled glyphs with gloss and outline.
- **Colour:** Measured: #a4def7, #080d17, #e93a4c (mid-tone, vivid, cool).
- **Lighting:** Top highlight.
- **Ambience:** Celebratory.
- **Materials:** Coloured lacquer and gold.
- **Variants:** Idle and lit.
- **Motion:** Glow animations.
- **Construction:** Spine 3.7.94 rig, 5 bones, over 94 pictures.
- **Skeleton (from the file):** Spine 3.7.94 · 5 bones · 6 slots · animations: feature_activation_in_bonus (1.0 s), feature_fx (1.0 s), idle (6.0 s)
- **Measured:** mid-tone, vivid, cool, medium contrast, glow or soft effect · brightness 44% · saturation 64% · contrast 47% · warm 28% / cool 70% · brighter towards: top-right (12), bottom-left (11), left (4)
- **Palette (measured):** #a4def7 light cyan 22%, #080d17 black 14%, #e93a4c red 10%, #040ced blue 8%, #222f47 dark blue 6%, #3f507c blue 5%

### MULTI label

`feature_coins_collection_multi_pot_text` · skeleton · 93 parts · largest 382×207 · sheet `sheets/feature_coins_collection_multi_pot_text.webp`

- **Role:** The label over the violet pot.
- **Subject:** MULTI in bold lettering on a violet ribbon with a gold edge.
- **Style:** Casino bitmap font.
- **Rendering:** Bevelled glyphs with gloss and outline.
- **Colour:** Measured: #fec1f2, #f15571, #0e0910 (mid-tone, saturated, warm and cool mixed).
- **Lighting:** Top highlight.
- **Ambience:** Celebratory.
- **Materials:** Coloured lacquer and gold.
- **Variants:** Idle and lit.
- **Motion:** Glow animations.
- **Construction:** Spine 3.7.94 rig, 5 bones, over 93 pictures.
- **Skeleton (from the file):** Spine 3.7.94 · 5 bones · 6 slots · animations: feature_activation_in_bonus (1.0 s), feature_fx (1.0 s), idle (6.0 s)
- **Measured:** mid-tone, saturated, warm and cool mixed, medium contrast, glow or soft effect · brightness 47% · saturation 54% · contrast 49% · warm 61% / cool 18% · brighter towards: bottom-left (11), right (8), left (4)
- **Palette (measured):** #fec1f2 light magenta 24%, #f15571 red 14%, #0e0910 black 12%, #514252 grey 6%, #da0ff4 magenta 6%, #44192e dark magenta 6%

### MYSTERY label

`feature_coins_collection_mystery_pot_text` · skeleton · 93 parts · largest 440×195 · sheet `sheets/feature_coins_collection_mystery_pot_text.webp`

- **Role:** The label over the red pot.
- **Subject:** MYSTERY in bold lettering on a red ribbon with a gold edge.
- **Style:** Casino bitmap font.
- **Rendering:** Bevelled glyphs with gloss and outline.
- **Colour:** Measured: #f4261c, #fc9734, #140802 (mid-tone, vivid, warm).
- **Lighting:** Top highlight.
- **Ambience:** Celebratory.
- **Materials:** Coloured lacquer and gold.
- **Variants:** Idle and lit.
- **Motion:** Glow animations.
- **Construction:** Spine 3.7.94 rig, 5 bones, over 93 pictures.
- **Skeleton (from the file):** Spine 3.7.94 · 5 bones · 6 slots · animations: feature_activation_in_bonus (1.0 s), feature_fx (1.0 s), idle (6.0 s)
- **Measured:** mid-tone, vivid, warm, medium contrast, glow or soft effect · brightness 42% · saturation 76% · contrast 55% · warm 99% / cool 0% · brighter towards: bottom-left (11), top-right (9), left (3)
- **Palette (measured):** #f4261c red 23%, #fc9734 orange 18%, #140802 black 12%, #7a4f2c brown 9%, #ed4a63 red 8%, #fbd593 light orange 8%

### Big win

`big_win` · skeleton · 353 parts · largest 686×577 · sheet `sheets/big_win.webp`

- **Role:** The big win celebration.
- **Subject:** A pot of gold under a rainbow with BIG WIN in blue-white lettering, and jackpot words, coins and sparkles.
- **Style:** Casino win lettering with rainbow.
- **Rendering:** Pre-rendered frame sequences and glows, additive.
- **Colour:** Measured: #fce389, #ca6215, #eea413 (mid-tone, vivid, warm).
- **Lighting:** Self-lit.
- **Ambience:** Lively.
- **Materials:** Light, fire, sparkle.
- **Variants:** Big, mega, super and jackpot wins (inference from the words on the sheet).
- **Motion:** Many animations.
- **Construction:** Spine 3.7.94 rig, 27 bones, over 353 pictures.
- **Skeleton (from the file):** Spine 3.7.94 · 27 bones · 39 slots · animations: big_win (10.33 s), grand_win (9.0 s), max_win (11.33 s), mega_win (20.0 s), super_grand_win (9.0 s), super_win (13.33 s), total_win_1 (6.0 s), total_win_2 (11.33 s), turbo_big_win (3.67 s), turbo_mega_win (3.67 s), turbo_super_win (3.67 s)
- **Measured:** mid-tone, vivid, warm, medium contrast, strong highlights · brightness 59% · saturation 77% · contrast 49% · warm 79% / cool 17% · brighter towards: right (9), top (8), bottom-left (6)
- **Palette (measured):** #fce389 light gold 16%, #ca6215 orange 15%, #eea413 orange 12%, #fce212 gold 8%, #e30e0c red 7%, #efb04b orange 6%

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

### Coin and spark page

`particles-0` · atlas · 150 parts · largest 237×250 · sheet `sheets/particles-0.webp`

- **Role:** Loose coins and sparks.
- **Subject:** Gold, blue, violet and red coins, flares and streaks.
- **Style:** Hand-painted VFX.
- **Rendering:** Pre-rendered frame sequences and glows, additive.
- **Colour:** Measured: #f9d21f, #dc740f, #ec2f14 (mid-tone, vivid, warm).
- **Lighting:** Self-lit.
- **Ambience:** Lively.
- **Materials:** Light, fire, sparkle.
- **Variants:** One.
- **Motion:** None of its own.
- **Construction:** 150 picture(s).
- **Measured:** mid-tone, vivid, warm, high contrast, hard-edged, strong highlights · brightness 60% · saturation 75% · contrast 60% · warm 72% / cool 22% · brighter towards: top (27), top-left (18), top-right (16)
- **Palette (measured):** #f9d21f gold 26%, #dc740f orange 18%, #ec2f14 red 6%, #eaf3f8 light blue 5%, #a72305 red 4%, #ee43eb magenta 4%

### Board pieces

`main-0` · atlas · 44 parts · largest 1036×563 · sheet `sheets/main-0.webp`

- **Role:** Loose board pieces and coins.
- **Subject:** Rainbow-edged cell frames, a parchment strip and gold coins.
- **Style:** Hand-painted VFX.
- **Rendering:** Pre-rendered frame sequences and glows, additive.
- **Colour:** Measured: #f2e2ba, #f5ec24, #debc86 (bright, saturated, warm).
- **Lighting:** Self-lit.
- **Ambience:** Lively.
- **Materials:** Light, fire, sparkle.
- **Variants:** One.
- **Motion:** None of its own.
- **Construction:** 44 picture(s).
- **Measured:** bright, saturated, warm, medium contrast, strong highlights · brightness 78% · saturation 48% · contrast 30% · warm 85% / cool 11% · brighter towards: top (3), bottom (1), bottom-left (1)
- **Palette (measured):** #f2e2ba light orange 47%, #f5ec24 gold 8%, #debc86 orange 6%, #983619 red 5%

### Board pieces 2

`main-1` · atlas · 50 parts · largest 298×257 · sheet `sheets/main-1.webp`

- **Role:** More board pieces.
- **Subject:** Rainbow cell frames and gold coins.
- **Style:** Hand-painted VFX.
- **Rendering:** Pre-rendered frame sequences and glows, additive.
- **Colour:** Measured: #f5e95a, #ecaf27, #f7ef1c (bright, vivid, warm and cool mixed).
- **Lighting:** Self-lit.
- **Ambience:** Lively.
- **Materials:** Light, fire, sparkle.
- **Variants:** One.
- **Motion:** None of its own.
- **Construction:** 50 picture(s).
- **Measured:** bright, vivid, warm and cool mixed, medium contrast, glow or soft effect, strong highlights · brightness 71% · saturation 70% · contrast 55% · warm 66% / cool 25% · brighter towards: top (7), bottom-left (6), bottom (3)
- **Palette (measured):** #f5e95a gold 16%, #ecaf27 orange 14%, #f7ef1c gold 11%, #eb7616 orange 5%, #b043ee purple 5%, #ebf2a4 light gold 4%

### Bonus pieces

`bonus-0` · atlas · 28 parts · largest 1036×904 · sheet `sheets/bonus-0.webp`

- **Role:** Loose bonus pieces.
- **Subject:** Dark red and green cell backs, a pot, SUPER word, rings and fire frames.
- **Style:** Hand-painted VFX.
- **Rendering:** Pre-rendered frame sequences and glows, additive.
- **Colour:** Measured: #052602, #fc880c, #58020f (dark, vivid, warm and cool mixed).
- **Lighting:** Self-lit.
- **Ambience:** Lively.
- **Materials:** Light, fire, sparkle.
- **Variants:** One.
- **Motion:** None of its own.
- **Construction:** 28 picture(s).
- **Measured:** dark, vivid, warm and cool mixed, low contrast · brightness 25% · saturation 94% · contrast 13% · warm 53% / cool 24% · brighter towards: bottom (1), top (1)
- **Palette (measured):** #052602 black 49%, #fc880c orange 22%, #58020f dark red 16%, #993719 red 4%, #43521b dark green 3%, #fccf2a gold 2%

### Bonus fire frames

`bonus-1` · atlas · 14 parts · largest 1079×529 · sheet `sheets/bonus-1.webp`

- **Role:** Fire frames.
- **Subject:** Orange fire panels.
- **Style:** Hand-painted VFX.
- **Rendering:** Pre-rendered frame sequences and glows, additive.
- **Colour:** Measured: #fd8a0c, #fbd02a, #fbf270 (bright, vivid, warm).
- **Lighting:** Self-lit.
- **Ambience:** Lively.
- **Materials:** Light, fire, sparkle.
- **Variants:** One.
- **Motion:** None of its own.
- **Construction:** 14 picture(s).
- **Measured:** bright, vivid, warm, low contrast, glow or soft effect · brightness 63% · saturation 93% · contrast 21% · warm 100% / cool 0%
- **Palette (measured):** #fd8a0c orange 87%, #fbd02a gold 10%, #fbf270 gold 2%

### Transition

`transition_screen` · skeleton · 28 parts · largest 369×369 · sheet `sheets/transition_screen.webp`

- **Role:** The flash between base game and bonus.
- **Subject:** A green glow with a light star, rainbow and clover sparks.
- **Style:** Hand-painted VFX.
- **Rendering:** Pre-rendered frame sequences and glows, additive.
- **Colour:** Measured: #47de01, #fd9d40, #fe7908 (bright, vivid, warm and cool mixed).
- **Lighting:** Self-lit.
- **Ambience:** Lively.
- **Materials:** Light, fire, sparkle.
- **Variants:** One.
- **Motion:** One animation.
- **Construction:** Spine 3.7.94 rig, 14 bones, over 28 pictures.
- **Skeleton (from the file):** Spine 3.7.94 · 14 bones · 16 slots · animations: transition_bonus (1.83 s), transition_freespins (1.83 s)
- **Measured:** bright, vivid, warm and cool mixed, low contrast, glow or soft effect · brightness 65% · saturation 86% · contrast 23% · warm 51% / cool 28% · brighter towards: bottom (1)
- **Palette (measured):** #47de01 green 40%, #fd9d40 orange 33%, #fe7908 orange 6%, #f1cf0b gold 3%, #0eb6e5 cyan 2%, #2365f3 blue 2%

### Reel light

`reels_fx` · skeleton · 129 parts · largest 602×327 · sheet `sheets/reels_fx.webp`

- **Role:** Gold light over a reel.
- **Subject:** Gold light shafts rising from a bar, rings in gold, blue and green.
- **Style:** Hand-painted VFX.
- **Rendering:** Pre-rendered frame sequences and glows, additive.
- **Colour:** Measured: #fb9907, #f5e467, #977a18 (mid-tone, vivid, warm).
- **Lighting:** Self-lit.
- **Ambience:** Lively.
- **Materials:** Light, fire, sparkle.
- **Variants:** Several.
- **Motion:** Anticipation animations.
- **Construction:** Spine 3.7.94 rig, 24 bones, over 129 pictures.
- **Skeleton (from the file):** Spine 3.7.94 · 24 bones · 30 slots · animations: bonus_feature_collect_fx (3.0 s), bonus_feature_super_fx (3.27 s), bonus_spin_start (0.63 s), expanding_highlight (3.03 s), extra_bonus_feature_idle (0.67 s), extra_bonus_feature_in (1.0 s), extra_bonus_feature_out (0.33 s), grand_anticipation_in (0.5 s), grand_anticipation_loop (0.93 s), grand_anticipation_out (0.5 s), super_anticipation_in (0.5 s), super_anticipation_loop (0.93 s), super_anticipation_out (0.5 s)
- **Measured:** mid-tone, vivid, warm, medium contrast, glow or soft effect · brightness 57% · saturation 87% · contrast 31% · warm 96% / cool 3% · brighter towards: top (11), top-left (1), bottom (1)
- **Palette (measured):** #fb9907 orange 46%, #f5e467 gold 11%, #977a18 brown 10%, #543f07 brown 9%, #151002 black 7%, #bfae46 yellow 4%

### Coin heap

`feature_coins_collection_back` · skeleton · 16 parts · largest 400×400 · sheet `sheets/feature_coins_collection_back.webp`

- **Role:** Gold heaped behind the pots.
- **Subject:** A low heap of gold coins and flares.
- **Style:** Glossy treasure.
- **Rendering:** Painted gold with strong specular; additive flares.
- **Colour:** Measured: #f4a62d, #e9850b, #ca4707 (mid-tone, vivid, warm).
- **Lighting:** Top light; self-lit flares.
- **Ambience:** Rewarding.
- **Materials:** Polished gold, enamel.
- **Variants:** Steps.
- **Motion:** Animations.
- **Construction:** Spine 3.7.94 rig, 11 bones, over 16 pictures.
- **Skeleton (from the file):** Spine 3.7.94 · 11 bones · 9 slots · animations: activation_0 (0.83 s), activation_1 (0.83 s), activation_2 (0.83 s), activation_3 (0.83 s), activation_4 (0.83 s), activation_5 (0.83 s), activation_6 (0.83 s), activation_7 (0.83 s), activation_8 (0.83 s), activation_9 (0.83 s), deactivation_0 (2.0 s), deactivation_1 (2.0 s), deactivation_2 (2.0 s), deactivation_3 (2.0 s), deactivation_4 (2.0 s), deactivation_5 (2.0 s), deactivation_6 (2.0 s), deactivation_7 (2.0 s), deactivation_8 (2.0 s), deactivation_9 (2.0 s), idle_0 (7.33 s), idle_1 (7.33 s), idle_2 (7.33 s), idle_3 (7.33 s), idle_4 (7.33 s), idle_5 (7.33 s), idle_6 (7.33 s), idle_7 (7.33 s), idle_8 (7.33 s), idle_9 (7.33 s)
- **Measured:** mid-tone, vivid, warm, medium contrast · brightness 58% · saturation 89% · contrast 43% · warm 100% / cool 0%
- **Palette (measured):** #f4a62d orange 41%, #e9850b orange 32%, #ca4707 orange 23%, #fef65a gold 2%

### Super Pot coins

`feature_coins_collection_master_coins` · skeleton · 3 parts · largest 400×400 · sheet `sheets/feature_coins_collection_master_coins.webp`

- **Role:** Gold in the Super Pot.
- **Subject:** A wide mound of gold coins.
- **Style:** Glossy treasure.
- **Rendering:** Painted gold with strong specular; additive flares.
- **Colour:** Measured: #df750a, #f2a42f, #b93605 (mid-tone, vivid, warm).
- **Lighting:** Top light; self-lit flares.
- **Ambience:** Rewarding.
- **Materials:** Polished gold, enamel.
- **Variants:** One.
- **Motion:** None of its own.
- **Construction:** Spine 3.7.94 rig, 11 bones, over 3 pictures.
- **Skeleton (from the file):** Spine 3.7.94 · 11 bones · 10 slots · animations: static (0.0 s)
- **Measured:** mid-tone, vivid, warm, medium contrast · brightness 56% · saturation 90% · contrast 44% · warm 100% / cool 0%
- **Palette (measured):** #df750a orange 44%, #f2a42f orange 39%, #b93605 brown 11%, #fcc20b gold 4%

### Coin fountain frames

`collector-0` · atlas · 64 parts · largest 552×289 · sheet `sheets/collector-0.webp`

- **Role:** Frame sequences of gold coins pouring and flying.
- **Subject:** Gold coin splashes, heaps, streams and sparkles, frame by frame.
- **Style:** Hand-painted VFX.
- **Rendering:** Pre-rendered frame sequences and glows, additive.
- **Colour:** Measured: #b5bdd3, #ebe7e8, #e2b66e (bright, saturated, warm).
- **Lighting:** Self-lit.
- **Ambience:** Lively.
- **Materials:** Light, fire, sparkle.
- **Variants:** Many frames.
- **Motion:** Played by the pot rigs.
- **Construction:** 64 picture(s).
- **Measured:** bright, saturated, warm, medium contrast, hard-edged, strong highlights · brightness 76% · saturation 31% · contrast 43% · warm 74% / cool 25% · brighter towards: right (1), top (1), bottom-right (1)
- **Palette (measured):** #b5bdd3 light blue 23%, #ebe7e8 white 20%, #e2b66e orange 19%, #edd5ab light orange 17%, #9294bc blue 8%, #d2843f orange 6%

### Rainbow beam

`feature_coin_collection_activation_in_bonus` · skeleton · 31 parts · largest 256×300 · sheet `sheets/feature_coin_collection_activation_in_bonus.webp`

- **Role:** The beam that activates a pot in the bonus (inference).
- **Subject:** A tall rainbow light shaft.
- **Style:** Hand-painted VFX.
- **Rendering:** Pre-rendered frame sequences and glows, additive.
- **Colour:** Measured: #ffffff, #fb7303, #eb2a07 (bright, saturated, warm and cool mixed).
- **Lighting:** Self-lit.
- **Ambience:** Lively.
- **Materials:** Light, fire, sparkle.
- **Variants:** One.
- **Motion:** Activation animation.
- **Construction:** Spine 3.7.94 rig, 3 bones, over 31 pictures.
- **Skeleton (from the file):** Spine 3.7.94 · 3 bones · 2 slots · animations: feature_activation_in_bonus (1.0 s), feature_symbol_roulette (0.4 s)
- **Measured:** bright, saturated, warm and cool mixed, medium contrast, glow or soft effect, strong highlights · brightness 79% · saturation 37% · contrast 33% · warm 21% / cool 18%
- **Palette (measured):** #ffffff white 58%, #fb7303 orange 9%, #eb2a07 red 7%, #0fbfe5 cyan 6%, #f8cb06 gold 5%, #196af1 blue 4%

### Coin fountain frames

`collector-1` · atlas · 92 parts · largest 190×141 · sheet `sheets/collector-1.webp`

- **Role:** Frame sequences of gold coins pouring and flying.
- **Subject:** Gold coin splashes, heaps, streams and sparkles, frame by frame.
- **Style:** Hand-painted VFX.
- **Rendering:** Pre-rendered frame sequences and glows, additive.
- **Colour:** Measured: #fde98a, #fffcdc, #f2b537 (bright, saturated, warm).
- **Lighting:** Self-lit.
- **Ambience:** Lively.
- **Materials:** Light, fire, sparkle.
- **Variants:** Many frames.
- **Motion:** Played by the pot rigs.
- **Construction:** 92 picture(s).
- **Measured:** bright, saturated, warm, low contrast, glow or soft effect, strong highlights · brightness 87% · saturation 48% · contrast 19% · warm 100% / cool 0% · brighter towards: right (3), top-right (1), top (1)
- **Palette (measured):** #fde98a light gold 77%, #fffcdc light gold 9%, #f2b537 orange 6%, #df7909 orange 5%

### Coin fountain frames

`collector-2` · atlas · 136 parts · largest 190×141 · sheet `sheets/collector-2.webp`

- **Role:** Frame sequences of gold coins pouring and flying.
- **Subject:** Gold coin splashes, heaps, streams and sparkles, frame by frame.
- **Style:** Hand-painted VFX.
- **Rendering:** Pre-rendered frame sequences and glows, additive.
- **Colour:** Measured: #fde987, #f0b039, #e16c08 (bright, saturated, warm).
- **Lighting:** Self-lit.
- **Ambience:** Lively.
- **Materials:** Light, fire, sparkle.
- **Variants:** Many frames.
- **Motion:** Played by the pot rigs.
- **Construction:** 136 picture(s).
- **Measured:** bright, saturated, warm, medium contrast, strong highlights · brightness 83% · saturation 55% · contrast 28% · warm 99% / cool 0% · brighter towards: right (7), top (3), top-right (1)
- **Palette (measured):** #fde987 light gold 64%, #f0b039 orange 16%, #e16c08 orange 8%, #fffddf light gold 8%, #aa2a04 red 2%

### Coin fountain frames

`collector-3` · atlas · 83 parts · largest 141×120 · sheet `sheets/collector-3.webp`

- **Role:** Frame sequences of gold coins pouring and flying.
- **Subject:** Gold coin splashes, heaps, streams and sparkles, frame by frame.
- **Style:** Hand-painted VFX.
- **Rendering:** Pre-rendered frame sequences and glows, additive.
- **Colour:** Measured: #fffefb, #fde380, #f2b141 (bright, saturated, warm and cool mixed).
- **Lighting:** Self-lit.
- **Ambience:** Lively.
- **Materials:** Light, fire, sparkle.
- **Variants:** Many frames.
- **Motion:** Played by the pot rigs.
- **Construction:** 83 picture(s).
- **Measured:** bright, saturated, warm and cool mixed, low contrast, glow or soft effect, strong highlights · brightness 85% · saturation 38% · contrast 21% · warm 68% / cool 12% · brighter towards: left (1)
- **Palette (measured):** #fffefb light gold 44%, #fde380 gold 23%, #f2b141 orange 22%, #ef840d orange 6%, #cc4c04 orange 3%

### Coin fountain frames

`collector-4` · atlas · 92 parts · largest 138×92 · sheet `sheets/collector-4.webp`

- **Role:** Frame sequences of gold coins pouring and flying.
- **Subject:** Gold coin splashes, heaps, streams and sparkles, frame by frame.
- **Style:** Hand-painted VFX.
- **Rendering:** Pre-rendered frame sequences and glows, additive.
- **Colour:** Measured: #fbc057, #fef196, #fffeed (bright, saturated, warm).
- **Lighting:** Self-lit.
- **Ambience:** Lively.
- **Materials:** Light, fire, sparkle.
- **Variants:** Many frames.
- **Motion:** Played by the pot rigs.
- **Construction:** 92 picture(s).
- **Measured:** bright, saturated, warm, low contrast, glow or soft effect, strong highlights · brightness 83% · saturation 54% · contrast 18% · warm 98% / cool 1%
- **Palette (measured):** #fbc057 orange 61%, #fef196 light gold 30%, #fffeed light gold 8%

### Collection trails

`feature_coins_collection_feature_fx` · skeleton · 100 parts · largest 660×660 · sheet `sheets/feature_coins_collection_feature_fx.webp`

- **Role:** Trails of coins flying to the pots.
- **Subject:** Faint gold and rainbow streaks.
- **Style:** Hand-painted VFX.
- **Rendering:** Pre-rendered frame sequences and glows, additive.
- **Colour:** Measured: #8e42f6, #429ce3, #e6441d (mid-tone, vivid, warm and cool mixed).
- **Lighting:** Self-lit.
- **Ambience:** Lively.
- **Materials:** Light, fire, sparkle.
- **Variants:** Several.
- **Motion:** Animations.
- **Construction:** Spine 3.7.94 rig, 13 bones, over 100 pictures.
- **Skeleton (from the file):** Spine 3.7.94 · 13 bones · 20 slots · animations: extra_bonus_feature_fx_end (5.0 s), extra_bonus_feature_fx_start (2.0 s)
- **Measured:** mid-tone, vivid, warm and cool mixed, medium contrast, glow or soft effect · brightness 56% · saturation 68% · contrast 48% · warm 43% / cool 48% · brighter towards: right (10), bottom-left (7), bottom (3)
- **Palette (measured):** #8e42f6 purple 14%, #429ce3 blue 12%, #e6441d red 11%, #e1d044 gold 8%, #f6831b orange 6%

### Thrown coins

`coins_throwing` · skeleton · 60 parts · largest 256×256 · sheet `sheets/coins_throwing.webp`

- **Role:** Coins flying through the air.
- **Subject:** Coins in blue, violet, red and gold, face-on and edge-on.
- **Style:** Glossy treasure.
- **Rendering:** Painted gold with strong specular; additive flares.
- **Colour:** Measured: #f2b00e, #e0660d, #ea2d14 (mid-tone, vivid, warm).
- **Lighting:** Top light; self-lit flares.
- **Ambience:** Rewarding.
- **Materials:** Polished gold, enamel.
- **Variants:** One per pot colour.
- **Motion:** Spin frames.
- **Construction:** Spine 3.7.94 rig, 3 bones, over 60 pictures.
- **Skeleton (from the file):** Spine 3.7.94 · 3 bones · 1 slots · animations: throw (0.83 s)
- **Measured:** mid-tone, vivid, warm, medium contrast, hard-edged · brightness 53% · saturation 83% · contrast 58% · warm 72% / cool 19% · brighter towards: top (24), top-left (4)
- **Palette (measured):** #f2b00e orange 27%, #e0660d orange 12%, #ea2d14 red 9%, #1d6eb9 blue 8%, #ee42ea magenta 7%, #c41fbc magenta 6%

### Gold reel fire

`spinification_bonus_fx` · skeleton · 60 parts · largest 128×320 · sheet `sheets/spinification_bonus_fx.webp`

- **Role:** Gold sparks over a reel in the bonus.
- **Subject:** Columns of gold sparkle and fire.
- **Style:** Hand-painted VFX.
- **Rendering:** Pre-rendered frame sequences and glows, additive.
- **Colour:** Measured: #fe4d08, #fd9f0c, #fedb1b (mid-tone, vivid, warm).
- **Lighting:** Self-lit.
- **Ambience:** Lively.
- **Materials:** Light, fire, sparkle.
- **Variants:** In, loop, out.
- **Motion:** Frame sequences.
- **Construction:** Spine 3.7.94 rig, 5 bones, over 60 pictures.
- **Skeleton (from the file):** Spine 3.7.94 · 5 bones · 3 slots · animations: in (0.47 s), loop (0.97 s), out (0.47 s)
- **Measured:** mid-tone, vivid, warm, medium contrast, glow or soft effect · brightness 58% · saturation 92% · contrast 42% · warm 100% / cool 0% · brighter towards: bottom-right (4), top-left (4), right (3)
- **Palette (measured):** #fe4d08 orange 54%, #fd9f0c orange 21%, #fedb1b gold 16%


## Game interface

Buttons, counters and panels drawn for this game.

### Paytable pictures

`paytable-0` · atlas · 19 parts · largest 1012×559 · sheet `sheets/paytable-0.webp`

- **Role:** Pictures on the paytable.
- **Subject:** Coins, a heap of gold and a MINI coin.
- **Style:** Clean bevelled casino game interface.
- **Rendering:** Painted bevel and lettering.
- **Colour:** Measured: #f3b611, #892d05, #d66c14 (mid-tone, vivid, warm).
- **Lighting:** Rim glow.
- **Ambience:** Functional.
- **Materials:** Lacquer, gold.
- **Variants:** One.
- **Motion:** None of its own.
- **Construction:** 19 picture(s).
- **Measured:** mid-tone, vivid, warm, high contrast · brightness 49% · saturation 83% · contrast 67% · warm 75% / cool 18% · brighter towards: bottom-right (3), left (1)
- **Palette (measured):** #f3b611 orange 25%, #892d05 brown 14%, #d66c14 orange 10%, #d81407 red 7%, #0e3d0b dark green 5%, #f9e24a gold 4%

### Paytable pictures 2

`paytable-1` · atlas · 3 parts · largest 654×555 · sheet `sheets/paytable-1.webp`

- **Role:** Pictures on the paytable.
- **Subject:** Pot icons and a clover coin.
- **Style:** Clean bevelled casino game interface.
- **Rendering:** Painted bevel and lettering.
- **Colour:** Measured: #f1b011, #d4660d, #0c3509 (mid-tone, vivid, warm).
- **Lighting:** Rim glow.
- **Ambience:** Functional.
- **Materials:** Lacquer, gold.
- **Variants:** One.
- **Motion:** None of its own.
- **Construction:** 3 picture(s).
- **Measured:** mid-tone, vivid, warm, high contrast · brightness 47% · saturation 83% · contrast 73% · warm 73% / cool 18% · brighter towards: bottom-left (1), bottom (1)
- **Palette (measured):** #f1b011 orange 29%, #d4660d orange 13%, #0c3509 black 10%, #580204 dark red 8%, #fcec59 gold 5%, #a91a0c red 4%

### Respin counter

`respin_panel` · skeleton · 42 parts · largest 256×256 · sheet `sheets/respin_panel.webp`

- **Role:** The respins-left panel.
- **Subject:** A green-and-red bar in a gold frame with digits 1–3 and a rainbow swirl.
- **Style:** Clean bevelled casino game interface.
- **Rendering:** Painted bevel and lettering.
- **Colour:** Measured: #591a11, #f79243, #177d04 (mid-tone, vivid, warm and cool mixed).
- **Lighting:** Rim glow.
- **Ambience:** Functional.
- **Materials:** Lacquer, gold.
- **Variants:** Per count.
- **Motion:** Animations per count.
- **Construction:** Spine 3.7.94 rig, 11 bones, over 42 pictures.
- **Skeleton (from the file):** Spine 3.7.94 · 11 bones · 17 slots · animations: 1_end (0.5 s), 1_start (1.0 s), 1_static (0.0 s), 2_end (0.5 s), 2_start (1.0 s), 2_static (0.0 s), 3_end (0.5 s), 3_start (1.0 s), 3_static (0.0 s), end (0.5 s), start (0.5 s)
- **Measured:** mid-tone, vivid, warm and cool mixed, medium contrast, strong highlights · brightness 52% · saturation 78% · contrast 51% · warm 65% / cool 20% · brighter towards: top (2), bottom-right (1)
- **Palette (measured):** #591a11 dark red 16%, #f79243 orange 14%, #177d04 dark green 11%, #fdf412 gold 10%, #f618fa magenta 8%, #fdf6f3 light orange 4%

### Multiplier event

`multiplier_event` · skeleton · 20 parts · largest 410×377 · sheet `sheets/multiplier_event.webp`

- **Role:** A cell flash for a multiplier.
- **Subject:** A glowing magenta square frame and sparks.
- **Style:** Hand-painted VFX.
- **Rendering:** Pre-rendered frame sequences and glows, additive.
- **Colour:** Measured: #fa47fe, #feaa04, #ce00ff (mid-tone, vivid, warm and cool mixed).
- **Lighting:** Self-lit.
- **Ambience:** Lively.
- **Materials:** Light, fire, sparkle.
- **Variants:** One.
- **Motion:** Animations.
- **Construction:** Spine 3.7.94 rig, 6 bones, over 20 pictures.
- **Skeleton (from the file):** Spine 3.7.94 · 6 bones · 6 slots · animations: appear (1.4 s), disappear (0.33 s), increase (0.57 s), move (1.4 s)
- **Measured:** mid-tone, vivid, warm and cool mixed, medium contrast, glow or soft effect · brightness 60% · saturation 81% · contrast 26% · warm 70% / cool 9%
- **Palette (measured):** #fa47fe magenta 37%, #feaa04 orange 33%, #ce00ff purple 9%, #fef124 gold 8%, #fea3fe light magenta 5%

### Multiplier star

`multiplier_value` · skeleton · 16 parts · largest 127×128 · sheet `sheets/multiplier_value.webp`

- **Role:** A burst under a multiplier value.
- **Subject:** Gold star bursts.
- **Style:** Hand-painted VFX.
- **Rendering:** Pre-rendered frame sequences and glows, additive.
- **Colour:** Measured: #d0c34c, #fbf67f, #fefde7 (bright, saturated, warm).
- **Lighting:** Self-lit.
- **Ambience:** Lively.
- **Materials:** Light, fire, sparkle.
- **Variants:** One.
- **Motion:** None of its own.
- **Construction:** Spine 3.7.94 rig, 5 bones, over 16 pictures.
- **Skeleton (from the file):** Spine 3.7.94 · 5 bones · 4 slots · animations: appear (0.23 s), idle (0.5 s), multyply (0.87 s)
- **Measured:** bright, saturated, warm, medium contrast, glow or soft effect, strong highlights · brightness 85% · saturation 47% · contrast 27% · warm 100% / cool 0%
- **Palette (measured):** #d0c34c gold 46%, #fbf67f gold 29%, #fefde7 light gold 20%, #fdfab7 light gold 4%

### GRAND jackpot plate

`grand` · skeleton · 42 parts · largest 239×129 · sheet `sheets/grand.webp`

- **Role:** Jackpot meter on the left of the board.
- **Subject:** GRAND in gold-red on a red plate with sparks.
- **Style:** Clean bevelled casino game interface.
- **Rendering:** Painted bevel and lettering.
- **Colour:** Measured: #fbdd33, #f79816, #ecf98c (bright, vivid, warm).
- **Lighting:** Rim glow.
- **Ambience:** Functional.
- **Materials:** Lacquer, gold.
- **Variants:** Idle and win.
- **Motion:** Idle and win.
- **Construction:** Spine 3.7.94 rig, 15 bones, over 42 pictures.
- **Skeleton (from the file):** Spine 3.7.94 · 15 bones · 19 slots · animations: activation (1.0 s), counter_activation (0.5 s), deactivation (0.33 s), idle (3.0 s), idle_bonus (3.0 s), win (1.0 s), win_idle (1.0 s)
- **Measured:** bright, vivid, warm, medium contrast, glow or soft effect, strong highlights · brightness 70% · saturation 75% · contrast 37% · warm 86% / cool 5% · brighter towards: top (1)
- **Palette (measured):** #fbdd33 gold 35%, #f79816 orange 21%, #ecf98c light gold 19%, #e30904 red 11%, #f55c0a orange 4%, #fdf8df light gold 2%

### SUPER jackpot plate

`super` · skeleton · 93 parts · largest 285×125 · sheet `sheets/super.webp`

- **Role:** The top jackpot meter.
- **Subject:** SUPER in gold beside a gold coin and arrow, on a dark plate with gold edges.
- **Style:** Clean bevelled casino game interface.
- **Rendering:** Painted bevel and lettering.
- **Colour:** Measured: #fa9614, #fdde15, #f7380a (bright, vivid, warm).
- **Lighting:** Rim glow.
- **Ambience:** Functional.
- **Materials:** Lacquer, gold.
- **Variants:** Idle and win.
- **Motion:** Idle and win.
- **Construction:** Spine 3.7.94 rig, 21 bones, over 93 pictures.
- **Skeleton (from the file):** Spine 3.7.94 · 21 bones · 22 slots · animations: activation (1.0 s), counter_activation (0.5 s), deactivation (0.33 s), idle (3.0 s), idle_bonus (3.0 s), win (1.0 s)
- **Measured:** bright, vivid, warm, medium contrast, glow or soft effect · brightness 64% · saturation 88% · contrast 39% · warm 100% / cool 0% · brighter towards: top (1)
- **Palette (measured):** #fa9614 orange 39%, #fdde15 gold 20%, #f7380a red 19%, #fad651 gold 16%, #ac0d03 red 3%, #f69945 orange 3%

### MAJOR jackpot plate

`major` · skeleton · 22 parts · largest 222×112 · sheet `sheets/major.webp`

- **Role:** Jackpot meter.
- **Subject:** MAJOR in gold-green.
- **Style:** Clean bevelled casino game interface.
- **Rendering:** Painted bevel and lettering.
- **Colour:** Measured: #fda906, #f9d942, #fef7a0 (bright, vivid, warm).
- **Lighting:** Rim glow.
- **Ambience:** Functional.
- **Materials:** Lacquer, gold.
- **Variants:** Idle and win.
- **Motion:** Idle and win.
- **Construction:** Spine 3.7.94 rig, 9 bones, over 22 pictures.
- **Skeleton (from the file):** Spine 3.7.94 · 9 bones · 8 slots · animations: idle (3.0 s), win (1.0 s)
- **Measured:** bright, vivid, warm, medium contrast, glow or soft effect, strong highlights · brightness 68% · saturation 88% · contrast 39% · warm 89% / cool 6% · brighter towards: top (1), top-right (1)
- **Palette (measured):** #fda906 orange 60%, #f9d942 gold 12%, #fef7a0 light gold 10%, #0b7f0b dark green 8%, #09be14 green 2%, #e80102 red 2%

### MINI jackpot plate

`mini` · skeleton · 2 parts · largest 116×40 · sheet `sheets/mini.webp`

- **Role:** Jackpot meter.
- **Subject:** MINI on a violet plate.
- **Style:** Clean bevelled casino game interface.
- **Rendering:** Painted bevel and lettering.
- **Colour:** Measured: #a23cf4, #f9c31d, #fce15f (mid-tone, vivid, warm and cool mixed).
- **Lighting:** Rim glow.
- **Ambience:** Functional.
- **Materials:** Lacquer, gold.
- **Variants:** Idle and win.
- **Motion:** Idle and win.
- **Construction:** Spine 3.7.94 rig, 9 bones, over 2 pictures.
- **Skeleton (from the file):** Spine 3.7.94 · 9 bones · 8 slots · animations: idle (3.0 s), win (1.0 s)
- **Measured:** mid-tone, vivid, warm and cool mixed, high contrast, strong highlights · brightness 49% · saturation 64% · contrast 76% · warm 51% / cool 29% · brighter towards: top (1)
- **Palette (measured):** #a23cf4 purple 16%, #f9c31d gold 14%, #fce15f gold 13%, #7512ca purple 11%, #040203 black 6%, #401031 dark magenta 4%

### MINOR jackpot plate

`minor` · skeleton · 2 parts · largest 156×42 · sheet `sheets/minor.webp`

- **Role:** Jackpot meter.
- **Subject:** MINOR on a blue plate.
- **Style:** Clean bevelled casino game interface.
- **Rendering:** Painted bevel and lettering.
- **Colour:** Measured: #fadc2f, #283aed, #1b0e65 (mid-tone, vivid, warm and cool mixed).
- **Lighting:** Rim glow.
- **Ambience:** Functional.
- **Materials:** Lacquer, gold.
- **Variants:** Idle and win.
- **Motion:** Idle and win.
- **Construction:** Spine 3.7.94 rig, 9 bones, over 2 pictures.
- **Skeleton (from the file):** Spine 3.7.94 · 9 bones · 8 slots · animations: idle (3.0 s), win (1.0 s)
- **Measured:** mid-tone, vivid, warm and cool mixed, high contrast · brightness 47% · saturation 76% · contrast 78% · warm 55% / cool 44% · brighter towards: top (1)
- **Palette (measured):** #fadc2f gold 22%, #283aed blue 21%, #1b0e65 dark blue 8%, #ea0203 red 6%, #2186f7 blue 5%, #f2d76b gold 4%

### Buy card 1

`buy_bonus_popup_1` · skeleton · 96 parts · largest 398×363 · sheet `sheets/buy_bonus_popup_1.webp`

- **Role:** A card of the buy window.
- **Subject:** A tall card with blue, violet and red pots overflowing with gold on a rainbow ground.
- **Style:** Clean bevelled casino game interface.
- **Rendering:** Painted bevel and lettering.
- **Colour:** Measured: #f2a71e, #e46410, #cf2a07 (mid-tone, vivid, warm).
- **Lighting:** Rim glow.
- **Ambience:** Functional.
- **Materials:** Lacquer, gold.
- **Variants:** One.
- **Motion:** Animations.
- **Construction:** Spine 3.7.94 rig, 17 bones, over 96 pictures.
- **Skeleton (from the file):** Spine 3.7.94 · 17 bones · 26 slots · animations: animation (10.0 s), disabled (0.0 s)
- **Measured:** mid-tone, vivid, warm, medium contrast · brightness 54% · saturation 84% · contrast 51% · warm 80% / cool 15% · brighter towards: top-right (4), top (3), bottom-left (1)
- **Palette (measured):** #f2a71e orange 33%, #e46410 orange 23%, #cf2a07 red 8%, #fdfcfa light yellow 4%, #960e03 red 3%, #085bf4 blue 2%

### Buy card 2 (Super Pot)

`buy_bonus_popup_2` · skeleton · 205 parts · largest 398×364 · sheet `sheets/buy_bonus_popup_2.webp`

- **Role:** The top card of the buy window.
- **Subject:** A tall card with the glass Super Pot over the three pots, a rainbow and a sunburst.
- **Style:** Clean bevelled casino game interface.
- **Rendering:** Painted bevel and lettering.
- **Colour:** Measured: #ef9217, #635a5a, #dc4b0e (mid-tone, vivid, warm).
- **Lighting:** Rim glow.
- **Ambience:** Functional.
- **Materials:** Lacquer, gold.
- **Variants:** One.
- **Motion:** Animations.
- **Construction:** Spine 3.7.94 rig, 40 bones, over 205 pictures.
- **Skeleton (from the file):** Spine 3.7.94 · 40 bones · 145 slots · animations: animation (10.0 s), disabled (0.0 s)
- **Measured:** mid-tone, vivid, warm, medium contrast · brightness 57% · saturation 63% · contrast 52% · warm 72% / cool 24% · brighter towards: top (33), top-right (4), left (4)
- **Palette (measured):** #ef9217 orange 25%, #635a5a grey 13%, #dc4b0e orange 8%, #f7f6f3 light yellow 7%, #fbdd30 gold 6%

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
- **Measured:** bright, muted, neutral, low contrast, glow or soft effect · brightness 67% · saturation 13% · contrast 5% · warm 0% / cool 0%
- **Palette (measured):** #c2b8c3 grey 90%, #020003 black 9%

### B button (disabled)

`disabled` · atlas · 61 parts · largest 150×150 · sheet `sheets/disabled.webp`

- **Role:** A round button lettered B with circling arrows (the same button as in the Coin Strike games; its use is inference).
- **Subject:** A white B inside two circling arrows.
- **Style:** Clean bevelled casino game interface.
- **Rendering:** Painted bevel and lettering.
- **Colour:** Measured: #fefefe (bright, muted, neutral).
- **Lighting:** Rim glow.
- **Ambience:** Functional.
- **Materials:** Lacquer, gold.
- **Variants:** 61 frames in this state.
- **Motion:** The arrows turn.
- **Construction:** 61 picture(s).
- **Measured:** bright, muted, neutral, high contrast, glow or soft effect, strong highlights · brightness 100% · saturation 0% · contrast 100% · warm 0% / cool 0%
- **Palette (measured):** #fefefe white 100%

### B button (pressed)

`down` · atlas · 61 parts · largest 150×150 · sheet `sheets/down.webp`

- **Role:** A round button lettered B with circling arrows (the same button as in the Coin Strike games; its use is inference).
- **Subject:** A white B inside two circling arrows.
- **Style:** Clean bevelled casino game interface.
- **Rendering:** Painted bevel and lettering.
- **Colour:** Measured: #ffffff (bright, muted, neutral).
- **Lighting:** Rim glow.
- **Ambience:** Functional.
- **Materials:** Lacquer, gold.
- **Variants:** 61 frames in this state.
- **Motion:** The arrows turn.
- **Construction:** 61 picture(s).
- **Measured:** bright, muted, neutral, low contrast, strong highlights · brightness 100% · saturation 0% · contrast 0% · warm 0% / cool 0%
- **Palette (measured):** #ffffff white 100%

### B button (hovered)

`over` · atlas · 61 parts · largest 150×150 · sheet `sheets/over.webp`

- **Role:** A round button lettered B with circling arrows (the same button as in the Coin Strike games; its use is inference).
- **Subject:** A white B inside two circling arrows.
- **Style:** Clean bevelled casino game interface.
- **Rendering:** Painted bevel and lettering.
- **Colour:** Measured: #ffffff (bright, muted, neutral).
- **Lighting:** Rim glow.
- **Ambience:** Functional.
- **Materials:** Lacquer, gold.
- **Variants:** 61 frames in this state.
- **Motion:** The arrows turn.
- **Construction:** 61 picture(s).
- **Measured:** bright, muted, neutral, low contrast, strong highlights · brightness 100% · saturation 0% · contrast 0% · warm 0% / cool 0%
- **Palette (measured):** #ffffff white 100%

### B button (normal)

`up` · atlas · 61 parts · largest 150×150 · sheet `sheets/up.webp`

- **Role:** A round button lettered B with circling arrows (the same button as in the Coin Strike games; its use is inference).
- **Subject:** A white B inside two circling arrows.
- **Style:** Clean bevelled casino game interface.
- **Rendering:** Painted bevel and lettering.
- **Colour:** Measured: #ffffff (bright, muted, neutral).
- **Lighting:** Rim glow.
- **Ambience:** Functional.
- **Materials:** Lacquer, gold.
- **Variants:** 61 frames in this state.
- **Motion:** The arrows turn.
- **Construction:** 61 picture(s).
- **Measured:** bright, muted, neutral, low contrast, strong highlights · brightness 100% · saturation 0% · contrast 0% · warm 0% / cool 0%
- **Palette (measured):** #ffffff white 100%


## Typography

Embedded fonts and lettering.

### MAX WIN title

`maxwin` · atlas · 1 parts · largest 1046×381 · sheet `sheets/maxwin.webp`

- **Role:** Shown when the top win is reached (inference).
- **Subject:** MAX WIN in red with a gold edge.
- **Style:** Casino bitmap font.
- **Rendering:** Bevelled glyphs with gloss and outline.
- **Colour:** Measured: #f3ab1b, #d81110, #ce7223 (mid-tone, vivid, warm).
- **Lighting:** Top highlight.
- **Ambience:** Celebratory.
- **Materials:** Coloured lacquer and gold.
- **Variants:** One.
- **Motion:** None of its own.
- **Construction:** 1 picture(s).
- **Measured:** mid-tone, vivid, warm, high contrast · brightness 46% · saturation 86% · contrast 63% · warm 100% / cool 0%
- **Palette (measured):** #f3ab1b orange 22%, #d81110 red 20%, #ce7223 orange 20%, #963508 brown 18%, #ee3730 red 11%, #eabe4b orange 6%

### TOTAL WIN title

`totalwin` · atlas · 1 parts · largest 750×395 · sheet `sheets/totalwin.webp`

- **Role:** Heading of the total win.
- **Subject:** TOTAL WIN in red with a gold edge.
- **Style:** Casino bitmap font.
- **Rendering:** Bevelled glyphs with gloss and outline.
- **Colour:** Measured: #cd0f0c, #c6651b, #91370a (mid-tone, vivid, warm).
- **Lighting:** Top highlight.
- **Ambience:** Celebratory.
- **Materials:** Coloured lacquer and gold.
- **Variants:** One.
- **Motion:** None of its own.
- **Construction:** 1 picture(s).
- **Measured:** mid-tone, vivid, warm, medium contrast · brightness 38% · saturation 89% · contrast 58% · warm 100% / cool 0%
- **Palette (measured):** #cd0f0c red 34%, #c6651b orange 26%, #91370a brown 18%, #dea224 orange 16%, #f0d33c gold 3%, #f11a1b red 2%

### Coin value font

`ball_font` · atlas · 14 parts · largest 66×78 · sheet `sheets/ball_font.webp`

- **Role:** Bitmap digits for values shown in play.
- **Subject:** Digits 0–9 (with x, point or comma) in gold-yellow with a red-brown outline; the shadow and dimmed sets are flat dark versions.
- **Style:** Casino bitmap font.
- **Rendering:** Bevelled glyphs with gloss and outline.
- **Colour:** Measured: #91190b, #fef781, #5a0516 (mid-tone, vivid, warm).
- **Lighting:** Top highlight.
- **Ambience:** Celebratory.
- **Materials:** Coloured lacquer and gold.
- **Variants:** One.
- **Motion:** None of its own.
- **Construction:** 14 picture(s).
- **Measured:** mid-tone, vivid, warm, high contrast, strong highlights · brightness 48% · saturation 73% · contrast 88% · warm 97% / cool 0% · brighter towards: top (3), top-right (1)
- **Palette (measured):** #91190b red 31%, #fef781 light gold 25%, #5a0516 dark red 17%, #d44624 red 11%, #fef8c9 light gold 7%

### Coin value font (dimmed)

`ball_font_disable` · atlas · 14 parts · largest 66×78 · sheet `sheets/ball_font_disable.webp`

- **Role:** Bitmap digits for values shown in play.
- **Subject:** Digits 0–9 (with x, point or comma) in gold-yellow with a red-brown outline; the shadow and dimmed sets are flat dark versions.
- **Style:** Casino bitmap font.
- **Rendering:** Bevelled glyphs with gloss and outline.
- **Colour:** Measured: #5f0e0b, #c5b866, #9e361d (mid-tone, vivid, warm).
- **Lighting:** Top highlight.
- **Ambience:** Celebratory.
- **Materials:** Coloured lacquer and gold.
- **Variants:** One.
- **Motion:** None of its own.
- **Construction:** 14 picture(s).
- **Measured:** mid-tone, vivid, warm, high contrast, glow or soft effect · brightness 37% · saturation 73% · contrast 67% · warm 97% / cool 0% · brighter towards: top-right (2), top (2)
- **Palette (measured):** #5f0e0b dark red 48%, #c5b866 yellow 30%, #9e361d red 12%, #c8bfa3 orange 6%, #ae724a orange 4%

### Big win font

`font_bw` · atlas · 13 parts · largest 176×207 · sheet `sheets/font_bw.webp`

- **Role:** Bitmap digits for values shown in play.
- **Subject:** Digits 0–9 (with x, point or comma) in gold-yellow with a red-brown outline; the shadow and dimmed sets are flat dark versions.
- **Style:** Casino bitmap font.
- **Rendering:** Bevelled glyphs with gloss and outline.
- **Colour:** Measured: #bd5015, #fde910, #891d0b (mid-tone, vivid, warm).
- **Lighting:** Top highlight.
- **Ambience:** Celebratory.
- **Materials:** Coloured lacquer and gold.
- **Variants:** One.
- **Motion:** None of its own.
- **Construction:** 13 picture(s).
- **Measured:** mid-tone, vivid, warm, high contrast, hard-edged, strong highlights · brightness 56% · saturation 85% · contrast 76% · warm 99% / cool 0%
- **Palette (measured):** #bd5015 orange 31%, #fde910 gold 21%, #891d0b dark red 19%, #f6b114 orange 11%, #fbe882 gold 8%, #f3c054 orange 4%

### Big win font shadow

`font_bw_shadow` · atlas · 13 parts · largest 176×207 · sheet `sheets/font_bw_shadow.webp`

- **Role:** Bitmap digits for values shown in play.
- **Subject:** Digits 0–9 (with x, point or comma) in gold-yellow with a red-brown outline; the shadow and dimmed sets are flat dark versions.
- **Style:** Casino bitmap font.
- **Rendering:** Bevelled glyphs with gloss and outline.
- **Colour:** Measured: #140005 (dark, vivid, neutral).
- **Lighting:** Top highlight.
- **Ambience:** Celebratory.
- **Materials:** Coloured lacquer and gold.
- **Variants:** One.
- **Motion:** None of its own.
- **Construction:** 13 picture(s).
- **Measured:** dark, vivid, neutral, low contrast, glow or soft effect · brightness 2% · saturation 99% · contrast 2% · warm 100% / cool 0% · brighter towards: bottom-left (1), bottom-right (1)
- **Palette (measured):** #140005 black 100%

### Jackpot font

`font_jackpot` · atlas · 15 parts · largest 40×55 · sheet `sheets/font_jackpot.webp`

- **Role:** Bitmap digits for values shown in play.
- **Subject:** Digits 0–9 (with x, point or comma) in gold-yellow with a red-brown outline; the shadow and dimmed sets are flat dark versions.
- **Style:** Casino bitmap font.
- **Rendering:** Bevelled glyphs with gloss and outline.
- **Colour:** Measured: #f8bf23, #fdeb5b, #38091d (bright, vivid, warm).
- **Lighting:** Top highlight.
- **Ambience:** Celebratory.
- **Materials:** Coloured lacquer and gold.
- **Variants:** One.
- **Motion:** None of its own.
- **Construction:** 15 picture(s).
- **Measured:** bright, vivid, warm, medium contrast, strong highlights · brightness 64% · saturation 77% · contrast 60% · warm 94% / cool 1%
- **Palette (measured):** #f8bf23 orange 43%, #fdeb5b gold 26%, #38091d dark magenta 18%, #d4a85d orange 5%

### Super jackpot font

`font_jackpot_super` · atlas · 12 parts · largest 72×88 · sheet `sheets/font_jackpot_super.webp`

- **Role:** Bitmap digits for values shown in play.
- **Subject:** Digits 0–9 (with x, point or comma) in gold-yellow with a red-brown outline; the shadow and dimmed sets are flat dark versions.
- **Style:** Casino bitmap font.
- **Rendering:** Bevelled glyphs with gloss and outline.
- **Colour:** Measured: #cc0c02, #fee51c, #f6a315 (mid-tone, vivid, warm).
- **Lighting:** Top highlight.
- **Ambience:** Celebratory.
- **Materials:** Coloured lacquer and gold.
- **Variants:** One.
- **Motion:** None of its own.
- **Construction:** 12 picture(s).
- **Measured:** mid-tone, vivid, warm, high contrast, strong highlights · brightness 45% · saturation 92% · contrast 77% · warm 100% / cool 0% · brighter towards: top (5), top-right (1)
- **Palette (measured):** #cc0c02 red 55%, #fee51c gold 20%, #f6a315 orange 10%, #ffef77 gold 8%, #c45605 orange 5%, #ed7816 orange 2%

### Line win font

`font_line` · atlas · 13 parts · largest 63×77 · sheet `sheets/font_line.webp`

- **Role:** Bitmap digits for values shown in play.
- **Subject:** Digits 0–9 (with x, point or comma) in gold-yellow with a red-brown outline; the shadow and dimmed sets are flat dark versions.
- **Style:** Casino bitmap font.
- **Rendering:** Bevelled glyphs with gloss and outline.
- **Colour:** Measured: #f8d512, #8f3512, #350323 (mid-tone, vivid, warm).
- **Lighting:** Top highlight.
- **Ambience:** Celebratory.
- **Materials:** Coloured lacquer and gold.
- **Variants:** One.
- **Motion:** None of its own.
- **Construction:** 13 picture(s).
- **Measured:** mid-tone, vivid, warm, high contrast · brightness 51% · saturation 91% · contrast 76% · warm 97% / cool 0% · brighter towards: top (8), top-right (2)
- **Palette (measured):** #f8d512 gold 45%, #8f3512 brown 42%, #350323 black 8%, #c27f0c orange 3%, #e3a421 orange 2%

### Total win font

`font_total_win` · atlas · 13 parts · largest 176×207 · sheet `sheets/font_total_win.webp`

- **Role:** Bitmap digits for values shown in play.
- **Subject:** Digits 0–9 (with x, point or comma) in gold-yellow with a red-brown outline; the shadow and dimmed sets are flat dark versions.
- **Style:** Casino bitmap font.
- **Rendering:** Bevelled glyphs with gloss and outline.
- **Colour:** Measured: #fbe210, #f3ae13, #841f20 (bright, vivid, warm).
- **Lighting:** Top highlight.
- **Ambience:** Celebratory.
- **Materials:** Coloured lacquer and gold.
- **Variants:** One.
- **Motion:** None of its own.
- **Construction:** 13 picture(s).
- **Measured:** bright, vivid, warm, high contrast, hard-edged, strong highlights · brightness 70% · saturation 80% · contrast 74% · warm 99% / cool 0%
- **Palette (measured):** #fbe210 gold 35%, #f3ae13 orange 20%, #841f20 red 14%, #f6d55d gold 12%, #fbea99 light gold 6%, #fcf5db light gold 3%

### Multiplier font

`multiplier` · atlas · 11 parts · largest 82×96 · sheet `sheets/multiplier.webp`

- **Role:** Bitmap digits for values shown in play.
- **Subject:** Digits 0–9 (with x, point or comma) in gold-yellow with a red-brown outline; the shadow and dimmed sets are flat dark versions.
- **Style:** Casino bitmap font.
- **Rendering:** Bevelled glyphs with gloss and outline.
- **Colour:** Measured: #fee016, #c602b8, #e06a18 (mid-tone, vivid, warm).
- **Lighting:** Top highlight.
- **Ambience:** Celebratory.
- **Materials:** Coloured lacquer and gold.
- **Variants:** One.
- **Motion:** None of its own.
- **Construction:** 11 picture(s).
- **Measured:** mid-tone, vivid, warm, high contrast, strong highlights · brightness 51% · saturation 91% · contrast 74% · warm 81% / cool 0%
- **Palette (measured):** #fee016 gold 33%, #c602b8 magenta 26%, #e06a18 orange 11%, #9f0392 magenta 8%, #af145c magenta 7%, #ffda53 gold 4%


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

## Other

What no rule placed.

### Collect pot (blue)

`feature_coins_collection_collect_pot` · skeleton · 177 parts · largest 400×400 · sheet `sheets/feature_coins_collection_collect_pot.webp`

- **Role:** The blue pot above the board marked COLLECT.
- **Subject:** A blue enamel cauldron with gold trim, heaped with gold, with rainbow rings and sparkles.
- **Style:** Glossy treasure.
- **Rendering:** Painted gold with strong specular; additive flares.
- **Colour:** Measured: #ffffff, #295cd8, #860ef9 (bright, saturated, warm and cool mixed).
- **Lighting:** Top light; self-lit flares.
- **Ambience:** Rewarding.
- **Materials:** Blue enamel and gold.
- **Variants:** Filling states.
- **Motion:** Many animations: coins fly in, the pot glows.
- **Construction:** Spine 3.7.94 rig, 33 bones, over 177 pictures.
- **Skeleton (from the file):** Spine 3.7.94 · 33 bones · 53 slots · animations: activation_idle (0.67 s), activation_in (0.5 s), activation_out (0.5 s), deactivation_fx (4.0 s), feature_activation_in_bonus (1.0 s), feature_activation_in_bonus_active (1.0 s), feature_fx (2.0 s), feature_symbol_fall (0.67 s), feature_symbol_fall_active (0.67 s), feature_symbol_roulette (0.4 s), feature_symbol_roulette_active (0.4 s), hit_fx (0.5 s), hit_fx_extra_bonus_anticipation (0.67 s), idle (13.33 s), idle_alt (13.33 s), idle_bonus (13.33 s), idle_start_bonus (13.33 s), idle_variantion (1.0 s), inactive_idle (0.33 s), progress_transition (0.67 s)
- **Measured:** bright, saturated, warm and cool mixed, medium contrast, glow or soft effect, strong highlights · brightness 64% · saturation 58% · contrast 36% · warm 21% / cool 59% · brighter towards: right (19), bottom-left (6), left (5)
- **Palette (measured):** #ffffff light green 28%, #295cd8 blue 17%, #860ef9 purple 6%, #f6ed0d gold 4%, #6d50e6 blue 3%, #02eb26 green 3%

### Super Pot (glass)

`feature_coins_collection_master_pot` · skeleton · 305 parts · largest 388×279 · sheet `sheets/feature_coins_collection_master_pot.webp`

- **Role:** The big glass pot above the three pots: the Super Pot of the intro.
- **Subject:** A clear glass bowl filled with gold coins, with a rainbow, light flares and many frames.
- **Style:** Glossy treasure.
- **Rendering:** Painted gold with strong specular; additive flares.
- **Colour:** Measured: #fcfcfb, #695d5b, #c8c3bf (bright, saturated, warm and cool mixed).
- **Lighting:** Top light; self-lit flares.
- **Ambience:** Rewarding.
- **Materials:** Glass and gold.
- **Variants:** Filling and activation.
- **Motion:** Many animations.
- **Construction:** Spine 3.7.94 rig, 59 bones, over 305 pictures.
- **Skeleton (from the file):** Spine 3.7.94 · 59 bones · 76 slots · animations: activation_idle (0.67 s), activation_in (0.5 s), activation_out (0.5 s), coins_throwing_fx (4.67 s), deactivation_fx (4.0 s), feature_activation_in_bonus (1.0 s), feature_activation_in_bonus_active (1.0 s), feature_fx (2.0 s), feature_symbol_fall (0.67 s), feature_symbol_fall_active (0.67 s), feature_symbol_roulette (0.4 s), feature_symbol_roulette_active (0.4 s), hit_fx (0.5 s), hit_fx_extra_bonus_anticipation (0.67 s), idle (13.33 s), idle_alt (13.33 s), idle_bonus (13.33 s), idle_bonus_popup (13.33 s), idle_start_bonus (13.33 s), idle_variantion (1.0 s), inactive_idle (0.33 s), loop_fx (0.97 s), progress_transition (0.67 s)
- **Measured:** bright, saturated, warm and cool mixed, medium contrast, strong highlights · brightness 67% · saturation 26% · contrast 40% · warm 38% / cool 58% · brighter towards: top (30), bottom (17), bottom-right (10)
- **Palette (measured):** #fcfcfb light yellow 38%, #695d5b grey 20%, #c8c3bf grey 10%, #96928e grey 7%, #f53804 red 2%

### Multi pot (violet)

`feature_coins_collection_multi_pot` · skeleton · 3 parts · largest 400×400 · sheet `sheets/feature_coins_collection_multi_pot.webp`

- **Role:** The violet pot marked MULTI.
- **Subject:** A violet enamel cauldron with gold trim and gold coins.
- **Style:** Glossy treasure.
- **Rendering:** Painted gold with strong specular; additive flares.
- **Colour:** Measured: #d021f2, #8b09bb, #e767f8 (mid-tone, vivid, warm and cool mixed).
- **Lighting:** Top light; self-lit flares.
- **Ambience:** Rewarding.
- **Materials:** Violet enamel and gold.
- **Variants:** Filling states.
- **Motion:** Shares the pot animations.
- **Construction:** Spine 3.7.94 rig, 33 bones, over 3 pictures.
- **Skeleton (from the file):** Spine 3.7.94 · 33 bones · 53 slots · animations: activation_idle (0.67 s), activation_in (0.5 s), activation_out (0.5 s), deactivation_fx (4.0 s), feature_activation_in_bonus (1.0 s), feature_activation_in_bonus_active (1.0 s), feature_fx (2.0 s), feature_symbol_fall (0.67 s), feature_symbol_fall_active (0.67 s), feature_symbol_roulette (0.4 s), feature_symbol_roulette_active (0.4 s), hit_fx (0.5 s), hit_fx_extra_bonus_anticipation (0.67 s), idle (13.33 s), idle_alt (13.33 s), idle_bonus (13.33 s), idle_start_bonus (13.33 s), idle_variantion (1.0 s), inactive_idle (0.33 s), progress_transition (0.67 s)
- **Measured:** mid-tone, vivid, warm and cool mixed, high contrast, hard-edged · brightness 36% · saturation 84% · contrast 60% · warm 37% / cool 46% · brighter towards: top-right (1)
- **Palette (measured):** #d021f2 magenta 32%, #8b09bb purple 23%, #e767f8 magenta 7%, #60068a dark purple 7%, #eab91b gold 7%, #bc720e orange 6%

### Mystery pot (red)

`feature_coins_collection_mystery_pot` · skeleton · 3 parts · largest 400×400 · sheet `sheets/feature_coins_collection_mystery_pot.webp`

- **Role:** The red pot marked MYSTERY.
- **Subject:** A red enamel cauldron with gold trim and gold coins.
- **Style:** Glossy treasure.
- **Rendering:** Painted gold with strong specular; additive flares.
- **Colour:** Measured: #a60e02, #e11907, #c7680e (mid-tone, vivid, warm).
- **Lighting:** Top light; self-lit flares.
- **Ambience:** Rewarding.
- **Materials:** Red enamel and gold.
- **Variants:** Filling states.
- **Motion:** Shares the pot animations.
- **Construction:** Spine 3.7.94 rig, 33 bones, over 3 pictures.
- **Skeleton (from the file):** Spine 3.7.94 · 33 bones · 53 slots · animations: activation_idle (0.67 s), activation_in (0.5 s), activation_out (0.5 s), deactivation_fx (4.0 s), feature_activation_in_bonus (1.0 s), feature_activation_in_bonus_active (1.0 s), feature_fx (2.0 s), feature_symbol_fall (0.67 s), feature_symbol_fall_active (0.67 s), feature_symbol_roulette (0.4 s), feature_symbol_roulette_active (0.4 s), hit_fx (0.5 s), hit_fx_extra_bonus_anticipation (0.67 s), idle (13.33 s), idle_alt (13.33 s), idle_bonus (13.33 s), idle_start_bonus (13.33 s), idle_variantion (1.0 s), inactive_idle (0.33 s), progress_transition (0.67 s)
- **Measured:** mid-tone, vivid, warm, medium contrast, hard-edged · brightness 33% · saturation 93% · contrast 59% · warm 100% / cool 0% · brighter towards: top-right (1)
- **Palette (measured):** #a60e02 red 38%, #e11907 red 27%, #c7680e orange 12%, #ecb818 gold 8%, #f64930 red 7%, #f3804e orange 4%


## Typography

Typefaces embedded in the bundles (specimen: `sheets/_fonts.webp`): Barlow Condensed (Bold); Roboto (Bold); Roboto (Regular); Roboto Black (Italic); Roboto Black (Regular); Roboto ExtraBold (Regular); SF Pro Display (Regular); Saira (Bold Italic); Saira ExtraBold (Italic).

## How this was made, and its limits

- The demo was opened in a browser at 1280×720 and every art file it loaded was kept (capture.mjs). No session key was stored.
- The files were read as the images the game loaded, split where a sprite sheet description was found (extract.py): 7505 components cut from 997 textures, upright and unscaled.
- The art is at the size this client shipped it. Atlases carry a resize percentage (many are 50 to 69% of the source art), so the studio's working files are larger than what is here.
- Only the layout this viewport loaded was captured. A phone in portrait may load other backgrounds and sizes.
- Skeleton pictures are frames of the skeleton's own animations, drawn from the shipped parts (render_spine.py): bones, constraints, mesh deformation, clipping, colour and draw order are applied. Path constraints and two-colour tint are not, so a few effects can sit slightly off.
- Measures (palette, brightness, saturation, contrast, warm and cool, where the light sits) come from the pixels with fixed thresholds (measure.py), so two runs can be compared. Style, mood and technique are a reading by eye.
- The real game screens come from play of the same demo (the Game-GDDs capture of the same day, where one exists); they are the reference for how a character or a scene looks, and the skeleton frames are the reference for what it is built from.
- The blueprint of the whole package, piece by piece, is Art-package.md and art-package.json in the run folder.
- This is a competitor's art, kept for study inside the studio. It is a reference for direction and production method, not material to reuse.
