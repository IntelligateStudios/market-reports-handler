# Voltage Blitz® Vortex: art report

koala · run `2026-11-29-1039-koala-voltage-blitz-vortex` · captured 2026-11-29

Source: the provider's free-play demo, https://demo.rubyplay.com/launcher?gamename=kg_5001&mode=demo

**Extracted:** 1595 named components from 1595 textures in 1595 atlases; 21 Spine skeletons; 55 frame sequences (1065 frames); 8 fonts. Grouped into 39 units of art.

What is **measured** is computed from the pixels by `measure.py`. What is **read** is the analyst's reading of the sheets, with inference marked.

## Art direction (read)

A cool neon storm: crystal gems and old fruit-machine icons on a plain glowing 3x3 board under a violet-lit night sky, where everything that pays is electricity, a violet plasma globe on the middle reel that swallows crackling prize spheres and a coin-filled power sphere above the logo, built mostly from the Voltage Blitz® series' shared kit with Vortex's own symbols, logo and sky.

**Style.** Glossy casual-game 3D-look painting: classic slot icons (a triple 7 WILD on a reel drum, bells, gold bars) restyled as candy-bright toys beside realistic cut crystals; energy effects as hand-painted lightning; the board and interface as clean sci-fi neon panels. Big-win and template parts (Vegas bulb marquees, fiery AMAZING words, gold ingots) come from a shared library and sit outside that look.

**Rendering.** Smooth gradients, hard silhouettes and no outlines on objects; soft additive glows on everything charged. Effects are pre-rendered frame sequences (orbs, sphere levels, coins, trails, anticipation) swapped by Spine rather than built from moving parts; symbols and banners are rigged from parts. Lettering is drawn bevelled type with a coloured outline.

**Colour.** Blue owns the game (blue 62% of hue by measure, cool 79% against warm 16%): pale ice #eff6fc, cobalt #3d5cf8 and #3c96fa, light cyan #aaebfb, navy #0a0f83, periwinkle #8a94f5, near-black #060412. Violet (#d029f8 on the orb) marks the collector, gold the coins, numbers and logo, and one hue per gem and per jackpot (GRAND red-magenta, MAJOR purple, MINOR green, MINI blue). Measured over the game's own art: mid-tone (brightness 0.54), saturated (0.58), strong highlights.

**Lighting.** Almost all light is emitted: the horizon and the cloud interiors light the sky, the board's edges glow, orbs, prizes and the power sphere are light sources, and gems carry a coloured glow and a coloured shadow puddle rather than a cast shadow. Objects are top-lit (top by measure); metal and crystal get bright specular streaks.

**Ambience.** Electric calm turning to charge: a dreamy violet storm at night that crackles whenever value appears; bright, clean and arcade-like rather than menacing.

**Shape language.** Round and glowing for everything that carries value (orbs, spheres, coins, buttons); faceted for gems; rectangles with neon edges for the board, cells, counter and panels; jagged lightning and spirals for energy, the spiral being the 'vortex' (the logo's O, the sphere's trigger).

**Materials.** Plasma and glass, lightning, faceted crystal, polished gold (bells, bars, coins, logo), candy-pink lacquer (the 7s), neon tube and dark glass panels, painted cloud and sea.

**Typography and lettering.** Display lettering is drawn art: VORTEX in extruded cracked gold with a glowing O under a blue VOLTAGE BLITZ® badge; bevelled cyan titles (HOLD & WIN FEATURE!, BUY FEATURE, TOTAL WIN); amounts in two picture fonts, gold with a magenta outline for prizes and glowing pale gold for big wins (both shared). Eight embedded typefaces (Roboto, Montserrat, Work Sans, PF DIN Display, Gothic) serve the client's interface.

**Motion.** Spine 4.1.24 throughout (21 rigs). Symbols win in three escalating levels, each adding lightning; the wild collapses into a spinning WILD drum and springs back. Orbs and the power sphere loop pre-rendered frames; prizes flare and fly to the orb as comets; coins rise to the sphere; the Hold & Win counts down respins on a 1-2-3 counter and ends with a coin burst. The backdrop breathes slowly (8.5 s ray loop).

**Variants and themes.** Recolouring does the work: one prize sphere in five colours by a colour ball under a greyscale lightning sequence; one jackpot burst in four colours; one jackpot plate in four; win levels 1 and 2 on every symbol. The board is repainted per mode (base backing against a Hold & Win cell grid).

**How it is built.** 1,594 pictures shipped loose in RubyPlay's MessagePack packs (no atlas), 1,093 of them named by 21 Spine 4.1.24 JSON rigs; the 1920x1080 pack's pictures are drawn at the rigs' own sizes. Measured against Voltage Blitz® Rapid, 1,287 of Vortex's 1,594 pictures and 8 of its 21 rigs are byte-identical: the orbs, power sphere, transitions, trails, jackpots, big wins, numerals and the whole interface are the series' kit. Vortex's own are the symbols (95 rig pictures and 9 stills), the logo, the pay lines and 143 repainted same-named pictures (backdrop, board, plates, intro, anticipation, buy window, end card).

**Consistency.** The themed layer (sky, board, symbols, orbs, logo, Hold & Win) is tight: one blue neon world with violet and gold accents. The shared layers break it: the big-win marquee and the AMAZING/AWESOME words are warm Vegas art, the particle set includes square-holed coins and gold ingots from an Asian theme, and template parts with placeholder text ('[feature name/logo]') ship unused (inference: not seen in play).

**What to take from it.** (1) A series kit is a production strategy: Koala Games keeps the feature art (orbs, meter, trails, jackpots, big wins) identical across Voltage Blitz® titles and repaints only the symbols, logo, sky and board. For our own series, decide early which layers are shared and which carry the theme. (2) Value is light. Everything that pays glows and moves toward a counter (prizes fly to the orb, coins to the sphere, totals to the tally), which reads instantly; plain symbols stay quiet on a plain board. (3) Recolour through layers, not repaints: a greyscale lightning sequence over a soft colour ball gives five prize spheres; one burst recoloured four ways gives the jackpots. Ask an image model for the white layer and the colour layer separately. (4) Escalating win levels by added effect (lightning flick, then a lightning ring) give three win states per symbol from one rig, with no new symbol art. (5) Watch the seams: shared big-win and particle art in another palette, and template placeholders shipped in the build, are what make a series game look assembled. A generated package should be checked for the same.

## Colour, measured

The game's own art (provider interface left out): mid-tone, saturated, cool, medium contrast, strong highlights · brightness 54% · saturation 58% · contrast 52% · warm 16% / cool 79% · brighter towards: top (97), top-right (31), top-left (27)

Palette: #eff6fc light blue 16%, #3d5cf8 blue 14%, #3c96fa blue 8%, #aaebfb light cyan 7%, #0a0f83 dark blue 7%, #8a94f5 light blue 6%, #060412 black 4%, #0749e7 blue 3%

| Art component | Units | Brightness | Saturation | Contrast | Warm / cool | Leading colours |
| --- | --- | --- | --- | --- | --- | --- |
| Backgrounds and environment | 2 | 24% | 87% | 50% | 0% / 100% | #0d128d blue 38%, #122dc7 blue 26%, #1563ed blue 15% |
| Reel board | 5 | 53% | 61% | 56% | 12% / 87% | #3d5dfa blue 32%, #3f98fb blue 14%, #e6f6fc light cyan 8% |
| Symbols | 5 | 71% | 39% | 50% | 6% / 82% | #f2f6fd light blue 35%, #859af8 blue 14%, #cdadfa light purple 9% |
| Logo and title | 2 | 66% | 60% | 58% | 25% / 73% | #e7fdf9 light cyan 15%, #9bf7fa light cyan 14%, #398ebf blue 12% |
| Win celebrations and banners | 6 | 49% | 69% | 63% | 33% / 59% | #f4f1f9 light purple 14%, #ca17f7 purple 9%, #090976 dark blue 7% |
| Effects | 5 | 73% | 46% | 34% | 20% / 78% | #ebfbfc light cyan 28%, #a3fafc light cyan 25%, #d0972d orange 8% |
| Game interface | 9 | 26% | 66% | 44% | 24% / 74% | #04050c black 28%, #0c1489 dark blue 19%, #1133c5 blue 12% |
| Typography | 2 | 83% | 45% | 44% | 94% / 4% | #fefde4 light gold 35%, #fef69c light gold 34%, #faa109 orange 17% |
| Provider interface (shared) | 3 | 23% | 28% | 40% | 64% / 2% | #060503 black 55%, #362e20 brown 15%, #815c18 brown 6% |

## Backgrounds and environment

Full-screen scenes and the animated layers that sit on them.

### Animated horizon, rays and lightning over the backdrop

`base_game_backgrnd` · skeleton · 13 parts · largest 1921×398 · sheet `sheets/base_game_backgrnd.webp`

- **Role:** The background's moving layer in the base game: a horizon strip with a glowing rim, soft light rays that bloom and fade, and occasional lightning.
- **Subject:** A curved slice of dark ocean under a bright cyan horizon line, a fan of soft blue rays behind it, and a horizontal lightning stroke.
- **Style:** Painted light effects matched to the backdrop.
- **Rendering:** Soft blurred rays, a crisp horizon highlight and thin white-cyan lightning drawn as an 11-frame sequence.
- **Colour:** All blue: deep #091787, mid #4e62be and #124de1, bright #179cf8, pale #c4e7f9 at the glow.
- **Lighting:** The horizon is the light source; rays radiate up from it.
- **Ambience:** Slow and breathing: the sky pulses rather than flashes.
- **Materials:** Light, water and electricity.
- **Variants:** One loop.
- **Motion:** loop_background, 8.53 s: the rays fade in, turn slowly and fade out over the steady horizon; a lightning flicker crosses once (Lightining_2, 11 frames).
- **Construction:** Spine 4.1.24, 11 bones, 7 slots, 13 pictures: ocean strip 1921x398, a 870x870 ray fan (Shine) and the lightning frames.
- **Notes:** All 13 pictures exist only in Vortex; Rapid's rig of the same name is a different, larger rig (24 bones, 2 animations).
- **Skeleton (from the file):** Spine 4.1.24 · 11 bones · 7 slots · 56 region, 1 mesh · animations: loop_background (8.53 s)
- **Measured:** mid-tone, vivid, cool, medium contrast · brightness 34% · saturation 81% · contrast 57% · warm 0% / cool 100% · brighter towards: top (1)
- **Palette (measured):** #091787 dark blue 29%, #4e62be blue 23%, #124de1 blue 20%, #179cf8 blue 18%, #082fb7 blue 4%, #c4e7f9 light blue 4%

### Storm sky over the ocean (backdrop)

`backdrop` · atlas · 1 parts · largest 1920×1920 · sheet `sheets/backdrop.webp`

- **Role:** The game's backdrop behind the board in the base game and the Hold & Win (seen in every played screen).
- **Subject:** A night storm sky of billowing clouds lit violet and pink from inside, banks of cumulus at the sides, a thin vertical shaft of light down the centre and a curved glowing horizon over a dark ocean.
- **Style:** Painterly fantasy sky in a soft digital-matte manner, mirror-symmetric: the left half is mirrored to make the right.
- **Rendering:** Soft brushed clouds with crisp rims, fine diagonal light streaks, a sharp bright horizon line; no outlines.
- **Colour:** Almost all blue (hue 100% blue by measure): ultramarine #0e128e and #1329c5, cobalt #1361ec, violet #5132e3 and #8648f4 in the cloud rims, cyan #1ba9fc on the horizon.
- **Lighting:** Back-lit from the horizon at the centre and from inside the clouds; the strongest light is the central shaft and the horizon glow, framing the board.
- **Ambience:** Charged and dreamy, the calm of a storm at night just before the lightning; a high, cosmic place more than a real sea.
- **Materials:** Cloud, vapour, light and water.
- **Variants:** One picture for both modes; the Hold & Win keeps it and changes the board instead.
- **Motion:** Still; base_game_backgrnd lays animated rays, a horizon strip and lightning over it.
- **Construction:** A single 1920x1920 square picture, cropped by the screen; the symmetry halves the painting work (inference).
- **Notes:** Same name in Voltage Blitz® Rapid with other pixels: the series repaints its backdrop per game.
- **Measured:** dark, vivid, cool, medium contrast, hard-edged · brightness 22% · saturation 89% · contrast 48% · warm 0% / cool 100%
- **Palette (measured):** #0e128e blue 40%, #1329c5 blue 27%, #1361ec blue 15%, #5132e3 blue 7%, #1ba9fc blue 3%, #8648f4 purple 2%


## Reel board

The frame, the reel backing, dividers, win lines and what holds the symbols.

### Jackpot plates and jackpot spheres

`jackpot-plates` · atlas · 8 parts · largest 516×496 · sheet `sheets/jackpot-plates.webp`

- **Role:** The four jackpot meters above the board (GRAND, MAJOR, MINOR, MINI, each with its amount, seen in every screen) and four large jackpot spheres, which the paytable's JACKPOTS section shows.
- **Subject:** Rounded dark capsules with a neon rim in the jackpot's colour and the jackpot word above in bevelled colour lettering; electric spheres with the jackpot word across them.
- **Style:** Neon-sign plates and energy balls in the series' bold game-title type.
- **Rendering:** Dark glossy fills, bright coloured outlines with glow; the spheres soft and luminous with white lightning.
- **Colour:** One colour per jackpot: magenta-red #f755aa for GRAND, purple #c260f6 for MAJOR, green #0dea39 for MINOR, blue #2b7afa for MINI, on near-black #0b0249; white #f6f0f8 in the lightning.
- **Lighting:** Self-lit rims and words.
- **Ambience:** Casino-sign glamour inside the storm theme.
- **Materials:** Neon tube, dark glass, plasma.
- **Variants:** Four colourings of one plate design and of one sphere design.
- **Construction:** Eight whole pictures: four 400x224 plates (the amount is written by the client) and four 516x496 spheres.
- **Notes:** The four spheres are byte-identical in Voltage Blitz® Rapid; the four plates are repainted for Vortex. The paytable lists the jackpots as GRAND X1000, MAJOR X150, MINOR X50 and MINI X25 (as stated there).
- **Measured:** mid-tone, saturated, warm and cool mixed, high contrast, strong highlights · brightness 56% · saturation 60% · contrast 68% · warm 19% / cool 60% · brighter towards: top (4)
- **Palette (measured):** #f6f0f8 light purple 14%, #2b7afa blue 14%, #f195f2 light magenta 11%, #f755aa magenta 9%, #c260f6 purple 7%, #0b0249 dark blue 7%

### Power sphere above the logo, seven fill levels

`pp_ball_idle` · skeleton · 211 parts · largest 1251×1080 · sheet `sheets/pp_ball_idle.webp`

- **Role:** The sphere at the top centre above the logo: in play, coins fly up into it when prizes land, and its fill grows; by its seven levels, its name (pp) and the provider's listed 'Perceived Persistence' feature, it is the game's persistent meter (inference).
- **Subject:** A dark glass sphere ringed with blue electric fire, empty at level 1 and filling with tumbling gold coins up to level 7, where it is packed with coins and throws off lightning.
- **Style:** Glowing energy vessel with realistic coins.
- **Rendering:** Pre-rendered loops: each level is a 30-frame picture sequence (400 px at level 1 growing to 1251x1080 at level 7 with its lightning), plus a soft dark 'black hole' disc behind.
- **Colour:** Blue #3d5efb and #4198fb with cyan #63d9fb and white #e5f7fd in the fire ring; gold coins add the only warm hue (7% orange by measure).
- **Lighting:** The ring of fire lights the sphere's rim; coins catch a warm top light inside the dark glass.
- **Ambience:** A charging battery: anticipation that builds spin by spin.
- **Materials:** Glass, blue flame, electricity and gold coin.
- **Variants:** Seven levels, each larger and more crowded than the last.
- **Motion:** pp_ball_idle_level_01 to 07, about 1 s each (level 5 is 1.97 s): the fire ring flickers and the coins tumble inside; at level 7 lightning crackles out of the sphere.
- **Construction:** Spine 4.1.24, 10 bones, 8 slots, 211 region attachments, all whole frames swapped over time.
- **Notes:** Rig and all 211 pictures byte-identical in Voltage Blitz® Rapid: the meter is series art.
- **Skeleton (from the file):** Spine 4.1.24 · 10 bones · 8 slots · 211 region · animations: pp_ball_idle_level_01 (0.97 s), pp_ball_idle_level_02 (0.97 s), pp_ball_idle_level_03 (0.97 s), pp_ball_idle_level_04 (0.97 s), pp_ball_idle_level_05 (1.97 s), pp_ball_idle_level_06 (0.97 s), pp_ball_idle_level_07 (0.97 s)
- **Measured:** mid-tone, saturated, cool, medium contrast, glow or soft effect · brightness 56% · saturation 58% · contrast 56% · warm 13% / cool 87% · brighter towards: top (1)
- **Palette (measured):** #3d5efb blue 35%, #4198fb blue 15%, #63d9fb cyan 8%, #e5f7fd light cyan 8%, #838bf2 blue 7%, #a4e8fb light cyan 4%

### Coil lights under the reels

`reels_fill_lines` · skeleton · 4 parts · largest 414×74 · sheet `sheets/reels_fill_lines.webp`

- **Role:** Three glowing coil strips along the bottom edge of the board, one per reel; in the played screens one lights under a reel (inference: they mark reels in the feature build-up).
- **Subject:** Ribbed cyan light strips like lit heating coils, with a small solid glowing bar.
- **Style:** Sci-fi neon detail.
- **Rendering:** Bright additive cyan with a soft glow; the ribs are a fine repeated pattern.
- **Colour:** Pure cyan: #1cf0f9 78%, #37e1f8 and #02cacf.
- **Lighting:** Emissive.
- **Ambience:** Powering up.
- **Materials:** Neon coil.
- **Variants:** fill_static_1 to 3 and fill_static_off: one, two or three reels lit.
- **Motion:** fill_1_show to fill_3_show (0.33 s): a strip grows from a dim dot to full length and brightness.
- **Construction:** Spine 4.1.24, 8 bones, 4 slots, 4 pictures (three 414x74 glows as frame steps and one 237x92 coil).
- **Notes:** Three pictures repainted from Rapid's and one (coil_lit_add) only in Vortex.
- **Skeleton (from the file):** Spine 4.1.24 · 8 bones · 4 slots · 4 region · animations: fill_1_show (0.33 s), fill_2_show (0.33 s), fill_3_show (0.33 s), fill_static_1 (0 s), fill_static_2 (0 s), fill_static_3 (0 s), fill_static_off (0 s)
- **Measured:** bright, vivid, cool, low contrast, glow or soft effect · brightness 76% · saturation 87% · contrast 18% · warm 0% / cool 100%
- **Palette (measured):** #1cf0f9 cyan 78%, #37e1f8 cyan 19%, #02cacf cyan 3%

### Reel board: frames and cell grids

`reel-frames` · atlas · 6 parts · largest 1306×1008 · sheet `sheets/reel-frames.webp`

- **Role:** The 3x3 board: its frame and reel backing in the base game, the cell grid and frame of the Hold & Win, and two board pictures used on the intro and feature cards.
- **Subject:** Thin neon frames with short rails at the corners; a base backing of three dark reels split by lavender dividers; a grid of nine deep-blue cells with a brighter middle column; small board illustrations with orbs and prizes (feature_reel with 5x, 15x, 20x prizes, jackpots_reel with GRAND, MAJOR, MINOR and 7777x).
- **Style:** Clean sci-fi neon panels: rectangles with glowing edges, very little ornament.
- **Rendering:** Flat dark fills, soft inner gradients and glowing cyan-blue edges; no texture.
- **Colour:** Near-black navy #010246 and #060b88, blue #0c16be and #0a53f5, cyan #0dabf9 on the edges, lavender #c4b9f9 and #ede3fa on the dividers and highlights.
- **Lighting:** Edges are emissive; a faint glow rises from the bottom of each reel.
- **Ambience:** Cool and technical, a lit display rather than furniture.
- **Materials:** Glass and neon tube, dark screen.
- **Variants:** Base frame and backing against the Hold & Win frame (brighter cyan) and cell grid: one design recoloured and re-divided per mode.
- **Construction:** Six whole pictures (977 to 1306 px wide); the frame is drawn as a separate layer over the backing.
- **Notes:** Two (the card boards with orbs) are byte-identical in Voltage Blitz® Rapid; the four board pictures have Vortex's own pixels. The board is deliberately plain so the orbs and gems carry the colour.
- **Measured:** mid-tone, vivid, cool, medium contrast · brightness 28% · saturation 82% · contrast 56% · warm 4% / cool 94% · brighter towards: top (2), bottom (1)
- **Palette (measured):** #010246 dark blue 22%, #060b88 dark blue 21%, #0c16be blue 9%, #0a53f5 blue 9%, #c4b9f9 light blue 6%, #448df5 blue 6%

### Win lines

`winlines_static` · skeleton · 2 parts · largest 1040×619 · sheet `sheets/winlines_static.webp`

- **Role:** The five pay lines drawn across the 3x3 board on a line win (seen on a winning spin of the trial capture: the three rows and the two diagonals lit together over nine blue gems).
- **Subject:** A thin bright cyan line with small glowing caps, straight or bent into a V across the board.
- **Style:** Neon light line.
- **Rendering:** Sharp white-cyan core with a soft blue bloom.
- **Colour:** Cyan #87ebfb and #27b9f8 core, deep blue #0125fe and #067cfb bloom.
- **Lighting:** Emissive.
- **Ambience:** Clean and electric.
- **Materials:** Light.
- **Variants:** Five poses (winline_1_1, 1_3, 2_2, 3_1, 3_3): straight on rows 1, 2 and 3, and the two diagonals.
- **Motion:** Static poses (0 s), switched on and off by the game; the lightning that runs along a line is in the symbol rig (winline_level_1 and 2).
- **Construction:** Spine 4.1.24, 4 bones, 2 slots, 2 pictures: a straight line 1040x187 and a bent line 1040x619, posed by the bones.
- **Notes:** The rig file is byte-identical in Voltage Blitz® Rapid, but both pictures have other pixels: same lines, repainted.
- **Skeleton (from the file):** Spine 4.1.24 · 4 bones · 2 slots · 2 region · animations: winline_1_1 (0 s), winline_1_3 (0 s), winline_2_2 (0 s), winline_3_1 (0 s), winline_3_3 (0 s)
- **Measured:** mid-tone, vivid, cool, medium contrast, glow or soft effect · brightness 53% · saturation 78% · contrast 32% · warm 0% / cool 100%
- **Palette (measured):** #87ebfb light cyan 33%, #0125fe blue 30%, #27b9f8 cyan 23%, #067cfb blue 14%


## Symbols

Every reel symbol: its still picture and its animated skeleton.

### Symbol stills: wild, bells, bars and six gems

`symbol-stills` · atlas · 9 parts · largest 388×296 · sheet `sheets/symbol-stills.webp`

- **Role:** The resting reel pictures of the nine paying symbols (seen still on the reels in the base game, and on the paytable: at bet €2.00 three wilds pay €100.00, bells €60.00, bars €40.00, amber and green €16.00, pink, purple and teal €8.00, blue €2.00, as the paytable states). The wild 'Substitutes for all symbols except VOLTAGE PRIZE and VOLTAGE ORB symbols'.
- **Subject:** The 777 WILD on its drum (388x296), the bell pair, the gold bars and six gems, each on a transparent 318x216 tile.
- **Style:** The same glossy casual-game props as the animated rig, flattened into one picture each.
- **Rendering:** Painted 3D-look renders with the glow and the coloured shadow puddle baked in.
- **Colour:** Blue #0c7af8, gold #f5be0f, orange #e56a0a, magenta #f20991, purple #8e14ed: one strong hue per symbol on a clear ground.
- **Lighting:** Top light, coloured rim glow and a soft coloured puddle under each gem.
- **Ambience:** Bright jewel-box reels.
- **Materials:** Crystal, polished gold, pink lacquer, white drum.
- **Variants:** One still per symbol; the gems are the six colours of one cut family (amber and green are long clusters, pink, purple, teal and blue single stones).
- **Construction:** Nine whole pictures, no parts; the tiles leave room around the object for the baked glow.
- **Notes:** All nine stills exist only in Vortex (none in Voltage Blitz® Rapid).
- **Measured:** mid-tone, vivid, warm and cool mixed, high contrast · brightness 53% · saturation 80% · contrast 70% · warm 46% / cool 44% · brighter towards: top (3), bottom (1)
- **Palette (measured):** #0c7af8 blue 12%, #f5be0f gold 11%, #e56a0a orange 7%, #f20991 magenta 6%, #f7f3f3 light red 5%, #8e14ed purple 5%

### Wild, bells, gold bars and six gems (animated symbol rig)

`symbols_a_b_c` · skeleton · 95 parts · largest 332×226 · sheet `sheets/symbols_a_b_c.webp`

- **Role:** The paying reel symbols in their animated form: one rig holds the 777 WILD, the bell pair, the gold bars and the six gems (amber, green, pink, purple, teal, blue), plus the two win-line lightning effects that play on them.
- **Subject:** A stacked triple 7 in hot pink with a gold rim standing on a white reel drum lettered WILD; two gold bells with blue mouths; two stacked gold ingots, the top one cut with a blue lightning bolt; six faceted crystal gems, each its own colour.
- **Style:** Classic fruit-machine icons (7s, bells, bars) restyled as glossy casual-game props, set beside realistic cut crystals; chunky, rounded and toy-like.
- **Rendering:** Smooth painted 3D-look renders with hard silhouettes and no outlines; bright specular streaks on metal and facets, soft coloured glows and a soft coloured shadow puddle under each gem.
- **Colour:** Each gem owns one hue (amber, green, magenta-pink, purple, teal, blue); the wild is magenta with gold; bells and bars are gold. Measured over the rig's parts the blue glows dominate (#779fea 42%, #e8f8fb, #067bfb), with orange and magenta as accents.
- **Lighting:** Top light with a strong rim and inner glow on every gem; the shadow puddle under each gem is its own colour, not black. Win levels add cyan-white electric light around the symbol.
- **Ambience:** Bright, clean and electric: jewels and lucky charms in a neon storm, more arcade than casino.
- **Materials:** Faceted translucent crystal, polished gold (bells, bars, the 7s' rims), glossy candy-pink lacquer on the 7s, pearly white drum, blue enamel inside the bells.
- **Variants:** Every symbol has three win animations (win, win_level_1, win_level_2); the wild also has idle and landing. Level 1 adds a small lightning flick, level 2 a lightning ring that circles the symbol and scatters sparks (seen on the motion sheet). What selects the level was not seen in play.
- **Motion:** Gems pulse, tilt and swell for 2 s with their shadow puddle breathing; bells swing on their own bones; bars rock. The wild's win collapses the 7s into a spinning WILD drum (letters W, I, L, D with blurred copies) that settles and then springs the 7s back larger. winline_level_1 (0.9 s) and winline_level_2 (1.97 s) are lightning frame sequences (14 and 30 frames).
- **Construction:** One Spine 4.1.24 rig of 82 bones and 66 slots, 62 meshes and 46 regions over 95 pictures: per gem a gem picture, a glow, a shadow puddle and sparkles; the bell pair as two bells and two clappers; the bars as two ingots; the wild as three separate 7s, a drum, a reel edge and letter pictures with motion-blurred twins.
- **Notes:** All 95 pictures and the rig itself exist only in Vortex: Voltage Blitz® Rapid ships no symbols_a_b_c (compared byte for byte). The symbol set is where the two games differ most.
- **Skeleton (from the file):** Spine 4.1.24 · 82 bones · 66 slots · 62 mesh, 46 region · animations: a3_wild_idle (1 s), a3_wild_landing (1 s), a3_wild_win (2 s), a3_wild_win_level_1 (2 s), a3_wild_win_level_2 (2 s), b1_bell_win (2 s), b1_bell_win_level_1 (2 s), b1_bell_win_level_2 (2 s), b2_bars_win (2 s), b2_bars_win_level_1 (2 s), b2_bars_win_level_2 (2 s), c1_gem_amber_win (2 s), c1_gem_amber_win_level_1 (2 s), c1_gem_amber_win_level_2 (2 s), c2_gem_green_win (2 s), c2_gem_green_win_level_1 (2 s), c2_gem_green_win_level_2 (2 s), c3_gem_pink_win (2 s), c3_gem_pink_win_level_1 (2 s), c3_gem_pink_win_level_2 (2 s), c4_gem_purple_win (2 s), c4_gem_purple_win_level_1 (2 s), c4_gem_purple_win_level_2 (2 s), c5_gem_teal_win (2 s), c5_gem_teal_win_level_1 (2 s), c5_gem_teal_win_level_2 (2 s), c6_gem_blue_win (2 s), c6_gem_blue_win_level_1 (2 s), c6_gem_blue_win_level_2 (2.07 s), winline_level_1 (0.9 s), winline_level_2 (1.97 s)
- **Measured:** mid-tone, saturated, cool, medium contrast, glow or soft effect · brightness 59% · saturation 59% · contrast 46% · warm 20% / cool 74% · brighter towards: top (7), bottom (3), top-left (2)
- **Palette (measured):** #779fea blue 42%, #e8f8fb light cyan 9%, #067bfb blue 6%

### Orb stills: Voltage Orb and Voltage Prize spheres

`orb-stills` · atlas · 7 parts · largest 574×574 · sheet `sheets/orb-stills.webp`

- **Role:** Resting pictures of the feature symbols: the violet plasma globe (the collecting orb, a1) and the electric prize spheres (a2) plain and labelled GRAND, MAJOR, MINOR and MINI, plus an empty dark sphere (by its name and look, an empty cell's ball; inference).
- **Subject:** A glass plasma globe full of violet lightning filaments; fuzzy electric spheres of crackling white lightning tinted pink, purple, blue and green, with the jackpot word across the middle; a plain dark-blue glass ball.
- **Style:** Glowing energy spheres with bold game-title lettering; soft and luminous rather than solid.
- **Rendering:** Painted light effects: soft additive-looking glows, fine white lightning strokes, the words as extruded bevelled type with a coloured outline.
- **Colour:** Pale lavender-white cores (#aebcf9, #efedf9) with blue #518dfb; the jackpots carry their own colour, magenta #ee6cac for GRAND, purple #d027f7 for MAJOR, green #78da6e for MINOR, blue for MINI.
- **Lighting:** Self-lit: each sphere is a light source, brightest at the core, with a soft halo.
- **Ambience:** Charged and crackling, the electric heart of the theme.
- **Materials:** Plasma, glass and lightning.
- **Variants:** Plain prize sphere and four jackpot-coloured versions of one design; the empty ball is a dark unlit version.
- **Construction:** Seven whole pictures, 458 to 574 px across.
- **Notes:** Six of the seven are byte-identical in Voltage Blitz® Rapid; only the empty ball differs. The orb symbols are the series' shared art.
- **Measured:** bright, saturated, cool, high contrast, strong highlights · brightness 63% · saturation 49% · contrast 63% · warm 13% / cool 73% · brighter towards: top-left (1)
- **Palette (measured):** #aebcf9 light blue 19%, #efedf9 light blue 18%, #518dfb blue 14%, #ee6cac magenta 7%, #d027f7 purple 6%, #78da6e green 5%

### Voltage Orb (violet plasma globe), animated

`a1_plasma_ball` · skeleton · 118 parts · largest 574×574 · sheet `sheets/a1_plasma_ball.webp`

- **Role:** The VOLTAGE ORB, the collecting symbol: the paytable says it 'Lands only on reel 2'. In the played session the prizes on reels 1 and 3 fly into it and its value grows (24.00, 30.00, 36.00, 40.80 in the Hold & Win). The '0' in the drawn frame is the rig's value slot, which the game fills with the amount.
- **Subject:** A glass globe of swirling violet and cyan plasma, its rim crackling with lightning, with a bevelled gold number in the centre.
- **Style:** Toy plasma-lamp object rendered as a glowing game token.
- **Rendering:** Pre-rendered frame animation: the globe is a 574 px picture sequence (idle 15 frames, collection 30, win 52, final blast 19), drawn soft with additive glows; the number is a separate bevelled gold glyph.
- **Colour:** Pale lavender core (#ecedfd, #c8bbfb) ringed in violet #d029f8 and #d573fa, with cyan-blue #2e96fb lightning.
- **Lighting:** Self-lit from the centre; a violet halo, a white highlight ring (highlight_plzm_ball) and a brighter flare at each landing.
- **Ambience:** The charged core of the game, alive at rest.
- **Materials:** Glass, plasma and electricity; a glossy gold numeral.
- **Variants:** Five animations: idle (2 s), landing, win, collection and collection_jackpot (1 s each).
- **Motion:** Idle: the plasma swirls inside a steady globe. Landing: the globe flares white, a lightning ring snaps around it and it settles. Collection: it swells, crackles and returns. Collection_jackpot: a violet star-shaped blast bursts out, rings of sparks open and the globe reappears smaller.
- **Construction:** Spine 4.1.24, 8 bones, 6 slots, 118 region attachments, all whole frame pictures swapped over time, with additive blending: the motion is baked into image sequences rather than built from parts.
- **Notes:** The rig and all 118 pictures are byte-identical in Voltage Blitz® Rapid: the orb is shared series art. Of its pictures, 49 are also named by the Hold & Win start card and 52 by the prize rig.
- **Skeleton (from the file):** Spine 4.1.24 · 8 bones · 6 slots · 118 region · animations: a1_plasma_ball_collection (1 s), a1_plasma_ball_collection_jackpot (1 s), a1_plasma_ball_idle (2 s), a1_plasma_ball_landing (1 s), a1_plasma_ball_win (2 s)
- **Measured:** bright, saturated, cool, medium contrast, strong highlights · brightness 68% · saturation 43% · contrast 60% · warm 9% / cool 82% · brighter towards: top (3), top-left (2), left (1)
- **Palette (measured):** #ecedfd light blue 27%, #c8bbfb light blue 23%, #d029f8 purple 18%, #909efa light blue 8%, #d573fa purple 8%, #2e96fb blue 6%

### Voltage Prize (electric sphere), animated, with jackpot versions

`a2_lightning_ball` · skeleton · 109 parts · largest 672×673 · sheet `sheets/a2_lightning_ball.webp`

- **Role:** The VOLTAGE PRIZE symbol: the paytable says it 'Lands on reels 1 and 3 only' and may carry the GRAND, MAJOR, MINOR or MINI jackpot; in play it carried cash values (2.00, 4.00, 6.00, 10.00, 14.00) and was collected by the orb.
- **Subject:** A ball of tangled white lightning with a soft coloured core and the value or jackpot word across it.
- **Style:** Energy-ball token with game-title lettering.
- **Rendering:** One greyscale lightning-ball frame sequence (idle_base, 30 frames; landing 30; collection 40) laid over a soft blurred colour ball, so one animation is recoloured by the ball underneath; additive glows.
- **Colour:** White lightning (#f5fbfe 46%) over lavender #a296fb and blue #5585fb; the jackpot versions swap the colour ball for magenta (grand), purple (major), green (minor) or blue (mini), and their words are white with a matching outline.
- **Lighting:** Self-lit; the core glows through the white filaments.
- **Ambience:** Crackling and bright, a little dangerous.
- **Materials:** Lightning, plasma glow, bevelled lettering.
- **Variants:** Five colourings of one ball (plain and four jackpots), each with idle, landing, win and collection: 20 animations.
- **Motion:** Landing (0.97 s): an electric ring snaps round the ball and the word pops larger, then settles. Win (2 s): the ball pulses brighter. Collection (1 to 1.33 s): the ball flares white, two cyan spikes shoot out sideways and it shrinks to a spark, ready to fly to the orb.
- **Construction:** Spine 4.1.24, 27 bones, 23 slots, 287 region attachments over 109 pictures of its own: three grey frame sequences, five soft colour balls (495 px) and four jackpot words (348x108). Recolouring by an underlay is what lets one sequence serve five symbols.
- **Notes:** Rig and pictures byte-identical in Voltage Blitz® Rapid: shared series art.
- **Skeleton (from the file):** Spine 4.1.24 · 27 bones · 23 slots · 287 region · animations: a2_ball_collection (1.33 s), a2_ball_grand_collection (1 s), a2_ball_grand_idle (2 s), a2_ball_grand_landing (0.97 s), a2_ball_grand_win (2 s), a2_ball_idle (2 s), a2_ball_landing (0.97 s), a2_ball_major_collection (1 s), a2_ball_major_idle (2 s), a2_ball_major_landing (0.97 s), a2_ball_major_win (2 s), a2_ball_mini_collection (1 s), a2_ball_mini_idle (2 s), a2_ball_mini_landing (0.97 s), a2_ball_mini_win (2 s), a2_ball_minor_collection (1 s), a2_ball_minor_idle (2 s), a2_ball_minor_landing (0.97 s), a2_ball_minor_win (2 s), a2_ball_win (2 s)
- **Measured:** bright, saturated, cool, medium contrast, glow or soft effect, strong highlights · brightness 76% · saturation 33% · contrast 41% · warm 2% / cool 84%
- **Palette (measured):** #f5fbfe light blue 46%, #a296fb light blue 16%, #5585fb blue 14%, #afe6fb light cyan 7%, #095dfa blue 2%


## Logo and title

The game's own wordmark.

### Logo still with lightning

`logo-still` · atlas · 1 parts · largest 216×108 · sheet `sheets/logo-still.webp`

- **Role:** A flat copy of the game logo (by its name, for the landscape layout where no rig is drawn; not placed in the played session).
- **Subject:** VOLTAGE BLITZ® above VORTEX in gold with a cyan swirl O, wrapped in blue lightning.
- **Style:** The same logo as the rig.
- **Rendering:** One flattened picture with glow and lightning baked in.
- **Colour:** Gold-brown #a56512 and pale gold #f5e872, cyan #32d5f6 and #d3faf5, blue #187feb.
- **Lighting:** Top-lit gold, cyan underglow.
- **Ambience:** Branded and charged.
- **Materials:** Gold, enamel, lightning.
- **Variants:** One.
- **Construction:** A single 216x108 picture: much smaller than the rig's parts.
- **Notes:** Only in Vortex.
- **Measured:** mid-tone, vivid, warm and cool mixed, high contrast, strong highlights · brightness 60% · saturation 65% · contrast 74% · warm 37% / cool 60%
- **Palette (measured):** #a56512 brown 12%, #32d5f6 cyan 11%, #d3faf5 light cyan 11%, #187feb blue 9%, #f5e872 gold 5%, #8ee7f3 light cyan 4%

### Logo: VOLTAGE BLITZ® VORTEX, animated

`voltageblitz_vortex_logo` · skeleton · 19 parts · largest 333×152 · sheet `sheets/voltageblitz_vortex_logo.webp`

- **Role:** The game title above the board (seen at the top centre in every screen).
- **Subject:** A small blue banner reading VOLTAGE ⚡ BLITZ ® above a large word VORTEX in chunky gold letters, its O a glowing cyan eye-shaped swirl.
- **Style:** Bold casual-game logo: extruded, slightly italic slab letters with cracks, a series badge on top.
- **Rendering:** Polished 3D-look gold faces with dark-gold bevels and a cyan underside extrusion; soft cyan and violet outer glow.
- **Colour:** Cyan whites #e7fdfa and #9bf8fb, blue #398fbf and #44ccf2, gold-brown #a25d0f with pale gold #f8f7a6 on the faces, a touch of violet #8c12fd in the glow.
- **Lighting:** Top-lit gold with a cyan underlight, the O glowing from inside.
- **Ambience:** Energetic and branded.
- **Materials:** Polished gold, blue enamel, light.
- **Variants:** loop_landscape and loop_portrait share one artwork.
- **Motion:** 6.33 s loop: lightning crackles around the letters (left 5 frames, right 6 frames), a light sweep runs across VORTEX (title_sweep, 4 frames) and a gold sparkle twinkles.
- **Construction:** Spine 4.1.24, 11 bones, 14 slots, 19 pictures: the VORTEX word 325x129, the VOLTAGE BLITZ badge 226x40, a static lightning layer and the sweep and lightning frames.
- **Notes:** Its 19 pictures exist only in Vortex. Rapid ships a rig with the same name but its own logo parts: the series reuses the logo rig's name and slot layout (inference). The shipped file's source path names another project folder for the logo animation (project name only).
- **Skeleton (from the file):** Spine 4.1.24 · 11 bones · 14 slots · 36 region · animations: loop_landscape (6.33 s), loop_portrait (6.33 s)
- **Measured:** bright, saturated, cool, medium contrast, strong highlights · brightness 67% · saturation 59% · contrast 54% · warm 22% / cool 76% · brighter towards: bottom-left (1)
- **Palette (measured):** #e7fdfa light cyan 16%, #9bf8fb light cyan 16%, #398fbf blue 14%, #44ccf2 cyan 12%, #a25d0f brown 8%, #0be8fb cyan 3%


## Win celebrations and banners

Big-win tiers, feature intro and outro banners, prize bursts.

### HOLD & WIN FEATURE! card

`dl_01_hold_and_win_start` · skeleton · 75 parts · largest 1159×794 · sheet `sheets/dl_01_hold_and_win_start.webp`

- **Role:** The card that opens the Hold & Win (seen in play after the trigger): title, a board with the orb in the middle reel and prizes around it, and PRESS ANYWHERE TO CONTINUE.
- **Subject:** Bevelled cyan-violet title over a small 3x3 board of deep-blue cells whose middle column glows, the violet orb at the centre and prize spheres (7x, 15x, 10x) around it, with a burst of rays behind.
- **Style:** Explainer card in the game's own art.
- **Rendering:** Composited from the board, orb and prize pictures; multiplier numbers as pre-rendered counting frames.
- **Colour:** Lavender #c8b9fb and #ece9fd, violet #d029f9 and #d774f8 from the orb, navy #06087c and blue #090fbd in the cells.
- **Lighting:** The orb lights the board; rays glow behind.
- **Ambience:** Anticipation: the feature is about to pay.
- **Materials:** Neon cells, plasma, light.
- **Motion:** intro (1 s): the title grows, then the board pops in; loop (7.67 s): prizes appear around the orb, fly into it and its total counts up (27x, 32x, 87x … 1,032x as pictures), a GRAND sphere joins and is absorbed; hide (0.33 s): the card shrinks away.
- **Construction:** Spine 4.1.24, 99 bones, 89 slots, 492 regions and 8 clipping masks over 75 own pictures, including total_count sequences (20 and 16 frames) where each counting number is a separate picture.
- **Notes:** 70 of 75 pictures byte-identical in Voltage Blitz® Rapid; the title, the board and the 'press' line are repainted.
- **Skeleton (from the file):** Spine 4.1.24 · 99 bones · 89 slots · 492 region, 8 clipping · animations: hide (0.33 s), intro (1 s), loop (7.67 s)
- **Measured:** mid-tone, saturated, cool, high contrast, strong highlights · brightness 58% · saturation 54% · contrast 61% · warm 11% / cool 80% · brighter towards: top (28), top-left (1)
- **Palette (measured):** #c8b9fb light blue 20%, #ece9fd light blue 18%, #d029f9 purple 16%, #06087c dark blue 9%, #909ffa light blue 8%, #d774f8 purple 7%

### BIG WIN, MEGA WIN, ULTRA WIN banners

`big_win` · skeleton · 51 parts · largest 1081×813 · sheet `sheets/big_win.webp`

- **Role:** The big-win presentation in three tiers, which can chain (big, big to mega, big to mega to ultra). Not reached in the played session.
- **Subject:** Marquee words built of letters studded with round light bulbs, standing on a diamond-shaped neon sign with a bulb border, over a capsule plate for the amount: BIG in blue, MEGA in purple-magenta, ULTRA in red-orange with a crown, WIN in glowing gold on each.
- **Style:** Las Vegas marquee sign as a casual-game banner: chunky extruded letters, stars, fireworks and rays.
- **Rendering:** Glossy 3D-look extruded letters with painted bulbs; additive light rays, flares and fireworks; letter shadows as separate pictures.
- **Colour:** Each tier its own hue against near-black #0d010f: blue #054ef8 and #3583f8 for BIG, purple #c908f6 for MEGA, red #f93805 and #a50507 with orange #fb950b for ULTRA; cream #fcfaea for the bulbs and the gold WIN.
- **Lighting:** Every bulb is a light; a hot flare bursts behind the plate; rays fan out behind the sign.
- **Ambience:** Loud casino jackpot fanfare; it does not use the storm theme at all.
- **Materials:** Painted metal letters, light bulbs, neon tube, fireworks.
- **Variants:** Three tiers recoloured on one construction (sign base, plate, light rays and bulb rows each exist per tier); six animations for the tier chains.
- **Motion:** big_win_play 3.57 s: the letters drop in one by one and bounce, the sign and plate appear and the plate flares; mega_win_play 3.67 s starts from a spinning star; ultra_win_play 7.83 s adds the crown and fireworks; the chained versions (6.63, 11.27 and 13.3 s) morph one tier into the next through a burst of light.
- **Construction:** Spine 4.1.24, 162 bones, 164 slots, 93 meshes and 71 regions over 51 pictures, additive glows; every letter is its own picture so each can animate; the amount slot (big_val) is empty and written by the client. Fireworks are 4-frame sequences.
- **Notes:** The rig and all 51 pictures are byte-identical in Voltage Blitz® Rapid, and the file's source path names a generic big-win combination folder (project folder name only): shared big-win art, not made for this theme (inference).
- **Skeleton (from the file):** Spine 4.1.24 · 162 bones · 164 slots · 71 region, 93 mesh · animations: big_mega_ultra_win_play (13.3 s), big_mega_win_play (6.63 s), big_win_play (3.57 s), mega_ultra_win_play (11.27 s), mega_win_play (3.67 s), ultra_win_play (7.83 s)
- **Measured:** mid-tone, vivid, warm and cool mixed, high contrast · brightness 36% · saturation 82% · contrast 62% · warm 46% / cool 45% · brighter towards: top-right (12), bottom (3)
- **Palette (measured):** #0d010f black 15%, #f93805 red 9%, #c908f6 purple 8%, #054ef8 blue 8%, #fcfaea light gold 7%, #fb950b orange 7%

### AMAZING, AWESOME, INCREDIBLE win words

`big-win-words` · atlas · 12 parts · largest 1653×406 · sheet `sheets/big-win-words.webp`

- **Role:** A second set of win words with shine overlays, rays and a burst (by their names, a win-message layer; not reached in play).
- **Subject:** AMAZING, AWESOME and INCREDIBLE in fiery orange-gold capitals with a dark red edge, small shine-overlay copies, a red ray wheel, a white burst, a flare and a large red-rimmed gold zero.
- **Style:** Hot metallic arcade lettering, unlike the game's cool neon type.
- **Rendering:** Gradient-filled bevelled letters, additive flares.
- **Colour:** Warm only (warm 99.8% by measure): orange #e47c12, dark red #620302 and #aa1207, pale gold #fbf1af, gold #f1c02b, red #e21a04.
- **Lighting:** Self-lit flares behind the words.
- **Ambience:** Fiery and celebratory.
- **Materials:** Molten gold and fire.
- **Variants:** Three words, each with a full-size (1653x406) and a small shine version.
- **Construction:** Twelve whole pictures; the three words come in the English language pack (_en), the rest in the shared pack.
- **Notes:** All byte-identical in Voltage Blitz® Rapid: shared platform art in a warm palette that sits outside this game's blue look.
- **Measured:** mid-tone, vivid, warm, high contrast, strong highlights · brightness 49% · saturation 81% · contrast 78% · warm 100% / cool 0% · brighter towards: top (5), bottom (1)
- **Palette (measured):** #e47c12 orange 22%, #620302 dark red 16%, #aa1207 red 14%, #fbf1af light gold 12%, #f1c02b gold 10%, #e21a04 red 9%

### Hold & Win end card (amount with coin burst)

`dl_02_hold_and_win_complete` · skeleton · 65 parts · largest 875×875 · sheet `sheets/dl_02_hold_and_win_complete.webp`

- **Role:** The card after the Hold & Win (seen in play: 'TOTAL WIN €66.00' with a coin burst and PRESS ANYWHERE TO CONTINUE). The rig's own title picture reads YOU WON; the card in play read TOTAL WIN, so the client may write its own title there (inference).
- **Subject:** A wide glowing capsule for the amount under a bevelled title, rays behind and a burst of gold coins.
- **Style:** Celebration card in the game's neon look.
- **Rendering:** Additive blue rays, a glossy capsule, lightning frames at the close; coins as spinning-coin pictures on many bones.
- **Colour:** Blues: navy #090450, #1644f4, #1f3b9d, light #82bcf7, cyan #24c3fb.
- **Lighting:** A blue star of light behind the capsule.
- **Ambience:** Satisfying payout.
- **Materials:** Neon, light, gold coin.
- **Motion:** intro_complete (2 s): a coin explosion from the centre spreads and falls as the card grows; loop_complete (2 s): rays pulse; hide_complete (1.1 s): the card collapses into two lightning arcs (Outro_FX, 19 frames).
- **Construction:** Spine 4.1.24, 132 bones, 118 slots, 3,309 region attachments over 65 own pictures (31 coin pictures are listed under the jackpot rig, which also names them); popup_value is the amount slot.
- **Notes:** 46 pictures repainted from Rapid's, 19 only in Vortex.
- **Skeleton (from the file):** Spine 4.1.24 · 132 bones · 118 slots · 3309 region · animations: hide_complete (1.1 s), intro_complete (2 s), loop_complete (2 s)
- **Measured:** dark, vivid, cool, medium contrast · brightness 26% · saturation 86% · contrast 48% · warm 0% / cool 100% · brighter towards: left (2), top-left (2), top (2)
- **Palette (measured):** #090450 dark blue 33%, #1644f4 blue 22%, #1f3b9d blue 13%, #82bcf7 blue 10%, #071eb1 blue 6%, #4a74ed blue 6%

### Jackpot win: GRAND, MAJOR, MINOR, MINI with coin burst

`jackpot_dialogs` · skeleton · 108 parts · largest 1116×349 · sheet `sheets/jackpot_dialogs.webp`

- **Role:** The jackpot presentation when a jackpot prize is collected (by the names; no jackpot came in play).
- **Subject:** The jackpot word in bold white capitals outlined in its colour, a star-shaped burst with spikes and rings in that colour, lightning flicks, and a fountain of spinning gold coins.
- **Style:** Punchy casual-game burst graphics: hard-edged spikes and rings around bevelled lettering.
- **Rendering:** Flat-coloured spikes and rings with an additive glow, pre-rendered 3D gold coins (a 30-frame spinning coin), bevelled lettering.
- **Colour:** One colour per jackpot: red #f10314 for GRAND, purple #b206ee for MAJOR, green #39ed06 for MINOR, blue #044bf3 for MINI, all with white #fcfbfc; gold-brown coins #744202, #bb7d05, #fcf006.
- **Lighting:** Self-lit bursts; coins lit warm from the top-left.
- **Ambience:** Explosive payout moment.
- **Materials:** Light, energy and gold coin.
- **Variants:** Four jackpots, three levels each (grand_01 to 03 and so on) and left and right bursts: 36 animations from one design recoloured four ways.
- **Motion:** grand_01 (3.33 s): the word pops in, coins spray up and fall past it and the word dissolves into the coins (seen on the motion sheet); burst animations (0.47 s): a star flash, spikes shoot out, a ring expands and fades.
- **Construction:** Spine 4.1.24, 402 bones, 361 slots, 3,825 region attachments (each coin is a sequence on its own bone) over 108 pictures; the burst parts are the same shapes as final_blast_effect's, recoloured per jackpot.
- **Notes:** Rig and pictures byte-identical in Voltage Blitz® Rapid. The four jackpot colours match the plates above the board.
- **Skeleton (from the file):** Spine 4.1.24 · 402 bones · 361 slots · 3825 region, 4 mesh · animations: grand_01 (3.33 s), grand_02 (3.33 s), grand_03 (3.33 s), grand_burst_01_left (0.47 s), grand_burst_01_right (0.47 s), grand_burst_02_left (0.47 s), grand_burst_02_right (0.47 s), grand_burst_03_left (0.47 s), grand_burst_03_right (0.47 s), major_01 (3.33 s), major_02 (3.33 s), major_03 (3.33 s), major_burst_01_left (0.47 s), major_burst_01_right (0.47 s), major_burst_02_left (0.47 s), major_burst_02_right (0.47 s), major_burst_03_left (0.47 s), major_burst_03_right (0.47 s), mini_01 (3.33 s), mini_02 (3.33 s), mini_03 (3.33 s), mini_burst_01_left (0.47 s), mini_burst_01_right (0.47 s), mini_burst_02_left (0.47 s), mini_burst_02_right (0.47 s), mini_burst_03_left (0.47 s), mini_burst_03_right (0.47 s), minor_01 (3.33 s), minor_02 (3.33 s), minor_03 (3.33 s), minor_burst_01_left (0.47 s), minor_burst_01_right (0.47 s), minor_burst_02_left (0.47 s), minor_burst_02_right (0.47 s), minor_burst_03_left (0.47 s), minor_burst_03_right (0.47 s)
- **Measured:** mid-tone, vivid, warm and cool mixed, high contrast, strong highlights · brightness 57% · saturation 72% · contrast 68% · warm 52% / cool 38% · brighter towards: top-left (10), bottom-right (7), top (5)
- **Palette (measured):** #fcfbfc light magenta 22%, #744202 brown 12%, #bb7d05 brown 10%, #b206ee purple 8%, #fcf006 gold 7%, #f10314 red 7%

### TOTAL WIN panel

`win_tally_panel` · skeleton · 3 parts · largest 505×177 · sheet `sheets/win_tally_panel.webp`

- **Role:** The panel that drops above the board at the end of the Hold & Win and counts the collected total (seen in play: 0.00 → 51.48 → 66.00).
- **Subject:** A trapezoid tray of deep blue glass with a cyan rim, a tab on top reading TOTAL WIN, the amount in the gold numeral font, and two star glints on the corners.
- **Style:** Sci-fi interface plate in the board's look.
- **Rendering:** Glossy bevelled glass with highlights; star sparkles.
- **Colour:** Navy #0f105c and #102297, cyan #58d5fc and #15c1fa, blue #0d5ff5.
- **Lighting:** Rim light and corner glints.
- **Ambience:** A tally board: steady build-up.
- **Materials:** Glass and neon.
- **Variants:** static and collect.
- **Motion:** collect (1.33 s): the panel pulses as a collection reaches it, glints flash.
- **Construction:** Spine 4.1.24, 8 bones, 5 slots, 3 own pictures (tray 505x177, sparkle, the TOTAL WIN word); the '0' is the amount slot.
- **Notes:** Repainted from Rapid's.
- **Skeleton (from the file):** Spine 4.1.24 · 8 bones · 5 slots · 5 region · animations: collect (1.33 s), static (0 s)
- **Measured:** mid-tone, vivid, cool, high contrast · brightness 28% · saturation 84% · contrast 76% · warm 0% / cool 100% · brighter towards: top (1)
- **Palette (measured):** #0f105c dark blue 38%, #102297 blue 29%, #58d5fc cyan 12%, #15c1fa cyan 9%, #0d5ff5 blue 7%, #8eeffc light cyan 2%


## Effects

Frame sequences, glows, particles and transitions.

### Particle pictures: coins, gems, ingots

`big-win-particles` · atlas · 140 parts · largest 340×340 · sheet `sheets/big-win-particles.webp`

- **Role:** Particle textures for win showers (by their names; none was seen in the played session).
- **Subject:** Spinning objects, 20 frames each: a gold square-holed cash coin, a gold ingot, a gold coin stamped with a play triangle, a diamond, a sapphire, an emerald and a ruby.
- **Style:** Realistic 3D-rendered loot.
- **Rendering:** Pre-rendered 3D turntables with strong specular highlights.
- **Colour:** Gold #d19633, #7a4a18 and #fce661, white #f0f0f2 diamond, blue #044cc5 sapphire, green emerald, red ruby.
- **Lighting:** Pre-rendered studio light with bright speculars; the measured light direction is mixed (bottom-right, left, bottom-left), as the objects turn.
- **Ambience:** Treasure.
- **Materials:** Gold, cut gems.
- **Variants:** Seven objects, 20 frames each.
- **Motion:** Each set is one 20-frame rotation of the object (sequences found by name).
- **Construction:** 140 whole pictures, 150 to 340 px.
- **Notes:** All byte-identical in Voltage Blitz® Rapid. The ingots and square-holed coins belong to an Asian theme, not to Vortex: a provider-wide particle library (inference).
- **Measured:** mid-tone, vivid, warm and cool mixed, medium contrast, strong highlights · brightness 54% · saturation 66% · contrast 55% · warm 55% / cool 40% · brighter towards: bottom-right (12), left (11), bottom-left (11)
- **Palette (measured):** #d19633 orange 24%, #f0f0f2 white 13%, #7a4a18 brown 12%, #fce661 gold 7%, #044cc5 blue 6%, #22190c black 5%

### Reel anticipation frame and reel highlights

`anticipator` · skeleton · 41 parts · largest 1330×1021 · sheet `sheets/anticipator.webp`

- **Role:** Effects on the board: a crackling electric frame on a reel while the game waits for a feature symbol (by the name), a lit board frame (reel_frame_light) and a reel highlight (reel_over).
- **Subject:** A tall rectangle of icy cyan smoke and white lightning with sparks rising from the bottom; a glowing blue board frame; a translucent teal reel overlay.
- **Style:** Painted energy effects.
- **Rendering:** A 30-frame pre-rendered loop of the frame (487x852), plus thin lightning strips (8 frames) and a soft frame picture; additive.
- **Colour:** Near-white cyans: #a3fafc 48%, #e8fdfd 41%, #70e1fd.
- **Lighting:** Fully emissive; the frame lights the reel from its edges.
- **Ambience:** Tension: power gathering around one reel.
- **Materials:** Electric smoke, sparks, light.
- **Variants:** Anticipator start and loop; frame light start, loop and hide; reel over start and loop.
- **Motion:** anticipator_start (0.33 s) fades the frame in; anticipator_loop (0.97 s) flickers its smoke edges and sends sparks upward; reel_frame_light_start and hide (0.5 s) fade the board frame in and out.
- **Construction:** Spine 4.1.24, 12 bones, 8 slots, 50 regions and a clipping mask over 41 pictures.
- **Notes:** All 41 pictures repainted from Rapid's (same names, other pixels).
- **Skeleton (from the file):** Spine 4.1.24 · 12 bones · 8 slots · 50 region, 1 clipping · animations: anticipator_loop (0.97 s), anticipator_start (0.33 s), reel_frame_light_hide (0.5 s), reel_frame_light_loop (0 s), reel_frame_light_start (0.53 s), reel_over_loop (1 s), reel_over_start (0.2 s)
- **Measured:** bright, saturated, cool, low contrast, glow or soft effect, strong highlights · brightness 92% · saturation 28% · contrast 13% · warm 0% / cool 100%
- **Palette (measured):** #a3fafc light cyan 48%, #e8fdfd light cyan 41%, #70e1fd cyan 7%

### Power sphere transitions: vortex trigger and portal

`pp_transition_fx` · skeleton · 64 parts · largest 528×536 · sheet `sheets/pp_transition_fx.webp`

- **Role:** Effects on the power sphere above the logo: the jump from level 1 to 7 and back, and a trigger (by the names). The spiral lightning of pp_trigger is the vortex the title names (inference).
- **Subject:** A spiral of crackling blue-white lightning winding into a point; a white crescent swirl; a dark starry hole ringed by a soft white glow.
- **Style:** Painted energy effects with a strong spiral motif.
- **Rendering:** Pre-rendered sequences (lightning sphere 15 frames, portal change 47 frames) and two soft discs; additive.
- **Colour:** Blue #204abf and #3269f1, pale #f4f8fd, periwinkle #8494ea, deep navy #0c0a46 in the hole.
- **Lighting:** Emissive.
- **Ambience:** A portal opening: the 'vortex' moment.
- **Materials:** Lightning, light, starry void.
- **Variants:** pp_trigger with and without the swirl (simple_lighting).
- **Motion:** pp_trigger (1.57 s): a small flash bursts, a lightning spiral expands outward and breaks up into sparks around a white crescent; pp_transition_1_to_7 (1.57 s): crescents of light whirl round the sphere; 7_to_1 (0.53 s): a starry hole with a white ring grows and fades.
- **Construction:** Spine 4.1.24, 7 bones, 4 slots, 64 pictures as frame sequences.
- **Notes:** Rig and pictures byte-identical in Voltage Blitz® Rapid.
- **Skeleton (from the file):** Spine 4.1.24 · 7 bones · 4 slots · 64 region · animations: pp_transition_1_to_7 (1.57 s), pp_transition_7_to_1 (0.53 s), pp_trigger (1.57 s), pp_trigger_simple_lighting (1.57 s)
- **Measured:** mid-tone, saturated, cool, medium contrast, glow or soft effect, strong highlights · brightness 49% · saturation 59% · contrast 55% · warm 0% / cool 100% · brighter towards: bottom (1)
- **Palette (measured):** #204abf blue 43%, #f4f8fd light blue 17%, #8494ea blue 17%, #3269f1 blue 9%, #0c0a46 dark blue 6%, #b7c7f4 light blue 6%

### Collection trails and coin bursts

`trails_desktop` · skeleton · 88 parts · largest 720×487 · sheet `sheets/trails_desktop.webp`

- **Role:** The flights between symbols and the meters: a prize flying to the orb (ball_to_01 to 09, one per cell), Hold & Win trails, the tally collect, and coins flying up to the power sphere (trail_pp_collect; seen in play as gold coins rising to the top sphere).
- **Subject:** A white-hot comet streak with cyan-magenta edges carrying the prize's gold number, crescent swirls of light where it lands, and bursts of tumbling gold coins.
- **Style:** Painted energy comets and realistic coins.
- **Rendering:** Frame sequences (collection_trail 26, top_swirl 19, trail_from_ball 13, coins_explode 30 frames) moved along paths by bones; additive.
- **Colour:** Gold coins #794705, #b07a09, #dbb00a, #f4e40d against blue #253dfb and #6574f5 and pale #f4f7fc in the trails, a magenta edge #f0a3f6.
- **Lighting:** Emissive trails; coins lit warm.
- **Ambience:** Quick and satisfying: value visibly travels to where it is counted.
- **Materials:** Light, plasma, gold coin.
- **Variants:** 39 animations, one per path: nine cells, the Hold & Win positions, three tally collects and nine collects to the sphere.
- **Motion:** ball_to (0.63 s): a crescent of light swirls at the source, the comet shoots out and breaks into scattered sparks at the target; tally_collect (1.03 s): a purple wisp rises while coins burst and scatter; trail_pp_collect (1.27 s): coins stream upward.
- **Construction:** Spine 4.1.24, 25 bones, 7 slots, 145 region attachments over 88 pictures; the portrait rig (trails_portrait) uses the same 88 pictures on other paths, sized 2160x3840 against the desktop's 3840x2160.
- **Notes:** All pictures byte-identical in Voltage Blitz® Rapid; the rig's paths differ, as the board layout does.
- **Skeleton (from the file):** Spine 4.1.24 · 25 bones · 7 slots · 145 region · animations: ball_to_01 (0.63 s), ball_to_02 (0.63 s), ball_to_03 (0.63 s), ball_to_04 (0.63 s), ball_to_05 (0.63 s), ball_to_06 (0.63 s), ball_to_07 (0.63 s), ball_to_08 (0.63 s), ball_to_09 (0.63 s), hold_win_trail_01_01 (0.43 s), hold_win_trail_01_02 (0.43 s), hold_win_trail_01_03 (0.43 s), hold_win_trail_02_01 (0.43 s), hold_win_trail_02_02 (0.43 s), hold_win_trail_02_03 (0.43 s), hold_win_trail_03_01 (0.43 s), hold_win_trail_03_02 (0.43 s), hold_win_trail_03_03 (0.43 s), hold_win_trail_07_01 (0.43 s), hold_win_trail_07_02 (0.43 s), hold_win_trail_07_03 (0.43 s), hold_win_trail_08_01 (0.43 s), hold_win_trail_08_02 (0.43 s), hold_win_trail_08_03 (0.43 s), hold_win_trail_09_01 (0.43 s), hold_win_trail_09_02 (0.43 s), hold_win_trail_09_03 (0.43 s), tally_collect_01 (1.03 s), tally_collect_02 (1.03 s), tally_collect_03 (1.03 s), trail_pp_collect_01 (1.27 s), trail_pp_collect_02 (1.27 s), trail_pp_collect_03 (1.27 s), trail_pp_collect_04 (1.27 s), trail_pp_collect_05 (1.27 s), trail_pp_collect_06 (1.27 s), trail_pp_collect_07 (1.27 s), trail_pp_collect_08 (1.27 s), trail_pp_collect_09 (1.27 s)
- **Measured:** mid-tone, vivid, warm and cool mixed, medium contrast, glow or soft effect · brightness 54% · saturation 74% · contrast 57% · warm 58% / cool 41% · brighter towards: top-right (4), top (2), bottom (2)
- **Palette (measured):** #794705 brown 21%, #b07a09 brown 20%, #253dfb blue 10%, #6574f5 blue 10%, #dbb00a gold 10%, #f4f7fc light blue 9%

### Blast: flash, spikes and rings

`final_blast_effect` · skeleton · 8 parts · largest 487×479 · sheet `sheets/final_blast_effect.webp`

- **Role:** A short blast effect: a flash, spikes and rings (by its name, a closing blast; which moment uses it was not told apart in play).
- **Subject:** A white flash with a star burst, sharp blue spikes and arrows shooting out, and two rings that expand and fade.
- **Style:** Hard-edged cartoon impact graphics.
- **Rendering:** Flat white shapes with a saturated blue glow edge, a soft white glow; additive.
- **Colour:** White #fcfefe with blue #012eb2 and #0444ef edges, light blue #a9c9f3.
- **Lighting:** Emissive.
- **Ambience:** A punchy impact.
- **Materials:** Light and energy.
- **Variants:** One blast; jackpot_dialogs carries the same shapes recoloured red, purple and green, so this blue set reads as the MINI colour (inference from the names mini_burst, mini_spike).
- **Motion:** blast (0.53 s): a star spark, a white flash, then spikes shoot out from a ring that widens, thins and fades.
- **Construction:** Spine 4.1.24, 41 bones, 37 slots, 1 mesh and 36 regions over 8 pictures; many bones reuse the same spike pictures.
- **Notes:** Rig and pictures byte-identical in Voltage Blitz® Rapid.
- **Skeleton (from the file):** Spine 4.1.24 · 41 bones · 37 slots · 1 mesh, 36 region · animations: blast (0.53 s)
- **Measured:** mid-tone, saturated, cool, high contrast, glow or soft effect, strong highlights · brightness 58% · saturation 52% · contrast 64% · warm 0% / cool 82% · brighter towards: bottom (1)
- **Palette (measured):** #fcfefe light cyan 44%, #012eb2 blue 33%, #0444ef blue 16%, #5a8be8 blue 3%, #a9c9f3 light blue 3%


## Game interface

Buttons, counters and panels drawn for this game.

### Respin counter 1 2 3

`fs_counter` · skeleton · 10 parts · largest 798×195 · sheet `sheets/fs_counter.webp`

- **Role:** The counter under the board in the Hold & Win (seen in play: 1 2 3 lit, stepping down with each empty respin); the provider's page says the feature starts with 3 respins that reset when a new orb or prize lands.
- **Subject:** A trapezoid neon capsule split into three cells numbered 1, 2, 3; lit cells are bright cyan with white numbers, unlit cells dark navy with blue numbers.
- **Style:** Sci-fi interface panel matching the board.
- **Rendering:** Glossy bevelled cells with a soft inner highlight; additive flashes for changes.
- **Colour:** Cyan #39d2fd lit against dark navy #120e54, blues #1356f4 and #122697, white #ecfefe.
- **Lighting:** Lit cells glow from within.
- **Ambience:** Tense countdown.
- **Materials:** Glass and neon.
- **Variants:** static_off, static_on_01 to 03.
- **Motion:** increase_01 to 03 (0.37 s): a white flash fills the cell and leaves it lit; decrease_01 to 03 (0.43 s): streaks of light wipe a lit cell dark (counter_decrease_fx, 5 frames).
- **Construction:** Spine 4.1.24, 8 bones, 7 slots, 10 pictures with a clipping mask: the 798x195 backing and lit-cell pictures (3 frames each) laid over it.
- **Notes:** Named fs (free spins) but counts the Hold & Win respins. All 10 pictures repainted from Rapid's.
- **Skeleton (from the file):** Spine 4.1.24 · 8 bones · 7 slots · 10 region, 1 clipping · animations: decrease_01 (0.43 s), decrease_02 (0.43 s), decrease_03 (0.43 s), increase_01 (0.37 s), increase_02 (0.37 s), increase_03 (0.37 s), static_off (0 s), static_on_01 (0 s), static_on_02 (0 s), static_on_03 (0 s)
- **Measured:** mid-tone, vivid, cool, medium contrast · brightness 48% · saturation 76% · contrast 54% · warm 0% / cool 100% · brighter towards: left (1), bottom-left (1), top (1)
- **Palette (measured):** #39d2fd cyan 41%, #120e54 dark blue 27%, #1356f4 blue 9%, #122697 blue 7%, #ecfefe light cyan 6%, #83ecfd light cyan 6%

### Buy window button parts

`buy-feature-window` · atlas · 9 parts · largest 251×253 · sheet `sheets/buy-feature-window.webp`

- **Role:** Loose parts of the buy window's tick and cross buttons in their states (focus, pressed), and a button base, frame and tick drawn separately.
- **Subject:** Round glossy cyan buttons with a white tick and a lavender ring; dark navy buttons with a blue cross and a cyan ring; a grey disabled cross.
- **Style:** Glossy candy buttons.
- **Rendering:** Spherical gradient shading, bright top highlights, soft outer glow.
- **Colour:** Cyan #47e1fe, dark blue #06188a, lavender #8e74fa, white #f5fbfe.
- **Lighting:** Top highlight and rim glow.
- **Ambience:** Friendly and tactile.
- **Materials:** Glossy plastic and glass.
- **Variants:** Normal, focused, pressed and disabled.
- **Construction:** Nine whole pictures, 107 to 253 px.
- **Notes:** Six only in Vortex, three repainted from Rapid's.
- **Measured:** mid-tone, vivid, cool, medium contrast · brightness 55% · saturation 68% · contrast 50% · warm 0% / cool 95% · brighter towards: top (1), bottom (1)
- **Palette (measured):** #47e1fe cyan 42%, #06188a dark blue 20%, #8e74fa blue 12%, #f5fbfe light blue 6%, #14123b dark blue 3%, #09e7fb cyan 2%

### Buy Feature window

`popup_buy_feature` · skeleton · 7 parts · largest 1098×594 · sheet `sheets/popup_buy_feature.webp`

- **Role:** The confirmation window of the Buy Feature button (left of the board in every screen): 'BUY FEATURE / START HOLD & WIN FEATURE NOW FOR 4.00' with a tick to confirm and a cross to close (the price is the rig's sample value).
- **Subject:** A wide rounded panel holding a small storm-sky scene (clouds, light shaft, streaks), bevelled cyan title and gold price, a round cyan tick button below and a dark cross button at the top right.
- **Style:** Casual-game dialog with glossy candy buttons, themed to the sky.
- **Rendering:** Painted sky inside a glowing cyan frame; type with bevel and outline; buttons glossy with highlights.
- **Colour:** Blue #0d1197 and #0b33d5, cyan #16cdf7 frame and title, blue #106df0, pale cyan #8fdcfb; gold for the price.
- **Lighting:** Central light shaft in the panel's sky; emissive frame.
- **Ambience:** Inviting and bright.
- **Materials:** Glass panel, neon, candy plastic buttons.
- **Motion:** intro (1.17 s): the panel scales in; idle (1.57 s): a glow (glow_48) sweeps; outro_yes and outro_no (0.5 s): it closes.
- **Construction:** Spine 4.1.24, 10 bones, 7 slots, 7 pictures: Panel_Frame 1098x594, the two text lines, the sample price, the yes and no buttons and the sweep.
- **Notes:** Opened in the played session: at bet €2.00 it read 'START HOLD AND WIN FEATURE NOW FOR €150.00'; the rig's 4.00 is a sample value.
- **Skeleton (from the file):** Spine 4.1.24 · 10 bones · 7 slots · 7 region · animations: idle (1.57 s), intro (1.17 s), outro_no (0.5 s), outro_yes (0.5 s)
- **Measured:** dark, vivid, cool, high contrast, hard-edged · brightness 28% · saturation 88% · contrast 64% · warm 2% / cool 97% · brighter towards: top (2), bottom (1)
- **Palette (measured):** #0d1197 blue 47%, #0b33d5 blue 20%, #16cdf7 cyan 9%, #106df0 blue 8%, #8fdcfb light cyan 4%

### BUY FEATURE button

`buy-feature-button` · atlas · 16 parts · largest 310×266 · sheet `sheets/buy-feature-button.webp`

- **Role:** The button left of the board (seen in every screen as 'BUY FEATURE', dimmed while the reels spin).
- **Subject:** A rounded rectangle with notched sides like a device panel, dark navy inside a lavender-blue frame; the words are written by the client.
- **Style:** Sci-fi panel button.
- **Rendering:** Glossy bevel and gradient fill, soft glow.
- **Colour:** Dark blue #0a0943 and #0b2d9a, lavender #8375f9, blue #0960f0; a green #027306 hovered state with a gold frame stands out of the theme.
- **Lighting:** Rim glow.
- **Ambience:** Technical.
- **Materials:** Glass and metal frame.
- **Variants:** normal, focused, pressed and disabled in the theme's blues; hovered is a green button in a gold frame.
- **Motion:** frame_main_buttion_fx: an 11-frame light run around the frame (most frames are 1 px empties).
- **Construction:** Sixteen pictures: four 310x266 states, a 200x228 hovered state and the frame-light frames.
- **Notes:** The four themed states are repainted for Vortex; the green hovered button and the light frames are byte-identical in Rapid, from the shared template (inference).
- **Measured:** mid-tone, vivid, cool, medium contrast, hard-edged · brightness 29% · saturation 85% · contrast 55% · warm 7% / cool 88% · brighter towards: top (3), bottom (1), bottom-right (1)
- **Palette (measured):** #0a0943 dark blue 29%, #0b2d9a blue 19%, #8375f9 blue 11%, #0960f0 blue 11%, #027306 dark green 8%, #3ad3fd cyan 5%

### Buy window template parts (placeholders)

`buy-feature-template` · atlas · 12 parts · largest 1354×825 · sheet `sheets/buy-feature-template.webp`

- **Role:** Parts of a generic buy-a-feature window template shipped with the game: their text reads '[feature name/logo]', 'AT THE COST OF [€000.00]?' and 'ARE YOU SURE YOU WANT TO PURCHASE'. Not seen in the game (inference: unused leftovers of the template).
- **Subject:** A gold-framed dark panel with a triangle pattern, red, green and gold bar buttons, YES and NO in plain white type, the placeholder lines and a rays reference.
- **Style:** Plain template art in black, gold, red and green, unlike the game's neon blues.
- **Rendering:** Flat gradients and plain type.
- **Colour:** Near-black #0a0d1b 74%, brown #a43e09, gold #fcd339, green #057b09, orange #de7f08.
- **Lighting:** Flat.
- **Ambience:** Neutral, a placeholder.
- **Materials:** Generic plastic and metal bars.
- **Construction:** Twelve whole pictures, up to 1354x825.
- **Notes:** All twelve byte-identical in Voltage Blitz® Rapid. A sign of how the series is built: a shared template the theme art is laid over.
- **Measured:** dark, vivid, warm and cool mixed, low contrast, hard-edged · brightness 18% · saturation 69% · contrast 24% · warm 25% / cool 69% · brighter towards: top (3), top-left (1), left (1)
- **Palette (measured):** #0a0d1b black 74%, #a43e09 brown 6%, #fcd339 gold 4%, #f9f9f8 white 4%, #057b09 dark green 3%, #de7f08 orange 2%

### Buy window buttons (states)

`buttions_popup_buy_a_feature` · skeleton · 2 parts · largest 249×250 · sheet `sheets/buttions_popup_buy_a_feature.webp`

- **Role:** The tick and cross buttons of the buy window, with their disabled states.
- **Subject:** A round glossy cyan button with a white tick in a lavender ring; a dark round button with a cross; both also in grey disabled versions.
- **Style:** Glossy candy buttons.
- **Rendering:** Spherical shading with a bright top highlight.
- **Colour:** Measured over its own parts, which are the disabled pair: greys #788186, #c3c5c7, #202127; the drawn frame shows the cyan tick button from the window rig.
- **Lighting:** Top highlight.
- **Ambience:** Friendly.
- **Materials:** Glossy plastic.
- **Variants:** idle, press and disable states for yes and no (10 animations).
- **Motion:** All 10 animations are 0 s state switches.
- **Construction:** Spine 4.1.24, 5 bones, 4 slots, 4 pictures, 2 of them its own (yes_disabled, no_disabled); the normal tick and cross are the window rig's.
- **Notes:** Repainted from Rapid's.
- **Skeleton (from the file):** Spine 4.1.24 · 5 bones · 4 slots · 4 region · animations: disable_no (0 s), disable_no_out (0 s), disable_yes_in (0 s), disable_yes_out (0 s), idle_no (0 s), idle_yes (0 s), press_no_in (0 s), press_no_out (0 s), press_yes_in (0 s), press_yes_out (0 s)
- **Measured:** mid-tone, muted, neutral, medium contrast · brightness 49% · saturation 11% · contrast 37% · warm 0% / cool 100% · brighter towards: bottom (1)
- **Palette (measured):** #788186 grey 79%, #c3c5c7 grey 10%, #202127 grey 8%, #45474f grey 3%

### Intro screen: feature card

`intro-screen` · atlas · 10 parts · largest 1920×1080 · sheet `sheets/intro-screen.webp`

- **Role:** The screen before the game (seen when the demo opens): the logo with the power sphere above it, the board with the orb collecting GRAND, MAJOR, MINOR and 20x into 7777x, 'COLLECTS ALL PRIZES!' and 'PRESS ANYWHERE TO CONTINUE'.
- **Subject:** A full storm-sky picture with a bright horizon; the logo topped by the coin-filled sphere; a board illustration with jackpot spheres and arrows pointing into the central orb; two lines of bevelled lettering.
- **Style:** Promotional splash in the game's own art, composed like a key-art poster.
- **Rendering:** Painted sky; the board and logo pictures composited from the game's art; title lettering with bevel and outline.
- **Colour:** Blue #101ca0 and #1152e2, cyan #2e89f5 and #1fbffa, pale #89b9f7 and #ede9f8; jackpot colours on the spheres.
- **Lighting:** Back-lit from the horizon, glowing orbs.
- **Ambience:** Hype: the promise of the big collect.
- **Materials:** Sky, plasma, gold.
- **Variants:** Landscape and portrait versions of the board, the logo, the caption and the 'press anywhere' line.
- **Construction:** Ten pictures: background_preloader 1920x1080, board and logo cut-outs, text lines, and a 1x1 empty picture named santa_on_preloader (inference: a switch for a seasonal version, left empty).
- **Notes:** Nine repainted from Rapid's; the empty santa picture is byte-identical in both.
- **Measured:** mid-tone, vivid, cool, medium contrast · brightness 35% · saturation 79% · contrast 59% · warm 6% / cool 92% · brighter towards: bottom (1), top (1)
- **Palette (measured):** #101ca0 blue 37%, #1152e2 blue 21%, #2e89f5 blue 8%, #89b9f7 light blue 6%, #ede9f8 light blue 3%, #1fbffa cyan 2%

### Paytable: the five pay lines

`paytable-pictures` · atlas · 1 parts · largest 1484×923 · sheet `sheets/paytable-pictures.webp`

- **Role:** The pay-line diagram (Paylines_5_Lines): the paytable's last page shows the same five lines with 'There are 5 active, fixed paylines.'
- **Subject:** Five small 3x3 grids numbered 1 to 5, the cells of each line lit cyan: top row, middle row, bottom row and the two diagonals.
- **Style:** Clean diagram in the board's neon cells.
- **Rendering:** Flat cells with a soft highlight and a cyan glow on the lit ones.
- **Colour:** Dark blue #000871 and #03409d, cyan #03e3fe.
- **Lighting:** Lit cells glow.
- **Ambience:** Informative.
- **Materials:** Neon cells.
- **Construction:** One 1484x923 picture.
- **Notes:** Only in Vortex. Matches the provider's '5 paylines'.
- **Measured:** mid-tone, vivid, cool, high contrast · brightness 32% · saturation 99% · contrast 73% · warm 0% / cool 100%
- **Palette (measured):** #000871 dark blue 45%, #03e3fe cyan 34%, #03409d blue 16%, #0355f5 blue 3%

### Shared black panels

`shared-panels` · atlas · 2 parts · largest 906×1519 · sheet `sheets/shared-panels.webp`

- **Role:** Two generic panels shipped with the game: a tall black panel with a thin gold border and two dividers, and a red-to-black plaque with a gold edge. Not seen in the game (inference: template leftovers).
- **Subject:** Plain rounded rectangles.
- **Style:** Generic, outside the theme.
- **Rendering:** Flat fills and thin gold lines.
- **Colour:** Black #000000 94%, gold-brown #5e4417 edges; red in the plaque.
- **Lighting:** Flat.
- **Ambience:** Neutral.
- **Materials:** Black lacquer, gold line.
- **Construction:** Two pictures, 906x1519 and 263x72.
- **Notes:** Both byte-identical in Voltage Blitz® Rapid.
- **Measured:** dark, muted, neutral, low contrast, hard-edged · brightness 1% · saturation 5% · contrast 4% · warm 100% / cool 0% · brighter towards: bottom (1)
- **Palette (measured):** #000000 black 94%, #5e4417 brown 4%


## Typography

Embedded fonts and lettering.

### Prize numerals (gold with magenta outline)

`numerals-small` · atlas · 18 parts · largest 74×112 · sheet `sheets/numerals-small.webp`

- **Role:** The digit set for amounts on the orbs and prizes (seen in play: 2.00, 6.00, 14.00, 40.80 on the spheres), with K, M, B, T for thousands to trillions, x for multipliers and a plus.
- **Subject:** Chunky rounded digits and letters, gold with a pale top, a deep magenta outline and a darker drop edge.
- **Style:** Bold casual-game number font, drawn as pictures.
- **Rendering:** Bevelled 3D-look glyphs: light-gold face fading to orange, magenta outline.
- **Colour:** Light gold #fef591 and #fedb58, orange #fbc11a, dark magenta #76058c and magenta #bc1ea6, a little blue #0e1295 in the outline.
- **Lighting:** Top-lit faces.
- **Ambience:** Rewarding, sweet.
- **Materials:** Glossy gold candy.
- **Variants:** Ten digits, comma, dot, K, M, B, T, x and +.
- **Construction:** Eighteen pictures, all 112 px high (30 to 74 px wide).
- **Notes:** All byte-identical in Voltage Blitz® Rapid: the series' number font.
- **Measured:** mid-tone, vivid, warm and cool mixed, high contrast, strong highlights · brightness 55% · saturation 76% · contrast 86% · warm 68% / cool 19% · brighter towards: top (11), top-right (1), top-left (1)
- **Palette (measured):** #fef591 light gold 24%, #76058c dark magenta 23%, #fbc11a orange 21%, #bc1ea6 magenta 11%, #0e1295 blue 8%, #fedb58 gold 5%

### Big-win numerals (glowing gold)

`numerals-big` · atlas · 18 parts · largest 206×209 · sheet `sheets/numerals-big.webp`

- **Role:** The large digit set for win amounts (by its name; the big-win banners were not reached in play), with K, M, B, T, Q and u.
- **Subject:** Wide, bold upright digits and letters in pale gold with a hot orange glow.
- **Style:** Light-bulb gold display type, drawn as pictures.
- **Rendering:** Bright glowing faces, soft outer glow, little bevel.
- **Colour:** Pale gold #fefde4 and #fef69e, orange glow #fa9d07.
- **Lighting:** Self-lit.
- **Ambience:** Celebratory.
- **Materials:** Light.
- **Variants:** Digits 0 to 9, comma, dot, K, M, B, T, Q, u.
- **Construction:** Eighteen pictures 209 px high; the digits are taken for a 10-frame sequence by name only (they are a font, not frames).
- **Notes:** All byte-identical in Voltage Blitz® Rapid.
- **Measured:** bright, saturated, warm, medium contrast, strong highlights · brightness 91% · saturation 37% · contrast 33% · warm 100% / cool 0%
- **Palette (measured):** #fefde4 light gold 44%, #fef69e light gold 36%, #fa9d07 orange 18%, #f2c34a orange 2%


## Provider interface (shared)

The provider's common controls, lobby and promotion art, the same in all its games. Not this game's art direction.

- `loading-ui`: 35 parts
- `shell-ui`: 196 parts
- `koala-splash`: 1 parts

## Typography

Typefaces embedded in the bundles (specimen: `sheets/_fonts.webp`): Century Gothic (Bold); Century Gothic (Regular); Montserrat (Black); Montserrat (Bold); PF DIN Display Pro (Bold); Roboto (Bold); Roboto (Regular); Work Sans (Bold).

## How this was made, and its limits

- The demo was opened in a browser at 1920×1080 and every art file it loaded was kept (capture.mjs). No session key was stored.
- The files were read as the images the game loaded, split where a sprite sheet description was found (extract.py): 1595 components cut from 1595 textures, upright and unscaled.
- The art is at the size this client shipped it. Atlases carry a resize percentage (many are 50 to 69% of the source art), so the studio's working files are larger than what is here.
- Only the layout this viewport loaded was captured. A phone in portrait may load other backgrounds and sizes.
- Skeleton pictures are frames of the skeleton's own animations, drawn from the shipped parts (render_spine.py): bones, constraints, mesh deformation, clipping, colour and draw order are applied. Path constraints and two-colour tint are not, so a few effects can sit slightly off.
- Measures (palette, brightness, saturation, contrast, warm and cool, where the light sits) come from the pixels with fixed thresholds (measure.py), so two runs can be compared. Style, mood and technique are a reading by eye.
- The real game screens come from play of the same demo (the Game-GDDs capture of the same day, where one exists); they are the reference for how a character or a scene looks, and the skeleton frames are the reference for what it is built from.
- The blueprint of the whole package, piece by piece, is Art-package.md and art-package.json in the run folder.
- This is a competitor's art, kept for study inside the studio. It is a reference for direction and production method, not material to reuse.
