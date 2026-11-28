# Zeus Power: art report

kendoo · run `2026-11-28-1954-kendoo-zeus-power` · captured 2026-11-28

Source: the provider's free-play demo, https://betman-demo.head.kendoo.pro/betman-demo/static/game.html?token=…&game=zeus_power&wl=demo&title=Zeus%20Power&lang=en&exit_url=https://kendoo.com

**Extracted:** 3232 named components from 145 textures in 145 atlases; 67 Spine skeletons; 118 frame sequences (2018 frames); 7 fonts. Grouped into 101 units of art.

What is **measured** is computed from the pixels by `measure.py`. What is **read** is the analyst's reading of the sheets, with inference marked.

## Art direction (read)

Zeus as a storm of blue electricity against a violet-and-gold sunset colonnade: cool cyan lightning for the god and his value orbs, hot gold for his fist, the temple and every title, on a 5x4 board of painted Olympian creatures and chrome-violet royals.

**Style.** Stylised 3D-look digital painting in the current mobile-slot manner. The hero is Zeus himself, painted as a portrait of blue-white hair and beard under a gold crown; the picture symbols are mythic beasts and treasures (eagle, Pegasus, trophy, lightning coin) on coloured square tiles; the royals are chrome-violet letters; the scene is a symmetrical colonnade painted as one matte picture.

**Rendering.** Smooth render-like gradients with hard specular highlights on gold and chrome, no outlines. Electricity, fire, rays and rings are separate frame sequences on additive slots, not painted into the objects (inference from the blend modes and the sheets). Zeus's head and fist are cut into many pieces (117 and 219 parts) so hair, beard and fingers move.

**Colour.** Measured over the game's own art: near-black violet #1d0933 is 18% of all pixels, then gold #f9c310 (12%), blue #5db8fb (8%), light cyan #f4fbfa (8%), orange #ef7109 (6%) and dark purple #411c70 (5%). Read: two temperatures carry the game, cool electric blue-cyan for Zeus and the value orbs and warm gold-orange for the fist, temple, titles and fire; the base backdrop is a violet sunset (bg_horiz_main #260f4c 33%, #511f65 25%), the reels a deep violet (#300153 93%), and the backdrop is recoloured blue for free spins and blue or orange for the bonus. Jackpots are coded by colour: ROYAL gold, GRAND red, MAJOR magenta, MIDI blue, MINOR teal, MINI green.

**Lighting.** Self-lit effects do most of the lighting: Zeus's eyes and hair glow, the orbs are plasma, the fist is rim-lit in violet. The backdrop is back-lit from a bright horizon at the centre, behind the reels, with the columns in silhouette. Objects are top-lit with strong speculars (measured light direction mostly from the top, then the right).

**Ambience.** Charged and heavenly: a god's storm at sunset in a temple open to the sky. The base game is warm violet and gold; the bonus turns the screen to night blue with blue fire torches on the board; the big wins are THUNDER, FLASH, STORM, DIVINE and MYTHIC.

**Shape language.** Round masses (orbs, coins, the power wheel and its six windows), the clenched fist, jagged lightning bolts repeated in the logo, the plate ends, the coin, the cup and the row panels; square symbol tiles; tall columns framing the centre.

**Materials.** Polished gold (crown, fist at level 6, temple, cup, frames), violet chrome (fist at level 1, the royals), green enamel, feathers and horse hair, painted marble and cloud, plasma and electricity.

**Typography and lettering.** Display words are drawn art in heavy rounded capitals with a stroke and extrusion: the logo (jagged gold ZEUS over violet-white POWER), FREE SPINS, BONUS GAME, THUNDER WIN and its tier words, NICE, GREAT, CHANCE, GAMBLE and the jackpot names. Numbers come in seven bitmap fonts of one rounded numeral, mostly gold on dark red. Seven font files are embedded: League Spartan, Myriad Pro and Carlito Bold (game) and Gilroy (Kendoo's game runner).

**Motion.** 67 Spine 3.8.99 skeletons with 399 animations; 66 drawn here, the other (main_ctrl_reel) holds no picture. The fist has six power levels with idle, impact and evolution animations, its lightning arms lengthening level by level; Zeus's head sways hair and beard; the orbs turn as 30-frame plasma loops; a full figure of Zeus made of lightning rises over the board when the bonus starts (seen in play). Effects are frame sequences (fire frames, electric arcs, shock rings).

**Variants and themes.** The backdrop exists in four colours (base, free spins, bonus blue, bonus orange) and two orientations; the lightning Zeus in blue and gold; reel torches and cell glows in blue and orange; the orb in a value and a jackpot version; eight big-win tiers.

**How it is built.** Kendoo's usual build (the same as 4 Gold Carts and Locomotoro): one Spine 3.8 JSON skeleton per moving thing with its own atlas, TexturePacker sheets for loose sprites, bitmap fonts for numbers, whole-picture backdrops. Big pieces are cut into many small parts and pieces are reused across rigs (the fist hand pieces appear in the collector orb, the start strike and the feature cards).

**Consistency.** High: one blue-versus-gold rule runs through every symbol, effect and title, and the jackpot colours repeat on plates, titles and orbs. The royals' violet chrome ties to the reel colour. The weakest link is the generic slot vocabulary: the backdrop and the beasts are competent but not distinctive.

**What to take from it.** (1) Split the theme into two energies and keep to them: here blue lightning is Zeus and his orbs, gold fire is his fist, temple and titles, so a player reads what pays at a glance. (2) Give the mascot levels instead of new screens: the fist's six power states (violet to gold, longer lightning) say the bonus is building. (3) Make the big moment a full figure: the god appears whole, drawn only in light, for the bonus trigger; a light figure is cheap to animate and reads at any size. (4) Recolour one backdrop per mode (sunset, night blue, bonus blue, bonus orange) rather than painting new scenes. (5) Colour-code jackpots and repeat the code on plates, titles and orbs. (6) Kendoo reuses its rigs and runner from game to game (gamble, shop, fonts, runner UI); a studio pipeline can do the same and spend the art budget on the hero and the symbols.

## Colour, measured

The game's own art (provider interface left out): mid-tone, vivid, warm and cool mixed, medium contrast, strong highlights · brightness 49% · saturation 74% · contrast 60% · warm 42% / cool 55% · brighter towards: top (165), right (69), top-left (38)

Palette: #1d0933 black 18%, #f9c310 gold 12%, #5db8fb blue 8%, #f4fbfa light cyan 8%, #ef7109 orange 6%, #411c70 dark purple 5%, #fdec70 gold 4%, #a6f1fd light cyan 2%

| Art component | Units | Brightness | Saturation | Contrast | Warm / cool | Leading colours |
| --- | --- | --- | --- | --- | --- | --- |
| Backgrounds and environment | 9 | 43% | 73% | 66% | 36% / 62% | #1d0b3b dark purple 23%, #5eb4fb blue 11%, #f4ba15 orange 11% |
| Reel board | 12 | 29% | 88% | 40% | 44% / 54% | #1e010e black 40%, #2c0358 dark purple 12%, #e85c0b orange 8% |
| Symbols | 16 | 65% | 71% | 55% | 40% / 57% | #18bafe cyan 18%, #f4fafa light cyan 14%, #feec1f gold 8% |
| Characters | 3 | 68% | 61% | 49% | 45% / 52% | #f4f8f5 light green 25%, #fe7e05 orange 16%, #f6cc3a gold 9% |
| Logo and title | 1 | 74% | 38% | 30% | 32% / 25% | #fefefe light purple 57%, #fdf409 gold 9%, #140211 black 8% |
| Win celebrations and banners | 15 | 61% | 74% | 58% | 54% / 41% | #f7fdfb light cyan 16%, #feef0a gold 14%, #13befe cyan 11% |
| Effects | 16 | 69% | 80% | 49% | 80% / 20% | #ff8f03 orange 38%, #ffdd09 gold 17%, #fdfff6 light green 13% |
| Game interface | 17 | 47% | 79% | 50% | 41% / 52% | #063490 dark blue 15%, #0e7ecb blue 14%, #fdd820 gold 9% |
| Typography | 8 | 43% | 82% | 91% | 82% / 15% | #5c0701 dark red 28%, #fbca08 gold 16%, #0c0b13 black 10% |
| Provider interface (shared) | 4 | 66% | 62% | 9% | 61% / 7% | #ef9006 orange 41%, #ffffff white 26%, #e5547c red 8% |

## Backgrounds and environment

Full-screen scenes and the animated layers that sit on them.

### Backdrop: free spins, landscape

`bg_horiz_fs` · atlas · 1 parts · largest 1560×2144 · sheet `sheets/bg_horiz_fs.webp`

- **Role:** Full-screen backdrop of the free spins, landscape.
- **Subject:** A Greek colonnade open to the sky: tall columns either side, a stairway rising to a glowing horizon, temples on hills, clouds and broken rock in the foreground.
- **Style:** Painterly digital matte painting, symmetrical, with the vanishing point at the centre where the reels sit.
- **Rendering:** Soft painted clouds and glow, simplified columns with smooth gradients, no fine texture; one flat picture.
- **Colour:** Blue and violet night with a white-blue light at the horizon. Measured: #1b0f31 45%, #5a4de5 19%, #33187c 12%, #4125b3 6%.
- **Lighting:** Back-lit from the horizon at the centre; columns in silhouette against it.
- **Ambience:** Cool, stormy, nocturnal.
- **Materials:** Marble, cloud, stone.
- **Variants:** Eight pictures: the same composition recoloured for base, free spins and two bonus colours, each in landscape and portrait.
- **Motion:** Still picture; motion comes from the rigs over it.
- **Construction:** 1 picture of 1560x2144 px (measured).
- **Notes:** Read from the PNG; the landscape screen shows its middle band (seen in play).
- **Measured:** dark, vivid, cool, high contrast, hard-edged · brightness 27% · saturation 62% · contrast 82% · warm 0% / cool 100% · brighter towards: top-right (1)
- **Palette (measured):** #1b0f31 dark purple 45%, #5a4de5 blue 19%, #33187c dark purple 12%, #4125b3 blue 6%, #6f99f9 blue 6%, #e2f0fd light blue 6%

### Backdrop: free spins, portrait

`bg_vertical_fs` · atlas · 1 parts · largest 1560×2144 · sheet `sheets/bg_vertical_fs.webp`

- **Role:** Full-screen backdrop of the free spins, portrait.
- **Subject:** A Greek colonnade open to the sky: tall columns either side, a stairway rising to a glowing horizon, temples on hills, clouds and broken rock in the foreground.
- **Style:** Painterly digital matte painting, symmetrical, with the vanishing point at the centre where the reels sit.
- **Rendering:** Soft painted clouds and glow, simplified columns with smooth gradients, no fine texture; one flat picture.
- **Colour:** Cyan and violet with a white-cyan centre. Measured: #190836 48%, #3db5dc 18%, #4160ae 10%, #3a227e 9%.
- **Lighting:** Back-lit from the horizon at the centre; columns in silhouette against it.
- **Ambience:** Cool and electric.
- **Materials:** Marble, cloud, stone.
- **Variants:** Eight pictures: the same composition recoloured for base, free spins and two bonus colours, each in landscape and portrait.
- **Motion:** Still picture; motion comes from the rigs over it.
- **Construction:** 1 picture of 1560x2144 px (measured).
- **Notes:** Read from the PNG; the landscape screen shows its middle band (seen in play).
- **Measured:** mid-tone, vivid, cool, high contrast, hard-edged · brightness 31% · saturation 72% · contrast 89% · warm 0% / cool 100% · brighter towards: top (1)
- **Palette (measured):** #190836 dark purple 48%, #3db5dc cyan 18%, #4160ae blue 10%, #3a227e purple 9%, #d3f7fc light cyan 6%, #61e8f8 cyan 4%

### Backdrop: bonus game (blue), landscape

`bg_horiz_bonus_blue` · atlas · 1 parts · largest 1560×2144 · sheet `sheets/bg_horiz_bonus_blue.webp`

- **Role:** Full-screen backdrop of the bonus game (blue), landscape.
- **Subject:** A Greek colonnade open to the sky: tall columns either side, a stairway rising to a glowing horizon, temples on hills, clouds and broken rock in the foreground.
- **Style:** Painterly digital matte painting, symmetrical, with the vanishing point at the centre where the reels sit.
- **Rendering:** Soft painted clouds and glow, simplified columns with smooth gradients, no fine texture; one flat picture.
- **Colour:** Deep blue and black with a blue-white light at the horizon. Measured: #64afff 55%, #3e5ffe 18%, #1a18ca 9%, #05012a 8%.
- **Lighting:** Back-lit from the horizon at the centre; columns in silhouette against it.
- **Ambience:** Dark and charged.
- **Materials:** Marble, cloud, stone.
- **Variants:** Eight pictures: the same composition recoloured for base, free spins and two bonus colours, each in landscape and portrait.
- **Motion:** Still picture; motion comes from the rigs over it.
- **Construction:** 1 picture of 1560x2144 px (measured).
- **Notes:** Read from the PNG; the landscape screen shows its middle band (seen in play).
- **Measured:** mid-tone, vivid, cool, medium contrast, hard-edged · brightness 47% · saturation 71% · contrast 39% · warm 0% / cool 100%
- **Palette (measured):** #64afff blue 55%, #3e5ffe blue 18%, #1a18ca blue 9%, #05012a black 8%, #0a056f dark blue 6%, #a8f3fe light cyan 2%

### Backdrop: bonus game (orange), landscape

`bg_horiz_bonus_orange` · atlas · 1 parts · largest 1560×2144 · sheet `sheets/bg_horiz_bonus_orange.webp`

- **Role:** Full-screen backdrop of the bonus game (orange), landscape.
- **Subject:** A Greek colonnade open to the sky: tall columns either side, a stairway rising to a glowing horizon, temples on hills, clouds and broken rock in the foreground.
- **Style:** Painterly digital matte painting, symmetrical, with the vanishing point at the centre where the reels sit.
- **Rendering:** Soft painted clouds and glow, simplified columns with smooth gradients, no fine texture; one flat picture.
- **Colour:** Red, orange and black. Measured: #f4b70e 46%, #c53002 19%, #de7302 16%, #8d1401 9%.
- **Lighting:** Back-lit from the horizon at the centre; columns in silhouette against it.
- **Ambience:** Burning, ominous.
- **Materials:** Marble, cloud, stone.
- **Variants:** Eight pictures: the same composition recoloured for base, free spins and two bonus colours, each in landscape and portrait.
- **Motion:** Still picture; motion comes from the rigs over it.
- **Construction:** 1 picture of 1560x2144 px (measured).
- **Notes:** Read from the PNG; the landscape screen shows its middle band (seen in play).
- **Measured:** mid-tone, vivid, warm, medium contrast, hard-edged · brightness 50% · saturation 97% · contrast 44% · warm 100% / cool 0%
- **Palette (measured):** #f4b70e orange 46%, #c53002 red 19%, #de7302 orange 16%, #8d1401 dark red 9%, #240101 black 6%, #620b01 dark red 3%

### Backdrop: bonus game (blue), portrait

`bg_vertical_bonus_blue` · atlas · 1 parts · largest 1560×2144 · sheet `sheets/bg_vertical_bonus_blue.webp`

- **Role:** Full-screen backdrop of the bonus game (blue), portrait.
- **Subject:** A Greek colonnade open to the sky: tall columns either side, a stairway rising to a glowing horizon, temples on hills, clouds and broken rock in the foreground.
- **Style:** Painterly digital matte painting, symmetrical, with the vanishing point at the centre where the reels sit.
- **Rendering:** Soft painted clouds and glow, simplified columns with smooth gradients, no fine texture; one flat picture.
- **Colour:** Cyan and electric blue around a white centre. Measured: #f4ffff 23%, #59edfc 22%, #29d5f7 19%, #4291ed 14%.
- **Lighting:** Back-lit from the horizon at the centre; columns in silhouette against it.
- **Ambience:** Charged.
- **Materials:** Marble, cloud, stone.
- **Variants:** Eight pictures: the same composition recoloured for base, free spins and two bonus colours, each in landscape and portrait.
- **Motion:** Still picture; motion comes from the rigs over it.
- **Construction:** 1 picture of 1560x2144 px (measured).
- **Notes:** Read from the PNG; the landscape screen shows its middle band (seen in play).
- **Measured:** bright, saturated, cool, high contrast, hard-edged, strong highlights · brightness 68% · saturation 58% · contrast 62% · warm 0% / cool 100%
- **Palette (measured):** #f4ffff light cyan 23%, #59edfc cyan 22%, #29d5f7 cyan 19%, #4291ed blue 14%, #3d3fcc blue 12%, #0e0326 black 3%

### Backdrop: bonus game (orange), portrait

`bg_vertical_bonus_orange` · atlas · 1 parts · largest 1560×2144 · sheet `sheets/bg_vertical_bonus_orange.webp`

- **Role:** Full-screen backdrop of the bonus game (orange), portrait.
- **Subject:** A Greek colonnade open to the sky: tall columns either side, a stairway rising to a glowing horizon, temples on hills, clouds and broken rock in the foreground.
- **Style:** Painterly digital matte painting, symmetrical, with the vanishing point at the centre where the reels sit.
- **Rendering:** Soft painted clouds and glow, simplified columns with smooth gradients, no fine texture; one flat picture.
- **Colour:** Orange and gold on black. Measured: #f2b719 42%, #feed6b 22%, #dd640f 14%, #c1260e 9%.
- **Lighting:** Back-lit from the horizon at the centre; columns in silhouette against it.
- **Ambience:** Burning.
- **Materials:** Marble, cloud, stone.
- **Variants:** Eight pictures: the same composition recoloured for base, free spins and two bonus colours, each in landscape and portrait.
- **Motion:** Still picture; motion comes from the rigs over it.
- **Construction:** 1 picture of 1560x2144 px (measured).
- **Notes:** Read from the PNG; the landscape screen shows its middle band (seen in play).
- **Measured:** mid-tone, vivid, warm, medium contrast, hard-edged, strong highlights · brightness 60% · saturation 84% · contrast 55% · warm 100% / cool 0%
- **Palette (measured):** #f2b719 orange 42%, #feed6b gold 22%, #dd640f orange 14%, #c1260e red 9%, #31030d black 7%, #900e10 red 5%

### Backdrop: base game, landscape

`bg_horiz_main` · atlas · 1 parts · largest 1560×2144 · sheet `sheets/bg_horiz_main.webp`

- **Role:** Full-screen backdrop of the base game, landscape.
- **Subject:** A Greek colonnade open to the sky: tall columns either side, a stairway rising to a glowing horizon, temples on hills, clouds and broken rock in the foreground.
- **Style:** Painterly digital matte painting, symmetrical, with the vanishing point at the centre where the reels sit.
- **Rendering:** Soft painted clouds and glow, simplified columns with smooth gradients, no fine texture; one flat picture.
- **Colour:** Sunset gold, orange and pink in the sky; violet columns, clouds and stones. Measured: #260f4c 33%, #511f65 25%, #e47a4e 12%, #993d6c 12%.
- **Lighting:** Back-lit from the horizon at the centre; columns in silhouette against it.
- **Ambience:** Warm, heavenly sunset.
- **Materials:** Marble, cloud, stone.
- **Variants:** Eight pictures: the same composition recoloured for base, free spins and two bonus colours, each in landscape and portrait.
- **Motion:** Still picture; motion comes from the rigs over it.
- **Construction:** 1 picture of 1560x2144 px (measured).
- **Notes:** Read from the PNG; the landscape screen shows its middle band (seen in play).
- **Measured:** mid-tone, vivid, warm and cool mixed, high contrast, hard-edged · brightness 31% · saturation 71% · contrast 80% · warm 43% / cool 48% · brighter towards: top-right (1)
- **Palette (measured):** #260f4c dark purple 33%, #511f65 dark purple 25%, #e47a4e orange 12%, #993d6c magenta 12%, #fccd55 orange 10%, #c95769 red 5%

### Backdrop: base game, portrait

`bg_vertical_main` · atlas · 1 parts · largest 1560×2144 · sheet `sheets/bg_vertical_main.webp`

- **Role:** Full-screen backdrop of the base game, portrait.
- **Subject:** A Greek colonnade open to the sky: tall columns either side, a stairway rising to a glowing horizon, temples on hills, clouds and broken rock in the foreground.
- **Style:** Painterly digital matte painting, symmetrical, with the vanishing point at the centre where the reels sit.
- **Rendering:** Soft painted clouds and glow, simplified columns with smooth gradients, no fine texture; one flat picture.
- **Colour:** As the landscape picture: gold sky, violet stones. Measured: #260f4c 33%, #4e1e65 22%, #953a6a 15%, #e47a4d 13%.
- **Lighting:** Back-lit from the horizon at the centre; columns in silhouette against it.
- **Ambience:** Warm, heavenly sunset.
- **Materials:** Marble, cloud, stone.
- **Variants:** Eight pictures: the same composition recoloured for base, free spins and two bonus colours, each in landscape and portrait.
- **Motion:** Still picture; motion comes from the rigs over it.
- **Construction:** 1 picture of 1560x2144 px (measured).
- **Notes:** Read from the PNG; the landscape screen shows its middle band (seen in play).
- **Measured:** mid-tone, vivid, warm and cool mixed, high contrast, hard-edged · brightness 31% · saturation 71% · contrast 79% · warm 44% / cool 47% · brighter towards: top (1)
- **Palette (measured):** #260f4c dark purple 33%, #4e1e65 dark purple 22%, #953a6a magenta 15%, #e47a4d orange 13%, #fccd55 orange 10%, #c8566a red 4%

### Energy portal

`background` · skeleton · 87 parts · largest 256×256 · sheet `sheets/background.webp`

- **Role:** An electric portal in the backdrop of the bonus (inference from its gate_open animation and the rest of the bonus art).
- **Subject:** A round blue energy gate edged with lightning, sparks and flares.
- **Style:** Effect drawn in light.
- **Rendering:** Additive frame sequences (portal, lightning, electricity), rings and glows.
- **Colour:** Electric blue and white. Measured: #176cfa 49%, #34acfe 15%, #f1fcff 11%, #1b43ac 10%.
- **Lighting:** Self-lit.
- **Ambience:** Mystic, charged.
- **Materials:** Energy.
- **Variants:** start, idle, gate_open, end.
- **Motion:** Opens from a spark into a ragged blue circle, idles with arcs of lightning, closes in a flash (motion sheet). Spine 3.8.99 skeleton, 27 bones, 19 slots, 4 animations as the file names them: end (1.67 s), gate_open (2.17 s), idle (2.0 s), start (2.0 s).
- **Construction:** 87 parts.
- **Notes:** Sorted under Backgrounds as the file is; it is a scene effect, not a painting.
- **Skeleton (from the file):** Spine 3.8.99 · 27 bones · 19 slots · animations: end (1.67 s), gate_open (2.17 s), idle (2.0 s), start (2.0 s)
- **Measured:** mid-tone, vivid, cool, medium contrast, glow or soft effect, strong highlights · brightness 52% · saturation 73% · contrast 59% · warm 0% / cool 97% · brighter towards: right (4), top (1)
- **Palette (measured):** #176cfa blue 49%, #34acfe blue 15%, #f1fcff light cyan 11%, #1b43ac blue 10%, #99dfff light cyan 9%, #69c2fe blue 3%


## Reel board

The frame, the reel backing, dividers, win lines and what holds the symbols.

### Locked row tag

`bonus-blocker` · atlas · 1 parts · largest 218×74 · sheet `sheets/bonus-blocker.webp`

- **Role:** Marks a locked row of the bonus board.
- **Subject:** Blue orb, fist orb and blue orb, an arrow and a padlock.
- **Style:** Small icon composite.
- **Rendering:** Painted icons.
- **Colour:** Blue, gold and orange. Measured: #27dbfe 12%, #952c0a 12%, #eefcfa 12%, #f9db5d 11%.
- **Construction:** 1 part.
- **Measured:** bright, vivid, warm and cool mixed, high contrast, strong highlights · brightness 64% · saturation 69% · contrast 87% · warm 59% / cool 41% · brighter towards: left (1)
- **Palette (measured):** #27dbfe cyan 12%, #952c0a red 12%, #eefcfa light cyan 12%, #f9db5d gold 11%, #94f0fe light cyan 8%, #2b74f9 blue 7%

### Bonus board pieces

`bonus-reel` · atlas · 6 parts · largest 812×876 · sheet `sheets/bonus-reel.webp`

- **Role:** Parts of the bonus board: reel frames, grid, jackpot panel and the fist plate.
- **Subject:** Two reel frames (blue and orange pillars), a gold grid of dividers, a striped jackpot panel and round red plates with a lightning bolt.
- **Style:** Painted UI pieces.
- **Rendering:** Gradients and gold trim.
- **Colour:** Red, gold, blue and orange. Measured: #200102 73%, #760f07 6%, #da9a1c 4%, #d63108 3%.
- **Materials:** Gold, lacquer.
- **Variants:** Blue and orange frames to match the two bonus colours.
- **Construction:** 6 parts.
- **Measured:** dark, vivid, warm and cool mixed, medium contrast, hard-edged · brightness 11% · saturation 96% · contrast 43% · warm 59% / cool 38% · brighter towards: bottom (2), top (1)
- **Palette (measured):** #200102 black 73%, #760f07 dark red 6%, #da9a1c orange 4%, #d63108 red 3%, #150c5b dark blue 3%

### Free spins reel frame

`freespins-reel` · atlas · 1 parts · largest 733×591 · sheet `sheets/freespins-reel.webp`

- **Role:** The reel window of the free spins.
- **Subject:** As main-reel, darker indigo.
- **Style:** As main-reel.
- **Rendering:** As main-reel.
- **Colour:** Dark indigo and navy with a pale blue frame. Measured: #140134 93%, #6d74ba 3%, #534989 2%, #aab0df 2%.
- **Materials:** Silver frame.
- **Construction:** 1 picture.
- **Notes:** Not reached in play.
- **Measured:** dark, vivid, cool, medium contrast, hard-edged · brightness 7% · saturation 95% · contrast 39% · warm 0% / cool 100%
- **Palette (measured):** #140134 black 93%, #6d74ba blue 3%, #534989 blue 2%, #aab0df light blue 2%

### Base reel frame

`main-reel` · atlas · 1 parts · largest 733×592 · sheet `sheets/main-reel.webp`

- **Role:** The 5x4 reel window of the base game (seen in play).
- **Subject:** A rectangle of five dark violet columns in a thin silver-blue frame.
- **Style:** Flat panel with a metallic edge.
- **Rendering:** Vertical violet gradients separated by darker seams; light steel-blue bevel frame.
- **Colour:** Deep violet and indigo with a pale blue frame. Measured: #300153 93%.
- **Lighting:** Even; the frame has a soft highlight.
- **Ambience:** Calm, so the symbols carry the colour.
- **Materials:** Steel or silver frame.
- **Variants:** As freespins-reel.
- **Construction:** 1 picture.
- **Measured:** dark, vivid, cool, medium contrast, hard-edged · brightness 9% · saturation 95% · contrast 37% · warm 0% / cool 100%
- **Palette (measured):** #300153 dark purple 93%

### Bonus cell back glow

`reels_back` · skeleton · 4 parts · largest 222×242 · sheet `sheets/reels_back.webp`

- **Role:** Coloured light behind bonus cells.
- **Subject:** Soft blue, cyan, orange and yellow arched shapes.
- **Style:** Glow shapes.
- **Rendering:** Blurred flat colour.
- **Colour:** Orange, blue, cyan, yellow. Measured: #dd5811 26%, #1159dd 26%, #7de5ff 24%, #f4ff7d 24%.
- **Lighting:** Self-lit.
- **Variants:** Blue and orange idles.
- **Motion:** idle_blue, idle_orange, transitions. Spine 3.8.99 skeleton, 8 bones, 6 slots, 4 animations as the file names them: idle_blue (0.0 s), idle_orange (0.0 s), transition_landscape (1.5 s), transition_portrait (1.5 s).
- **Construction:** 4 parts.
- **Skeleton (from the file):** Spine 3.8.99 · 8 bones · 6 slots · animations: idle_blue (0.0 s), idle_orange (0.0 s), transition_landscape (1.5 s), transition_portrait (1.5 s)
- **Measured:** bright, vivid, warm and cool mixed, low contrast, hard-edged, strong highlights · brightness 63% · saturation 72% · contrast 0% · warm 50% / cool 50%
- **Palette (measured):** #dd5811 orange 26%, #1159dd blue 26%, #7de5ff cyan 24%, #f4ff7d gold 24%

### Bonus row panel

`block_panel` · skeleton · 8 parts · largest 713×157 · sheet `sheets/block_panel.webp`

- **Role:** A panel that covers or names a bonus row (inference from its start, idle and end states).
- **Subject:** A long red glass bar with gold lightning-bolt ends.
- **Style:** Painted UI.
- **Rendering:** Red glass, gold frame, glow plates.
- **Colour:** Red and gold. Measured: #9b0003 31%, #f38f11 28%, #5e0305 12%, #fb5a00 12%.
- **Lighting:** Self-lit glow.
- **Materials:** Glass, gold.
- **Variants:** Two idle states.
- **Motion:** start, idle, idle2, end and transitions. Spine 3.8.99 skeleton, 34 bones, 29 slots, 8 animations as the file names them: end (0.73 s), end2 (0.73 s), idle (1.0 s), idle2 (1.0 s), idle_to_idle2 (0.67 s), start (0.5 s), start_to_idle (0.67 s), start_to_idle2 (0.67 s).
- **Construction:** 8 parts.
- **Skeleton (from the file):** Spine 3.8.99 · 34 bones · 29 slots · animations: end (0.73 s), end2 (0.73 s), idle (1.0 s), idle2 (1.0 s), idle_to_idle2 (0.67 s), start (0.5 s), start_to_idle (0.67 s), start_to_idle2 (0.67 s)
- **Measured:** mid-tone, vivid, warm, low contrast, glow or soft effect · brightness 34% · saturation 96% · contrast 19% · warm 100% / cool 0% · brighter towards: top-right (1)
- **Palette (measured):** #9b0003 red 31%, #f38f11 orange 28%, #5e0305 dark red 12%, #fb5a00 orange 12%, #130001 black 8%, #fee941 gold 5%

### Bonus cell glow, orange

`bonus_game_reel_red` · skeleton · 4 parts · largest 294×294 · sheet `sheets/bonus_game_reel_red.webp`

- **Role:** As bonus_game_reel in orange.
- **Subject:** An orange cell shape with sparks.
- **Style:** Effect.
- **Colour:** Orange and yellow. Measured: #e0590e 52%, #f4ff7d 44%, #ff9800 2%.
- **Lighting:** Self-lit.
- **Motion:** start, idle. Spine 3.8.99 skeleton, 38 bones, 23 slots, 2 animations as the file names them: idle (2.0 s), start (2.0 s).
- **Construction:** 4 parts.
- **Skeleton (from the file):** Spine 3.8.99 · 38 bones · 23 slots · animations: idle (2.0 s), start (2.0 s)
- **Measured:** bright, vivid, warm, low contrast, strong highlights · brightness 68% · saturation 75% · contrast 3% · warm 100% / cool 0%
- **Palette (measured):** #e0590e orange 52%, #f4ff7d gold 44%, #ff9800 orange 2%

### Bonus cell glow, blue

`bonus_game_reel` · skeleton · 4 parts · largest 222×242 · sheet `sheets/bonus_game_reel.webp`

- **Role:** The glowing back of a bonus cell.
- **Subject:** A cyan cell shape with sparks and a flare.
- **Style:** Effect.
- **Rendering:** Soft glow shapes.
- **Colour:** Cyan and blue. Measured: #1159de 50%, #7de5ff 46%.
- **Lighting:** Self-lit.
- **Motion:** start, idle. Spine 3.8.99 skeleton, 38 bones, 23 slots, 2 animations as the file names them: idle (2.0 s), start (2.0 s).
- **Construction:** 4 parts.
- **Skeleton (from the file):** Spine 3.8.99 · 38 bones · 23 slots · animations: idle (2.0 s), start (2.0 s)
- **Measured:** mid-tone, vivid, cool, low contrast · brightness 56% · saturation 73% · contrast 2% · warm 0% / cool 100%
- **Palette (measured):** #1159de blue 50%, #7de5ff cyan 46%

### Bonus reel torches

`reels_top` · skeleton · 64 parts · largest 237×236 · sheet `sheets/reels_top.webp`

- **Role:** Flames that burn on top of the bonus reels.
- **Subject:** Blue or orange fire rising from two points.
- **Style:** Effect.
- **Rendering:** Frame sequences of fire, additive.
- **Colour:** Electric blue or orange. Measured: #75c8fe 27%, #ff6203 19%, #ffb80c 18%, #2c79f4 15%.
- **Lighting:** Self-lit.
- **Ambience:** Ritual fire.
- **Materials:** Fire.
- **Variants:** Blue and orange.
- **Motion:** idle_blue, idle_orange and transitions: the flames flicker. Spine 3.8.99 skeleton, 30 bones, 27 slots, 4 animations as the file names them: idle_blue (0.97 s), idle_orange (0.97 s), transition_landscape (2.17 s), transition_portrait (2.17 s).
- **Construction:** 64 parts.
- **Skeleton (from the file):** Spine 3.8.99 · 30 bones · 27 slots · animations: idle_blue (0.97 s), idle_orange (0.97 s), transition_landscape (2.17 s), transition_portrait (2.17 s)
- **Measured:** bright, vivid, warm and cool mixed, medium contrast, glow or soft effect, strong highlights · brightness 66% · saturation 72% · contrast 41% · warm 43% / cool 53%
- **Palette (measured):** #75c8fe blue 27%, #ff6203 orange 19%, #ffb80c orange 18%, #2c79f4 blue 15%, #ecfbfe light cyan 7%, #ffe04a gold 5%

### Power wheel board

`mini_bonus_game` · skeleton · 5 parts · largest 590×570 · sheet `sheets/mini_bonus_game.webp`

- **Role:** The six-cell board of the Power bonus (Zeus Power feature on paytable).
- **Subject:** A round gold frame with six round windows around a dark centre, a Greek-key band inside.
- **Style:** Painted ornament.
- **Rendering:** Gold rings with bevels, dark brown fill, a shadow disc.
- **Colour:** Gold and brown. Measured: #340f04 35%, #953c15 22%, #671422 2%.
- **Lighting:** Top light on the gold.
- **Ambience:** Ceremonial.
- **Materials:** Gold.
- **Motion:** start, idle, gate_open, end. Spine 3.8.99 skeleton, 24 bones, 24 slots, 4 animations as the file names them: end (0.83 s), gate_open (1.83 s), idle (2.0 s), start (0.67 s).
- **Construction:** 5 parts.
- **Notes:** Seen in play (MIDI and value orbs in its windows, then full).
- **Skeleton (from the file):** Spine 3.8.99 · 24 bones · 24 slots · animations: end (0.83 s), gate_open (1.83 s), idle (2.0 s), start (0.67 s)
- **Measured:** mid-tone, vivid, warm, high contrast · brightness 38% · saturation 78% · contrast 78% · warm 94% / cool 2%
- **Palette (measured):** #340f04 black 35%, #953c15 brown 22%, #671422 dark red 2%

### Wheel connectors

`bar_all` · skeleton · 40 parts · largest 96×89 · sheet `sheets/bar_all.webp`

- **Role:** Y-shaped bars that link cells of the power wheel as it fills (inference from its six numbered levels).
- **Subject:** A three-armed glowing bar.
- **Style:** Effect.
- **Rendering:** Frame sequences.
- **Colour:** Cyan or gold. Measured: #fff327 44%, #26e9fd 16%, #62e4ff 16%, #f7fffb 13%.
- **Lighting:** Self-lit.
- **Variants:** Six levels in cyan and gold.
- **Motion:** 18 animations: a loop, a gold loop and a transition per level. Spine 3.8.99 skeleton, 4 bones, 2 slots, 18 animations as the file names them: 1_loop (0.67 s), 1_loop_gold (0.67 s), 1_transition (0.67 s), 2_loop (0.67 s), 2_loop_gold (0.67 s), 2_transition (0.67 s), 3_loop (0.67 s), 3_loop_gold (0.67 s) and 10 more.
- **Construction:** 40 parts.
- **Skeleton (from the file):** Spine 3.8.99 · 4 bones · 2 slots · animations: 1_loop (0.67 s), 1_loop_gold (0.67 s), 1_transition (0.67 s), 2_loop (0.67 s), 2_loop_gold (0.67 s), 2_transition (0.67 s), 3_loop (0.67 s), 3_loop_gold (0.67 s), 3_transition (0.67 s), 4_loop (0.67 s), 4_loop_gold (0.67 s), 4_transition (0.67 s), 5_loop (0.67 s), 5_loop_gold (0.67 s), 5_transition (0.67 s), 6_loop (0.67 s), 6_loop_gold (0.67 s), 6_transition (0.67 s)
- **Measured:** bright, vivid, warm and cool mixed, low contrast, strong highlights · brightness 86% · saturation 68% · contrast 24% · warm 57% / cool 43%
- **Palette (measured):** #fff327 gold 44%, #26e9fd cyan 16%, #62e4ff cyan 16%, #f7fffb light green 13%, #23b3ff blue 4%, #a6f7ff light cyan 3%

### Power wheel centre

`center` · skeleton · 79 parts · largest 267×245 · sheet `sheets/center.webp`

- **Role:** The centre of the power wheel, a gate that opens to a fire or lightning core.
- **Subject:** A gold disc with a lightning bolt that splits to show blue lightning or an orange fire vortex.
- **Style:** Painted 3D-look mechanism.
- **Rendering:** Gold gate halves, spoke frame, vortex and plasma sequences.
- **Colour:** Gold, blue and orange. Measured: #13a0fd 22%, #31deff 19%, #8aefff 12%, #571601 9%.
- **Lighting:** Glowing core.
- **Ambience:** Charged.
- **Materials:** Gold, plasma, fire.
- **Variants:** Closed, open (blue) and full (orange) states.
- **Motion:** gate_open, gate_open_full, idle_close, idle_open, idle_open_full, multiplier (motion sheet). Spine 3.8.99 skeleton, 56 bones, 51 slots, 6 animations as the file names them: gate_open (2.17 s), gate_open_full (2.17 s), idle_close (2.0 s), idle_open (2.0 s), idle_open_full (3.0 s), multiplier (3.0 s).
- **Construction:** 79 parts.
- **Notes:** Seen in play: closed with the bolt, then the fire core with x3 and the 138.00 total.
- **Skeleton (from the file):** Spine 3.8.99 · 56 bones · 51 slots · animations: gate_open (2.17 s), gate_open_full (2.17 s), idle_close (2.0 s), idle_open (2.0 s), idle_open_full (3.0 s), multiplier (3.0 s)
- **Measured:** mid-tone, vivid, warm and cool mixed, medium contrast, strong highlights · brightness 62% · saturation 77% · contrast 55% · warm 35% / cool 65% · brighter towards: left (10), top (2), bottom (2)
- **Palette (measured):** #13a0fd blue 22%, #31deff cyan 19%, #8aefff light cyan 12%, #571601 dark red 9%, #ebfcf8 light cyan 7%, #f25f09 orange 5%


## Symbols

Every reel symbol: its still picture and its animated skeleton.

### Multiplier tags, large

`bonus-multipliers` · atlas · 4 parts · largest 125×59 · sheet `sheets/bonus-multipliers.webp`

- **Role:** Bigger x2, x5 and x10 tags of the bonus.
- **Subject:** x2, x5, x10 lettering.
- **Style:** As bonus-symbolNumbers, larger and brighter.
- **Rendering:** Orange to gold face with a red rim.
- **Colour:** Orange, red and gold. Measured: #fba219 26%, #e54e1c 19%, #8a071e 19%, #fde837 17%.
- **Lighting:** Top highlight.
- **Variants:** Three values.
- **Motion:** 4-frame glint.
- **Construction:** 4 parts.
- **Measured:** mid-tone, vivid, warm, high contrast, hard-edged, strong highlights · brightness 56% · saturation 80% · contrast 86% · warm 100% / cool 0% · brighter towards: top (4)
- **Palette (measured):** #fba219 orange 26%, #e54e1c red 19%, #8a071e dark red 19%, #fde837 gold 17%, #fefbe9 light gold 8%, #df0b0f red 6%

### Multiplier tags, small

`bonus-symbolNumbers` · atlas · 4 parts · largest 84×43 · sheet `sheets/bonus-symbolNumbers.webp`

- **Role:** x2, x5 and x10 tags written on the bonus symbols.
- **Subject:** x2, x5, x10 in heavy rounded numerals.
- **Style:** Display numerals with a thick outline.
- **Rendering:** Gold-yellow face, red outline, dark red drop.
- **Colour:** Gold on dark red. Measured: #560200 44%, #fddb02 21%, #cf0e00 13%, #fffe45 9%.
- **Lighting:** Top highlight.
- **Variants:** Three values, each a 4-frame sequence.
- **Motion:** Short glint.
- **Construction:** 4 parts.
- **Measured:** mid-tone, vivid, warm, high contrast, hard-edged, strong highlights · brightness 39% · saturation 93% · contrast 91% · warm 100% / cool 0%
- **Palette (measured):** #560200 dark red 44%, #fddb02 gold 21%, #cf0e00 red 13%, #fffe45 gold 9%, #fffeec light gold 3%, #951200 dark red 2%

### Blurred spin symbols

`main-symbols` · atlas · 28 parts · largest 185×247 · sheet `sheets/main-symbols.webp`

- **Role:** Motion-blurred copies used while the reels turn.
- **Subject:** The fist orb (sym13) and the eagle (sym7) in 28-frame blur sequences, and an empty sym0 frame.
- **Style:** Same painting as the symbols, stretched with vertical blur.
- **Rendering:** Frame sequences of soft blurred tiles.
- **Colour:** Orange, cyan and blue. Measured: #b84d0a 12%, #1ab9fc 8%, #f1faf6 7%, #62e5fe 5%.
- **Lighting:** As the symbols.
- **Variants:** Three sequences of 28 frames.
- **Motion:** Played while the reels spin.
- **Construction:** 28 parts.
- **Measured:** mid-tone, vivid, warm and cool mixed, high contrast, strong highlights · brightness 56% · saturation 69% · contrast 70% · warm 48% / cool 47% · brighter towards: top (6), top-left (4), top-right (2)
- **Palette (measured):** #b84d0a orange 12%, #1ab9fc cyan 8%, #f1faf6 light green 7%, #62e5fe cyan 5%, #1254fa blue 5%, #a1f0fc light cyan 4%

### Low symbol Q

`sym2` · skeleton · 12 parts · largest 102×103 · sheet `sheets/sym2.webp`

- **Role:** One of the four low-paying card symbols (J, Q, K, A) of the 5x4 reels.
- **Subject:** The letter Q as a heavy slab serif capital.
- **Style:** Chrome-violet bevelled capital with a pale pink-white face and a dark brown extruded back, no tile behind it.
- **Rendering:** Glossy metallic gradient from pale pink-white to violet on the face, a thick dark brown extrusion and a thin violet rim; clean vector-like edges.
- **Colour:** Pale magenta-white and violet over near-black brown; the four letters share one colouring. Measured: #fdd9ff 44%, #260b01 30%, #724384 8%, #7f61d4 7%.
- **Lighting:** Top light on the bevel; a white star glint and a sweep of light are the win effects.
- **Ambience:** Quiet beside the painted gods and beasts, so the high symbols read first.
- **Materials:** Polished chrome or enamel with a purple tint (inference from the gradient).
- **Variants:** Separate shadow (sdw), plain letter, additive letter and short sweep sequences; the letter sits straight on the reel's purple strip.
- **Motion:** One win animation: a light sweep crosses the letter, its thick edge pieces flash and a star glint passes. Spine 3.8.99 skeleton, 6 bones, 14 slots, 1 animations as the file names them: win (1.5 s).
- **Construction:** 12 parts: shadow, letter, additive copy, sweep frames, edge pieces (thick_*), star.
- **Notes:** All four royals are built the same way: one treatment, four outlines; there is no 10.
- **Skeleton (from the file):** Spine 3.8.99 · 6 bones · 14 slots · animations: win (1.5 s)
- **Measured:** mid-tone, saturated, warm and cool mixed, medium contrast, strong highlights · brightness 53% · saturation 44% · contrast 26% · warm 56% / cool 20% · brighter towards: top (3)
- **Palette (measured):** #fdd9ff light magenta 44%, #260b01 black 30%, #724384 purple 8%, #7f61d4 purple 7%, #b1a6e7 light blue 6%, #a088b3 purple 2%

### Zeus (Wild)

`sym9` · skeleton · 117 parts · largest 138×138 · sheet `sheets/sym9.webp`

- **Role:** Wild and top symbol (5x 15.00 at bet 1.00, paytable page 1); it stacks on whole reels (seen in play).
- **Subject:** The head of Zeus: white-blue beard and hair, a gold crown, glowing pale eyes, crackling blue electricity.
- **Style:** Painted character portrait, no tile; the hair and beard break out of the cell.
- **Rendering:** Painterly blue-cyan hair in flowing locks, gold helmet with hard specular highlights, lightning sequences and shock-wave rings added in additive blend.
- **Colour:** Electric blue and cyan with gold. Measured: #2b6dfd 33%, #f3fdfe 26%, #5dbcfd 11%, #9febfe 8%.
- **Lighting:** Self-lit by his own electricity, light from the right; hard white glints on the crown.
- **Ambience:** Stern, powerful, storm-charged.
- **Materials:** Hair, gold metal, electricity.
- **Variants:** Face cut into head, helmet, beard, moustache, eyebrows, eyes, ears, nose and many hair locks; a big wild_pack burst of the same head exists apart.
- **Motion:** fall, idle and win: hair and beard locks sway, lightning arcs run and blue shock waves ring out. Spine 3.8.99 skeleton, 66 bones, 69 slots, 3 animations as the file names them: fall (0.67 s), idle (4.0 s), win (1.5 s).
- **Construction:** 117 parts: a full puppet of the head plus light, wave and electricity sequences.
- **Skeleton (from the file):** Spine 3.8.99 · 66 bones · 69 slots · animations: fall (0.67 s), idle (4.0 s), win (1.5 s)
- **Measured:** bright, saturated, cool, medium contrast, strong highlights · brightness 63% · saturation 57% · contrast 60% · warm 6% / cool 92% · brighter towards: right (3), top-right (1), bottom-right (1)
- **Palette (measured):** #2b6dfd blue 33%, #f3fdfe light cyan 26%, #5dbcfd blue 11%, #9febfe light cyan 8%, #0eb7f2 cyan 4%, #0a2161 dark blue 3%

### Zeus's fist orb (collector)

`sym12` · skeleton · 129 parts · largest 211×252 · sheet `sheets/sym12.webp`

- **Role:** The Zeus Power symbol of the bonus: landing it starts the six-cell wheel at the end of the bonus (paytable page 5); in play it sat at the board's left edge and blazed when it collected.
- **Subject:** A spinning fire vortex in a gold frame, a golden fist inside it gripping lightning.
- **Style:** Painted 3D-look orb with heavy effects.
- **Rendering:** Fist cut into hand, fingers and their glow copies; fire vortex sequences, rings and lightning strikes added in additive blend.
- **Colour:** Gold, orange and red; white-hot centre. Measured: #fee011 29%, #fffef5 20%, #fa9409 15%, #fff684 10%.
- **Lighting:** Glowing from the centre outward.
- **Ambience:** Explosive, the counterpart of the blue orb.
- **Materials:** Fire, gold metal.
- **Variants:** Main-game and bonus versions of fall, idle and the value states.
- **Motion:** Twelve animations (anticipation, collect_value_bg, fall_bg, fall_mg, idle, idle_bg, idle_value_bg, idle_value_mg, start_bonus, transition, win, win_bg): the fist clenches finger by finger, the vortex turns and lightning strikes. Spine 3.8.99 skeleton, 90 bones, 92 slots, 12 animations as the file names them: anticipation (1.0 s), collect_value_bg (1.0 s), fall_bg (0.67 s), fall_mg (0.67 s), idle (2.0 s), idle_bg (2.0 s), idle_value_bg (3.0 s), idle_value_mg (3.0 s) and 4 more.
- **Construction:** 129 parts: vortex frames, rings, fist and finger pieces with glows, strike sequences.
- **Notes:** Ships in the folder sym13 (spines/symbol/sym13/sym12.*).
- **Skeleton (from the file):** Spine 3.8.99 · 90 bones · 92 slots · animations: anticipation (1.0 s), collect_value_bg (1.0 s), fall_bg (0.67 s), fall_mg (0.67 s), idle (2.0 s), idle_bg (2.0 s), idle_value_bg (3.0 s), idle_value_mg (3.0 s), start_bonus (1.0 s), transition (1.5 s), win (1.0 s), win_bg (1.0 s)
- **Measured:** bright, vivid, warm, medium contrast, strong highlights · brightness 72% · saturation 71% · contrast 47% · warm 100% / cool 0% · brighter towards: right (3), bottom-right (2), bottom-left (2)
- **Palette (measured):** #fee011 gold 29%, #fffef5 light gold 20%, #fa9409 orange 15%, #fff684 light gold 10%, #eb5907 orange 9%, #a6300b red 7%

### Lightning orb, jackpot version

`sym11_jp` · skeleton · 40 parts · largest 233×242 · sheet `sheets/sym11_jp.webp`

- **Role:** The value ball when it carries a jackpot (MAJOR on reel 1 at rest).
- **Subject:** The blue plasma sphere of sym11, lighter and more cyan.
- **Style:** As sym11.
- **Rendering:** As sym11 without the orange shock waves.
- **Colour:** Cyan and light blue. Measured: #11c4ff 46%, #31f7ff 22%, #e9ffff 14%, #7df9ff 9%.
- **Lighting:** Self-lit.
- **Ambience:** As sym11.
- **Materials:** Plasma.
- **Variants:** Same nine animations as sym11.
- **Motion:** As sym11. Spine 3.8.99 skeleton, 25 bones, 21 slots, 9 animations as the file names them: anticipation (1.0 s), collect (1.0 s), collect2 (1.0 s), fall_bg (0.67 s), fall_mg (0.67 s), idle (1.0 s), idle2 (1.0 s), multiply (1.0 s) and 1 more.
- **Construction:** 40 parts.
- **Notes:** One part named in the skeleton is not in its atlas (render_spine reported 1 part not found).
- **Skeleton (from the file):** Spine 3.8.99 · 25 bones · 21 slots · animations: anticipation (1.0 s), collect (1.0 s), collect2 (1.0 s), fall_bg (0.67 s), fall_mg (0.67 s), idle (1.0 s), idle2 (1.0 s), multiply (1.0 s), win (1.0 s)
- **Measured:** bright, vivid, cool, medium contrast, strong highlights · brightness 75% · saturation 72% · contrast 46% · warm 1% / cool 99% · brighter towards: right (2)
- **Palette (measured):** #11c4ff cyan 46%, #31f7ff cyan 22%, #e9ffff light cyan 14%, #7df9ff cyan 9%, #affeff light cyan 4%, #014aff blue 2%

### Lightning orb (money symbol)

`sym11` · skeleton · 68 parts · largest 233×242 · sheet `sheets/sym11.webp`

- **Role:** The value symbol: a blue lightning ball carrying a cash value or a jackpot name (seen with 4.00, MAJOR, 5.00, 3.00 on reel 1).
- **Subject:** A sphere of blue plasma crossed by white lightning.
- **Style:** Painted energy ball, no tile.
- **Rendering:** A 30-frame looping ball, additive glows, orange and blue shock waves and a white starburst.
- **Colour:** Electric blue and cyan; orange shock rings on collect. Measured: #114eff 24%, #218fff 23%, #34c7ff 18%, #e6fcfc 9%.
- **Lighting:** Self-lit.
- **Ambience:** Charged, crackling.
- **Materials:** Plasma, electricity.
- **Variants:** sym11_jp is the jackpot version of the same ball; the values are written over it with the number fonts.
- **Motion:** anticipation, collect, collect2, fall_bg, fall_mg, idle, idle2, multiply and win: the plasma turns, rings burst and dots fly. Spine 3.8.99 skeleton, 25 bones, 21 slots, 9 animations as the file names them: anticipation (1.0 s), collect (1.0 s), collect2 (1.0 s), fall_bg (0.67 s), fall_mg (0.67 s), idle (1.0 s), idle2 (1.0 s), multiply (1.0 s) and 1 more.
- **Construction:** 68 parts: ball frames, glows, shock waves, dots, flares.
- **Skeleton (from the file):** Spine 3.8.99 · 25 bones · 21 slots · animations: anticipation (1.0 s), collect (1.0 s), collect2 (1.0 s), fall_bg (0.67 s), fall_mg (0.67 s), idle (1.0 s), idle2 (1.0 s), multiply (1.0 s), win (1.0 s)
- **Measured:** mid-tone, vivid, cool, high contrast, strong highlights · brightness 59% · saturation 76% · contrast 64% · warm 11% / cool 89% · brighter towards: right (2)
- **Palette (measured):** #114eff blue 24%, #218fff blue 23%, #34c7ff cyan 18%, #e6fcfc light cyan 9%, #9ff0ff light cyan 7%, #69e3ff cyan 6%

### Low symbol K

`sym3` · skeleton · 16 parts · largest 100×100 · sheet `sheets/sym3.webp`

- **Role:** One of the four low-paying card symbols (J, Q, K, A) of the 5x4 reels.
- **Subject:** The letter K as a heavy slab serif capital.
- **Style:** Chrome-violet bevelled capital with a pale pink-white face and a dark brown extruded back, no tile behind it.
- **Rendering:** Glossy metallic gradient from pale pink-white to violet on the face, a thick dark brown extrusion and a thin violet rim; clean vector-like edges.
- **Colour:** Pale magenta-white and violet over near-black brown; the four letters share one colouring. Measured: #fedaff 59%, #2b0b00 23%, #70458f 6%, #7f66d7 4%.
- **Lighting:** Top light on the bevel; a white star glint and a sweep of light are the win effects.
- **Ambience:** Quiet beside the painted gods and beasts, so the high symbols read first.
- **Materials:** Polished chrome or enamel with a purple tint (inference from the gradient).
- **Variants:** Separate shadow (sdw), plain letter, additive letter and short sweep sequences; the letter sits straight on the reel's purple strip.
- **Motion:** One win animation: a light sweep crosses the letter, its thick edge pieces flash and a star glint passes. Spine 3.8.99 skeleton, 6 bones, 18 slots, 1 animations as the file names them: win (1.5 s).
- **Construction:** 16 parts: shadow, letter, additive copy, sweep frames, edge pieces (thick_*), star.
- **Notes:** All four royals are built the same way: one treatment, four outlines; there is no 10.
- **Skeleton (from the file):** Spine 3.8.99 · 6 bones · 18 slots · animations: win (1.5 s)
- **Measured:** bright, saturated, warm and cool mixed, low contrast, strong highlights · brightness 62% · saturation 37% · contrast 23% · warm 55% / cool 15%
- **Palette (measured):** #fedaff light magenta 59%, #2b0b00 black 23%, #70458f purple 6%, #7f66d7 blue 4%, #aea1ea light blue 4%, #9b3f05 brown 2%

### Temple (Scatter)

`sym10` · skeleton · 79 parts · largest 256×256 · sheet `sheets/sym10.webp`

- **Role:** Scatter: three start 8 free spins and pay 2.00 at bet 1.00 (paytable pages 1 and 7).
- **Subject:** A golden Greek temple with columns, steps and a pediment, glowing from inside.
- **Style:** Painted 3D-look building, no tile.
- **Rendering:** Built from separate columns, walls, roof, steps and ceiling so it can rise and shine; light sweeps and a fire glow star on top.
- **Colour:** Orange and gold with near-white highlights. Measured: #fe5108 35%, #fff224 29%, #fda513 14%, #fffff8 11%.
- **Lighting:** Glowing from within and from above; warm rim light round the columns.
- **Ambience:** Sacred, triumphant.
- **Materials:** Gold, marble (inference: rendered as gold).
- **Variants:** Main and free-spins versions of fall and win.
- **Motion:** anticipation, fall, fall_fs, idle, win, win_fs: columns and roof light up, sweep frames cross, a ring and arcs of light rise. Spine 3.8.99 skeleton, 16 bones, 28 slots, 6 animations as the file names them: anticipation (1.0 s), fall (0.5 s), fall_fs (0.5 s), idle (2.67 s), win (1.5 s), win_fs (1.5 s).
- **Construction:** 79 parts: walls, four columns, roof, steps, ceiling, glow copies, light and sweep sequences.
- **Skeleton (from the file):** Spine 3.8.99 · 16 bones · 28 slots · animations: anticipation (1.0 s), fall (0.5 s), fall_fs (0.5 s), idle (2.67 s), win (1.5 s), win_fs (1.5 s)
- **Measured:** bright, vivid, warm, medium contrast, glow or soft effect, strong highlights · brightness 70% · saturation 79% · contrast 51% · warm 100% / cool 0% · brighter towards: top (32), bottom (11), right (1)
- **Palette (measured):** #fe5108 orange 35%, #fff224 gold 29%, #fda513 orange 14%, #fffff8 light gold 11%, #fffb7a gold 5%, #b44605 brown 2%

### Pegasus

`sym_8` · skeleton · 25 parts · largest 164×164 · sheet `sheets/sym_8.webp`

- **Role:** Picture symbol on an orange tile (seen in the base game at rest).
- **Subject:** A white winged horse in gold armour, on a fiery orange tile.
- **Style:** Painted 3D-look creature in a square tile with a thin orange frame.
- **Rendering:** Painterly shading, cut into wings, mane, head, legs, armour and eyelids for animation.
- **Colour:** White and pink on orange-red, gold armour. Measured: #fdd30c 17%, #fdf3e8 15%, #73181b 10%, #e72e04 10%.
- **Lighting:** Warm light from the tile behind; soft shading on the face.
- **Ambience:** Mythic steed of Olympus; heroic.
- **Materials:** Feathers, horse hair, gold armour.
- **Variants:** Wings, mane, ears, eyelids as separate parts.
- **Motion:** One win animation: the wings flap, the mane and forelock sway and the eyes blink. Spine 3.8.99 skeleton, 32 bones, 32 slots, 1 animations as the file names them: win (1.5 s).
- **Construction:** 25 parts: tile, frame, ring, wing left and right, mane, body, armour, leg, head, forelock, ears, eyelids, star.
- **Notes:** The file name has an underscore (sym_8) unlike the other symbols.
- **Skeleton (from the file):** Spine 3.8.99 · 32 bones · 32 slots · animations: win (1.5 s)
- **Measured:** mid-tone, vivid, warm, medium contrast, strong highlights · brightness 62% · saturation 68% · contrast 60% · warm 90% / cool 3% · brighter towards: bottom-right (3), top-right (3), top (1)
- **Palette (measured):** #fdd30c gold 17%, #fdf3e8 light orange 15%, #73181b dark red 10%, #e72e04 red 10%, #fdbf3d orange 8%, #f18205 orange 7%

### Golden trophy cup

`sym5` · skeleton · 21 parts · largest 164×164 · sheet `sheets/sym5.webp`

- **Role:** Picture symbol on a purple tile (seen in the base game at rest).
- **Subject:** A two-handled gold cup with a lightning bolt on its bowl, on a violet tile.
- **Style:** Painted 3D-look object centred on a square tile with a thin glowing frame.
- **Rendering:** Soft painterly shading on a polished bowl; the tile is a radial violet glow; additive light ring behind the cup on a win.
- **Colour:** Gold and orange on vivid violet (#a902fd-range purple read from the sheet). Measured: #ed9bfe 21%, #fde8fc 21%, #690fba 18%, #a13cf5 12%.
- **Lighting:** Lit from above-left; bright speculars on the rim and the bolt.
- **Ambience:** Prize and victory; Olympic trophy read through the Greek theme (inference).
- **Materials:** Polished gold.
- **Variants:** Bowl, handles, rim and a gold-tinted copy of each for the win flash.
- **Motion:** One win animation: the cup pops, a pink light ring and a glint run over it. Spine 3.8.99 skeleton, 17 bones, 31 slots, 1 animations as the file names them: win (1.5 s).
- **Construction:** 21 parts: tile back, frame, ring, bowl pieces and their gold copies, lightning, star.
- **Skeleton (from the file):** Spine 3.8.99 · 17 bones · 31 slots · animations: win (1.5 s)
- **Measured:** mid-tone, saturated, warm and cool mixed, medium contrast, strong highlights · brightness 58% · saturation 60% · contrast 55% · warm 45% / cool 40% · brighter towards: top-left (3), top-right (1), top (1)
- **Palette (measured):** #ed9bfe light purple 21%, #fde8fc light magenta 21%, #690fba purple 18%, #a13cf5 purple 12%, #fef114 gold 6%, #f7a30e orange 3%

### Eagle

`sym7` · skeleton · 21 parts · largest 164×164 · sheet `sheets/sym7.webp`

- **Role:** Picture symbol on a blue tile (seen in the base game at rest).
- **Subject:** A white-headed eagle with gold wings raised, on a sky-blue tile.
- **Style:** Painted 3D-look creature in a square tile with a thin blue frame.
- **Rendering:** Painterly feathers, bright rim light on the wing edges, cut into separate wings, head, torso and gold trim for animation.
- **Colour:** Sky blue and cyan behind gold, brown and white. Measured: #401f31 28%, #06ccfe 18%, #044afd 11%, #ecfdfc 11%.
- **Lighting:** Back-lit by the tile glow; warm key light from the left on the head.
- **Ambience:** Zeus's eagle (inference from the theme); proud and alert.
- **Materials:** Feathers, gold armour trim.
- **Variants:** Head, beak, eyes, eyebrow and wings as separate pieces.
- **Motion:** One win animation: the wings beat, the head turns and the eye blinks (from the bone layout; read from the sheet). Spine 3.8.99 skeleton, 28 bones, 30 slots, 1 animations as the file names them: win (1.5 s).
- **Construction:** 21 parts: tile, frame, ring, wings, head, torso, beak and eye pieces, gold trim, star.
- **Skeleton (from the file):** Spine 3.8.99 · 28 bones · 30 slots · animations: win (1.5 s)
- **Measured:** mid-tone, vivid, warm and cool mixed, medium contrast, strong highlights · brightness 46% · saturation 69% · contrast 54% · warm 33% / cool 58% · brighter towards: top-left (2), top (1), bottom-left (1)
- **Palette (measured):** #401f31 dark magenta 28%, #06ccfe cyan 18%, #044afd blue 11%, #ecfdfc light cyan 11%, #aff2fc light cyan 5%, #691304 dark red 3%

### Low symbol J

`sym1` · skeleton · 13 parts · largest 62×105 · sheet `sheets/sym1.webp`

- **Role:** One of the four low-paying card symbols (J, Q, K, A) of the 5x4 reels.
- **Subject:** The letter J as a heavy slab serif capital.
- **Style:** Chrome-violet bevelled capital with a pale pink-white face and a dark brown extruded back, no tile behind it.
- **Rendering:** Glossy metallic gradient from pale pink-white to violet on the face, a thick dark brown extrusion and a thin violet rim; clean vector-like edges.
- **Colour:** Pale magenta-white and violet over near-black brown; the four letters share one colouring. Measured: #fedcff 57%, #1f0900 25%, #7349a4 8%, #b19bf1 3%.
- **Lighting:** Top light on the bevel; a white star glint and a sweep of light are the win effects.
- **Ambience:** Quiet beside the painted gods and beasts, so the high symbols read first.
- **Materials:** Polished chrome or enamel with a purple tint (inference from the gradient).
- **Variants:** Separate shadow (sdw), plain letter, additive letter and short sweep sequences; the letter sits straight on the reel's purple strip.
- **Motion:** One win animation: a light sweep crosses the letter, its thick edge pieces flash and a star glint passes. Spine 3.8.99 skeleton, 6 bones, 15 slots, 1 animations as the file names them: win (1.5 s).
- **Construction:** 13 parts: shadow, letter, additive copy, sweep frames, edge pieces (thick_*), star.
- **Notes:** All four royals are built the same way: one treatment, four outlines; there is no 10.
- **Skeleton (from the file):** Spine 3.8.99 · 6 bones · 15 slots · animations: win (1.5 s)
- **Measured:** mid-tone, saturated, warm and cool mixed, medium contrast, strong highlights · brightness 61% · saturation 37% · contrast 25% · warm 55% / cool 16%
- **Palette (measured):** #fedcff light magenta 57%, #1f0900 black 25%, #7349a4 purple 8%, #b19bf1 light purple 3%, #8171e2 blue 3%

### Low symbol A

`sym4` · skeleton · 15 parts · largest 100×100 · sheet `sheets/sym4.webp`

- **Role:** One of the four low-paying card symbols (J, Q, K, A) of the 5x4 reels.
- **Subject:** The letter A as a heavy slab serif capital.
- **Style:** Chrome-violet bevelled capital with a pale pink-white face and a dark brown extruded back, no tile behind it.
- **Rendering:** Glossy metallic gradient from pale pink-white to violet on the face, a thick dark brown extrusion and a thin violet rim; clean vector-like edges.
- **Colour:** Pale magenta-white and violet over near-black brown; the four letters share one colouring. Measured: #fddaff 59%, #3d0f00 20%, #70499f 7%, #b1a3ec 4%.
- **Lighting:** Top light on the bevel; a white star glint and a sweep of light are the win effects.
- **Ambience:** Quiet beside the painted gods and beasts, so the high symbols read first.
- **Materials:** Polished chrome or enamel with a purple tint (inference from the gradient).
- **Variants:** Separate shadow (sdw), plain letter, additive letter and short sweep sequences; the letter sits straight on the reel's purple strip.
- **Motion:** One win animation: a light sweep crosses the letter, its thick edge pieces flash and a star glint passes. Spine 3.8.99 skeleton, 6 bones, 17 slots, 1 animations as the file names them: win (1.5 s).
- **Construction:** 15 parts: shadow, letter, additive copy, sweep frames, edge pieces (thick_*), star.
- **Notes:** All four royals are built the same way: one treatment, four outlines; there is no 10.
- **Skeleton (from the file):** Spine 3.8.99 · 6 bones · 17 slots · animations: win (1.5 s)
- **Measured:** bright, saturated, warm and cool mixed, low contrast, strong highlights · brightness 62% · saturation 37% · contrast 24% · warm 55% / cool 16% · brighter towards: top (1)
- **Palette (measured):** #fddaff light magenta 59%, #3d0f00 dark red 20%, #70499f purple 7%, #b1a3ec light blue 4%, #010000 black 4%, #7e73dc blue 3%

### Lightning coin

`sym6` · skeleton · 18 parts · largest 156×154 · sheet `sheets/sym6.webp`

- **Role:** Picture symbol on a green tile (seen in the base game at rest).
- **Subject:** A gold coin rimmed with a Greek-key band, a lightning bolt across its green enamel face, on an emerald tile.
- **Style:** Painted 3D-look medallion on a square tile with a thin frame.
- **Rendering:** Glossy enamel face, engraved meander rim, soft radial tile glow.
- **Colour:** Emerald green, gold and a red-orange bolt. Measured: #f3f7ee 25%, #128249 18%, #431303 8%, #6cfd6c 8%.
- **Lighting:** Top light; a green light ring and a white flare on a win.
- **Ambience:** Divine power as an object; the game's only green symbol.
- **Materials:** Gold, green enamel.
- **Variants:** Coin parts with separate rim, face, bolt and their glow copies.
- **Motion:** One win animation: the coin flips its bolt light and rings flash. Spine 3.8.99 skeleton, 19 bones, 27 slots, 1 animations as the file names them: win (1.5 s).
- **Construction:** 18 parts: tile, frame, ring, coin rim and face, bolt, glows, star.
- **Skeleton (from the file):** Spine 3.8.99 · 19 bones · 27 slots · animations: win (1.5 s)
- **Measured:** bright, vivid, warm and cool mixed, medium contrast, strong highlights · brightness 63% · saturation 61% · contrast 38% · warm 31% / cool 34% · brighter towards: top (2), top-left (2), top-right (2)
- **Palette (measured):** #f3f7ee light green 25%, #128249 dark green 18%, #431303 dark red 8%, #6cfd6c green 8%, #fdef1a gold 6%, #37be40 green 6%


## Characters

Mascots and full-figure character art, as skeletons and as painted poses.

### Zeus apparition

`wild_pack` · skeleton · 59 parts · largest 400×400 · sheet `sheets/wild_pack.webp`

- **Role:** A large burst of Zeus's head (inference: the moment Wilds land or stack, from its name and start animations).
- **Subject:** The blue head of Zeus with his crown, inside a sun-burst of blue rays.
- **Style:** Painted head in an energy burst.
- **Rendering:** Head cut into face, helmet, hair locks, eyebrows, eyes, nose, ears; rays, glow rings and dots in additive blend.
- **Colour:** Cyan and blue only. Measured: #10d5fb 33%, #036feb 22%, #022fae 15%, #e8fdff 9%.
- **Lighting:** Self-lit; the rays come from behind the head.
- **Ambience:** Divine apparition.
- **Materials:** Hair, electricity, light.
- **Variants:** start (4.0 s) and start2 (2.83 s).
- **Motion:** The head grows out of a flash, holds in a ray burst and fades to a ring (motion sheet). Spine 3.8.99 skeleton, 58 bones, 41 slots, 2 animations as the file names them: start (4.0 s), start2 (2.83 s).
- **Construction:** 59 parts.
- **Notes:** Six parts named in the skeleton are not in its atlas (render_spine reported them).
- **Skeleton (from the file):** Spine 3.8.99 · 58 bones · 41 slots · animations: start (4.0 s), start2 (2.83 s)
- **Measured:** mid-tone, vivid, cool, high contrast, strong highlights · brightness 55% · saturation 83% · contrast 62% · warm 0% / cool 100% · brighter towards: right (9), top-right (7), top-left (6)
- **Palette (measured):** #10d5fb cyan 33%, #036feb blue 22%, #022fae blue 15%, #e8fdff light cyan 9%, #98f6fe light cyan 7%, #56eefd cyan 5%

### Zeus's fist

`fake_collect` · skeleton · 219 parts · largest 400×900 · sheet `sheets/fake_collect.webp`

- **Role:** The game's mascot above the logo: a raised fist that grows in six power levels and strikes when the bonus collects (seen in violet above the logo in the base game).
- **Subject:** A clenched fist, violet chrome at level 1, crackling with gold lightning as it rises to level 6, where it turns gold.
- **Style:** Painted 3D-look hand, glossy, with electricity in additive blend.
- **Rendering:** The hand is cut finger by finger (thumb, pointer, middle, ring, little) in violet and gold versions with sweep and idle glow sequences.
- **Colour:** Violet and lilac at rest; orange-gold lightning; gold at level 6. Measured: #fe8003 28%, #f8f6fb 27%, #5c31f7 5%, #c3bfff 5%.
- **Lighting:** Rim-lit in white and violet; lightning lights it from within at higher levels.
- **Ambience:** Clenched power waiting to be released.
- **Materials:** Chrome-like violet metal, gold metal, electricity.
- **Variants:** Six levels; black and gold finger sets; lightning widens with each level (motion sheet).
- **Motion:** 21 animations: an idle and an impact per level and evolutions from each level to the next and to level 6; the lightning arms lengthen level by level. Spine 3.8.99 skeleton, 29 bones, 34 slots, 21 animations as the file names them: lvl_1_idle (3.0 s), lvl_1_impact (3.0 s), lvl_1_to_lvl_2_evolution (3.0 s), lvl_1_to_lvl_6_evolution (3.0 s), lvl_2_idle (3.0 s), lvl_2_impact (3.0 s), lvl_2_to_lvl_3_evolution (3.0 s), lvl_2_to_lvl_6_evolution (3.0 s) and 13 more.
- **Construction:** 219 parts: fingers and hand in two metals, sweep, electric, impact and lightning sequences.
- **Notes:** Sorted under Characters: the game has no full figure in its base game and the fist stands in for Zeus.
- **Skeleton (from the file):** Spine 3.8.99 · 29 bones · 34 slots · animations: lvl_1_idle (3.0 s), lvl_1_impact (3.0 s), lvl_1_to_lvl_2_evolution (3.0 s), lvl_1_to_lvl_6_evolution (3.0 s), lvl_2_idle (3.0 s), lvl_2_impact (3.0 s), lvl_2_to_lvl_3_evolution (3.0 s), lvl_2_to_lvl_6_evolution (3.0 s), lvl_3_idle (3.0 s), lvl_3_impact (3.0 s), lvl_3_to_lvl_4_evolution (3.0 s), lvl_3_to_lvl_6_evolution (3.0 s), lvl_4_idle (3.0 s), lvl_4_impact (3.0 s), lvl_4_to_lvl_5_evolution (3.0 s), lvl_4_to_lvl_6_evolution (3.0 s), lvl_5_idle (3.0 s), lvl_5_impact (3.0 s), lvl_5_to_lvl_6_evolution (3.0 s), lvl_6_idle (3.0 s), lvl_6_impact (3.0 s)
- **Measured:** bright, saturated, warm and cool mixed, medium contrast, glow or soft effect, strong highlights · brightness 67% · saturation 59% · contrast 55% · warm 58% / cool 37% · brighter towards: top (19), top-right (7), top-left (7)
- **Palette (measured):** #fe8003 orange 28%, #f8f6fb light purple 27%, #5c31f7 blue 5%, #c3bfff light blue 5%, #ffc217 orange 5%, #f973ff magenta 4%

### Zeus of lightning

`end_bonus_game` · skeleton · 141 parts · largest 400×252 · sheet `sheets/end_bonus_game.webp`

- **Role:** The full figure of Zeus that rises over the board when the bonus game is triggered (seen in play, in blue, between the trigger spin and the BONUS GAME card; the file name says end_bonus_game).
- **Subject:** Zeus as a standing figure made of electricity, arms raised with lightning in both hands.
- **Style:** Silhouette figure in light, no painted detail.
- **Rendering:** Body cut into head, beard, shoulders, forearms, hands, hip, legs and loincloth in blue and gold copies; lightning and electricity sequences.
- **Colour:** Blue and cyan in one version, gold and orange-red in the other. Measured: #f2fbe9 32%, #efcb3c 17%, #51d9ee 13%, #fd5830 6%.
- **Lighting:** Self-lit.
- **Ambience:** Climactic, godlike.
- **Materials:** Electricity.
- **Variants:** Blue and gold versions, each for landscape and portrait.
- **Motion:** Each version: a spark, a flash, then the figure forms, raises its arms and flares (2.67 s, motion sheet). Spine 3.8.99 skeleton, 166 bones, 132 slots, 4 animations as the file names them: portrait/blue (2.67 s), landscape/blue (2.67 s), portrait/gold (2.67 s), landscape/gold (2.67 s).
- **Construction:** 141 parts.
- **Notes:** The assembled frame shows the first flash, not the figure; the motion sheet shows it.
- **Skeleton (from the file):** Spine 3.8.99 · 166 bones · 132 slots · animations: portrait/blue (2.67 s), landscape/blue (2.67 s), portrait/gold (2.67 s), landscape/gold (2.67 s)
- **Measured:** bright, saturated, warm and cool mixed, medium contrast, strong highlights · brightness 76% · saturation 51% · contrast 32% · warm 50% / cool 49% · brighter towards: top (1), bottom-right (1), right (1)
- **Palette (measured):** #f2fbe9 light green 32%, #efcb3c gold 17%, #51d9ee cyan 13%, #fd5830 red 6%, #f9f096 light gold 5%, #a4f4f5 light cyan 4%


## Logo and title

The game's own wordmark.

### ZEUS POWER logo

`logo_anim` · skeleton · 38 parts · largest 250×114 · sheet `sheets/logo_anim.webp`

- **Role:** Game logo above the jackpot plates (seen in the base game).
- **Subject:** ZEUS in jagged gold-yellow capitals over POWER in lilac-white capitals, with lightning around.
- **Style:** Display lettering with thick bevels and extrusions.
- **Rendering:** Gold path and bevel layers for ZEUS, violet path and bevel for POWER, additive lightning and shine sequences.
- **Colour:** Gold and orange over violet and white. Measured: #fefefe 57%, #fdf409 9%, #140211 8%, #5a1003 6%.
- **Lighting:** Top light; shine sweeps cross each word.
- **Ambience:** Bold, electric.
- **Materials:** Gold, chrome.
- **Variants:** Separate words so each can sweep.
- **Motion:** idle (3.0 s) with lightning crawling over the letters; impact (0.67 s). Spine 3.8.99 skeleton, 12 bones, 31 slots, 2 animations as the file names them: idle (3.0 s), impact (0.67 s).
- **Construction:** 38 parts: word layers, bevels, glow, shine sequences, lightning, star.
- **Skeleton (from the file):** Spine 3.8.99 · 12 bones · 31 slots · animations: idle (3.0 s), impact (0.67 s)
- **Measured:** bright, saturated, warm and cool mixed, medium contrast, strong highlights · brightness 74% · saturation 38% · contrast 30% · warm 32% / cool 25% · brighter towards: bottom (1), top-right (1)
- **Palette (measured):** #fefefe light purple 57%, #fdf409 gold 9%, #140211 black 8%, #5a1003 dark red 6%, #2c0e62 dark purple 4%, #971504 red 2%


## Win celebrations and banners

Big-win tiers, feature intro and outro banners, prize bursts.

### Big win coins

`bigwin-coin` · atlas · 30 parts · largest 199×199 · sheet `sheets/bigwin-coin.webp`

- **Role:** Coins flying in big wins.
- **Subject:** A gold coin with a lightning bolt.
- **Style:** 3D-look.
- **Rendering:** 30-frame turn.
- **Colour:** Gold and brown. Measured: #fef10a 38%, #692800 24%, #bc4800 14%, #f59903 12%.
- **Materials:** Gold.
- **Motion:** The coin turns.
- **Construction:** 30 frames.
- **Measured:** mid-tone, vivid, warm, high contrast, hard-edged, strong highlights · brightness 55% · saturation 98% · contrast 77% · warm 100% / cool 0% · brighter towards: bottom-left (5), bottom-right (3), top-left (3)
- **Palette (measured):** #fef10a gold 38%, #692800 brown 24%, #bc4800 brown 14%, #f59903 orange 12%, #e66500 orange 7%, #230d00 black 5%

### Extra spins numbers

`freespins-extraNumber` · atlas · 2 parts · largest 179×142 · sheet `sheets/freespins-extraNumber.webp`

- **Role:** +8 and +3.
- **Subject:** Numbers.
- **Style:** Display.
- **Colour:** Gold and red. Measured: #5c0200 33%, #fdfdfb 26%, #ffe802 17%, #c10a00 8%.
- **Construction:** 2 parts.
- **Measured:** mid-tone, vivid, warm, high contrast, strong highlights · brightness 56% · saturation 69% · contrast 94% · warm 100% / cool 0% · brighter towards: top (2)
- **Palette (measured):** #5c0200 dark red 33%, #fdfdfb light yellow 26%, #ffe802 gold 17%, #c10a00 red 8%, #fffe55 gold 7%, #fa1e00 red 2%

### Jackpot plates (flat)

`main-jackpots` · atlas · 2 parts · largest 720×195 · sheet `sheets/main-jackpots.webp`

- **Role:** Flat pictures of the jackpot column in both orientations.
- **Subject:** The stacked plates ROYAL, GRAND, MAJOR, MIDI, MINOR, MINI.
- **Style:** Painted UI.
- **Colour:** Gold, red, violet, teal. Measured: #600d03 23%, #ae2805 14%, #053310 10%, #e08917 10%.
- **Variants:** Vertical and horizontal.
- **Construction:** 2 parts.
- **Measured:** mid-tone, vivid, warm and cool mixed, high contrast, hard-edged · brightness 31% · saturation 87% · contrast 73% · warm 59% / cool 35% · brighter towards: top (1), top-left (1)
- **Palette (measured):** #600d03 dark red 23%, #ae2805 red 14%, #053310 black 10%, #e08917 orange 10%, #531469 dark purple 7%, #065d68 dark cyan 5%

### Jackpot orb burst

`jackpot_popup` · skeleton · 117 parts · largest 200×200 · sheet `sheets/jackpot_popup.webp`

- **Role:** The blue lightning ball that announces a jackpot.
- **Subject:** A plasma sphere with arcs.
- **Style:** Effect.
- **Rendering:** Ball frames and electricity sequences.
- **Colour:** Cyan and blue. Measured: #11c2ff 44%, #39f5ff 21%, #e8ffff 12%, #1f66ff 10%.
- **Lighting:** Self-lit.
- **Materials:** Plasma.
- **Variants:** Plain and multiplier starts.
- **Motion:** start, start_multiplier. Spine 3.8.99 skeleton, 29 bones, 26 slots, 2 animations as the file names them: start (2.83 s), start_multiplier (2.83 s).
- **Construction:** 117 parts.
- **Notes:** Not reached in play.
- **Skeleton (from the file):** Spine 3.8.99 · 29 bones · 26 slots · animations: start (2.83 s), start_multiplier (2.83 s)
- **Measured:** bright, vivid, cool, medium contrast, strong highlights · brightness 71% · saturation 74% · contrast 48% · warm 0% / cool 100% · brighter towards: right (3), left (2)
- **Palette (measured):** #11c2ff cyan 44%, #39f5ff cyan 21%, #e8ffff light cyan 12%, #1f66ff blue 10%, #8cf9ff light cyan 8%, #b7feff light cyan 2%

### FREE SPINS banner

`add_fs` · skeleton · 8 parts · largest 599×106 · sheet `sheets/add_fs.webp`

- **Role:** Banner for added free spins.
- **Subject:** FREE SPINS lettering.
- **Style:** Display lettering.
- **Colour:** Gold and red. Measured: #fbfbfa 37%, #650100 15%, #fef308 14%, #c40c01 8%.
- **Motion:** start, loop, end. Spine 3.8.99 skeleton, 16 bones, 15 slots, 3 animations as the file names them: add_fs_end (0.5 s), add_fs_loop (1.5 s), add_fs_start (1.0 s).
- **Construction:** 8 parts.
- **Notes:** Free spins not reached in play.
- **Skeleton (from the file):** Spine 3.8.99 · 16 bones · 15 slots · animations: add_fs_end (0.5 s), add_fs_loop (1.5 s), add_fs_start (1.0 s)
- **Measured:** bright, saturated, warm and cool mixed, medium contrast, strong highlights · brightness 65% · saturation 60% · contrast 52% · warm 59% / cool 5% · brighter towards: top (3)
- **Palette (measured):** #fbfbfa white 37%, #650100 dark red 15%, #fef308 gold 14%, #c40c01 red 8%, #f32b03 red 6%, #fea10b orange 5%

### Bonus start strike

`start_bonus_game` · skeleton · 49 parts · largest 400×400 · sheet `sheets/start_bonus_game.webp`

- **Role:** The strike that starts the bonus.
- **Subject:** The golden fist with ZEUS POWER and lightning in a fire burst.
- **Style:** Effect.
- **Colour:** Gold and orange. Measured: #fdfdfa 22%, #fee90a 21%, #f96102 19%, #641001 8%.
- **Ambience:** Explosive.
- **Motion:** start (3.0 s). Spine 3.8.99 skeleton, 32 bones, 35 slots, 1 animations as the file names them: start (3.0 s).
- **Construction:** 49 parts.
- **Skeleton (from the file):** Spine 3.8.99 · 32 bones · 35 slots · animations: start (3.0 s)
- **Measured:** bright, vivid, warm, high contrast, strong highlights · brightness 65% · saturation 70% · contrast 64% · warm 83% / cool 14% · brighter towards: top (6)
- **Palette (measured):** #fdfdfa light yellow 22%, #fee90a gold 21%, #f96102 orange 19%, #641001 dark red 8%, #fb9f0b orange 5%, #fef15b gold 4%

### BONUS GAME card

`intro_bonus` · skeleton · 123 parts · largest 288×310 · sheet `sheets/intro_bonus.webp`

- **Role:** Card that opens the bonus game.
- **Subject:** BONUS GAME title, the board and wheel, a 40 counter and ROYAL JACKPOT 10000x.
- **Style:** Composite.
- **Colour:** Gold, red, blue. Measured: #fbfcf9 18%, #5d0e06 16%, #fef00e 13%, #f0660a 9%.
- **Variants:** Blue and red, landscape and portrait.
- **Motion:** 4.33 s each. Spine 3.8.99 skeleton, 426 bones, 417 slots, 4 animations as the file names them: blue_landscape (4.33 s), blue_portrait (4.33 s), red_landscape (4.33 s), red_portrait (4.33 s).
- **Construction:** 123 parts.
- **Notes:** 18 parts named in the skeleton are not in its atlas.
- **Skeleton (from the file):** Spine 3.8.99 · 426 bones · 417 slots · animations: blue_landscape (4.33 s), blue_portrait (4.33 s), red_landscape (4.33 s), red_portrait (4.33 s)
- **Measured:** mid-tone, vivid, warm, high contrast, strong highlights · brightness 59% · saturation 71% · contrast 62% · warm 81% / cool 16% · brighter towards: top (4), right (4), bottom-right (2)
- **Palette (measured):** #fbfcf9 light green 18%, #5d0e06 dark red 16%, #fef00e gold 13%, #f0660a orange 9%, #f8a314 orange 6%, #ef1502 red 6%

### Opening feature card

`feature_preview` · skeleton · 372 parts · largest 448×325 · sheet `sheets/feature_preview.webp`

- **Role:** The card shown when the game opens: free spins, the bonus game and the ROYAL JACKPOT 10000x.
- **Subject:** The ZEUS POWER logo over three panels: FREE SPINS with symbols, the bonus board with the power wheel, ROYAL JACKPOT 10000x.
- **Style:** Composite of the game's own art.
- **Rendering:** Many layers, lightning and glow sequences.
- **Colour:** Cyan, blue and gold. Measured: #15bdfe 17%, #f2fdfb 16%, #fee609 13%, #2466fe 9%.
- **Ambience:** Promise.
- **Variants:** Landscape and portrait.
- **Motion:** blue_landscape, blue_portrait (8.0 s). Spine 3.8.99 skeleton, 329 bones, 328 slots, 2 animations as the file names them: blue_landscape (8.0 s), blue_portrait (8.0 s).
- **Construction:** 372 parts.
- **Skeleton (from the file):** Spine 3.8.99 · 329 bones · 328 slots · animations: blue_landscape (8.0 s), blue_portrait (8.0 s)
- **Measured:** bright, vivid, warm and cool mixed, medium contrast, strong highlights · brightness 66% · saturation 70% · contrast 55% · warm 42% / cool 56% · brighter towards: left (4), top (4), right (4)
- **Palette (measured):** #15bdfe cyan 17%, #f2fdfb light cyan 16%, #fee609 gold 13%, #2466fe blue 9%, #5eedff cyan 7%, #a0f7ff light cyan 6%

### NICE and GREAT

`nice_great` · skeleton · 46 parts · largest 335×116 · sheet `sheets/nice_great.webp`

- **Role:** Small win titles.
- **Subject:** NICE in violet and white, GREAT in gold and red, on a blue flash.
- **Style:** Display lettering.
- **Rendering:** Gradients with glow.
- **Colour:** Violet, gold, red, blue. Measured: #2f71ff 16%, #6a0100 13%, #f0f8fc 12%, #fef805 10%.
- **Variants:** Two words.
- **Motion:** great, nice, loop. Spine 3.8.99 skeleton, 23 bones, 17 slots, 3 animations as the file names them: great (1.5 s), loop (1.5 s), nice (1.5 s).
- **Construction:** 46 parts.
- **Skeleton (from the file):** Spine 3.8.99 · 23 bones · 17 slots · animations: great (1.5 s), loop (1.5 s), nice (1.5 s)
- **Measured:** mid-tone, vivid, warm and cool mixed, high contrast, strong highlights · brightness 47% · saturation 78% · contrast 78% · warm 38% / cool 62% · brighter towards: top (3), right (1), left (1)
- **Palette (measured):** #2f71ff blue 16%, #6a0100 dark red 13%, #f0f8fc light blue 12%, #fef805 gold 10%, #390164 dark purple 8%, #ec0a00 red 7%

### 8 FREE SPINS card

`intro_mg_to_fs_anim` · skeleton · 30 parts · largest 300×300 · sheet `sheets/intro_mg_to_fs_anim.webp`

- **Role:** Card that opens the free spins.
- **Subject:** 8 FREE SPINS over the symbols: Zeus, temple, orbs, fist, pegasus, eagle, coin, cup.
- **Style:** Composite.
- **Colour:** Gold, red, blue. Measured: #fafdfb 24%, #fef40a 12%, #600702 11%, #387dff 10%.
- **Variants:** Landscape and portrait.
- **Motion:** start, loop, end. Spine 3.8.99 skeleton, 26 bones, 41 slots, 6 animations as the file names them: portrait/end (1.33 s), landscape/end (1.33 s), portrait/loop (2.0 s), landscape/loop (2.0 s), portrait/start (1.33 s), landscape/start (1.33 s).
- **Construction:** 30 parts.
- **Notes:** Not reached in play.
- **Skeleton (from the file):** Spine 3.8.99 · 26 bones · 41 slots · animations: portrait/end (1.33 s), landscape/end (1.33 s), portrait/loop (2.0 s), landscape/loop (2.0 s), portrait/start (1.33 s), landscape/start (1.33 s)
- **Measured:** bright, vivid, warm and cool mixed, high contrast, strong highlights · brightness 64% · saturation 64% · contrast 65% · warm 50% / cool 47% · brighter towards: top (5), top-left (1), right (1)
- **Palette (measured):** #fafdfb light green 24%, #fef40a gold 12%, #600702 dark red 11%, #387dff blue 10%, #13e0fe cyan 5%, #fcf4a7 light gold 2%

### Jackpot titles

`titles` · skeleton · 21 parts · largest 347×145 · sheet `sheets/titles.webp`

- **Role:** Titles of a jackpot award.
- **Subject:** GRAND, MAJOR, MIDI, MINOR, MINI in heavy lettering.
- **Style:** Display lettering with strokes and glows.
- **Colour:** Orange, magenta, blue, teal, green. Measured: #ffffff 35%, #001519 18%, #27000f 17%, #01f4f2 5%.
- **Variants:** One per jackpot.
- **Motion:** grand, major, midi, mini, minor. Spine 3.8.99 skeleton, 8 bones, 27 slots, 5 animations as the file names them: grand (1.0 s), major (1.0 s), midi (1.0 s), mini (1.0 s), minor (1.0 s).
- **Construction:** 21 parts.
- **Notes:** Not reached in play.
- **Skeleton (from the file):** Spine 3.8.99 · 8 bones · 27 slots · animations: grand (1.0 s), major (1.0 s), midi (1.0 s), mini (1.0 s), minor (1.0 s)
- **Measured:** mid-tone, vivid, warm and cool mixed, medium contrast, hard-edged, strong highlights · brightness 53% · saturation 60% · contrast 27% · warm 20% / cool 35% · brighter towards: top (2)
- **Palette (measured):** #ffffff light gold 35%, #001519 black 18%, #27000f black 17%, #01f4f2 cyan 5%, #f97cfe magenta 3%, #00bc9b cyan 2%

### Big win titles

`big_win` · skeleton · 99 parts · largest 440×285 · sheet `sheets/big_win.webp`

- **Role:** Big win banners in eight rising tiers.
- **Subject:** THUNDER WIN and the words FLASH, STORM, DIVINE, MYTHIC, BONUS, TOTAL and ROYAL JACKPOT, with golden fists and fire rings.
- **Style:** Heavy display lettering with bevels, extrusions and glows.
- **Rendering:** Gold-yellow faces with red extrusions; violet-white for WIN; shock-wave rings and flares.
- **Colour:** Gold, red and orange with violet and blue accents. Measured: #feef09 19%, #fafcf9 18%, #4d0201 10%, #f52b03 10%.
- **Lighting:** Lit from the front; white glow behind.
- **Ambience:** Loud, triumphant.
- **Materials:** Gold, fire, electricity.
- **Variants:** Eight tiers (lvl_1 to lvl_8).
- **Motion:** Each tier: start, loop, end. Spine 3.8.99 skeleton, 59 bones, 75 slots, 24 animations as the file names them: lvl_1_end (1.83 s), lvl_1_loop (2.0 s), lvl_1_start (2.0 s), lvl_2_end (1.83 s), lvl_2_loop (2.0 s), lvl_2_start (2.0 s), lvl_3_end (1.83 s), lvl_3_loop (2.0 s) and 16 more.
- **Construction:** 99 parts.
- **Notes:** BONUS WIN 31.54 and 190.25 seen in play, with the fist and flying coins; THUNDER WIN tiers not reached.
- **Skeleton (from the file):** Spine 3.8.99 · 59 bones · 75 slots · animations: lvl_1_end (1.83 s), lvl_1_loop (2.0 s), lvl_1_start (2.0 s), lvl_2_end (1.83 s), lvl_2_loop (2.0 s), lvl_2_start (2.0 s), lvl_3_end (1.83 s), lvl_3_loop (2.0 s), lvl_3_start (2.0 s), lvl_4_end (1.83 s), lvl_4_loop (2.0 s), lvl_4_start (2.0 s), lvl_5_end (1.83 s), lvl_5_loop (2.0 s), lvl_5_start (2.0 s), lvl_6_end (1.83 s), lvl_6_loop (2.0 s), lvl_6_start (2.0 s), lvl_7_end (1.83 s), lvl_7_loop (2.0 s), lvl_7_start (2.0 s), lvl_8_end (1.83 s), lvl_8_loop (2.0 s), lvl_8_start (2.0 s)
- **Measured:** mid-tone, vivid, warm, medium contrast, strong highlights · brightness 60% · saturation 74% · contrast 59% · warm 80% / cool 16% · brighter towards: top (19), right (2), bottom-left (1)
- **Palette (measured):** #feef09 gold 19%, #fafcf9 light green 18%, #4d0201 dark red 10%, #f52b03 red 10%, #fda309 orange 8%, #a60a01 red 8%

### Big win burst

`bigwin_nice_great` · skeleton · 81 parts · largest 258×140 · sheet `sheets/bigwin_nice_great.webp`

- **Role:** The energy burst behind big win titles.
- **Subject:** A blue or orange electric flash.
- **Style:** Effect.
- **Rendering:** Additive electricity sequences and glows.
- **Colour:** Blue or orange. Measured: #2d6fff 32%, #ff6600 20%, #ffc201 10%, #eefefc 6%.
- **Lighting:** Self-lit.
- **Materials:** Electricity.
- **Variants:** Blue and red loops, versions for tiers 6-7 and 8.
- **Motion:** loop_b, loop_b_el, loop_r, loop_r_el, loop_r_lvl6-7, loop_r_lvl8. Spine 3.8.99 skeleton, 52 bones, 30 slots, 6 animations as the file names them: loop_b (1.5 s), loop_b_el (1.5 s), loop_r (1.5 s), loop_r_el (1.5 s), loop_r_lvl6-7 (1.5 s), loop_r_lvl8 (1.5 s).
- **Construction:** 81 parts.
- **Skeleton (from the file):** Spine 3.8.99 · 52 bones · 30 slots · animations: loop_b (1.5 s), loop_b_el (1.5 s), loop_r (1.5 s), loop_r_el (1.5 s), loop_r_lvl6-7 (1.5 s), loop_r_lvl8 (1.5 s)
- **Measured:** mid-tone, vivid, warm and cool mixed, medium contrast, glow or soft effect, strong highlights · brightness 57% · saturation 81% · contrast 50% · warm 36% / cool 63% · brighter towards: right (1), left (1)
- **Palette (measured):** #2d6fff blue 32%, #ff6600 orange 20%, #ffc201 gold 10%, #eefefc light cyan 6%, #96f3ff light cyan 5%, #fff583 light gold 2%

### Jackpot plates, portrait

`jackpots_panel_portrait` · skeleton · 52 parts · largest 225×129 · sheet `sheets/jackpots_panel_portrait.webp`

- **Role:** As the landscape plates for the portrait layout.
- **Subject:** As jackpots_panel_landscape.
- **Style:** As landscape.
- **Rendering:** As landscape.
- **Colour:** As landscape. Measured: #0569ff 25%, #f3fdfe 11%, #0faaff 10%, #2c0809 9%.
- **Motion:** 19 animations. Spine 3.8.99 skeleton, 71 bones, 63 slots, 19 animations as the file names them: 1_lvl_loop (2.0 s), 1_lvl_static (0.0 s), 2_lvl_loop (1.33 s), 3_lvl_loop (1.0 s), grand_static (0.0 s), grand_win (1.0 s), grand_win_fire (2.97 s), major_static (0.0 s) and 11 more.
- **Construction:** 52 parts.
- **Notes:** Portrait layout not captured.
- **Skeleton (from the file):** Spine 3.8.99 · 71 bones · 63 slots · animations: 1_lvl_loop (2.0 s), 1_lvl_static (0.0 s), 2_lvl_loop (1.33 s), 3_lvl_loop (1.0 s), grand_static (0.0 s), grand_win (1.0 s), grand_win_fire (2.97 s), major_static (0.0 s), major_win (1.0 s), major_win_fire (3.0 s), midi_static (0.0 s), midi_win (1.0 s), midi_win_fire (3.0 s), mini_static (0.0 s), mini_win (1.0 s), mini_win_fire (3.0 s), minor_static (0.0 s), minor_win (1.0 s), minor_win_fire (3.0 s)
- **Measured:** mid-tone, vivid, cool, high contrast, strong highlights · brightness 55% · saturation 80% · contrast 63% · warm 25% / cool 71% · brighter towards: bottom (1), top-left (1)
- **Palette (measured):** #0569ff blue 25%, #f3fdfe light cyan 11%, #0faaff blue 10%, #2c0809 black 9%, #feea05 gold 7%, #1fe3fc cyan 6%

### Jackpot plates, landscape

`jackpots_panel_landscape` · skeleton · 60 parts · largest 164×164 · sheet `sheets/jackpots_panel_landscape.webp`

- **Role:** The plates ROYAL, GRAND, MAJOR, MIDI, MINOR, MINI at the left of the screen (seen in play).
- **Subject:** Bevelled plates with lightning-bolt ends and coloured names.
- **Style:** Painted UI plates.
- **Rendering:** Gold frames, coloured glass, name lettering, additive win fire.
- **Colour:** Gold, red, magenta, cyan, teal and green: one colour per jackpot. Measured: #0469ff 16%, #981d03 15%, #fce80d 12%, #081022 8%.
- **Lighting:** Top light.
- **Ambience:** Rich.
- **Materials:** Gold, glass.
- **Variants:** Five jackpots plus ROYAL.
- **Motion:** 19 animations: statics, levels and a win and win-fire per jackpot. Spine 3.8.99 skeleton, 72 bones, 76 slots, 19 animations as the file names them: 1_lvl_loop (2.0 s), 1_lvl_static (0.0 s), 2_lvl_loop (1.33 s), 3_lvl_loop (1.0 s), grand_static (0.0 s), grand_win (1.0 s), grand_win_fire (2.97 s), major_static (0.0 s) and 11 more.
- **Construction:** 60 parts.
- **Skeleton (from the file):** Spine 3.8.99 · 72 bones · 76 slots · animations: 1_lvl_loop (2.0 s), 1_lvl_static (0.0 s), 2_lvl_loop (1.33 s), 3_lvl_loop (1.0 s), grand_static (0.0 s), grand_win (1.0 s), grand_win_fire (2.97 s), major_static (0.0 s), major_win (1.0 s), major_win_fire (3.0 s), midi_static (0.0 s), midi_win (1.0 s), midi_win_fire (3.0 s), mini_static (0.0 s), mini_win (1.0 s), mini_win_fire (3.0 s), minor_static (0.0 s), minor_win (1.0 s), minor_win_fire (2.97 s)
- **Measured:** mid-tone, vivid, warm and cool mixed, medium contrast, strong highlights · brightness 48% · saturation 86% · contrast 58% · warm 44% / cool 53% · brighter towards: bottom (7), top (2), top-left (1)
- **Palette (measured):** #0469ff blue 16%, #981d03 red 15%, #fce80d gold 12%, #081022 black 8%, #f2fdfe light cyan 7%, #0faaff blue 7%


## Effects

Frame sequences, glows, particles and transitions.

### Wild reel glow

`glow_reel_wp` · skeleton · 22 parts · largest 570×41 · sheet `sheets/glow_reel_wp.webp`

- **Role:** Blue glow around a reel of Wilds (inference from wp: wild pack).
- **Subject:** A rectangle of blue energy.
- **Style:** Effect.
- **Colour:** Blue. Measured: #1647f9 42%, #000315 20%, #339aff 13%, #020d5c 9%.
- **Materials:** Energy.
- **Motion:** loop. Spine 3.8.99 skeleton, 22 bones, 18 slots, 1 animations as the file names them: loop (1.33 s).
- **Construction:** 22 parts.
- **Skeleton (from the file):** Spine 3.8.99 · 22 bones · 18 slots · animations: loop (1.33 s)
- **Measured:** dark, vivid, cool, medium contrast, glow or soft effect · brightness 26% · saturation 86% · contrast 57% · warm 0% / cool 100% · brighter towards: right (15)
- **Palette (measured):** #1647f9 blue 42%, #000315 black 20%, #339aff blue 13%, #020d5c dark blue 9%, #051aad blue 9%, #5dd2ff cyan 4%

### Blue flash

`fx_loop` · skeleton · 40 parts · largest 258×140 · sheet `sheets/fx_loop.webp`

- **Role:** A blue electric flash.
- **Subject:** A burst with arcs.
- **Style:** Effect.
- **Colour:** Blue and cyan. Measured: #3072ff 50%, #4fe5ff 13%, #4cabff 8%, #e8feff 8%.
- **Materials:** Electricity.
- **Motion:** loop. Spine 3.8.99 skeleton, 11 bones, 7 slots, 1 animations as the file names them: loop (1.5 s).
- **Construction:** 40 parts.
- **Skeleton (from the file):** Spine 3.8.99 · 11 bones · 7 slots · animations: loop (1.5 s)
- **Measured:** mid-tone, vivid, cool, medium contrast, glow or soft effect, strong highlights · brightness 54% · saturation 74% · contrast 54% · warm 0% / cool 99% · brighter towards: right (1), left (1)
- **Palette (measured):** #3072ff blue 50%, #4fe5ff cyan 13%, #4cabff blue 8%, #e8feff light cyan 8%, #004bc7 blue 7%, #9ff5ff light cyan 6%

### Fire trails

`trails_main` · skeleton · 26 parts · largest 70×375 · sheet `sheets/trails_main.webp`

- **Role:** Trails that carry values in the base game.
- **Subject:** A streak of fire.
- **Style:** Effect.
- **Colour:** Orange and red. Measured: #ffa908 39%, #ff4d1d 23%, #fffff6 14%, #ffe91b 11%.
- **Materials:** Fire.
- **Motion:** One animation per path. Spine 3.8.99 skeleton, 19 bones, 2 slots, 40 animations as the file names them: portrait/trail1_1 (0.83 s), landsape/trail1_1 (0.83 s), portrait/trail1_2 (0.83 s), landsape/trail1_2 (0.83 s), portrait/trail1_3 (0.83 s), landsape/trail1_3 (0.83 s), portrait/trail1_4 (0.83 s), landsape/trail1_4 (0.83 s) and 32 more.
- **Construction:** 26 parts.
- **Skeleton (from the file):** Spine 3.8.99 · 19 bones · 2 slots · animations: portrait/trail1_1 (0.83 s), landsape/trail1_1 (0.83 s), portrait/trail1_2 (0.83 s), landsape/trail1_2 (0.83 s), portrait/trail1_3 (0.83 s), landsape/trail1_3 (0.83 s), portrait/trail1_4 (0.83 s), landsape/trail1_4 (0.83 s), portrait/trail1_5 (0.83 s), landsape/trail1_5 (0.83 s), portrait/trail2_1 (0.83 s), landsape/trail2_1 (0.83 s), portrait/trail2_2 (0.83 s), landsape/trail2_2 (0.83 s), portrait/trail2_3 (0.83 s), landsape/trail2_3 (0.83 s), portrait/trail2_4 (0.83 s), landsape/trail2_4 (0.83 s), portrait/trail2_5 (0.83 s), landsape/trail2_5 (0.83 s), portrait/trail3_1 (0.83 s), landsape/trail3_1 (0.83 s), portrait/trail3_2 (0.83 s), landsape/trail3_2 (0.83 s), portrait/trail3_3 (0.83 s), landsape/trail3_3 (0.83 s), portrait/trail3_4 (0.83 s), landsape/trail3_4 (0.83 s), portrait/trail3_5 (0.83 s), landsape/trail3_5 (0.83 s), portrait/trail4_1 (0.83 s), landsape/trail4_1 (0.83 s), portrait/trail4_2 (0.83 s), landsape/trail4_2 (0.83 s), portrait/trail4_3 (0.83 s), landsape/trail4_3 (0.83 s), portrait/trail4_4 (0.83 s), landsape/trail4_4 (0.83 s), portrait/trail4_5 (0.83 s), landsape/trail4_5 (0.83 s)
- **Measured:** bright, vivid, warm, medium contrast, strong highlights · brightness 72% · saturation 76% · contrast 56% · warm 100% / cool 0% · brighter towards: bottom (1)
- **Palette (measured):** #ffa908 orange 39%, #ff4d1d red 23%, #fffff6 light gold 14%, #ffe91b gold 11%, #fff267 gold 10%, #fffdaf light gold 2%

### Explosion

`explosion_main` · skeleton · 3 parts · largest 200×200 · sheet `sheets/explosion_main.webp`

- **Role:** A burst.
- **Subject:** A star of orange rays.
- **Style:** Effect.
- **Colour:** Orange. Measured: #fa9200 53%, #ffe200 31%, #cf5a00 10%, #fffdb2 2%.
- **Materials:** Fire.
- **Motion:** explosion. Spine 3.8.99 skeleton, 7 bones, 5 slots, 1 animations as the file names them: explosion (0.8 s).
- **Construction:** 3 parts.
- **Skeleton (from the file):** Spine 3.8.99 · 7 bones · 5 slots · animations: explosion (0.8 s)
- **Measured:** bright, vivid, warm, medium contrast, glow or soft effect, strong highlights · brightness 67% · saturation 97% · contrast 36% · warm 100% / cool 0% · brighter towards: right (1)
- **Palette (measured):** #fa9200 orange 53%, #ffe200 gold 31%, #cf5a00 orange 10%, #fffdb2 light gold 2%

### Reel anticipation

`anticipation` · skeleton · 30 parts · largest 208×254 · sheet `sheets/anticipation.webp`

- **Role:** Fire around a reel when a feature may come.
- **Subject:** A tall frame of gold fire.
- **Style:** Effect.
- **Rendering:** 30-frame sequence.
- **Colour:** Orange and gold. Measured: #ff8800 49%, #ffc609 18%, #fffff8 16%, #ffe649 10%.
- **Lighting:** Self-lit.
- **Ambience:** Tension.
- **Materials:** Fire.
- **Motion:** start, loop. Spine 3.8.99 skeleton, 2 bones, 1 slots, 2 animations as the file names them: loop (0.97 s), start (0.17 s).
- **Construction:** 30 parts.
- **Skeleton (from the file):** Spine 3.8.99 · 2 bones · 1 slots · animations: loop (0.97 s), start (0.17 s)
- **Measured:** bright, vivid, warm, medium contrast, glow or soft effect, strong highlights · brightness 74% · saturation 77% · contrast 48% · warm 100% / cool 0%
- **Palette (measured):** #ff8800 orange 49%, #ffc609 gold 18%, #fffff8 light gold 16%, #ffe649 gold 10%, #fff795 light gold 6%

### Lightning bolt

`lightning` · skeleton · 34 parts · largest 383×265 · sheet `sheets/lightning.webp`

- **Role:** A bolt that strikes down.
- **Subject:** A golden lightning bolt with an impact.
- **Style:** Effect.
- **Colour:** Gold. Measured: #ffb502 47%, #fffeed 14%, #fffb0b 12%, #ff6801 11%.
- **Materials:** Electricity.
- **Motion:** lightning. Spine 3.8.99 skeleton, 4 bones, 2 slots, 1 animations as the file names them: lightning (0.67 s).
- **Construction:** 34 parts.
- **Skeleton (from the file):** Spine 3.8.99 · 4 bones · 2 slots · animations: lightning (0.67 s)
- **Measured:** bright, vivid, warm, medium contrast, glow or soft effect, strong highlights · brightness 77% · saturation 79% · contrast 41% · warm 100% / cool 0% · brighter towards: top (3), left (1), top-right (1)
- **Palette (measured):** #ffb502 orange 47%, #fffeed light gold 14%, #fffb0b gold 12%, #ff6801 orange 11%, #fff7a1 light gold 7%, #ffed62 gold 6%

### Win frame

`winframe` · skeleton · 44 parts · largest 150×150 · sheet `sheets/winframe.webp`

- **Role:** Frame around a winning symbol.
- **Subject:** A square frame of gold fire.
- **Style:** Effect.
- **Rendering:** 44 frames.
- **Colour:** Orange and gold. Measured: #ff9100 66%, #ffdf02 19%, #fffc86 6%, #ffffe8 6%.
- **Materials:** Fire.
- **Motion:** win. Spine 3.8.99 skeleton, 2 bones, 1 slots, 1 animations as the file names them: win (1.5 s).
- **Construction:** 44 parts.
- **Skeleton (from the file):** Spine 3.8.99 · 2 bones · 1 slots · animations: win (1.5 s)
- **Measured:** bright, vivid, warm, medium contrast, glow or soft effect, strong highlights · brightness 71% · saturation 90% · contrast 42% · warm 100% / cool 0%
- **Palette (measured):** #ff9100 orange 66%, #ffdf02 gold 19%, #fffc86 light gold 6%, #ffffe8 light gold 6%, #fff539 gold 3%

### Cell anticipation

`anticipation_1x1` · skeleton · 30 parts · largest 165×144 · sheet `sheets/anticipation_1x1.webp`

- **Role:** Fire around one cell.
- **Subject:** A square frame of gold fire.
- **Style:** Effect.
- **Rendering:** 30 frames.
- **Colour:** Orange and gold. Measured: #ff8b00 46%, #ffca06 20%, #fffff1 19%, #fff991 8%.
- **Materials:** Fire.
- **Motion:** loop. Spine 3.8.99 skeleton, 2 bones, 1 slots, 1 animations as the file names them: loop (1.0 s).
- **Construction:** 30 parts.
- **Skeleton (from the file):** Spine 3.8.99 · 2 bones · 1 slots · animations: loop (1.0 s)
- **Measured:** bright, vivid, warm, medium contrast, glow or soft effect, strong highlights · brightness 76% · saturation 75% · contrast 47% · warm 100% / cool 0%
- **Palette (measured):** #ff8b00 orange 46%, #ffca06 gold 20%, #fffff1 light gold 19%, #fff991 light gold 8%, #ffec3f gold 8%

### Screen shake

`shaker_fist` · skeleton · 2 parts · largest 12×12 · sheet `sheets/shaker_fist.webp`

- **Role:** Control rig.
- **Subject:** No picture.
- **Colour:** Measured: #be0020 100%.
- **Motion:** shaker1 to shaker6. Spine 3.8.99 skeleton, 3 bones, 1 slots, 6 animations as the file names them: shaker1 (0.67 s), shaker2 (1.0 s), shaker3 (0.67 s), shaker4 (0.33 s), shaker5 (0.33 s), shaker6 (0.67 s).
- **Construction:** 2 parts.
- **Skeleton (from the file):** Spine 3.8.99 · 3 bones · 1 slots · animations: shaker1 (0.67 s), shaker2 (1.0 s), shaker3 (0.67 s), shaker4 (0.33 s), shaker5 (0.33 s), shaker6 (0.67 s)
- **Measured:** dark, vivid, warm, low contrast · brightness 17% · saturation 100% · contrast 0% · warm 100% / cool 0%
- **Palette (measured):** #be0020 red 100%

### Wiggle

`comet_popup_wiggle` · skeleton · 1 parts · largest 12×12 · sheet `sheets/comet_popup_wiggle.webp`

- **Role:** Control rig.
- **Subject:** No picture.
- **Colour:** Measured: #be0020 100%.
- **Motion:** wiggle. Spine 3.8.99 skeleton, 2 bones, 1 slots, 1 animations as the file names them: wiggle (0.77 s).
- **Construction:** 1 part.
- **Skeleton (from the file):** Spine 3.8.99 · 2 bones · 1 slots · animations: wiggle (0.77 s)
- **Measured:** dark, vivid, warm, low contrast · brightness 17% · saturation 100% · contrast 0% · warm 100% / cool 0%
- **Palette (measured):** #be0020 red 100%

### Bonus trails

`trails_bonus` · skeleton · 17 parts · largest 152×375 · sheet `sheets/trails_bonus.webp`

- **Role:** Trails in the bonus.
- **Subject:** A streak of fire.
- **Style:** Effect.
- **Colour:** Orange. Measured: #ff8701 49%, #ffc503 23%, #fffc0c 11%, #fffaa6 9%.
- **Materials:** Fire.
- **Motion:** One per path. Spine 3.8.99 skeleton, 2 bones, 1 slots, 40 animations as the file names them: trail1_1 (0.53 s), trail1_2 (0.53 s), trail1_3 (0.53 s), trail1_4 (0.53 s), trail1_5 (0.53 s), trail2_1 (0.53 s), trail2_2 (0.53 s), trail2_3 (0.53 s) and 32 more.
- **Construction:** 17 parts.
- **Skeleton (from the file):** Spine 3.8.99 · 2 bones · 1 slots · animations: trail1_1 (0.53 s), trail1_2 (0.53 s), trail1_3 (0.53 s), trail1_4 (0.53 s), trail1_5 (0.53 s), trail2_1 (0.53 s), trail2_2 (0.53 s), trail2_3 (0.53 s), trail2_4 (0.53 s), trail2_5 (0.53 s), trail3_1 (0.53 s), trail3_2 (0.53 s), trail3_3 (0.53 s), trail3_4 (0.53 s), trail3_5 (0.53 s), trail4_1 (0.53 s), trail4_2 (0.53 s), trail4_3 (0.53 s), trail4_4 (0.53 s), trail4_5 (0.53 s), trail5_1 (0.53 s), trail5_2 (0.53 s), trail5_3 (0.53 s), trail5_4 (0.53 s), trail5_5 (0.53 s), trail6_1 (0.53 s), trail6_2 (0.53 s), trail6_3 (0.53 s), trail6_4 (0.53 s), trail6_5 (0.53 s), trail7_1 (0.53 s), trail7_2 (0.53 s), trail7_3 (0.53 s), trail7_4 (0.53 s), trail7_5 (0.53 s), trail8_1 (0.53 s), trail8_2 (0.53 s), trail8_3 (0.53 s), trail8_4 (0.53 s), trail8_5 (0.53 s)
- **Measured:** bright, vivid, warm, medium contrast, glow or soft effect, strong highlights · brightness 73% · saturation 89% · contrast 38% · warm 100% / cool 0%
- **Palette (measured):** #ff8701 orange 49%, #ffc503 gold 23%, #fffc0c gold 11%, #fffaa6 light gold 9%, #fff05a gold 4%, #ffffef light gold 2%

### Bonus explosion

`explosion_bonus` · skeleton · 17 parts · largest 200×200 · sheet `sheets/explosion_bonus.webp`

- **Role:** A burst with rings.
- **Subject:** Orange rays and shock rings.
- **Style:** Effect.
- **Colour:** Orange. Measured: #ffb400 51%, #ec6800 23%, #fffef6 9%, #bb3d00 6%.
- **Materials:** Fire.
- **Motion:** explosion. Spine 3.8.99 skeleton, 8 bones, 6 slots, 1 animations as the file names them: explosion (0.8 s).
- **Construction:** 17 parts.
- **Skeleton (from the file):** Spine 3.8.99 · 8 bones · 6 slots · animations: explosion (0.8 s)
- **Measured:** bright, vivid, warm, medium contrast, glow or soft effect, strong highlights · brightness 67% · saturation 88% · contrast 43% · warm 100% / cool 0% · brighter towards: right (1)
- **Palette (measured):** #ffb400 orange 51%, #ec6800 orange 23%, #fffef6 light gold 9%, #bb3d00 brown 6%, #fff082 light gold 6%, #fff703 gold 3%

### Board transition

`reels_fx` · skeleton · 9 parts · largest 302×285 · sheet `sheets/reels_fx.webp`

- **Role:** Transition of the bonus board.
- **Subject:** A gold ring opens into a gold square.
- **Style:** Effect.
- **Colour:** Gold and orange. Measured: #ffb021 31%, #fff415 26%, #ff6f08 22%, #101e81 17%.
- **Materials:** Fire.
- **Motion:** landscape, portrait. Spine 3.8.99 skeleton, 28 bones, 29 slots, 2 animations as the file names them: transition_landscape (2.17 s), transition_portrait (2.17 s).
- **Construction:** 9 parts.
- **Notes:** 4 parts named in the skeleton are not in its atlas; the first frame is empty.
- **Skeleton (from the file):** Spine 3.8.99 · 28 bones · 29 slots · animations: transition_landscape (2.17 s), transition_portrait (2.17 s)
- **Measured:** mid-tone, vivid, warm, low contrast, glow or soft effect, strong highlights · brightness 62% · saturation 90% · contrast 20% · warm 83% / cool 17%
- **Palette (measured):** #ffb021 orange 31%, #fff415 gold 26%, #ff6f08 orange 22%, #101e81 dark blue 17%, #ff1702 red 2%

### Fire ring burst

`fx_top` · skeleton · 63 parts · largest 259×258 · sheet `sheets/fx_top.webp`

- **Role:** Gold ring burst above the wheel.
- **Subject:** A ring of gold rays.
- **Style:** Effect.
- **Colour:** Gold and orange. Measured: #ffea07 55%, #ffa504 18%, #fc6304 11%, #fffef8 7%.
- **Materials:** Fire.
- **Motion:** gate_open_full, multiplier. Spine 3.8.99 skeleton, 19 bones, 20 slots, 2 animations as the file names them: gate_open_full (0.83 s), multiplier (1.33 s).
- **Construction:** 63 parts.
- **Skeleton (from the file):** Spine 3.8.99 · 19 bones · 20 slots · animations: gate_open_full (0.83 s), multiplier (1.33 s)
- **Measured:** bright, vivid, warm, low contrast, glow or soft effect, strong highlights · brightness 79% · saturation 89% · contrast 23% · warm 100% / cool 0%
- **Palette (measured):** #ffea07 gold 55%, #ffa504 orange 18%, #fc6304 orange 11%, #fffef8 light gold 7%, #fbf359 gold 4%, #fd2e07 red 3%

### Wheel trails

`trails_wheel` · skeleton · 27 parts · largest 70×375 · sheet `sheets/trails_wheel.webp`

- **Role:** Trails to the power wheel.
- **Subject:** A streak of fire.
- **Style:** Effect.
- **Colour:** Orange. Measured: #ffa908 39%, #ff4d1d 23%, #fffff6 14%, #ffe91b 11%.
- **Materials:** Fire.
- **Motion:** trail1 to trail6. Spine 3.8.99 skeleton, 20 bones, 3 slots, 6 animations as the file names them: trail1 (0.83 s), trail2 (0.83 s), trail3 (0.83 s), trail4 (0.83 s), trail5 (0.83 s), trail6 (0.83 s).
- **Construction:** 27 parts.
- **Skeleton (from the file):** Spine 3.8.99 · 20 bones · 3 slots · animations: trail1 (0.83 s), trail2 (0.83 s), trail3 (0.83 s), trail4 (0.83 s), trail5 (0.83 s), trail6 (0.83 s)
- **Measured:** bright, vivid, warm, medium contrast, strong highlights · brightness 72% · saturation 76% · contrast 56% · warm 100% / cool 0% · brighter towards: bottom (1)
- **Palette (measured):** #ffa908 orange 39%, #ff4d1d red 23%, #fffff6 light gold 14%, #ffe91b gold 11%, #fff267 gold 10%, #fffdaf light gold 2%

### Orb anticipation

`anticipation_circle` · skeleton · 30 parts · largest 160×160 · sheet `sheets/anticipation_circle.webp`

- **Role:** Blue ring around an orb.
- **Subject:** A ring of blue electricity.
- **Style:** Effect.
- **Rendering:** 30 frames.
- **Colour:** Blue. Measured: #0662fb 53%, #f3feff 20%, #18abfe 10%, #2debff 7%.
- **Materials:** Electricity.
- **Motion:** loop. Spine 3.8.99 skeleton, 2 bones, 1 slots, 1 animations as the file names them: loop (1.0 s).
- **Construction:** 30 parts.
- **Skeleton (from the file):** Spine 3.8.99 · 2 bones · 1 slots · animations: loop (1.0 s)
- **Measured:** mid-tone, vivid, cool, high contrast, glow or soft effect, strong highlights · brightness 58% · saturation 72% · contrast 69% · warm 0% / cool 100%
- **Palette (measured):** #0662fb blue 53%, #f3feff light cyan 20%, #18abfe blue 10%, #2debff cyan 7%, #a1f5ff light cyan 6%, #6ae8ff cyan 4%


## Game interface

Buttons, counters and panels drawn for this game.

### Gamble wheel parts

`gamble` · atlas · 6 parts · largest 116×91 · sheet `sheets/gamble.webp`

- **Role:** Pointer and dots of the gamble wheel.
- **Subject:** An arrow and dots.
- **Style:** Flat UI.
- **Colour:** Orange. Measured: #f4b700 58%, #fff800 10%, #e94402 8%, #5ed105 6%.
- **Construction:** 6 parts.
- **Measured:** bright, vivid, warm, medium contrast, glow or soft effect · brightness 64% · saturation 93% · contrast 41% · warm 90% / cool 6% · brighter towards: top-left (1)
- **Palette (measured):** #f4b700 orange 58%, #fff800 gold 10%, #e94402 orange 8%, #5ed105 green 6%, #060200 black 4%, #fefefe white 3%

### Shop buttons

`main-shop_popup` · atlas · 2 parts · largest 80×80 · sheet `sheets/main-shop_popup.webp`

- **Role:** Play and close buttons of the shop.
- **Subject:** White arrow and cross.
- **Style:** Flat UI.
- **Colour:** White. Measured: #ffffff 100%.
- **Construction:** 2 parts.
- **Measured:** bright, muted, neutral, low contrast, glow or soft effect, strong highlights · brightness 100% · saturation 0% · contrast 0% · warm 0% / cool 0%
- **Palette (measured):** #ffffff white 100%

### Paytable pictures

`paytable` · atlas · 23 parts · largest 762×260 · sheet `sheets/paytable.webp`

- **Role:** Pictures used in the paytable pages.
- **Subject:** Feature diagrams: rows unlocking, free spins, Zeus Power feature, jackpots, buy and gamble options.
- **Style:** Composites of game art.
- **Colour:** Blue and gold. Measured: #092f8c 13%, #f6c41b 10%, #117dcb 9%, #130424 6%.
- **Construction:** 23 parts.
- **Measured:** mid-tone, vivid, warm and cool mixed, high contrast · brightness 48% · saturation 75% · contrast 76% · warm 41% / cool 55% · brighter towards: top (6), top-left (2), bottom-left (1)
- **Palette (measured):** #092f8c dark blue 13%, #f6c41b gold 10%, #117dcb blue 9%, #130424 black 6%, #869fe4 blue 6%, #8cecfc light cyan 4%

### Second loading bar

`postloader-progress_bar` · atlas · 3 parts · largest 371×8 · sheet `sheets/postloader-progress_bar.webp`

- **Role:** A bar after loading.
- **Subject:** A cyan line.
- **Style:** Flat.
- **Colour:** Cyan. Measured: #00fdd9 46%, #ffffff 46%, #b4e1dc 9%.
- **Construction:** 3 parts.
- **Measured:** bright, saturated, warm and cool mixed, low contrast, hard-edged, strong highlights · brightness 88% · saturation 47% · contrast 0% · warm 0% / cool 46%
- **Palette (measured):** #00fdd9 cyan 46%, #ffffff white 46%, #b4e1dc light cyan 9%

### Loading bar

`preloader-progress_bar` · atlas · 3 parts · largest 483×11 · sheet `sheets/preloader-progress_bar.webp`

- **Role:** The loading bar.
- **Subject:** A blue line.
- **Style:** Flat.
- **Colour:** Blue. Measured: #fbfafd 33%, #3045cb 25%, #2cc1f7 16%, #0e0ba4 16%.
- **Construction:** 3 parts.
- **Measured:** mid-tone, saturated, warm and cool mixed, low contrast, hard-edged, strong highlights · brightness 56% · saturation 54% · contrast 18% · warm 0% / cool 67% · brighter towards: top (1)
- **Palette (measured):** #fbfafd light purple 33%, #3045cb blue 25%, #2cc1f7 cyan 16%, #0e0ba4 blue 16%, #5e78e4 blue 8%

### Respin counter

`respin_panel` · skeleton · 39 parts · largest 300×138 · sheet `sheets/respin_panel.webp`

- **Role:** The 1-2-3 respin counter.
- **Subject:** A gold panel with three red cells.
- **Style:** Painted UI.
- **Colour:** Gold and red. Measured: #fca504 33%, #ffe714 16%, #620503 12%, #ffec9a 12%.
- **Variants:** Levels 0 to 3.
- **Motion:** 12 animations. Spine 3.8.99 skeleton, 23 bones, 33 slots, 12 animations as the file names them: lvl_1 (0.67 s), lvl_1_static (0.0 s), lvl_1_to_lvl_3 (0.67 s), lvl_2 (0.67 s), lvl_2_static (0.0 s), lvl_2_to_lvl_0 (0.67 s), lvl_2_to_lvl_3 (0.67 s), lvl_3 (0.67 s) and 4 more.
- **Construction:** 39 parts.
- **Skeleton (from the file):** Spine 3.8.99 · 23 bones · 33 slots · animations: lvl_1 (0.67 s), lvl_1_static (0.0 s), lvl_1_to_lvl_3 (0.67 s), lvl_2 (0.67 s), lvl_2_static (0.0 s), lvl_2_to_lvl_0 (0.67 s), lvl_2_to_lvl_3 (0.67 s), lvl_3 (0.67 s), lvl_3_static (0.0 s), lvl_3_to_lvl_0 (0.67 s), lvl_0_static (0.0 s), lvl_0_to_lvl_3 (0.67 s)
- **Measured:** bright, vivid, warm, medium contrast, glow or soft effect, strong highlights · brightness 70% · saturation 76% · contrast 33% · warm 100% / cool 0% · brighter towards: top (2)
- **Palette (measured):** #fca504 orange 33%, #ffe714 gold 16%, #620503 dark red 12%, #ffec9a light gold 12%, #fffef6 light gold 10%, #ffe950 gold 7%

### Collect panel

`collect_panel` · skeleton · 12 parts · largest 517×150 · sheet `sheets/collect_panel.webp`

- **Role:** Panel of collected value.
- **Subject:** A red glass bar with gold bolt ends.
- **Style:** Painted UI.
- **Colour:** Red and gold. Measured: #ffd52e 23%, #fa1006 19%, #1b0000 17%, #920200 15%.
- **Motion:** start, idle, collect, end. Spine 3.8.99 skeleton, 17 bones, 19 slots, 4 animations as the file names them: collect (1.0 s), end (0.5 s), idle (2.0 s), start (0.5 s).
- **Construction:** 12 parts.
- **Skeleton (from the file):** Spine 3.8.99 · 17 bones · 19 slots · animations: collect (1.0 s), end (0.5 s), idle (2.0 s), start (0.5 s)
- **Measured:** mid-tone, vivid, warm, medium contrast · brightness 38% · saturation 93% · contrast 27% · warm 100% / cool 0% · brighter towards: top (1)
- **Palette (measured):** #ffd52e gold 23%, #fa1006 red 19%, #1b0000 black 17%, #920200 dark red 15%, #f95e0b orange 12%, #500100 dark red 5%

### Gamble wheel

`wheel` · skeleton · 14 parts · largest 265×265 · sheet `sheets/wheel.webp`

- **Role:** The gamble wheel.
- **Subject:** A green or red disc in a gold ring.
- **Style:** UI.
- **Colour:** Green and red. Measured: #2b9606 19%, #941a14 19%, #fa2424 17%, #000d5c 13%.
- **Motion:** loop, loop_inactive, win. Spine 3.8.99 skeleton, 9 bones, 16 slots, 3 animations as the file names them: loop (0.0 s), loop_inactive (0.0 s), win (0.67 s).
- **Construction:** 14 parts.
- **Skeleton (from the file):** Spine 3.8.99 · 9 bones · 16 slots · animations: loop (0.0 s), loop_inactive (0.0 s), win (0.67 s)
- **Measured:** mid-tone, vivid, warm and cool mixed, low contrast · brightness 42% · saturation 91% · contrast 11% · warm 49% / cool 34% · brighter towards: top (2)
- **Palette (measured):** #2b9606 green 19%, #941a14 red 19%, #fa2424 red 17%, #000d5c dark blue 13%, #42ef05 green 12%, #ffb222 orange 6%

### Gamble loader

`gamble_load` · skeleton · 1 parts · largest 9×9 · sheet `sheets/gamble_load.webp`

- **Role:** Loading dots.
- **Subject:** Dots.
- **Colour:** Red. Measured: #c42d06 100%.
- **Motion:** loop. Spine 3.8.99 skeleton, 2 bones, 3 slots, 1 animations as the file names them: loop (0.97 s).
- **Construction:** 1 part.
- **Skeleton (from the file):** Spine 3.8.99 · 2 bones · 3 slots · animations: loop (0.97 s)
- **Measured:** mid-tone, vivid, warm, low contrast · brightness 29% · saturation 97% · contrast 0% · warm 100% / cool 0%
- **Palette (measured):** #c42d06 red 100%

### Mini gamble bar

`mini_gamble` · skeleton · 2 parts · largest 722×129 · sheet `sheets/mini_gamble.webp`

- **Role:** Dark bar of the gamble offer.
- **Subject:** A dark bar.
- **Style:** UI.
- **Colour:** Black. Measured: #000000 100%.
- **Motion:** start, loop, end. Spine 3.8.99 skeleton, 3 bones, 5 slots, 3 animations as the file names them: end (0.33 s), loop (0.0 s), start (0.33 s).
- **Construction:** 2 parts.
- **Skeleton (from the file):** Spine 3.8.99 · 3 bones · 5 slots · animations: end (0.33 s), loop (0.0 s), start (0.33 s)
- **Measured:** dark, muted, neutral, low contrast, glow or soft effect · brightness 0% · saturation 0% · contrast 0% · warm 0% / cool 0%
- **Palette (measured):** #000000 black 100%

### Gamble window

`gamble_popup` · skeleton · 6 parts · largest 720×482 · sheet `sheets/gamble_popup.webp`

- **Role:** The blue window of the gamble.
- **Subject:** A blue panel.
- **Style:** UI.
- **Colour:** Blue. Measured: #0e83cc 48%, #06459e 39%, #6f78b7 4%, #ff5805 3%.
- **Motion:** start, loop, end. Spine 3.8.99 skeleton, 28 bones, 27 slots, 3 animations as the file names them: end (1.0 s), loop (0.0 s), start (1.33 s).
- **Construction:** 6 parts.
- **Skeleton (from the file):** Spine 3.8.99 · 28 bones · 27 slots · animations: end (1.0 s), loop (0.0 s), start (1.33 s)
- **Measured:** mid-tone, vivid, cool, medium contrast, hard-edged · brightness 36% · saturation 91% · contrast 35% · warm 5% / cool 95% · brighter towards: top (1)
- **Palette (measured):** #0e83cc blue 48%, #06459e blue 39%, #6f78b7 blue 4%, #ff5805 orange 3%, #021d80 dark blue 2%

### CHANCE label

`chance` · skeleton · 3 parts · largest 240×68 · sheet `sheets/chance.webp`

- **Role:** Label of the shop's Chance option.
- **Subject:** CHANCE lettering.
- **Style:** Display.
- **Colour:** Violet and white. Measured: #f4eefe 42%, #03000d 16%, #cbaff9 14%, #a902fd 9%.
- **Motion:** loop. Spine 3.8.99 skeleton, 6 bones, 5 slots, 1 animations as the file names them: loop (3.0 s).
- **Construction:** 3 parts.
- **Skeleton (from the file):** Spine 3.8.99 · 6 bones · 5 slots · animations: loop (3.0 s)
- **Measured:** mid-tone, saturated, cool, high contrast, strong highlights · brightness 56% · saturation 43% · contrast 98% · warm 0% / cool 99%
- **Palette (measured):** #f4eefe light purple 42%, #03000d black 16%, #cbaff9 light purple 14%, #a902fd purple 9%, #210152 dark purple 4%, #6209bd purple 4%

### GAMBLE label

`shop_gamble` · skeleton · 3 parts · largest 240×68 · sheet `sheets/shop_gamble.webp`

- **Role:** Label of the gamble option.
- **Subject:** GAMBLE lettering.
- **Style:** Display.
- **Colour:** Violet and white. Measured: #f7f2fe 48%, #04000b 13%, #cab1f8 11%, #a708fa 10%.
- **Motion:** loop. Spine 3.8.99 skeleton, 6 bones, 5 slots, 1 animations as the file names them: loop (4.0 s).
- **Construction:** 3 parts.
- **Skeleton (from the file):** Spine 3.8.99 · 6 bones · 5 slots · animations: loop (4.0 s)
- **Measured:** mid-tone, saturated, cool, high contrast, strong highlights · brightness 60% · saturation 39% · contrast 98% · warm 0% / cool 99%
- **Palette (measured):** #f7f2fe light purple 48%, #04000b black 13%, #cab1f8 light purple 11%, #a708fa purple 10%, #400a7a dark purple 8%, #680bc7 purple 3%

### Gamble bar

`gamble_only` · skeleton · 2 parts · largest 240×482 · sheet `sheets/gamble_only.webp`

- **Role:** The gamble option bar.
- **Subject:** A blue bar.
- **Style:** UI.
- **Colour:** Blue. Measured: #053a96 51%, #0c7ac7 38%, #575f98 6%, #98a0e6 5%.
- **Motion:** loop. Spine 3.8.99 skeleton, 8 bones, 6 slots, 1 animations as the file names them: loop (0.0 s).
- **Construction:** 2 parts.
- **Skeleton (from the file):** Spine 3.8.99 · 8 bones · 6 slots · animations: loop (0.0 s)
- **Measured:** mid-tone, vivid, cool, medium contrast, hard-edged · brightness 32% · saturation 89% · contrast 40% · warm 0% / cool 100% · brighter towards: top (1)
- **Palette (measured):** #053a96 blue 51%, #0c7ac7 blue 38%, #575f98 blue 6%, #98a0e6 blue 5%

### Shop popup effects

`shop_pop_up` · skeleton · 5 parts · largest 175×175 · sheet `sheets/shop_pop_up.webp`

- **Role:** Effects of the shop window opening.
- **Subject:** Flares and a ring.
- **Style:** Effect.
- **Colour:** Orange. Measured: #ff8d05 62%, #fff114 12%, #ff570a 11%, #fff873 10%.
- **Motion:** start, loop, end. Spine 3.8.99 skeleton, 10 bones, 6 slots, 3 animations as the file names them: end (0.5 s), loop (0.0 s), start (0.6 s).
- **Construction:** 5 parts.
- **Skeleton (from the file):** Spine 3.8.99 · 10 bones · 6 slots · animations: end (0.5 s), loop (0.0 s), start (0.6 s)
- **Measured:** bright, vivid, warm, medium contrast, glow or soft effect, strong highlights · brightness 67% · saturation 91% · contrast 36% · warm 100% / cool 0%
- **Palette (measured):** #ff8d05 orange 62%, #fff114 gold 12%, #ff570a orange 11%, #fff873 gold 10%, #ffb557 orange 3%

### Bonus buy cards

`buy_bonus_only` · skeleton · 142 parts · largest 400×400 · sheet `sheets/buy_bonus_only.webp`

- **Role:** The cards of the shop.
- **Subject:** BONUS (blue) and POWER BONUS (orange) cards with the board and 6x.
- **Style:** Painted cards.
- **Colour:** Blue, orange, gold. Measured: #f47405 15%, #fee620 13%, #0851a7 12%, #5adeff 11%.
- **Variants:** Three buy states.
- **Motion:** start, idle, buy, end per card. Spine 3.8.99 skeleton, 116 bones, 122 slots, 12 animations as the file names them: buy1 (1.5 s), buy2 (1.5 s), buy3 (1.5 s), end1 (0.67 s), end2 (0.67 s), end3 (0.67 s), idle1 (4.0 s), idle2 (4.0 s) and 4 more.
- **Construction:** 142 parts.
- **Skeleton (from the file):** Spine 3.8.99 · 116 bones · 122 slots · animations: buy1 (1.5 s), buy2 (1.5 s), buy3 (1.5 s), end1 (0.67 s), end2 (0.67 s), end3 (0.67 s), idle1 (4.0 s), idle2 (4.0 s), idle3 (4.0 s), start1 (1.5 s), start2 (1.5 s), start3 (1.5 s)
- **Measured:** mid-tone, vivid, warm and cool mixed, medium contrast, strong highlights · brightness 53% · saturation 80% · contrast 50% · warm 55% / cool 43% · brighter towards: top (5), right (2), bottom-right (2)
- **Palette (measured):** #f47405 orange 15%, #fee620 gold 13%, #0851a7 blue 12%, #5adeff cyan 11%, #911704 dark red 10%, #f4fefa light green 7%

### Gamble toggle

`button` · skeleton · 32 parts · largest 164×164 · sheet `sheets/button.webp`

- **Role:** Toggle buttons of the gamble and gold bet.
- **Subject:** Green, blue, grey and orange pill buttons.
- **Style:** Flat UI.
- **Colour:** Green, blue, grey, orange. Measured: #fcc610 14%, #6d8a09 14%, #7c7c7c 10%, #04ae0b 9%.
- **Variants:** Many states.
- **Motion:** 25 states. Spine 3.8.99 skeleton, 12 bones, 34 slots, 25 animations as the file names them: active_gamble (0.0 s), big_active_gamble (0.0 s), big_active_gold_bet (0.0 s), big_inactive_gamble (0.0 s), big_inactive_gold_bet (0.0 s), big_on_gamble (0.0 s), big_push_off_gamble (0.33 s), big_push_off_gold_bet (0.33 s) and 17 more.
- **Construction:** 32 parts.
- **Skeleton (from the file):** Spine 3.8.99 · 12 bones · 34 slots · animations: active_gamble (0.0 s), big_active_gamble (0.0 s), big_active_gold_bet (0.0 s), big_inactive_gamble (0.0 s), big_inactive_gold_bet (0.0 s), big_on_gamble (0.0 s), big_push_off_gamble (0.33 s), big_push_off_gold_bet (0.33 s), big_push_on_gamble (0.33 s), big_push_on_gold_bet (0.33 s), end_push_green (0.33 s), end_push_yellow (0.33 s), idle_green (3.0 s), idle_yellow (3.0 s), inactive_gamble (0.0 s), inactive_gamble_on (0.0 s), inactive_green_btn (0.33 s), inactive_yellow_btn (0.33 s), on_gamble (0.0 s), push_inactive_to_on_gamble2 (0.33 s), push_off_gamble (0.33 s), push_on_gamble (0.33 s), push_on_to_inactive_gamble (0.33 s), start_push_green (0.33 s), start_push_yellow (0.33 s)
- **Measured:** mid-tone, vivid, warm and cool mixed, low contrast · brightness 53% · saturation 77% · contrast 18% · warm 32% / cool 42% · brighter towards: bottom (3), top (2)
- **Palette (measured):** #fcc610 gold 14%, #6d8a09 dark green 14%, #7c7c7c grey 10%, #04ae0b green 9%, #71f008 green 9%, #de4804 orange 8%


## Typography

Embedded fonts and lettering.

### Number font: big win amounts

`big_win_popup` · atlas · 1 parts · largest 1176×152 · sheet `sheets/big_win_popup.webp`

- **Role:** Bitmap font for big win amounts.
- **Subject:** Digits 0 to 9 with comma and point.
- **Style:** Heavy rounded numerals with a stroke and extrusion.
- **Rendering:** Gradient faces with a dark outline.
- **Colour:** Measured: #5f0600 42%, #fbcb08 22%, #b80f00 14%, #fffb39 9%.
- **Lighting:** Top highlight.
- **Variants:** One font per use.
- **Construction:** 1 page with a glyph table.
- **Measured:** mid-tone, vivid, warm, high contrast, strong highlights · brightness 40% · saturation 94% · contrast 87% · warm 100% / cool 0% · brighter towards: top (1)
- **Palette (measured):** #5f0600 dark red 42%, #fbcb08 gold 22%, #b80f00 red 14%, #fffb39 gold 9%, #8c4404 brown 3%, #fffbca light gold 2%

### Number font: values on the lightning orbs

`blue_sphere` · atlas · 1 parts · largest 564×68 · sheet `sheets/blue_sphere.webp`

- **Role:** Bitmap font for values on the lightning orbs.
- **Subject:** Digits 0 to 9 with comma and point.
- **Style:** Heavy rounded numerals with a stroke and extrusion.
- **Rendering:** Gradient faces with a dark outline.
- **Colour:** Measured: #5d0500 41%, #fad004 17%, #b31401 13%, #fefc47 10%.
- **Lighting:** Top highlight.
- **Variants:** One font per use.
- **Construction:** 1 page with a glyph table.
- **Measured:** mid-tone, vivid, warm, high contrast, strong highlights · brightness 40% · saturation 93% · contrast 89% · warm 100% / cool 0% · brighter towards: top-right (1)
- **Palette (measured):** #5d0500 dark red 41%, #fad004 gold 17%, #b31401 red 13%, #fefc47 gold 10%, #e97606 orange 6%, #8b5409 brown 4%

### Number font: the collect panel

`collect_panel_font` · atlas · 1 parts · largest 396×49 · sheet `sheets/collect_panel_font.webp`

- **Role:** Bitmap font for the collect panel.
- **Subject:** Digits 0 to 9 with comma and point.
- **Style:** Heavy rounded numerals with a stroke and extrusion.
- **Rendering:** Gradient faces with a dark outline.
- **Colour:** Measured: #170c12 30%, #fac10a 16%, #fefa7e 13%, #be700a 11%.
- **Lighting:** Top highlight.
- **Variants:** One font per use.
- **Construction:** 1 page with a glyph table.
- **Measured:** mid-tone, vivid, warm, high contrast, strong highlights · brightness 47% · saturation 69% · contrast 96% · warm 100% / cool 0% · brighter towards: top (1)
- **Palette (measured):** #170c12 black 30%, #fac10a gold 16%, #fefa7e gold 13%, #be700a orange 11%, #4b2e19 brown 10%, #7d4616 brown 5%

### Number font: the GRAND to MINI plates

`jp_grand-mini` · atlas · 1 parts · largest 396×53 · sheet `sheets/jp_grand-mini.webp`

- **Role:** Bitmap font for the GRAND to MINI plates.
- **Subject:** Digits 0 to 9 with comma and point.
- **Style:** Heavy rounded numerals with a stroke and extrusion.
- **Rendering:** Gradient faces with a dark outline.
- **Colour:** Measured: #120911 34%, #b2cbf1 21%, #e6f7fb 17%, #362244 11%.
- **Lighting:** Top highlight.
- **Variants:** One font per use.
- **Construction:** 1 page with a glyph table.
- **Measured:** mid-tone, saturated, cool, high contrast, strong highlights · brightness 44% · saturation 39% · contrast 97% · warm 1% / cool 99% · brighter towards: top (1)
- **Palette (measured):** #120911 black 34%, #b2cbf1 light blue 21%, #e6f7fb light cyan 17%, #362244 dark purple 11%, #635579 purple 9%, #9087ac purple 7%

### Number font: the ROYAL plate

`jp_royal` · atlas · 1 parts · largest 360×45 · sheet `sheets/jp_royal.webp`

- **Role:** Bitmap font for the ROYAL plate.
- **Subject:** Digits 0 to 9 with comma and point.
- **Style:** Heavy rounded numerals with a stroke and extrusion.
- **Rendering:** Gradient faces with a dark outline.
- **Colour:** Measured: #170d12 30%, #fbc10a 16%, #fdf984 14%, #69481e 12%.
- **Lighting:** Top highlight.
- **Variants:** One font per use.
- **Construction:** 1 page with a glyph table.
- **Measured:** mid-tone, vivid, warm, high contrast, strong highlights · brightness 47% · saturation 68% · contrast 96% · warm 100% / cool 0% · brighter towards: top (1)
- **Palette (measured):** #170d12 black 30%, #fbc10a gold 16%, #fdf984 light gold 14%, #69481e brown 12%, #b9600c orange 9%, #fef835 gold 5%

### Number font: progress counts

`progress_ball` · atlas · 1 parts · largest 396×49 · sheet `sheets/progress_ball.webp`

- **Role:** Bitmap font for progress counts.
- **Subject:** Digits 0 to 9 with comma and point.
- **Style:** Heavy rounded numerals with a stroke and extrusion.
- **Rendering:** Gradient faces with a dark outline.
- **Colour:** Measured: #170c12 32%, #f9c00b 17%, #fef97e 13%, #ba6d0b 11%.
- **Lighting:** Top highlight.
- **Variants:** One font per use.
- **Construction:** 1 page with a glyph table.
- **Measured:** mid-tone, vivid, warm, high contrast, strong highlights · brightness 46% · saturation 69% · contrast 96% · warm 100% / cool 0% · brighter towards: top (1)
- **Palette (measured):** #170c12 black 32%, #f9c00b gold 17%, #fef97e gold 13%, #ba6d0b orange 11%, #4b2e18 brown 9%, #fdf833 gold 4%

### Number font: the ROYAL progress, with a slash

`royal_progress` · atlas · 1 parts · largest 208×32 · sheet `sheets/royal_progress.webp`

- **Role:** Bitmap font for the ROYAL progress, with a slash.
- **Subject:** Digits 0 to 9 with comma and point.
- **Style:** Heavy rounded numerals with a stroke and extrusion.
- **Rendering:** Gradient faces with a dark outline.
- **Colour:** Measured: #d47d17 41%, #7e260b 26%, #f2aa40 16%, #a54f11 11%.
- **Lighting:** Top highlight.
- **Variants:** One font per use.
- **Construction:** 1 page with a glyph table.
- **Measured:** mid-tone, vivid, warm, medium contrast · brightness 46% · saturation 84% · contrast 57% · warm 100% / cool 0% · brighter towards: top (1)
- **Palette (measured):** #d47d17 orange 41%, #7e260b dark red 26%, #f2aa40 orange 16%, #a54f11 brown 11%, #a26553 red 3%, #c19890 red 2%

### Jackpot names

`main-textHolders` · atlas · 5 parts · largest 173×76 · sheet `sheets/main-textHolders.webp`

- **Role:** Names on the jackpot plates and orbs.
- **Subject:** MAJOR, MINOR, GRAND, MIDI, MINI.
- **Style:** Heavy rounded lettering with a dark outline.
- **Colour:** Magenta, teal, orange, blue, green. Measured: #0a0b12 29%, #ffffff 24%, #02f1cd 5%, #fd84fe 4%.
- **Variants:** Five names.
- **Construction:** 5 parts.
- **Notes:** MAJOR seen on an orb in play.
- **Measured:** mid-tone, vivid, warm and cool mixed, high contrast, strong highlights · brightness 47% · saturation 66% · contrast 98% · warm 31% / cool 53%
- **Palette (measured):** #0a0b12 black 29%, #ffffff white 24%, #02f1cd cyan 5%, #fd84fe light magenta 4%, #006454 dark cyan 3%, #14ae28 green 3%


## Provider interface (shared)

The provider's common controls, lobby and promotion art, the same in all its games. Not this game's art direction.

- `gr_ui_shop_button_1`: 1 parts
- `gr_ui_textures`: 43 parts
- `gr_autoplay_textures`: 8 parts
- `gr_bet_menu_textures`: 4 parts

## Typography

Typefaces embedded in the bundles (specimen: `sheets/_fonts.webp`): Carlito (Bold); Gilroy-Regular (?); League Spartan (Bold); League Spartan (Regular); My Font (Regular); Myriad Pro (Bold); Myriad Pro (Regular).

## How this was made, and its limits

- The demo was opened in a browser at 1280×720 and every art file it loaded was kept (capture.mjs). No session key was stored.
- The files were read as the images the game loaded, split where a sprite sheet description was found (extract.py): 3232 components cut from 145 textures, upright and unscaled.
- The art is at the size this client shipped it. Atlases carry a resize percentage (many are 50 to 69% of the source art), so the studio's working files are larger than what is here.
- Only the layout this viewport loaded was captured. A phone in portrait may load other backgrounds and sizes.
- Skeleton pictures are frames of the skeleton's own animations, drawn from the shipped parts (render_spine.py): bones, constraints, mesh deformation, clipping, colour and draw order are applied. Path constraints and two-colour tint are not, so a few effects can sit slightly off.
- Measures (palette, brightness, saturation, contrast, warm and cool, where the light sits) come from the pixels with fixed thresholds (measure.py), so two runs can be compared. Style, mood and technique are a reading by eye.
- The real game screens come from play of the same demo (the Game-GDDs capture of the same day, where one exists); they are the reference for how a character or a scene looks, and the skeleton frames are the reference for what it is built from.
- The blueprint of the whole package, piece by piece, is Art-package.md and art-package.json in the run folder.
- This is a competitor's art, kept for study inside the studio. It is a reference for direction and production method, not material to reuse.
