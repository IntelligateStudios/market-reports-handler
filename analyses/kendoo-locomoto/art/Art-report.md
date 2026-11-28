# Locomotoro: art report

kendoo · run `2026-11-28-1826-kendoo-locomotoro` · captured 2026-11-28

Source: the provider's free-play demo, https://betman-demo.head.kendoo.pro/betman-demo/static/game.html?token=…&game=locomotoro&wl=demo&title=Locomotoro&lang=en&exit_url=https://kendoo.com

**Extracted:** 3754 named components from 173 textures in 173 atlases; 74 Spine skeletons; 153 frame sequences (2729 frames); 7 fonts. Grouped into 106 units of art.

What is **measured** is computed from the pixels by `measure.py`. What is **read** is the analyst's reading of the sheets, with inference marked.

## Art direction (read)

A golden bull fused with a steam locomotive charges out of a violet desert night over a dark red reel board: hot gold, fire and red against cool purple, with western props on the reels and a riveted gold vault for the bonus.

**Style.** Stylised 3D-look digital painting with a comic, heroic edge. The hero is a sculpted gold object (the bull-headed locomotive), the one figure on the reels is a cartoon bull outlaw, the picture symbols are western props (hat, boots, lasso, money bag, wanted poster) painted as polished collectables, and the scene is a theatre set of flat mesa and cloud layers.

**Rendering.** Smooth render-like gradients with hard specular highlights on all metal, no outlines. Fire, glow, smoke and sparks are separate frame sequences on additive slots rather than painted into objects (inference from the blend modes and the sheets). Backdrops are soft blurred gradients; letters are bevelled with a dark extrusion.

**Colour.** Measured over the game's own art: near-black maroon #260a15 is 26% of all pixels, then orange #dc850b (13%), red #fc3604 (11%), blue-violet #392680 (8%), gold #f9e115 (6%) and light cream #fbf3e5 (6%). Read: the base scene is cool violet and blue (bg_main_game #351d5c 74%), everything that pays or acts is hot gold, orange and red, and the bonus turns the whole screen gold (vault wall #cf8303 45%). Jackpots are coded green (Mini), blue (Minor), purple (Major) and red (Grand).

**Lighting.** The light comes from the gold and the fire: the locomotive's eyes glow red, flames lick its base at higher levels, the Wild is lit from inside its coal, and the bonus vault is lit by a central burst. Objects are top- and top-left-lit with strong speculars; the night scene has a low cool glow on the horizon.

**Ambience.** Loud, hot and charging: a runaway train through a western night. The base game is moody violet with fire in front; the Toro Bonus is a closed gold vault; the big win screens are pure fire and coins.

**Shape language.** Heavy rounded masses (the bull head, coins, bell), long curling horns repeated on the logo, the Green Light symbol, the VIP Express title and the bonus gate head; square symbol tiles; rectangular glass bars for locked rows; circles for coins and jackpots.

**Materials.** Polished gold (locomotive, coins, gate, bell), lacquered enamel plates, leather and felt on the props, cloth bag and paper notes, coal and lava on the Wild, riveted brass plates in the vault, steam and fire.

**Typography and lettering.** Display words are drawn art in one family of heavy rounded capitals with a stroke and extrusion: the logo, LOCO SPINS, TORO BONUS, VIP EXPRESS, NICE, GREAT, LOCO WIN, BRAVO, RAGING!, RAMPAGE!, STAMPEDE! and the jackpot words. Numbers come in 11 bitmap fonts of one rounded numeral, coloured per use. Seven font files are embedded: League Spartan and Myriad Pro (game), Gilroy (Kendoo's game runner), and Carlito Bold.

**Motion.** 74 Spine 3.8.99 skeletons; 70 drawn here, the other four (ctrl_coin_piles, translate_fake_collect, main_ctrl_reel, shaker_events) hold no pictures. The bull-train has idle, impact, anticipation, award and level-up animations for four power levels; the fire trail rig has 945 animations, one per path. Every symbol has its own rig with a win animation; the special symbols add fall, idle, add and unlock animations.

**Variants and themes.** The bull-train in four power levels (bigger horns, red-hot head, flames); bonus coins in four skins (cash, Mini, Minor, Major); the base and Loco Spins scenes as one set of layers recoloured violet or red; landscape and portrait versions of every popup; a second money bag with silver coins (sym8_en_soc).

**How it is built.** 173 pictures hold 3,754 named sprites in 153 frame sequences (2,729 frames). Each skeleton has its own small atlas; loose sprites sit in TexturePacker sheets by game state. Symbols are about 140x120 px; backdrops are 1860x2144 px soft gradients (portrait size).

**Consistency.** High. One gold, one lettering family, one numeral, one fire treatment and the horn motif across logo, symbols and titles. The pieces outside it are Kendoo's shared runner buttons and the shared gamble and shop rigs.

**What to take from it.** (1) Fuse the theme into one hero object: here the bull and the locomotive are one golden sculpture, and the logo, the Green Light symbol, the gate and the VIP title all repeat its horns. (2) Give the hero levels: four power states of the same rig (horn size, heat, flames) tell the player the feature is building without new screens. (3) Keep the scene cool and the money hot: a violet night behind, gold, orange and red for everything that pays. (4) Build effects as reusable sequences on additive slots (fire frames, rings, bursts, trails); one fire kit serves the Wild, the frames, the anticipation and the big wins. (5) Recolour rather than redraw: the free spins scene is the base scene's layers in red. (6) Code jackpots by colour everywhere (green, blue, purple, red) on plates, coins and words.

## Colour, measured

The game's own art (provider interface left out): mid-tone, vivid, warm and cool mixed, medium contrast, strong highlights · brightness 40% · saturation 77% · contrast 42% · warm 69% / cool 27% · brighter towards: top (249), bottom (104), top-right (102)

Palette: #260a15 black 27%, #dc850b orange 13%, #fc3604 red 11%, #392680 blue 8%, #f9e115 gold 6%, #fbf3e5 light orange 6%, #6c1606 dark red 4%, #311747 dark purple 2%

| Art component | Units | Brightness | Saturation | Contrast | Warm / cool | Leading colours |
| --- | --- | --- | --- | --- | --- | --- |
| Backgrounds and environment | 12 | 20% | 79% | 25% | 43% / 54% | #260a16 black 51%, #3a2881 blue 16%, #d08307 orange 13% |
| Reel board | 9 | 34% | 84% | 46% | 95% / 1% | #2f070a black 49%, #f2be0c gold 13%, #ff1404 red 9% |
| Symbols | 19 | 52% | 76% | 60% | 81% / 12% | #f6b512 orange 13%, #f36607 orange 13%, #fceb51 gold 12% |
| Characters | 5 | 66% | 63% | 51% | 100% / 0% | #fceed6 light orange 23%, #f8cd8a light orange 22%, #fd2802 red 11% |
| Logo and title | 3 | 55% | 71% | 65% | 88% / 9% | #fa2e06 red 18%, #f9eedf light orange 17%, #e4b69b light orange 10% |
| Win celebrations and banners | 13 | 62% | 76% | 62% | 97% / 2% | #fc3004 red 20%, #fdea26 gold 18%, #f9efdd light orange 13% |
| Effects | 12 | 55% | 87% | 57% | 100% / 0% | #ff3903 red 59%, #fe8910 orange 11%, #fff581 light gold 8% |
| Game interface | 19 | 48% | 76% | 46% | 65% / 22% | #fc3a08 red 13%, #f8b211 orange 12%, #fcf8f4 light orange 12% |
| Typography | 11 | 45% | 81% | 88% | 100% / 0% | #4b0407 dark red 24%, #fbe725 gold 17%, #cd1615 red 14% |
| Provider interface (shared) | 3 | 66% | 62% | 9% | 61% / 7% | #ef9106 orange 41%, #ffffff white 27%, #e5547c red 8% |

## Backgrounds and environment

Full-screen scenes and the animated layers that sit on them.

### Free spins backdrop

`main_bg_fs` · atlas · 1 parts · largest 1860×2144 · sheet `sheets/main_bg_fs.webp`

- **Role:** The flat backdrop of Loco Spins.
- **Subject:** A dark red field with a gold glow.
- **Style:** Soft gradient.
- **Rendering:** Blur only.
- **Colour:** Dark red and gold. Measured: #3d0409 55%, #c36009 20%, #e7b914 16%, #8d1903 10%.
- **Lighting:** Glow on the horizon.
- **Ambience:** Heat.
- **Variants:** Recolour of main_bg_main.
- **Construction:** 1 picture.
- **Measured:** dark, vivid, warm, medium contrast, hard-edged · brightness 25% · saturation 94% · contrast 44% · warm 100% / cool 0%
- **Palette (measured):** #3d0409 dark red 55%, #c36009 orange 20%, #e7b914 gold 16%, #8d1903 dark red 10%

### Toro Bonus vault wall

`bg_vertical_bonus_basic` · atlas · 1 parts · largest 1860×2144 · sheet `sheets/bg_vertical_bonus_basic.webp`

- **Role:** Backdrop of the Toro Bonus: a riveted gold metal wall.
- **Subject:** Riveted metal plates lit by a gold burst.
- **Style:** Painted metal panel.
- **Rendering:** Soft lighting over hard plate edges and rivets.
- **Colour:** Orange-gold and brown. Measured: #cf8303 45%, #863602 31%, #270b01 17%, #e2ce07 8%.
- **Lighting:** A burst of light in the centre.
- **Ambience:** Inside a vault.
- **Materials:** Riveted brass plates.
- **Construction:** 1 picture.
- **Notes:** Seen in play during both Toro Bonuses.
- **Measured:** mid-tone, vivid, warm, medium contrast, hard-edged · brightness 39% · saturation 98% · contrast 42% · warm 100% / cool 0%
- **Palette (measured):** #cf8303 orange 45%, #863602 brown 31%, #270b01 black 17%, #e2ce07 gold 8%

### Main backdrop (portrait)

`main_bg_main` · atlas · 1 parts · largest 1860×2144 · sheet `sheets/main_bg_main.webp`

- **Role:** The flat backdrop behind the main scene.
- **Subject:** A dark purple field with a blue-white glow in the middle.
- **Style:** Soft gradient.
- **Rendering:** Blur only.
- **Colour:** Near-black purple and blue. Measured: #251123 79%, #39216c 12%, #7174e4 4%, #5039ab 3%.
- **Lighting:** A light source behind the horizon.
- **Ambience:** Night.
- **Variants:** Portrait size 1860x2144.
- **Construction:** 1 picture.
- **Measured:** dark, saturated, cool, medium contrast, hard-edged · brightness 14% · saturation 57% · contrast 35% · warm 8% / cool 85% · brighter towards: top (1)
- **Palette (measured):** #251123 black 79%, #39216c dark purple 12%, #7174e4 blue 4%, #5039ab blue 3%, #b4f0fc light cyan 2%

### VIP Express backdrop (landscape)

`vip_express_bg_h` · atlas · 1 parts · largest 1860×2144 · sheet `sheets/vip_express_bg_h.webp`

- **Role:** Backdrop of the VIP Express.
- **Subject:** Dark purple night with blue mesas.
- **Style:** Soft gradient.
- **Rendering:** Blur only.
- **Colour:** Purple and blue. Measured: #1c0814 69%, #361e6f 23%, #4341a9 8%.
- **Lighting:** Low horizon light.
- **Ambience:** Night.
- **Variants:** Landscape and portrait copies.
- **Construction:** 1 picture.
- **Notes:** Not reached in play.
- **Measured:** dark, vivid, cool, low contrast, hard-edged · brightness 10% · saturation 74% · contrast 2% · warm 4% / cool 93%
- **Palette (measured):** #1c0814 black 69%, #361e6f dark purple 23%, #4341a9 blue 8%

### VIP Express backdrop (portrait)

`vip_express_bg_v` · atlas · 1 parts · largest 1860×2144 · sheet `sheets/vip_express_bg_v.webp`

- **Role:** Portrait copy of the VIP Express backdrop.
- **Subject:** As vip_express_bg_h.
- **Style:** Soft gradient.
- **Rendering:** Blur only.
- **Colour:** Purple and blue. Measured: #22091b 56%, #3a2884 37%, #2e1149 5%.
- **Construction:** 1 picture.
- **Measured:** dark, vivid, cool, low contrast, hard-edged · brightness 12% · saturation 74% · contrast 2% · warm 5% / cool 90%
- **Palette (measured):** #22091b black 56%, #3a2884 blue 37%, #2e1149 dark purple 5%

### Coin heaps

`progress_coin_piles` · skeleton · 26 parts · largest 443×137 · sheet `sheets/progress_coin_piles.webp`

- **Role:** Gold coin heaps either side of the bull-train that grow (inference from 'lvl_up' animations).
- **Subject:** Heaps of gold coins.
- **Style:** 3D-look.
- **Rendering:** Many coins rendered in one heap; small coins fly off.
- **Colour:** Gold and orange. Measured: #c76915 38%, #782410 26%, #f7d43a 25%, #faf489 3%.
- **Lighting:** Top light.
- **Ambience:** Wealth piling up.
- **Materials:** Gold.
- **Variants:** Three sizes per heap.
- **Motion:** idle, impact and lvl_up for two heaps. Spine 3.8.99 skeleton, 84 bones, 63 slots, 18 animations as the file names them: pile1/lvl_up/1_to_2 (0.67 s), pile2/lvl_up/1_to_2 (0.67 s), pile2/lvl_up/1_to_3 (0.67 s), pile1/lvl_up/1_to_3 (0.67 s), pile2/lvl_up/2_to_3 (0.67 s), pile1/lvl_up/2_to_3 (0.67 s), pile2/impact/lvl_1 (0.67 s), pile2/idle/lvl_1 (6.0 s) and 10 more.
- **Construction:** 26 parts.
- **Skeleton (from the file):** Spine 3.8.99 · 84 bones · 63 slots · animations: pile1/lvl_up/1_to_2 (0.67 s), pile2/lvl_up/1_to_2 (0.67 s), pile2/lvl_up/1_to_3 (0.67 s), pile1/lvl_up/1_to_3 (0.67 s), pile2/lvl_up/2_to_3 (0.67 s), pile1/lvl_up/2_to_3 (0.67 s), pile2/impact/lvl_1 (0.67 s), pile2/idle/lvl_1 (6.0 s), pile1/idle/lvl_1 (6.0 s), pile1/impact/lvl_1 (0.67 s), pile2/impact/lvl_2 (0.67 s), pile2/idle/lvl_2 (6.0 s), pile1/idle/lvl_2 (6.0 s), pile1/impact/lvl_2 (0.67 s), pile2/impact/lvl_3 (0.67 s), pile2/idle/lvl_3 (6.0 s), pile1/idle/lvl_3 (6.0 s), pile1/impact/lvl_3 (0.67 s)
- **Measured:** mid-tone, vivid, warm, high contrast, hard-edged · brightness 51% · saturation 83% · contrast 70% · warm 100% / cool 0% · brighter towards: top-right (4), top (4), top-left (2)
- **Palette (measured):** #c76915 orange 38%, #782410 dark red 26%, #f7d43a gold 25%, #faf489 light gold 3%, #e8a319 orange 3%

### Loco Spins mesas

`bg_loco_spins` · skeleton · 9 parts · largest 375×158 · sheet `sheets/bg_loco_spins.webp`

- **Role:** The free spins scene: the same mesas in red.
- **Subject:** Red-orange mesas and clouds.
- **Style:** As the main scene.
- **Rendering:** As the main scene.
- **Colour:** Dark red and orange. Measured: #460307 73%, #9d2903 26%.
- **Lighting:** Hot light low on the horizon.
- **Ambience:** Dusk or fire.
- **Materials:** Rock, cloud.
- **Variants:** Recolour of bg_main_game.
- **Motion:** loop (6 s). Spine 3.8.99 skeleton, 17 bones, 13 slots, 1 animations as the file names them: loop (6.0 s).
- **Construction:** 9 parts.
- **Notes:** Free spins were not reached in play.
- **Skeleton (from the file):** Spine 3.8.99 · 17 bones · 13 slots · animations: loop (6.0 s)
- **Measured:** dark, vivid, warm, low contrast · brightness 12% · saturation 97% · contrast 21% · warm 100% / cool 0% · brighter towards: top-left (2), bottom-right (2), bottom-left (2)
- **Palette (measured):** #460307 dark red 73%, #9d2903 red 26%

### Main game mesas

`bg_main_game` · skeleton · 9 parts · largest 248×171 · sheet `sheets/bg_main_game.webp`

- **Role:** The base game's scene: purple desert mesas and clouds behind the reels.
- **Subject:** Layered mesa rocks and clouds in a night-blue haze.
- **Style:** Painted environment cut into layers.
- **Rendering:** Soft painterly forms with blurred edges; few details.
- **Colour:** Violet and blue. Measured: #351d5c 74%, #251021 17%, #6958e0 4%, #523da4 3%.
- **Lighting:** Cool moonlight from upper left.
- **Ambience:** Night desert; calm under the loud foreground.
- **Materials:** Rock, cloud.
- **Variants:** The same layers as the Loco Spins scene, recoloured.
- **Motion:** loop (12 s): clouds drift. Spine 3.8.99 skeleton, 19 bones, 13 slots, 1 animations as the file names them: loop (12.0 s).
- **Construction:** 9 parts.
- **Skeleton (from the file):** Spine 3.8.99 · 19 bones · 13 slots · animations: loop (12.0 s)
- **Measured:** dark, vivid, cool, low contrast · brightness 16% · saturation 66% · contrast 19% · warm 5% / cool 91% · brighter towards: right (2), bottom-left (2), top-right (1)
- **Palette (measured):** #351d5c dark purple 74%, #251021 black 17%, #6958e0 blue 4%, #523da4 blue 3%

### Low clouds

`fog` · skeleton · 4 parts · largest 236×56 · sheet `sheets/fog.webp`

- **Role:** Clouds along the bottom of the scene.
- **Subject:** Puffy cloud bands.
- **Style:** Painted.
- **Rendering:** Soft.
- **Colour:** Purple for the main game, red for Loco Spins. Measured: #412c7c 49%, #7b180b 40%, #b23317 10%.
- **Materials:** Cloud.
- **Variants:** Two colourings.
- **Motion:** Slow drift (6 to 12 s). Spine 3.8.99 skeleton, 10 bones, 8 slots, 6 animations as the file names them: mg/idle_long_l (12.0 s), loco_spins/idle_long_l (12.0 s), mg/idle_long_r (12.0 s), loco_spins/idle_long_r (12.0 s), loco_spins/idle_short_l (6.0 s), loco_spins/idle_short_r (6.0 s).
- **Construction:** 4 parts.
- **Skeleton (from the file):** Spine 3.8.99 · 10 bones · 8 slots · animations: mg/idle_long_l (12.0 s), loco_spins/idle_long_l (12.0 s), mg/idle_long_r (12.0 s), loco_spins/idle_long_r (12.0 s), loco_spins/idle_short_l (6.0 s), loco_spins/idle_short_r (6.0 s)
- **Measured:** dark, vivid, warm and cool mixed, low contrast · brightness 21% · saturation 78% · contrast 21% · warm 50% / cool 50% · brighter towards: top (4)
- **Palette (measured):** #412c7c purple 49%, #7b180b dark red 40%, #b23317 red 10%

### Bonus board flash

`coin_trigger_bg` · skeleton · 35 parts · largest 224×224 · sheet `sheets/coin_trigger_bg.webp`

- **Role:** Flash of the bonus grid when the Toro Bonus starts.
- **Subject:** A glowing yellow-white grid.
- **Style:** Light effect.
- **Rendering:** Additive.
- **Colour:** Gold and white. Measured: #fdec07 40%, #ff6d01 27%, #ffffed 20%, #ffaf02 6%.
- **Materials:** Light.
- **Motion:** start (1.2 s). Spine 3.8.99 skeleton, 81 bones, 60 slots, 1 animations as the file names them: start (1.17 s).
- **Construction:** 35 parts.
- **Skeleton (from the file):** Spine 3.8.99 · 81 bones · 60 slots · animations: start (1.17 s)
- **Measured:** bright, vivid, warm, medium contrast, glow or soft effect, strong highlights · brightness 79% · saturation 78% · contrast 27% · warm 98% / cool 1% · brighter towards: left (5), bottom-left (5)
- **Palette (measured):** #fdec07 gold 40%, #ff6d01 orange 27%, #ffffed light gold 20%, #ffaf02 orange 6%, #fffa76 gold 5%

### Golden Gate backdrop

`gates_background` · skeleton · 2 parts · largest 228×74 · sheet `sheets/gates_background.webp`

- **Role:** Backdrop strip behind the Golden Gate.
- **Subject:** Dark blue sky with red speed lines and a rail of lights.
- **Style:** Painted strip.
- **Rendering:** Soft.
- **Colour:** Dark violet and blue with red. Measured: #2e1142 62%, #3e2a8d 27%, #434cb4 6%, #ff1a05 2%.
- **Ambience:** Speed.
- **Motion:** idle (1 s). Spine 3.8.99 skeleton, 5 bones, 5 slots, 1 animations as the file names them: idle (1.0 s).
- **Construction:** 2 parts.
- **Notes:** Not reached in play.
- **Skeleton (from the file):** Spine 3.8.99 · 5 bones · 5 slots · animations: idle (1.0 s)
- **Measured:** dark, vivid, cool, low contrast, hard-edged · brightness 16% · saturation 73% · contrast 24% · warm 10% / cool 84% · brighter towards: top-right (1)
- **Palette (measured):** #2e1142 dark purple 62%, #3e2a8d blue 27%, #434cb4 blue 6%, #ff1a05 red 2%

### VIP Express clouds

`bg_vip_express` · skeleton · 19 parts · largest 469×199 · sheet `sheets/bg_vip_express.webp`

- **Role:** Cloud and rock layers of the VIP Express scene.
- **Subject:** Purple clouds and dark rock bands.
- **Style:** Painted layers.
- **Rendering:** Soft edges.
- **Colour:** Blue-violet. Measured: #3d2e92 64%, #270b2c 32%, #301258 4%.
- **Ambience:** Night ride.
- **Materials:** Cloud, rock.
- **Variants:** Portrait and landscape loops.
- **Motion:** Clouds drift (12 s loops). Spine 3.8.99 skeleton, 19 bones, 19 slots, 2 animations as the file names them: portrait/loop_vip_express (12.0 s), landscape/loop_vip_express (12.0 s).
- **Construction:** 19 parts.
- **Skeleton (from the file):** Spine 3.8.99 · 19 bones · 19 slots · animations: portrait/loop_vip_express (12.0 s), landscape/loop_vip_express (12.0 s)
- **Measured:** dark, vivid, cool, low contrast · brightness 17% · saturation 72% · contrast 9% · warm 3% / cool 94% · brighter towards: bottom-right (7), bottom-left (4), bottom (1)
- **Palette (measured):** #3d2e92 blue 64%, #270b2c black 32%, #301258 dark purple 4%


## Reel board

The frame, the reel backing, dividers, win lines and what holds the symbols.

### Bonus cell

`plate` · atlas · 1 parts · largest 124×98 · sheet `sheets/plate.webp`

- **Role:** One empty cell of the Toro Bonus grid.
- **Subject:** A dark red tile with a faint circular dial.
- **Style:** Flat.
- **Rendering:** Dark.
- **Colour:** Dark red. Measured: #400a05 94%, #7a251f 6%.
- **Construction:** 1 picture.
- **Measured:** dark, vivid, warm, low contrast, hard-edged · brightness 9% · saturation 92% · contrast 17% · warm 100% / cool 0%
- **Palette (measured):** #400a05 dark red 94%, #7a251f red 6%

### Reel frame

`reels_cut` · atlas · 1 parts · largest 663×634 · sheet `sheets/reels_cut.webp`

- **Role:** Gold frame around the reels.
- **Subject:** A gold border.
- **Style:** Flat.
- **Rendering:** Bright gold edge.
- **Colour:** Gold on dark. Measured: #1a050a 43%, #f0c20e 30%, #f9f04e 15%, #b67503 7%.
- **Materials:** Gold.
- **Construction:** 1 picture.
- **Measured:** mid-tone, vivid, warm, medium contrast, hard-edged, strong highlights · brightness 46% · saturation 83% · contrast 49% · warm 100% / cool 0%
- **Palette (measured):** #1a050a black 43%, #f0c20e gold 30%, #f9f04e gold 15%, #b67503 brown 7%, #fafd06 gold 3%, #fbeda4 light gold 2%

### Rail line

`rails` · atlas · 1 parts · largest 2595×47 · sheet `sheets/rails.webp`

- **Role:** A long rail strip (inference: the track the VIP train runs on).
- **Subject:** A rail with sleepers.
- **Style:** Flat.
- **Rendering:** Soft.
- **Colour:** Dark magenta. Measured: #391b2c 86%, #643345 14%.
- **Materials:** Rail.
- **Construction:** 1 picture.
- **Measured:** dark, saturated, warm and cool mixed, low contrast, glow or soft effect · brightness 15% · saturation 53% · contrast 15% · warm 65% / cool 0% · brighter towards: bottom (1)
- **Palette (measured):** #391b2c dark magenta 86%, #643345 dark red 14%

### Locked row marker

`bonus-blocker` · atlas · 1 parts · largest 317×93 · sheet `sheets/bonus-blocker.webp`

- **Role:** Marks a locked row: green light, arrow, padlock.
- **Subject:** Green Light symbol, arrow and lock.
- **Style:** Icon.
- **Colour:** Green and gold. Measured: #0e0301 26%, #4ece22 10%, #fcde3c 9%, #e98816 9%.
- **Construction:** 1 picture.
- **Notes:** Seen in play on every bonus row 4 to 6.
- **Measured:** mid-tone, vivid, warm and cool mixed, high contrast, glow or soft effect · brightness 42% · saturation 70% · contrast 90% · warm 67% / cool 16% · brighter towards: top-left (1)
- **Palette (measured):** #0e0301 black 26%, #4ece22 green 10%, #fcde3c gold 9%, #e98816 orange 9%, #621905 dark red 8%, #ab2d0d red 6%

### Bonus grid lines

`bonus-reel` · atlas · 1 parts · largest 643×614 · sheet `sheets/bonus-reel.webp`

- **Role:** The gold grid of the Toro Bonus board.
- **Subject:** Thin gold lines.
- **Style:** Flat.
- **Colour:** Gold. Measured: #ca8b03 90%, #9f4304 8%.
- **Construction:** 1 picture.
- **Measured:** mid-tone, vivid, warm, low contrast, glow or soft effect · brightness 54% · saturation 98% · contrast 9% · warm 100% / cool 0%
- **Palette (measured):** #ca8b03 orange 90%, #9f4304 brown 8%

### Base game reels

`main-reel` · atlas · 2 parts · largest 720×374 · sheet `sheets/main-reel.webp`

- **Role:** The reel window of the base game.
- **Subject:** Five dark red columns in a thin orange frame.
- **Style:** Flat panel.
- **Rendering:** Dark gradient columns.
- **Colour:** Dark red-black. Measured: #340405 90%, #d96c1f 5%, #793811 3%.
- **Ambience:** Recedes behind the symbols.
- **Variants:** Two copies.
- **Construction:** 2 parts.
- **Measured:** dark, vivid, warm, medium contrast, hard-edged · brightness 10% · saturation 90% · contrast 44% · warm 100% / cool 0% · brighter towards: top (2)
- **Palette (measured):** #340405 black 90%, #d96c1f orange 5%, #793811 brown 3%

### Toro Bonus board fire

`toro_bonus_reels_5x6` · skeleton · 31 parts · largest 159×337 · sheet `sheets/toro_bonus_reels_5x6.webp`

- **Role:** Fire frame around the 5x6 bonus board.
- **Subject:** Flaming border frames.
- **Style:** Effect.
- **Rendering:** Frame sequences.
- **Colour:** Red and orange. Measured: #ff1404 50%, #ff5917 18%, #ffe78d 12%, #ff903f 11%.
- **Lighting:** Self-lit.
- **Ambience:** Heat.
- **Materials:** Fire.
- **Variants:** Landscape and portrait.
- **Motion:** ls/pt start and idle. Spine 3.8.99 skeleton, 9 bones, 7 slots, 4 animations as the file names them: ls_idle (1.0 s), ls_start (1.0 s), pt_idle (1.0 s), pt_start (1.0 s).
- **Construction:** 31 parts.
- **Skeleton (from the file):** Spine 3.8.99 · 9 bones · 7 slots · animations: ls_idle (1.0 s), ls_start (1.0 s), pt_idle (1.0 s), pt_start (1.0 s)
- **Measured:** mid-tone, vivid, warm, high contrast, glow or soft effect · brightness 47% · saturation 83% · contrast 64% · warm 100% / cool 0% · brighter towards: bottom (3), right (2)
- **Palette (measured):** #ff1404 red 50%, #ff5917 orange 18%, #ffe78d light gold 12%, #ff903f orange 11%, #fffffe light gold 4%, #ffb864 orange 4%

### Golden Gate panel

`gates_bull` · skeleton · 23 parts · largest 666×219 · sheet `sheets/gates_bull.webp`

- **Role:** The gold double panel above the bonus board (paytable page 7).
- **Subject:** Riveted gold doors.
- **Style:** 3D-look.
- **Rendering:** Polished gold.
- **Colour:** Gold. Measured: #fccf08 38%, #da8302 20%, #ff9468 11%, #ffe777 9%.
- **Lighting:** Top light.
- **Ambience:** A vault door.
- **Materials:** Gold plate, rivets.
- **Variants:** Closed, pending, open.
- **Motion:** idle_closed, pending, open. Spine 3.8.99 skeleton, 12 bones, 16 slots, 5 animations as the file names them: idle_closed (2.67 s), open (2.17 s), open_end (1.3 s), open_idle (1.0 s), pending (1.0 s).
- **Construction:** 23 parts.
- **Skeleton (from the file):** Spine 3.8.99 · 12 bones · 16 slots · animations: idle_closed (2.67 s), open (2.17 s), open_end (1.3 s), open_idle (1.0 s), pending (1.0 s)
- **Measured:** bright, vivid, warm, medium contrast, strong highlights · brightness 68% · saturation 82% · contrast 49% · warm 100% / cool 0% · brighter towards: top-right (1)
- **Palette (measured):** #fccf08 gold 38%, #da8302 orange 20%, #ff9468 orange 11%, #ffe777 gold 9%, #ae4f04 brown 9%, #f8efec light orange 4%

### Locked row bar

`locker_panel` · skeleton · 19 parts · largest 654×109 · sheet `sheets/locker_panel.webp`

- **Role:** The bar over a locked row of the bonus board with its lights.
- **Subject:** A glass bar with gold ends and red/green lights.
- **Style:** UI-like 3D.
- **Rendering:** Glass and metal render.
- **Colour:** Dark red with green and red lights. Measured: #310404 32%, #99f202 14%, #ffea10 12%, #780e02 8%.
- **Lighting:** Lit bulbs.
- **Materials:** Glass, gold.
- **Variants:** Inactive, active and unlock states, gate versions.
- **Motion:** 16 animations. Spine 3.8.99 skeleton, 23 bones, 39 slots, 16 animations as the file names them: active_unlock_end (0.87 s), gates/active_unlock_end2 (0.87 s), active_unlock_pending (1.0 s), gates/active_unlock_pending2 (1.23 s), inactive_idle (2.0 s), gates/inactive_idle2 (4.0 s), inactive_to_active (1.0 s), gates/inactive_to_active2 (1.0 s) and 8 more.
- **Construction:** 19 parts.
- **Skeleton (from the file):** Spine 3.8.99 · 23 bones · 39 slots · animations: active_unlock_end (0.87 s), gates/active_unlock_end2 (0.87 s), active_unlock_pending (1.0 s), gates/active_unlock_pending2 (1.23 s), inactive_idle (2.0 s), gates/inactive_idle2 (4.0 s), inactive_to_active (1.0 s), gates/inactive_to_active2 (1.0 s), inactive_unlock_end (0.87 s), gates/inactive_unlock_end2 (0.87 s), start (0.67 s), gates/start2 (0.67 s), start_to_active (0.67 s), gates/start_to_active2 (0.67 s), start_to_inactive (0.67 s), gates/start_to_inactive2 (0.67 s)
- **Measured:** mid-tone, vivid, warm, medium contrast, glow or soft effect · brightness 44% · saturation 86% · contrast 29% · warm 71% / cool 12% · brighter towards: top (5)
- **Palette (measured):** #310404 black 32%, #99f202 green 14%, #ffea10 gold 12%, #780e02 dark red 8%, #50cd08 green 7%, #b63804 brown 6%


## Symbols

Every reel symbol: its still picture and its animated skeleton.

### Blurred symbols for spinning

`main-symbols` · atlas · 80 parts · largest 244×205 · sheet `sheets/main-symbols.webp`

- **Role:** The symbols as they look on turning reels.
- **Subject:** Every symbol in a vertically blurred copy.
- **Style:** As the symbols.
- **Rendering:** Motion blur baked into the pictures.
- **Colour:** As the symbols. Measured: #3c352b 12%, #f46105 12%, #f1a612 11%, #1a1513 10%.
- **Variants:** One blurred copy per symbol.
- **Motion:** Swapped in while reels spin (inference from the blur).
- **Construction:** 80 frames named sym<n>.
- **Measured:** mid-tone, vivid, warm, high contrast · brightness 46% · saturation 72% · contrast 64% · warm 76% / cool 15% · brighter towards: top (18), top-left (12), bottom-right (8)
- **Palette (measured):** #3c352b brown 12%, #f46105 orange 12%, #f1a612 orange 11%, #1a1513 black 10%, #f9dd3b gold 8%, #7c1b08 dark red 6%

### Jackpot coin turns

`coins` · skeleton · 120 parts · largest 115×115 · sheet `sheets/coins.webp`

- **Role:** Spinning coin frames for the bonus coins by jackpot colour.
- **Subject:** Gold coins with green, blue, violet or plain gold rims, seen turning.
- **Style:** 3D-look coin.
- **Rendering:** Pre-rendered turn in 30-frame sequences, not a rig.
- **Colour:** Gold with blue, green and violet rims. Measured: #fded4e 23%, #f0b618 22%, #cb740f 16%, #97450c 11%.
- **Lighting:** Top light.
- **Ambience:** Treasure.
- **Materials:** Gold and enamel.
- **Variants:** Four colourings: plain, mini (green), minor (blue), major (violet).
- **Motion:** Each animation plays a 30-frame coin turn. Spine 3.8.99 skeleton, 6 bones, 4 slots, 4 animations as the file names them: coin (0.97 s), coin_major (0.97 s), coin_mini (0.97 s), coin_minor (0.97 s).
- **Construction:** 120 parts in four sequences.
- **Skeleton (from the file):** Spine 3.8.99 · 6 bones · 4 slots · animations: coin (0.97 s), coin_major (0.97 s), coin_mini (0.97 s), coin_minor (0.97 s)
- **Measured:** mid-tone, vivid, warm, high contrast, hard-edged, strong highlights · brightness 61% · saturation 80% · contrast 73% · warm 83% / cool 13% · brighter towards: left (21), top (16), top-right (7)
- **Palette (measured):** #fded4e gold 23%, #f0b618 orange 22%, #cb740f orange 16%, #97450c brown 11%, #fffeca light gold 4%

### Collect symbol (fire vortex)

`sym18` · skeleton · 82 parts · largest 256×256 · sheet `sheets/sym18.webp`

- **Role:** The Collect symbol of the Toro Bonus: gathers the prizes of all landed Bonus and Collect symbols (paytable page 5).
- **Subject:** A swirling fire vortex in a ring.
- **Style:** Painted effect object.
- **Rendering:** Additive fire rings and swirl frames, soft glows.
- **Colour:** Orange, red and pale gold. Measured: #fb6c12 35%, #ff0a01 27%, #fce74b 11%, #fcf9ea 9%.
- **Lighting:** Self-lit.
- **Ambience:** A furnace mouth sucking in coins (inference).
- **Materials:** Fire.
- **Variants:** Ring frames at several sizes.
- **Motion:** Fall, idle, add, impact, win and collect: the vortex spins and pulses. Spine 3.8.99 skeleton, 40 bones, 36 slots, 6 animations as the file names them: add (1.0 s), collect (2.0 s), fall (1.0 s), idle (2.0 s), impact (1.0 s), win (1.0 s).
- **Construction:** 82 parts.
- **Skeleton (from the file):** Spine 3.8.99 · 40 bones · 36 slots · animations: add (1.0 s), collect (2.0 s), fall (1.0 s), idle (2.0 s), impact (1.0 s), win (1.0 s)
- **Measured:** mid-tone, vivid, warm, medium contrast, strong highlights · brightness 57% · saturation 79% · contrast 46% · warm 100% / cool 0% · brighter towards: bottom-left (2), top (2)
- **Palette (measured):** #fb6c12 orange 35%, #ff0a01 red 27%, #fce74b gold 11%, #fcf9ea light gold 9%, #f8e399 light gold 8%, #febd10 orange 5%

### Low symbol J

`sym2` · skeleton · 5 parts · largest 56×81 · sheet `sheets/sym2.webp`

- **Role:** One of the five low-paying card symbols (10, J, Q, K, A); the paytable's page 2 lists them at 1.00 for five.
- **Subject:** The character J as a heavy serif letter.
- **Style:** Fat bevelled capital in dark gold-brown with a light cream rim, no tile behind it.
- **Rendering:** Flat dark face with a narrow cream-to-gold bevel and a black drop shadow; crisp edges, no texture.
- **Colour:** Near-black face with warm cream and tan rims; the five letters share one colouring. Measured: #09070a 73%, #46352a 8%, #f6d8a9 5%, #a67f53 4%.
- **Lighting:** Top-lit bevel; one white star glint is the only light effect.
- **Ambience:** Quiet and uniform, so the western picture symbols read first.
- **Materials:** Dark lacquer inside a brushed brass rim (inference from the rim's gradient).
- **Variants:** Four copies: shadow, gold, plain and an additive copy for the win flash; a blurred spin copy sits in the main-symbols sequences.
- **Motion:** One win animation: the additive copy flashes over the letter and a star glint passes. Spine 3.8.99 skeleton, 5 bones, 8 slots, 1 animations as the file names them: win (1.0 s).
- **Construction:** 5 parts: shadow, plain letter, gold letter, additive letter, star.
- **Notes:** All five royals are built the same way: one treatment, five outlines.
- **Skeleton (from the file):** Spine 3.8.99 · 5 bones · 8 slots · animations: win (1.0 s)
- **Measured:** dark, saturated, warm, medium contrast · brightness 18% · saturation 32% · contrast 48% · warm 97% / cool 0% · brighter towards: bottom-left (1)
- **Palette (measured):** #09070a black 73%, #46352a brown 8%, #f6d8a9 light orange 5%, #a67f53 orange 4%, #d8ae7b orange 4%, #fffcf1 light gold 4%

### Green Light

`sym19` · skeleton · 104 parts · largest 205×205 · sheet `sheets/sym19.webp`

- **Role:** The Green Light symbol of the Toro Bonus: it unlocks a row (paytable page 6).
- **Subject:** A green glowing orb in a gold ring with two gold horns.
- **Style:** Emblem, 3D-look.
- **Rendering:** Bright radial gradient in the orb, gold rim with highlights, additive green rings.
- **Colour:** Neon green inside gold; red rings on the 'pending' animation. Measured: #ff0a00 20%, #06ff00 16%, #fc8e02 12%, #fcee0e 10%.
- **Lighting:** Self-lit orb.
- **Ambience:** A signal light: go.
- **Materials:** Gold metal, green glass light.
- **Variants:** Grey version (bottom_gray) for locked state.
- **Motion:** Fall, idle, unlock_start, unlock_pending and unlock_end: the orb lights and spins its rings. Spine 3.8.99 skeleton, 25 bones, 68 slots, 7 animations as the file names them: fall (1.0 s), fall_pending (1.0 s), idle (3.0 s), unlock_end (1.0 s), unlock_end_v2 (1.0 s), unlock_pending (1.0 s), unlock_start (1.0 s).
- **Construction:** 104 parts.
- **Notes:** The green signal light and the lock icons make the bonus's rows read as railway signals (inference).
- **Skeleton (from the file):** Spine 3.8.99 · 25 bones · 68 slots · animations: fall (1.0 s), fall_pending (1.0 s), idle (3.0 s), unlock_end (1.0 s), unlock_end_v2 (1.0 s), unlock_pending (1.0 s), unlock_start (1.0 s)
- **Measured:** mid-tone, vivid, warm and cool mixed, medium contrast, strong highlights · brightness 60% · saturation 87% · contrast 52% · warm 60% / cool 18% · brighter towards: top (10), bottom (9), top-left (7)
- **Palette (measured):** #ff0a00 red 20%, #06ff00 green 16%, #fc8e02 orange 12%, #fcee0e gold 10%, #80fc08 green 7%, #fefef1 light gold 6%

### Cowboy boots

`sym9` · skeleton · 46 parts · largest 140×120 · sheet `sheets/sym9.webp`

- **Role:** Picture symbol at 2.00 for five.
- **Subject:** A pair of spurred leather cowboy boots on a blue tile.
- **Style:** Painterly 3D-look object on a square tile.
- **Rendering:** Soft render shading, polished highlights on the leather, a blue glow behind.
- **Colour:** Dark brown leather on steel blue. Measured: #293250 39%, #1a0d10 14%, #46648d 10%, #a2c5d1 9%.
- **Lighting:** Top light; the tile glows from behind.
- **Ambience:** Ranch wardrobe.
- **Materials:** Leather, brass buckles, steel spurs.
- **Variants:** Per-boot parts with mid and toe pieces for squash; sweep sequences.
- **Motion:** The boots stamp and a light sweep runs over them. Spine 3.8.99 skeleton, 16 bones, 25 slots, 1 animations as the file names them: win (1.0 s).
- **Construction:** 46 parts: tile, frame, two boots in pieces, clamps, whips, sweeps.
- **Skeleton (from the file):** Spine 3.8.99 · 16 bones · 25 slots · animations: win (1.0 s)
- **Measured:** mid-tone, saturated, warm and cool mixed, high contrast · brightness 33% · saturation 52% · contrast 63% · warm 36% / cool 63% · brighter towards: top (2), bottom-right (1), top-left (1)
- **Palette (measured):** #293250 dark blue 39%, #1a0d10 black 14%, #46648d blue 10%, #a2c5d1 cyan 9%, #5f2a0f brown 8%, #6f96ad blue 5%

### Bell (Scatter)

`sym13` · skeleton · 113 parts · largest 212×209 · sheet `sheets/sym13.webp`

- **Role:** The Scatter: reels 2, 3 and 4 in the base game; three trigger 5 Loco Spins (paytable page 10).
- **Subject:** A golden locomotive bell on a red-gold mount with a pull lever.
- **Style:** Polished 3D-look object.
- **Rendering:** Smooth metal render with hard specular highlights, a fire ring behind on trigger.
- **Colour:** Gold and orange with red fire. Measured: #fe5303 58%, #fdc817 15%, #f21103 6%, #fd9712 3%.
- **Lighting:** Strong top light, bright specular rim.
- **Ambience:** A train's bell ringing: urgent.
- **Materials:** Brass, iron sphere, fire.
- **Variants:** Lever, top element and ball in pieces so the bell can swing.
- **Motion:** Anticipation, fall, idle and win: the bell swings, the lever pulls and fire rings burst. Spine 3.8.99 skeleton, 57 bones, 56 slots, 4 animations as the file names them: anticipation (1.0 s), fall (1.0 s), idle (3.0 s), win (1.0 s).
- **Construction:** 113 parts.
- **Skeleton (from the file):** Spine 3.8.99 · 57 bones · 56 slots · animations: anticipation (1.0 s), fall (1.0 s), idle (3.0 s), win (1.0 s)
- **Measured:** mid-tone, vivid, warm, medium contrast, glow or soft effect · brightness 52% · saturation 91% · contrast 50% · warm 99% / cool 0% · brighter towards: top-left (1), top-right (1), left (1)
- **Palette (measured):** #fe5303 orange 58%, #fdc817 gold 15%, #f21103 red 6%, #fd9712 orange 3%, #fffde8 light gold 3%

### Wild (coal)

`sym12` · skeleton · 99 parts · largest 198×198 · sheet `sheets/sym12.webp`

- **Role:** The Wild: on reels 2 to 5, substitutes for all but Bonus and Scatter (paytable page 3).
- **Subject:** A glowing coal lump split by fire with WILD lettering across it.
- **Style:** Stylised 3D-look emblem.
- **Rendering:** Cracked rock with lava light inside, flame sequences around it, the word in heavy gold letters.
- **Colour:** Hot orange and red on black coal. Measured: #fd4503 50%, #feb110 12%, #fff452 10%, #a41318 6%.
- **Lighting:** Lit from within; the flames are the light.
- **Ambience:** Engine furnace (inference from the theme: coal feeds the locomotive).
- **Materials:** Coal rock, fire, gold letters.
- **Variants:** Letters W-I-L-D as single parts so they can land one by one; rock in eleven pieces.
- **Motion:** Fall, idle, win, add and award animations: the coal glows, fragments burst and the letters drop. Spine 3.8.99 skeleton, 39 bones, 69 slots, 5 animations as the file names them: add (1.0 s), award (1.0 s), fall (1.0 s), idle (2.0 s), win (1.0 s).
- **Construction:** 99 parts.
- **Skeleton (from the file):** Spine 3.8.99 · 39 bones · 69 slots · animations: add (1.0 s), award (1.0 s), fall (1.0 s), idle (2.0 s), win (1.0 s)
- **Measured:** mid-tone, vivid, warm, medium contrast, strong highlights · brightness 48% · saturation 88% · contrast 56% · warm 100% / cool 0% · brighter towards: bottom (8), bottom-left (5), top-left (4)
- **Palette (measured):** #fd4503 orange 50%, #feb110 orange 12%, #fff452 gold 10%, #a41318 red 6%, #34080b black 6%, #f10804 red 4%

### Bonus coin

`coin_sym` · skeleton · 96 parts · largest 325×282 · sheet `sheets/coin_sym.webp`

- **Role:** The Bonus symbol: a gold coin carrying a cash value or a jackpot name (Mini, Minor, Major) on the reels and in the Toro Bonus.
- **Subject:** A large gold coin with a ridged rim and, by skin, a coloured ring and jackpot word.
- **Style:** 3D-look coin.
- **Rendering:** Smooth gold gradient, sharp specular highlights, a burst and flare kit around it.
- **Colour:** Gold, with blue, green and violet rings for the jackpot skins. Measured: #fee611 17%, #f5a50c 16%, #cc6005 16%, #fcf4a3 14%.
- **Lighting:** Top-left light; strong glints.
- **Ambience:** Treasure; the board fills with it in the bonus.
- **Materials:** Polished gold, coloured enamel rings.
- **Variants:** Four skins (bonus, mini, minor, major) with the same 8 animations each.
- **Motion:** Fall, idle, win, add, add_saver and anticipation: the coin flips (30-frame sequences), glows and bursts. Spine 3.8.99 skeleton, 25 bones, 25 slots, 32 animations as the file names them: bonus/add (1.0 s), mini/add (1.0 s), major/add (1.0 s), minor/add (1.0 s), bonus/add_saver (1.43 s), mini/add_saver (1.43 s), major/add_saver (1.43 s), minor/add_saver (1.43 s) and 24 more.
- **Construction:** 96 parts.
- **Skeleton (from the file):** Spine 3.8.99 · 25 bones · 25 slots · animations: bonus/add (1.0 s), mini/add (1.0 s), major/add (1.0 s), minor/add (1.0 s), bonus/add_saver (1.43 s), mini/add_saver (1.43 s), major/add_saver (1.43 s), minor/add_saver (1.43 s), bonus/add_saver_l (1.43 s), mini/add_saver_l (1.43 s), major/add_saver_l (1.43 s), minor/add_saver_l (1.43 s), bonus/anticipation (1.0 s), mini/anticipation (1.0 s), major/anticipation (1.0 s), minor/anticipation (1.0 s), bonus/fall (1.0 s), mini/fall (1.0 s), major/fall (1.0 s), minor/fall (1.0 s), minor/fall_bg (1.0 s), mini/fall_bg (1.0 s), major/fall_bg (1.0 s), bonus/fall_bg (1.0 s), bonus/idle (3.0 s), mini/idle (3.0 s), major/idle (3.0 s), minor/idle (3.0 s), bonus/win (1.0 s), mini/win (1.0 s), major/win (1.0 s), minor/win (1.0 s)
- **Measured:** bright, vivid, warm, medium contrast, strong highlights · brightness 68% · saturation 78% · contrast 55% · warm 87% / cool 10% · brighter towards: top (9), right (5), left (4)
- **Palette (measured):** #fee611 gold 17%, #f5a50c orange 16%, #cc6005 orange 16%, #fcf4a3 light gold 14%, #feee57 gold 9%, #fcf6f1 light orange 3%

### Low symbol Q

`sym3` · skeleton · 5 parts · largest 76×89 · sheet `sheets/sym3.webp`

- **Role:** One of the five low-paying card symbols (10, J, Q, K, A); the paytable's page 2 lists them at 1.00 for five.
- **Subject:** The character Q as a heavy serif letter.
- **Style:** Fat bevelled capital in dark gold-brown with a light cream rim, no tile behind it.
- **Rendering:** Flat dark face with a narrow cream-to-gold bevel and a black drop shadow; crisp edges, no texture.
- **Colour:** Near-black face with warm cream and tan rims; the five letters share one colouring. Measured: #0a070b 74%, #453328 7%, #9c7547 5%, #d5ad78 5%.
- **Lighting:** Top-lit bevel; one white star glint is the only light effect.
- **Ambience:** Quiet and uniform, so the western picture symbols read first.
- **Materials:** Dark lacquer inside a brushed brass rim (inference from the rim's gradient).
- **Variants:** Four copies: shadow, gold, plain and an additive copy for the win flash; a blurred spin copy sits in the main-symbols sequences.
- **Motion:** One win animation: the additive copy flashes over the letter and a star glint passes. Spine 3.8.99 skeleton, 6 bones, 9 slots, 1 animations as the file names them: win (1.0 s).
- **Construction:** 5 parts: shadow, plain letter, gold letter, additive letter, star.
- **Notes:** All five royals are built the same way: one treatment, five outlines.
- **Skeleton (from the file):** Spine 3.8.99 · 6 bones · 9 slots · animations: win (1.0 s)
- **Measured:** dark, saturated, warm and cool mixed, medium contrast, hard-edged · brightness 17% · saturation 30% · contrast 48% · warm 70% / cool 0% · brighter towards: top (1), bottom-right (1)
- **Palette (measured):** #0a070b black 74%, #453328 brown 7%, #9c7547 orange 5%, #d5ad78 orange 5%, #f2d8a7 light orange 5%, #fef7e4 light orange 3%

### Cowboy hat

`sym10` · skeleton · 26 parts · largest 140×120 · sheet `sheets/sym10.webp`

- **Role:** Picture symbol at 2.00 for five.
- **Subject:** A dark brown cowboy hat with a cartridge band on a magenta tile.
- **Style:** Painterly 3D-look object on a square tile.
- **Rendering:** Soft render shading with a bright rim on the brim; the tile is a soft pink glow.
- **Colour:** Brown hat on magenta-pink. Measured: #2b1221 44%, #c1709d 24%, #8c5063 16%, #5d3045 12%.
- **Lighting:** Top-left light; back glow from the tile.
- **Ambience:** Ranch wardrobe.
- **Materials:** Felt, leather band, brass bullets.
- **Variants:** Hat in body, brim, cover and upper pieces; bullet parts.
- **Motion:** The hat tilts and the bullets catch light. Spine 3.8.99 skeleton, 12 bones, 18 slots, 1 animations as the file names them: win (1.0 s).
- **Construction:** 26 parts.
- **Skeleton (from the file):** Spine 3.8.99 · 12 bones · 18 slots · animations: win (1.0 s)
- **Measured:** mid-tone, saturated, warm, medium contrast · brightness 29% · saturation 52% · contrast 50% · warm 74% / cool 6% · brighter towards: top-right (5), top (4), top-left (4)
- **Palette (measured):** #2b1221 black 44%, #c1709d magenta 24%, #8c5063 red 16%, #5d3045 dark magenta 12%, #feecf8 light magenta 2%, #f6b4ca light red 2%

### Money bag

`sym8` · skeleton · 31 parts · largest 140×120 · sheet `sheets/sym8.webp`

- **Role:** Picture symbol at 2.00 for five (paytable page 1).
- **Subject:** A dark green sack spilling green banknotes and gold coins, on a green tile.
- **Style:** Painterly 3D-look object on a square tile with a thin dark frame.
- **Rendering:** Soft rendering, a glowing green backdrop behind the bag, small coins as separate parts.
- **Colour:** Greens: the only green picture symbol. Measured: #0d180b 43%, #2c4822 19%, #82b657 17%, #448b21 11%.
- **Lighting:** Back-lit by its green tile glow; a white flare on the opening.
- **Ambience:** Loot of a train robbery (inference from the theme).
- **Materials:** Coarse cloth sack, paper notes, gold coins.
- **Variants:** sym8_en_soc is the same bag with grey-white coins: a second version for another market (inference from the name 'soc', not confirmed).
- **Motion:** Notes and coins pop out of the bag in small frame sequences. Spine 3.8.99 skeleton, 13 bones, 33 slots, 1 animations as the file names them: win (1.0 s).
- **Construction:** 31 parts: tile, frame, bag halves, notes, coins and their shadows.
- **Skeleton (from the file):** Spine 3.8.99 · 13 bones · 33 slots · animations: win (1.0 s)
- **Measured:** mid-tone, saturated, warm and cool mixed, medium contrast · brightness 32% · saturation 58% · contrast 44% · warm 4% / cool 44% · brighter towards: top-right (1), bottom (1), top-left (1)
- **Palette (measured):** #0d180b black 43%, #2c4822 dark green 19%, #82b657 green 17%, #448b21 green 11%, #fefef9 light gold 3%, #626758 grey 3%

### Low symbol A

`sym5` · skeleton · 5 parts · largest 75×80 · sheet `sheets/sym5.webp`

- **Role:** One of the five low-paying card symbols (10, J, Q, K, A); the paytable's page 2 lists them at 1.00 for five.
- **Subject:** The character A as a heavy serif letter.
- **Style:** Fat bevelled capital in dark gold-brown with a light cream rim, no tile behind it.
- **Rendering:** Flat dark face with a narrow cream-to-gold bevel and a black drop shadow; crisp edges, no texture.
- **Colour:** Near-black face with warm cream and tan rims; the five letters share one colouring. Measured: #0a070a 72%, #b99057 6%, #3a2d26 6%, #79522d 5%.
- **Lighting:** Top-lit bevel; one white star glint is the only light effect.
- **Ambience:** Quiet and uniform, so the western picture symbols read first.
- **Materials:** Dark lacquer inside a brushed brass rim (inference from the rim's gradient).
- **Variants:** Four copies: shadow, gold, plain and an additive copy for the win flash; a blurred spin copy sits in the main-symbols sequences.
- **Motion:** One win animation: the additive copy flashes over the letter and a star glint passes. Spine 3.8.99 skeleton, 6 bones, 9 slots, 1 animations as the file names them: win (1.0 s).
- **Construction:** 5 parts: shadow, plain letter, gold letter, additive letter, star.
- **Notes:** All five royals are built the same way: one treatment, five outlines.
- **Skeleton (from the file):** Spine 3.8.99 · 6 bones · 9 slots · animations: win (1.0 s)
- **Measured:** dark, saturated, warm, medium contrast, hard-edged · brightness 18% · saturation 32% · contrast 48% · warm 98% / cool 0% · brighter towards: top (2), bottom-right (1)
- **Palette (measured):** #0a070a black 72%, #b99057 orange 6%, #3a2d26 brown 6%, #79522d brown 5%, #efd79e light orange 5%, #fdf9e9 light gold 3%

### Lasso

`sym7` · skeleton · 40 parts · largest 110×81 · sheet `sheets/sym7.webp`

- **Role:** Picture symbol at 1.50 for five (paytable page 1).
- **Subject:** A coiled golden rope lasso with a brass clamp.
- **Style:** Painterly 3D-look prop, no tile.
- **Rendering:** Rope strands rendered strand by strand with soft shading; dark shadow under the coil.
- **Colour:** Straw gold and brown. Measured: #a16528 29%, #3e190c 21%, #fdef88 19%, #edb34f 12%.
- **Lighting:** Top light with highlights on each twist.
- **Ambience:** Ranch prop; warm and tactile.
- **Materials:** Twisted hemp rope, brass clamp.
- **Variants:** Front and back rope layers so the loop can turn; frame sequences of the rope sweep.
- **Motion:** The rope coils and sways; sweep frames run along it. Spine 3.8.99 skeleton, 10 bones, 13 slots, 1 animations as the file names them: win (1.0 s).
- **Construction:** 40 parts: front, back, top and down rope pieces, clamp, sweep sequences, star.
- **Skeleton (from the file):** Spine 3.8.99 · 10 bones · 13 slots · animations: win (1.0 s)
- **Measured:** mid-tone, vivid, warm, medium contrast, strong highlights · brightness 50% · saturation 66% · contrast 58% · warm 99% / cool 0% · brighter towards: bottom-right (15), right (6), bottom (3)
- **Palette (measured):** #a16528 orange 29%, #3e190c brown 21%, #fdef88 light gold 19%, #edb34f orange 12%, #693d19 brown 8%, #d6933d orange 4%

### Low symbol 10

`sym1` · skeleton · 5 parts · largest 114×84 · sheet `sheets/sym1.webp`

- **Role:** One of the five low-paying card symbols (10, J, Q, K, A); the paytable's page 2 lists them at 1.00 for five.
- **Subject:** The character 10 as a heavy serif letter.
- **Style:** Fat bevelled capital in dark gold-brown with a light cream rim, no tile behind it.
- **Rendering:** Flat dark face with a narrow cream-to-gold bevel and a black drop shadow; crisp edges, no texture.
- **Colour:** Near-black face with warm cream and tan rims; the five letters share one colouring. Measured: #0b080c 73%, #4a3b32 8%, #ba9469 8%, #ffffed 6%.
- **Lighting:** Top-lit bevel; one white star glint is the only light effect.
- **Ambience:** Quiet and uniform, so the western picture symbols read first.
- **Materials:** Dark lacquer inside a brushed brass rim (inference from the rim's gradient).
- **Variants:** Four copies: shadow, gold, plain and an additive copy for the win flash; a blurred spin copy sits in the main-symbols sequences.
- **Motion:** One win animation: the additive copy flashes over the letter and a star glint passes. Spine 3.8.99 skeleton, 6 bones, 9 slots, 1 animations as the file names them: win (1.0 s).
- **Construction:** 5 parts: shadow, plain letter, gold letter, additive letter, star.
- **Notes:** All five royals are built the same way: one treatment, five outlines.
- **Skeleton (from the file):** Spine 3.8.99 · 6 bones · 9 slots · animations: win (1.0 s)
- **Measured:** dark, saturated, warm and cool mixed, medium contrast, hard-edged · brightness 18% · saturation 26% · contrast 50% · warm 70% / cool 0% · brighter towards: top (2), bottom (1)
- **Palette (measured):** #0b080c black 73%, #4a3b32 brown 8%, #ba9469 orange 8%, #ffffed light gold 6%, #805f3f brown 2%, #fbeaaa light gold 2%

### Bull bandit (top symbol)

`sym11` · skeleton · 53 parts · largest 140×120 · sheet `sheets/sym11.webp`

- **Role:** The top-paying symbol (4.00 for five, also pays for two).
- **Subject:** A grinning bull in a black cowboy hat and red bandana holding a revolver, on an orange tile.
- **Style:** Cartoon character portrait, 3D-look painting.
- **Rendering:** Soft render with outlined features, warm rim light, small parts for eyes, ears, horns and teeth.
- **Colour:** Orange-red tile with a dark brown bull and red bandana. Measured: #310f09 33%, #f6b93e 20%, #e76a22 16%, #791c0e 12%.
- **Lighting:** Warm light from the front and below (inference from the highlights).
- **Ambience:** Mischievous, comic outlaw.
- **Materials:** Fur, felt hat, cloth bandana, metal gun.
- **Variants:** Eyes, pupils, ear and horn pieces are separate for expression.
- **Motion:** The bull grins, its horns flex and the gun turns. Spine 3.8.99 skeleton, 23 bones, 30 slots, 1 animations as the file names them: win (1.0 s).
- **Construction:** 53 parts: frame, tile, body, head and neck, bandana, gun, horn sequences, face parts.
- **Notes:** The game's only animal figure apart from the golden bull-train; it carries the 'Toro' name on the reels.
- **Skeleton (from the file):** Spine 3.8.99 · 23 bones · 30 slots · animations: win (1.0 s)
- **Measured:** mid-tone, vivid, warm, medium contrast · brightness 42% · saturation 75% · contrast 48% · warm 100% / cool 0% · brighter towards: top-left (8), top-right (3), top (3)
- **Palette (measured):** #310f09 black 33%, #f6b93e orange 20%, #e76a22 orange 16%, #791c0e dark red 12%, #fffee4 light gold 5%, #fef5a3 light gold 4%

### Low symbol K

`sym4` · skeleton · 5 parts · largest 69×80 · sheet `sheets/sym4.webp`

- **Role:** One of the five low-paying card symbols (10, J, Q, K, A); the paytable's page 2 lists them at 1.00 for five.
- **Subject:** The character K as a heavy serif letter.
- **Style:** Fat bevelled capital in dark gold-brown with a light cream rim, no tile behind it.
- **Rendering:** Flat dark face with a narrow cream-to-gold bevel and a black drop shadow; crisp edges, no texture.
- **Colour:** Near-black face with warm cream and tan rims; the five letters share one colouring. Measured: #0a070a 72%, #e8c793 8%, #3e322c 8%, #b0895b 6%.
- **Lighting:** Top-lit bevel; one white star glint is the only light effect.
- **Ambience:** Quiet and uniform, so the western picture symbols read first.
- **Materials:** Dark lacquer inside a brushed brass rim (inference from the rim's gradient).
- **Variants:** Four copies: shadow, gold, plain and an additive copy for the win flash; a blurred spin copy sits in the main-symbols sequences.
- **Motion:** One win animation: the additive copy flashes over the letter and a star glint passes. Spine 3.8.99 skeleton, 6 bones, 9 slots, 1 animations as the file names them: win (1.0 s).
- **Construction:** 5 parts: shadow, plain letter, gold letter, additive letter, star.
- **Notes:** All five royals are built the same way: one treatment, five outlines.
- **Skeleton (from the file):** Spine 3.8.99 · 6 bones · 9 slots · animations: win (1.0 s)
- **Measured:** dark, saturated, warm and cool mixed, medium contrast, hard-edged · brightness 18% · saturation 30% · contrast 48% · warm 69% / cool 0% · brighter towards: top-right (2), right (1)
- **Palette (measured):** #0a070a black 72%, #e8c793 orange 8%, #3e322c brown 8%, #b0895b orange 6%, #fffaec light gold 3%, #7e5c3a brown 3%

### Wanted poster

`sym6` · skeleton · 25 parts · largest 117×104 · sheet `sheets/sym6.webp`

- **Role:** Lowest picture symbol (1.50 for five on paytable page 1).
- **Subject:** A folded newspaper page headed 'Kern Times' with a WANTED notice and a bull's head drawing.
- **Style:** Painterly 3D-look prop at a tilt, no tile behind it.
- **Rendering:** Soft render gradients on curled paper, a dark cast shadow below, hand-drawn print on the page.
- **Colour:** Warm parchment yellows and browns. Measured: #f4bb56 21%, #fef791 20%, #9f6925 18%, #2a0a09 14%.
- **Lighting:** Top-left light, a bright sheen on the curl of the page.
- **Ambience:** Wild West props shop; plain beside the gold.
- **Materials:** Old newsprint paper.
- **Variants:** Pages, shadow and a blurred sweep sequence.
- **Motion:** The page lifts and a light sweep runs across it. Spine 3.8.99 skeleton, 10 bones, 9 slots, 1 animations as the file names them: win (1.0 s).
- **Construction:** 25 parts: shadow, two page layers, side, a 20-frame sweep, star.
- **Skeleton (from the file):** Spine 3.8.99 · 10 bones · 9 slots · animations: win (1.0 s)
- **Measured:** mid-tone, vivid, warm, medium contrast, strong highlights · brightness 57% · saturation 65% · contrast 37% · warm 100% / cool 0% · brighter towards: top-left (2), bottom (1)
- **Palette (measured):** #f4bb56 orange 21%, #fef791 light gold 20%, #9f6925 orange 18%, #2a0a09 black 14%, #6a441a brown 14%, #cd8e38 orange 10%

### Money bag (second version)

`sym8_en_soc` · skeleton · 31 parts · largest 140×120 · sheet `sheets/sym8_en_soc.webp`

- **Role:** The same picture symbol as sym8 in another build (inference from the file name).
- **Subject:** The green money sack with silver-white coins in place of gold.
- **Style:** As sym8.
- **Rendering:** As sym8.
- **Colour:** Greens with white instead of gold accents. Measured: #0e1a0e 41%, #2c4526 18%, #83b656 15%, #48872c 10%.
- **Lighting:** As sym8.
- **Ambience:** As sym8.
- **Materials:** Cloth, paper, silver coins.
- **Variants:** Differs from sym8 only in the coin colour (seen on the two sheets).
- **Motion:** As sym8. Spine 3.8.99 skeleton, 13 bones, 33 slots, 1 animations as the file names them: win (1.0 s).
- **Construction:** 31 parts, the same rig as sym8.
- **Notes:** 'soc' may mean a social or sweepstakes casino build where gold currency is avoided (inference).
- **Skeleton (from the file):** Spine 3.8.99 · 13 bones · 33 slots · animations: win (1.0 s)
- **Measured:** mid-tone, saturated, warm and cool mixed, medium contrast · brightness 33% · saturation 49% · contrast 44% · warm 4% / cool 44% · brighter towards: top-right (1), bottom (1), top-left (1)
- **Palette (measured):** #0e1a0e black 41%, #2c4526 dark green 18%, #83b656 green 15%, #48872c green 10%, #787978 grey 5%, #fcfcfc white 5%


## Characters

Mascots and full-figure character art, as skeletons and as painted poses.

### Golden bull-train (Locomotoro)

`fake_collect` · skeleton · 352 parts · largest 575×358 · sheet `sheets/fake_collect.webp`

- **Role:** The game's mascot over the reels: a locomotive whose front is a golden bull's head; it collects coin values in the base game (inference from the rig's name 'fake_collect' and the impact/award animations).
- **Subject:** A gold steam locomotive with a snorting bull's head as its boiler front, a cowcatcher grille, a huge cloud of steam behind.
- **Style:** Stylised 3D-look digital painting, heroic and comic at once.
- **Rendering:** Polished gold rendered with hard speculars; the steam is a soft painted mass; flames and sparks are additive frame sequences.
- **Colour:** Gold and orange with cream steam; red-hot at higher levels. Measured: #ffeed6 24%, #febe7c 24%, #fd1e00 12%, #f45c05 8%.
- **Lighting:** Strong warm light from top-left; red glowing eyes; inner fire at high levels.
- **Ambience:** Charging, powerful, loud.
- **Materials:** Polished gold metal, steam, fire.
- **Variants:** Levels lvl1, lvl1_5, lvl2 and lvl3_5: at each step the horns grow, the head turns red-hot and flames lick the base (seen on the motion sheet).
- **Motion:** Idle, impact, anticipation, award and level-up for each level: steam billows, the head snorts, coins fly. Spine 3.8.99 skeleton, 117 bones, 86 slots, 38 animations as the file names them: idle/lvl1 (6.0 s), impact/lvl1 (1.0 s), anticipation/lvl1 (2.0 s), award_quick/lvl1 (1.0 s), award/lvl1 (2.0 s), idle/lvl1_5 (6.0 s), impact/lvl1_5 (1.0 s), anticipation/lvl1_5 (2.0 s) and 30 more.
- **Construction:** 352 parts: head in five level versions, horns, train front, wagons, wheels, pistons, steam and fire sequences.
- **Notes:** The real game screens show it cut off by the top edge, breaking out of the scene over the reels.
- **Skeleton (from the file):** Spine 3.8.99 · 117 bones · 86 slots · animations: idle/lvl1 (6.0 s), impact/lvl1 (1.0 s), anticipation/lvl1 (2.0 s), award_quick/lvl1 (1.0 s), award/lvl1 (2.0 s), idle/lvl1_5 (6.0 s), impact/lvl1_5 (1.0 s), anticipation/lvl1_5 (2.0 s), award_quick/lvl1_5 (1.0 s), award/lvl1_5 (2.0 s), lvl_up/lvl1_5_to_lvl2 (2.0 s), lvl_up/lvl1_5_to_lvl3_5 (2.0 s), lvl_up/lvl1_to_lvl1_5 (2.0 s), lvl_up/lvl1_to_lvl3_5 (2.0 s), anticipation/lvl2 (2.0 s), idle/lvl2 (6.0 s), impact/lvl2 (1.0 s), award_quick/lvl2 (1.0 s), award/lvl2 (2.0 s), idle/lvl2_5 (6.0 s), impact/lvl2_5 (1.0 s), anticipation/lvl2_5 (2.0 s), award_quick/lvl2_5 (1.0 s), award/lvl2_5 (2.0 s), lvl_up/lvl2_5_to_lvl3 (2.0 s), lvl_up/lvl2_5_to_lvl3_5 (2.0 s), lvl_up/lvl2_to_lvl2_5 (2.0 s), lvl_up/lvl2_to_lvl3_5 (2.0 s), anticipation/lvl3 (2.0 s), idle/lvl3 (6.0 s), impact/lvl3 (1.0 s), award_quick/lvl3 (1.0 s), award/lvl3 (2.0 s), idle/lvl3_5 (6.0 s), anticipation/lvl3_5 (2.0 s), award_quick/lvl3_5 (1.0 s), award/lvl3_5 (2.0 s), lvl_up/lvl3_to_lvl3_5 (2.0 s)
- **Measured:** bright, vivid, warm, medium contrast, strong highlights · brightness 66% · saturation 64% · contrast 52% · warm 100% / cool 0% · brighter towards: bottom (20), top-left (13), top (11)
- **Palette (measured):** #ffeed6 light orange 24%, #febe7c orange 24%, #fd1e00 red 12%, #f45c05 orange 8%, #fb9918 orange 8%, #fffc85 light gold 6%

### Golden bull head burst

`golden_head` · skeleton · 77 parts · largest 625×279 · sheet `sheets/golden_head.webp`

- **Role:** A full-screen burst of the golden bull's head (start of a feature, inference from 'start_ls' and 'start_pt').
- **Subject:** The golden bull's head with horns, between fire rays and smoke.
- **Style:** As the mascot.
- **Rendering:** Gold render with additive ray and smoke sequences.
- **Colour:** Gold, red and orange. Measured: #f8eadc 24%, #fd2c06 24%, #f66912 14%, #e4b396 12%.
- **Lighting:** Rays from behind the head.
- **Ambience:** Explosive.
- **Materials:** Gold, smoke, fire.
- **Variants:** Landscape and portrait versions.
- **Motion:** start_ls and start_pt (3.1 s): the head bursts forward with rays. Spine 3.8.99 skeleton, 63 bones, 46 slots, 2 animations as the file names them: start_ls (3.13 s), start_pt (3.13 s).
- **Construction:** 77 parts.
- **Skeleton (from the file):** Spine 3.8.99 · 63 bones · 46 slots · animations: start_ls (3.13 s), start_pt (3.13 s)
- **Measured:** bright, vivid, warm, medium contrast, strong highlights · brightness 66% · saturation 63% · contrast 48% · warm 99% / cool 0% · brighter towards: top-right (6), top (3), bottom-right (2)
- **Palette (measured):** #f8eadc light orange 24%, #fd2c06 red 24%, #f66912 orange 14%, #e4b396 orange 12%, #fef88b light gold 8%, #feec22 gold 8%

### Golden gate bull head

`gates_bull_head` · skeleton · 71 parts · largest 480×198 · sheet `sheets/gates_bull_head.webp`

- **Role:** The bull's head on the Golden Gate above the bonus board (paytable page 7).
- **Subject:** A golden bull's head with long horns and a ring through the nose.
- **Style:** As the mascot.
- **Rendering:** Gold render with specular highlights; burst sequences.
- **Colour:** Gold and light orange. Measured: #f6e7dc 46%, #e4b397 26%, #fdb610 5%, #fc3606 5%.
- **Lighting:** Top light, bright speculars.
- **Ambience:** Guardian of the gate.
- **Materials:** Gold metal.
- **Variants:** Closed, pending and open states.
- **Motion:** idle_closed, pending, open, open_end: the head lights as the gate unlocks. Spine 3.8.99 skeleton, 42 bones, 42 slots, 5 animations as the file names them: idle_closed (3.0 s), open (1.33 s), open_end (1.53 s), open_idle (0.0 s), pending (1.0 s).
- **Construction:** 71 parts.
- **Skeleton (from the file):** Spine 3.8.99 · 42 bones · 42 slots · animations: idle_closed (3.0 s), open (1.33 s), open_end (1.53 s), open_idle (0.0 s), pending (1.0 s)
- **Measured:** bright, saturated, warm, medium contrast, strong highlights · brightness 78% · saturation 38% · contrast 34% · warm 100% / cool 0% · brighter towards: top (3), top-right (1), top-left (1)
- **Palette (measured):** #f6e7dc light orange 46%, #e4b397 orange 26%, #fdb610 orange 5%, #fc3606 red 5%, #fffb96 light gold 3%

### VIP Express mini wagons

`mini_train_vip` · skeleton · 50 parts · largest 177×148 · sheet `sheets/mini_train_vip.webp`

- **Role:** Small wagons of the VIP Express (inference: the same wagons at small size).
- **Subject:** Gold mine carts heaped with coins.
- **Style:** As train_vip.
- **Rendering:** As train_vip.
- **Colour:** Gold and orange. Measured: #f7a813 24%, #b14811 19%, #fcfaad 19%, #fdf03f 16%.
- **Lighting:** Warm glow.
- **Ambience:** Riches.
- **Materials:** Gold, coins.
- **Variants:** Three carriages.
- **Motion:** idle per carriage, speed_lines. Spine 3.8.99 skeleton, 61 bones, 107 slots, 7 animations as the file names them: idle_carriage1 (2.0 s), idle_carriage2 (2.0 s), idle_carriage3 (2.0 s), idle_pennding1 (1.0 s), idle_pennding2 (1.0 s), idle_pennding3 (1.0 s), speed_lines (2.0 s).
- **Construction:** 50 parts.
- **Notes:** Not reached in play.
- **Skeleton (from the file):** Spine 3.8.99 · 61 bones · 107 slots · animations: idle_carriage1 (2.0 s), idle_carriage2 (2.0 s), idle_carriage3 (2.0 s), idle_pennding1 (1.0 s), idle_pennding2 (1.0 s), idle_pennding3 (1.0 s), speed_lines (2.0 s)
- **Measured:** bright, vivid, warm, medium contrast, strong highlights · brightness 64% · saturation 75% · contrast 59% · warm 95% / cool 5% · brighter towards: top-right (9), top (6), top-left (1)
- **Palette (measured):** #f7a813 orange 24%, #b14811 orange 19%, #fcfaad light gold 19%, #fdf03f gold 16%, #631b0f dark red 8%, #f05d14 orange 6%

### VIP Express wagons

`train_vip` · skeleton · 200 parts · largest 477×362 · sheet `sheets/train_vip.webp`

- **Role:** The golden wagons of the VIP Express feature after the Toro Bonus (paytable page 8): each wagon holds a prize.
- **Subject:** A gold steam engine and mine-cart wagons heaped with gold coins.
- **Style:** 3D-look painting.
- **Rendering:** Polished gold with heaps of coins, steam and fire sequences.
- **Colour:** Gold, orange and brown. Measured: #fadb88 20%, #ae4c13 19%, #f6b219 13%, #fef0d7 12%.
- **Lighting:** Warm glow behind the coin heaps.
- **Ambience:** Riches arriving.
- **Materials:** Gold, iron, coins.
- **Variants:** Four carriages, a Grand wagon and the engine.
- **Motion:** idle, impact and pending per carriage, start_loco. Spine 3.8.99 skeleton, 107 bones, 172 slots, 13 animations as the file names them: idle_carriage1 (2.0 s), idle_carriage2 (2.0 s), idle_carriage3 (2.0 s), idle_carriage4 (2.0 s), idle_grand (2.0 s), idle_loco (2.0 s), impact_carriage1 (1.0 s), impact_carriage2 (1.0 s) and 5 more.
- **Construction:** 200 parts.
- **Notes:** Not reached in play.
- **Skeleton (from the file):** Spine 3.8.99 · 107 bones · 172 slots · animations: idle_carriage1 (2.0 s), idle_carriage2 (2.0 s), idle_carriage3 (2.0 s), idle_carriage4 (2.0 s), idle_grand (2.0 s), idle_loco (2.0 s), impact_carriage1 (1.0 s), impact_carriage2 (1.0 s), impact_carriage3 (1.0 s), impact_carriage4 (1.0 s), impact_grand (1.83 s), pending_grand (2.0 s), start_loco (2.0 s)
- **Measured:** bright, vivid, warm, medium contrast, strong highlights · brightness 63% · saturation 70% · contrast 55% · warm 100% / cool 0% · brighter towards: top (12), top-right (12), left (8)
- **Palette (measured):** #fadb88 light orange 20%, #ae4c13 brown 19%, #f6b219 orange 13%, #fef0d7 light orange 12%, #fce63a gold 10%, #611e0f dark red 10%


## Logo and title

The game's own wordmark.

### Wagon titles

`bonus-wagon_titles` · atlas · 5 parts · largest 638×289 · sheet `sheets/bonus-wagon_titles.webp`

- **Role:** Titles on the VIP Express wagons: the logo and the four jackpot words.
- **Subject:** LOCOMO TORO, MAJOR, GRAND, MINOR and MINI words.
- **Style:** Display lettering.
- **Rendering:** Gradients with extrusion.
- **Colour:** Purple, gold, cyan, green. Measured: #63050c 19%, #fddd16 11%, #420250 7%, #001676 7%.
- **Variants:** Five words.
- **Construction:** 5 parts.
- **Measured:** mid-tone, vivid, warm and cool mixed, high contrast, hard-edged, strong highlights · brightness 42% · saturation 84% · contrast 83% · warm 65% / cool 26% · brighter towards: top (4)
- **Palette (measured):** #63050c dark red 19%, #fddd16 gold 11%, #420250 dark purple 7%, #001676 dark blue 7%, #00d2f9 cyan 6%, #152e01 black 5%

### LOCOMO TORO logo

`logo` · skeleton · 12 parts · largest 324×180 · sheet `sheets/logo.webp`

- **Role:** The game's title, top left in play.
- **Subject:** The words LOCOMO (small, gold) and TORO (big, red-gold) with bull horns curling from TORO's ends.
- **Style:** Heavy rounded display lettering, extruded.
- **Rendering:** Gradient faces, dark extrusion, white highlights; a shine sweep.
- **Colour:** Red and gold. Measured: #c11514 27%, #5e0708 16%, #feea12 13%, #ce4737 10%.
- **Lighting:** Top light.
- **Ambience:** Bold, fiery.
- **Materials:** Enamel and gold.
- **Variants:** Landscape and portrait idles.
- **Motion:** A shine sweeps the letters. Spine 3.8.99 skeleton, 12 bones, 18 slots, 2 animations as the file names them: idle_ls (3.0 s), idle_pt (3.0 s).
- **Construction:** 12 parts.
- **Notes:** The logo splits the name as 'Locomo Toro'.
- **Skeleton (from the file):** Spine 3.8.99 · 12 bones · 18 slots · animations: idle_ls (3.0 s), idle_pt (3.0 s)
- **Measured:** mid-tone, vivid, warm, high contrast, strong highlights · brightness 47% · saturation 77% · contrast 83% · warm 100% / cool 0% · brighter towards: top-left (5), top (2), top-right (1)
- **Palette (measured):** #c11514 red 27%, #5e0708 dark red 16%, #feea12 gold 13%, #ce4737 red 10%, #fef7c1 light gold 10%, #f5a41b orange 7%

### VIP Express title

`vip_express_logo` · skeleton · 81 parts · largest 498×293 · sheet `sheets/vip_express_logo.webp`

- **Role:** Title card of the VIP Express.
- **Subject:** VIP EXPRESS lettering with horns, in a fire explosion.
- **Style:** Display lettering.
- **Rendering:** Fire burst sequences.
- **Colour:** Red, orange, yellow. Measured: #fc2f04 26%, #f8ede1 25%, #e4b69d 15%, #fff00c 9%.
- **Ambience:** Explosive.
- **Materials:** Fire.
- **Variants:** Feature and gate versions.
- **Motion:** start, pending and end. Spine 3.8.99 skeleton, 56 bones, 48 slots, 6 animations as the file names them: feature/end (0.8 s), golden_gates/end (0.5 s), feature/pending (2.0 s), golden_gates/pending (1.0 s), golden_gates/start (1.0 s), feature/start (1.0 s).
- **Construction:** 81 parts.
- **Skeleton (from the file):** Spine 3.8.99 · 56 bones · 48 slots · animations: feature/end (0.8 s), golden_gates/end (0.5 s), feature/pending (2.0 s), golden_gates/pending (1.0 s), golden_gates/start (1.0 s), feature/start (1.0 s)
- **Measured:** bright, vivid, warm, medium contrast, strong highlights · brightness 63% · saturation 63% · contrast 53% · warm 100% / cool 0% · brighter towards: top (8)
- **Palette (measured):** #fc2f04 red 26%, #f8ede1 light orange 25%, #e4b69d light orange 15%, #fff00c gold 9%, #fb880c orange 6%, #570105 dark red 5%


## Win celebrations and banners

Big-win tiers, feature intro and outro banners, prize bursts.

### Big win coins

`bigwin-coin` · atlas · 30 parts · largest 200×200 · sheet `sheets/bigwin-coin.webp`

- **Role:** Coins flying in big wins.
- **Subject:** Gold coin turn frames.
- **Style:** 3D-look.
- **Rendering:** 30-frame turn.
- **Colour:** Gold. Measured: #f3c119 36%, #a24106 27%, #d27909 17%, #fef558 13%.
- **Materials:** Gold.
- **Motion:** Coins turn.
- **Construction:** 30 frames.
- **Measured:** bright, vivid, warm, high contrast, hard-edged, strong highlights · brightness 63% · saturation 86% · contrast 68% · warm 100% / cool 0% · brighter towards: right (8), top (5), bottom (2)
- **Palette (measured):** #f3c119 gold 36%, #a24106 brown 27%, #d27909 orange 17%, #fef558 gold 13%, #fefb9a light gold 4%, #fefedc light gold 2%

### Extra spins numbers

`freespins-extraNumber` · atlas · 3 parts · largest 414×333 · sheet `sheets/freespins-extraNumber.webp`

- **Role:** +3 and 5 numbers.
- **Subject:** Numbers +3 and 5.
- **Style:** Display.
- **Colour:** Gold and red. Measured: #fcee11 47%, #3b0203 15%, #df1416 12%, #fffdd9 9%.
- **Construction:** 3 parts.
- **Measured:** mid-tone, vivid, warm, high contrast, strong highlights · brightness 62% · saturation 86% · contrast 94% · warm 100% / cool 0%
- **Palette (measured):** #fcee11 gold 47%, #3b0203 dark red 15%, #df1416 red 12%, #fffdd9 light gold 9%, #8f0d18 red 6%, #e05022 red 4%

### SPINS word

`freespins-spins` · atlas · 1 parts · largest 265×92 · sheet `sheets/freespins-spins.webp`

- **Role:** The word SPINS.
- **Subject:** SPINS lettering.
- **Style:** Display.
- **Colour:** Gold and red. Measured: #feeb29 30%, #450104 22%, #820717 15%, #fffcd5 15%.
- **Construction:** 1 part.
- **Measured:** mid-tone, vivid, warm, high contrast, strong highlights · brightness 53% · saturation 78% · contrast 95% · warm 100% / cool 0% · brighter towards: top (1)
- **Palette (measured):** #feeb29 gold 30%, #450104 dark red 22%, #820717 dark red 15%, #fffcd5 light gold 15%, #cf301b red 8%, #f6b122 orange 4%

### Toro Bonus trigger coin

`coin_trigger` · skeleton · 159 parts · largest 306×314 · sheet `sheets/coin_trigger.webp`

- **Role:** Coin burst announcing the Toro Bonus.
- **Subject:** A large gold coin with the TORO BONUS logo and fire rings.
- **Style:** 3D-look with effects.
- **Rendering:** Additive bursts.
- **Colour:** Gold and red. Measured: #fc2d02 23%, #f7ebdc 13%, #e97a08 12%, #fde815 12%.
- **Ambience:** Triumphant.
- **Materials:** Gold, fire.
- **Motion:** start, hit, end. Spine 3.8.99 skeleton, 63 bones, 49 slots, 4 animations as the file names them: end (0.83 s), hit (0.67 s), hit_jp (0.67 s), start (3.1 s).
- **Construction:** 159 parts.
- **Skeleton (from the file):** Spine 3.8.99 · 63 bones · 49 slots · animations: end (0.83 s), hit (0.67 s), hit_jp (0.67 s), start (3.1 s)
- **Measured:** bright, vivid, warm, medium contrast, strong highlights · brightness 63% · saturation 74% · contrast 60% · warm 100% / cool 0% · brighter towards: top (18), left (6), bottom (5)
- **Palette (measured):** #fc2d02 red 23%, #f7ebdc light orange 13%, #e97a08 orange 12%, #fde815 gold 12%, #f4af17 orange 8%, #fdf594 light gold 7%

### LOCO SPINS title

`loco_spins_popup` · skeleton · 53 parts · largest 608×448 · sheet `sheets/loco_spins_popup.webp`

- **Role:** Title of the free spins.
- **Subject:** LOCO SPINS lettering in fire.
- **Style:** Display lettering.
- **Rendering:** Fire bursts.
- **Colour:** Orange and gold. Measured: #fe4702 43%, #fcea15 21%, #a40f13 7%, #feee5c 7%.
- **Variants:** Landscape and portrait.
- **Motion:** start, loop, impact, end. Spine 3.8.99 skeleton, 15 bones, 20 slots, 8 animations as the file names them: ls_end (0.57 s), ls_impact (0.83 s), ls_loop (2.0 s), ls_start (0.83 s), pt_end (0.57 s), pt_impact (0.83 s), pt_loop (2.0 s), pt_start (0.83 s).
- **Construction:** 53 parts.
- **Notes:** Not reached in play.
- **Skeleton (from the file):** Spine 3.8.99 · 15 bones · 20 slots · animations: ls_end (0.57 s), ls_impact (0.83 s), ls_loop (2.0 s), ls_start (0.83 s), pt_end (0.57 s), pt_impact (0.83 s), pt_loop (2.0 s), pt_start (0.83 s)
- **Measured:** mid-tone, vivid, warm, high contrast, glow or soft effect, strong highlights · brightness 56% · saturation 88% · contrast 71% · warm 100% / cool 0%
- **Palette (measured):** #fe4702 orange 43%, #fcea15 gold 21%, #a40f13 red 7%, #feee5c gold 7%, #fefad6 light gold 7%, #4b0406 dark red 5%

### Saver coin

`saver_coin` · skeleton · 88 parts · largest 306×314 · sheet `sheets/saver_coin.webp`

- **Role:** A TORO BONUS coin burst for the saver feature (inference from the name).
- **Subject:** A gold coin with TORO BONUS and red rays.
- **Style:** As coin_trigger.
- **Colour:** Red and gold. Measured: #fe3302 30%, #f7e9dd 19%, #e2b39a 10%, #f1880e 8%.
- **Motion:** saver_coin. Spine 3.8.99 skeleton, 58 bones, 45 slots, 1 animations as the file names them: saver_coin (2.6 s).
- **Construction:** 88 parts.
- **Skeleton (from the file):** Spine 3.8.99 · 58 bones · 45 slots · animations: saver_coin (2.6 s)
- **Measured:** bright, vivid, warm, medium contrast, strong highlights · brightness 64% · saturation 67% · contrast 55% · warm 100% / cool 0% · brighter towards: bottom (2)
- **Palette (measured):** #fe3302 red 30%, #f7e9dd light orange 19%, #e2b39a orange 10%, #f1880e orange 8%, #fded14 gold 8%, #fff994 light gold 7%

### Big win titles

`big_wins` · skeleton · 139 parts · largest 469×287 · sheet `sheets/big_wins.webp`

- **Role:** Big win banners in rising tiers.
- **Subject:** LOCO WIN, BRAVO, RAGING!, RAMPAGE! and STAMPEDE! with fire rays.
- **Style:** Display lettering in a burst.
- **Rendering:** Additive fire and smoke sequences.
- **Colour:** Red, orange and gold. Measured: #f8ecdd 25%, #fc3208 20%, #fdeb28 13%, #e7ba9d 12%.
- **Lighting:** Fire from the centre.
- **Ambience:** Wild, rising.
- **Materials:** Fire, smoke.
- **Variants:** Tiers lvl1 to lvl5 with bull versions.
- **Motion:** start, idle and end per tier and orientation. Spine 3.8.99 skeleton, 73 bones, 73 slots, 54 animations as the file names them: portrait/end_loco_win (2.0 s), landscape/end_loco_win (2.0 s), portrait/end_lvl1 (2.0 s), landscape/end_lvl1 (2.0 s), portrait/end_lvl1_bull (2.0 s), landscape/end_lvl1_bull (2.0 s), portrait/end_lvl2 (2.0 s), landscape/end_lvl2 (2.0 s) and 46 more.
- **Construction:** 139 parts.
- **Notes:** RAGING! (20.96) was seen in play.
- **Skeleton (from the file):** Spine 3.8.99 · 73 bones · 73 slots · animations: portrait/end_loco_win (2.0 s), landscape/end_loco_win (2.0 s), portrait/end_lvl1 (2.0 s), landscape/end_lvl1 (2.0 s), portrait/end_lvl1_bull (2.0 s), landscape/end_lvl1_bull (2.0 s), portrait/end_lvl2 (2.0 s), landscape/end_lvl2 (2.0 s), portrait/end_lvl2_bull (2.0 s), landscape/end_lvl2_bull (2.0 s), portrait/end_lvl3 (2.0 s), landscape/end_lvl3 (2.0 s), portrait/end_lvl3_bull (2.0 s), landscape/end_lvl3_bull (2.0 s), portrait/end_lvl4 (2.0 s), landscape/end_lvl4 (2.0 s), portrait/end_lvl4_bull (2.0 s), landscape/end_lvl4_bull (2.0 s), portrait/idle_loco_win (2.0 s), landscape/idle_loco_win (2.0 s), portrait/idle_lvl1 (2.0 s), landscape/idle_lvl1 (2.0 s), portrait/idle_lvl1_bull (2.0 s), landscape/idle_lvl1_bull (2.0 s), portrait/idle_lvl2 (2.0 s), landscape/idle_lvl2 (2.0 s), portrait/idle_lvl2_bull (2.0 s), landscape/idle_lvl2_bull (2.0 s), portrait/idle_lvl3 (2.0 s), landscape/idle_lvl3 (2.0 s), portrait/idle_lvl3_bull (2.0 s), landscape/idle_lvl3_bull (2.0 s), portrait/idle_lvl4 (2.0 s), landscape/idle_lvl4 (2.0 s), portrait/idle_lvl4_bull (2.0 s), landscape/idle_lvl4_bull (2.0 s), landscape/start_loco_win (2.0 s), portrait/start_loco_win (2.0 s), portrait/start_lvl1 (2.0 s), landscape/start_lvl1 (2.0 s), portrait/start_lvl1_bull (2.0 s), landscape/start_lvl1_bull (2.0 s), portrait/start_lvl2 (2.0 s), landscape/start_lvl2 (2.0 s), portrait/start_lvl2_bull (2.0 s), landscape/start_lvl2_bull (2.0 s), portrait/start_lvl3 (2.0 s), landscape/start_lvl3 (2.0 s), portrait/start_lvl3_bull (2.0 s), landscape/start_lvl3_bull (2.0 s), portrait/start_lvl4 (2.0 s), landscape/start_lvl4 (2.0 s), portrait/start_lvl4_bull (2.0 s), landscape/start_lvl4_bull (2.0 s)
- **Measured:** bright, vivid, warm, medium contrast, strong highlights · brightness 64% · saturation 62% · contrast 57% · warm 100% / cool 0% · brighter towards: top (11), top-right (6), bottom-right (2)
- **Palette (measured):** #f8ecdd light orange 25%, #fc3208 red 20%, #fdeb28 gold 13%, #e7ba9d light orange 12%, #420305 dark red 7%, #faaa17 orange 6%

### NICE and GREAT

`nice_great` · skeleton · 14 parts · largest 318×256 · sheet `sheets/nice_great.webp`

- **Role:** Small win titles.
- **Subject:** NICE and GREAT lettering.
- **Style:** Display lettering.
- **Rendering:** Gradient with glow.
- **Colour:** Gold and red. Measured: #feec22 33%, #fc9f14 18%, #400205 16%, #a50f11 11%.
- **Variants:** Nice and great.
- **Motion:** great, nice, num. Spine 3.8.99 skeleton, 55 bones, 49 slots, 3 animations as the file names them: great (2.0 s), nice (2.0 s), num (2.0 s).
- **Construction:** 14 parts.
- **Notes:** GREAT 10.20 seen in play.
- **Skeleton (from the file):** Spine 3.8.99 · 55 bones · 49 slots · animations: great (2.0 s), nice (2.0 s), num (2.0 s)
- **Measured:** mid-tone, vivid, warm, high contrast, strong highlights · brightness 60% · saturation 82% · contrast 71% · warm 100% / cool 0% · brighter towards: top (2)
- **Palette (measured):** #feec22 gold 33%, #fc9f14 orange 18%, #400205 dark red 16%, #a50f11 red 11%, #fffeea light gold 10%, #ef2015 red 7%

### Collector popup

`ollect_popup` · skeleton · 88 parts · largest 256×256 · sheet `sheets/ollect_popup.webp`

- **Role:** Popup when the Collect symbol collects.
- **Subject:** A fire vortex.
- **Style:** Effect.
- **Colour:** Orange and red. Measured: #fb6d10 37%, #ff0d00 26%, #fcea48 12%, #fcf9ea 8%.
- **Motion:** start.
- **Construction:** 88 parts.
- **Notes:** The shipped file name starts with a Cyrillic letter.
- **Skeleton (from the file):** Spine 3.8.99 · 49 bones · 43 slots · animations: start (2.83 s)
- **Measured:** mid-tone, vivid, warm, medium contrast, strong highlights · brightness 57% · saturation 81% · contrast 49% · warm 100% / cool 0% · brighter towards: bottom-left (2), top (2)
- **Palette (measured):** #fb6d10 orange 37%, #ff0d00 red 26%, #fcea48 gold 12%, #fcf9ea light gold 8%, #f8e399 light gold 7%, #feba10 orange 5%

### Bonus end burst

`end_bonus_game` · skeleton · 33 parts · largest 400×400 · sheet `sheets/end_bonus_game.webp`

- **Role:** Burst at the end of a bonus.
- **Subject:** A sun burst with flying coins.
- **Style:** Effect.
- **Colour:** Gold. Measured: #a24106 25%, #f2bc13 24%, #d77d08 23%, #fded4b 22%.
- **Motion:** start. Spine 3.8.99 skeleton, 47 bones, 24 slots, 1 animations as the file names them: start (2.17 s).
- **Construction:** 33 parts.
- **Skeleton (from the file):** Spine 3.8.99 · 47 bones · 24 slots · animations: start (2.17 s)
- **Measured:** bright, vivid, warm, high contrast, hard-edged, strong highlights · brightness 62% · saturation 86% · contrast 67% · warm 100% / cool 0% · brighter towards: right (8), top (1)
- **Palette (measured):** #a24106 brown 25%, #f2bc13 gold 24%, #d77d08 orange 23%, #fded4b gold 22%, #fffdca light gold 4%

### Jackpot coin popup

`jackpot_popup` · skeleton · 72 parts · largest 306×315 · sheet `sheets/jackpot_popup.webp`

- **Role:** Jackpot award popup.
- **Subject:** A jackpot coin with MINI, MINOR or MAJOR.
- **Style:** 3D-look.
- **Colour:** Gold and colours. Measured: #fe4902 23%, #f2ad14 18%, #fded54 14%, #bd6207 7%.
- **Variants:** Three jackpots.
- **Motion:** start per jackpot. Spine 3.8.99 skeleton, 25 bones, 32 slots, 3 animations as the file names them: start_major (2.83 s), start_mini (2.83 s), start_minor (2.83 s).
- **Construction:** 72 parts.
- **Notes:** Not reached.
- **Skeleton (from the file):** Spine 3.8.99 · 25 bones · 32 slots · animations: start_major (2.83 s), start_mini (2.83 s), start_minor (2.83 s)
- **Measured:** mid-tone, vivid, warm, high contrast, strong highlights · brightness 54% · saturation 86% · contrast 70% · warm 77% / cool 18% · brighter towards: top (5), right (2)
- **Palette (measured):** #fe4902 orange 23%, #f2ad14 orange 18%, #fded54 gold 14%, #bd6207 orange 7%, #122b06 black 5%

### x2 full board

`x2_full_board_pop_up` · skeleton · 18 parts · largest 504×368 · sheet `sheets/x2_full_board_pop_up.webp`

- **Role:** Popup for a full board (30 symbols).
- **Subject:** X2 lettering in a burst.
- **Style:** Display.
- **Colour:** Gold and red. Measured: #fff512 24%, #f91805 22%, #fe6004 17%, #5e0207 11%.
- **Motion:** start. Spine 3.8.99 skeleton, 15 bones, 16 slots, 2 animations as the file names them: ls_start (3.5 s), pt_start (3.5 s).
- **Construction:** 18 parts.
- **Notes:** Not reached.
- **Skeleton (from the file):** Spine 3.8.99 · 15 bones · 16 slots · animations: ls_start (3.5 s), pt_start (3.5 s)
- **Measured:** mid-tone, vivid, warm, high contrast, strong highlights · brightness 57% · saturation 84% · contrast 77% · warm 100% / cool 0% · brighter towards: top (2), left (1)
- **Palette (measured):** #fff512 gold 24%, #f91805 red 22%, #fe6004 orange 17%, #5e0207 dark red 11%, #fefdee light gold 9%, #fffcab light gold 5%

### Opening feature card

`feature_preview` · skeleton · 243 parts · largest 480×198 · sheet `sheets/feature_preview.webp`

- **Role:** The card shown when the game opens.
- **Subject:** Logo, the bonus board, the VIP train and GRAND JACKPOT 1000x.
- **Style:** Composite.
- **Colour:** Gold, red. Measured: #f84a04 14%, #feeb0d 13%, #fee656 12%, #fdf6e1 11%.
- **Variants:** Landscape and portrait.
- **Motion:** idle. Spine 3.8.99 skeleton, 161 bones, 254 slots, 2 animations as the file names them: idle_ls (8.1 s), idle_pt (8.1 s).
- **Construction:** 243 parts.
- **Skeleton (from the file):** Spine 3.8.99 · 161 bones · 254 slots · animations: idle_ls (8.1 s), idle_pt (8.1 s)
- **Measured:** bright, vivid, warm, medium contrast, strong highlights · brightness 64% · saturation 74% · contrast 53% · warm 89% / cool 6% · brighter towards: top (19), bottom (8), top-left (7)
- **Palette (measured):** #f84a04 orange 14%, #feeb0d gold 13%, #fee656 gold 12%, #fdf6e1 light gold 11%, #faa613 orange 10%, #550e0a dark red 8%


## Effects

Frame sequences, glows, particles and transitions.

### Coin particles

`main-coin_emitter` · atlas · 6 parts · largest 22×19 · sheet `sheets/main-coin_emitter.webp`

- **Role:** Small coins for particle fountains.
- **Subject:** Tiny gold coins.
- **Colour:** Gold. Measured: #fbe648 61%, #ce600b 16%, #f0a419 10%, #932d0f 10%.
- **Materials:** Gold.
- **Construction:** 6 parts.
- **Measured:** bright, vivid, warm, high contrast, strong highlights · brightness 72% · saturation 78% · contrast 68% · warm 100% / cool 0%
- **Palette (measured):** #fbe648 gold 61%, #ce600b orange 16%, #f0a419 orange 10%, #932d0f red 10%, #feff88 light gold 2%

### Saver glow

`add_saver_glow` · skeleton · 2 parts · largest 260×322 · sheet `sheets/add_saver_glow.webp`

- **Role:** Glow over a reel.
- **Subject:** A white glowing panel.
- **Style:** Effect.
- **Colour:** White and gold. Measured: #ffffed 81%, #ff0000 6%, #ff5200 5%, #ffff89 3%.
- **Materials:** Light.
- **Motion:** glow, reel_glow. Spine 3.8.99 skeleton, 3 bones, 3 slots, 4 animations as the file names them: reel_glow/end (0.33 s), glow (0.83 s), reel_glow/loop (1.0 s), reel_glow/start (0.33 s).
- **Construction:** 2 parts.
- **Skeleton (from the file):** Spine 3.8.99 · 3 bones · 3 slots · animations: reel_glow/end (0.33 s), glow (0.83 s), reel_glow/loop (1.0 s), reel_glow/start (0.33 s)
- **Measured:** bright, muted, warm, medium contrast, strong highlights · brightness 90% · saturation 23% · contrast 38% · warm 100% / cool 0%
- **Palette (measured):** #ffffed light gold 81%, #ff0000 red 6%, #ff5200 orange 5%, #ffff89 light gold 3%, #ffcc00 gold 3%, #ff8900 orange 2%

### Board anticipation fire

`rolling_anticipation` · skeleton · 90 parts · largest 160×140 · sheet `sheets/rolling_anticipation.webp`

- **Role:** Fire around the board.
- **Subject:** A wide flaming frame.
- **Style:** Effect.
- **Rendering:** Frame sequences.
- **Colour:** Orange. Measured: #fe4400 62%, #ffdb21 15%, #ff8b07 14%, #fffa82 7%.
- **Materials:** Fire.
- **Motion:** loop. Spine 3.8.99 skeleton, 10 bones, 9 slots, 1 animations as the file names them: loop (0.97 s).
- **Construction:** 90 parts.
- **Skeleton (from the file):** Spine 3.8.99 · 10 bones · 9 slots · animations: loop (0.97 s)
- **Measured:** mid-tone, vivid, warm, medium contrast, glow or soft effect, strong highlights · brightness 55% · saturation 92% · contrast 57% · warm 100% / cool 0% · brighter towards: top (3), right (1)
- **Palette (measured):** #fe4400 orange 62%, #ffdb21 gold 15%, #ff8b07 orange 14%, #fffa82 light gold 7%

### Fire trails

`trails` · skeleton · 32 parts · largest 254×325 · sheet `sheets/trails.webp`

- **Role:** Fire trails that carry coin values to the bull-train or panels.
- **Subject:** A streak of fire.
- **Style:** Effect.
- **Colour:** Red. Measured: #ff3401 63%, #fffa8a 16%, #ff8c0a 10%, #ffc21f 7%.
- **Materials:** Fire.
- **Motion:** 945 animations, one per path. Spine 3.8.99 skeleton, 31 bones, 5 slots, 945 animations as the file names them: mg_progress/trail_1_1 (1.0 s), toro_bonus/trail_1_1 (1.0 s), award/trail_1_1 (1.0 s), bonus_game/trail_1_1 (1.0 s), mg_progress/trail_1_2 (1.0 s), toro_bonus/trail_1_2 (1.0 s), award/trail_1_2 (1.0 s), bonus_game/trail_1_2 (1.0 s) and 937 more.
- **Construction:** 32 parts.
- **Notes:** Seen in play.
- **Skeleton (from the file):** Spine 3.8.99 · 31 bones · 5 slots · animations: mg_progress/trail_1_1 (1.0 s), toro_bonus/trail_1_1 (1.0 s), award/trail_1_1 (1.0 s), bonus_game/trail_1_1 (1.0 s), mg_progress/trail_1_2 (1.0 s), toro_bonus/trail_1_2 (1.0 s), award/trail_1_2 (1.0 s), bonus_game/trail_1_2 (1.0 s), collector/trail_1_2 (1.0 s), mg_progress/trail_1_3 (1.0 s), toro_bonus/trail_1_3 (1.0 s), award/trail_1_3 (1.0 s), bonus_game/trail_1_3 (1.0 s), collector/trail_1_3 (1.0 s), mg_progress/trail_1_4 (1.0 s), toro_bonus/trail_1_4 (1.0 s), award/trail_1_4 (1.0 s), bonus_game/trail_1_4 (1.0 s), collector/trail_1_4 (1.0 s), mg_progress/trail_1_5 (1.0 s), toro_bonus/trail_1_5 (1.0 s), award/trail_1_5 (1.0 s), bonus_game/trail_1_5 (1.0 s), collector/trail_1_5 (1.0 s), collector/trail_1_6 (1.0 s), collector/trail_1_7 (1.0 s), collector/trail_1_8 (1.0 s), collector/trail_1_9 (1.0 s), collector/trail_1_10 (1.0 s), collector/trail_1_11 (1.0 s), collector/trail_1_12 (1.0 s), collector/trail_1_13 (1.0 s), collector/trail_1_14 (1.0 s), collector/trail_1_15 (1.0 s), collector/trail_1_16 (1.0 s), collector/trail_1_17 (1.0 s), collector/trail_1_18 (1.0 s), collector/trail_1_19 (1.0 s), collector/trail_1_20 (1.0 s), collector/trail_1_21 (1.0 s), collector/trail_1_22 (1.0 s), collector/trail_1_23 (1.0 s), collector/trail_1_24 (1.0 s), collector/trail_1_25 (1.0 s), collector/trail_1_26 (1.0 s), collector/trail_1_27 (1.0 s), collector/trail_1_28 (1.0 s), collector/trail_1_29 (1.0 s), collector/trail_1_30 (1.0 s), bonus_game/trail_2_1 (1.0 s), toro_bonus/trail_2_1 (1.0 s), mg_progress/trail_2_1 (1.0 s), award/trail_2_1 (1.0 s), collector/trail_2_1 (1.0 s), mg_progress/trail_2_2 (1.0 s), toro_bonus/trail_2_2 (1.0 s), award/trail_2_2 (1.0 s), bonus_game/trail_2_2 (1.0 s), collector/trail_2_3 (1.0 s), mg_progress/trail_2_3 (1.0 s), toro_bonus/trail_2_3 (1.0 s), award/trail_2_3 (1.0 s), bonus_game/trail_2_3 (1.0 s), collector/trail_2_4 (1.0 s), mg_progress/trail_2_4 (1.0 s), toro_bonus/trail_2_4 (1.0 s), award/trail_2_4 (1.0 s), bonus_game/trail_2_4 (1.0 s), collector/trail_2_5 (1.0 s), toro_bonus/trail_2_5 (1.0 s), mg_progress/trail_2_5 (1.0 s), award/trail_2_5 (1.0 s), bonus_game/trail_2_5 (1.0 s), collector/trail_2_6 (1.0 s), collector/trail_2_7 (1.0 s), collector/trail_2_8 (1.0 s), collector/trail_2_9 (1.0 s), collector/trail_2_10 (1.0 s), collector/trail_2_11 (1.0 s), collector/trail_2_12 (1.0 s), collector/trail_2_13 (1.0 s), collector/trail_2_14 (1.0 s), collector/trail_2_15 (1.0 s), collector/trail_2_16 (1.0 s), collector/trail_2_17 (1.0 s), collector/trail_2_18 (1.0 s), collector/trail_2_19 (1.0 s), collector/trail_2_20 (1.0 s), collector/trail_2_21 (1.0 s), collector/trail_2_22 (1.0 s), collector/trail_2_23 (1.0 s), collector/trail_2_24 (1.0 s), collector/trail_2_25 (1.0 s), collector/trail_2_26 (1.0 s), collector/trail_2_27 (1.0 s), collector/trail_2_28 (1.0 s), collector/trail_2_29 (1.0 s), collector/trail_2_30 (1.0 s), bonus_game/trail_3_1 (1.0 s), award/trail_3_1 (1.0 s), mg_progress/trail_3_1 (1.0 s), toro_bonus/trail_3_1 (1.0 s), collector/trail_3_1 (1.0 s), collector/trail_3_2 (1.0 s), mg_progress/trail_3_2 (1.0 s), toro_bonus/trail_3_2 (1.0 s), award/trail_3_2 (1.0 s), bonus_game/trail_3_2 (1.0 s), award/trail_3_3 (1.0 s), mg_progress/trail_3_3 (1.0 s), toro_bonus/trail_3_3 (1.0 s), bonus_game/trail_3_3 (1.0 s), collector/trail_3_4 (1.0 s), mg_progress/trail_3_4 (1.0 s), toro_bonus/trail_3_4 (1.0 s), award/trail_3_4 (1.0 s), bonus_game/trail_3_4 (1.0 s), collector/trail_3_5 (1.0 s), mg_progress/trail_3_5 (1.0 s), toro_bonus/trail_3_5 (1.0 s), award/trail_3_5 (1.0 s), bonus_game/trail_3_5 (1.0 s), collector/trail_3_6 (1.0 s), collector/trail_3_7 (1.0 s), collector/trail_3_8 (1.0 s), collector/trail_3_9 (1.0 s), collector/trail_3_10 (1.0 s), collector/trail_3_11 (1.0 s), collector/trail_3_12 (1.0 s), collector/trail_3_13 (1.0 s), collector/trail_3_14 (1.0 s), collector/trail_3_15 (1.0 s), collector/trail_3_16 (1.0 s), collector/trail_3_17 (1.0 s), collector/trail_3_18 (1.0 s), collector/trail_3_19 (1.0 s), collector/trail_3_20 (1.0 s), collector/trail_3_21 (1.0 s), collector/trail_3_22 (1.0 s), collector/trail_3_23 (1.0 s), collector/trail_3_24 (1.0 s), collector/trail_3_25 (1.0 s), collector/trail_3_26 (1.0 s), collector/trail_3_27 (1.0 s), collector/trail_3_28 (1.0 s), collector/trail_3_29 (1.0 s), collector/trail_3_30 (1.0 s), bonus_game/trail_4_1 (1.0 s), collector/trail_4_1 (1.0 s), collector/trail_4_2 (1.0 s), bonus_game/trail_4_2 (1.0 s), collector/trail_4_3 (1.0 s), bonus_game/trail_4_3 (1.0 s), bonus_game/trail_4_4 (1.0 s), collector/trail_4_5 (1.0 s), bonus_game/trail_4_5 (1.0 s), collector/trail_4_6 (1.0 s), collector/trail_4_7 (1.0 s), collector/trail_4_8 (1.0 s), collector/trail_4_9 (1.0 s), collector/trail_4_10 (1.0 s), collector/trail_4_11 (1.0 s), collector/trail_4_12 (1.0 s), collector/trail_4_13 (1.0 s), collector/trail_4_14 (1.0 s), collector/trail_4_15 (1.0 s), collector/trail_4_16 (1.0 s), collector/trail_4_17 (1.0 s), collector/trail_4_18 (1.0 s), collector/trail_4_19 (1.0 s), collector/trail_4_20 (1.0 s), collector/trail_4_21 (1.0 s), collector/trail_4_22 (1.0 s), collector/trail_4_23 (1.0 s), collector/trail_4_24 (1.0 s), collector/trail_4_25 (1.0 s), collector/trail_4_26 (1.0 s), collector/trail_4_27 (1.0 s), collector/trail_4_28 (1.0 s), collector/trail_4_29 (1.0 s), collector/trail_4_30 (1.0 s), bonus_game/trail_5_1 (1.0 s), collector/trail_5_1 (1.0 s), bonus_game/trail_5_2 (1.0 s), collector/trail_5_2 (1.0 s), collector/trail_5_3 (1.0 s), bonus_game/trail_5_3 (1.0 s), collector/trail_5_4 (1.0 s), bonus_game/trail_5_4 (1.0 s), bonus_game/trail_5_5 (1.0 s), collector/trail_5_6 (1.0 s), collector/trail_5_7 (1.0 s), collector/trail_5_8 (1.0 s), collector/trail_5_9 (1.0 s), collector/trail_5_10 (1.0 s), collector/trail_5_11 (1.0 s), collector/trail_5_12 (1.0 s), collector/trail_5_13 (1.0 s), collector/trail_5_14 (1.0 s), collector/trail_5_15 (1.0 s), collector/trail_5_16 (1.0 s), collector/trail_5_17 (1.0 s), collector/trail_5_18 (1.0 s), collector/trail_5_19 (1.0 s), collector/trail_5_20 (1.0 s), collector/trail_5_21 (1.0 s), collector/trail_5_22 (1.0 s), collector/trail_5_23 (1.0 s), collector/trail_5_24 (1.0 s), collector/trail_5_25 (1.0 s), collector/trail_5_26 (1.0 s), collector/trail_5_27 (1.0 s), collector/trail_5_28 (1.0 s), collector/trail_5_29 (1.0 s), collector/trail_5_30 (1.0 s), bonus_game/trail_6_1 (1.0 s), collector/trail_6_1 (1.0 s), bonus_game/trail_6_2 (1.0 s), collector/trail_6_2 (1.0 s), bonus_game/trail_6_3 (1.0 s), collector/trail_6_3 (1.0 s), bonus_game/trail_6_4 (1.0 s), collector/trail_6_4 (1.0 s), bonus_game/trail_6_5 (1.0 s), collector/trail_6_5 (1.0 s), collector/trail_6_7 (1.0 s), collector/trail_6_8 (1.0 s), collector/trail_6_9 (1.0 s), collector/trail_6_10 (1.0 s), collector/trail_6_11 (1.0 s), collector/trail_6_12 (1.0 s), collector/trail_6_13 (1.0 s), collector/trail_6_14 (1.0 s), collector/trail_6_15 (1.0 s), collector/trail_6_16 (1.0 s), collector/trail_6_17 (1.0 s), collector/trail_6_18 (1.0 s), collector/trail_6_19 (1.0 s), collector/trail_6_20 (1.0 s), collector/trail_6_21 (1.0 s), collector/trail_6_22 (1.0 s), collector/trail_6_23 (1.0 s), collector/trail_6_24 (1.0 s), collector/trail_6_25 (1.0 s), collector/trail_6_26 (1.0 s), collector/trail_6_27 (1.0 s), collector/trail_6_28 (1.0 s), collector/trail_6_29 (1.0 s), collector/trail_6_30 (1.0 s), collector/trail_7_1 (1.0 s), collector/trail_7_2 (1.0 s), collector/trail_7_3 (1.0 s), collector/trail_7_4 (1.0 s), collector/trail_7_5 (1.0 s), collector/trail_7_6 (1.0 s), collector/trail_7_8 (1.0 s), collector/trail_7_9 (1.0 s), collector/trail_7_10 (1.0 s), collector/trail_7_11 (1.0 s), collector/trail_7_12 (1.0 s), collector/trail_7_13 (1.0 s), collector/trail_7_14 (1.0 s), collector/trail_7_15 (1.0 s), collector/trail_7_16 (1.0 s), collector/trail_7_17 (1.0 s), collector/trail_7_18 (1.0 s), collector/trail_7_19 (1.0 s), collector/trail_7_20 (1.0 s), collector/trail_7_21 (1.0 s), collector/trail_7_22 (1.0 s), collector/trail_7_23 (1.0 s), collector/trail_7_24 (1.0 s), collector/trail_7_25 (1.0 s), collector/trail_7_26 (1.0 s), collector/trail_7_27 (1.0 s), collector/trail_7_28 (1.0 s), collector/trail_7_29 (1.0 s), collector/trail_7_30 (1.0 s), collector/trail_8_1 (1.0 s), collector/trail_8_2 (1.0 s), collector/trail_8_3 (1.0 s), collector/trail_8_4 (1.0 s), collector/trail_8_5 (1.0 s), collector/trail_8_6 (1.0 s), collector/trail_8_7 (1.0 s), collector/trail_8_9 (1.0 s), collector/trail_8_10 (1.0 s), collector/trail_8_11 (1.0 s), collector/trail_8_12 (1.0 s), collector/trail_8_13 (1.0 s), collector/trail_8_14 (1.0 s), collector/trail_8_15 (1.0 s), collector/trail_8_16 (1.0 s), collector/trail_8_17 (1.0 s), collector/trail_8_18 (1.0 s), collector/trail_8_19 (1.0 s), collector/trail_8_20 (1.0 s), collector/trail_8_21 (1.0 s), collector/trail_8_22 (1.0 s), collector/trail_8_23 (1.0 s), collector/trail_8_24 (1.0 s), collector/trail_8_25 (1.0 s), collector/trail_8_26 (1.0 s), collector/trail_8_27 (1.0 s), collector/trail_8_28 (1.0 s), collector/trail_8_29 (1.0 s), collector/trail_8_30 (1.0 s), collector/trail_9_1 (1.0 s), collector/trail_9_2 (1.0 s), collector/trail_9_3 (1.0 s), collector/trail_9_4 (1.0 s), collector/trail_9_5 (1.0 s), collector/trail_9_6 (1.0 s), collector/trail_9_7 (1.0 s), collector/trail_9_8 (1.0 s), collector/trail_9_10 (1.0 s), collector/trail_9_11 (1.0 s), collector/trail_9_12 (1.0 s), collector/trail_9_13 (1.0 s), collector/trail_9_14 (1.0 s), collector/trail_9_15 (1.0 s), collector/trail_9_16 (1.0 s), collector/trail_9_17 (1.0 s), collector/trail_9_18 (1.0 s), collector/trail_9_19 (1.0 s), collector/trail_9_20 (1.0 s), collector/trail_9_21 (1.0 s), collector/trail_9_22 (1.0 s), collector/trail_9_23 (1.0 s), collector/trail_9_24 (1.0 s), collector/trail_9_25 (1.0 s), collector/trail_9_26 (1.0 s), collector/trail_9_27 (1.0 s), collector/trail_9_28 (1.0 s), collector/trail_9_29 (1.0 s), collector/trail_9_30 (1.0 s), collector/trail_10_1 (1.0 s), collector/trail_10_2 (1.0 s), collector/trail_10_3 (1.0 s), collector/trail_10_4 (1.0 s), collector/trail_10_5 (1.0 s), collector/trail_10_6 (1.0 s), collector/trail_10_7 (1.0 s), collector/trail_10_8 (1.0 s), collector/trail_10_9 (1.0 s), collector/trail_10_11 (1.0 s), collector/trail_10_12 (1.0 s), collector/trail_10_13 (1.0 s), collector/trail_10_14 (1.0 s), collector/trail_10_15 (1.0 s), collector/trail_10_16 (1.0 s), collector/trail_10_17 (1.0 s), collector/trail_10_18 (1.0 s), collector/trail_10_19 (1.0 s), collector/trail_10_20 (1.0 s), collector/trail_10_21 (1.0 s), collector/trail_10_22 (1.0 s), collector/trail_10_23 (1.0 s), collector/trail_10_24 (1.0 s), collector/trail_10_25 (1.0 s), collector/trail_10_26 (1.0 s), collector/trail_10_27 (1.0 s), collector/trail_10_28 (1.0 s), collector/trail_10_29 (1.0 s), collector/trail_10_30 (1.0 s), collector/trail_11_1 (1.0 s), collector/trail_11_2 (1.0 s), collector/trail_11_3 (1.0 s), collector/trail_11_4 (1.0 s), collector/trail_11_5 (1.0 s), collector/trail_11_6 (1.0 s), collector/trail_11_7 (1.0 s), collector/trail_11_8 (1.0 s), collector/trail_11_9 (1.0 s), collector/trail_11_10 (1.0 s), collector/trail_11_12 (1.0 s), collector/trail_11_13 (1.0 s), collector/trail_11_14 (1.0 s), collector/trail_11_15 (1.0 s), collector/trail_11_16 (1.0 s), collector/trail_11_17 (1.0 s), collector/trail_11_18 (1.0 s), collector/trail_11_19 (1.0 s), collector/trail_11_20 (1.0 s), collector/trail_11_21 (1.0 s), collector/trail_11_22 (1.0 s), collector/trail_11_23 (1.0 s), collector/trail_11_24 (1.0 s), collector/trail_11_25 (1.0 s), collector/trail_11_26 (1.0 s), collector/trail_11_27 (1.0 s), collector/trail_11_28 (1.0 s), collector/trail_11_29 (1.0 s), collector/trail_11_30 (1.0 s), collector/trail_12_1 (1.0 s), collector/trail_12_2 (1.0 s), collector/trail_12_3 (1.0 s), collector/trail_12_4 (1.0 s), collector/trail_12_5 (1.0 s), collector/trail_12_6 (1.0 s), collector/trail_12_7 (1.0 s), collector/trail_12_8 (1.0 s), collector/trail_12_9 (1.0 s), collector/trail_12_10 (1.0 s), collector/trail_12_11 (1.0 s), collector/trail_12_13 (1.0 s), collector/trail_12_14 (1.0 s), collector/trail_12_15 (1.0 s), collector/trail_12_16 (1.0 s), collector/trail_12_17 (1.0 s), collector/trail_12_18 (1.0 s), collector/trail_12_19 (1.0 s), collector/trail_12_20 (1.0 s), collector/trail_12_21 (1.0 s), collector/trail_12_22 (1.0 s), collector/trail_12_23 (1.0 s), collector/trail_12_24 (1.0 s), collector/trail_12_25 (1.0 s), collector/trail_12_26 (1.0 s), collector/trail_12_27 (1.0 s), collector/trail_12_28 (1.0 s), collector/trail_12_29 (1.0 s), collector/trail_12_30 (1.0 s), collector/trail_13_1 (1.0 s), collector/trail_13_2 (1.0 s), collector/trail_13_3 (1.0 s), collector/trail_13_4 (1.0 s), collector/trail_13_5 (1.0 s), collector/trail_13_6 (1.0 s), collector/trail_13_7 (1.0 s), collector/trail_13_8 (1.0 s), collector/trail_13_9 (1.0 s), collector/trail_13_10 (1.0 s), collector/trail_13_11 (1.0 s), collector/trail_13_12 (1.0 s), collector/trail_13_14 (1.0 s), collector/trail_13_15 (1.0 s), collector/trail_13_16 (1.0 s), collector/trail_13_17 (1.0 s), collector/trail_13_18 (1.0 s), collector/trail_13_19 (1.0 s), collector/trail_13_20 (1.0 s), collector/trail_13_21 (1.0 s), collector/trail_13_22 (1.0 s), collector/trail_13_23 (1.0 s), collector/trail_13_24 (1.0 s), collector/trail_13_25 (1.0 s), collector/trail_13_26 (1.0 s), collector/trail_13_27 (1.0 s), collector/trail_13_28 (1.0 s), collector/trail_13_29 (1.0 s), collector/trail_13_30 (1.0 s), collector/trail_14_1 (1.0 s), collector/trail_14_2 (1.0 s), collector/trail_14_3 (1.0 s), collector/trail_14_4 (1.0 s), collector/trail_14_5 (1.0 s), collector/trail_14_6 (1.0 s), collector/trail_14_7 (1.0 s), collector/trail_14_8 (1.0 s), collector/trail_14_9 (1.0 s), collector/trail_14_10 (1.0 s), collector/trail_14_11 (1.0 s), collector/trail_14_12 (1.0 s), collector/trail_14_13 (1.0 s), collector/trail_14_15 (1.0 s), collector/trail_14_16 (1.0 s), collector/trail_14_17 (1.0 s), collector/trail_14_18 (1.0 s), collector/trail_14_19 (1.0 s), collector/trail_14_20 (1.0 s), collector/trail_14_21 (1.0 s), collector/trail_14_22 (1.0 s), collector/trail_14_23 (1.0 s), collector/trail_14_24 (1.0 s), collector/trail_14_25 (1.0 s), collector/trail_14_26 (1.0 s), collector/trail_14_27 (1.0 s), collector/trail_14_28 (1.0 s), collector/trail_14_29 (1.0 s), collector/trail_14_30 (1.0 s), collector/trail_15_1 (1.0 s), collector/trail_15_2 (1.0 s), collector/trail_15_3 (1.0 s), collector/trail_15_4 (1.0 s), collector/trail_15_5 (1.0 s), collector/trail_15_6 (1.0 s), collector/trail_15_7 (1.0 s), collector/trail_15_8 (1.0 s), collector/trail_15_9 (1.0 s), collector/trail_15_10 (1.0 s), collector/trail_15_11 (1.0 s), collector/trail_15_12 (1.0 s), collector/trail_15_13 (1.0 s), collector/trail_15_14 (1.0 s), collector/trail_15_16 (1.0 s), collector/trail_15_17 (1.0 s), collector/trail_15_18 (1.0 s), collector/trail_15_19 (1.0 s), collector/trail_15_20 (1.0 s), collector/trail_15_21 (1.0 s), collector/trail_15_22 (1.0 s), collector/trail_15_23 (1.0 s), collector/trail_15_24 (1.0 s), collector/trail_15_25 (1.0 s), collector/trail_15_26 (1.0 s), collector/trail_15_27 (1.0 s), collector/trail_15_28 (1.0 s), collector/trail_15_29 (1.0 s), collector/trail_15_30 (1.0 s), collector/trail_16_1 (1.0 s), collector/trail_16_2 (1.0 s), collector/trail_16_3 (1.0 s), collector/trail_16_4 (1.0 s), collector/trail_16_5 (1.0 s), collector/trail_16_6 (1.0 s), collector/trail_16_7 (1.0 s), collector/trail_16_8 (1.0 s), collector/trail_16_9 (1.0 s), collector/trail_16_10 (1.0 s), collector/trail_16_11 (1.0 s), collector/trail_16_12 (1.0 s), collector/trail_16_13 (1.0 s), collector/trail_16_14 (1.0 s), collector/trail_16_15 (1.0 s), collector/trail_16_17 (1.0 s), collector/trail_16_18 (1.0 s), collector/trail_16_19 (1.0 s), collector/trail_16_20 (1.0 s), collector/trail_16_21 (1.0 s), collector/trail_16_22 (1.0 s), collector/trail_16_23 (1.0 s), collector/trail_16_24 (1.0 s), collector/trail_16_25 (1.0 s), collector/trail_16_26 (1.0 s), collector/trail_16_27 (1.0 s), collector/trail_16_28 (1.0 s), collector/trail_16_29 (1.0 s), collector/trail_16_30 (1.0 s), collector/trail_17_1 (1.0 s), collector/trail_17_2 (1.0 s), collector/trail_17_3 (1.0 s), collector/trail_17_4 (1.0 s), collector/trail_17_5 (1.0 s), collector/trail_17_6 (1.0 s), collector/trail_17_7 (1.0 s), collector/trail_17_8 (1.0 s), collector/trail_17_9 (1.0 s), collector/trail_17_10 (1.0 s), collector/trail_17_11 (1.0 s), collector/trail_17_12 (1.0 s), collector/trail_17_13 (1.0 s), collector/trail_17_14 (1.0 s), collector/trail_17_15 (1.0 s), collector/trail_17_16 (1.0 s), collector/trail_17_18 (1.0 s), collector/trail_17_19 (1.0 s), collector/trail_17_20 (1.0 s), collector/trail_17_21 (1.0 s), collector/trail_17_22 (1.0 s), collector/trail_17_23 (1.0 s), collector/trail_17_24 (1.0 s), collector/trail_17_25 (1.0 s), collector/trail_17_26 (1.0 s), collector/trail_17_27 (1.0 s), collector/trail_17_28 (1.0 s), collector/trail_17_29 (1.0 s), collector/trail_17_30 (1.0 s), collector/trail_18_1 (1.0 s), collector/trail_18_2 (1.0 s), collector/trail_18_3 (1.0 s), collector/trail_18_4 (1.0 s), collector/trail_18_5 (1.0 s), collector/trail_18_6 (1.0 s), collector/trail_18_7 (1.0 s), collector/trail_18_8 (1.0 s), collector/trail_18_9 (1.0 s), collector/trail_18_10 (1.0 s), collector/trail_18_11 (1.0 s), collector/trail_18_12 (1.0 s), collector/trail_18_13 (1.0 s), collector/trail_18_14 (1.0 s), collector/trail_18_15 (1.0 s), collector/trail_18_16 (1.0 s), collector/trail_18_17 (1.0 s), collector/trail_18_19 (1.0 s), collector/trail_18_20 (1.0 s), collector/trail_18_21 (1.0 s), collector/trail_18_22 (1.0 s), collector/trail_18_23 (1.0 s), collector/trail_18_24 (1.0 s), collector/trail_18_25 (1.0 s), collector/trail_18_26 (1.0 s), collector/trail_18_27 (1.0 s), collector/trail_18_28 (1.0 s), collector/trail_18_29 (1.0 s), collector/trail_18_30 (1.0 s), collector/trail_19_1 (1.0 s), collector/trail_19_2 (1.0 s), collector/trail_19_3 (1.0 s), collector/trail_19_4 (1.0 s), collector/trail_19_5 (1.0 s), collector/trail_19_6 (1.0 s), collector/trail_19_7 (1.0 s), collector/trail_19_8 (1.0 s), collector/trail_19_9 (1.0 s), collector/trail_19_10 (1.0 s), collector/trail_19_11 (1.0 s), collector/trail_19_12 (1.0 s), collector/trail_19_13 (1.0 s), collector/trail_19_14 (1.0 s), collector/trail_19_15 (1.0 s), collector/trail_19_16 (1.0 s), collector/trail_19_17 (1.0 s), collector/trail_19_18 (1.0 s), collector/trail_19_20 (1.0 s), collector/trail_19_21 (1.0 s), collector/trail_19_22 (1.0 s), collector/trail_19_23 (1.0 s), collector/trail_19_24 (1.0 s), collector/trail_19_25 (1.0 s), collector/trail_19_26 (1.0 s), collector/trail_19_27 (1.0 s), collector/trail_19_28 (1.0 s), collector/trail_19_29 (1.0 s), collector/trail_19_30 (1.0 s), collector/trail_20_1 (1.0 s), collector/trail_20_2 (1.0 s), collector/trail_20_3 (1.0 s), collector/trail_20_4 (1.0 s), collector/trail_20_5 (1.0 s), collector/trail_20_6 (1.0 s), collector/trail_20_7 (1.0 s), collector/trail_20_8 (1.0 s), collector/trail_20_9 (1.0 s), collector/trail_20_10 (1.0 s), collector/trail_20_11 (1.0 s), collector/trail_20_12 (1.0 s), collector/trail_20_13 (1.0 s), collector/trail_20_14 (1.0 s), collector/trail_20_15 (1.0 s), collector/trail_20_16 (1.0 s), collector/trail_20_17 (1.0 s), collector/trail_20_18 (1.0 s), collector/trail_20_19 (1.0 s), collector/trail_20_21 (1.0 s), collector/trail_20_22 (1.0 s), collector/trail_20_23 (1.0 s), collector/trail_20_24 (1.0 s), collector/trail_20_25 (1.0 s), collector/trail_20_26 (1.0 s), collector/trail_20_27 (1.0 s), collector/trail_20_28 (1.0 s), collector/trail_20_29 (1.0 s), collector/trail_20_30 (1.0 s), collector/trail_21_1 (1.0 s), collector/trail_21_2 (1.0 s), collector/trail_21_3 (1.0 s), collector/trail_21_4 (1.0 s), collector/trail_21_5 (1.0 s), collector/trail_21_6 (1.0 s), collector/trail_21_7 (1.0 s), collector/trail_21_8 (1.0 s), collector/trail_21_9 (1.0 s), collector/trail_21_10 (1.0 s), collector/trail_21_11 (1.0 s), collector/trail_21_12 (1.0 s), collector/trail_21_13 (1.0 s), collector/trail_21_14 (1.0 s), collector/trail_21_15 (1.0 s), collector/trail_21_16 (1.0 s), collector/trail_21_17 (1.0 s), collector/trail_21_18 (1.0 s), collector/trail_21_19 (1.0 s), collector/trail_21_20 (1.0 s), collector/trail_21_22 (1.0 s), collector/trail_21_23 (1.0 s), collector/trail_21_24 (1.0 s), collector/trail_21_25 (1.0 s), collector/trail_21_26 (1.0 s), collector/trail_21_27 (1.0 s), collector/trail_21_28 (1.0 s), collector/trail_21_29 (1.0 s), collector/trail_21_30 (1.0 s), collector/trail_22_1 (1.0 s), collector/trail_22_2 (1.0 s), collector/trail_22_3 (1.0 s), collector/trail_22_4 (1.0 s), collector/trail_22_5 (1.0 s), collector/trail_22_6 (1.0 s), collector/trail_22_7 (1.0 s), collector/trail_22_8 (1.0 s), collector/trail_22_9 (1.0 s), collector/trail_22_10 (1.0 s), collector/trail_22_11 (1.0 s), collector/trail_22_12 (1.0 s), collector/trail_22_13 (1.0 s), collector/trail_22_14 (1.0 s), collector/trail_22_15 (1.0 s), collector/trail_22_16 (1.0 s), collector/trail_22_17 (1.0 s), collector/trail_22_18 (1.0 s), collector/trail_22_19 (1.0 s), collector/trail_22_20 (1.0 s), collector/trail_22_21 (1.0 s), collector/trail_22_23 (1.0 s), collector/trail_22_24 (1.0 s), collector/trail_22_25 (1.0 s), collector/trail_22_26 (1.0 s), collector/trail_22_27 (1.0 s), collector/trail_22_28 (1.0 s), collector/trail_22_29 (1.0 s), collector/trail_22_30 (1.0 s), collector/trail_23_1 (1.0 s), collector/trail_23_2 (1.0 s), collector/trail_23_3 (1.0 s), collector/trail_23_4 (1.0 s), collector/trail_23_5 (1.0 s), collector/trail_23_6 (1.0 s), collector/trail_23_7 (1.0 s), collector/trail_23_8 (1.0 s), collector/trail_23_9 (1.0 s), collector/trail_23_10 (1.0 s), collector/trail_23_11 (1.0 s), collector/trail_23_12 (1.0 s), collector/trail_23_13 (1.0 s), collector/trail_23_14 (1.0 s), collector/trail_23_15 (1.0 s), collector/trail_23_16 (1.0 s), collector/trail_23_17 (1.0 s), collector/trail_23_18 (1.0 s), collector/trail_23_19 (1.0 s), collector/trail_23_20 (1.0 s), collector/trail_23_21 (1.0 s), collector/trail_23_22 (1.0 s), collector/trail_23_24 (1.0 s), collector/trail_23_25 (1.0 s), collector/trail_23_26 (1.0 s), collector/trail_23_27 (1.0 s), collector/trail_23_28 (1.0 s), collector/trail_23_29 (1.0 s), collector/trail_23_30 (1.0 s), collector/trail_24_1 (1.0 s), collector/trail_24_2 (1.0 s), collector/trail_24_3 (1.0 s), collector/trail_24_4 (1.0 s), collector/trail_24_5 (1.0 s), collector/trail_24_6 (1.0 s), collector/trail_24_7 (1.0 s), collector/trail_24_8 (1.0 s), collector/trail_24_9 (1.0 s), collector/trail_24_10 (1.0 s), collector/trail_24_11 (1.0 s), collector/trail_24_12 (1.0 s), collector/trail_24_13 (1.0 s), collector/trail_24_14 (1.0 s), collector/trail_24_15 (1.0 s), collector/trail_24_16 (1.0 s), collector/trail_24_17 (1.0 s), collector/trail_24_18 (1.0 s), collector/trail_24_19 (1.0 s), collector/trail_24_20 (1.0 s), collector/trail_24_21 (1.0 s), collector/trail_24_22 (1.0 s), collector/trail_24_23 (1.0 s), collector/trail_24_25 (1.0 s), collector/trail_24_26 (1.0 s), collector/trail_24_27 (1.0 s), collector/trail_24_28 (1.0 s), collector/trail_24_29 (1.0 s), collector/trail_24_30 (1.0 s), collector/trail_25_1 (1.0 s), collector/trail_25_2 (1.0 s), collector/trail_25_3 (1.0 s), collector/trail_25_4 (1.0 s), collector/trail_25_5 (1.0 s), collector/trail_25_6 (1.0 s), collector/trail_25_7 (1.0 s), collector/trail_25_8 (1.0 s), collector/trail_25_9 (1.0 s), collector/trail_25_10 (1.0 s), collector/trail_25_11 (1.0 s), collector/trail_25_12 (1.0 s), collector/trail_25_13 (1.0 s), collector/trail_25_14 (1.0 s), collector/trail_25_15 (1.0 s), collector/trail_25_16 (1.0 s), collector/trail_25_17 (1.0 s), collector/trail_25_18 (1.0 s), collector/trail_25_19 (1.0 s), collector/trail_25_20 (1.0 s), collector/trail_25_21 (1.0 s), collector/trail_25_22 (1.0 s), collector/trail_25_23 (1.0 s), collector/trail_25_24 (1.0 s), collector/trail_25_26 (1.0 s), collector/trail_25_27 (1.0 s), collector/trail_25_28 (1.0 s), collector/trail_25_29 (1.0 s), collector/trail_25_30 (1.0 s), collector/trail_26_1 (1.0 s), collector/trail_26_2 (1.0 s), collector/trail_26_3 (1.0 s), collector/trail_26_4 (1.0 s), collector/trail_26_5 (1.0 s), collector/trail_26_6 (1.0 s), collector/trail_26_7 (1.0 s), collector/trail_26_8 (1.0 s), collector/trail_26_9 (1.0 s), collector/trail_26_10 (1.0 s), collector/trail_26_11 (1.0 s), collector/trail_26_12 (1.0 s), collector/trail_26_13 (1.0 s), collector/trail_26_14 (1.0 s), collector/trail_26_15 (1.0 s), collector/trail_26_16 (1.0 s), collector/trail_26_17 (1.0 s), collector/trail_26_18 (1.0 s), collector/trail_26_19 (1.0 s), collector/trail_26_20 (1.0 s), collector/trail_26_21 (1.0 s), collector/trail_26_22 (1.0 s), collector/trail_26_23 (1.0 s), collector/trail_26_24 (1.0 s), collector/trail_26_25 (1.0 s), collector/trail_26_27 (1.0 s), collector/trail_26_28 (1.0 s), collector/trail_26_29 (1.0 s), collector/trail_26_30 (1.0 s), collector/trail_27_1 (1.0 s), collector/trail_27_2 (1.0 s), collector/trail_27_3 (1.0 s), collector/trail_27_4 (1.0 s), collector/trail_27_5 (1.0 s), collector/trail_27_6 (1.0 s), collector/trail_27_7 (1.0 s), collector/trail_27_8 (1.0 s), collector/trail_27_9 (1.0 s), collector/trail_27_10 (1.0 s), collector/trail_27_11 (1.0 s), collector/trail_27_12 (1.0 s), collector/trail_27_13 (1.0 s), collector/trail_27_14 (1.0 s), collector/trail_27_15 (1.0 s), collector/trail_27_16 (1.0 s), collector/trail_27_17 (1.0 s), collector/trail_27_18 (1.0 s), collector/trail_27_19 (1.0 s), collector/trail_27_20 (1.0 s), collector/trail_27_21 (1.0 s), collector/trail_27_22 (1.0 s), collector/trail_27_23 (1.0 s), collector/trail_27_24 (1.0 s), collector/trail_27_25 (1.0 s), collector/trail_27_26 (1.0 s), collector/trail_27_28 (1.0 s), collector/trail_27_29 (1.0 s), collector/trail_27_30 (1.0 s), collector/trail_28_1 (1.0 s), collector/trail_28_2 (1.0 s), collector/trail_28_3 (1.0 s), collector/trail_28_4 (1.0 s), collector/trail_28_5 (1.0 s), collector/trail_28_6 (1.0 s), collector/trail_28_7 (1.0 s), collector/trail_28_8 (1.0 s), collector/trail_28_9 (1.0 s), collector/trail_28_10 (1.0 s), collector/trail_28_11 (1.0 s), collector/trail_28_12 (1.0 s), collector/trail_28_13 (1.0 s), collector/trail_28_14 (1.0 s), collector/trail_28_15 (1.0 s), collector/trail_28_16 (1.0 s), collector/trail_28_17 (1.0 s), collector/trail_28_18 (1.0 s), collector/trail_28_19 (1.0 s), collector/trail_28_20 (1.0 s), collector/trail_28_21 (1.0 s), collector/trail_28_22 (1.0 s), collector/trail_28_23 (1.0 s), collector/trail_28_24 (1.0 s), collector/trail_28_25 (1.0 s), collector/trail_28_26 (1.0 s), collector/trail_28_27 (1.0 s), collector/trail_28_29 (1.0 s), collector/trail_28_30 (1.0 s), collector/trail_29_1 (1.0 s), collector/trail_29_2 (1.0 s), collector/trail_29_3 (1.0 s), collector/trail_29_4 (1.0 s), collector/trail_29_5 (1.0 s), collector/trail_29_6 (1.0 s), collector/trail_29_7 (1.0 s), collector/trail_29_8 (1.0 s), collector/trail_29_9 (1.0 s), collector/trail_29_10 (1.0 s), collector/trail_29_11 (1.0 s), collector/trail_29_12 (1.0 s), collector/trail_29_13 (1.0 s), collector/trail_29_14 (1.0 s), collector/trail_29_15 (1.0 s), collector/trail_29_16 (1.0 s), collector/trail_29_17 (1.0 s), collector/trail_29_18 (1.0 s), collector/trail_29_19 (1.0 s), collector/trail_29_20 (1.0 s), collector/trail_29_21 (1.0 s), collector/trail_29_22 (1.0 s), collector/trail_29_23 (1.0 s), collector/trail_29_24 (1.0 s), collector/trail_29_25 (1.0 s), collector/trail_29_26 (1.0 s), collector/trail_29_27 (1.0 s), collector/trail_29_28 (1.0 s), collector/trail_29_30 (1.0 s), collector/trail_30_1 (1.0 s), collector/trail_30_2 (1.0 s), collector/trail_30_3 (1.0 s), collector/trail_30_4 (1.0 s), collector/trail_30_5 (1.0 s), collector/trail_30_6 (1.0 s), collector/trail_30_7 (1.0 s), collector/trail_30_8 (1.0 s), collector/trail_30_9 (1.0 s), collector/trail_30_10 (1.0 s), collector/trail_30_11 (1.0 s), collector/trail_30_12 (1.0 s), collector/trail_30_13 (1.0 s), collector/trail_30_14 (1.0 s), collector/trail_30_15 (1.0 s), collector/trail_30_16 (1.0 s), collector/trail_30_17 (1.0 s), collector/trail_30_18 (1.0 s), collector/trail_30_19 (1.0 s), collector/trail_30_20 (1.0 s), collector/trail_30_21 (1.0 s), collector/trail_30_22 (1.0 s), collector/trail_30_23 (1.0 s), collector/trail_30_24 (1.0 s), collector/trail_30_25 (1.0 s), collector/trail_30_26 (1.0 s), collector/trail_30_27 (1.0 s), collector/trail_30_28 (1.0 s), collector/trail_30_29 (1.0 s)
- **Measured:** mid-tone, vivid, warm, high contrast, glow or soft effect, strong highlights · brightness 52% · saturation 89% · contrast 62% · warm 100% / cool 0% · brighter towards: top (2), bottom (1)
- **Palette (measured):** #ff3401 red 63%, #fffa8a light gold 16%, #ff8c0a orange 10%, #ffc21f orange 7%, #ffc74f orange 2%

### Speed line

`speedlight` · skeleton · 1 parts · largest 272×52 · sheet `sheets/speedlight.webp`

- **Role:** Speed lines across the scene.
- **Subject:** A thin gold streak.
- **Style:** Effect.
- **Colour:** Gold. Measured: #de7b05 50%, #f4d816 36%, #f2fe97 10%, #f6f95f 4%.
- **Materials:** Light.
- **Motion:** back and front. Spine 3.8.99 skeleton, 23 bones, 7 slots, 2 animations as the file names them: back (6.0 s), front (6.0 s).
- **Construction:** 1 part.
- **Skeleton (from the file):** Spine 3.8.99 · 23 bones · 7 slots · animations: back (6.0 s), front (6.0 s)
- **Measured:** bright, vivid, warm, medium contrast, glow or soft effect, strong highlights · brightness 69% · saturation 88% · contrast 55% · warm 99% / cool 0% · brighter towards: right (1)
- **Palette (measured):** #de7b05 orange 50%, #f4d816 gold 36%, #f2fe97 light gold 10%, #f6f95f gold 4%

### Screen shake

`shaker_fist` · skeleton · 5 parts · largest 12×12 · sheet `sheets/shaker_fist.webp`

- **Role:** Control rig for screen shake.
- **Subject:** No picture.
- **Colour:** Measured: #be0020 100%.
- **Motion:** shaker1 to shaker6. Spine 3.8.99 skeleton, 3 bones, 1 slots, 6 animations as the file names them: shaker1 (0.67 s), shaker2 (1.0 s), shaker3 (0.67 s), shaker4 (0.33 s), shaker5 (0.33 s), shaker6 (0.67 s).
- **Construction:** 5 parts.
- **Skeleton (from the file):** Spine 3.8.99 · 3 bones · 1 slots · animations: shaker1 (0.67 s), shaker2 (1.0 s), shaker3 (0.67 s), shaker4 (0.33 s), shaker5 (0.33 s), shaker6 (0.67 s)
- **Measured:** dark, vivid, warm, low contrast · brightness 17% · saturation 100% · contrast 0% · warm 100% / cool 0%
- **Palette (measured):** #be0020 red 100%

### Explosions

`explosion_main` · skeleton · 35 parts · largest 462×307 · sheet `sheets/explosion_main.webp`

- **Role:** Explosions for collects.
- **Subject:** Bursts and shockwaves.
- **Style:** Effect.
- **Colour:** Orange. Measured: #fe9708 40%, #ff2201 24%, #ffe213 9%, #fff58e 7%.
- **Materials:** Fire.
- **Motion:** explosion variants. Spine 3.8.99 skeleton, 12 bones, 8 slots, 3 animations as the file names them: big_explosion (1.0 s), explosion (0.8 s), explosion_collect_panel (0.8 s).
- **Construction:** 35 parts.
- **Skeleton (from the file):** Spine 3.8.99 · 12 bones · 8 slots · animations: big_explosion (1.0 s), explosion (0.8 s), explosion_collect_panel (0.8 s)
- **Measured:** bright, vivid, warm, medium contrast, glow or soft effect, strong highlights · brightness 62% · saturation 85% · contrast 47% · warm 100% / cool 0% · brighter towards: left (3), bottom-right (2), top (1)
- **Palette (measured):** #fe9708 orange 40%, #ff2201 red 24%, #ffe213 gold 9%, #fff58e light gold 7%, #ffffed light gold 7%, #ff5806 orange 5%

### Reel anticipation fire

`anticipation` · skeleton · 30 parts · largest 196×290 · sheet `sheets/anticipation.webp`

- **Role:** Fire around a reel when a feature may come.
- **Subject:** A tall flaming frame.
- **Style:** Effect.
- **Rendering:** 30-frame fire sequence.
- **Colour:** Red and orange. Measured: #ff3e02 70%, #ffe912 11%, #ff9406 9%, #fffa8b 6%.
- **Lighting:** Self-lit.
- **Ambience:** Tension.
- **Materials:** Fire.
- **Motion:** loop. Spine 3.8.99 skeleton, 2 bones, 1 slots, 1 animations as the file names them: loop (1.0 s).
- **Construction:** 30 parts.
- **Skeleton (from the file):** Spine 3.8.99 · 2 bones · 1 slots · animations: loop (1.0 s)
- **Measured:** mid-tone, vivid, warm, medium contrast, glow or soft effect, strong highlights · brightness 52% · saturation 93% · contrast 59% · warm 100% / cool 0%
- **Palette (measured):** #ff3e02 red 70%, #ffe912 gold 11%, #ff9406 orange 9%, #fffa8b light gold 6%, #ffffea light gold 2%

### Win frame

`winframe` · skeleton · 29 parts · largest 202×180 · sheet `sheets/winframe.webp`

- **Role:** Fire frame around a winning symbol.
- **Subject:** A square flaming frame.
- **Style:** Effect.
- **Rendering:** 29 frames.
- **Colour:** Red and orange. Measured: #ff3e00 69%, #ffeb11 15%, #ff9604 12%.
- **Materials:** Fire.
- **Motion:** win. Spine 3.8.99 skeleton, 2 bones, 1 slots, 1 animations as the file names them: win (1.0 s).
- **Construction:** 29 parts.
- **Skeleton (from the file):** Spine 3.8.99 · 2 bones · 1 slots · animations: win (1.0 s)
- **Measured:** mid-tone, vivid, warm, medium contrast, glow or soft effect · brightness 51% · saturation 97% · contrast 56% · warm 100% / cool 0% · brighter towards: bottom-right (3), right (1), top-left (1)
- **Palette (measured):** #ff3e00 red 69%, #ffeb11 gold 15%, #ff9604 orange 12%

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

### Loco Spins transition

`transition_locospins` · skeleton · 76 parts · largest 442×358 · sheet `sheets/transition_locospins.webp`

- **Role:** Transition into Loco Spins.
- **Subject:** Fiery bull head outlines and smears.
- **Style:** Effect.
- **Colour:** Red and gold. Measured: #fe1203 34%, #ff6f1f 27%, #fec64d 18%, #fff899 10%.
- **Materials:** Fire.
- **Motion:** landscape, portrait. Spine 3.8.99 skeleton, 69 bones, 55 slots, 2 animations as the file names them: landscape (3.17 s), portrait (3.17 s).
- **Construction:** 76 parts.
- **Notes:** Not reached.
- **Skeleton (from the file):** Spine 3.8.99 · 69 bones · 55 slots · animations: landscape (3.17 s), portrait (3.17 s)
- **Measured:** mid-tone, vivid, warm, medium contrast, strong highlights · brightness 57% · saturation 80% · contrast 59% · warm 100% / cool 0% · brighter towards: bottom-left (10), bottom-right (10), top-right (5)
- **Palette (measured):** #fe1203 red 34%, #ff6f1f orange 27%, #fec64d orange 18%, #fff899 light gold 10%, #fbf63d gold 7%, #ffffea light gold 3%

### Saver explosion

`add_saver_explosion` · skeleton · 3 parts · largest 175×175 · sheet `sheets/add_saver_explosion.webp`

- **Role:** Red ring burst.
- **Subject:** Rings.
- **Style:** Effect.
- **Colour:** Red. Measured: #ff0e0c 73%, #ff5600 27%.
- **Motion:** explosion. Spine 3.8.99 skeleton, 4 bones, 3 slots, 1 animations as the file names them: explosion (0.67 s).
- **Construction:** 3 parts.
- **Skeleton (from the file):** Spine 3.8.99 · 4 bones · 3 slots · animations: explosion (0.67 s)
- **Measured:** mid-tone, vivid, warm, low contrast, glow or soft effect · brightness 31% · saturation 100% · contrast 6% · warm 100% / cool 0%
- **Palette (measured):** #ff0e0c red 73%, #ff5600 orange 27%


## Game interface

Buttons, counters and panels drawn for this game.

### Gamble wheel pointer

`gamble` · atlas · 6 parts · largest 118×93 · sheet `sheets/gamble.webp`

- **Role:** Arrow and dividers of the gamble wheel.
- **Subject:** A gold arrow and small dots.
- **Style:** UI.
- **Colour:** Gold. Measured: #f4b700 58%, #fff800 10%, #e94302 8%, #5ed105 6%.
- **Construction:** 6 parts.
- **Measured:** bright, vivid, warm, medium contrast, glow or soft effect · brightness 64% · saturation 93% · contrast 41% · warm 90% / cool 6% · brighter towards: top-left (1)
- **Palette (measured):** #f4b700 orange 58%, #fff800 gold 10%, #e94302 orange 8%, #5ed105 green 6%, #060200 black 4%, #fefefe white 3%

### Shop window frame

`main-shop_popup` · atlas · 14 parts · largest 718×100 · sheet `sheets/main-shop_popup.webp`

- **Role:** The shop window's white frame pieces.
- **Subject:** White bars, arrows and a cross.
- **Style:** Flat UI.
- **Colour:** White. Measured: #ffffff 100%.
- **Construction:** 14 parts.
- **Measured:** bright, muted, neutral, low contrast, hard-edged, strong highlights · brightness 100% · saturation 0% · contrast 0% · warm 0% / cool 0%
- **Palette (measured):** #ffffff white 100%

### Paytable pictures

`paytable` · atlas · 14 parts · largest 700×330 · sheet `sheets/paytable.webp`

- **Role:** Pictures used in the 14 paytable pages.
- **Subject:** Feature diagrams: rows unlocking, Golden Gate, VIP Express, Loco Spins, x2.
- **Style:** Composites of game art.
- **Colour:** Orange, red and gold. Measured: #c9670d 20%, #f4b014 19%, #5c0f07 16%, #c01304 6%.
- **Construction:** 14 parts.
- **Notes:** All 14 paytable pages were captured.
- **Measured:** mid-tone, vivid, warm, high contrast · brightness 46% · saturation 85% · contrast 74% · warm 84% / cool 12% · brighter towards: top (3), right (2), top-left (1)
- **Palette (measured):** #c9670d orange 20%, #f4b014 orange 19%, #5c0f07 dark red 16%, #c01304 red 6%, #053a9c blue 5%, #fceb3b gold 4%

### Second loading bar

`postloader-progress_bar` · atlas · 3 parts · largest 371×8 · sheet `sheets/postloader-progress_bar.webp`

- **Role:** A thin bar after loading.
- **Subject:** A cyan line.
- **Style:** Flat.
- **Colour:** Cyan. Measured: #00fdd9 46%, #ffffff 46%, #b4e1dc 9%.
- **Construction:** 3 parts.
- **Measured:** bright, saturated, warm and cool mixed, low contrast, hard-edged, strong highlights · brightness 88% · saturation 47% · contrast 0% · warm 0% / cool 46%
- **Palette (measured):** #00fdd9 cyan 46%, #ffffff white 46%, #b4e1dc light cyan 9%

### Loading bar

`preloader-progress_bar` · atlas · 3 parts · largest 483×11 · sheet `sheets/preloader-progress_bar.webp`

- **Role:** The loading bar.
- **Subject:** A thin blue line.
- **Style:** Flat.
- **Colour:** Blue. Measured: #fbfafd 33%, #3045cb 25%, #2cc1f7 16%, #0e0ba4 16%.
- **Construction:** 3 parts.
- **Measured:** mid-tone, saturated, warm and cool mixed, low contrast, hard-edged, strong highlights · brightness 56% · saturation 54% · contrast 18% · warm 0% / cool 67% · brighter towards: top (1)
- **Palette (measured):** #fbfafd light purple 33%, #3045cb blue 25%, #2cc1f7 cyan 16%, #0e0ba4 blue 16%, #5e78e4 blue 8%

### Respins counter

`spins_panel` · skeleton · 75 parts · largest 265×139 · sheet `sheets/spins_panel.webp`

- **Role:** The 1-2-3 respin counter under the bonus board.
- **Subject:** Three red cells with numbers 1, 2, 3.
- **Style:** UI.
- **Rendering:** Flat cells, fire frames on reset.
- **Colour:** Red and gold. Measured: #ff1a02 28%, #ff5a0b 20%, #fe9d10 11%, #fff203 11%.
- **Variants:** Levels 0 to 3.
- **Motion:** lvl transitions with fire. Spine 3.8.99 skeleton, 29 bones, 45 slots, 15 animations as the file names them: lvl_1 (0.67 s), lvl_1_static (0.0 s), lvl_1_to_lvl_3 (0.8 s), lvl_2 (0.67 s), lvl_2_static (0.0 s), lvl_2_to_lvl_0 (1.0 s), lvl_2_to_lvl_3 (0.6 s), lvl_3 (0.67 s) and 7 more.
- **Construction:** 75 parts.
- **Skeleton (from the file):** Spine 3.8.99 · 29 bones · 45 slots · animations: lvl_1 (0.67 s), lvl_1_static (0.0 s), lvl_1_to_lvl_3 (0.8 s), lvl_2 (0.67 s), lvl_2_static (0.0 s), lvl_2_to_lvl_0 (1.0 s), lvl_2_to_lvl_3 (0.6 s), lvl_3 (0.67 s), lvl_3_static (0.0 s), lvl_3_to_lvl_0 (0.67 s), lvl_0_static (0.0 s), lvl_0_to_lvl_3 (0.87 s), lvl_0_to_lvl_3_saver (0.87 s), lvl_saver_end (0.5 s), lvl_saver_start (0.5 s)
- **Measured:** mid-tone, vivid, warm, medium contrast, strong highlights · brightness 51% · saturation 90% · contrast 56% · warm 100% / cool 0% · brighter towards: bottom (21), bottom-left (6), bottom-right (4)
- **Palette (measured):** #ff1a02 red 28%, #ff5a0b orange 20%, #fe9d10 orange 11%, #fff203 gold 11%, #fff285 light gold 11%, #390200 black 7%

### Collect panel

`collect_panel` · skeleton · 36 parts · largest 495×141 · sheet `sheets/collect_panel.webp`

- **Role:** Panel for collected sums.
- **Subject:** A dark red bar in a glowing gold frame.
- **Style:** UI 3D.
- **Rendering:** Gold frame, fire and flare effects.
- **Colour:** Red and gold. Measured: #ff3102 28%, #640100 20%, #f78505 19%, #fee90d 14%.
- **Materials:** Gold, glass.
- **Variants:** VIP versions.
- **Motion:** collect, start, end, idle. Spine 3.8.99 skeleton, 49 bones, 45 slots, 10 animations as the file names them: collect (0.83 s), collect2 (0.83 s), end (0.5 s), idle (2.0 s), start (0.5 s), transition (0.83 s), vip_end (0.5 s), vip_hit (0.97 s) and 2 more.
- **Construction:** 36 parts.
- **Skeleton (from the file):** Spine 3.8.99 · 49 bones · 45 slots · animations: collect (0.83 s), collect2 (0.83 s), end (0.5 s), idle (2.0 s), start (0.5 s), transition (0.83 s), vip_end (0.5 s), vip_hit (0.97 s), vip_hit2 (1.0 s), vip_idle (2.0 s)
- **Measured:** mid-tone, vivid, warm, medium contrast, strong highlights · brightness 45% · saturation 94% · contrast 52% · warm 100% / cool 0% · brighter towards: top (11), top-right (1)
- **Palette (measured):** #ff3102 red 28%, #640100 dark red 20%, #f78505 orange 19%, #fee90d gold 14%, #a10100 red 7%, #fefb98 light gold 4%

### Gamble wheel

`wheel` · skeleton · 18 parts · largest 325×282 · sheet `sheets/wheel.webp`

- **Role:** The gamble wheel's centre.
- **Subject:** A green disc in a gold ring.
- **Style:** UI 3D.
- **Rendering:** Flat discs and rings.
- **Colour:** Green and red. Measured: #fa241e 20%, #2b9606 19%, #941a14 18%, #42ef05 11%.
- **Variants:** Win and loss colours.
- **Motion:** loop, win. Spine 3.8.99 skeleton, 14 bones, 23 slots, 3 animations as the file names them: loop (0.0 s), loop_inactive (0.0 s), win (0.67 s).
- **Construction:** 18 parts.
- **Notes:** Not reached in play.
- **Skeleton (from the file):** Spine 3.8.99 · 14 bones · 23 slots · animations: loop (0.0 s), loop_inactive (0.0 s), win (0.67 s)
- **Measured:** mid-tone, vivid, warm and cool mixed, low contrast · brightness 47% · saturation 90% · contrast 19% · warm 63% / cool 21% · brighter towards: top (2)
- **Palette (measured):** #fa241e red 20%, #2b9606 green 19%, #941a14 red 18%, #42ef05 green 11%, #feab26 orange 9%, #f9f600 gold 5%

### Gamble loader

`gamble_load` · skeleton · 1 parts · largest 9×9 · sheet `sheets/gamble_load.webp`

- **Role:** Three loading dots.
- **Subject:** Dots.
- **Colour:** Red. Measured: #c42d06 100%.
- **Motion:** loop. Spine 3.8.99 skeleton, 2 bones, 3 slots, 1 animations as the file names them: loop (0.97 s).
- **Construction:** 1 part.
- **Notes:** Same file as in 4 Gold Carts.
- **Skeleton (from the file):** Spine 3.8.99 · 2 bones · 3 slots · animations: loop (0.97 s)
- **Measured:** mid-tone, vivid, warm, low contrast · brightness 29% · saturation 97% · contrast 0% · warm 100% / cool 0%
- **Palette (measured):** #c42d06 red 100%

### Mini gamble bar

`mini_gamble` · skeleton · 2 parts · largest 820×127 · sheet `sheets/mini_gamble.webp`

- **Role:** Dark bar of the gamble offer after a win.
- **Subject:** A dark bar.
- **Style:** UI.
- **Colour:** Black. Measured: #000000 100%.
- **Motion:** Spine 3.8.99 skeleton, 3 bones, 5 slots, 3 animations as the file names them: end (0.33 s), loop (0.0 s), start (0.33 s).
- **Construction:** 2 parts.
- **Notes:** Seen after the 10.20 win.
- **Skeleton (from the file):** Spine 3.8.99 · 3 bones · 5 slots · animations: end (0.33 s), loop (0.0 s), start (0.33 s)
- **Measured:** dark, muted, neutral, low contrast, glow or soft effect · brightness 0% · saturation 0% · contrast 0% · warm 0% / cool 0%
- **Palette (measured):** #000000 black 100%

### Gamble window

`gamble_popup` · skeleton · 6 parts · largest 720×481 · sheet `sheets/gamble_popup.webp`

- **Role:** The gamble popup frame.
- **Subject:** A purple panel with an orange edge.
- **Style:** UI.
- **Colour:** Dark purple. Measured: #330764 72%, #200635 17%, #d68001 4%.
- **Motion:** start, end. Spine 3.8.99 skeleton, 21 bones, 28 slots, 3 animations as the file names them: end (1.0 s), loop (0.0 s), start (1.33 s).
- **Construction:** 6 parts.
- **Notes:** Rig shared with 4 Gold Carts.
- **Skeleton (from the file):** Spine 3.8.99 · 21 bones · 28 slots · animations: end (1.0 s), loop (0.0 s), start (1.33 s)
- **Measured:** dark, vivid, cool, medium contrast, hard-edged · brightness 13% · saturation 92% · contrast 38% · warm 10% / cool 90% · brighter towards: top (1)
- **Palette (measured):** #330764 dark purple 72%, #200635 black 17%, #d68001 orange 4%

### Jackpot panels

`jp_panel` · skeleton · 47 parts · largest 276×102 · sheet `sheets/jp_panel.webp`

- **Role:** The four jackpot plates left of the reels.
- **Subject:** GRAND, MAJOR, MINOR, MINI words over coloured plates.
- **Style:** UI 3D.
- **Rendering:** Bevelled words, gloss plates.
- **Colour:** Red, purple, blue and green. Measured: #fe7701 30%, #febf07 16%, #fff424 13%, #fafaf2 6%.
- **Lighting:** Shine sweeps.
- **Variants:** Per game state and orientation.
- **Motion:** 40 animations. Spine 3.8.99 skeleton, 15 bones, 17 slots, 40 animations as the file names them: mg_bg_ls/grand (1.0 s), mg_pt/grand (1.0 s), bg_pt/grand (1.0 s), vip_bg_pt/grand (1.0 s), vip_bg_ls/grand (1.0 s), mg_bg_ls/grand_static (0.0 s), mg_pt/grand_static (0.0 s), bg_pt/grand_static (0.0 s) and 32 more.
- **Construction:** 47 parts.
- **Notes:** Seen in every screen.
- **Skeleton (from the file):** Spine 3.8.99 · 15 bones · 17 slots · animations: mg_bg_ls/grand (1.0 s), mg_pt/grand (1.0 s), bg_pt/grand (1.0 s), vip_bg_pt/grand (1.0 s), vip_bg_ls/grand (1.0 s), mg_bg_ls/grand_static (0.0 s), mg_pt/grand_static (0.0 s), bg_pt/grand_static (0.0 s), vip_bg_pt/grand_static (0.0 s), vip_bg_ls/grand_static (0.0 s), mg_bg_ls/major (1.0 s), mg_pt/major (1.0 s), bg_pt/major (1.0 s), vip_bg_pt/major (1.0 s), vip_bg_ls/major (1.0 s), mg_bg_ls/major_static (0.0 s), mg_pt/major_static (0.0 s), bg_pt/major_static (0.0 s), vip_bg_pt/major_static (0.0 s), vip_bg_ls/major_static (0.0 s), mg_bg_ls/mini (1.0 s), mg_pt/mini (1.0 s), bg_pt/mini (1.0 s), vip_bg_pt/mini (1.0 s), vip_bg_ls/mini (1.0 s), mg_bg_ls/mini_static (0.0 s), mg_pt/mini_static (0.0 s), bg_pt/mini_static (0.0 s), vip_bg_pt/mini_static (0.0 s), vip_bg_ls/mini_static (0.0 s), mg_bg_ls/minor (1.0 s), mg_pt/minor (1.0 s), bg_pt/minor (1.0 s), vip_bg_pt/minor (1.0 s), vip_bg_ls/minor (1.0 s), mg_bg_ls/minor_static (0.0 s), mg_pt/minor_static (0.0 s), bg_pt/minor_static (0.0 s), vip_bg_pt/minor_static (0.0 s), vip_bg_ls/minor_static (0.0 s)
- **Measured:** mid-tone, vivid, warm, medium contrast, strong highlights · brightness 60% · saturation 86% · contrast 58% · warm 79% / cool 15% · brighter towards: bottom-left (3), top (3), left (2)
- **Palette (measured):** #fe7701 orange 30%, #febf07 orange 16%, #fff424 gold 13%, #fafaf2 light yellow 6%, #6a0305 dark red 5%, #4f0660 dark purple 4%

### Gamble bar

`gamble_only` · skeleton · 2 parts · largest 805×108 · sheet `sheets/gamble_only.webp`

- **Role:** The 'Gamble winnings' option bar.
- **Subject:** A blue rounded bar.
- **Style:** UI.
- **Colour:** Blue. Measured: #043f80 89%, #0070c5 11%.
- **Motion:** Spine 3.8.99 skeleton, 8 bones, 8 slots, 1 animations as the file names them: loop (0.0 s).
- **Construction:** 2 parts.
- **Notes:** Seen in the shop.
- **Skeleton (from the file):** Spine 3.8.99 · 8 bones · 8 slots · animations: loop (0.0 s)
- **Measured:** dark, vivid, cool, low contrast, hard-edged · brightness 23% · saturation 97% · contrast 22% · warm 0% / cool 100%
- **Palette (measured):** #043f80 dark blue 89%, #0070c5 blue 11%

### Loader

`load` · skeleton · 1 parts · largest 9×9 · sheet `sheets/load.webp`

- **Role:** Three loading dots.
- **Subject:** Dots.
- **Colour:** Light blue. Measured: #d8dfe9 100%.
- **Motion:** loop. Spine 3.8.99 skeleton, 2 bones, 3 slots, 1 animations as the file names them: loop (0.77 s).
- **Construction:** 1 part.
- **Notes:** Same file as in 4 Gold Carts.
- **Skeleton (from the file):** Spine 3.8.99 · 2 bones · 3 slots · animations: loop (0.77 s)
- **Measured:** bright, muted, neutral, low contrast · brightness 87% · saturation 7% · contrast 0% · warm 0% / cool 0%
- **Palette (measured):** #d8dfe9 light blue 100%

### Shop popup effects

`shop_popup` · skeleton · 5 parts · largest 207×210 · sheet `sheets/shop_popup.webp`

- **Role:** Effects of the shop window opening.
- **Subject:** Flares and glows.
- **Rendering:** Additive.
- **Colour:** Orange-red. Measured: #ff6c04 55%, #ff1807 35%, #ffb40a 8%.
- **Motion:** start, end. Spine 3.8.99 skeleton, 12 bones, 12 slots, 3 animations as the file names them: end (0.83 s), loop (0.0 s), start (1.33 s).
- **Construction:** 5 parts.
- **Skeleton (from the file):** Spine 3.8.99 · 12 bones · 12 slots · animations: end (0.83 s), loop (0.0 s), start (1.33 s)
- **Measured:** mid-tone, vivid, warm, medium contrast, glow or soft effect · brightness 46% · saturation 97% · contrast 25% · warm 100% / cool 0%
- **Palette (measured):** #ff6c04 orange 55%, #ff1807 red 35%, #ffb40a orange 8%

### VIP TORO buy card

`buy_feature_2` · skeleton · 112 parts · largest 359×360 · sheet `sheets/buy_feature_2.webp`

- **Role:** Shop card to buy the VIP Toro Bonus (150.00).
- **Subject:** An orange card with VIP TORO title, a wagon and coins.
- **Style:** UI card.
- **Rendering:** Render with rays.
- **Colour:** Red, orange and gold. Measured: #f6e8dd 26%, #ff3607 22%, #e1b39a 13%, #fdb114 12%.
- **Motion:** loop, buy. Spine 3.8.99 skeleton, 42 bones, 68 slots, 3 animations as the file names them: buy (1.33 s), buy_another (1.33 s), loop (8.0 s).
- **Construction:** 112 parts.
- **Notes:** Bought in play.
- **Skeleton (from the file):** Spine 3.8.99 · 42 bones · 68 slots · animations: buy (1.33 s), buy_another (1.33 s), loop (8.0 s)
- **Measured:** bright, vivid, warm, medium contrast, strong highlights · brightness 63% · saturation 62% · contrast 41% · warm 96% / cool 3% · brighter towards: right (23), top (8), top-right (7)
- **Palette (measured):** #f6e8dd light orange 26%, #ff3607 red 22%, #e1b39a orange 13%, #fdb114 orange 12%, #f96f11 orange 7%, #720a05 dark red 5%

### Buy card holder

`buy_feature_holder` · skeleton · 1 parts · largest 12×12 · sheet `sheets/buy_feature_holder.webp`

- **Role:** Placeholder rig that places the cards.
- **Subject:** No picture.
- **Colour:** Measured: #be0020 100%.
- **Motion:** Spine 3.8.99 skeleton, 2 bones, 1 slots, 3 animations as the file names them: buy (1.33 s), buy_another (1.33 s), loop (3.47 s).
- **Construction:** 1 part.
- **Notes:** Nothing to see.
- **Skeleton (from the file):** Spine 3.8.99 · 2 bones · 1 slots · animations: buy (1.33 s), buy_another (1.33 s), loop (3.47 s)
- **Measured:** dark, vivid, warm, low contrast · brightness 17% · saturation 100% · contrast 0% · warm 100% / cool 0%
- **Palette (measured):** #be0020 red 100%

### TORO buy card

`buy_feature_1` · skeleton · 54 parts · largest 185×360 · sheet `sheets/buy_feature_1.webp`

- **Role:** Shop card to buy the Toro Bonus (75.00 at bet 1.00).
- **Subject:** A purple card with TORO title and the bonus board.
- **Style:** UI card.
- **Rendering:** Flat card with rendered board.
- **Colour:** Purple and gold. Measured: #9d07ff 50%, #f014ee 16%, #200631 7%, #fcf9fc 4%.
- **Motion:** loop, buy. Spine 3.8.99 skeleton, 18 bones, 20 slots, 3 animations as the file names them: buy (1.33 s), buy_another (1.33 s), loop (4.0 s).
- **Construction:** 54 parts.
- **Notes:** Seen in play.
- **Skeleton (from the file):** Spine 3.8.99 · 18 bones · 20 slots · animations: buy (1.33 s), buy_another (1.33 s), loop (4.0 s)
- **Measured:** mid-tone, vivid, warm and cool mixed, medium contrast, glow or soft effect · brightness 30% · saturation 90% · contrast 28% · warm 26% / cool 61% · brighter towards: top (2), bottom (2), top-right (2)
- **Palette (measured):** #9d07ff purple 50%, #f014ee magenta 16%, #200631 black 7%, #fcf9fc light magenta 4%, #670d06 dark red 4%, #ff1db5 magenta 4%

### Gamble switches

`button` · skeleton · 29 parts · largest 164×164 · sheet `sheets/button.webp`

- **Role:** Toggle buttons of the gamble settings.
- **Subject:** Green and yellow pills and round switches.
- **Style:** Flat UI.
- **Rendering:** Simple gradients.
- **Colour:** Green, yellow, blue. Measured: #fcc80e 14%, #588d08 11%, #03a109 10%, #71f008 10%.
- **Motion:** On, off and push states. Spine 3.8.99 skeleton, 12 bones, 31 slots, 21 animations as the file names them: active_gamble (0.0 s), big_active_gamble (0.0 s), big_inactive_gamble (0.0 s), big_on_gamble (0.0 s), big_push_off_gamble (0.33 s), big_push_on_gamble (0.33 s), end_push_green (0.33 s), end_push_yellow (0.33 s) and 13 more.
- **Construction:** 29 parts.
- **Notes:** Same file as in 4 Gold Carts.
- **Skeleton (from the file):** Spine 3.8.99 · 12 bones · 31 slots · animations: active_gamble (0.0 s), big_active_gamble (0.0 s), big_inactive_gamble (0.0 s), big_on_gamble (0.0 s), big_push_off_gamble (0.33 s), big_push_on_gamble (0.33 s), end_push_green (0.33 s), end_push_yellow (0.33 s), idle_green (3.0 s), idle_yellow (3.0 s), inactive_gamble (0.0 s), inactive_gamble_on (0.0 s), inactive_green_btn (0.33 s), inactive_yellow_btn (0.33 s), on_gamble (0.0 s), push_inactive_to_on_gamble (0.33 s), push_off_gamble (0.33 s), push_on_gamble (0.33 s), push_on_to_inactive_gamble (0.33 s), start_push_green (0.33 s), start_push_yellow (0.33 s)
- **Measured:** mid-tone, vivid, warm and cool mixed, low contrast · brightness 51% · saturation 76% · contrast 20% · warm 25% / cool 46% · brighter towards: bottom (5), top (2)
- **Palette (measured):** #fcc80e gold 14%, #588d08 dark green 11%, #03a109 green 10%, #71f008 green 10%, #a5ea17 green 8%, #7d7e7e grey 8%


## Typography

Embedded fonts and lettering.

### Number font: big win amounts

`big_win_popup` · atlas · 1 parts · largest 1176×180 · sheet `sheets/big_win_popup.webp`

- **Role:** Bitmap font for big win amounts.
- **Subject:** Digits 0 to 9 with comma and point.
- **Style:** Heavy rounded numerals with a stroke and extrusion.
- **Rendering:** Gradient faces with a dark outline.
- **Colour:** Gold to red or cream on dark red. Measured: #420305 30%, #fbea26 19%, #d91918 12%, #8c1317 11%.
- **Lighting:** Top highlight.
- **Variants:** One font per use.
- **Construction:** 1 page with a glyph table.
- **Notes:** The fonts share one numeral design in different colourings.
- **Measured:** mid-tone, vivid, warm, high contrast, strong highlights · brightness 43% · saturation 84% · contrast 90% · warm 100% / cool 0% · brighter towards: top (1)
- **Palette (measured):** #420305 dark red 30%, #fbea26 gold 19%, #d91918 red 12%, #8c1317 red 11%, #fcf1a5 light gold 9%, #ebb21a orange 6%

### Number font: wagon prizes with x

`cart_bm` · atlas · 1 parts · largest 1248×150 · sheet `sheets/cart_bm.webp`

- **Role:** Bitmap font for wagon prizes with x.
- **Subject:** Digits 0 to 9 with comma and point and x.
- **Style:** Heavy rounded numerals with a stroke and extrusion.
- **Rendering:** Gradient faces with a dark outline.
- **Colour:** Gold to red or cream on dark red. Measured: #5a0608 30%, #ce1517 17%, #f9e622 13%, #f7e59c 10%.
- **Lighting:** Top highlight.
- **Variants:** One font per use.
- **Construction:** 1 page with a glyph table.
- **Notes:** The fonts share one numeral design in different colourings.
- **Measured:** mid-tone, vivid, warm, high contrast, strong highlights · brightness 42% · saturation 84% · contrast 87% · warm 100% / cool 0% · brighter towards: top (1)
- **Palette (measured):** #5a0608 dark red 30%, #ce1517 red 17%, #f9e622 gold 13%, #f7e59c light gold 10%, #e8ad19 orange 9%, #8a1916 red 8%

### Number font: coin values

`coins_font` · atlas · 1 parts · largest 312×41 · sheet `sheets/coins_font.webp`

- **Role:** Bitmap font for coin values.
- **Subject:** Digits 0 to 9 with comma and point.
- **Style:** Heavy rounded numerals with a stroke and extrusion.
- **Rendering:** Gradient faces with a dark outline.
- **Colour:** Gold to red or cream on dark red. Measured: #fdf191 20%, #fefaca 19%, #610b0b 17%, #bf0d09 16%.
- **Lighting:** Top highlight.
- **Variants:** One font per use.
- **Construction:** 1 page with a glyph table.
- **Notes:** The fonts share one numeral design in different colourings.
- **Measured:** mid-tone, saturated, warm, high contrast, strong highlights · brightness 55% · saturation 59% · contrast 90% · warm 100% / cool 0% · brighter towards: top (1)
- **Palette (measured):** #fdf191 light gold 20%, #fefaca light gold 19%, #610b0b dark red 17%, #bf0d09 red 16%, #da8b72 red 12%, #c8483d red 8%

### Number font: the collect panel

`collect_panel_font` · atlas · 1 parts · largest 516×66 · sheet `sheets/collect_panel_font.webp`

- **Role:** Bitmap font for the collect panel.
- **Subject:** Digits 0 to 9 with comma and point.
- **Style:** Heavy rounded numerals with a stroke and extrusion.
- **Rendering:** Gradient faces with a dark outline.
- **Colour:** Gold to red or cream on dark red. Measured: #560408 30%, #fae528 18%, #d11718 15%, #ecb021 8%.
- **Lighting:** Top highlight.
- **Variants:** One font per use.
- **Construction:** 1 page with a glyph table.
- **Notes:** The fonts share one numeral design in different colourings.
- **Measured:** mid-tone, vivid, warm, high contrast, strong highlights · brightness 43% · saturation 84% · contrast 88% · warm 100% / cool 0% · brighter towards: top (1)
- **Palette (measured):** #560408 dark red 30%, #fae528 gold 18%, #d11718 red 15%, #ecb021 orange 8%, #891717 red 8%, #fcf3b6 light gold 6%

### Number font: Collect symbol values with x

`collect_sym` · atlas · 1 parts · largest 325×44 · sheet `sheets/collect_sym.webp`

- **Role:** Bitmap font for Collect symbol values with x.
- **Subject:** Digits 0 to 9 with comma and point and x.
- **Style:** Heavy rounded numerals with a stroke and extrusion.
- **Rendering:** Gradient faces with a dark outline.
- **Colour:** Gold to red or cream on dark red. Measured: #b70402 35%, #f58514 17%, #feda1d 14%, #f8b469 12%.
- **Lighting:** Top highlight.
- **Variants:** One font per use.
- **Construction:** 1 page with a glyph table.
- **Notes:** The fonts share one numeral design in different colourings.
- **Measured:** mid-tone, vivid, warm, high contrast · brightness 46% · saturation 86% · contrast 75% · warm 100% / cool 0%
- **Palette (measured):** #b70402 red 35%, #f58514 orange 17%, #feda1d gold 14%, #f8b469 orange 12%, #e30a04 red 9%, #fedba8 light orange 5%

### Number font: jackpot plate amounts

`jp_panel_font` · atlas · 1 parts · largest 336×43 · sheet `sheets/jp_panel_font.webp`

- **Role:** Bitmap font for jackpot plate amounts.
- **Subject:** Digits 0 to 9 with comma and point.
- **Style:** Heavy rounded numerals with a stroke and extrusion.
- **Rendering:** Gradient faces with a dark outline.
- **Colour:** Gold to red or cream on dark red. Measured: #fbe788 37%, #8c2e25 22%, #b97a5b 19%, #fdfae6 14%.
- **Lighting:** Top highlight.
- **Variants:** One font per use.
- **Construction:** 1 page with a glyph table.
- **Notes:** The fonts share one numeral design in different colourings.
- **Measured:** bright, saturated, warm, high contrast, strong highlights · brightness 68% · saturation 47% · contrast 80% · warm 100% / cool 0%
- **Palette (measured):** #fbe788 light gold 37%, #8c2e25 red 22%, #b97a5b orange 19%, #fdfae6 light gold 14%, #d8b281 orange 6%, #e5cebf light orange 2%

### Number font: progress counts

`progress_number` · atlas · 1 parts · largest 312×40 · sheet `sheets/progress_number.webp`

- **Role:** Bitmap font for progress counts.
- **Subject:** Digits 0 to 9 with comma and point.
- **Style:** Heavy rounded numerals with a stroke and extrusion.
- **Rendering:** Gradient faces with a dark outline.
- **Colour:** Gold to red or cream on dark red. Measured: #350405 33%, #fbea27 22%, #fdf7bb 10%, #7e1314 8%.
- **Lighting:** Top highlight.
- **Variants:** One font per use.
- **Construction:** 1 page with a glyph table.
- **Notes:** The fonts share one numeral design in different colourings.
- **Measured:** mid-tone, vivid, warm, high contrast, strong highlights · brightness 46% · saturation 80% · contrast 93% · warm 100% / cool 0% · brighter towards: top (1)
- **Palette (measured):** #350405 black 33%, #fbea27 gold 22%, #fdf7bb light gold 10%, #7e1314 dark red 8%, #e8ae1c orange 7%, #d71518 red 7%

### Number font: the respin counter with a slash

`spins_counter` · atlas · 1 parts · largest 1024×128 · sheet `sheets/spins_counter.webp`

- **Role:** Bitmap font for the respin counter with a slash.
- **Subject:** Digits 0 to 9 with comma and point.
- **Style:** Heavy rounded numerals with a stroke and extrusion.
- **Rendering:** Gradient faces with a dark outline.
- **Colour:** Gold to red or cream on dark red. Measured: #fce328 25%, #52090d 23%, #9e3d20 15%, #fef6cc 10%.
- **Lighting:** Top highlight.
- **Variants:** One font per use.
- **Construction:** 1 page with a glyph table.
- **Notes:** The fonts share one numeral design in different colourings.
- **Measured:** mid-tone, vivid, warm, high contrast, strong highlights · brightness 53% · saturation 75% · contrast 91% · warm 100% / cool 0%
- **Palette (measured):** #fce328 gold 25%, #52090d dark red 23%, #9e3d20 red 15%, #fef6cc light gold 10%, #bc0d0d red 5%, #fae08d light gold 5%

### Number font: coin values on trigger

`trigger_coin` · atlas · 1 parts · largest 348×43 · sheet `sheets/trigger_coin.webp`

- **Role:** Bitmap font for coin values on trigger.
- **Subject:** Digits 0 to 9 with comma and point.
- **Style:** Heavy rounded numerals with a stroke and extrusion.
- **Rendering:** Gradient faces with a dark outline.
- **Colour:** Gold to red or cream on dark red. Measured: #6c0e0e 25%, #cb0f06 24%, #fedb12 14%, #f59716 9%.
- **Lighting:** Top highlight.
- **Variants:** One font per use.
- **Construction:** 1 page with a glyph table.
- **Notes:** The fonts share one numeral design in different colourings.
- **Measured:** mid-tone, vivid, warm, high contrast, strong highlights · brightness 46% · saturation 79% · contrast 87% · warm 100% / cool 0% · brighter towards: top (1)
- **Palette (measured):** #6c0e0e dark red 25%, #cb0f06 red 24%, #fedb12 gold 14%, #f59716 orange 9%, #fff7e3 light orange 7%, #e7541b orange 7%

### Number font: coin values, larger

`trigger_coin_2` · atlas · 1 parts · largest 512×64 · sheet `sheets/trigger_coin_2.webp`

- **Role:** Bitmap font for coin values, larger.
- **Subject:** Digits 0 to 9 with comma and point.
- **Style:** Heavy rounded numerals with a stroke and extrusion.
- **Rendering:** Gradient faces with a dark outline.
- **Colour:** Gold to red or cream on dark red. Measured: #910c07 30%, #f4c848 27%, #d6754d 11%, #e42a0b 9%.
- **Lighting:** Top highlight.
- **Variants:** One font per use.
- **Construction:** 1 page with a glyph table.
- **Notes:** The fonts share one numeral design in different colourings.
- **Measured:** mid-tone, vivid, warm, high contrast · brightness 46% · saturation 78% · contrast 85% · warm 100% / cool 0% · brighter towards: top (1)
- **Palette (measured):** #910c07 dark red 30%, #f4c848 orange 27%, #d6754d orange 11%, #e42a0b red 9%, #500403 dark red 7%, #fdf8d8 light gold 5%

### Number font: the win field

`win_bt` · atlas · 1 parts · largest 1024×128 · sheet `sheets/win_bt.webp`

- **Role:** Bitmap font for the win field.
- **Subject:** Digits 0 to 9 with comma and point.
- **Style:** Heavy rounded numerals with a stroke and extrusion.
- **Rendering:** Gradient faces with a dark outline.
- **Colour:** Gold to red or cream on dark red. Measured: #4c0409 25%, #fbe42a 21%, #8c1414 19%, #dc9024 11%.
- **Lighting:** Top highlight.
- **Variants:** One font per use.
- **Construction:** 1 page with a glyph table.
- **Notes:** The fonts share one numeral design in different colourings.
- **Measured:** mid-tone, vivid, warm, high contrast, strong highlights · brightness 44% · saturation 81% · contrast 89% · warm 100% / cool 0%
- **Palette (measured):** #4c0409 dark red 25%, #fbe42a gold 21%, #8c1414 red 19%, #dc9024 orange 11%, #ac5521 orange 9%, #fdf6b6 light gold 6%


## Provider interface (shared)

The provider's common controls, lobby and promotion art, the same in all its games. Not this game's art direction.

- `gr_ui_textures`: 43 parts
- `gr_autoplay_textures`: 8 parts
- `gr_bet_menu_textures`: 4 parts

## Typography

Typefaces embedded in the bundles (specimen: `sheets/_fonts.webp`): Carlito (Bold); Gilroy-Regular (?); League Spartan (Bold); League Spartan (Regular); My Font (Regular); Myriad Pro (Bold); Myriad Pro (Regular).

## How this was made, and its limits

- The demo was opened in a browser at 1280×720 and every art file it loaded was kept (capture.mjs). No session key was stored.
- The files were read as the images the game loaded, split where a sprite sheet description was found (extract.py): 3754 components cut from 173 textures, upright and unscaled.
- The art is at the size this client shipped it. Atlases carry a resize percentage (many are 50 to 69% of the source art), so the studio's working files are larger than what is here.
- Only the layout this viewport loaded was captured. A phone in portrait may load other backgrounds and sizes.
- Skeleton pictures are frames of the skeleton's own animations, drawn from the shipped parts (render_spine.py): bones, constraints, mesh deformation, clipping, colour and draw order are applied. Path constraints and two-colour tint are not, so a few effects can sit slightly off.
- Measures (palette, brightness, saturation, contrast, warm and cool, where the light sits) come from the pixels with fixed thresholds (measure.py), so two runs can be compared. Style, mood and technique are a reading by eye.
- The real game screens come from play of the same demo (the Game-GDDs capture of the same day, where one exists); they are the reference for how a character or a scene looks, and the skeleton frames are the reference for what it is built from.
- The blueprint of the whole package, piece by piece, is Art-package.md and art-package.json in the run folder.
- This is a competitor's art, kept for study inside the studio. It is a reference for direction and production method, not material to reuse.
