# More Magic Apple: art report

3oaks · run `2026-11-29-0808-3oaks-more-magic-apple` · captured 2026-11-29

Source: the provider's free-play demo, https://betman-demo.head.3oaks.com/betman-demo/game/?game=more_magic_apple&ts=123&token=…&wl=demo

**Extracted:** 646 named components from 40 textures in 40 atlases; 24 Spine skeletons; 27 frame sequences (278 frames); 4 fonts. Grouped into 40 units of art.

What is **measured** is computed from the pixels by `measure.py`. What is **read** is the analyst's reading of the sheets, with inference marked.

## Art direction (read)

Snow White as a cash-apple slot: a painted storybook forest by day, a starlit castle by night for free spins, a cast of film-poster portraits on a 5x4 board, and glossy red and gold apples that carry the money into a Hold-and-Win bonus with wooden booster planks and four jackpots.

**Style.** Two styles side by side, as 3 Oaks (formerly Booongo) uses them: semi-realistic painted portraits of the fairy-tale cast (princess, prince, Evil Queen, huntsman, dwarf) and photo-real fruit, set in a soft animated-film forest; around them a casual casino layer of bouncy bevelled gold-rimmed lettering, carved wooden panels and bright additive effects.

**Rendering.** Digital painting throughout: soft-shaded faces on coloured tile fields, glossy apples with a hot top-left highlight, loose atmospheric backdrops (1560x2144 portrait paintings cropped to landscape). Wood is painted grain with lit edges; every glow, flash, fire and spark is a separate additive layer (most rigs blend additively), and reel motion is shown by pre-blurred copies of each symbol.

**Colour.** Measured over the game's own art: mid-tone (brightness 34%) and vivid (saturation 77%), cool 61% against warm 26%; dark blue #221754 24%, blue #1f35b7 19%, dark green #10371a 9%, blue #326cf0 4% (the night backdrops and board backs weigh heavily). Read: a green-turquoise day and a blue-violet night as the two worlds, with red apples, gold rims and lettering, and colour-coded wood (red, green, violet, blue) for boosters and jackpots.

**Lighting.** Top light through the canopy by day, moonlight and a glowing sky behind the castle by night; symbols and letters take a top or top-left key light (measured light directions over the parts: top 47, top-left 29, bottom 7); effects are emissive.

**Ambience.** Gentle fairy-tale magic: a calm sunny glade, a dreamlike castle at night, a tempting apple as the prize; wins burst in gold and leaves rather than fire and thunder.

**Shape language.** Round and organic: tree crowns, apples, the oval mirror wild, the scalloped castle shield; rectangles only for the wooden board, planks and panels.

**Materials.** Apple skin, polished gold (wild frame, lettering, coins), carved and painted wood (board frame, booster planks, jackpot signs, respin bar), velvet-dark board backs, foliage and stars; light itself as gold and green sparks.

**Typography and lettering.** Drawn display lettering: the More MAGIC APPLE logo in a red-gold script over blue and red bevelled capitals; BIG, SUPER, MEGA and EPIC WIN in tier colours; FREE SPINS and BONUS GAME in red and gold; three bitmap numeral fonts in gold with red or brown rims. Running text uses four shipped faces: Calibri, Roboto Bold and the game runner's Gilroy Regular and Bold (the Bold file names itself "My Font" inside, read from the font sheet).

**Motion.** All 24 rigs are Spine 3.7.94 JSON, drawn here with the project's own renderer: the wild's water swirls in a 4 s loop, the scatter breathes and bursts, the bonus apple glows and turns gold, the apple behind the logo ripens over ten levels, the jackpot signs sparkle and flash, the respin bar fills and drains, and big-win banners climb tier by tier over 9 to 25 s. Transitions are a blue cloud roll into free spins and a gold leaf-blaze into the Bonus Game.

**Variants and themes.** Day forest for the base game, the same forest at night for the Bonus Game and a castle-on-the-hill night for free spins; three board backs (navy, indigo, violet); wild in plain, x2, x3 and x5; bonus apple in red and gold; jackpot panels in desktop and mobile layouts; four big-win tiers.

**How it is built.** 37 symbol pictures on one TexturePacker sheet (each in a still and a blurred version), 24 Spine 3.7.94 rigs with their own atlases, full-screen JPG backdrops, three bitmap fonts; 40 textures and 646 named sprites as counted, of which 50 are second cuts of the big-win page (bigwin.atlas and game_popups.atlas both name it): 596 distinct sprites.

**Consistency.** High within the game: one gold-rim lettering style, one wood material for every panel, one apple treatment from the symbol to the logo meter to the coin. The two styles (realistic portraits, casual UI) are held apart by their frames, which is what keeps it coherent.

**What to take from it.** (1) A known story makes the cast instantly readable: five portrait symbols of one tale, each on its own coloured field, read at a glance without labels. (2) One prize object carries the whole game: the apple is a symbol, a cash carrier, a jackpot token, the logo's meter and the coin; our themes should pick one such object and use it everywhere. (3) Mode changes by time of day, not new places: the base forest repainted at night becomes the bonus backdrop; a cheap, strong way to mark a feature. (4) Colour-coded wood for mechanics (red multiplier, green plus, violet GOLD, four jackpot colours) teaches the feature through colour before the player reads a word. (5) A visible charge meter behind the logo (the ripening apple, ten levels) gives the base game a sense of building toward the bonus. (6) Blurred copies of each symbol for spinning reels are a simple, reusable production trick for AI-made symbol sets. (7) Keep effects additive and separate from painted art, as here, so generated art can stay clean and effects can be swapped per theme.

## Colour, measured

The game's own art (provider interface left out): mid-tone, vivid, warm and cool mixed, medium contrast, hard-edged · brightness 34% · saturation 77% · contrast 50% · warm 26% / cool 61% · brighter towards: top (47), top-left (29), bottom (7)

Palette: #221754 dark blue 24%, #1f35b7 blue 19%, #10371a dark green 9%, #326cf0 blue 4%

| Art component | Units | Brightness | Saturation | Contrast | Warm / cool | Leading colours |
| --- | --- | --- | --- | --- | --- | --- |
| Backgrounds and environment | 3 | 28% | 78% | 53% | 2% / 88% | #1d185d dark blue 26%, #1e33b2 blue 25%, #0e3c1d dark green 13% |
| Reel board | 5 | 32% | 73% | 35% | 35% / 42% | #251544 dark purple 42%, #53c530 green 14%, #550c48 dark magenta 8% |
| Symbols | 8 | 49% | 69% | 50% | 63% / 30% | #fcdb09 gold 11%, #b00b11 red 8%, #6c692c brown 7% |
| Logo and title | 2 | 50% | 77% | 65% | 88% / 8% | #af0804 red 26%, #f8d120 gold 14%, #f11610 red 10% |
| Win celebrations and banners | 4 | 42% | 71% | 55% | 73% / 9% | #541b0a dark red 19%, #a25d0f brown 13%, #7a7679 grey 11% |
| Effects | 11 | 55% | 85% | 25% | 63% / 31% | #fec907 gold 40%, #2423ae blue 26%, #fb7207 orange 14% |
| Game interface | 3 | 39% | 75% | 66% | 74% / 19% | #8e2416 red 21%, #341731 dark magenta 20%, #f4d012 gold 9% |
| Typography | 3 | 49% | 89% | 87% | 100% / 0% | #680602 dark red 38%, #f9c20f gold 23%, #fef124 gold 10% |
| Provider interface (shared) | 1 | 79% | 29% | 15% | 33% / 0% | #ffffff light orange 62%, #ed6604 orange 20%, #0b0907 black 8% |

## Backgrounds and environment

Full-screen scenes and the animated layers that sit on them.

### The same forest at night (Bonus Game backdrop)

`back_bonus_game` · atlas · 1 parts · largest 1560×2144 · sheet `sheets/back_bonus_game.webp`

- **Role:** The backdrop of the Bonus Game (seen behind the apple board).
- **Subject:** The base forest repainted in moonlight: the same trees, glade and stones in deep blues and violets.
- **Style:** As the base backdrop.
- **Rendering:** A recolour of the base painting (inference from identical shapes).
- **Colour:** Measured: dark blue #1d175a 66%, blue #1447b0 20%, blue #1c69dd 10%, cyan #1eb1f5 2%; cool 100%.
- **Lighting:** Moonlight from above, dark ground.
- **Ambience:** Hushed, nocturnal magic.
- **Materials:** As the base backdrop.
- **Variants:** Night variant of background.
- **Motion:** Still.
- **Construction:** One 1560x2144 px picture.
- **Measured:** dark, vivid, cool, medium contrast, hard-edged · brightness 18% · saturation 83% · contrast 38% · warm 0% / cool 100% · brighter towards: top (1)
- **Palette (measured):** #1d175a dark blue 66%, #1447b0 blue 20%, #1c69dd blue 10%, #1eb1f5 cyan 2%

### Castle on the hill at night (Free Spins backdrop)

`back_freespins` · atlas · 1 parts · largest 1560×2144 · sheet `sheets/back_freespins.webp`

- **Role:** The backdrop of free spins (seen on the screens).
- **Subject:** A starry night sky over a steep rock topped by a castle, a second castle at its foot, a winding path, clouds rolling over the lower half.
- **Style:** Painted fairy-tale vista, silhouette-led.
- **Rendering:** Soft painting, the castle as a dark silhouette against a bright glowing sky, haze and cloud banks.
- **Colour:** Measured: blue #212aae 64%, blue #3563ed 21%, cyan #4ec9f9 6%, blue #1b42e0 4%; cool 100%.
- **Lighting:** Backlit by a glowing sky behind the rock.
- **Ambience:** Dreamlike, the journey's goal.
- **Materials:** Rock, stars, cloud.
- **Variants:** One picture.
- **Motion:** Still; fs_transition_cloud rolls blue clouds over it in the transition.
- **Construction:** One 1560x2144 px picture.
- **Notes:** The only scene that shows the castle the scatter stands for.
- **Measured:** mid-tone, vivid, cool, medium contrast, hard-edged · brightness 28% · saturation 80% · contrast 55% · warm 0% / cool 100% · brighter towards: top (1)
- **Palette (measured):** #212aae blue 64%, #3563ed blue 21%, #4ec9f9 cyan 6%, #1b42e0 blue 4%

### Enchanted forest by day (base game backdrop)

`background` · atlas · 1 parts · largest 1560×2144 · sheet `sheets/background.webp`

- **Role:** The backdrop of the base game and the start card.
- **Subject:** A forest clearing: two huge gnarled trees with heavy round green crowns frame a pale blue-green glade; light shafts fall from above, purple bellflowers, mushrooms and mossy stones in the grass.
- **Style:** Painted animated-film landscape, soft and rounded, low detail in the middle so the board reads.
- **Rendering:** Digital painting with soft brushwork, hazy light shafts and a darker foreground.
- **Colour:** Measured: dark green #0f3b1e 40%, dark green #147047 18%, cyan #67c8eb 6%, cyan #07bfdc 6%, brown #4e3728 6%; cool 63% against warm 7%. Read: green and turquoise with violet flower accents.
- **Lighting:** Top light through the canopy, a bright misty centre.
- **Ambience:** Calm, magical daytime woodland.
- **Materials:** Bark, foliage, grass, moss, flowers.
- **Variants:** One picture; night versions are back_bonus_game and back_freespins.
- **Motion:** Still; fireflies seen moving on the screens are drawn by the client (inference).
- **Construction:** One 1560x2144 px portrait picture, cropped to landscape on the 1280x720 screen (seen).
- **Measured:** mid-tone, vivid, warm and cool mixed, high contrast, hard-edged · brightness 37% · saturation 72% · contrast 66% · warm 6% / cool 63% · brighter towards: top (1)
- **Palette (measured):** #0f3b1e dark green 40%, #147047 dark green 18%, #67c8eb cyan 6%, #07bfdc cyan 6%, #4e3728 brown 6%, #2f9d85 cyan 6%


## Reel board

The frame, the reel backing, dividers, win lines and what holds the symbols.

### Bonus board cells

`bonus-0` · atlas · 2 parts · largest 150×124 · sheet `sheets/bonus-0.webp`

- **Role:** The empty cells of the Bonus Game board: the main field and the top booster row.
- **Subject:** Two dark tiles: plum-violet for the field, crimson for the top row, each with a faint apple shape pressed into it.
- **Style:** Plain backing tiles.
- **Rendering:** Dark gradient with an embossed shape.
- **Colour:** Measured: dark magenta #3d072a 100%.
- **Lighting:** None.
- **Ambience:** Quiet backing for the apples.
- **Materials:** Velvet or felt (inference).
- **Variants:** Main field and top row.
- **Motion:** Still.
- **Construction:** Two pictures, 150x124 and 150x92 px.
- **Measured:** dark, vivid, warm and cool mixed, low contrast, hard-edged · brightness 8% · saturation 85% · contrast 3% · warm 51% / cool 30%
- **Palette (measured):** #3d072a dark magenta 100%

### Reel frames and board backs

`frame-0` · atlas · 11 parts · largest 797×633 · sheet `sheets/frame-0.webp`

- **Role:** The board of each mode: base, free spins and Bonus Game frames, the board backs and dividers, and the jackpot panel picture.
- **Subject:** A wooden board frame with a carved top bar (bonus), plain wood frames (base, free spins), three board backs (deep navy, violet, indigo) with vertical stripes, thin dividers, and the GRAND/MAJOR/MINOR/MINI panels as one picture and as a mobile strip.
- **Style:** Rustic wood carpentry around a dark velvety board.
- **Rendering:** Painted wood with highlighted edges; board backs as soft dark gradients with reel stripes.
- **Colour:** Measured: dark purple #231647 68%, dark magenta #540c4a 14%, dark red #4b170e 6%.
- **Lighting:** Flat, even.
- **Ambience:** Homely, a woodland cabin look (inference).
- **Materials:** Wood, dark cloth.
- **Variants:** Three modes: base (navy), free spins (indigo), bonus (violet board with a red top row).
- **Motion:** Still.
- **Construction:** One sheet of 11 pictures; frames 797x536 and 797x633 px.
- **Measured:** dark, vivid, warm and cool mixed, low contrast, hard-edged · brightness 15% · saturation 76% · contrast 17% · warm 33% / cool 53% · brighter towards: left (2), bottom-left (1), top (1)
- **Palette (measured):** #231647 dark purple 68%, #540c4a dark magenta 14%, #4b170e dark red 6%

### Start-card bonus board

`frame_startscreen` · atlas · 1 parts · largest 798×632 · sheet `sheets/frame_startscreen.webp`

- **Role:** The picture of the Bonus Game on the start card (seen on the start screen).
- **Subject:** The bonus board filled: +10, X2, GOLD, X5, +20 planks on top; red apples with values 5 to 45, a gold apple 5 and a basket 220 below.
- **Style:** A finished illustration made from the game's own parts.
- **Rendering:** Composite painting, values in the game's gold numerals.
- **Colour:** Measured: dark magenta #321131 34%, red #a30c0d 17%, orange #ac5920 7%, red #f11917 6%.
- **Lighting:** As the symbols.
- **Ambience:** A promise of the feature.
- **Materials:** Wood, fruit, wicker.
- **Variants:** One.
- **Motion:** Still.
- **Construction:** One 798x632 px picture.
- **Measured:** mid-tone, vivid, warm, high contrast, hard-edged · brightness 30% · saturation 76% · contrast 73% · warm 80% / cool 4%
- **Palette (measured):** #321131 dark magenta 34%, #a30c0d red 17%, #ac5920 orange 7%, #6a5326 brown 7%, #f11917 red 6%, #f44741 red 5%

### Respin counter

`respins_frame_level` · skeleton · 38 parts · largest 420×106 · sheet `sheets/respins_frame_level.webp`

- **Role:** The three-step respin counter under the Bonus Game board (seen: 3, 2, 1 lit green, reset to 3 when an apple lands).
- **Subject:** A wooden bar with three cells that light lime green and show white numerals 1, 2, 3.
- **Style:** Casual game UI in wood and jelly-green.
- **Rendering:** Painted wood; glossy green fill with a moving shine (level_fx, 31 frames); a red cursor marks the change.
- **Colour:** Measured: green #53c530 55%, light green #cae9bf 17%, green #388d16 13%.
- **Lighting:** Top light on the glossy fill.
- **Ambience:** Tension of a countdown.
- **Materials:** Wood, green jelly or glass.
- **Variants:** Four idle levels (0 to 3).
- **Motion:** 0.5 s steps between levels (0_3, 1_0, 2_1, 3_2 …) fill or drain cells left to right; idles 1.0 s shimmer.
- **Construction:** Spine 3.7.94 rig, 6 bones, 9 slots, 38 regions and a clipping mask.
- **Skeleton (from the file):** Spine 3.7.94 · 6 bones · 9 slots · 38 region, 1 clipping · animations: 0_3 (0.5 s), 1_0 (0.5 s), 1_3 (0.5 s), 2_1 (0.5 s), 2_3 (0.5 s), 3_2 (0.5 s), idle_0 (0.0 s), idle_1 (1.0 s), idle_2 (1.0 s), idle_3 (1.0 s)
- **Measured:** bright, vivid, warm and cool mixed, medium contrast, hard-edged · brightness 64% · saturation 65% · contrast 47% · warm 4% / cool 48% · brighter towards: top (1)
- **Palette (measured):** #53c530 green 55%, #cae9bf light green 17%, #388d16 green 13%, #97d783 green 7%, #1c3603 black 4%

### Win plaque

`win_frame` · skeleton · 13 parts · largest 732×288 · sheet `sheets/win_frame.webp`

- **Role:** The bar that shows a bonus total under the board (seen: 6.50 after the Bonus Game).
- **Subject:** A wooden bar with a dark green inside that lights bright green, with a white-gold flash at its centre.
- **Style:** Casual game UI.
- **Rendering:** Painted wood; additive flashes, a light line and gold particles.
- **Colour:** Measured: orange #fa9254 30%, black #192e00 25% (the empty fill), green #02ff32 6%.
- **Lighting:** A burst of light from the middle.
- **Ambience:** A reward moment.
- **Materials:** Wood, light.
- **Variants:** static, frame_in, frame_out, explosion.
- **Motion:** frame_in 0.73 s grows it, explosion 0.83 s flashes and lights it, frame_out 0.5 s fades.
- **Construction:** Spine 3.7.94 rig, 11 bones, 15 slots, a clipping mask; the value box (placeholder) is hidden in the frame.
- **Skeleton (from the file):** Spine 3.7.94 · 11 bones · 15 slots · 14 region, 1 clipping · animations: explosion (0.83 s), frame_in (0.73 s), frame_out (0.5 s), static (0 s)
- **Measured:** mid-tone, vivid, warm and cool mixed, medium contrast · brightness 52% · saturation 77% · contrast 30% · warm 65% / cool 18% · brighter towards: top (4), top-left (1)
- **Palette (measured):** #fa9254 orange 30%, #192e00 black 25%, #fed38c light orange 9%, #7c370b brown 6%, #fff7e9 light orange 6%, #02ff32 green 6%


## Symbols

Every reel symbol: its still picture and its animated skeleton.

### Bonus apple

`el_bonus` · skeleton · 44 parts · largest 250×250 · sheet `sheets/el_bonus.webp`

- **Role:** The bonus symbol: six or more start the Bonus Game, where apples carry cash values (paytable, screens).
- **Subject:** A glossy red apple with a brown stalk and a soft yellow halo; in the gold skin a golden apple.
- **Style:** Photo-real painted fruit, the one plain natural object on the board.
- **Rendering:** Soft painted shading with a strong white highlight top-left and speckles; separate shine, glow arcs and sparkles as additive layers.
- **Colour:** Measured: light gold #fffffd 29%, gold #ffe80b 19%, orange #f87004 10%, red #9e0505 10%, red #ec1312 6%. Read: deep red apple, gold halo.
- **Lighting:** Top-left key light on the skin; the halo glows.
- **Ambience:** Tempting, the poisoned-apple motif turned into a prize (inference).
- **Materials:** Apple skin, light.
- **Variants:** Two skins, red and gold (BONUS GOLD, which collects jackpots); drawn here in red.
- **Motion:** idle 1.0 s (glow arcs circle the apple), adding 0.53 s (the apple flashes white when a value is added), transform 1.5 s (red to gold), collected.
- **Construction:** Spine 3.7.94 rig, 13 bones, 39 slots, skins red and gold; the value is written by the client into a slot named placeholder (hidden here).
- **Notes:** Values on the apple (0.50, 1.00 and up) are the client's bitmap numerals, numbers_bonus.
- **Skeleton (from the file):** Spine 3.7.94 · 13 bones · 39 slots · 70 region · animations: adding (0.53 s), collected (0.0 s), idle (1.0 s), transform (1.5 s)
- **Measured:** bright, vivid, warm, medium contrast, strong highlights · brightness 70% · saturation 64% · contrast 36% · warm 100% / cool 0% · brighter towards: top (14), top-left (7), bottom (4)
- **Palette (measured):** #fffffd light gold 29%, #ffe80b gold 19%, #f87004 orange 10%, #9e0505 red 10%, #f0b71e orange 9%, #ec1312 red 6%

### Multiplier booster plank (red)

`el_bonus_multiplier` · skeleton · 1 parts · largest 150×92 · sheet `sheets/el_bonus_multiplier.webp`

- **Role:** A top-row booster of the Bonus Game: reveals a multiplier (x2 to x10) for the apples below it (paytable; screen shows X3 applied).
- **Subject:** A red wooden plank with a darker red border.
- **Style:** Hand-painted game-board plank.
- **Rendering:** Flat painted wood grain, bevelled border.
- **Colour:** Measured: red #9a091e 86%, red #dc282d 7%, dark red #540018 6%.
- **Lighting:** Even top light.
- **Ambience:** Rustic, carpentry of the forest.
- **Materials:** Painted wood.
- **Variants:** Active and collected states (same picture).
- **Motion:** No movement of its own; its flash is el_bonus_multiplier_vfx.
- **Construction:** Spine 3.7.94 rig of one bone and one region, 150x92 px; the value is written over it by the client.
- **Skeleton (from the file):** Spine 3.7.94 · 1 bones · 1 slots · 1 region · animations: active (0.0 s), collected (0 s)
- **Measured:** dark, vivid, warm, low contrast, hard-edged · brightness 17% · saturation 94% · contrast 22% · warm 100% / cool 0% · brighter towards: top (1)
- **Palette (measured):** #9a091e red 86%, #dc282d red 7%, #540018 dark red 6%

### Plus booster plank (green)

`el_bonus_plus` · skeleton · 1 parts · largest 150×92 · sheet `sheets/el_bonus_plus.webp`

- **Role:** A top-row booster: reveals +2 to +10 and adds it to every apple below (paytable).
- **Subject:** A moss-green wooden plank with a border.
- **Style:** Hand-painted plank, as the red one.
- **Rendering:** Painted wood grain.
- **Colour:** Measured: brown #5d6627 80%, dark green #2b340e 12%, yellow #989f4c 6%. Read: olive green.
- **Lighting:** Even top light.
- **Ambience:** Rustic.
- **Materials:** Painted wood.
- **Variants:** Active and collected (same picture).
- **Motion:** None of its own; el_bonus_plus_vfx flashes it.
- **Construction:** Spine 3.7.94 rig, one region 150x92 px.
- **Skeleton (from the file):** Spine 3.7.94 · 1 bones · 1 slots · 1 region · animations: active (0.0 s), collected (0.0 s)
- **Measured:** mid-tone, vivid, warm and cool mixed, medium contrast, hard-edged · brightness 37% · saturation 63% · contrast 39% · warm 57% / cool 22% · brighter towards: top (1)
- **Palette (measured):** #5d6627 brown 80%, #2b340e dark green 12%, #989f4c yellow 6%, #bcbf60 yellow 2%

### GOLD booster plank (purple)

`el_bonus_transform` · skeleton · 17 parts · largest 150×92 · sheet `sheets/el_bonus_transform.webp`

- **Role:** A top-row booster: turns one apple below into a BONUS GOLD apple (paytable; screen shows GOLD on the top row).
- **Subject:** A violet wooden plank with GOLD in yellow-gold display letters.
- **Style:** Hand-painted plank with casino lettering.
- **Rendering:** Painted wood; the word bevelled gold with a dark outline; light sweeps cross it.
- **Colour:** Measured: gold #ffe300 70% (the sweeps), dark purple #53256e 20%, dark purple #1f0a36 4%.
- **Lighting:** A gold light sweep passes left to right.
- **Ambience:** Precious, special.
- **Materials:** Painted wood, gold lettering.
- **Variants:** Active and collected.
- **Motion:** active 0.77 s: a gold sweep crosses the plank (sweep_l and sweep_r sequences of 7 frames).
- **Construction:** Spine 3.7.94 rig, 4 bones, 9 slots, 33 regions.
- **Skeleton (from the file):** Spine 3.7.94 · 4 bones · 9 slots · 33 region · animations: active (0.77 s), collected (0.0 s)
- **Measured:** bright, vivid, warm, low contrast, glow or soft effect · brightness 67% · saturation 90% · contrast 13% · warm 75% / cool 24% · brighter towards: top (1)
- **Palette (measured):** #ffe300 gold 70%, #53256e dark purple 20%, #1f0a36 dark purple 4%

### Castle scatter

`el_scatter` · skeleton · 53 parts · largest 150×200 · sheet `sheets/el_scatter.webp`

- **Role:** The scatter: three or more trigger 10 free spins, three in free spins add 5 (paytable).
- **Subject:** A white fairy-tale castle with red conical roofs on a green hill against a blue sky, in a gold shield-shaped frame with a scalloped top.
- **Style:** Storybook architecture, Disney-like castle silhouette (inference).
- **Rendering:** Built from cut layers (castle towers, trees, stones, sky backing, frame halves) so each can move; small glows and star sprites on the roofs.
- **Colour:** Measured: black #0f150a 25% (sprite ground), dark green #334822 14%, blue #6e7ffd 11%, green #5d7c3d 8%, gold #f9db07 6%. Read: red roofs and white walls against blue sky and gold frame.
- **Lighting:** Lit from the front; roof windows glow on trigger.
- **Ambience:** Fairy-tale promise: the castle as the destination.
- **Materials:** White stone, red tiles, grass, a gold frame.
- **Variants:** Idle, anticipation and trigger states.
- **Motion:** idle 0.97 s (a gentle breathe), anticipation_loop 1.0 s (the frame flashes gold), trigger 1.0 s (the castle grows and lights, stars burst); strips seen.
- **Construction:** Spine 3.7.94 rig, 30 bones, 41 slots, 61 regions and one clipping mask; three frame sequences for roof glow and shine.
- **Notes:** Three `roof1_glow` frames are black squares on the sheet: additive light pictures drawn on black, which the game adds over the art (inference from the blend).
- **Skeleton (from the file):** Spine 3.7.94 · 30 bones · 41 slots · 61 region, 1 clipping · animations: anticipation_loop (1.0 s), idle (0.97 s), trigger (1.0 s)
- **Measured:** mid-tone, saturated, warm and cool mixed, medium contrast · brightness 40% · saturation 53% · contrast 33% · warm 35% / cool 37% · brighter towards: bottom (2), bottom-left (1)
- **Palette (measured):** #0f150a black 25%, #334822 dark green 14%, #6e7ffd blue 11%, #5d7c3d green 8%, #fcf3ee light orange 6%, #f9db07 gold 6%

### WILD medallion

`el_wild` · skeleton · 9 parts · largest 182×142 · sheet `sheets/el_wild.webp`

- **Role:** The wild symbol on all reels; in free spins it becomes a multiplier wild (paytable and the free-spins card: "WILD turns into x2 WILD!").
- **Subject:** An oval mirror of swirling blue water in an ornate gold rococo frame, with WILD in blue capital letters across it.
- **Style:** Ornamental fairy-tale jewellery: a magic mirror (inference from the shape and the Snow White theme).
- **Rendering:** Painted gold scrollwork with a hot top highlight; the blue centre is a soft swirl texture; a separate inner glow and three frame-glow frames sit on top.
- **Colour:** Measured: gold #f7ce08 28%, blue #1baafa 14%, brown #8c4a04 11%, cyan #0fe3fa 9%; warm 55% against cool 45%. Read: gold against ice blue, the strongest contrast pair on the board.
- **Lighting:** The gold frame lit from the upper left; the water glows from inside.
- **Ambience:** Enchanted and precious.
- **Materials:** Polished gold, blue water or glass.
- **Variants:** One look; the multiplier versions are el_wild_multiplier.
- **Motion:** One 4.0 s loop: the water swirls slowly and a glint and stars travel round the frame (motion strip).
- **Construction:** Spine 3.7.94 rig, 20 bones, 22 slots, all region attachments, additive glows; parts: magic centre, frame, WILD word, inner glow, three frame-glow frames, a star.
- **Skeleton (from the file):** Spine 3.7.94 · 20 bones · 22 slots · 22 region · animations: animation (4.0 s)
- **Measured:** mid-tone, vivid, warm and cool mixed, high contrast · brightness 60% · saturation 88% · contrast 61% · warm 55% / cool 45% · brighter towards: bottom-right (1), top-left (1)
- **Palette (measured):** #f7ce08 gold 28%, #1baafa blue 14%, #8c4a04 brown 11%, #0fe3fa cyan 9%, #c9860a orange 6%, #67f3fd cyan 6%

### Multiplier wild (x2, x3, x5)

`el_wild_multiplier` · skeleton · 13 parts · largest 220×230 · sheet `sheets/el_wild_multiplier.webp`

- **Role:** The free-spins wild with its multiplier (screens show x2 wilds on the free-spins board).
- **Subject:** The same gold-framed water mirror as the wild, with a big blue x2, x3 or x5 in place of the word.
- **Style:** Same as the WILD medallion.
- **Rendering:** Same painted gold and swirl; the numerals are bevelled blue display figures with a white top light.
- **Colour:** Measured: gold #f7cf0a 24%, blue #15aafb 11%, cyan #0be3fc 10%, blue #0751e2 10%, brown #8c4b05 9%.
- **Lighting:** As the wild.
- **Ambience:** Enchanted, with a promise of more.
- **Materials:** Gold and blue glass.
- **Variants:** Four skins: x (no figure), x2, x3 and x5; drawn here with x2.
- **Motion:** The same 4.0 s swirl loop as the wild.
- **Construction:** Spine 3.7.94 rig, 19 bones, 23 slots, skins per value; a 220x230 x part beside the 150x124 figures.
- **Notes:** The paytable gives 5 scatters WILD x5, 4 WILD x3, 3 WILD x2 for the free spins (read from the screen).
- **Skeleton (from the file):** Spine 3.7.94 · 19 bones · 23 slots · 29 region · animations: animation (4.0 s)
- **Measured:** mid-tone, vivid, warm and cool mixed, high contrast · brightness 58% · saturation 87% · contrast 67% · warm 51% / cool 49% · brighter towards: bottom-right (1), top-left (1)
- **Palette (measured):** #f7cf0a gold 24%, #15aafb blue 11%, #0be3fc cyan 10%, #0751e2 blue 10%, #8c4b05 brown 9%, #6bf2fd cyan 4%

### Symbol set (still and motion-blur pictures)

`symbols-0` · atlas · 37 parts · largest 150×211 · sheet `sheets/symbols-0.webp`

- **Role:** Every reel symbol of the 5x4, 25-line board, each as a still picture and a vertically blurred copy shown while the reels turn (seen on the screens).
- **Subject:** Six portrait high symbols from the Snow White tale: the dark-haired princess on a red-and-blue frame, the blond prince on green, the crowned Evil Queen on violet, a bearded huntsman in a feathered hat on teal and a white-bearded dwarf on slate blue; four card letters A (gold), K (red), Q (green), J (blue); the red bonus apple, the gold bonus apple, a basket of apples (the collect symbol), the castle scatter and the WILD medallion with x2, x3 and x5 versions.
- **Style:** Semi-realistic painted portraits in the manner of a fairy-tale film poster, faces close to camera; chunky bevelled card letters; glossy realistic fruit.
- **Rendering:** Painted digital portraits with soft skin shading and saturated backgrounds; letters with a bright top bevel and dark outline; the move copies are the same pictures smeared vertically.
- **Colour:** Measured over the set: brown #676328 11%, orange #c87a0f 11%, red #b20c11 10%, dark blue #2b3455 8%, purple #653676 3%; warm 61% against cool 33%. Read: each portrait tile has its own colour field (red-blue, green, violet, teal, slate) so the five are told apart at a glance.
- **Lighting:** Soft front light on the faces with a cooler rim; measured light directions top-left 6, top 6, right 2.
- **Ambience:** Storybook drama: a beautiful heroine, a stern queen and good-natured helpers.
- **Materials:** Skin, hair, velvet and fur collars, a gold crown, leather and feathers; polished gold for letters' outlines, glossy fruit skin, woven wicker for the basket.
- **Variants:** Each symbol in two states, `_static` and `_move` (blurred); the wild in four values (plain, x2, x3, x5); bonus apple in red and gold.
- **Motion:** Still here; the blur copies stand in for motion while reels spin. The wild, scatter and bonus apple have their own rigs (el_wild, el_scatter, el_bonus).
- **Construction:** One TexturePacker sheet of 37 pictures: tiles 150x124 to 150x175 px, letters 74 to 102 px wide.
- **Notes:** The princess, prince, queen, huntsman and dwarf are read as Snow White's cast from the pictures and the paytable order (inference); the paytable pays princess and wild alike (5x 12.50 at bet 1.00, read from the screen).
- **Measured:** mid-tone, vivid, warm and cool mixed, medium contrast · brightness 44% · saturation 68% · contrast 59% · warm 61% / cool 33% · brighter towards: top-left (6), top (6), right (2)
- **Palette (measured):** #676328 brown 11%, #c87a0f orange 11%, #b20c11 red 10%, #2b3455 dark blue 8%, #1c1513 black 4%, #653676 purple 3%


## Logo and title

The game's own wordmark.

### Ripening apple meter (behind the logo)

`bonus_accum` · skeleton · 40 parts · largest 250×250 · sheet `sheets/bonus_accum.webp`

- **Role:** The apple behind the logo that ripens from green to red as bonus apples are collected (inference from its ten idle levels and the screens, where it changes colour).
- **Subject:** A large apple, green at the top and red at the bottom; ten states show the red rising until it is fully red and glowing.
- **Style:** Photo-real painted fruit, as the bonus apple.
- **Rendering:** Painted apple with a yellow-green rim glow; the red fill is a separate layer revealed by level.
- **Colour:** Measured: red #ae0703 29%, gold #fbd01e 13%, red #f25644 12%, red #f11710 11%, dark green #367811 4%.
- **Lighting:** Top-left key light; rim glow.
- **Ambience:** Growing anticipation.
- **Materials:** Apple skin.
- **Variants:** Ten levels, bonus_accum_idle_0 to 9.
- **Motion:** Each level loops 1.27 s with a pulsing glow (strips).
- **Construction:** Spine 3.7.94 rig, 15 bones, 40 slots, 68 regions; a 10-frame ripening sequence and a 24-frame glow.
- **Notes:** Classed with the logo because it sits behind it on every screen.
- **Skeleton (from the file):** Spine 3.7.94 · 15 bones · 40 slots · 68 region · animations: bonus_accum_idle_0 (1.27 s), bonus_accum_idle_1 (1.27 s), bonus_accum_idle_2 (1.27 s), bonus_accum_idle_3 (1.27 s), bonus_accum_idle_4 (1.27 s), bonus_accum_idle_5 (1.27 s), bonus_accum_idle_6 (1.27 s), bonus_accum_idle_7 (1.27 s), bonus_accum_idle_8 (1.27 s), bonus_accum_idle_9 (1.27 s)
- **Measured:** mid-tone, vivid, warm, high contrast, strong highlights · brightness 49% · saturation 78% · contrast 60% · warm 89% / cool 5% · brighter towards: top-left (12)
- **Palette (measured):** #ae0703 red 29%, #fbd01e gold 13%, #f25644 red 12%, #f11710 red 11%, #fefefa light gold 9%, #367811 dark green 4%

### More Magic Apple logo

`logo-0` · atlas · 3 parts · largest 324×138 · sheet `sheets/logo-0.webp`

- **Role:** The title, top left in the base game and on the start card.
- **Subject:** "More" in a red-and-gold script above MAGIC (blue) and APPLE (red) in bouncy bevelled capitals with gold outlines.
- **Style:** Casual casino title lettering, playful and uneven.
- **Rendering:** Bevelled letters with gold rims and highlight dots.
- **Colour:** Measured: red #d70d0c 18%, gold #f3d21f 14%, light gold #f8f19b 12%, blue #0b3de4 10%.
- **Lighting:** Top light on the bevels.
- **Ambience:** Cheerful.
- **Materials:** Gold, glossy enamel.
- **Variants:** Start screen (324x138), mobile (288x122) and in-game (250x104) sizes.
- **Motion:** Still; the apple behind it is bonus_accum.
- **Construction:** Three pictures on one sheet.
- **Measured:** mid-tone, vivid, warm, high contrast, strong highlights · brightness 54% · saturation 76% · contrast 80% · warm 83% / cool 17%
- **Palette (measured):** #d70d0c red 18%, #f3d21f gold 14%, #f8f19b light gold 12%, #0b3de4 blue 10%, #f3e45b gold 10%, #dab442 gold 7%


## Win celebrations and banners

Big-win tiers, feature intro and outro banners, prize bursts.

### Big-win banners (BIG, SUPER, MEGA, EPIC WIN)

`bigwin` · skeleton · 100 parts · largest 556×301 · sheet `sheets/bigwin.webp`

- **Role:** The big-win presentation in four tiers that climb one into the next; game_popups uses the same pages for BONUS WIN, TOTAL WIN, FREE SPINS, GRAND JACKPOT and x2 (not seen in play).
- **Subject:** Bouncy capital words in tier colours, BIG WIN green, SUPER WIN blue, MEGA WIN pink-violet, EPIC WIN orange, each over a burst of rays in the same colour, with two lens flares, a soft dark halo and gold specks.
- **Style:** Casual casino celebration lettering.
- **Rendering:** Bevelled letters with gold outlines and gradient fills; rays, rings, flares and particles as additive layers; each word has a shine pass (`_gradient_up`, `_gradient_dn`).
- **Colour:** Measured: grey #7a7679 18% (halo), dark red #7e0d03 11%, magenta #ab57aa 6%, magenta #6c316c 5%, red #bc0b07 3%. Read: one hue per tier (green, cyan-blue, pink-violet, orange) on a dark halo.
- **Lighting:** Emissive: flares left and right of the word and a glow from behind it.
- **Ambience:** Festive, escalating.
- **Materials:** Gold lettering, light.
- **Variants:** Four tiers; popup words for bonus win, total win, free spins, grand jackpot.
- **Motion:** BigWin 9.33 s, SuperWin 14.67 s, MegaWin 20.03 s, EpicWin 25.03 s: each starts as a small orange burst and steps through the lower tiers before its own (strips).
- **Construction:** Spine 3.7.94 rig, 61 bones, 65 slots; the page also holds game_popups' parts, so every part is cut twice (two atlases name it). The value box is hidden in the frame.
- **Notes:** No big win was reached in play; the frames here are drawn from the rig.
- **Skeleton (from the file):** Spine 3.7.94 · 61 bones · 65 slots · 65 region · animations: BigWin (9.33 s), EpicWin (25.03 s), MegaWin (20.03 s), SuperWin (14.67 s)
- **Measured:** mid-tone, vivid, warm and cool mixed, medium contrast · brightness 44% · saturation 68% · contrast 58% · warm 65% / cool 12%
- **Palette (measured):** #7a7679 grey 18%, #7e0d03 dark red 11%, #ab57aa magenta 6%, #060201 black 5%, #6c316c magenta 5%, #bc0b07 red 3%

### Gold apple coin

`coins` · atlas · 10 parts · largest 150×150 · sheet `sheets/coins.webp`

- **Role:** A spinning coin (inference: the coin shower of wins; not seen in play).
- **Subject:** A gold coin stamped with an apple, turning edge-on and back.
- **Style:** Casual casino prop.
- **Rendering:** Painted gold with a hot highlight.
- **Colour:** Measured: gold #f6d331 52%, orange #ac6419 25%, light gold #f8f1a0 12%.
- **Lighting:** Top light (measured top 5).
- **Ambience:** Rich.
- **Materials:** Gold.
- **Variants:** One coin.
- **Motion:** A 10-frame turn sequence.
- **Construction:** 10 frames of 150x150 px or smaller.
- **Measured:** bright, vivid, warm, medium contrast, strong highlights · brightness 71% · saturation 75% · contrast 45% · warm 100% / cool 0% · brighter towards: top (5)
- **Palette (measured):** #f6d331 gold 52%, #ac6419 orange 25%, #f8f1a0 light gold 12%, #dd9826 orange 4%, #763e10 brown 3%

### Win value burst

`label_win_vfx` · skeleton · 4 parts · largest 556×301 · sheet `sheets/label_win_vfx.webp`

- **Role:** The burst of light behind a win value written on the board (seen behind 0.50 and 8.50).
- **Subject:** A horizontal orange-gold starburst with a dark smoky ring and gold specks.
- **Style:** Painted VFX.
- **Rendering:** Additive rays over a dark smoke layer.
- **Colour:** Measured: brown #9c5b07 47%, black #010000 28%, orange #ea8909 12%.
- **Lighting:** Emissive from the centre.
- **Ambience:** Celebratory, small.
- **Materials:** Light, smoke.
- **Variants:** small_win and medium_win.
- **Motion:** Both 1.17 s: the burst flares and contracts (strips).
- **Construction:** Spine 3.7.94 rig, 22 bones, 17 slots; the value box is hidden.
- **Skeleton (from the file):** Spine 3.7.94 · 22 bones · 17 slots · 17 region · animations: medium_win (1.17 s), small_win (1.17 s)
- **Measured:** mid-tone, vivid, warm, medium contrast, glow or soft effect · brightness 30% · saturation 69% · contrast 28% · warm 73% / cool 0%
- **Palette (measured):** #9c5b07 brown 47%, #010000 black 28%, #ea8909 orange 12%, #4c2c02 brown 6%, #cc7c2a orange 6%

### Popup cards and words

`popups-0` · atlas · 8 parts · largest 540×242 · sheet `sheets/popups-0.webp`

- **Role:** The free-spins and bonus cards (seen: 10 FREE SPINS card) and their parts.
- **Subject:** A dark wooden board, BONUS GAME and FREE SPINS in red-and-gold capitals, a big X2, a 10, GRAND, an arrow and a small picture of the apple board.
- **Style:** Casual casino lettering on rustic wood.
- **Rendering:** Bevelled letters with gold rims; painted wood board.
- **Colour:** Measured: brown #521d0a 54%, red #9d0703 11%, gold #f8e45e 8%, orange #f0b615 6%.
- **Lighting:** Top light (measured top 5).
- **Ambience:** Announcing.
- **Materials:** Wood, gold lettering.
- **Variants:** Free spins and Bonus Game titles.
- **Motion:** Still pictures; the card fades in (seen).
- **Construction:** One sheet of 8 pictures, the board 540x242 px.
- **Measured:** mid-tone, vivid, warm, medium contrast, hard-edged · brightness 30% · saturation 85% · contrast 52% · warm 100% / cool 0% · brighter towards: top (5)
- **Palette (measured):** #521d0a brown 54%, #9d0703 red 11%, #9d551e brown 8%, #f8e45e gold 8%, #f0b615 orange 6%, #cc8d21 orange 4%


## Effects

Frame sequences, glows, particles and transitions.

### Reel anticipation frame

`anticipation` · skeleton · 5 parts · largest 166×512 · sheet `sheets/anticipation.webp`

- **Role:** The fiery frame around a reel still spinning when two scatters have landed (seen).
- **Subject:** A tall rectangle of burning orange fire with dark-and-white particle columns and a violet wave.
- **Style:** Painted fire VFX.
- **Rendering:** Additive flame texture on a frame shape.
- **Colour:** Measured: black #111011 36% (ground), orange #ffb900 21%, orange #fc7607 18%.
- **Lighting:** Emissive.
- **Ambience:** Tension.
- **Materials:** Fire.
- **Variants:** One.
- **Motion:** animation 0.67 s loop: the flames flicker round the frame.
- **Construction:** Spine 3.7.94 rig, 18 bones, 15 slots.
- **Skeleton (from the file):** Spine 3.7.94 · 18 bones · 15 slots · 15 region · animations: animation (0.67 s)
- **Measured:** mid-tone, saturated, warm, medium contrast, glow or soft effect · brightness 40% · saturation 45% · contrast 51% · warm 78% / cool 8% · brighter towards: right (1)
- **Palette (measured):** #111011 black 36%, #ffb900 orange 21%, #fc7607 orange 18%, #433c46 grey 7%, #ededed white 5%, #757575 grey 4%

### Bonus Game transition burst

`bn_fs_transition` · skeleton · 12 parts · largest 1560×2144 · sheet `sheets/bn_fs_transition.webp`

- **Role:** The full-screen burst that starts the Bonus Game (seen: gold light with leaves).
- **Subject:** A blaze of gold-white light, rays and a ring of sparks, with an apple at the centre and green leaves flying out.
- **Style:** Painted VFX with a nature touch.
- **Rendering:** Additive light layers and leaf sprites; full-screen 1560x2144 layers.
- **Colour:** Measured: gold #ffc401 86%, orange #ff8100 6%, light gold #fffffc 5%.
- **Lighting:** Emissive white centre.
- **Ambience:** A burst of magic.
- **Materials:** Light, leaves.
- **Variants:** One.
- **Motion:** animation 1.97 s: the screen fills gold, flares white, then leaves scatter as it clears.
- **Construction:** Spine 3.7.94 rig, 51 bones, 58 slots, 49 regions and 9 paths.
- **Skeleton (from the file):** Spine 3.7.94 · 51 bones · 58 slots · 49 region, 9 path · animations: animation (1.97 s)
- **Measured:** bright, vivid, warm, low contrast, glow or soft effect · brightness 76% · saturation 93% · contrast 12% · warm 95% / cool 0%
- **Palette (measured):** #ffc401 gold 86%, #ff8100 orange 6%, #fffffc light gold 5%, #ffed50 gold 2%

### Ripening apple burst

`bonus_accum_vfx` · skeleton · 13 parts · largest 400×400 · sheet `sheets/bonus_accum_vfx.webp`

- **Role:** The burst on the apple behind the logo as apples are counted and when the bonus triggers (inference from collect and trigger).
- **Subject:** A green ring of sparks inside an orange ring, falling leaves, red salute specks and a white flash.
- **Style:** Painted VFX.
- **Rendering:** Many additive particle layers (231 bones).
- **Colour:** Measured: orange #e07306 28%, gold #fff601 22%, green #12d607 21%, red #ff0a1a 7%.
- **Lighting:** Emissive.
- **Ambience:** Magic charging.
- **Materials:** Light, leaves.
- **Variants:** collect and trigger.
- **Motion:** collect 0.83 s (a flash with red crescents), trigger 1.33 s (orange then green rings expand, leaves fall).
- **Construction:** Spine 3.7.94 rig, 231 bones, 189 slots.
- **Skeleton (from the file):** Spine 3.7.94 · 231 bones · 189 slots · 189 region · animations: collect (0.83 s), trigger (1.33 s)
- **Measured:** bright, vivid, warm and cool mixed, low contrast, glow or soft effect, strong highlights · brightness 66% · saturation 86% · contrast 23% · warm 66% / cool 12%
- **Palette (measured):** #e07306 orange 28%, #fff601 gold 22%, #12d607 green 21%, #ffffff light gold 10%, #ff0a1a red 7%, #ffae0a orange 3%

### Bonus apple burst and swirl

`el_bonus_explosion` · skeleton · 24 parts · largest 257×217 · sheet `sheets/el_bonus_explosion.webp`

- **Role:** The burst when an apple is collected or turned gold (inference from animation names).
- **Subject:** Fiery orange swirls, a gold ring, sparks and green leaves; a sun-like flash with red crescents.
- **Style:** Painted VFX with leaves as the theme's mark.
- **Rendering:** Additive tornado sequence (15 frames), flashes and particles, leaf sprites.
- **Colour:** Measured: orange #ff9519 61%, gold #fef012 20%, red #ff470b 10%.
- **Lighting:** Emissive.
- **Ambience:** Magic, lively.
- **Materials:** Fire, light, leaves.
- **Variants:** animation, animation_transform, animation_without_leave.
- **Motion:** animation 1.0 s (leaves), animation_transform 1.5 s (swirl and gold ring), animation_without_leave 0.83 s (flash and crescents).
- **Construction:** Spine 3.7.94 rig, 73 bones, 73 slots, 99 regions and 3 paths; drawn with the default skin.
- **Skeleton (from the file):** Spine 3.7.94 · 73 bones · 73 slots · 99 region, 3 path · animations: animation (1.0 s), animation_transform (1.5 s), animation_without_leave (0.83 s)
- **Measured:** bright, vivid, warm, medium contrast, glow or soft effect, strong highlights · brightness 66% · saturation 90% · contrast 31% · warm 99% / cool 0%
- **Palette (measured):** #ff9519 orange 61%, #fef012 gold 20%, #ff470b red 10%, #ff0f02 red 3%, #fad648 gold 3%

### Multiplier plank flash

`el_bonus_multiplier_vfx` · skeleton · 15 parts · largest 263×154 · sheet `sheets/el_bonus_multiplier_vfx.webp`

- **Role:** The flash when the red multiplier plank reveals (inference).
- **Subject:** A gold starburst over a plank with six gold leaves around it.
- **Style:** VFX.
- **Rendering:** Additive rays (9 frames), shine, frames, leaves.
- **Colour:** Measured: gold #fdc60d 58%, orange #f47804 18%, red #ff2f00 12%.
- **Lighting:** Emissive.
- **Ambience:** Reward.
- **Materials:** Light, gold leaves.
- **Variants:** One.
- **Motion:** animation 0.87 s.
- **Construction:** Spine 3.7.94 rig, 19 bones, 21 slots.
- **Skeleton (from the file):** Spine 3.7.94 · 19 bones · 21 slots · 37 region · animations: animation (0.87 s)
- **Measured:** bright, vivid, warm, medium contrast, glow or soft effect · brightness 67% · saturation 92% · contrast 40% · warm 99% / cool 0% · brighter towards: top (1)
- **Palette (measured):** #fdc60d gold 58%, #f47804 orange 18%, #ff2f00 red 12%, #fcfbcf light gold 2%, #fde64f gold 2%

### Plus plank flash

`el_bonus_plus_vfx` · skeleton · 14 parts · largest 263×154 · sheet `sheets/el_bonus_plus_vfx.webp`

- **Role:** The flash when the green plus plank reveals (inference).
- **Subject:** A green starburst over the plank with gold leaves.
- **Style:** VFX.
- **Rendering:** Additive rays and shine.
- **Colour:** Measured: green #72ed2a 21%, dark green #576b2c 16%, green #baf687 14%.
- **Lighting:** Emissive.
- **Ambience:** Reward.
- **Materials:** Light, gold leaves.
- **Variants:** One.
- **Motion:** animation 0.93 s.
- **Construction:** Spine 3.7.94 rig, 17 bones, 20 slots.
- **Skeleton (from the file):** Spine 3.7.94 · 17 bones · 20 slots · 36 region · animations: animation (0.93 s)
- **Measured:** bright, vivid, warm and cool mixed, medium contrast, glow or soft effect, strong highlights · brightness 67% · saturation 60% · contrast 36% · warm 16% / cool 42% · brighter towards: top (1)
- **Palette (measured):** #72ed2a green 21%, #576b2c dark green 16%, #baf687 green 14%, #effec3 light green 11%, #82b435 green 10%, #185311 dark green 8%

### GOLD plank flash

`el_bonus_transform_vfx` · skeleton · 12 parts · largest 263×154 · sheet `sheets/el_bonus_transform_vfx.webp`

- **Role:** The flash when the GOLD plank turns an apple gold (inference).
- **Subject:** A gold burst with a star and a gold leaf.
- **Style:** VFX.
- **Rendering:** Additive rays and particles.
- **Colour:** Measured: gold #ffc80d 67%, orange #ff7200 16%, red #ff2f00 14%.
- **Lighting:** Emissive.
- **Ambience:** Precious.
- **Materials:** Light.
- **Variants:** One.
- **Motion:** animation 0.67 s.
- **Construction:** Spine 3.7.94 rig, 19 bones, 25 slots, 6 paths.
- **Skeleton (from the file):** Spine 3.7.94 · 19 bones · 25 slots · 35 region, 6 path · animations: animation (0.67 s)
- **Measured:** bright, vivid, warm, medium contrast, glow or soft effect · brightness 68% · saturation 96% · contrast 40% · warm 100% / cool 0%
- **Palette (measured):** #ffc80d gold 67%, #ff7200 orange 16%, #ff2f00 red 14%, #fdf041 gold 2%

### Bonus apple glow arcs

`el_bonus_vfx` · skeleton · 25 parts · largest 70×70 · sheet `sheets/el_bonus_vfx.webp`

- **Role:** Orange glow arcs that circle a bonus apple (inference from its 25 arcs and the bonus apple's idle).
- **Subject:** Thin orange arcs of light.
- **Style:** VFX.
- **Rendering:** 25-frame sequence, additive.
- **Colour:** Measured: orange #ff8700 99%.
- **Lighting:** Emissive.
- **Materials:** Light.
- **Variants:** Skins red and gold; drawn with red.
- **Motion:** animation 1.0 s: the arcs turn round the apple.
- **Construction:** Spine 3.7.94 rig, 3 bones, one slot, 50 regions.
- **Skeleton (from the file):** Spine 3.7.94 · 3 bones · 1 slots · 50 region · animations: animation (1.0 s)
- **Measured:** mid-tone, vivid, warm, low contrast, glow or soft effect · brightness 59% · saturation 100% · contrast 5% · warm 100% / cool 0%
- **Palette (measured):** #ff8700 orange 99%

### Free-spins cloud transition

`fs_transition_cloud` · skeleton · 1 parts · largest 851×561 · sheet `sheets/fs_transition_cloud.webp`

- **Role:** Blue clouds that roll over the screen into free spins (seen).
- **Subject:** Deep blue billowing clouds.
- **Style:** Painted VFX.
- **Rendering:** One soft cloud picture repeated and moved.
- **Colour:** Measured: blue #2423ae 100%.
- **Lighting:** None.
- **Ambience:** Night falls.
- **Materials:** Cloud.
- **Variants:** One.
- **Motion:** animation 3.73 s: two banks close in from the sides and drift apart (strips).
- **Construction:** Spine 3.7.94 rig, 11 bones, 12 slots, one 851x561 cloud.
- **Skeleton (from the file):** Spine 3.7.94 · 11 bones · 12 slots · 10 region · animations: animation (3.73 s)
- **Measured:** dark, vivid, cool, low contrast · brightness 18% · saturation 82% · contrast 10% · warm 0% / cool 100% · brighter towards: bottom-left (1)
- **Palette (measured):** #2423ae blue 100%

### Orange spark

`particle_1` · atlas · 1 parts · largest 24×22 · sheet `sheets/particle_1.webp`

- **Role:** A particle for the client's emitters (inference).
- **Subject:** A small orange glowing dot.
- **Style:** VFX particle.
- **Rendering:** Soft round glow.
- **Colour:** Measured: orange #ff760c 73%.
- **Lighting:** Emissive.
- **Materials:** Light.
- **Variants:** One.
- **Motion:** None of its own.
- **Construction:** One 24x22 px picture.
- **Measured:** mid-tone, vivid, warm, medium contrast, glow or soft effect · brightness 61% · saturation 82% · contrast 39% · warm 100% / cool 0%
- **Palette (measured):** #ff760c orange 73%, #ff9e55 orange 11%, #ffc296 light orange 9%, #ffe8d8 light orange 7%

### Winning symbol frame

`win_symbol_frame` · skeleton · 13 parts · largest 206×174 · sheet `sheets/win_symbol_frame.webp`

- **Role:** The gold frame round each symbol in a win (seen on the 0.50 line win).
- **Subject:** A square of crackling gold-orange fire.
- **Style:** Painted VFX.
- **Rendering:** 13-frame flicker sequence, additive.
- **Colour:** Measured: orange #ff7100 50%, gold #ffef01 42%.
- **Lighting:** Emissive.
- **Ambience:** Hot, celebratory.
- **Materials:** Fire light.
- **Variants:** One.
- **Motion:** animation 0.43 s: the edge flickers (13 frames).
- **Construction:** Spine 3.7.94 rig of 2 bones and one slot.
- **Skeleton (from the file):** Spine 3.7.94 · 2 bones · 1 slots · 13 region · animations: animation (0.43 s)
- **Measured:** bright, vivid, warm, medium contrast, glow or soft effect, strong highlights · brightness 69% · saturation 100% · contrast 39% · warm 100% / cool 0%
- **Palette (measured):** #ff7100 orange 50%, #ffef01 gold 42%, #ffb001 orange 8%


## Game interface

Buttons, counters and panels drawn for this game.

### Jackpot panels (GRAND, MAJOR, MINOR, MINI)

`grand_panel` · skeleton · 39 parts · largest 850×220 · sheet `sheets/grand_panel.webp`

- **Role:** The four jackpot panels at the left in desktop (d_) and in a row on mobile (m_); they light when a jackpot is won (paytable: 5, 4, 3 or 2 gold apples).
- **Subject:** Wooden signs, red GRAND, violet MAJOR, blue MINOR, green MINI, each with "N x" a gold apple and the name in matching capitals.
- **Style:** Casual casino UI in carved wood.
- **Rendering:** Painted wood panels; the words are bevelled display letters; additive gold glows and particles for trigger and collect.
- **Colour:** Measured: red #822f1a 27%, gold #f0d505 10%, blue #233578 10%, dark magenta #511a4f 10%, dark green #335018 7%.
- **Lighting:** A gold flash crosses a panel when it fires.
- **Ambience:** Rich and clear: four colour-coded prizes.
- **Materials:** Wood, gold.
- **Variants:** Four tiers, desktop and mobile.
- **Motion:** 24 animations: per tier and layout idle 2.67 s (sparkles), trigger 1.0 s and collect 1.0 s (gold flash).
- **Construction:** Spine 3.7.94 rig, 89 bones, 113 slots; values written by the client.
- **Notes:** Screens show GRAND 5,000.00, MAJOR 100.00, MINOR 50.00, MINI 20.00 at bet 1.00.
- **Skeleton (from the file):** Spine 3.7.94 · 89 bones · 113 slots · 125 region · animations: d_grand_collect (1.0 s), d_grand_idle (2.67 s), d_grand_trigger (1.0 s), d_major_collect (1.0 s), d_major_idle (2.67 s), d_major_trigger (1.0 s), d_mini_collect (1.03 s), d_mini_idle (2.67 s), d_mini_trigger (1.0 s), d_minor_collect (1.0 s), d_minor_idle (2.67 s), d_minor_trigger (1.0 s), m_grand_collect (1.0 s), m_grand_idle (2.67 s), m_grand_trigger (1.0 s), m_major_collect (1.0 s), m_major_idle (2.67 s), m_major_trigger (1.0 s), m_mini_collect (1.0 s), m_mini_idle (2.67 s), m_mini_trigger (1.0 s), m_minor_collect (1.0 s), m_minor_idle (2.67 s), m_minor_trigger (1.0 s)
- **Measured:** mid-tone, vivid, warm, medium contrast · brightness 38% · saturation 72% · contrast 37% · warm 74% / cool 18%
- **Palette (measured):** #822f1a red 27%, #f0d505 gold 10%, #233578 blue 10%, #511a4f dark magenta 10%, #4c1b10 dark red 9%, #335018 dark green 7%

### Start-card jackpot list

`jackpot_startscreen` · atlas · 1 parts · largest 360×260 · sheet `sheets/jackpot_startscreen.webp`

- **Role:** The jackpot legend on the start card.
- **Subject:** 5 x GRAND, 4 x MAJOR, 3 x MINOR, 2 x MINI with a gold apple, in the tier colours.
- **Style:** Casual casino lettering.
- **Rendering:** Bevelled display letters.
- **Colour:** Measured: orange #d98f15 22%, brown #9e460a 16%, gold #f5dc5b 15%, blue #0442d2 4%.
- **Lighting:** Top light.
- **Ambience:** Promising.
- **Materials:** Gold lettering.
- **Variants:** One.
- **Motion:** Still.
- **Construction:** One 360x260 px picture.
- **Measured:** mid-tone, vivid, warm, high contrast, hard-edged · brightness 50% · saturation 81% · contrast 80% · warm 79% / cool 14%
- **Palette (measured):** #d98f15 orange 22%, #9e460a brown 16%, #f5dc5b gold 15%, #eec626 gold 6%, #0442d2 blue 4%, #0e5002 dark green 4%

### Paytable pictures

`paytable-0` · atlas · 12 parts · largest 331×294 · sheet `sheets/paytable-0.webp`

- **Role:** The illustrations of the rules pages (seen on pages 3 to 9).
- **Subject:** The free-spins board with x2 wilds, the bonus board, 6+ apples, the collect basket taking values, the GOLD, plus and multiplier planks, the X2 full-board bonus and the gold apple with the jackpot list.
- **Style:** Miniatures of the game's own art.
- **Rendering:** Composites of the game sprites.
- **Colour:** Measured: dark purple #2b1534 22%, red #a10c0f 14%, orange #f3b716 9%.
- **Lighting:** As the game.
- **Ambience:** Explanatory.
- **Materials:** As the game.
- **Variants:** 12 pictures.
- **Motion:** Still.
- **Construction:** One sheet, pictures up to 331x294 px.
- **Measured:** mid-tone, vivid, warm, high contrast, hard-edged · brightness 38% · saturation 76% · contrast 80% · warm 74% / cool 20% · brighter towards: top (3), bottom-left (1), bottom (1)
- **Palette (measured):** #2b1534 dark purple 22%, #a10c0f red 14%, #f3b716 orange 9%, #616027 brown 8%, #ef1915 red 4%, #67140b dark red 4%


## Typography

Embedded fonts and lettering.

### Win numerals (big)

`bitmapFont` · atlas · 1 parts · largest 512×512 · sheet `sheets/bitmapFont.webp`

- **Role:** The large win figures (seen: bonus values and totals).
- **Subject:** Digits, X, comma and point in fat gold letters with a deep red outline.
- **Style:** Casual casino display figures.
- **Rendering:** Gold fill with yellow highlights, dark red rim.
- **Colour:** Measured: dark red #6b0401 39%, gold #f9c10f 24%, gold #fcf55c 10%.
- **Lighting:** Top light.
- **Ambience:** Rewarding.
- **Materials:** Gold.
- **Variants:** One.
- **Motion:** None.
- **Construction:** A 512x512 bitmap font page.
- **Measured:** mid-tone, vivid, warm, high contrast, strong highlights · brightness 48% · saturation 90% · contrast 87% · warm 100% / cool 0%
- **Palette (measured):** #6b0401 dark red 39%, #f9c10f gold 24%, #fcf55c gold 10%, #fef024 gold 10%, #b81103 red 3%, #fefea4 light gold 2%

### Bonus apple numerals

`numbers_bonus` · atlas · 1 parts · largest 256×256 · sheet `sheets/numbers_bonus.webp`

- **Role:** The values written on apples and planks in the Bonus Game (seen: 0.50, 1.00, X3, +10).
- **Subject:** Digits, X, + and punctuation in gold with a dark red outline.
- **Style:** As the big numerals, smaller.
- **Rendering:** Gold fill, red rim.
- **Colour:** Measured: dark red #580903 45%, gold #fbe718 26%, gold #f9f656 9%.
- **Lighting:** Top light.
- **Ambience:** Rewarding.
- **Materials:** Gold.
- **Variants:** One.
- **Motion:** None.
- **Construction:** A 256x256 bitmap font page.
- **Measured:** mid-tone, vivid, warm, high contrast, strong highlights · brightness 46% · saturation 88% · contrast 87% · warm 100% / cool 0%
- **Palette (measured):** #580903 dark red 45%, #fbe718 gold 26%, #f9f656 gold 9%, #bc9922 gold 7%, #885313 brown 5%, #fdfd99 light gold 3%

### Jackpot numerals

`numbers_jackpots` · atlas · 1 parts · largest 128×256 · sheet `sheets/numbers_jackpots.webp`

- **Role:** The jackpot values on the panels (seen: 5,000.00, 100.00).
- **Subject:** Digits and punctuation in gold-orange with brown outline.
- **Style:** Casual casino figures.
- **Rendering:** Gold fill, brown rim.
- **Colour:** Measured: orange #f9bc10 31%, brown #652209 25%, gold #fdf14a 15%.
- **Lighting:** Top light.
- **Ambience:** Rich.
- **Materials:** Gold.
- **Variants:** One.
- **Motion:** None.
- **Construction:** A 128x256 bitmap font page.
- **Measured:** mid-tone, vivid, warm, high contrast, strong highlights · brightness 60% · saturation 81% · contrast 87% · warm 100% / cool 0%
- **Palette (measured):** #f9bc10 orange 31%, #652209 brown 25%, #fdf14a gold 15%, #a4631b brown 11%, #fcf79a light gold 5%, #fffee7 light gold 4%


## Provider interface (shared)

The provider's common controls, lobby and promotion art, the same in all its games. Not this game's art direction.

- `textures`: 48 parts

## Typography

Typefaces embedded in the bundles (specimen: `sheets/_fonts.webp`): Calibri (Regular); Gilroy-Regular (?); My Font (Regular); Roboto (Bold).

## How this was made, and its limits

- The demo was opened in a browser at 1280×720 and every art file it loaded was kept (capture.mjs). No session key was stored.
- The files were read as the images the game loaded, split where a sprite sheet description was found (extract.py): 646 components cut from 40 textures, upright and unscaled.
- The art is at the size this client shipped it. Atlases carry a resize percentage (many are 50 to 69% of the source art), so the studio's working files are larger than what is here.
- Only the layout this viewport loaded was captured. A phone in portrait may load other backgrounds and sizes.
- Skeleton pictures are frames of the skeleton's own animations, drawn from the shipped parts (render_spine.py): bones, constraints, mesh deformation, clipping, colour and draw order are applied. Path constraints and two-colour tint are not, so a few effects can sit slightly off.
- Measures (palette, brightness, saturation, contrast, warm and cool, where the light sits) come from the pixels with fixed thresholds (measure.py), so two runs can be compared. Style, mood and technique are a reading by eye.
- The real game screens come from play of the same demo (the Game-GDDs capture of the same day, where one exists); they are the reference for how a character or a scene looks, and the skeleton frames are the reference for what it is built from.
- The blueprint of the whole package, piece by piece, is Art-package.md and art-package.json in the run folder.
- This is a competitor's art, kept for study inside the studio. It is a reference for direction and production method, not material to reuse.
