# Lucky Penny 2: art report

3oaks · run `2026-11-28-2047-3oaks-lucky-penny-2` · captured 2026-11-28

Source: the provider's free-play demo, https://betman-demo.head.3oaks.com/betman-demo/game/?game=lucky_penny_2&ts=123&token=…&wl=demo

**Extracted:** 1074 named components from 80 textures in 80 atlases; 33 Spine skeletons; 42 frame sequences (596 frames); 3 fonts. Grouped into 60 units of art.

What is **measured** is computed from the pixels by `measure.py`. What is **read** is the analyst's reading of the sheets, with inference marked.

## Art direction (read)

A sunny Irish-luck cartoon: a friendly leprechaun beside a deep-blue 6x5 board of cut gems and gold-framed lucky props, in a painted forest that glows gold by day and turns violet by night for free spins, with the rainbow as the one magic sign of every big moment.

**Style.** Casual 3D-look cartoon in the family-animation manner 3 Oaks uses across its Lucky Penny games: one stout, grinning leprechaun; jewel-icon low symbols; toy-like props (purse, pipe, tankard, horseshoe) on coloured tiles for the high symbols; chunky rounded casino lettering for the logo, wins and numbers.

**Rendering.** Smooth painted gradients that read as a soft 3D render, no line outlines, gold rims as the edge everywhere; the backdrop is loose soft-focus painting kept low in detail. Every glow, ray, spark and rainbow is a separate additive layer (most rigs blend additively), so the painted art stays clean underneath.

**Colour.** Measured over the game's own art: dark (brightness 24%) and vivid (saturation 69%), warm 51% against cool 42%; black #0c080e 40% (the ground of additive parts and the board), dark blue #26126f 12%, gold #f9c611 7%, blues #4b33b5 and #577aef, orange #e67f15. Read: a three-way scheme of deep blue (board and night), gold and orange (sunset forest, rims, coins, lettering) and leprechaun green, with the full rainbow kept for the wild, the transition, the free-spins board glow and the win banners.

**Lighting.** Backlit scenes and top-lit objects: the forest blazes gold from its centre in the base game and glows pale blue at night; symbols, coins and letters take a top highlight; effects are emissive. Measured light directions over the parts: top 95, bottom-left 90, top-right 63.

**Ambience.** Warm, lucky and harmless: a storybook woodland at golden hour, a host who smiles and plays with a coin, and wins that rain gold. Free spins keep the place and change the hour, calm and enchanted.

**Shape language.** Round and soft: round coins, a round-bellied pot, a stout figure, rounded tiles and pills; the gems are the only crisp, faceted shapes and are kept small and symmetrical.

**Materials.** Polished gold above all (rims, coins, buckles, lettering), cut gemstones, enamel rings on the coins, felt and wool on the leprechaun, wood and foam on the tankard, plum cast metal on the pot, and light itself as rainbow.

**Typography and lettering.** Display lettering is drawn art: LUCKY PENNY 2 in fat, bouncing gold-and-red capitals with a dark-red extrusion; the same treatment for BIG, MEGA, EPIC, SUPER and MAX WIN in tier colours, for the free-spins words and for two bitmap numeral fonts. Running text is the game runner's Gilroy and the game's own Roboto Bold.

**Motion.** All 33 rigs are Spine 4.1.17 skeletons (32 binary, the feature-buy window as JSON), drawn here with Spine's own runtime. The character idles and does coin tricks; multiplier coins flip like tossed coins and land; symbols flash on a win and pop in gold smoke curls before the board tumbles and refills; rainbows swoop, sweep and rise from the pot on big wins; light shafts, fireflies and butterflies drift over the backdrop.

**Variants and themes.** Base and free-spins versions of the backdrop (a recolour), the leprechaun's base and free-spins idles, free spins and super free spins (other coin values on the same cards, blue and red outlines), five levels of the total multiplier's rainbow, seven multiplier coin colours, BONUS and PLAY FEATURE buttons.

**How it is built.** 80 textures, 1,074 named sprites, 33 skeletons (893 sprites bound to them), 42 frame sequences of 596 frames, 3 typefaces. Rigs are one per element, each with its own atlas; symbols are separate rigs (el_one to el_nine, el_wild, el_scatter, el_multiplier) with still copies in one sheet. Several binaries carry source paths of other 3 Oaks projects (lucky_shilling, magic_clovers, goddess_of_egypt, sunlight_princess): rigs re-used from earlier games, by the files.

**Consistency.** High: one gold rim and one top light on every symbol, coin, button and plaque; the leprechaun's own parts reused for the scatter head and the buy window; the rainbow reserved for special moments. The only break is the plain flat UI of the board frame and plaques, which keeps the board quiet on purpose.

**What to take from it.** (1) One signature motif carries the theme: the rainbow appears only on the wild, the transition, the free-spins board and the win banners, so it always means luck arriving. Keep a single magic sign and ration it. (2) Changing the hour, not the place, is a cheap and strong mode change: the free-spins backdrop is the base painting recoloured from sunset gold to moonlit violet. (3) Low symbols as small, symmetrical gems in identical gold bezels, high symbols as props breaking out of coloured tiles: the tile colour alone sorts the paytable at a glance on a busy 6x5 board. (4) Reuse a character's parts: the leprechaun's head is the scatter and his whole rig stands in the buy window, so one asset carries three jobs and stays on model. (5) Every light is a separate additive layer over clean painted art; that is what makes these simple pictures feel alive in motion, and it is what a generated still image does not give by itself. (6) Big wins are coins and colour, not detail: a gold-coin shower over large tier words reads instantly at any size.

## Colour, measured

The game's own art (provider interface left out): dark, vivid, warm and cool mixed, medium contrast, hard-edged · brightness 24% · saturation 69% · contrast 48% · warm 51% / cool 42% · brighter towards: top (95), bottom-left (90), top-right (63)

Palette: #0c080e black 40%, #26126f dark blue 12%, #f9c611 gold 7%, #343124 brown 6%, #4b33b5 blue 4%, #577aef blue 4%, #e67f15 orange 3%, #283192 blue 2%

| Art component | Units | Brightness | Saturation | Contrast | Warm / cool | Leading colours |
| --- | --- | --- | --- | --- | --- | --- |
| Backgrounds and environment | 6 | 22% | 74% | 56% | 27% / 68% | #141023 black 40%, #300b78 dark purple 17%, #4930b2 blue 12% |
| Reel board | 6 | 19% | 68% | 25% | 54% / 43% | #0a0204 black 45%, #11297b dark blue 32%, #ea9d1a orange 4% |
| Symbols | 14 | 23% | 52% | 38% | 72% / 12% | #090604 black 60%, #492a1b brown 8%, #f5a11b orange 5% |
| Characters | 2 | 19% | 70% | 24% | 86% / 9% | #0c0603 black 63%, #e19916 orange 7%, #fbe831 gold 6% |
| Logo and title | 1 | 45% | 90% | 66% | 100% / 0% | #d0080d red 25%, #fae110 gold 24%, #7c0b06 dark red 18% |
| Win celebrations and banners | 3 | 33% | 71% | 54% | 82% / 15% | #0b0602 black 33%, #fde020 gold 10%, #ed8e1a orange 8% |
| Effects | 14 | 22% | 70% | 34% | 58% / 32% | #060409 black 53%, #f7c70e gold 8%, #552508 brown 5% |
| Game interface | 11 | 34% | 72% | 54% | 65% / 25% | #050603 black 24%, #f7cf18 gold 14%, #102c7a dark blue 11% |
| Typography | 2 | 55% | 84% | 86% | 100% / 0% | #fde11c gold 28%, #720806 dark red 23%, #f8991a orange 20% |
| Provider interface (shared) | 1 | 79% | 29% | 15% | 33% / 0% | #ffffff light orange 62%, #ed6604 orange 20%, #0b0907 black 8% |

## Backgrounds and environment

Full-screen scenes and the animated layers that sit on them.

### Moonlit forest (free-spins backdrop)

`back_freespins` · atlas · 1 parts · largest 2000×2544 · sheet `sheets/back_freespins.webp`

- **Role:** The backdrop of free spins and super free spins.
- **Subject:** The same forest clearing re-lit at night: the trees and grass in indigo and violet, a pale blue glow in the middle.
- **Style:** The same painting as the base game, recoloured.
- **Rendering:** As the base backdrop; it is the same composition with the colour moved to blues (inference from the identical shapes).
- **Colour:** Measured: dark purple #300979 36%, black #180226 27%, blue #452bb6 21%, blue #597bef 16%; cool 100%.
- **Lighting:** A cool central glow, as if moonlit.
- **Ambience:** Calm, enchanted night; a change of mode without a change of place.
- **Materials:** Foliage, grass.
- **Variants:** One.
- **Motion:** Still.
- **Construction:** One 2000x2544 px picture.
- **Notes:** A recolour of the same backdrop is the whole free-spins scene change here.
- **Measured:** dark, vivid, cool, medium contrast, hard-edged · brightness 17% · saturation 85% · contrast 51% · warm 0% / cool 100% · brighter towards: top (1)
- **Palette (measured):** #300979 dark purple 36%, #180226 black 27%, #452bb6 blue 21%, #597bef blue 16%

### Golden forest (base game backdrop)

`background` · atlas · 1 parts · largest 2000×2544 · sheet `sheets/background.webp`

- **Role:** The backdrop of the base game, behind the board, the mascot and the logo.
- **Subject:** A forest clearing at sunset: dark blue-green trees frame a blaze of orange-gold light in the middle; a path leads in over a grassy rise; violet sky at the top; the lower third falls to near black.
- **Style:** Painted fantasy landscape, soft-focus and low in detail so the board reads first.
- **Rendering:** Loose digital painting with broad brush shapes, no hard edges; the dark bottom is where the interface sits.
- **Colour:** Measured: black #111827 52%, brown #a35716 11%, purple #6a47b0 9%, orange #fdb706 9%, brown #523e24 7%, orange #e57a0b 5%; warm 48% against cool 49%. Read: gold and orange light against violet and teal shadow.
- **Lighting:** Backlit from the centre: a hot gold glow behind the trees, cool violet in the shadows.
- **Ambience:** Warm, magical late afternoon in an Irish wood; inviting.
- **Materials:** Foliage, grass, light haze.
- **Variants:** One picture for every layout (2000x2544 portrait, cropped to landscape on desktop); the free-spins version is back_freespins.
- **Motion:** Still; bg_animation and bg_rays animate over it.
- **Construction:** One 2000x2544 px picture.
- **Measured:** dark, vivid, warm and cool mixed, high contrast, hard-edged · brightness 25% · saturation 66% · contrast 66% · warm 48% / cool 49% · brighter towards: top (1)
- **Palette (measured):** #111827 black 52%, #a35716 brown 11%, #6a47b0 purple 9%, #fdb706 orange 9%, #523e24 brown 7%, #e57a0b orange 5%

### Backdrop light shafts and butterflies

`bg_animation` · skeleton · 14 parts · largest 465×195 · sheet `sheets/bg_animation.webp`

- **Role:** Life over the backdrop: soft coloured light shafts and drifting butterfly shapes.
- **Subject:** Two pools of rainbow light falling through the canopy, pale leaf or butterfly silhouettes and small blue and green motes.
- **Style:** Subtle atmospheric overlay.
- **Rendering:** Blurred greyscale ray and shadow sprites, tinted and added; 5-frame ray and shadow sequences.
- **Colour:** Measured: black #070808 54%, greys #323335 14%, #b0b0b0 12%, white #ebebeb 10%: the parts are white, the tint is given in the rig (magenta, blue and green in the drawn frame).
- **Lighting:** Emissive.
- **Ambience:** Gentle magic in the air.
- **Materials:** Light.
- **Variants:** One.
- **Motion:** Frames drawn by Spine's own 4.1 runtime (prep/skel.js): idle 7 s, the shafts breathe and the shapes drift slowly across.
- **Construction:** 14 parts on 44 bones and 35 slots (57 regions), all additive; the largest 465x195.
- **Notes:** The rig's source path names another 3 Oaks game ("magic_clovers") in its binary: re-used effect, by the file.
- **Skeleton (from the file):** Spine 4.1.17 · 44 bones · 35 slots · 57 region · animations: idle (7 s)
- **Measured:** dark, muted, neutral, medium contrast, hard-edged · brightness 26% · saturation 9% · contrast 33% · warm 1% / cool 10% · brighter towards: bottom-right (2), top (2), top-right (1)
- **Palette (measured):** #070808 black 54%, #323335 grey 14%, #b0b0b0 grey 12%, #ebebeb white 10%, #676768 grey 7%, #888888 grey 2%

### Backdrop sun rays

`bg_rays` · skeleton · 2 parts · largest 1218×177 · sheet `sheets/bg_rays.webp`

- **Role:** Golden god rays over the base backdrop.
- **Subject:** Two long diagonal beams of orange light.
- **Style:** Atmospheric overlay.
- **Rendering:** Two long blurred strips (Ray_new 1218x177, Ray_new2 1111x189), additive.
- **Colour:** Measured: brown #724701 62%, black #231501 38%: a dark amber that brightens when added.
- **Lighting:** Emissive.
- **Ambience:** Warm late sunlight.
- **Materials:** Light.
- **Variants:** One.
- **Motion:** Frames drawn by Spine's own 4.1 runtime (prep/skel.js): animation 6.33 s, the beams fade in and out and slide slightly.
- **Construction:** 2 parts on 16 bones and 14 slots.
- **Skeleton (from the file):** Spine 4.1.17 · 16 bones · 14 slots · 14 region · animations: animation (6.33 s)
- **Measured:** dark, vivid, warm, low contrast, hard-edged · brightness 22% · saturation 97% · contrast 10% · warm 100% / cool 0%
- **Palette (measured):** #724701 brown 62%, #231501 black 38%

### Dust mote

`magic_dust_bg` · atlas · 1 parts · largest 28×28 · sheet `sheets/magic_dust_bg.webp`

- **Role:** A single floating mote over the backdrop (inference: a particle emitter's sprite).
- **Subject:** A small orange glowing dot.
- **Rendering:** Soft round sprite, 28x28 px.
- **Colour:** Measured: orange #fb8406 81%, light gold #fffbc3 13%.
- **Lighting:** Emissive.
- **Ambience:** Warm dust in sunlight.
- **Materials:** Light.
- **Motion:** Moved by the client, not by a rig.
- **Construction:** One 28x28 px picture.
- **Measured:** bright, vivid, warm, medium contrast, glow or soft effect, strong highlights · brightness 64% · saturation 85% · contrast 42% · warm 100% / cool 0%
- **Palette (measured):** #fb8406 orange 81%, #fffbc3 light gold 13%, #eea742 orange 4%, #fefff8 light gold 2%

### Start-screen multiplier coins

`startscreen_anim` · skeleton · 19 parts · largest 230×230 · sheet `sheets/startscreen_anim.webp`

- **Role:** The start card (TAP ANYWHERE TO START!) and the free-spins cards: a stack of five multiplier coins that shows the values to expect.
- **Subject:** Five clover coins with values: base x3 (green), x20 (blue), x50 (violet), x250 (red), x1000 (dark); for super free spins x25, x50, x100, x500, x1000.
- **Style:** The multiplier coins of the reels, enlarged, with their value labels.
- **Rendering:** As el_multiplier, with an 8-frame label pop (x).
- **Colour:** Measured: orange #f49f1b 23%, light gold #fdfaa6 8%, blue #1765b8 8%, dark red #3b2327 8%, red #961407 6%, orange #f0480b 5%.
- **Lighting:** Top light, a glow behind the centre coin.
- **Ambience:** A promise of big multipliers.
- **Materials:** Enamel and gold.
- **Variants:** multipliers and multipliers_superfreespin (other values on the same coins).
- **Motion:** Frames drawn by Spine's own 4.1 runtime (prep/skel.js): multipliers and multipliers_superfreespin 3.23 s each: a shine sweeps round each ring in turn.
- **Construction:** 19 parts on 104 bones and 85 slots: coins 190 to 206 px, label sequences (x1000, x100, x3, 8 frames).
- **Notes:** Sorted with the backgrounds as part of the start screen; the art is the coins'.
- **Skeleton (from the file):** Spine 4.1.17 · 104 bones · 85 slots · 85 region · animations: multipliers (3.23 s), multipliers_superfreespin (3.23 s)
- **Measured:** mid-tone, vivid, warm and cool mixed, high contrast, hard-edged · brightness 51% · saturation 75% · contrast 66% · warm 67% / cool 28% · brighter towards: top-right (6), top (2), top-left (1)
- **Palette (measured):** #f49f1b orange 23%, #fdfaa6 light gold 8%, #1765b8 blue 8%, #3b2327 dark red 8%, #961407 red 6%, #f0480b orange 5%


## Reel board

The frame, the reel backing, dividers, win lines and what holds the symbols.

### Board frame and win plaque

`frame-0` · atlas · 10 parts · largest 854×600 · sheet `sheets/frame-0.webp`

- **Role:** The reel board: a deep-blue panel in a thin gold frame with a tab on top that holds the win plaque; small arrow buttons and the symbol win frame.
- **Subject:** A dark-blue rectangle with faint vertical grain, a thin orange-gold border and a raised tab; the plaque that shows a cluster's win; a gold square frame for winning cells; small up and down triangle buttons.
- **Style:** Flat casual UI, the board kept dark and quiet so the bright symbols pop.
- **Rendering:** Flat fills with a soft inner gradient and crisp gold strokes.
- **Colour:** Measured: dark blue #0f287c 88%, cyan #00bbfe 5% (reels_glow_vfx), orange #eda71e 4%.
- **Lighting:** Flat; a cyan glow (reels_glow_vfx) can light it from inside.
- **Ambience:** Calm, deep, like a night sky behind the jewels.
- **Materials:** Lacquered panel with gold trim.
- **Variants:** frame_win_portrait and frame_win_landscape (the paytable's win frames for each layout), active and inactive arrow buttons.
- **Motion:** Still.
- **Construction:** 10 pictures in one sheet: reel_frame 854x600, reel_back 842x534, reels_glow_vfx, two win frames, symbol_win_frame 159x124, four arrows 68x22.
- **Notes:** The board holds 6x5 symbols (game screens).
- **Measured:** dark, vivid, cool, low contrast · brightness 21% · saturation 88% · contrast 18% · warm 6% / cool 94% · brighter towards: bottom (1)
- **Palette (measured):** #0f287c dark blue 88%, #00bbfe cyan 5%, #eda71e orange 4%

### Rainbow board (free-spins frame)

`lucky_spin` · skeleton · 39 parts · largest 403×297 · sheet `sheets/lucky_spin.webp`

- **Role:** The rainbow that marks a lucky moment on the board: rainbow light fills or frames the reels, a rainbow ribbon swoops in from the side and gold coins fly (inference from the animation names; on the free-spins screens a rainbow glow runs along the top-right of the board).
- **Subject:** A board-sized rectangle of vertical rainbow light (red to violet) with a white-hot border, rainbow ribbons, speed lines and clover coins.
- **Style:** Bold, celebratory light effect; the rainbow is the game's signature.
- **Rendering:** Additive sprites: rays (3-frame), rainbow ribbons (3 and 5-frame sequences), speed lines, a 10-frame coin turn, a gradient strip.
- **Colour:** Measured: black #0b0204 69% (ground of additive parts), orange #e69716 7%, gold #f8ee0f 5%, purple #4c2b82 4%, blue #3c63f1 2%, red #fd1a0e 2%: the spectrum.
- **Lighting:** Emissive.
- **Ambience:** Magic arriving: a sweep of luck over the board.
- **Materials:** Light, gold coins.
- **Variants:** rainbow_behind, rainbow_top, reels and side_lines.
- **Motion:** Frames drawn by Spine's own 4.1 runtime (prep/skel.js): rainbow_behind 1.17 s, a ribbon arcs in and curls; rainbow_top 1.8 s, a ribbon bursts into tumbling coins; reels 2 s, the rainbow wash flickers over the board; side_lines 2 s, thin rainbow lines run up the sides.
- **Construction:** 39 parts on 39 bones and 50 slots (115 regions), all additive.
- **Skeleton (from the file):** Spine 4.1.17 · 39 bones · 50 slots · 115 region · animations: rainbow_behind (1.17 s), rainbow_top (1.8 s), reels (2 s), side_lines (2 s)
- **Measured:** dark, vivid, warm, low contrast, hard-edged · brightness 18% · saturation 61% · contrast 24% · warm 88% / cool 9% · brighter towards: right (5), left (5), bottom-left (4)
- **Palette (measured):** #0b0204 black 69%, #e69716 orange 7%, #f8ee0f gold 5%, #4c2b82 purple 4%, #471a19 dark red 2%, #3c63f1 blue 2%

### Progress bar fill

`progress` · atlas · 1 parts · largest 298×32 · sheet `sheets/progress.webp`

- **Role:** The fill of a small progress bar (inference: the free-spins or multiplier progress; it was not identified on the screens).
- **Subject:** A rounded cyan-blue bar with a light top edge.
- **Style:** Glossy UI.
- **Rendering:** Gradient fill with a highlight stripe.
- **Colour:** Measured: blue #4883c5 48%, cyan #64bee4 28%, cyan #8aebf2 18%.
- **Lighting:** Top highlight.
- **Materials:** Glossy plastic.
- **Motion:** Still; stretched by the client.
- **Construction:** One 298x32 px picture.
- **Measured:** bright, saturated, cool, medium contrast, hard-edged · brightness 63% · saturation 56% · contrast 51% · warm 0% / cool 100% · brighter towards: top-right (1)
- **Palette (measured):** #4883c5 blue 48%, #64bee4 cyan 28%, #8aebf2 cyan 18%, #c9fbfc light cyan 6%

### Progress bar back

`progress_bar_back` · atlas · 1 parts · largest 298×32 · sheet `sheets/progress_bar_back.webp`

- **Role:** The empty track of the progress bar.
- **Subject:** A rounded dark-indigo track with an orange rim.
- **Style:** Glossy UI.
- **Rendering:** Flat with a rim.
- **Colour:** Measured: blue #38356f 65%, orange #ed913d 23%, red #896061 12%.
- **Motion:** Still.
- **Construction:** One 298x32 px picture.
- **Measured:** mid-tone, saturated, warm and cool mixed, medium contrast, hard-edged · brightness 34% · saturation 56% · contrast 44% · warm 34% / cool 65%
- **Palette (measured):** #38356f blue 65%, #ed913d orange 23%, #896061 red 12%

### Win amount plaque

`win_frame` · skeleton · 10 parts · largest 250×250 · sheet `sheets/win_frame.webp`

- **Role:** The plaque on top of the board where a win amount appears (0.25, 1.65 on the game screens), and its flash when a win is shown.
- **Subject:** A wide dark-blue tab with a gold rim and stepped corners.
- **Style:** Same as the board frame.
- **Rendering:** Flat panel, additive light (light_center, white_center, a sun shine) and gold particles on a win.
- **Colour:** Measured: black #070504 60% (ground of additive parts), dark blue #152e64 12%, brown #866d1e 9%, blue #2d5ab6 4%.
- **Lighting:** A white-blue flash from the centre on a win.
- **Materials:** Lacquer and gold.
- **Variants:** static, win, win_big and explosion states.
- **Motion:** Frames drawn by Spine's own 4.1 runtime (prep/skel.js): win, win_big and explosion 0.8 s each, a bright blue-white flash fills the plaque and gold sparks fall off its rim, then it returns to static.
- **Construction:** 10 parts on 21 bones and 20 slots, a clipping mask for the light.
- **Skeleton (from the file):** Spine 4.1.17 · 21 bones · 20 slots · 19 region, 1 clipping · animations: explosion (0.8 s), static (0 s), win (0.8 s), win_big (0.8 s)
- **Measured:** dark, saturated, warm and cool mixed, medium contrast, hard-edged · brightness 15% · saturation 50% · contrast 44% · warm 50% / cool 42%
- **Palette (measured):** #070504 black 60%, #152e64 dark blue 12%, #866d1e brown 9%, #53320e brown 6%, #2d5ab6 blue 4%, #2f382f grey 2%

### Win plaque flash

`win_frame_vfx` · skeleton · 2 parts · largest 233×233 · sheet `sheets/win_frame_vfx.webp`

- **Role:** The extra flare for a big win on the plaque.
- **Subject:** A blue-white oval burst.
- **Rendering:** Two additive sprites (glow_bg_p 233x233, white_center 192x72).
- **Colour:** Measured: black #03060a 66%, dark blue #1b3562 11%, blue #3d59c0 7%.
- **Lighting:** Emissive.
- **Materials:** Light.
- **Motion:** Frames drawn by Spine's own 4.1 runtime (prep/skel.js): win_big_vfx 0.67 s, a flash that swells and fades.
- **Construction:** 2 parts on 5 bones and 3 slots.
- **Skeleton (from the file):** Spine 4.1.17 · 5 bones · 3 slots · 3 region · animations: win_big_vfx (0.67 s)
- **Measured:** dark, saturated, cool, medium contrast, hard-edged · brightness 14% · saturation 35% · contrast 57% · warm 0% / cool 70%
- **Palette (measured):** #03060a black 66%, #1b3562 dark blue 11%, #3d59c0 blue 7%, #b9b9b9 grey 4%, #686768 grey 3%, #353535 grey 3%


## Symbols

Every reel symbol: its still picture and its animated skeleton.

### Beer mug (high symbol)

`el_eight` · skeleton · 4 parts · largest 512×512 · sheet `sheets/el_eight.webp`

- **Role:** High-paying symbol, paid as a scatter-pays cluster on the 6x5 board.
- **Subject:** A wooden tankard with gold hoops, a green clover on its side and a white foam head spilling over, on a green tile.
- **Style:** Casual 3D-look prop icon on a rounded square tile with a gold rim; the object breaks out of the tile at the top, which gives the high symbols more height than the gems.
- **Rendering:** Soft painted gradients with crisp silhouettes, a warm rim light on the object and no line outline; glow and rays are separate additive parts.
- **Colour:** Measured: black #090502 78%, brown #4d2f17 8%, green #14ae3a 4%; hues orange 75%, green 23%. Read: honey-brown wood, gold hoops, white foam, green tile #14ae3a.
- **Lighting:** Top light with a warm orange back glow on a win (flare_radial_rays, ray_red).
- **Ambience:** Irish good-luck props: cosy, cheerful, pub and folklore rather than mystic.
- **Materials:** Wood staves, polished gold hoops, soft foam.
- **Variants:** One design; the tile colour (green) is what tells the four high symbols apart at a glance. A still version sits in symbols-0.
- **Motion:** Frames drawn by Spine's own 4.1 runtime (prep/skel.js): one 1 s animation (the win, inferred): the prop pops forward over its tile, flares and settles; the tile and glow pulse with it.
- **Construction:** 4 parts on 12 bones and 10 slots: flare, the mug el_08_clean_1 (220x200), the tile el_08_bg (140x140), side_shine.
- **Skeleton (from the file):** Spine 4.1.17 · 12 bones · 10 slots · 10 region · animations: animation (1 s)
- **Measured:** dark, saturated, warm, medium contrast, hard-edged · brightness 11% · saturation 58% · contrast 36% · warm 94% / cool 3% · brighter towards: top-left (1)
- **Palette (measured):** #090502 black 78%, #4d2f17 brown 8%, #14ae3a green 4%, #86552b brown 3%

### Orange hexagon (low gem)

`el_five` · skeleton · 8 parts · largest 512×512 · sheet `sheets/el_five.webp`

- **Role:** Low-paying symbol (one of five cut gems), paid as a scatter-pays cluster on the 6x5 board (6 reels by Slotslaunch; 5 rows counted on the game screens).
- **Subject:** A single faceted amber-orange hexagon set in a thin gold bezel, with no tile behind it.
- **Style:** Casual 3D-look jewel icon: simple, symmetrical cut with large flat facets, the same bezel and size on all five gems so they read as one family.
- **Rendering:** Clean vector-smooth facets with a bright top facet and darker lower ones, a sharp white glint and no outline beyond the gold rim; the win glow, rays and shines are separate additive parts.
- **Colour:** Measured: black #0a0502 83%, brown #502e18 7%, light yellow #f9f9f2 2%; hues orange 94%. Read: an amber to yellow hexagon in a gold bezel, the warmest of the five.
- **Lighting:** Top light: the upper facets are the palest, the lower ones the deepest. On a win an orange radial flare (flare_radial_rays) and a red ray (ray_red) light it from behind.
- **Ambience:** Plain treasure filler: bright and readable, no story of its own.
- **Materials:** Polished cut gemstone in a polished gold bezel.
- **Variants:** One design; a still version sits in symbols-0 (el_0N_static) for the reels at rest, and the rig carries the win state.
- **Motion:** Frames drawn by Spine's own 4.1 runtime (prep/skel.js): one 1 s animation (the win, inferred from its use): the gem swells and flashes almost white, a white flare and short shine strokes sweep its edges, the orange glow opens behind it, then it settles back to its still colour.
- **Construction:** 8 parts on 37 bones and 32 slots (24 regions, 8 meshes); the gem picture itself is 140x106 px, the flare 358 to 512 px square; every light part is additive.
- **Notes:** The five gems differ only in colour and cut, which keeps the low tier quiet next to the framed high symbols.
- **Skeleton (from the file):** Spine 4.1.17 · 37 bones · 32 slots · 24 region, 8 mesh · animations: animation (1 s)
- **Measured:** dark, saturated, warm, medium contrast, hard-edged · brightness 9% · saturation 56% · contrast 34% · warm 98% / cool 0%
- **Palette (measured):** #0a0502 black 83%, #502e18 brown 7%, #86532e brown 3%, #f9f9f2 light yellow 2%

### Red pentagon (low gem)

`el_four` · skeleton · 8 parts · largest 512×512 · sheet `sheets/el_four.webp`

- **Role:** Low-paying symbol (one of five cut gems), paid as a scatter-pays cluster on the 6x5 board (6 reels by Slotslaunch; 5 rows counted on the game screens).
- **Subject:** A single faceted red pentagon cut set in a thin gold bezel, with no tile behind it.
- **Style:** Casual 3D-look jewel icon: simple, symmetrical cut with large flat facets, the same bezel and size on all five gems so they read as one family.
- **Rendering:** Clean vector-smooth facets with a bright top facet and darker lower ones, a sharp white glint and no outline beyond the gold rim; the win glow, rays and shines are separate additive parts.
- **Colour:** Measured: black #0a0502 83%, brown #502e17 7%; hues orange 90%, red 9%. Read: a red-orange stone, pale coral on its top facet, in a gold bezel.
- **Lighting:** Top light: the upper facets are the palest, the lower ones the deepest. On a win an orange radial flare (flare_radial_rays) and a red ray (ray_red) light it from behind.
- **Ambience:** Plain treasure filler: bright and readable, no story of its own.
- **Materials:** Polished cut gemstone in a polished gold bezel.
- **Variants:** One design; a still version sits in symbols-0 (el_0N_static) for the reels at rest, and the rig carries the win state.
- **Motion:** Frames drawn by Spine's own 4.1 runtime (prep/skel.js): one 1 s animation (the win, inferred from its use): the gem swells and flashes almost white, a white flare and short shine strokes sweep its edges, the orange glow opens behind it, then it settles back to its still colour.
- **Construction:** 8 parts on 37 bones and 31 slots (24 regions, 7 meshes); the gem picture itself is 140x106 px, the flare 358 to 512 px square; every light part is additive.
- **Notes:** The five gems differ only in colour and cut, which keeps the low tier quiet next to the framed high symbols.
- **Skeleton (from the file):** Spine 4.1.17 · 37 bones · 31 slots · 24 region, 7 mesh · animations: animation (1 s)
- **Measured:** dark, saturated, warm, medium contrast, hard-edged · brightness 9% · saturation 56% · contrast 35% · warm 97% / cool 0%
- **Palette (measured):** #0a0502 black 83%, #502e17 brown 7%, #86532e brown 3%, #f9f9f4 light yellow 2%

### Clover multiplier coins

`el_multiplier` · skeleton · 191 parts · largest 347×344 · sheet `sheets/el_multiplier.webp`

- **Role:** The multiplier symbols: a coin lands on the reels, flips and shows a value (x2 up to x1000 by the start screen and the paytable); in free spins their values add to the total multiplier. A rainbow coin is the Mystery Multiplier (start screen).
- **Subject:** Round coins with a gold face and a four-leaf clover in the middle, ringed in a colour that marks the value band: green, blue, violet, red, grey-silver, a dark coin for x1000 and a rainbow coin for the mystery.
- **Style:** Casino chip and lucky-coin icon, chunky and symmetrical, the clover drawn as a glossy inset.
- **Rendering:** Enamel rings with a bright specular arc, a polished gold field, and the value written over it by the client (the black holder bar marks where; not drawn here). Flip edges, sweeps and rays are separate frames.
- **Colour:** Measured over the rig: black #090908 65% (ground of additive frames), grey #3e3d32 6%, orange #f7a51d 6%, light purple #e4ddf0 2%; hues orange 38%, yellow 30%, blue 13%, magenta 9%. Read: each ring is one saturated colour on the same gold.
- **Lighting:** Top light on the rim; when active, light rays (rays_n, 32 frames) and a glow (glow_all_coins) burst from behind.
- **Ambience:** Lucky charms: bright, collectable, a little like arcade tokens.
- **Materials:** Enamelled metal rims, polished gold face, glossy clover inlay.
- **Variants:** Seven ring colours (el_multiplier_green, blue, violet, red, grey, rainbow, el_mystery) and grey versions of the static and collapse frames. Animation names split base (spin_*) and screen (*_screen, used on the start screen) versions, and a big-multiplier spin.
- **Motion:** Frames drawn by Spine's own 4.1 runtime (prep/skel.js): idle 3.23 s, a shine travels round the ring; spin_start 0.87 s and spin_idle 0.33 s, the coin turns on its vertical axis like a tossed coin; spin_idle_big_multiplier 0.67 s, a slower turn; spin_end 1 s, it lands face on and shrinks into place; trigger 0.8 s, it brightens and pulses.
- **Construction:** 191 parts on 47 bones and 42 slots (492 regions): coin faces 180x224, the edge (coin_side_center_blur2, coin_back_side), sequences coin_sweep (29 and 13 frames), top_mult (60), pots_active (20), leaf_sweep (12) and rays_n (32), collapse and particle bursts.
- **Notes:** The drawn frame shows all seven coins side by side (one per skin).
- **Skeleton (from the file):** Spine 4.1.17 · 47 bones · 42 slots · 492 region · animations: idle (3.23 s), idle_screen (3.23 s), spin_end (1 s), spin_end_screen (1.17 s), spin_idle (0.33 s), spin_idle_big_multiplier (0.67 s), spin_start (0.87 s), spin_start_screen (0.87 s), trigger (0.8 s)
- **Measured:** dark, saturated, warm and cool mixed, medium contrast, hard-edged · brightness 23% · saturation 30% · contrast 26% · warm 43% / cool 21% · brighter towards: bottom-left (21), bottom (15), top-right (13)
- **Palette (measured):** #090908 black 65%, #3e3d32 grey 6%, #f7a51d orange 6%, #e4ddf0 light purple 2%, #fbf5a3 light gold 2%

### Horseshoe (top high symbol)

`el_nine` · skeleton · 4 parts · largest 512×512 · sheet `sheets/el_nine.webp`

- **Role:** High-paying symbol, paid as a scatter-pays cluster on the 6x5 board.
- **Subject:** A red-enamelled horseshoe with gold studs and a gold clover at its foot, on a red tile.
- **Style:** Casual 3D-look prop icon on a rounded square tile with a gold rim; the object breaks out of the tile at the top, which gives the high symbols more height than the gems.
- **Rendering:** Soft painted gradients with crisp silhouettes, a warm rim light on the object and no line outline; glow and rays are separate additive parts.
- **Colour:** Measured: black #0a0502 78%, brown #522b16 7%, dark red #8e0a02 3%, red #cb2107 2%; hues orange 70%, red 26%. Read: lacquer red and gold on a red tile.
- **Lighting:** Top light with a warm orange back glow on a win (flare_radial_rays, ray_red).
- **Ambience:** Irish good-luck props: cosy, cheerful, pub and folklore rather than mystic.
- **Materials:** Red enamel over metal, gold studs.
- **Variants:** One design; the tile colour (red) is what tells the four high symbols apart at a glance. A still version sits in symbols-0.
- **Motion:** Frames drawn by Spine's own 4.1 runtime (prep/skel.js): one 1 s animation (the win, inferred): the prop pops forward over its tile, flares and settles; the tile and glow pulse with it.
- **Construction:** 4 parts on 22 bones and 15 slots: flare, the horseshoe el_09_gold (220x200), the tile el_09_bg (140x140), ray_red.
- **Skeleton (from the file):** Spine 4.1.17 · 22 bones · 15 slots · 15 region · animations: animation (1 s)
- **Measured:** dark, saturated, warm, medium contrast, hard-edged · brightness 10% · saturation 60% · contrast 36% · warm 100% / cool 0%
- **Palette (measured):** #0a0502 black 78%, #522b16 brown 7%, #8e0a02 dark red 3%, #cb2107 red 2%, #875631 brown 2%

### Purple diamond (low gem)

`el_one` · skeleton · 9 parts · largest 512×512 · sheet `sheets/el_one.webp`

- **Role:** Low-paying symbol (one of five cut gems), paid as a scatter-pays cluster on the 6x5 board (6 reels by Slotslaunch; 5 rows counted on the game screens).
- **Subject:** A single faceted purple rhombus (a playing-card diamond shape) set in a thin gold bezel, with no tile behind it.
- **Style:** Casual 3D-look jewel icon: simple, symmetrical cut with large flat facets, the same bezel and size on all five gems so they read as one family.
- **Rendering:** Clean vector-smooth facets with a bright top facet and darker lower ones, a sharp white glint and no outline beyond the gold rim; the win glow, rays and shines are separate additive parts.
- **Colour:** Measured over the rig (mostly additive glow on black): black #0a0502 82%, brown #4f2d17 8% (the glow ground), light #f9f8f6 2%; hues orange 89%, purple 4%. Read: the gem itself is violet to pink-lilac with a gold rim.
- **Lighting:** Top light: the upper facets are the palest, the lower ones the deepest. On a win an orange radial flare (flare_radial_rays) and a red ray (ray_red) light it from behind.
- **Ambience:** Plain treasure filler: bright and readable, no story of its own.
- **Materials:** Polished cut gemstone in a polished gold bezel.
- **Variants:** One design; a still version sits in symbols-0 (el_0N_static) for the reels at rest, and the rig carries the win state.
- **Motion:** Frames drawn by Spine's own 4.1 runtime (prep/skel.js): one 1 s animation (the win, inferred from its use): the gem swells and flashes almost white, a white flare and short shine strokes sweep its edges, the orange glow opens behind it, then it settles back to its still colour.
- **Construction:** 9 parts on 34 bones and 26 slots (20 regions, 6 meshes); the gem picture itself is 140x106 px, the flare 358 to 512 px square; every light part is additive.
- **Notes:** The five gems differ only in colour and cut, which keeps the low tier quiet next to the framed high symbols.
- **Skeleton (from the file):** Spine 4.1.17 · 34 bones · 26 slots · 20 region, 6 mesh · animations: animation (1 s)
- **Measured:** dark, saturated, warm, medium contrast, hard-edged · brightness 10% · saturation 56% · contrast 34% · warm 97% / cool 1% · brighter towards: top (1)
- **Palette (measured):** #0a0502 black 82%, #4f2d17 brown 8%, #87532d brown 3%, #f9f8f6 light orange 2%

### Leprechaun head (scatter)

`el_scatter` · skeleton · 11 parts · largest 512×512 · sheet `sheets/el_scatter.webp`

- **Role:** The scatter: it starts free spins (how many are needed was not read: the rules panel stays empty in this browser); inside the feature, the free-spins card says "Catch 3 scatter and receive +5 free spins".
- **Subject:** The leprechaun's face, ginger beard and smile, under a green top hat with a gold buckle and a clover, set in a gold octagonal badge.
- **Style:** Casual cartoon portrait, the same character as the mascot beside the board, cropped to a badge.
- **Rendering:** Painted 3D-look face with soft skin gradients; separate mouth, teeth, tongue, eye whites and pupils for expressions; a yellow inner frame and a glowing gold frame_board around it.
- **Colour:** Measured: black #0a0502 65% (glow ground), gold #fee119 10%, brown #502e18 9%, gold #f9cc41 2%; hues orange 61%, yellow 29%. Read: ginger beard, green hat, gold badge.
- **Lighting:** Top-lit face with a strong golden halo when it lands (frame_board, flare_radial_rays).
- **Ambience:** Friendly mischief: the character winks at the player from the reels.
- **Materials:** Felt hat, skin, beard, polished gold badge.
- **Variants:** Still version el_scatter_static in symbols-0. States: idle, landing, win.
- **Motion:** Frames drawn by Spine's own 4.1 runtime (prep/skel.js): idle 2 s, the face smiles and blinks with small head moves; landing 0.33 s, it lands with a gold glow; win 1.2 s, it swells in a bright orange halo and shrinks back.
- **Construction:** 11 parts on 40 bones and 26 slots (24 regions, 2 meshes): hat (143x135), head (111x105), frame1 (139x124), frame_board (157x142), flare, ray_red and face pieces (whites, pupils, mouth_deep, teeth, toung).
- **Notes:** The face parts are the same set the mascot rig uses (same names and sizes), so the scatter is the mascot's head re-used.
- **Skeleton (from the file):** Spine 4.1.17 · 40 bones · 26 slots · 24 region, 2 mesh · animations: idle (2 s), landing (0.33 s), win (1.2 s)
- **Measured:** dark, vivid, warm, medium contrast, hard-edged · brightness 20% · saturation 62% · contrast 36% · warm 97% / cool 2% · brighter towards: top-right (1), top-left (1)
- **Palette (measured):** #0a0502 black 65%, #fee119 gold 10%, #502e18 brown 9%, #f9cc41 gold 2%

### Pipe of gold (high symbol)

`el_seven` · skeleton · 6 parts · largest 512×512 · sheet `sheets/el_seven.webp`

- **Role:** High-paying symbol, paid as a scatter-pays cluster on the 6x5 board.
- **Subject:** A curved dark-blue clay pipe with a gold band and clover badge, its bowl heaped with glowing embers or gold, on a blue tile.
- **Style:** Casual 3D-look prop icon on a rounded square tile with a gold rim; the object breaks out of the tile at the top, which gives the high symbols more height than the gems.
- **Rendering:** Soft painted gradients with crisp silhouettes, a warm rim light on the object and no line outline; glow and rays are separate additive parts.
- **Colour:** Measured: black #0a0502 79%, brown #502d18 8%, blue #017ce4 4%; hues orange 73%, blue 22%. Read: navy pipe on a bright blue tile #017ce4, orange-red ember bowl.
- **Lighting:** Top light with a warm orange back glow on a win (flare_radial_rays, ray_red).
- **Ambience:** Irish good-luck props: cosy, cheerful, pub and folklore rather than mystic.
- **Materials:** Glazed clay, gold band, glowing embers.
- **Variants:** One design; the tile colour (blue) is what tells the four high symbols apart at a glance. A still version sits in symbols-0.
- **Motion:** Frames drawn by Spine's own 4.1 runtime (prep/skel.js): one 1 s animation (the win, inferred): the prop pops forward over its tile, flares and settles; the tile and glow pulse with it.
- **Construction:** 6 parts on 25 bones and 18 slots: flare, the pipe el_06_gold_1 (220x200), the tile el_06_bg (140x140), ray_red, a small fire sprite and a star.
- **Skeleton (from the file):** Spine 4.1.17 · 25 bones · 18 slots · 18 region · animations: animation (1 s)
- **Measured:** dark, saturated, warm, medium contrast, hard-edged · brightness 10% · saturation 59% · contrast 35% · warm 94% / cool 6%
- **Palette (measured):** #0a0502 black 79%, #502d18 brown 8%, #017ce4 blue 4%, #88522d brown 3%

### Coin purse (high symbol)

`el_six` · skeleton · 5 parts · largest 512×512 · sheet `sheets/el_six.webp`

- **Role:** High-paying symbol, paid as a scatter-pays cluster on the 6x5 board.
- **Subject:** A bulging brown-violet leather purse tied with a lilac ribbon, a gold four-leaf clover badge on its belly, on a magenta tile.
- **Style:** Casual 3D-look prop icon on a rounded square tile with a gold rim; the object breaks out of the tile at the top, which gives the high symbols more height than the gems.
- **Rendering:** Soft painted gradients with crisp silhouettes, a warm rim light on the object and no line outline; glow and rays are separate additive parts.
- **Colour:** Measured: black #0a0502 79% (glow ground), brown #512d18 7%, magenta #db3ae7 2% and #a121a9 2%; hues orange 73%, magenta 19%. Read: violet-brown leather, a magenta tile #db3ae7, gold clover.
- **Lighting:** Top light with a warm orange back glow on a win (flare_radial_rays, ray_red).
- **Ambience:** Irish good-luck props: cosy, cheerful, pub and folklore rather than mystic.
- **Materials:** Soft leather and satin ribbon, gold badge.
- **Variants:** One design; the tile colour (magenta) is what tells the four high symbols apart at a glance. A still version sits in symbols-0.
- **Motion:** Frames drawn by Spine's own 4.1 runtime (prep/skel.js): one 1 s animation (the win, inferred): the prop pops forward over its tile, flares and settles; the tile and glow pulse with it.
- **Construction:** 5 parts on 25 bones and 16 slots: flare_radial_rays (512x512), the purse el_07_gold_1 (220x200), the tile el_07_bg (140x140), ray_red and side_shine.
- **Skeleton (from the file):** Spine 4.1.17 · 25 bones · 16 slots · 16 region · animations: animation (1 s)
- **Measured:** dark, saturated, warm, medium contrast, hard-edged · brightness 10% · saturation 58% · contrast 34% · warm 96% / cool 1% · brighter towards: top-left (1)
- **Palette (measured):** #0a0502 black 79%, #512d18 brown 7%, #884c31 brown 3%, #db3ae7 magenta 2%, #ba7d4a orange 2%, #a121a9 magenta 2%

### Symbol pop (win burst)

`el_symbols_vfx` · skeleton · 19 parts · largest 220×220 · sheet `sheets/el_symbols_vfx.webp`

- **Role:** The burst that plays on each cell of a winning cluster before the symbols drop out (inference from the free-spins screens, where gold bursts sit on the winning cells).
- **Subject:** A ring of gold smoke and curling flame shapes that blooms from a bright centre.
- **Style:** Cartoon effect: flat, bold, comic-style smoke curls.
- **Rendering:** A 16-frame hand-drawn sequence (symbols_vfx) plus a glow disc, a thin ring (circle_green_4) and particles, all additive.
- **Colour:** Measured: gold #fed81f 44%, brown #bd6b01 33%, gold #ffea7c 13%, orange #ef990d 9%. Pure warm gold.
- **Lighting:** Emissive.
- **Ambience:** A quick, cheerful puff.
- **Materials:** Light and gold smoke.
- **Variants:** One.
- **Motion:** Frames drawn by Spine's own 4.1 runtime (prep/skel.js): one 0.87 s animation: the centre flashes, the smoke ring expands and breaks into curls and sparks, then fades.
- **Construction:** 19 parts on 16 bones and 25 slots (55 regions); frames 180x180, the glow 220x220.
- **Notes:** Sorted with the symbols because it belongs to them; it is an effect.
- **Skeleton (from the file):** Spine 4.1.17 · 16 bones · 25 slots · 55 region · animations: animation (0.87 s)
- **Measured:** bright, vivid, warm, medium contrast, glow or soft effect, strong highlights · brightness 69% · saturation 88% · contrast 31% · warm 100% / cool 0%
- **Palette (measured):** #fed81f gold 44%, #bd6b01 brown 33%, #ffea7c gold 13%, #ef990d orange 9%

### Green octagon (low gem)

`el_three` · skeleton · 9 parts · largest 358×358 · sheet `sheets/el_three.webp`

- **Role:** Low-paying symbol (one of five cut gems), paid as a scatter-pays cluster on the 6x5 board (6 reels by Slotslaunch; 5 rows counted on the game screens).
- **Subject:** A single faceted green emerald-cut octagon set in a thin gold bezel, with no tile behind it.
- **Style:** Casual 3D-look jewel icon: simple, symmetrical cut with large flat facets, the same bezel and size on all five gems so they read as one family.
- **Rendering:** Clean vector-smooth facets with a bright top facet and darker lower ones, a sharp white glint and no outline beyond the gold rim; the win glow, rays and shines are separate additive parts.
- **Colour:** Measured: black #0a0502 78%, brown #522d16 8%, dark green #1f7c0b 2%; hues orange 78%, green 18%. Read: a dark-to-lime green stone in a gold bezel.
- **Lighting:** Top light: the upper facets are the palest, the lower ones the deepest. On a win an orange radial flare (flare_radial_rays) and a red ray (ray_red) light it from behind.
- **Ambience:** Plain treasure filler: bright and readable, no story of its own.
- **Materials:** Polished cut gemstone in a polished gold bezel.
- **Variants:** One design; a still version sits in symbols-0 (el_0N_static) for the reels at rest, and the rig carries the win state.
- **Motion:** Frames drawn by Spine's own 4.1 runtime (prep/skel.js): one 1 s animation (the win, inferred from its use): the gem swells and flashes almost white, a white flare and short shine strokes sweep its edges, the orange glow opens behind it, then it settles back to its still colour.
- **Construction:** 9 parts on 39 bones and 36 slots (26 regions, 10 meshes); the gem picture itself is 140x106 px, the flare 358 to 512 px square; every light part is additive.
- **Notes:** The five gems differ only in colour and cut, which keeps the low tier quiet next to the framed high symbols.
- **Skeleton (from the file):** Spine 4.1.17 · 39 bones · 36 slots · 26 region, 10 mesh · animations: animation (1 s)
- **Measured:** dark, saturated, warm, medium contrast, hard-edged · brightness 12% · saturation 55% · contrast 36% · warm 92% / cool 2%
- **Palette (measured):** #0a0502 black 78%, #522d16 brown 8%, #86522d brown 3%, #fbfbf8 light yellow 3%, #1f7c0b dark green 2%

### Blue drop (low gem)

`el_two` · skeleton · 10 parts · largest 358×358 · sheet `sheets/el_two.webp`

- **Role:** Low-paying symbol (one of five cut gems), paid as a scatter-pays cluster on the 6x5 board (6 reels by Slotslaunch; 5 rows counted on the game screens).
- **Subject:** A single faceted blue teardrop set in a thin gold bezel, with no tile behind it.
- **Style:** Casual 3D-look jewel icon: simple, symmetrical cut with large flat facets, the same bezel and size on all five gems so they read as one family.
- **Rendering:** Clean vector-smooth facets with a bright top facet and darker lower ones, a sharp white glint and no outline beyond the gold rim; the win glow, rays and shines are separate additive parts.
- **Colour:** Measured: black #0a0502 81%, brown #522d16 8%, blue #0666e4 2%; hues orange 79%, blue 13%. Read: a cobalt to sky-blue drop in a gold bezel; the orange is the win glow.
- **Lighting:** Top light: the upper facets are the palest, the lower ones the deepest. On a win an orange radial flare (flare_radial_rays) and a red ray (ray_red) light it from behind.
- **Ambience:** Plain treasure filler: bright and readable, no story of its own.
- **Materials:** Polished cut gemstone in a polished gold bezel.
- **Variants:** One design; a still version sits in symbols-0 (el_0N_static) for the reels at rest, and the rig carries the win state.
- **Motion:** Frames drawn by Spine's own 4.1 runtime (prep/skel.js): one 1 s animation (the win, inferred from its use): the gem swells and flashes almost white, a white flare and short shine strokes sweep its edges, the orange glow opens behind it, then it settles back to its still colour.
- **Construction:** 10 parts on 33 bones and 24 slots (20 regions, 4 meshes); the gem picture itself is 140x106 px, the flare 358 to 512 px square; every light part is additive.
- **Notes:** The five gems differ only in colour and cut, which keeps the low tier quiet next to the framed high symbols.
- **Skeleton (from the file):** Spine 4.1.17 · 33 bones · 24 slots · 20 region, 4 mesh · animations: animation (1 s)
- **Measured:** dark, saturated, warm, medium contrast, hard-edged · brightness 10% · saturation 53% · contrast 36% · warm 91% / cool 3%
- **Palette (measured):** #0a0502 black 81%, #522d16 brown 8%, #88512b brown 3%, #f9faf7 light green 2%, #0666e4 blue 2%

### Rainbow W (wild)

`el_wild` · skeleton · 62 parts · largest 358×358 · sheet `sheets/el_wild.webp`

- **Role:** The wild: stands in for paying symbols (seen in winning clusters on the game screens).
- **Subject:** A heavy gold capital W with red bevels on a tile filled with a vertical rainbow (red through violet), framed in gold.
- **Style:** Casino-logo lettering on a tile, the rainbow being the game's motif of luck.
- **Rendering:** Bevelled gold letter with a red inner edge and a white highlight; the rainbow is a looping 30-frame sequence (rainbow_fx) and a 25-frame sweep (w_sweep) runs a shine across the letter.
- **Colour:** Measured: black #060302 30% (ground of additive parts), gold #f6f809 10%, cyan #3ef3f2 7%, orange #fc5608 7%, green #40fe1d 7%, magenta #f521fa 6%; hues green 34%, yellow 26%, orange 13%, blue 11%. The fullest spectrum of any symbol.
- **Lighting:** Emissive rainbow behind a top-lit gold letter; measured light from the left (30).
- **Ambience:** The end of the rainbow: the one symbol that carries the theme's magic.
- **Materials:** Polished gold letter, glowing rainbow light.
- **Variants:** One design; still version el_wild_static in symbols-0; a white W (el_02_white) is used as a flash layer.
- **Motion:** Frames drawn by Spine's own 4.1 runtime (prep/skel.js): idle 2 s, the rainbow inside the tile drifts and the W stays put; animation 1 s (the win, inferred), the W swells, glows orange-white and shrinks back.
- **Construction:** 62 parts on 23 bones and 21 slots (73 regions): the W (180x180), its white flash copy, the rainbow back and gold frame (180x180 each), a magenta shine, the rainbow_fx sequence (30 frames, 110x90) and w_sweep (25 frames, 56x40).
- **Notes:** The only symbol built on a frame sequence rather than bones alone.
- **Skeleton (from the file):** Spine 4.1.17 · 23 bones · 21 slots · 73 region · animations: animation (1 s), idle (2 s)
- **Measured:** mid-tone, vivid, warm and cool mixed, medium contrast · brightness 43% · saturation 69% · contrast 57% · warm 48% / cool 29% · brighter towards: left (30)
- **Palette (measured):** #060302 black 30%, #f6f809 gold 10%, #3ef3f2 cyan 7%, #fc5608 orange 7%, #40fe1d green 7%, #f521fa magenta 6%

### Still symbols and multiplier labels

`symbols-0` · atlas · 47 parts · largest 180×191 · sheet `sheets/symbols-0.webp`

- **Role:** The symbols at rest on the reels and the value labels written on the multiplier coins.
- **Subject:** All 11 paying and special symbols as still pictures (the five gems, purse, pipe, mug, horseshoe, W, leprechaun head), the mystery coin, and the labels x2 to x1000 and x20,000.
- **Style:** The same pictures as the rigs, flattened; the labels are heavy rounded capitals.
- **Rendering:** Gems and props as in their rigs; labels in two versions, plain (x…_symbol) and with a dark drop shadow (x…_symbol_sh).
- **Colour:** Measured: dark red #600d0a 21%, gold #fce01f 17%, orange #f39219 15%, red #a9140b 10%, light gold #fdf5bb 5%. Read: the labels are gold-to-orange faces with a dark-red outline, the same treatment as the logo.
- **Lighting:** Top-lit; labels have a highlight on the top of each stroke (measured light from the top-right 25, top 11).
- **Materials:** Gold lettering.
- **Variants:** Labels x2, x3, x4, x5, x6, x8, x10, x12, x15, x20, x25, x30, x50, x100, x250, x500, x1000 in two versions each, and max_multiplier x20,000.
- **Motion:** Still.
- **Construction:** 47 pictures in one TexturePacker sheet; the largest 180x191 (the mystery coin), symbols from 71x89 (blue drop) to 142x141 (leprechaun head).
- **Notes:** x20,000 is the max win multiplier the start screen announces ("WIN UP TO x20,000").
- **Measured:** mid-tone, vivid, warm, high contrast, strong highlights · brightness 49% · saturation 79% · contrast 82% · warm 89% / cool 7% · brighter towards: top-right (25), top (11), top-left (5)
- **Palette (measured):** #600d0a dark red 21%, #fce01f gold 17%, #f39219 orange 15%, #a9140b red 10%, #fdf5bb light gold 5%, #feec72 gold 4%


## Characters

Mascots and full-figure character art, as skeletons and as painted poses.

### The leprechaun (mascot)

`character` · skeleton · 38 parts · largest 113×389 · sheet `sheets/character.webp`

- **Role:** The game's one character: stands full length to the left of the board in the base game and in free spins, above the BONUS button, and reacts when a multiplier lands.
- **Subject:** A stout, smiling leprechaun with a ginger beard, a green top hat with a gold buckle and a clover, a long green frock coat with gold piping and purple cuffs, a green waistcoat and bow tie, knee breeches and buckled boots, turning a gold coin in his fingers.
- **Style:** Casual 3D-look cartoon in a family-animation manner: big head, short legs, a friendly grin; Irish costume clichés drawn without irony.
- **Rendering:** Smooth painted gradients that imitate a soft 3D render, no line outline, gold piping as a bright rim; cut into many small parts (separate fingers) so the hands can do coin tricks.
- **Colour:** Measured: dark green #143429 33%, orange #df991b 21%, brown #9a4110 12%, gold #f8e037 9%, grey #474c53 5%, skin #e48b67 4%; warm 57% against cool 32%. Read: green costume, ginger beard, gold accents, a purple-grey hat band and cuffs as the cool counterpoint.
- **Lighting:** Lit from the front-top; a warm rim on the coat edges matches the orange forest behind him in the base game.
- **Ambience:** Cheerful and inviting, a host rather than a trickster.
- **Materials:** Felt hat, wool coat, satin bow tie, leather boots and belt, gold coin and buckles.
- **Variants:** One costume. The same rig is also drawn into the feature-buy window (buy_feature_popup holds the same layer names), and his head is the scatter symbol.
- **Motion:** Frames drawn by Spine's own 4.1 runtime (prep/skel.js): idle, idle_2 and idle_3 6 s, he shifts weight, smiles and plays with the coin (in idle_2 and idle_3 the coin flashes and flips: a 10-frame coin_trick sequence); idle_fs 6 s, the free-spins idle; idle_win 2 s, a short cheer; eight multiplier animations of 0.83 s (base, free spins, super, each with an _m version) where he punches or points as a multiplier lands (the poses differ only slightly on the strips).
- **Construction:** 38 parts on 72 bones and 35 slots (44 regions, 19 meshes): body 113x389, two coat tails (surtuk), hat 131x119, head 102x99, arms, forearms, hands, five finger parts, face parts and a rain_coin streak.
- **Notes:** Shipped at 234x585 px drawn height; in the game he stands about 230 px tall beside a 850 px board.
- **Skeleton (from the file):** Spine 4.1.17 · 72 bones · 35 slots · 19 mesh, 44 region · animations: idle (6 s), idle_2 (6 s), idle_3 (6 s), idle_fs (6 s), idle_win (2 s), multiplier (0.83 s), multiplier_fs (0.83 s), multiplier_fs_m (0.83 s), multiplier_m (0.83 s), multiplier_super (0.83 s), multiplier_super_fs (0.83 s), multiplier_super_fs_m (0.83 s), multiplier_super_m (0.83 s)
- **Measured:** mid-tone, vivid, warm and cool mixed, medium contrast, hard-edged · brightness 43% · saturation 72% · contrast 50% · warm 56% / cool 32% · brighter towards: top (4), top-right (2), top-left (2)
- **Palette (measured):** #143429 dark green 33%, #df991b orange 21%, #9a4110 brown 12%, #f8e037 gold 9%, #474c53 grey 5%, #e48b67 orange 4%

### Pot of gold (total multiplier)

`total_multiplier` · skeleton · 36 parts · largest 224×152 · sheet `sheets/total_multiplier.webp`

- **Role:** The free-spins total multiplier: multiplier coins fly into it and its value (top right of the board, x3 to x115 in the played free spins) grows (inference from the rig's name and from the free-spins screens; the pot itself was not clearly seen on the screens).
- **Subject:** A round, heavy cauldron in plum-purple metal with Celtic knotwork and a raised clover on its belly, two ring handles, heaped with gold clover coins.
- **Style:** Casual 3D-look prop, the classic pot at the end of the rainbow.
- **Rendering:** Painted metal with a soft top highlight and engraved relief; a golden halo (Pot_glow) hugs the silhouette; coins tumble in short 5 and 6-frame sequences.
- **Colour:** Measured: black #0c0501 81% (ground of additive parts), dark magenta #532b43 7%, gold #fef32e 4%, orange #eeae11 3%. Read: plum metal and gold coins.
- **Lighting:** Top light on the rim and coins, a strong yellow outer glow.
- **Ambience:** Abundance, the reward the rainbow leads to.
- **Materials:** Cast and engraved metal, gold coins.
- **Variants:** One pot; the same pot picture appears in the big-win rig (total_multiplier) and its rainbow in total_multiplier_vfx.
- **Motion:** Frames drawn by Spine's own 4.1 runtime (prep/skel.js): idle_m 2.67 s, the coins shimmer; idle_up 2.67 s, rising sparks only; trigger 0.6 s, the heap jumps and the glow flares.
- **Construction:** 36 parts on 86 bones and 46 slots (84 regions): pot 224x152, Pot_glow 170x130, pot_top, coin and coin_blur sequences, pots_active (20 frames).
- **Notes:** The 3 Oaks Lucky Penny 3 Pots run has three feature pots; here there is one.
- **Skeleton (from the file):** Spine 4.1.17 · 86 bones · 46 slots · 84 region · animations: idle_m (2.67 s), idle_up (2.67 s), trigger (0.6 s)
- **Measured:** dark, vivid, warm, low contrast, hard-edged · brightness 11% · saturation 70% · contrast 16% · warm 96% / cool 2% · brighter towards: bottom-left (19), left (2), bottom (1)
- **Palette (measured):** #0c0501 black 81%, #532b43 dark magenta 7%, #fef32e gold 4%, #eeae11 orange 3%


## Logo and title

The game's own wordmark.

### LUCKY PENNY 2 x1000 logo

`logo_spine` · skeleton · 12 parts · largest 505×258 · sheet `sheets/logo_spine.webp`

- **Role:** The title, above the board on the left in play and at the top of the start card.
- **Subject:** LUCKY over PENNY with a large 2 to the right and a plate reading X1000 beneath.
- **Style:** Casual casino logo: fat, rounded, bouncy capitals of different sizes, stacked and overlapped.
- **Rendering:** Gold-to-yellow letter faces with a white highlight on top, a thick red outline, a dark-red extrusion and a yellow outer keyline around the whole block.
- **Colour:** Measured: red #d0080d 25%, gold #fae110 24%, dark red #7c0b06 18%, orange #eb9016 9%, gold #f8ea6e 4%. Read: red and gold only.
- **Lighting:** Top light on every letter; additive glints.
- **Ambience:** Loud, cheerful, classic slot.
- **Materials:** Glossy candy-like gold and red enamel.
- **Variants:** One. The X1000 plate repeats the max coin value.
- **Motion:** Frames drawn by Spine's own 4.1 runtime (prep/skel.js): logo_new 5.33 s, glints and glows (10-frame glow sequences) run over letters, the rest is still.
- **Construction:** 12 parts on 16 bones and 23 slots: the logo picture 505x258 and glow sequences; the rig's source path in the binary names another 3 Oaks game ("lucky_shilling").
- **Skeleton (from the file):** Spine 4.1.17 · 16 bones · 23 slots · 23 region · animations: logo_new (5.33 s)
- **Measured:** mid-tone, vivid, warm, high contrast, hard-edged · brightness 45% · saturation 90% · contrast 66% · warm 100% / cool 0%
- **Palette (measured):** #d0080d red 25%, #fae110 gold 24%, #7c0b06 dark red 18%, #eb9016 orange 9%, #f8ea6e gold 4%, #1d0704 black 4%


## Win celebrations and banners

Big-win tiers, feature intro and outro banners, prize bursts.

### Gold clover coin, turning

`coins` · atlas · 10 parts · largest 132×133 · sheet `sheets/coins.webp`

- **Role:** The coin of the win showers.
- **Subject:** A gold coin stamped with a four-leaf clover, face-on, edge-on and between.
- **Style:** As the coins in the pot.
- **Rendering:** Ten painted frames of one turn (coin x10).
- **Colour:** Measured: orange #e09c1b 51%, gold #f8e22f 20%, brown #a04b0b 17%, gold #f9eb68 9%.
- **Lighting:** Top light, a bright rim.
- **Ambience:** Wealth falling from the sky.
- **Materials:** Polished gold.
- **Motion:** A 10-frame turn, thrown by the client's particle emitter (bw_emitter.json).
- **Construction:** 10 pictures of about 132x133 px in bigwin-0.
- **Measured:** bright, vivid, warm, medium contrast, hard-edged · brightness 65% · saturation 85% · contrast 49% · warm 100% / cool 0% · brighter towards: top (3), top-right (2)
- **Palette (measured):** #e09c1b orange 51%, #f8e22f gold 20%, #a04b0b brown 17%, #f9eb68 gold 9%, #c4680f orange 2%

### Big win banners (BIG, MEGA, EPIC, SUPER, MAX WIN)

`bigwin` · skeleton · 124 parts · largest 203×678 · sheet `sheets/bigwin.webp`

- **Role:** The full-screen win celebrations; also the words FREE SPINS, SUPER FREE SPINS, TOTAL WIN and the +5 free spins numbers that game_popups shows with the same pictures.
- **Subject:** A word in heavy capitals over a pot of gold, a rainbow column shooting up from the pot, a ray burst, a large green clover and a rain of gold coins; on screen the word is large and the coins fill the frame (EPIC WIN 649.75 in the played super free spins).
- **Style:** Casino-poster lettering, the same family as the logo; each tier in its own colour.
- **Rendering:** Words with a gradient face, a contrasting outline and a dark extrusion; rainbow, ray fans, flares and particles additive.
- **Colour:** Measured: black #0b0602 37% (ground of additive parts), gold #fde120 9%, red #c91910 8%, orange #ee8d1b 6%, dark red #87110a 4%. Read: BIG WIN green, SUPER WIN gold-blue, MEGA WIN magenta, EPIC WIN and MAX WIN red-orange, FREE SPINS gold on blue or red.
- **Lighting:** Emissive: the rainbow and the flare light the word from behind.
- **Ambience:** Jackpot joy: the rainbow ends in the pot, and the pot spills.
- **Materials:** Enamel letters, gold coins, purple metal pot.
- **Variants:** BigWin, MegaWin, EpicWin, SuperWin in the rig; words for MAX WIN, TOTAL WIN, FREE SPINS, SUPER FREE SPINS; +5 in blue and red (add_num, super_add_num).
- **Motion:** Frames drawn by Spine's own 4.1 runtime (prep/skel.js): BigWin 6.33 s, SuperWin 8 s, MegaWin and EpicWin 11.67 s: a rainbow swirl opens around the word, the column rises from the pot, coins shower (chest_coin 12 frames, coin 6 frames), then it closes. game_popups: AddFreeSpins, Max_Win, TotalWin.
- **Construction:** 124 parts on 162 bones and 103 slots (188 regions, 27 meshes); words about 600x121 px; rainbow_kazan 203x678. Each part is cut twice because the bigwin and game_popups atlases name the same pages.
- **Notes:** The drawn frames are cropped to the light's reach, so the word looks small; the game screens show the banner at full size.
- **Skeleton (from the file):** Spine 4.1.17 · 162 bones · 103 slots · 188 region, 27 mesh · animations: BigWin (6.33 s), EpicWin (11.67 s), MegaWin (11.67 s), SuperWin (8 s)
- **Measured:** mid-tone, vivid, warm, medium contrast, hard-edged · brightness 30% · saturation 70% · contrast 51% · warm 81% / cool 15% · brighter towards: bottom-left (38), top (32), top-left (2)
- **Palette (measured):** #0b0602 black 37%, #fde120 gold 9%, #c91910 red 8%, #ee8d1b orange 6%, #87110a dark red 4%, #fcf8ca light gold 3%

### Free-spins card words and numbers

`popups-0` · atlas · 9 parts · largest 621×114 · sheet `sheets/popups-0.webp`

- **Role:** The title and number of the free-spins start card (15 FREE SPINS, 15 SUPER FREE SPINS) and the +20 or +25 numbers.
- **Subject:** FREE SPINS and SUPER words, and the numbers 15, 20 and 25 in two colourings.
- **Style:** Logo lettering.
- **Rendering:** Gold faces with outline and extrusion.
- **Colour:** Measured: gold #fee01c 23%, red #9c0f0a 15%, red #e22e1a 14%, orange #fb9a1a 9%, blue #2451e3 5%. Read: free spins numbers have a blue outline, super ones a red outline.
- **Lighting:** Top-lit.
- **Materials:** Gold lettering.
- **Variants:** Blue (free spins) and red (super free spins) versions of 15, 20 and 25.
- **Motion:** Still.
- **Construction:** 9 pictures in one sheet, up to 621x114.
- **Measured:** mid-tone, vivid, warm, high contrast, hard-edged, strong highlights · brightness 54% · saturation 80% · contrast 82% · warm 83% / cool 16% · brighter towards: top (9)
- **Palette (measured):** #fee01c gold 23%, #9c0f0a red 15%, #e22e1a red 14%, #fb9a1a orange 9%, #fdf8c3 light gold 7%, #2451e3 blue 5%


## Effects

Frame sequences, glows, particles and transitions.

### Firefly, still

`firefly` · atlas · 1 parts · largest 64×64 · sheet `sheets/firefly.webp`

- **Role:** A particle sprite.
- **Subject:** An orange glowing dot.
- **Rendering:** 64x64 px.
- **Colour:** Measured: orange #d15601 81%, orange #f6aa2c 9%.
- **Lighting:** Emissive.
- **Motion:** Moved by the client.
- **Construction:** One picture.
- **Measured:** mid-tone, vivid, warm, medium contrast, glow or soft effect · brightness 48% · saturation 91% · contrast 39% · warm 100% / cool 0%
- **Palette (measured):** #d15601 orange 81%, #f6aa2c orange 9%, #ddd2bb light orange 7%, #fad082 orange 3%

### Rainbow transition

`fs_transition` · skeleton · 57 parts · largest 360×800 · sheet `sheets/fs_transition.webp`

- **Role:** The change into and out of free spins: a rainbow wave with coins sweeps across the screen (seen on the game screen after the buy).
- **Subject:** A swirling rainbow cloud with clover coins of every colour and gold coins tumbling through it.
- **Style:** Big, bright, celebratory.
- **Rendering:** Additive rainbow blur and ribbons, 10-frame coin turns in five colours.
- **Colour:** Measured: orange #db8a17 25%, gold #f5d931 11%, red #d42408 9%, blue #28337b 6%, green #2db026 5%, magenta #d20cc4 3%.
- **Lighting:** Emissive.
- **Ambience:** Luck sweeps in.
- **Materials:** Light, enamel and gold coins.
- **Variants:** fs_transition and fs_transition_fin (in and out).
- **Motion:** Frames drawn by Spine's own 4.1 runtime (prep/skel.js): 1.9 s each: a rainbow spiral grows into a full-screen wave, coins burst through, and it leaves a trail of coins.
- **Construction:** 57 parts on 217 bones and 249 slots (402 regions, 45 meshes); the rainbow_kazan column 360x800.
- **Skeleton (from the file):** Spine 4.1.17 · 217 bones · 249 slots · 402 region, 45 mesh · animations: fs_transition (1.9 s), fs_transition_fin (1.9 s)
- **Measured:** mid-tone, vivid, warm and cool mixed, high contrast · brightness 50% · saturation 83% · contrast 66% · warm 68% / cool 22% · brighter towards: top (14), right (6), top-right (2)
- **Palette (measured):** #db8a17 orange 25%, #f5d931 gold 11%, #d42408 red 9%, #28337b blue 6%, #2db026 green 5%, #841806 dark red 4%

### Board glow

`glow_board` · skeleton · 15 parts · largest 624×486 · sheet `sheets/glow_board.webp`

- **Role:** The glow around the reel board in its idle and feature states.
- **Subject:** A gold board-shaped glow, blue light rays around it, and lines of sparks and magenta light along the edges.
- **Rendering:** Additive gold fills and strokes in the board's shape, 3-frame ray sequences, particles.
- **Colour:** Measured: black #04020e 70%, gold #fece02 10%, dark blue #160e52 7%, brown #5e2006 5%, red #ff0100 3%.
- **Lighting:** Emissive.
- **Materials:** Light.
- **Variants:** idle_0 to idle_3 with _main and _top layers (four levels, inference: rising excitement).
- **Motion:** Frames drawn by Spine's own 4.1 runtime (prep/skel.js): 2 s each: idle_0_main pulses the gold board glow; idle_0 adds blue rays; idle_2 and idle_3 run magenta and orange sparks round the edges; the _top layers drop thin orange streaks.
- **Construction:** 15 parts on 166 bones and 136 slots.
- **Notes:** The drawn frame shows the filled gold glow, which in the game is laid behind the board.
- **Skeleton (from the file):** Spine 4.1.17 · 166 bones · 136 slots · 136 region · animations: idle_0 (2 s), idle_0_main (2 s), idle_1 (2 s), idle_1_top (2 s), idle_2 (2 s), idle_2_top (2 s), idle_3 (2 s), idle_3_top (2 s)
- **Measured:** dark, vivid, warm and cool mixed, low contrast, hard-edged · brightness 13% · saturation 79% · contrast 15% · warm 44% / cool 54% · brighter towards: bottom (1)
- **Palette (measured):** #04020e black 70%, #fece02 gold 10%, #160e52 dark blue 7%, #5e2006 brown 5%, #ff0100 red 3%

### Butterfly glow burst

`glow_effect_butterflies` · skeleton · 7 parts · largest 419×176 · sheet `sheets/glow_effect_butterflies.webp`

- **Role:** A soft burst of coloured light, with the butterfly sequences (inference).
- **Subject:** A magenta-teal glow.
- **Rendering:** Blurred additive sprites.
- **Colour:** Measured: black #060808 83%, grey #2e3033 15% (white parts tinted in the rig).
- **Lighting:** Emissive.
- **Materials:** Light.
- **Motion:** Frames drawn by Spine's own 4.1 runtime (prep/skel.js): explosion 0.8 s, the glow opens and fades.
- **Construction:** 7 parts on 20 bones and 13 slots; its source path in the binary names "magic_clovers".
- **Skeleton (from the file):** Spine 4.1.17 · 20 bones · 13 slots · 13 region · animations: explosion (0.8 s)
- **Measured:** dark, muted, neutral, low contrast, hard-edged · brightness 6% · saturation 15% · contrast 19% · warm 2% / cool 20% · brighter towards: bottom-right (2), top (2), top-right (1)
- **Palette (measured):** #060808 black 83%, #2e3033 grey 15%

### Table glow

`glow_table` · skeleton · 2 parts · largest 208×195 · sheet `sheets/glow_table.webp`

- **Role:** A dark starry glow (inference: behind the left-hand panel under the BONUS button).
- **Subject:** A deep-indigo rectangle with small blue sparks.
- **Rendering:** Two additive sprites.
- **Colour:** Measured: black #090920 97%.
- **Lighting:** Emissive.
- **Motion:** Frames drawn by Spine's own 4.1 runtime (prep/skel.js): animation 2 s, sparks twinkle.
- **Construction:** 2 parts on 16 bones and 15 slots.
- **Skeleton (from the file):** Spine 4.1.17 · 16 bones · 15 slots · 15 region · animations: animation (2 s)
- **Measured:** dark, vivid, cool, low contrast, hard-edged · brightness 6% · saturation 61% · contrast 8% · warm 0% / cool 100%
- **Palette (measured):** #090920 black 97%

### Yellow particle

`new_part` · atlas · 1 parts · largest 40×38 · sheet `sheets/new_part.webp`

- **Role:** A particle sprite.
- **Subject:** A plain yellow dot.
- **Rendering:** 40x38 px.
- **Colour:** Measured: gold #ffee01 100%.
- **Lighting:** Emissive.
- **Motion:** Moved by the client.
- **Construction:** One picture.
- **Measured:** bright, vivid, warm, low contrast, glow or soft effect, strong highlights · brightness 88% · saturation 100% · contrast 0% · warm 100% / cool 0%
- **Palette (measured):** #ffee01 gold 100%

### Ember

`particle` · atlas · 1 parts · largest 52×41 · sheet `sheets/particle.webp`

- **Role:** A particle sprite.
- **Subject:** A small orange ember.
- **Rendering:** 52x41 px.
- **Colour:** Measured: black #020000 90%, orange #fda213 3%.
- **Lighting:** Emissive.
- **Motion:** Moved by the client.
- **Construction:** One picture.
- **Measured:** dark, saturated, neutral, medium contrast, hard-edged · brightness 4% · saturation 27% · contrast 33% · warm 100% / cool 0%
- **Palette (measured):** #020000 black 90%, #5b0a01 dark red 3%, #fda213 orange 3%, #972103 red 2%, #c54908 orange 2%

### Ember, second

`particle_2` · atlas · 1 parts · largest 52×40 · sheet `sheets/particle_2.webp`

- **Role:** A particle sprite.
- **Subject:** A small orange ember.
- **Rendering:** 52x40 px.
- **Colour:** Measured: black #010000 92%, orange #c7600c 3%.
- **Lighting:** Emissive.
- **Motion:** Moved by the client.
- **Construction:** One picture.
- **Measured:** dark, muted, neutral, medium contrast, hard-edged · brightness 3% · saturation 20% · contrast 31% · warm 100% / cool 0%
- **Palette (measured):** #010000 black 92%, #c7600c orange 3%, #592002 brown 2%

### Soft orange glow

`particle_3` · atlas · 1 parts · largest 160×132 · sheet `sheets/particle_3.webp`

- **Role:** A particle sprite.
- **Subject:** A soft orange blob.
- **Rendering:** 160x132 px.
- **Colour:** Measured: orange #ce4210 100%.
- **Lighting:** Emissive.
- **Motion:** Moved by the client.
- **Construction:** One picture.
- **Measured:** mid-tone, vivid, warm, low contrast, glow or soft effect · brightness 36% · saturation 92% · contrast 0% · warm 100% / cool 0%
- **Palette (measured):** #ce4210 orange 100%

### Gold spark

`particles-0` · atlas · 1 parts · largest 36×36 · sheet `sheets/particles-0.webp`

- **Role:** A particle sprite.
- **Subject:** A small gold spark.
- **Rendering:** 36x36 px.
- **Colour:** Measured: black #160a01 45%, brown #5a2d01 21%, gold #fef113 16%.
- **Lighting:** Emissive.
- **Motion:** Moved by the client.
- **Construction:** One picture in its own sheet.
- **Measured:** mid-tone, vivid, warm, high contrast, glow or soft effect, strong highlights · brightness 29% · saturation 91% · contrast 81% · warm 100% / cool 0%
- **Palette (measured):** #160a01 black 45%, #5a2d01 brown 21%, #fef113 gold 16%, #925100 brown 12%, #cb8104 orange 4%, #f2b713 orange 2%

### Golden butterfly

`butterfly_seq` · atlas · 21 parts · largest 51×56 · sheet `sheets/butterfly_seq.webp`

- **Role:** Butterflies that flutter over the scene (inference from the name and the frames).
- **Subject:** A tiny glowing gold butterfly seen from the side.
- **Rendering:** 21 frames, up to 51x56 px.
- **Colour:** Measured: gold #f8e64e 56%, light gold #faf5ad 40%.
- **Lighting:** Emissive.
- **Ambience:** Fairy-tale magic.
- **Motion:** A 21-frame wing beat.
- **Construction:** 21 pictures.
- **Measured:** bright, saturated, warm, low contrast, strong highlights · brightness 90% · saturation 55% · contrast 14% · warm 100% / cool 0%
- **Palette (measured):** #f8e64e gold 56%, #faf5ad light gold 40%, #fcdf0a gold 4%

### Firefly

`firefly_seq` · atlas · 10 parts · largest 84×66 · sheet `sheets/firefly_seq.webp`

- **Role:** Fireflies over the forest (seen as small gold lights on the backdrop).
- **Subject:** A gold glowing dot that pulses.
- **Rendering:** 10 frames, 84x66 px.
- **Colour:** Measured: gold #f9c509 89%.
- **Lighting:** Emissive.
- **Ambience:** Evening woodland.
- **Motion:** A 10-frame pulse.
- **Construction:** 10 pictures.
- **Measured:** bright, vivid, warm, low contrast, glow or soft effect · brightness 78% · saturation 92% · contrast 18% · warm 100% / cool 0%
- **Palette (measured):** #f9c509 gold 89%, #faea61 gold 8%, #fff8ab light gold 3%

### Reel landing flash

`reel_landing` · skeleton · 23 parts · largest 273×204 · sheet `sheets/reel_landing.webp`

- **Role:** The flash at the foot of a reel when it lands.
- **Subject:** A column of light, hot gold at the bottom fading to magenta, with sparks.
- **Rendering:** Additive column, bottom flare, gold frame and a 20-frame spark sequence.
- **Colour:** Measured: black #060302 79%, brown #4a2613 8%, orange #e16931 3%, red #7c2231 2%.
- **Lighting:** Emissive, from below.
- **Materials:** Light.
- **Variants:** behind and top layers.
- **Motion:** Frames drawn by Spine's own 4.1 runtime (prep/skel.js): 0.67 s: the column flares up and fades; sparks rise.
- **Construction:** 23 parts on 5 bones and 4 slots.
- **Skeleton (from the file):** Spine 4.1.17 · 5 bones · 4 slots · 23 region · animations: behind (0.67 s), top (0.67 s)
- **Measured:** dark, saturated, warm, medium contrast, hard-edged · brightness 9% · saturation 46% · contrast 43% · warm 98% / cool 0% · brighter towards: right (6), left (5), bottom (2)
- **Palette (measured):** #060302 black 79%, #4a2613 brown 8%, #e16931 orange 3%, #7c2231 red 2%

### Total multiplier rainbow

`total_multiplier_vfx` · skeleton · 16 parts · largest 413×201 · sheet `sheets/total_multiplier_vfx.webp`

- **Role:** The rainbow and rays over the total multiplier (top right of the board in free spins), stronger as the multiplier grows.
- **Subject:** A small rainbow dome with yellow rays and sparks.
- **Rendering:** Additive rainbow gradient, ray fans, a ring and particles.
- **Colour:** Measured: black #0b0702 75%, brown #433609 10%, brown #8a5509 3%, orange #f36b03 3%.
- **Lighting:** Emissive.
- **Materials:** Light.
- **Variants:** 22 animations: idle_bonus_d_01 to _05 and idle_bonus_m_01 to _05 (five levels, each with a start), multy_bonus_d and _m, trigger_d and _m (d and m, inference: two placements or layouts).
- **Motion:** Frames drawn by Spine's own 4.1 runtime (prep/skel.js): the idles loop a rainbow that gets larger and gains rays from level 01 to 05; the multy animations pop an orange ring; the triggers flash.
- **Construction:** 16 parts on 86 bones and 66 slots.
- **Skeleton (from the file):** Spine 4.1.17 · 86 bones · 66 slots · 54 region, 12 mesh · animations: idle_bonus_d_01 (2 s), idle_bonus_d_02 (2 s), idle_bonus_d_02_start (0.5 s), idle_bonus_d_03 (2 s), idle_bonus_d_03_start (0.5 s), idle_bonus_d_04 (4 s), idle_bonus_d_04_start (0.5 s), idle_bonus_d_05 (4 s), idle_bonus_d_05_start (0.67 s), idle_bonus_m_01 (2 s), idle_bonus_m_02 (2 s), idle_bonus_m_02_start (0.5 s), idle_bonus_m_03 (2 s), idle_bonus_m_03_start (0.5 s), idle_bonus_m_04 (4 s), idle_bonus_m_04_start (0.5 s), idle_bonus_m_05 (4 s), idle_bonus_m_05_start (0.67 s), multy_bonus_d (1 s), multy_bonus_m (1 s), trigger_d (0.93 s), trigger_m (0.93 s)
- **Measured:** dark, vivid, warm, medium contrast, hard-edged · brightness 12% · saturation 65% · contrast 34% · warm 87% / cool 10% · brighter towards: bottom-left (3), top-left (1), bottom (1)
- **Palette (measured):** #0b0702 black 75%, #433609 brown 10%, #8a5509 brown 3%, #f36b03 orange 3%


## Game interface

Buttons, counters and panels drawn for this game.

### Bet value field

`bet_btn_active` · atlas · 1 parts · largest 304×100 · sheet `sheets/bet_btn_active.webp`

- **Role:** The bet amount field of the feature-buy window.
- **Subject:** A navy pill with a gold rim.
- **Style:** Casual UI.
- **Rendering:** Gradient fill, bevelled rim.
- **Colour:** Measured: dark blue #0c3675 77%, orange #f2bb2e 10%.
- **Lighting:** Top highlight.
- **Materials:** Lacquer and gold.
- **Motion:** Still.
- **Construction:** One 304x100 picture.
- **Measured:** dark, vivid, cool, high contrast, hard-edged · brightness 27% · saturation 86% · contrast 64% · warm 18% / cool 81%
- **Palette (measured):** #0c3675 dark blue 77%, #f2bb2e orange 10%, #9a2a07 red 2%, #fef56c gold 2%

### Button mask

`button_bg` · atlas · 1 parts · largest 568×174 · sheet `sheets/button_bg.webp`

- **Role:** A black shape behind a button group (inference: a mask or shadow).
- **Subject:** A black rounded rectangle with a tab.
- **Rendering:** Flat black.
- **Colour:** Measured: black #000000 100%.
- **Motion:** Still.
- **Construction:** One 568x174 picture.
- **Measured:** dark, muted, neutral, low contrast, hard-edged · brightness 0% · saturation 0% · contrast 0% · warm 0% / cool 0%
- **Palette (measured):** #000000 black 100%

### BONUS button

`buy_feature_button` · skeleton · 66 parts · largest 306×120 · sheet `sheets/buy_feature_button.webp`

- **Role:** The feature-buy button under the mascot (BONUS); PLAY FEATURE is its version for other markets (animation names enabled_en-soc and disabled_en-soc; inference: a jurisdiction label).
- **Subject:** A red plaque with a gold rim and the word in gold-white capitals.
- **Style:** Casino button, the logo's red and gold.
- **Rendering:** Gradient red, bevelled gold rim, a 60-frame light sweep across it.
- **Colour:** Measured: red #78353c 30%, red #be070a 16%, orange #9a764d 12%, black #05020b 11%, orange #f3a729 7%.
- **Lighting:** Top light; a sweep.
- **Materials:** Lacquer and gold.
- **Variants:** BONUS and PLAY FEATURE, enabled and greyed (disabled; seen greyed during spins).
- **Motion:** Frames drawn by Spine's own 4.1 runtime (prep/skel.js): 2 s each state; a highlight sweeps across in the enabled ones.
- **Construction:** 66 parts on 3 bones and 7 slots, 306x120 plates.
- **Skeleton (from the file):** Spine 4.1.17 · 3 bones · 7 slots · 66 region · animations: disabled_bonus (2 s), disabled_en-soc (2 s), enabled_bonus (2 s), enabled_en-soc (2 s)
- **Measured:** mid-tone, vivid, warm, medium contrast, hard-edged · brightness 32% · saturation 70% · contrast 50% · warm 85% / cool 12%
- **Palette (measured):** #78353c red 30%, #be070a red 16%, #9a764d orange 12%, #05020b black 11%, #f3a729 orange 7%, #6f0902 dark red 6%

### Feature-buy window

`buy_feature_popup` · skeleton · 44 parts · largest 681×534 · sheet `sheets/buy_feature_popup.webp`

- **Role:** The window BONUS opens: the leprechaun over a glowing forest panel, two cards (FREE SPINS, multipliers x2 to x1000, BUY BONUS 100.00; SUPER FREE SPINS, multipliers x10 to x1000, BUY BONUS 500.00 at bet 1.00) and a bet selector.
- **Subject:** A gold-framed panel with a yellow-green forest inside, the full-length leprechaun standing in front of it, a red close cross, and blue and red cards with green buy buttons.
- **Style:** Casual casino pop-up, the mascot as host.
- **Rendering:** Painted panel, the character rig in full (same layer names as the mascot), additive light rays and particles; card words are pictures, prices written by the client.
- **Colour:** Measured: gold #f7cf16 30%, orange #d89b07 12%, dark green #183f26 12%, black #0b1a0e 7%, brown #9b850c 7%. Read: gold panel, blue and red cards, green buttons.
- **Lighting:** A sunburst behind the character; warm glow round the frame.
- **Ambience:** A friendly offer.
- **Materials:** Gold frame, painted forest, enamel cards.
- **Variants:** idle_fs_active, idle_sfs_active and their nonactive states (a card lit or not), start_bg, idle_bg, exit_bg.
- **Motion:** Frames drawn by Spine's own 4.1 runtime (prep/skel.js): start_bg 1 s, the window opens; idle_bg 4 s, the leprechaun idles and the light shimmers; idle_fs_active and idle_sfs_active 4 s, the chosen card glows; exit_bg 0.4 s.
- **Construction:** Spine 4.1 JSON rig (not binary, unlike the others): 44 parts on 150 bones and 110 slots (89 regions, 20 meshes). Its atlas is in Spine 4's short form, rewritten for the tools by prep/atlas_long.py. The drawn frame hides the client's black masks and number holders.
- **Notes:** The leprechaun in this window is the mascot rig again, by layer names.
- **Skeleton (from the file):** Spine 4.1.17 · 150 bones · 110 slots · 89 region, 20 mesh · animations: exit_bg (0.4 s), idle_bg (4 s), idle_fs_active (4 s), idle_fs_nonactive (0.07 s), idle_sfs_active (4 s), idle_sfs_nonactive (0.07 s), start_bg (1 s)
- **Measured:** mid-tone, vivid, warm, high contrast · brightness 50% · saturation 85% · contrast 61% · warm 72% / cool 18% · brighter towards: top (4), top-right (2), top-left (2)
- **Palette (measured):** #f7cf16 gold 30%, #d89b07 orange 12%, #183f26 dark green 12%, #0b1a0e black 7%, #9b850c brown 7%, #871305 dark red 4%

### Buy card highlight

`buy_feature_popup_trigger` · skeleton · 21 parts · largest 250×380 · sheet `sheets/buy_feature_popup_trigger.webp`

- **Role:** The glowing frame around a feature-buy card when it is chosen.
- **Subject:** A neon rectangle, cyan for FREE SPINS and red for SUPER FREE SPINS, with sparks.
- **Style:** Neon.
- **Rendering:** Additive frames and a 15-frame spark sequence; a clipping mask.
- **Colour:** Measured: black #050302 72%, brown #513212 9%, red #d71b02 4%, cyan #02dacd 4%.
- **Lighting:** Emissive.
- **Materials:** Light.
- **Variants:** Blue and red.
- **Motion:** Frames drawn by Spine's own 4.1 runtime (prep/skel.js): animation 0.5 s, the frame flashes and sparks rise.
- **Construction:** 21 parts on 13 bones and 13 slots.
- **Skeleton (from the file):** Spine 4.1.17 · 13 bones · 13 slots · 1 clipping, 97 region · animations: animation (0.5 s)
- **Measured:** dark, saturated, warm, medium contrast, hard-edged · brightness 11% · saturation 54% · contrast 42% · warm 84% / cool 16% · brighter towards: bottom (5), bottom-left (4), bottom-right (3)
- **Palette (measured):** #050302 black 72%, #513212 brown 9%, #d71b02 red 4%, #02dacd cyan 4%, #901201 dark red 2%, #027a73 dark cyan 2%

### Tumble example

`collapsing_paytable_s` · atlas · 1 parts · largest 420×280 · sheet `sheets/collapsing_paytable_s.webp`

- **Role:** The rules picture explaining tumbling ("collapsing") wins.
- **Subject:** A 6x5 board of symbols with a cluster.
- **Rendering:** A reduced board.
- **Colour:** Measured: dark blue #0f2579 50%, orange #b7793f 11%.
- **Motion:** Still.
- **Construction:** One 420x280 picture.
- **Notes:** Its name confirms the board tumbles; the game screens show the board emptying and refilling.
- **Measured:** mid-tone, vivid, warm and cool mixed, medium contrast, hard-edged · brightness 29% · saturation 75% · contrast 59% · warm 27% / cool 68% · brighter towards: bottom-left (1)
- **Palette (measured):** #0f2579 dark blue 50%, #b7793f orange 11%, #742871 magenta 5%, #2c2f43 dark blue 5%, #d9b833 gold 3%, #0d66de blue 3%

### Minus button

`decrease_btn_active` · atlas · 1 parts · largest 99×99 · sheet `sheets/decrease_btn_active.webp`

- **Role:** Lowers the bet in the feature-buy window.
- **Subject:** A green disc with a white minus in a gold ring.
- **Style:** Casual UI.
- **Rendering:** Gradient, bevelled ring.
- **Colour:** Measured: dark green #0c6d01 32%, gold #fae413 23%, green #10ae01 12%.
- **Lighting:** Top highlight.
- **Motion:** Still.
- **Construction:** One 99x99 picture.
- **Measured:** mid-tone, vivid, warm and cool mixed, high contrast, hard-edged, strong highlights · brightness 54% · saturation 90% · contrast 72% · warm 52% / cool 24% · brighter towards: top-left (1)
- **Palette (measured):** #0c6d01 dark green 32%, #fae413 gold 23%, #10ae01 green 12%, #983603 brown 11%, #f3b426 orange 8%, #e8efe7 light green 4%

### Minus button, greyed

`decrease_btn_inactive` · atlas · 1 parts · largest 99×99 · sheet `sheets/decrease_btn_inactive.webp`

- **Role:** The minus button when the bet cannot go lower.
- **Subject:** The same disc, dull.
- **Rendering:** Desaturated copy.
- **Colour:** Measured: dark green #2b5432 46%, orange #a78753 35%.
- **Motion:** Still.
- **Construction:** One 99x99 picture.
- **Measured:** mid-tone, saturated, warm and cool mixed, medium contrast, hard-edged · brightness 39% · saturation 50% · contrast 45% · warm 53% / cool 24% · brighter towards: top (1)
- **Palette (measured):** #2b5432 dark green 46%, #a78753 orange 35%, #6b3828 dark red 13%, #c0b7cc light purple 4%

### Plus button

`increase_btn_active` · atlas · 1 parts · largest 99×99 · sheet `sheets/increase_btn_active.webp`

- **Role:** Raises the bet in the feature-buy window.
- **Subject:** A green disc with a white plus in a gold ring.
- **Style:** Casual UI.
- **Rendering:** Gradient, bevelled ring.
- **Colour:** Measured: dark green #0c6d02 30%, gold #fae413 23%, green #11ae02 11%.
- **Lighting:** Top highlight.
- **Motion:** Still.
- **Construction:** One 99x99 picture.
- **Measured:** mid-tone, vivid, warm and cool mixed, high contrast, hard-edged, strong highlights · brightness 56% · saturation 86% · contrast 72% · warm 54% / cool 23% · brighter towards: top (1)
- **Palette (measured):** #0c6d02 dark green 30%, #fae413 gold 23%, #983603 brown 11%, #11ae02 green 11%, #f3b426 orange 8%, #e8f0e7 light green 8%

### Plus button, greyed

`increase_btn_inactive` · atlas · 1 parts · largest 99×99 · sheet `sheets/increase_btn_inactive.webp`

- **Role:** The plus button when the bet cannot go higher.
- **Subject:** The same disc, dull.
- **Rendering:** Desaturated copy.
- **Colour:** Measured: dark green #2c5131 43%, orange #a88753 35%.
- **Motion:** Still.
- **Construction:** One 99x99 picture.
- **Measured:** mid-tone, saturated, warm and cool mixed, medium contrast, hard-edged · brightness 41% · saturation 48% · contrast 54% · warm 56% / cool 22%
- **Palette (measured):** #2c5131 dark green 43%, #a88753 orange 35%, #6f3828 dark red 12%, #c1b7cb light purple 8%, #6c7c75 grey 2%

### Paytable pictures

`paytable-0` · atlas · 6 parts · largest 394×278 · sheet `sheets/paytable-0.webp`

- **Role:** The pictures inside the rules pages: free-spins board examples, the buy-bonus window, the multiplier coins.
- **Subject:** Miniature boards and windows.
- **Style:** Screenshots of the game's own art.
- **Rendering:** Reduced copies.
- **Colour:** Measured: dark blue #112a7b 24%, gold #eeba11 14%, orange #b28b15 8%.
- **Variants:** fs_paytable_3 and _4, buy_bonus_paytable 1 to 3, multiplier_symbol_paytable.
- **Motion:** Still.
- **Construction:** 6 pictures, up to 394x278.
- **Notes:** The rules panel stayed empty in the played session, so these were not seen in place.
- **Measured:** mid-tone, vivid, warm and cool mixed, high contrast, hard-edged · brightness 41% · saturation 81% · contrast 62% · warm 57% / cool 38% · brighter towards: top-right (2), top (1)
- **Palette (measured):** #112a7b dark blue 24%, #eeba11 gold 14%, #b28b15 orange 8%, #e1670b orange 7%, #3a3f11 brown 7%, #875b12 brown 5%


## Typography

Embedded fonts and lettering.

### Win numbers

`bitmapFont` · atlas · 1 parts · largest 512×512 · sheet `sheets/bitmapFont.webp`

- **Role:** The numerals of win amounts and banners (EPIC WIN 649.75).
- **Subject:** Digits 0 to 9, x, comma and point.
- **Style:** Heavy, rounded casino numerals matching the logo.
- **Rendering:** Gold-to-orange gradient face, dark-red outline and extrusion, a white highlight on top.
- **Colour:** Measured: gold #fde11b 28%, dark red #730706 23%, orange #f9991a 20%, red #aa150e 10%.
- **Lighting:** Top-lit.
- **Materials:** Gold.
- **Motion:** Still.
- **Construction:** One 512x512 font page with its .xml.
- **Measured:** mid-tone, vivid, warm, high contrast, strong highlights · brightness 55% · saturation 84% · contrast 86% · warm 100% / cool 0%
- **Palette (measured):** #fde11b gold 28%, #730706 dark red 23%, #f9991a orange 20%, #aa150e red 10%, #fcf69e light gold 6%, #c16929 orange 5%

### Free-spins numerals

`numbers_freespin` · atlas · 1 parts · largest 256×256 · sheet `sheets/numbers_freespin.webp`

- **Role:** The numbers of the free-spins counter and total multiplier (x115 on the screens, inference).
- **Subject:** Digits, x, comma and point.
- **Style:** As the win numbers, smaller.
- **Rendering:** As the win numbers.
- **Colour:** Measured: dark red #790d06 27%, gold #fde025 26%, orange #f6991f 19%.
- **Lighting:** Top-lit.
- **Materials:** Gold.
- **Motion:** Still.
- **Construction:** One 256x256 font page.
- **Measured:** mid-tone, vivid, warm, high contrast, strong highlights · brightness 55% · saturation 82% · contrast 86% · warm 100% / cool 0%
- **Palette (measured):** #790d06 dark red 27%, #fde025 gold 26%, #f6991f orange 19%, #fef49e light gold 7%, #ab3913 brown 6%


## Provider interface (shared)

The provider's common controls, lobby and promotion art, the same in all its games. Not this game's art direction.

- `textures`: 48 parts

## Typography

Typefaces embedded in the bundles (specimen: `sheets/_fonts.webp`): Gilroy-Regular (?); My Font (Regular); Roboto (Bold).

## How this was made, and its limits

- The demo was opened in a browser at 1280×720 and every art file it loaded was kept (capture.mjs). No session key was stored.
- The files were read as the images the game loaded, split where a sprite sheet description was found (extract.py): 1074 components cut from 80 textures, upright and unscaled.
- The art is at the size this client shipped it. Atlases carry a resize percentage (many are 50 to 69% of the source art), so the studio's working files are larger than what is here.
- Only the layout this viewport loaded was captured. A phone in portrait may load other backgrounds and sizes.
- Skeleton pictures are frames of the skeleton's own animations, drawn from the shipped parts (render_spine.py): bones, constraints, mesh deformation, clipping, colour and draw order are applied. Path constraints and two-colour tint are not, so a few effects can sit slightly off.
- Measures (palette, brightness, saturation, contrast, warm and cool, where the light sits) come from the pixels with fixed thresholds (measure.py), so two runs can be compared. Style, mood and technique are a reading by eye.
- The real game screens come from play of the same demo (the Game-GDDs capture of the same day, where one exists); they are the reference for how a character or a scene looks, and the skeleton frames are the reference for what it is built from.
- The blueprint of the whole package, piece by piece, is Art-package.md and art-package.json in the run folder.
- This is a competitor's art, kept for study inside the studio. It is a reference for direction and production method, not material to reuse.
