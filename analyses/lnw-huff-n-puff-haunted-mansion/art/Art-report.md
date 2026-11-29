# Huff N Puff Haunted Mansion: art report

lnw · run `2026-11-27-1507-lnw-huff-n-puff-haunted-mansion` · captured 2026-11-27

Source: the provider's free-play demo, https://ogs-gl-usnj.nyxop.net/game/?nogsoperatorid=386&nogsgameid=72112&nogsmode=demo&nogslang=EN_EN&nogscurrency=USD&clienttype=flash

**Extracted:** 2977 named components from 214 textures in 214 atlases; 19 Spine skeletons; 77 frame sequences (2472 frames); 5 fonts. Grouped into 62 units of art.

What is **measured** is computed from the pixels by `measure.py`. What is **read** is the analyst's reading of the sheets, with inference marked.

## Art direction (read)

Huff N' Puff's building-site pigs re-dressed for Halloween in front of a moonlit haunted house: a glossy cartoon cast of monster pigs, a grinning jack-o'-lantern and a grey wolf on see-through reels, with the house front as the prize board and bone frames and coffins as the feature's prize tiers.

**Style.** Family-animation cartoon with a Halloween costume: the pigs are a Frankenstein pig, a slasher pig in a sack mask and a skeleton pig rising from a grave, the special symbols are a pumpkin with a pig's snout, a WILL and coffins, and the wolf is a classic cartoon villain. Everything stays round and friendly; the horror is in the props, not the faces.

**Rendering.** Smooth digital painting with airbrushed gradients, dark outlines and light rims so pieces lift off the dark reel panel. The backdrop is painted in layers, repainted per time of day. The wolf and the big win's wolf are whole drawn frames (sequences of 7 to 83 frames), the Ghost Pig is a mesh-deformed puppet, and the props are painted stills moved by rigs with flat graphic effects (crescent fire swirls, puff-cloud blasts, speed lines).

**Colour.** On screen the game is a cool blue-teal night (the backdrop's day version, the dark navy reel panel) with warm accents: orange pumpkins, gold numbers, yellow-lit windows and the four tier colours (red GRAND, blue MAJOR, green MINOR, purple MINI). The backdrop's other two versions are one hue each, red-orange evening and acid-green night. The palette measured over all captured art (#a8a6a2 17%, #636160 14%, #f5f8f4 14%, #13363a 10%) is led by the grey frames of the two wolf rigs, which fill 20 atlas pages; it is not what the screen looks like. The symbols' measured table, led by #f3fcf8, #f8ab0a and #04aa77, is closer: white highlights, pumpkin orange and the ghost-fire green.

**Lighting.** Night lighting with warm sources: the moon backlights the house, windows, door lanterns, the pumpkins and the torch glow from inside, and fog is lit cyan from below. Objects keep a top key light and hot highlights; glows are separate additive and screen layers, not painted in.

**Ambience.** Spooky-cute: a children's Halloween at a haunted house, more party than fright. The base game is calm and readable, the house's lit windows and open door keep it inviting, and the wolf is a comic villain. The pace of features is not known from this run: none came in 75 base spins, and five pumpkins (one short of the six that award the free spins) was the most seen.

**Shape language.** Round and chunky: pumpkins, ghost blobs, bubble letters, coins. Hexagonal coffins and rough planks give the hard edges; spikes are kept for bat wings, the wolf's ears and teeth, the bare trees and fire.

**Materials.** Pumpkin skin, candle wax, parchment and sealing wax, bone, gold, red lacquer, black marble, rough painted planks with nails and cobwebs, weathered clapboard and shingles, sheet-ghost cloth, fur, fire, slime.

**Typography and lettering.** Drawn display lettering: the series logo on top (riveted-plank HUFF, hazard-tape N', bubble PUFF) and a dripping slime HAUNTED MANSION under it; tier words in drippy coloured capitals; feature titles in an orange horror face on the plaques; gold multiplier numbers on the plates. The client ships three horror fonts as distance-field pages (Creepster, MonsterFonts House Of Death and Spookhouse) besides the provider's Noto Sans and Frutiger Neue; running text on screen is Noto Sans.

**Motion.** Seen in the real frames: the loading cards slide in turn; reels blur vertically and the spin button becomes a white stop square; Ghost Pigs rise behind the top of a reel with one to three pumpkins on their heads; the WILL overflows its cell; a win names its ways in a strip across the reels and turns the wolf's cell into a howling silhouette on a red moon. From the 19 drawn rigs (Spine 4.1.24): time-of-day changes of 2.0 s per layer, the pumpkin turning to its face in a fire swirl (1.25 to 3.04 s), bone frames building bone by bone (1.29 s) and coffins burning away (1.25 s), the Ghost Pig's bounces and blinks (0.33 to 1.0 s), the wolf's rise, puffs, blows and howl (0.27 to 2.97 s), the door's rattle and swing (0.2 to 0.53 s), the hammer's hits (1.53 to 2.67 s) and the torch's flights to the reels (0.83 to 0.87 s), the prize plates' flicker, stop and sparkle (0.83 to 2.87 s), the feature plaque assembling and shattering, the hazard-tape transition (1.75 s) and the big win's tombstone, ghost, coffins and wolf (up to 5.47 s). Long acted pieces are drawn frame by frame: the wolf (up to 83 frames), two wind loops of 136 and 165 half-screen frames.

**Variants and themes.** Three times of day for every backdrop layer. Three tiers of frame and coffin (white bone and wood, red bone and red lacquer, gold bone and black stone). Single, double and triple pumpkin stacks on the Ghost Pig. Each prize plate in a resting, a 'day' and a highlighted state, in teal, blue and red rows. Reel frames for 3 and 4 rows. Four feature plaques in four colours. A Spanish copy of the coin rig.

**How it is built.** PixiJS client ('nextgen' wrapper) with 'Red 7 Exporter' sprite sheets and Spine 4.1.24 rigs in their own folders; this run's prep/prepare_raw.py laid them out for the reader. In this run: 214 textures, 2,977 named sprites, 77 frame sequences (2,472 frames), 19 skeletons, 5 fonts. Every rig drawn here with Spine's own 4.1 runtime (prep/skel.js, copied from Jewel Boom Xxx's). Against Money Mansion, the game it was built from: 17 of 19 rigs have the same names and 14 the same animation names, 1,307 of 2,977 sprite names recur, but only 11 textures are byte-identical (the gold flare, a smoke puff, five of the provider's interface pictures and four Noto Sans font pages). Part and animation names stay Money Mansion's (sym_hat for the pumpkin, sym_toolbox for the cat, straw, stick and brick for the coffin tiers, touchup and paint_brush for the torch).

**Consistency.** High: one outline-and-gloss treatment, one colour per prize tier everywhere (plaques, plates, coin labels, frames), and the Halloween motif carried into symbols, frames, coffins, plaques, transition and big win. Three things stand apart: the neon jackpot plaques shipped but not used (Money Mansion's), the stock fireworks and glints, and the wind loops; the series logo on top keeps its building-site look under the haunted title.

**What to take from it.** (1) Re-theme a proven game by re-skinning its rigs, not rebuilding them. This game keeps Money Mansion's rig names, animation names and layouts (hat becomes pumpkin, toolbox becomes cat, houses become coffins, paint brush becomes torch) and re-draws only the pictures. For our AI art work this is the cheapest kind of new game: a fixed list of named slots, each re-drawn in the new theme at the same size and pose. (2) One silhouette, three materials for tiers. Frames and coffins share one shape across three tiers, told apart by white bone, red and gold; the rules teach them with the same pictures. A tier system that survives a busy board is a shape repeated with one material swap. (3) Make the scene the prize board. The house front carries the multiplier plates in rows of colour (teal, blue, red) and the see-through reels let the lower ones show; the player reads prizes off the backdrop before each spin. (4) Keep horror friendly for a mass audience: monsters as costumes on round, smiling characters, a grinning pumpkin as the brightest piece, warm windows and an open door in a cool night. The scariest elements (skulls, coffins, blood-spattered tape) are small props. (5) Repaint for time of day rather than tint, and split the scene into a house layer and a sky layer that change on their own animations; each version is one strong hue (blue day, red evening, green night). (6) Spend drawn animation where the character is: the wolf's acting is drawn frame by frame, while plates, coins, frames and plaques are stills moved by rigs with glow overlays. Stills and overlays suit image generation; acted sequences need a consistent frame-by-frame method. (7) Audit the build: the neon jackpot plaques, a Spanish coin rig and two near-identical prize-meter rigs ship unused or doubled, and two wind loops take 32 atlas pages. Worth checking on our own builds. (8) Not seen in play, so not yet a reference for timing: the free spins, the four features, frames and coffins on the reels, the jackpot awards and the big win. In 75 base spins no feature came and this demo shows no Buy Pass.

## Colour, measured

The game's own art (provider interface left out): mid-tone, saturated, warm and cool mixed, medium contrast, strong highlights · brightness 54% · saturation 40% · contrast 60% · warm 53% / cool 35% · brighter towards: top (503), top-right (227), bottom (43)

Palette: #a8a6a2 grey 17%, #636160 grey 14%, #f5f8f4 light green 14%, #13363a dark cyan 10%, #0c1112 black 9%, #fbce08 gold 6%, #ccdde1 light cyan 5%, #4e3432 dark red 4%

| Art component | Units | Brightness | Saturation | Contrast | Warm / cool | Leading colours |
| --- | --- | --- | --- | --- | --- | --- |
| Backgrounds and environment | 2 | 27% | 79% | 44% | 27% / 61% | #0f1918 black 36%, #114344 dark cyan 21%, #176288 cyan 9% |
| Reel board | 1 | 8% | 73% | 43% | 5% / 78% | #020114 black 84%, #2a2b7b blue 5%, #cad6f6 light blue 3% |
| Symbols | 5 | 64% | 64% | 58% | 46% / 48% | #f3fcf8 light green 19%, #f8ab0a orange 15%, #04aa77 cyan 11% |
| Characters | 3 | 62% | 2% | 77% | 76% / 11% | #a7a8a7 grey 41%, #646464 grey 26%, #f5f7ee light green 19% |
| Logo and title | 2 | 47% | 69% | 90% | 36% / 57% | #075158 dark cyan 18%, #051015 black 14%, #f6fb15 gold 10% |
| Win celebrations and banners | 8 | 56% | 28% | 66% | 48% / 28% | #a4a5a4 grey 24%, #f6f8f3 light green 18%, #666663 grey 14% |
| Effects | 9 | 53% | 42% | 24% | 63% / 32% | #54403f dark red 26%, #d0e2ee light blue 18%, #102b33 dark cyan 17% |
| Game interface | 6 | 74% | 35% | 24% | 33% / 51% | #fdfefe light green 48%, #fdd204 gold 9%, #16080a black 7% |
| Typography | 3 | 42% | 17% | 13% | 34% / 48% | #777878 grey 61%, #3f403f grey 20%, #a3a2a2 grey 5% |
| Provider interface (shared) | 23 | 60% | 17% | 17% | 13% / 27% | #ffffff light blue 37%, #838481 grey 21%, #171617 black 18% |

## Backgrounds and environment

Full-screen scenes and the animated layers that sit on them.

### Loading screen backdrop

`loading_bg` · atlas · 1 parts · largest 1920×1920 · sheet `sheets/loading_bg.webp`

- **Role:** The full-screen picture behind the three loading cards (seen on the real screens behind the free-spins card, the torch-or-hammer card and the jackpots card).
- **Subject:** A moonlit graveyard path: a stone path leading to a picket gate, gravestones and crosses, twisted bare trees framing a huge full moon, curling clouds.
- **Style:** Cartoon gothic, simpler and softer than the game backdrop.
- **Rendering:** One painted 1920x1920 picture with soft gradients and silhouetted trees.
- **Colour:** Measured: deep blue-black (#051f2d 49%) and teal-blues (#0b506f 20%, #0b74ad 12%, #28aed5 6%), the moon a pale cream (#eceec9 4%); all cool (100%), vivid (83%).
- **Lighting:** Backlit by the moon at the upper right; the path catches the light.
- **Ambience:** Quiet and eerie, a calm before the game.
- **Materials:** Stone, bare wood, cloud.
- **Variants:** One picture.
- **Motion:** None: a still backdrop under the sliding cards.
- **Construction:** A single JPEG of 1920x1920.
- **Notes:** The loading backdrop is a separate, calmer painting of the same world, not a crop of the game backdrop.
- **Measured:** dark, vivid, cool, high contrast, hard-edged · brightness 28% · saturation 83% · contrast 74% · warm 0% / cool 100% · brighter towards: top-right (1)
- **Palette (measured):** #051f2d black 49%, #0b506f dark cyan 20%, #0b74ad blue 12%, #28aed5 cyan 6%, #2e818e cyan 5%, #eceec9 light gold 4%

### The haunted mansion backdrop (day, evening, night)

`background` · atlas · 45 parts · largest 1920×2046 · sheet `sheets/background.webp`

- **Role:** The scene behind the see-through reels. The real screens show its 'day' version: a blue moonlit Victorian house with yellow-lit windows and dormers, bare trees, gravestones and a stone path, with the prize plates on its roof and the reels in front of its lower half.
- **Subject:** A two-storey Victorian house with a tower roof, holes in its shingles, ivy on the porch and lanterns at the open door, flanked by twisted bare trees, gravestones (one with a carved skull) and crosses, broken picket fences and a stone path; a separate sky with a full moon and curling cartoon clouds, and fog layers.
- **Style:** Cartoon gothic: crooked but tidy shapes, strong silhouettes, Halloween colour rather than realistic night.
- **Rendering:** Painted layers: the house as one picture of about 1920x2046 per time of day, trees, fences, clouds, fog, moon and window glows as separate parts, recoloured per version rather than tinted; 11 of 41 slots are screen and one multiply for glows and shade.
- **Colour:** Measured over all three versions: near-black green (#121915 37%) and dark teal (#13453f 20%) lead, with the evening's dark red and orange (#57160c 8%, #f77724 7%) and the day's blues (#1e6083 6%, #1abde3 3%); vivid (78%) and dark (brightness 27%). The three versions are each one hue: blue-teal day, red-orange evening, acid-green night.
- **Lighting:** Moonlight and lamplight: the moon backlights the house, the windows and door glow yellow, fog is lit from below with cyan pools at the front edge (11 parts lit from the bottom).
- **Ambience:** Spooky but inviting: a haunted house from a children's story, with warm windows and an open door.
- **Materials:** Weathered clapboard and shingles, stone, bare wood, wrought iron, fog, cloud.
- **Variants:** Three times of day for every layer (day, evening, night) and six changes between them, each in a house layer ('seprated') and a sky layer ('with&cloud').
- **Motion:** From the drawn frames: each change takes 2.0 s; the house recolours through a crossfade and the fences, trees and glows change with it; in the sky layer the moon sinks and comes back up while a cloud sweeps across and the gradient changes. The base-game screens of this run show only the day version.
- **Construction:** Spine 4.1.24, 89 bones, 41 slots, 45 regions (36 regions and 9 meshes) on 5 pages; house 1920x2045, sky 1070x1230. Drawn here by Spine's own 4.1 runtime; the frame shown is the end of the night-to-day change, so its sky is left out (the sky is its own layer).
- **Notes:** Times of day are repainted per layer rather than tinted, and the house layer and the sky layer change on separate animations; the series' Money Mansion does the same with its mansion (inference from the shared animation names).
- **Skeleton (from the file):** Spine 4.1.24 · 89 bones · 41 slots · 36 region, 9 mesh · animations: MM_Day_to_Eve (2 s), MM_Day_to_Eve_with&cloud (2 s), MM_Day_to_Night_seprated (2 s), MM_Day_to_Night_with&cloud (2 s), MM_even_to_day_seprated (2 s), MM_even_to_day_with&cloud (2 s), MM_even_to_night_seprated (2 s), MM_even_to_night_with&cloud (2 s), MM_Night_to_Day_seprated (2 s), MM_Night_to_Day_withcloud (2 s), MM_Night_to_even_seprated (2 s), MM_Night_to_even_with&cloud (2 s)
- **Measured:** dark, vivid, warm and cool mixed, medium contrast, hard-edged · brightness 27% · saturation 78% · contrast 36% · warm 34% / cool 51% · brighter towards: bottom (11), top-right (6), bottom-right (1)
- **Palette (measured):** #121915 black 37%, #13453f dark cyan 20%, #57160c dark red 8%, #f77724 orange 7%, #1e6083 blue 6%, #1abde3 cyan 3%


## Reel board

The frame, the reel backing, dividers, win lines and what holds the symbols.

### Reel window, frames and jackpot plaques

`basegame` · atlas · 12 parts · largest 1106×725 · sheet `sheets/basegame.webp`

- **Role:** The reel board and the base-game layout: a see-through dark panel with five columns, its frame for 3 and 4 rows, the four jackpot plaques down the left and the message and win bars. All seen on the real screens except the 4-row frames and the win bar.
- **Subject:** A navy panel with pale blue hairline column dividers; four plaques of rough wooden planks with nails and cobwebs, lettered GRAND (red), MAJOR (blue), MINOR (green) and MINI (purple); an orange striped message bar, a purple win bar and the game's name strip.
- **Style:** Simple and recessive for the reels; the plaques are cartoon carpentry, rough boards nailed together, with drippy coloured tier lettering.
- **Rendering:** Flat dark panels with a thin glow line; the plaques painted with wood grain, nails, a dark inset and a cobweb in one corner.
- **Colour:** Measured: almost all a deep navy-black (#020114 84%) from the panels, with indigo (#2a2b7b 5%) and pale blue lines (#cad6f6 3%, #739ac3 2%). The plaques carry the tier colours red, blue, green and purple.
- **Lighting:** Unlit panels; the plaques have a top light and a soft inner shadow.
- **Ambience:** The window lets the mansion and its prize plates show through, so the board stays part of the scene.
- **Materials:** Glassy dark panel, rough painted wood, iron nails, cobweb.
- **Variants:** Reel frame in blue-white and in gold, each for 5x3 and 5x4 (1039x517 and 1027x675).
- **Motion:** None in this unit: stills. On the real screens the reels blur vertically while turning and the plaques show their amounts in gold digits.
- **Construction:** One 'Red 7 Exporter' sheet on one page, 12 frames from 410x28 to 1106x725.
- **Notes:** The plaques on screen are these wooden boards, not the neon plaques of the 'jackpot' unit; the wood-and-cobweb treatment ties the prize tiers to the haunted house.
- **Measured:** dark, vivid, cool, medium contrast, glow or soft effect · brightness 8% · saturation 73% · contrast 43% · warm 5% / cool 78% · brighter towards: top (5), bottom (2), top-right (1)
- **Palette (measured):** #020114 black 84%, #2a2b7b blue 5%, #cad6f6 light blue 3%, #739ac3 blue 2%


## Symbols

Every reel symbol: its still picture and its animated skeleton.

### Jackpot coin and free-spins counter

`coin` · atlas · 62 parts · largest 500×501 · sheet `sheets/coin.webp`

- **Role:** A gold coin that flips and turns into a jackpot medallion (GRAND, MAJOR, MINOR, MINI) or a wheel coin, and an orange counter plate. Not seen in play in this run; where the client shows it was not seen.
- **Subject:** A gold coin with a pig's face on the front (sleepy eyes, a stitched mouth) and a line drawing of the haunted mansion on the back; a wheel-spoke coin; four labels in dripping horror lettering, the tier word in its colour over an orange JACKPOT; an orange striped counter plate with a glow; sparkles, a ring of fire and a white shine.
- **Style:** Glossy casino gold with cartoon engraving; the labels use the game's drippy display lettering.
- **Rendering:** Painted coin faces with a separate edge strip to fake the turn, a clipping mask, additive and screen glows, and two frame sequences (a 30-frame sparkle loop and a 17-frame ring of fire drawn in grey for tinting).
- **Colour:** Measured: grey (#989898 26%, #c2c1c0 12%) from the uncoloured fire-ring frames, then gold and orange (#f6b927 15%, #fced79 8%, #d66a0f 9%) and white (#fdfcf7 12%). The tier labels keep the game's tier colours: red GRAND, blue MAJOR, green MINOR, magenta MINI.
- **Lighting:** Top light (7 of 7 measured) with strong specular sweeps across the gold and a coloured rim glow per tier.
- **Ambience:** A prize reveal: shiny, quick and celebratory.
- **Materials:** Polished gold, enamel-like lettering, glow.
- **Variants:** Four jackpot tiers plus a wheel version (3.33 s each), MINI and MINOR also with a ring loop (2.5 s) and an entry (2.71 s); the counter plate's pulse (1.67 s); a falling-coin particle (1.33 s). A Spanish copy is the next unit.
- **Motion:** From the drawn frames: the coin spins edge-on, shows the mansion, then the pig, then lands as the tier medallion with a coloured rim; the wheel version ends as a spoked gold disc with a red glow; the particle coin flips continuously.
- **Construction:** Spine 4.1.24, 19 bones, 23 slots (12 screen, 2 additive), 11 animations, 62 regions on 2 pages; coin faces 282x282, labels about 232x138. The region layout of its first atlas page is byte-identical to Money Mansion's coin atlas while the pictures differ: re-drawn into the same places.
- **Notes:** The wheel coin and the 'fs_counter' names come from the series' earlier games; this game's rules name no wheel (inference: carried over).
- **Skeleton (from the file):** Spine 4.1.24 · 19 bones · 23 slots · 179 region, 1 clipping · animations: fs_counter_anim (1.67 s), jackpot_grand (3.33 s), jackpot_major (3.33 s), jackpot_mini (3.33 s), jackpot_mini_coin_ring (2.5 s), jackpot_mini_in (2.71 s), jackpot_minor (3.33 s), jackpot_minor_coin_ring (2.5 s), jackpot_minor_in (2.71 s), jackpot_wheel (3.33 s), particle_coin (1.33 s)
- **Measured:** bright, saturated, warm and cool mixed, medium contrast, strong highlights · brightness 66% · saturation 38% · contrast 48% · warm 46% / cool 4% · brighter towards: top (7)
- **Palette (measured):** #989898 grey 26%, #f6b927 orange 15%, #c2c1c0 grey 12%, #fdfcf7 light gold 12%, #d66a0f orange 9%, #fced79 gold 8%

### Pumpkin, WILL and wolf symbol animations

`symbolanimations` · atlas · 162 parts · largest 871×794 · sheet `sheets/symbolanimations.webp`

- **Role:** The animated versions of the three special symbols: the pumpkin landing and winning, the WILL landing and burning, and the wolf wild's win. The real screens show the pumpkin landing in its purple cell, the WILL overflowing its cell and the wolf's cell turned into a howling silhouette during a win.
- **Subject:** A jack-o'-lantern with a pig's snout that spins in from its plain back; a rolled parchment that unrolls into the WILL with a pig seal; a grey wolf head in a gold frame that gives way to a black howling-wolf silhouette against a red sky and a full moon; swirling fire arcs, sparkles and a ring of green ghost fire.
- **Style:** The same cartoon treatment as the stills, with effects drawn as flat graphic shapes: crescent fire swirls, a halftone purple backing, a flame-edged ring.
- **Rendering:** Painted parts on bones plus five frame sequences: the pumpkin spin (18 frames), two fire swirls (34 and 28 frames) and the WILL's ghost-fire border and burn (24 frames each, drawn on black for an additive or screen blend; 6 of 82 slots are screen).
- **Colour:** Measured: near-white highlights (#f2fdf9 20%) and pumpkin oranges (#faab08 16%, #db5306 10%, #fef80b 5%) against a strong green-teal from the ghost fire (#04aa77 13%, #1cedb3 7%, #025239 7%); vivid (saturation 68%). The wolf's backing is a red-orange gradient behind a black silhouette.
- **Lighting:** Lit from inside: the pumpkin glows yellow through its cuts, the WILL is edged with cyan-green fire, the moon backlights the wolf silhouette. The measured light direction is split between top (15) and bottom (13), which fits glows and rims more than a single key light (inference).
- **Ambience:** Festive and spooky at once: the pumpkin grins, the WILL smoulders with ghost fire, the wolf howls at the moon.
- **Materials:** Pumpkin skin, parchment and wax seal, fur, fire and glow.
- **Variants:** Pumpkin landing in the base game (3.04 s), in free spins (1.25 s) and as 'megahat' (2.54 s), and three win versions of about 2 s; the WILL landing (0.58 s), with and without its backing, and a 0.96 s ghost-fire loop.
- **Motion:** From the drawn frames: the pumpkin turns from its plain back to its face inside a fire swirl and settles in a halo ring; the WILL unrolls and catches cyan-green fire around its edge; the wolf's portrait fades to the howling silhouette, the moon rises behind it, and fades back (1.46 s). Animation names still say sym12 and megahat, as in Money Mansion, where symbol 12 was the hard hat.
- **Construction:** Spine 4.1.24, 93 bones, 82 slots, 11 animations, 162 regions on 9 atlas pages; the largest part is a fire swirl frame of 871x794. Drawn here by Spine's own 4.1 runtime (prep/skel.js).
- **Notes:** The rig keeps Money Mansion's animation names one for one while every picture is new: a clear case of re-skinning a rig for a new theme (inference from the names and the shared structure).
- **Skeleton (from the file):** Spine 4.1.24 · 93 bones · 82 slots · 64 region, 17 mesh, 1 clipping · animations: deed (1.79 s), deed_land (0.58 s), deed_withoutbg (1.54 s), deed_with_fire_loop (0.96 s), sym12_land (3.04 s), sym12_land_fs (1.25 s), sym12_land_megahat (2.54 s), sym12_win_backup (2.04 s), sym12_win_bkg_anim (2.04 s), sym12_win_hat_anim (2 s), wolf (1.46 s)
- **Measured:** bright, vivid, warm and cool mixed, medium contrast, strong highlights · brightness 65% · saturation 68% · contrast 56% · warm 41% / cool 56% · brighter towards: top (15), bottom (13), top-right (6)
- **Palette (measured):** #f2fdf9 light cyan 20%, #faab08 orange 16%, #04aa77 cyan 13%, #db5306 orange 10%, #025239 dark cyan 7%, #1cedb3 cyan 7%

### Jackpot coin, Spanish lettering

`spanish_coin` · atlas · 62 parts · largest 500×501 · sheet `sheets/spanish_coin.webp`

- **Role:** The same coin rig with the labels in Spanish (PREMIO instead of JACKPOT), shipped in the English desktop set; not seen in play.
- **Subject:** The same pig-face and mansion coin, wheel coin, counter plate and sparkles; labels GRAND, MAJOR, MINOR, MINI over PREMIO.
- **Style:** Identical to the English coin.
- **Rendering:** Identical construction; only the four label pictures differ (MINI is narrower, 202x138).
- **Colour:** Measured: the same palette as the English coin to the percent (#989898 26%, #f6b927 15%, #fdfbf7 12%, #c2c1c0 12%, #d66a0f 9%, #fced79 8%).
- **Lighting:** Top light, as the English coin.
- **Ambience:** As the English coin.
- **Materials:** Gold and glow.
- **Variants:** One language variant of the coin unit.
- **Motion:** The same 11 animations with the same lengths (1.33 to 3.33 s); the drawn frames match the English coin's frame for frame except the lettering.
- **Construction:** Spine 4.1.24, 19 bones, 23 slots, 62 regions on 2 pages.
- **Notes:** Localised art is packed per language as a whole rig copy rather than as a swappable label; the English session still downloads it.
- **Skeleton (from the file):** Spine 4.1.24 · 19 bones · 23 slots · 179 region, 1 clipping · animations: fs_counter_anim (1.67 s), jackpot_grand (3.33 s), jackpot_major (3.33 s), jackpot_mini (3.33 s), jackpot_mini_coin_ring (2.5 s), jackpot_mini_in (2.71 s), jackpot_minor (3.33 s), jackpot_minor_coin_ring (2.5 s), jackpot_minor_in (2.71 s), jackpot_wheel (3.33 s), particle_coin (1.33 s)
- **Measured:** bright, saturated, warm and cool mixed, medium contrast, strong highlights · brightness 66% · saturation 38% · contrast 48% · warm 46% / cool 4% · brighter towards: top (7)
- **Palette (measured):** #989898 grey 26%, #f6b927 orange 15%, #fdfbf7 light gold 12%, #c2c1c0 grey 12%, #d66a0f orange 9%, #fced79 gold 8%

### Coffins in bone frames (the frame and coffin rig)

`houses` · atlas · 124 parts · largest 291×251 · sheet `sheets/houses.webp`

- **Role:** The frames that sit on reel positions during the four features and the coffins that replace them at the end. The client's Information page states it: WHITE, RED and GOLD BONE FRAMES are added or upgraded on positions, and at the end of the feature each is replaced by COFFIN 1, 2 or 3, which reveals and awards a prize. Not seen in play in this run.
- **Subject:** Three tiers: a frame of white bones with ivory skulls at the corners around a plain wooden coffin with a small cross badge; red bones and red skulls around a red lacquered coffin with a gold cross; gold bones and gold skulls around a black stone coffin with a gold cross shield. Each coffin opens on a backing of wood, red leather or black marble.
- **Style:** Toy-like gothic: bones and skulls are rounded and clean, the coffins are simple hexagons with one emblem each, the same cartoon finish as the symbols.
- **Rendering:** Built from many small painted parts (bones in four pieces per side, four skulls, coffin base, lid, emblem, backing) moved by 67 bones, plus 23-frame sequences in which each coffin bursts into fire, and a 15-frame glow on the gold frame.
- **Colour:** Measured: highlights and pale bone (#fdfaef 17%, #ecddb1 7%), dark brown (#281712 13%), gold (#bd8011 9%) and the reds of the second tier (#dd2b0c 9%, #681911 7%, #be4038 5%, #82331e 4%); warm (98% of coloured pixels).
- **Lighting:** Top light (10 parts lit from the top, 5 from the top-left) with glossy highlights on lacquer and gold; the frames get a hot orange glow when highlighted.
- **Ambience:** Prize-like rather than frightening: the coffins read as treasure chests in Halloween dress.
- **Materials:** Bone, polished gold, red lacquer, painted wood, black marble and stone, leather.
- **Variants:** Three tiers (A white, B red, C gold) in every part. The tier letters and the animation names are Money Mansion's (straw, stick or wood, brick).
- **Motion:** From the drawn frames: a frame builds bone by bone from one skull in 1.29 s (straw_in, stick_in, brick_in); a coffin drops in and its lid swings shut on the backing in 1.25 s (*_house_in); on *_house_out the coffin bursts into white fire and burns away to its backing in 1.25 s; the gold frame pulses with an orange glow (1.04 s).
- **Construction:** Spine 4.1.24, 67 bones, 54 slots (2 screen), 11 animations, 124 regions on 2 pages; parts are small (bones 139x20 and 20x105, skulls 47x46, coffin bases about 118x167, glow frame 227x191).
- **Notes:** Three tiers told apart by one material each (bone, red, gold) on one silhouette is the whole progression system of the features; the pay table and Information page repeat the frames at small size so the rule is learnt from the art.
- **Skeleton (from the file):** Spine 4.1.24 · 67 bones · 54 slots · 44 region, 9 mesh · animations: Brick_house_in (1.25 s), Brick_house_out (1.25 s), brick_in (1.29 s), brick_loop (1.04 s), stick_in (1.29 s), Straw_house_in (1.25 s), Straw_house_out (1.25 s), straw_in (1.29 s), straw_stiatic (0.42 s), Wood_house_in (1.25 s), Wood_house_out (1.25 s)
- **Measured:** mid-tone, saturated, warm, high contrast, strong highlights · brightness 54% · saturation 54% · contrast 76% · warm 98% / cool 1% · brighter towards: top (10), top-left (5), right (2)
- **Palette (measured):** #fdfaef light gold 17%, #281712 black 13%, #bd8011 orange 9%, #dd2b0c red 9%, #ecddb1 light gold 7%, #681911 dark red 7%

### Reel symbols (stills)

`symbols` · atlas · 20 parts · largest 1101×371 · sheet `sheets/symbols.webp`

- **Role:** The still picture of every reel symbol and the logo, 20 frames in one sheet. The real screens show them on the 5x3 see-through reels, a cell about 144 px wide at 1280x720; the pay table names the three pigs PIGGY 1 to 3, the CAT and the CANDLE, and the royals ACE to NINE.
- **Subject:** Three monster pigs (a green Frankenstein pig with neck bolts, a stitched scar and a flat-top haircut on an orange backing; a pig in a sack mask holding an axe, in blue dungarees; a skeleton pig rising from a grave marked PIG on straw), a black cat with green eyes on a pale moon disc, a lit wax candle, a carved jack-o'-lantern with a pig's snout (with and without a purple halftone backing), a parchment WILL with a pig seal, three coffins (plain wood, red lacquer with a gold cross, black stone with a gold cross shield), the grey wolf in a gold frame, and six royals 9, 10, J, Q, K, A, the four high ones each with one small Halloween prop (a spider on J, a bat on Q, a skull on K, a kitchen knife on A).
- **Style:** Cartoon Halloween take on the Three Little Pigs: the pigs are dressed as horror-film monsters but stay round and friendly, the props are chunky and simplified, and the royals are heavy serif letters with one prop each.
- **Rendering:** Smooth digital painting with airbrushed gradients, a dark outline and a light rim so each picture lifts off the dark reel panel. The pumpkin, the wolf and the first pig carry a square backing; the cat sits on a round moon; the rest are cut to their silhouette.
- **Colour:** Measured over the sheet: dark plum-grey and near-black lead (#40363b 9%, #0f1116 9%), then parchment beige (#dbc69f 8%), a dark teal (#0d505a 6%) and golds (#f5e463 6%, #eda811 5%, #f7ea12 4%); saturated (59%) and high contrast (81%). The royals are one orange-to-red gradient with a dark rim, so the set is read by subject and backing rather than by letter colour.
- **Lighting:** Top light on most pieces (8 of 10 measured lit from the top), with hot highlights on the pumpkin, the candle flame and the coffins' gold. The pumpkin glows from inside.
- **Ambience:** Spooky but friendly: a children's Halloween party more than horror, with the glowing pumpkin as the loudest piece on the board.
- **Materials:** Waxy pumpkin skin, candle wax, parchment and sealing wax, lacquered and plain wood, black stone and gold for the coffins, cloth sacking, bone, straw, matte pig skin, fur for the cat and the wolf.
- **Variants:** The pumpkin in two states (sym_hat with its purple backing, sym_hat_withoutbg). The three coffins keep Money Mansion's file names (sym_straw_house, sym_woodhouse, sym_brickhouse) and the cat and candle keep sym_toolbox and sym_cones.
- **Motion:** None in this unit: these are stills. The pumpkin, the WILL and the wolf have their own rig (symbolanimations); the coffins move in the houses rig. On the real screens a win names its ways in a dark strip across the reels ('8 WAYS PAY $1.60') and the wolf's cell turns into a howling-wolf silhouette on a red moon.
- **Construction:** One 'Red 7 Exporter' sprite sheet on one page, 20 frames each stored at 236x236 (the logo 1101x371). Every frame name is the Money Mansion symbol's name: the symbols were re-drawn into the same slots (inference from the names).
- **Notes:** The pay table states that the WILD (the wolf) substitutes for all symbols except BONUS and PUMPKIN and appears only on reels 2 to 4; the loading card states that 6 pumpkins award the free spins. That the WILL is the BONUS symbol is inference.
- **Measured:** mid-tone, saturated, warm and cool mixed, high contrast, hard-edged · brightness 50% · saturation 59% · contrast 81% · warm 61% / cool 34% · brighter towards: top (8), top-right (1), top-left (1)
- **Palette (measured):** #40363b grey 9%, #0f1116 black 9%, #dbc69f orange 8%, #0d505a dark cyan 6%, #f5e463 gold 6%, #eeece1 light yellow 5%


## Characters

Mascots and full-figure character art, as skeletons and as painted poses.

### Ghost Pig with pumpkins

`hat_pig` · atlas · 17 parts · largest 248×286 · sheet `sheets/hat_pig.webp`

- **Role:** The Ghost Pig of the base game, which rises behind the top of a reel carrying one to three pumpkins. Seen on the real screens: a ghost pig peeks over reel 1 with three pumpkins stacked on its head and another over reel 3 with one; the pay table states that during the base game GHOST PIG(s) may appear over any number of reels.
- **Subject:** A white sheet-ghost with pink pig ears and snout, big round eyes and a wide open teal mouth, balancing jack-o'-lanterns on its head.
- **Style:** Cute cartoon ghost: soft blob shape, cyan outline, big eyes, the friendliest figure in the game.
- **Rendering:** Built from 17 pieces mostly as meshes (27 of 30 attachments), deformed for squash, stretch and blinks; the pumpkins are full painted pieces with a separate glow stroke.
- **Colour:** Measured: pale ice blue (#b7e2f6 46%, #ecf6fa 9%) with a teal outline (#078791 4%), pinks for ears and snout (#f893a4 7%, #f55451 5%), and pumpkin orange (#f9a624 4%); the #fdfa2e 12% is the solid yellow stroke piece behind the pumpkin, used as its glow.
- **Lighting:** Soft and even with a cool inner glow; light direction is not marked (one part each from bottom, top-left, top).
- **Ambience:** Playful: the ghost grins and bounces under its stack of pumpkins.
- **Materials:** Translucent sheet cloth, pumpkin skin.
- **Variants:** Single, double and triple pumpkin stacks, each with entry, blink, bounce, rise and exit.
- **Motion:** From the drawn frames: a pumpkin pops up, the ghost's head follows behind it (0.33 to 0.87 s), it blinks (0.67 to 1.0 s), bounces with the stack squashing and stretching (0.97 s), rises to show its open mouth (0.83 s) and sinks back down (0.57 to 1.0 s). 19 animations from 0.33 to 1.0 s.
- **Construction:** Spine 4.1.24, 28 bones, 28 slots, 17 regions on one page (body 248x286, arm 166x311, pumpkin 151x111). The rig keeps Money Mansion's name and animation names (hat_pig, SingleHat, doubleHat, ThreeHat), where a pig rose with hard hats.
- **Notes:** One rig carries one, two or three pumpkins by animation rather than by three rigs; the count of pumpkins it brings matters to the free-spins trigger (inference from the loading card's 6 pumpkins).
- **Skeleton (from the file):** Spine 4.1.24 · 28 bones · 28 slots · 1 clipping, 27 mesh, 2 region · animations: doubleHat_A_Entry (0.83 s), doubleHat_B_blink (1 s), doubleHat_C_Up (0.83 s), doubleHat_D_Blink (1 s), doubleHat_E_Exit (1 s), doubleHat_F_bounce (0.97 s), SingleHat_A_Entry (0.33 s), SingleHat_B_Entry (0.87 s), SingleHat_C_blink (0.67 s), SingleHat_D_bounce (0.97 s), SingleHat_E_pigUp (0.83 s), SingleHat_F_Blink (1 s), SingleHat_G_Down (0.57 s), ThreeHat_A_Entry (0.83 s), ThreeHat_B_Blink (0.83 s), ThreeHat_C_Entry (0.83 s), ThreeHat_D_Blink (1 s), ThreeHat_E_Down (1 s), ThreeHat_F_Bounce (0.97 s)
- **Measured:** bright, saturated, warm and cool mixed, medium contrast, hard-edged, strong highlights · brightness 77% · saturation 45% · contrast 36% · warm 36% / cool 64% · brighter towards: bottom (1), top-left (1), top (1)
- **Palette (measured):** #b7e2f6 light cyan 46%, #fdfa2e gold 12%, #ecf6fa light cyan 9%, #f893a4 light red 7%, #f55451 red 5%, #f9a624 orange 4%

### The Big Bad Wolf (main rig)

`wolf` · atlas · 297 parts · largest 461×832 · sheet `sheets/wolf.webp`

- **Role:** The wolf as a character: he rises, grins, puffs his cheeks, blows and howls. On the real screens he appears only as the WILD symbol on reels 2 to 4; his blowing was not seen in play in this run.
- **Subject:** A grey cartoon wolf with yellow eyes, a black nose and a sly grin, seen from the chest up: rising out of a white glow, puffing out his cheeks, turning his head to blow, howling with his snout raised, with paws and wind streaks as separate pieces.
- **Style:** Classic cartoon villain in the manner of television animation: big head, expressive brows, clean outlines.
- **Rendering:** Whole drawn frames played inside the rig: eight 'BLOW ANIMATION' sequences of 7 to 83 frames, a 31-frame howl, a 48-frame wind loop and a 15-frame paw sequence, each frame a fully shaded cel with a soft airbrushed body and a light rim. The rig only places, fades and swaps them.
- **Colour:** Measured: almost colourless (saturation 2%): greys (#a6a7a6 42%, #646464 25%, #2b2b2a 6%) and near-whites (#f6f7ef 20%, #d7dbd1 6%); the only colour is the yellow of the eyes and the red of the open mouth. The drawn frames are grey as well, so the grey is not a runtime tint of white art.
- **Lighting:** Top and top-right light (148 and 78 parts), a pale rim all round, and a white glow pooled under the body where he rises.
- **Ambience:** Smug menace played for laughs: the wolf is the comic villain of the series.
- **Materials:** Fur in broad shaded locks, a glossy nose, cartoon teeth and tongue.
- **Variants:** Several blow takes (W_blowa to W_blowi, with a reversed one), an entry, a howl, an eye blink, wind and blow lines. The Grand wolf is a separate, smaller rig (next unit).
- **Motion:** From the drawn frames: a tuft of fur pokes out of the glow, the head rises and settles into a grin (W_blowa, 2.1 s); the cheeks puff, the head turns aside and blows (W_blowb to W_blowd, 0.27 to 0.37 s each); the grin loops with blinks (W_blowh, 2.97 s); the snout lifts into a howl with an open red mouth (W_blow_In, 0.7 s; wolf_howl, 1.43 s); wind lines swirl in a ring (3.2 s). 16 of 17 animations draw; 'bush' is empty.
- **Construction:** Spine 4.1.24, 16 bones, 15 slots, 297 regions on 12 atlas pages (the largest frame 461x832). The animation names are Money Mansion's wolf's one for one.
- **Notes:** Where Money Mansion's wolf was blue-violet, this one is grey; the frames' poses, names and counts follow the same rig (inference: the same animation re-coloured or re-drawn for the haunted theme).
- **Skeleton (from the file):** Spine 4.1.24 · 16 bones · 15 slots · 14 region, 1 clipping · animations: bush (0 s), Wind (3.2 s), Wind_blow_line (1.6 s), wolf_howl (1.43 s), W_blowa (2.1 s), W_blowa01 (2.1 s), W_blowah01 (1.9 s), W_blowb (0.27 s), W_blowc (1.67 s), W_blowd (0.37 s), W_blowe (0.33 s), W_blowf (0.27 s), W_blowg_play_reverse (0.33 s), W_blowh (2.97 s), W_blowi (1 s), W_blow_In (0.7 s), W_Eye_blink (0.27 s)
- **Measured:** bright, muted, neutral, high contrast, hard-edged, strong highlights · brightness 63% · saturation 2% · contrast 78% · warm 73% / cool 12% · brighter towards: top (148), top-right (78), left (1)
- **Palette (measured):** #a6a7a6 grey 42%, #646464 grey 25%, #f6f7ef light green 20%, #d7dbd1 grey 6%, #2b2b2a grey 6%

### The Grand wolf

`wolf1-grand` · atlas · 220 parts · largest 435×723 · sheet `sheets/wolf1-grand.webp`

- **Role:** A shorter copy of the wolf that peeks over an edge with his paws on it, named for the GRAND prize; not seen in play in this run.
- **Subject:** The same grey wolf, chest-up behind a ledge with both front paws over it, turning his head and grinning.
- **Style:** Identical to the main wolf.
- **Rendering:** Drawn frames inside the rig, as the main wolf: five blow sequences (7 to 83 frames), wind (48) and paws (15).
- **Colour:** Measured: greys (#a7a9a7 41%, #646464 28%, #302f2f 4%) and near-whites (#f5f7ed 18%, #d7dbd1 6%), saturation 2%; yellow eyes are the only colour.
- **Lighting:** Top and top-right (100 and 50 parts), the same pale rim.
- **Ambience:** The villain claiming the top prize (inference from the name).
- **Materials:** Fur, nose and claws as the main wolf.
- **Variants:** Six animations: W_Grand_a to W_Grand_e and Wind.
- **Motion:** From the drawn frames: paws appear first, then the head rises behind them and grins (W_Grand_a, 1.97 s); a quick head turn (0.37 s, one played in reverse); a sideways blow with whisker-like blow lines (1.67 s); a grinning loop with blinks (2.97 s).
- **Construction:** Spine 4.1.24, 10 bones, 9 slots, 220 regions on 8 pages, largest frame 435x723.
- **Notes:** A whole rig copy for one prize tier; Money Mansion shipped two of them (Major and Grand), this game one. The extra paw pieces are the only new drawing here (inference).
- **Skeleton (from the file):** Spine 4.1.24 · 10 bones · 9 slots · 8 region, 1 clipping · animations: Wind (3.2 s), W_Grand_a (1.97 s), W_Grand_b_reverse (0.37 s), W_Grand_c (1.67 s), W_Grand_d (0.37 s), W_Grand_e (2.97 s)
- **Measured:** bright, muted, neutral, high contrast, hard-edged, strong highlights · brightness 62% · saturation 2% · contrast 75% · warm 80% / cool 9% · brighter towards: top (100), top-right (50), left (1)
- **Palette (measured):** #a7a9a7 grey 41%, #646464 grey 28%, #f5f7ed light yellow 18%, #d7dbd1 light green 6%, #302f2f grey 4%, #0c0609 black 2%


## Logo and title

The game's own wordmark.

### Game logo (animated)

`game_logo` · atlas · 76 parts · largest 1956×1021 · sheet `sheets/game_logo.webp`

- **Role:** The logo at the top right of the base game, and on the loading cards and menu. Seen on every real screen.
- **Subject:** HUFF in riveted yellow planks on a purple base, the hazard-tape N', PUFF in glossy blue bubble letters, and HAUNTED MANSION in tall slime-green-and-yellow horror letters with cobwebs between them and green slime dripping from the H and the M.
- **Style:** Series logo kept from the Huff N' Puff games on top, with a horror-film title underneath.
- **Rendering:** Painted lettering with bevels, outlines and dark rims; the HAUNTED MANSION title is a 72-frame drawn sequence so the slime drips run frame by frame.
- **Colour:** Measured: dark teal and near-black of the title's outline and shadow (#075258 18%, #051015 15%), acid yellows (#f6fb15 10%, #f0eb5b 8%), the plank beige (#e0c08a 6%), teal (#0a998f 4%) and blue (#0d39be 4%); very high contrast (90%).
- **Lighting:** Top light on the plank and bubble letters; the slime title is lit flat with a glow.
- **Ambience:** Fun-house horror: dripping B-movie letters under the friendly series name.
- **Materials:** Wooden planks and rivets, glossy plastic bubble, hazard tape, slime, cobweb.
- **Variants:** One loop.
- **Motion:** From the drawn frames: in a 2.67 s loop a green drip runs down from the H, a pink-white cobweb glint crosses the gap, and a second drip falls from the M.
- **Construction:** Spine 4.1.24, 7 bones, 5 slots, one animation, 76 regions on 20 pages; the title frames are 1956x1021 or 1956x419, HUFF 670x348, PUFF 577x305.
- **Notes:** Keeping the series name in its fixed form and changing only the subtitle style is how the series brands each spin-off.
- **Skeleton (from the file):** Spine 4.1.24 · 7 bones · 5 slots · 5 region · animations: logo_loop (2.67 s)
- **Measured:** mid-tone, vivid, warm and cool mixed, high contrast, hard-edged, strong highlights · brightness 47% · saturation 69% · contrast 90% · warm 35% / cool 57% · brighter towards: top (3)
- **Palette (measured):** #075258 dark cyan 18%, #051015 black 15%, #f6fb15 gold 10%, #f0eb5b gold 8%, #e0c08a orange 6%, #0a998f cyan 4%

### Loading cards and load bar

`loading` · atlas · 10 parts · largest 1089×629 · sheet `sheets/loading.webp`

- **Role:** The pictures of the three loading cards, seen on the real screens: '6 [pumpkin] AWARDS THE FREE SPINS!', '[torch] OR [hammer] YOUR WAY TO WINNINGS!' and 'WIN MULTIPLE JACKPOTS!', with the logo, the Light & Wonder mark and the load bar.
- **Subject:** A tilted reel board full of glowing pumpkins among the symbols; a burning torch over a red brick tile and a claw hammer over a blue boarded tile, with white impact flashes; the four jackpot words stacked in coloured plaques; the logo; small torch and hammer icons; the load bar and its cover; a blue footer strip.
- **Style:** Marketing cards in the game's own cartoon style, each one picture and one line.
- **Rendering:** Painted pieces with glows and white flash shapes; the load bar is a striped orange fill.
- **Colour:** Measured: dark blue (#0d2b3d 22%, #06488b 10%, #1368c1 3%) with whites (#f2f9f1 8%), gold (#f4bc11 6%), pale cyan (#96f4f5 5%) and cream (#f8de9a 4%).
- **Lighting:** Glows around the pumpkins and the tool icons; top light on the plaques.
- **Ambience:** An inviting sales pitch for the features before play.
- **Materials:** Pumpkin, fire, steel and wood of the hammer, brick, boards and nails, enamel plaques.
- **Variants:** Three cards plus small icons of the torch and hammer.
- **Motion:** On the real screens the cards slide in turn while the bar fills; the last card shows CLICK ANYWHERE TO CONTINUE.
- **Construction:** One 'Red 7 Exporter' sheet on one page, 10 frames from 491x30 to 1920x158 (the cards about 743x820 to 1089x629).
- **Notes:** The torch and hammer replace Money Mansion's paint brush and hammer on the same card layout, on a red brick tile and a blue boarded tile.
- **Measured:** mid-tone, vivid, warm and cool mixed, high contrast, strong highlights · brightness 46% · saturation 66% · contrast 72% · warm 43% / cool 51% · brighter towards: top (2), left (1)
- **Palette (measured):** #0d2b3d dark blue 22%, #06488b dark blue 10%, #f2f9f1 light green 8%, #f4bc11 gold 6%, #96f4f5 light cyan 5%, #f8de9a light orange 4%


## Win celebrations and banners

Big-win tiers, feature intro and outro banners, prize bursts.

### Jackpot award effects

`jackpot_tally_fx` · atlas · 99 parts · largest 1869×1392 · sheet `sheets/jackpot_tally_fx.webp`

- **Role:** What plays when the Grand or Major is won (inference from the names): a burst on the meter, a rotating sunburst and the panel; not seen in play.
- **Subject:** A rotating sunburst (orange for Grand, blue for Major), puff-cloud explosions in yellow or white-blue with sparks, the red plank GRAND panel and the blue MAJOR panel with and without their word, a yellow outline of the mansion, particles and a dark patch.
- **Style:** Cartoon explosions and casino sunbursts.
- **Rendering:** A grey ray card tinted by the rig, panel sequences of 12 frames, blast sequences of 16 frames and particle loops, with additive and screen slots and two clipping masks.
- **Colour:** Measured: black (#0d0203 26%), white flash (#fafcf7 21%), the grey ray card (#9c9b9a 18%) and the Grand reds (#5a0c0c 9%, #a22120 9%) with yellow (#fff21b 5%).
- **Lighting:** Emissive bursts and rays.
- **Ambience:** A loud, bright pay-off.
- **Materials:** Light, smoke puffs, painted wood.
- **Variants:** Grand and Major versions; left and right blasts.
- **Motion:** From the drawn frames: the burst swells from a dot into a puff cloud with sparks and scatters in 0.5 s (0.4 s for one side); the sunburst turns slowly in a 66.67 s loop; a particle loop runs 0.83 s.
- **Construction:** Spine 4.1.24, 18 bones, 30 slots (5 screen, 2 additive), 9 animations, 99 regions on 5 pages; the largest part is the mansion outline (1869x1392). The rig's bone names and animation names equal Money Mansion's.
- **Notes:** A shared effect rig re-coloured to the game's plank panels.
- **Skeleton (from the file):** Spine 4.1.24 · 18 bones · 30 slots · 2 clipping, 85 region · animations: Dark patch (0 s), Grand_bg_anim (66.67 s), grand_meter_blast_l2 (0.5 s), grand_meter_blast_main (0.5 s), Major_bg_anim (66.67 s), major_meter_blast_l (0.5 s), major_meter_blast_r (0.4 s), mansion_highlight (0 s), particle (0.83 s)
- **Measured:** mid-tone, saturated, warm and cool mixed, medium contrast, strong highlights · brightness 45% · saturation 40% · contrast 26% · warm 44% / cool 13% · brighter towards: top (15), top-right (8), bottom-right (5)
- **Palette (measured):** #0d0203 black 26%, #fafcf7 light green 21%, #9c9b9a grey 18%, #5a0c0c dark red 9%, #a22120 red 9%, #fff21b gold 5%

### Big win: Ghost Pig, coffins, tombstone and wolf

`newbigwin` · atlas · 257 parts · largest 806×941 · sheet `sheets/newbigwin.webp`

- **Role:** The big-win presentation; no big win came in this run's play, so it rests on the files and the drawn frames.
- **Subject:** A large Ghost Pig, a tombstone with a carved skull that springs up, the three coffins (wood, red, black and gold) that fly in and burn away, and the grey wolf rising out of a white glow, grinning, blowing and howling, with swirling wind lines.
- **Style:** The same cartoon cast as the base game at full-screen size.
- **Rendering:** The ghost is built from large mesh pieces (body 806x941, arm 573x1039); the wolf plays whole drawn frames (howl 49, blow 54, loop 30); the coffins' burning is a 22-frame sequence per tier.
- **Colour:** Measured: almost colourless (saturation 4%): greys (#a5a6a5 37%, #656666 21%, #242222 8%) and whites (#f5f7f3 24%, #d0dad8 7%), because the wolf's grey frames fill most of the pages; the ghost's ice blue, pink and teal and the coffins' colours are a small share.
- **Lighting:** Top-right and top (70 and 62 parts); the wolf rises from a pool of white light.
- **Ambience:** A celebration staged as a fright: the villain looms, the pig grins, the prizes burn up in a flash.
- **Materials:** Sheet cloth, fur, stone, wood, lacquer, gold, fire.
- **Variants:** Animation names for a purple, a blue and a green pig (in, loop, out); only the purple pig's draw, the blue and green ones are empty (0 s). The ghost is the 'purple pig'.
- **Motion:** From the drawn frames: the tombstone pops up and settles (0.33 s); the ghost pig rises, grins and sways (in 0.47 s, loop 1.47 s, out 0.87 s); the coffins grow in from a point (0.83 s) and burn to embers (0.8 s); the wolf rises from the glow, turns to blow and grins (wolf_in 5.47 s, wolf_loop 2.5 s); wind lines circle for 2 s.
- **Construction:** Spine 4.1.24, 19 bones, 19 slots, 16 animations (10 draw), 257 regions on 9 pages.
- **Notes:** Money Mansion's big win had three pigs; this one keeps three pig animation sets and fills one with the ghost (inference from the empty animations): a cheaper re-dress of a shared presentation.
- **Skeleton (from the file):** Spine 4.1.24 · 19 bones · 19 slots · 1 clipping, 11 region, 7 mesh · animations: blue_pig_in (0 s), blue_pig_loop (0 s), blue_pig_out (0 s), bushesh (0.33 s), bushesh_static (0 s), green_pig_in (0 s), green_pig_loop (0 s), green_pig_out (0 s), house_in (0.83 s), house_out (0.8 s), purple_pig_in (0.47 s), purple_pig_loop (1.47 s), purple_pig_out (0.87 s), wind (2 s), wolf_in (5.47 s), wolf_loop (2.5 s)
- **Measured:** bright, muted, neutral, high contrast, hard-edged, strong highlights · brightness 64% · saturation 4% · contrast 80% · warm 55% / cool 23% · brighter towards: top-right (70), top (62), bottom-left (7)
- **Palette (measured):** #a5a6a5 grey 37%, #f5f7f3 light green 24%, #656666 grey 21%, #242222 grey 8%, #d0dad8 grey 7%

### Feature plaques

`tally` · atlas · 40 parts · largest 946×947 · sheet `sheets/tally.webp`

- **Role:** The plaques that announce the four features, whose names this game's rules use (FREE SPINS, TORCH-UP, HALLOWEEN, GRAVEYARD) and the HAUNTED MANSION FEATURE; not seen in play.
- **Subject:** Tombstone-shaped plaques with bat wings and scroll ends, standing in grass: gold with a coffin on top for GRAVEYARD FEATURE, purple with a skull for HALLOWEEN FEATURE, red with a skull for TORCH-UP FEATURE, and a smaller green one with a skull for HAUNTED MANSION FEATURE that gets a cyan electric outline.
- **Style:** Cartoon gothic signage, bevelled and glossy, lettered in an orange horror face.
- **Rendering:** Painted plaques and title pictures, a 28-frame sequence of the green plaque shattering, and a glow outline.
- **Colour:** Measured: greens of the Haunted Mansion plaque (#1d470e 39%, #4e8a2f 14%, #61f65a 5%), brown and gold (#93510a 8%, #f6c63e 2%), purple (#291a5d 7%) and dark red (#59100a 5%).
- **Lighting:** Top light (28 parts) with gold rims; the green plaque glows when it breaks.
- **Ambience:** A theatrical announcement in the style of a horror-show marquee.
- **Materials:** Carved stone, bat wings, gold, grass, electric glow.
- **Variants:** One colour per feature.
- **Motion:** From the drawn frames: the gold GRAVEYARD plaque pulses (0.54 s); the green plaque assembles from broken pieces, flashes a cyan electric outline (1.88 s, also looped) and on the way out glows and shatters (1.08 s). The purple and red plaques are single poses.
- **Construction:** Spine 4.1.24, 11 bones, 8 slots, 7 animations, 40 regions on 2 pages; plaques up to 987x848.
- **Notes:** The animation names (Door_feature, hammer_feature, wheel_intro) are Money Mansion's feature names; here they carry the new features' plaques (inference), and a single plaque shape with four colours names four features.
- **Skeleton (from the file):** Spine 4.1.24 · 11 bones · 8 slots · 16 region · animations: Door_feature (0.54 s), Door_feature_blur (0 s), hammer_feature (0 s), hammer_feature2 (0 s), wheel_intro (1.88 s), wheel_intro_loop (1.88 s), wheel_outro (1.08 s)
- **Measured:** mid-tone, vivid, warm and cool mixed, medium contrast · brightness 38% · saturation 73% · contrast 56% · warm 24% / cool 44% · brighter towards: top (28)
- **Palette (measured):** #1d470e dark green 39%, #4e8a2f green 14%, #93510a brown 8%, #291a5d dark blue 7%, #61f65a green 5%, #59100a dark red 5%

### Big-win backdrop pieces

`bigwin_assets` · atlas · 3 parts · largest 1100×1100 · sheet `sheets/bigwin_assets.webp`

- **Role:** Backdrop pieces for the big win (inference from the folder): a cyan ray burst, a strip of bushes and gravestones, and one bush.
- **Subject:** A round burst of cyan rays; a 1926 px wide silhouette strip of dark bushes and gravestones; a dark green bush.
- **Style:** Painted scenery in the backdrop's style, with a graphic ray burst.
- **Rendering:** Soft painted strips and a glow burst for an additive layer.
- **Colour:** Measured: dark teal-black (#072026 33%, #2c4548 14%) and cyan glow (#55c8d9 30%, #97f6f8 7%, #299097 5%, #f2fefe 11%); cool (97%).
- **Lighting:** The burst is emissive; the scenery is unlit silhouette.
- **Ambience:** A graveyard at night lit by a cyan flash.
- **Materials:** Foliage, stone, light.
- **Variants:** None.
- **Motion:** None in this unit (stills moved by the client).
- **Construction:** One sheet, 3 frames: rays 1100x1100, garden 1926x468, bush 608x278.
- **Notes:** The strip shows bushes and gravestones like the backdrop's, so the big win keeps the graveyard setting.
- **Measured:** mid-tone, saturated, cool, medium contrast, strong highlights · brightness 47% · saturation 59% · contrast 41% · warm 0% / cool 97% · brighter towards: top-right (2)
- **Palette (measured):** #072026 black 33%, #55c8d9 cyan 30%, #2c4548 dark cyan 14%, #f2fefe light cyan 11%, #97f6f8 light cyan 7%, #299097 cyan 5%

### Fireworks

`bigwin_firework` · atlas · 140 parts · largest 331×331 · sheet `sheets/bigwin_firework.webp`

- **Role:** Firework bursts for the big win (inference from the folder); not seen in play.
- **Subject:** Bursts of sparks in yellow, blue, green and red.
- **Style:** Generic particle bursts.
- **Rendering:** Four 35-frame sequences of sparks on transparency.
- **Colour:** Measured: one hue per burst: orange-yellow (#ff9504 23%, #ffde18 3%), red (#fa0707 11%, #ff4747 2%), blue (#0725fa 11%), green (#11fa05 10%), with white-hot centres (#f2e7dd 11%).
- **Lighting:** Emissive.
- **Ambience:** Festive.
- **Materials:** Light.
- **Variants:** Four colours.
- **Motion:** Each burst expands and fades over 35 frames.
- **Construction:** One sheet on four pages, 140 frames up to 331x331.
- **Notes:** Fireworks in four tier-like colours, not themed to Halloween.
- **Measured:** mid-tone, vivid, warm and cool mixed, medium contrast, glow or soft effect, strong highlights · brightness 59% · saturation 78% · contrast 50% · warm 58% / cool 31% · brighter towards: bottom-left (6), right (4), bottom (2)
- **Palette (measured):** #ff9504 orange 23%, #f2e7dd light orange 11%, #fa0707 red 11%, #0725fa blue 11%, #11fa05 green 10%, #ff5300 orange 4%

### Gold flare behind win digits

`bigwin` · atlas · 24 parts · largest 468×182 · sheet `sheets/bigwin.webp`

- **Role:** A 24-frame flare drawn behind the win amount; not seen on this run's screens (in Money Mansion it was seen behind gold digits).
- **Subject:** A horizontal starburst of gold light with flecks, on black.
- **Style:** Generic glow effect.
- **Rendering:** JPEG frames on black, played with an additive blend (inference from the black ground).
- **Colour:** Measured: golds and browns (#dcaf21 26%, #f9ec64 20%, #a9770f 17%, #71490d 11%) with black (#331f06 12%) and near-white cores (#feffeb 9%); all warm (100%).
- **Lighting:** Emissive.
- **Ambience:** A burst of money light.
- **Materials:** Light.
- **Variants:** One sequence.
- **Motion:** A 24-frame flicker of the flare.
- **Construction:** One 'Red 7 Exporter' sheet; 24 frames of 468x182 on one JPEG page, byte-identical to Money Mansion's.
- **Notes:** Shared across the series unchanged.
- **Measured:** mid-tone, vivid, warm, high contrast, hard-edged, strong highlights · brightness 62% · saturation 72% · contrast 63% · warm 100% / cool 0%
- **Palette (measured):** #dcaf21 gold 26%, #f9ec64 gold 20%, #a9770f brown 17%, #331f06 black 12%, #71490d brown 11%, #feffeb light gold 9%

### Jackpot award backing

`jackpot-tally` · atlas · 2 parts · largest 1000×1000 · sheet `sheets/jackpot-tally.webp`

- **Role:** Planks and wall behind a jackpot award (inference from the folder name 'jackpottallys'); not seen in play.
- **Subject:** A teal-blue wall of painted planks and four rough brown planks laid one above the other (named major_inner_frame).
- **Style:** The game's cartoon carpentry.
- **Rendering:** Painted wood textures.
- **Colour:** Measured: teal (#10475b 65%), brown (#825639 27%, #43231c 3%) and dark navy (#081e31 5%).
- **Lighting:** Flat, slightly lit from below.
- **Ambience:** Boarded-up house.
- **Materials:** Painted planks.
- **Variants:** None.
- **Motion:** None.
- **Construction:** One sheet, 2 frames: wall 1000x1000, frame 894x457.
- **Notes:** Boarded planks echo the hammer tile of the loading card.
- **Measured:** dark, vivid, warm and cool mixed, low contrast · brightness 26% · saturation 75% · contrast 21% · warm 30% / cool 70% · brighter towards: bottom (1)
- **Palette (measured):** #10475b dark cyan 65%, #825639 brown 27%, #081e31 black 5%, #43231c dark red 3%

### Big-win shower particles

`bigwin_particles` · atlas · 4 parts · largest 145×137 · sheet `sheets/bigwin_particles.webp`

- **Role:** The pieces that rain during the big win (inference from the folder): a pig coin, a banknote, a pumpkin and a skull.
- **Subject:** A gold coin with a pig's face, a green banknote with a pig in a roundel and dollar signs, a jack-o'-lantern, a bone-coloured skull.
- **Style:** The game's cartoon symbols as small props.
- **Rendering:** Painted pictures with highlights.
- **Colour:** Measured: gold and orange (#f3b227 22%, #fdec5f 9%, #f9cf0e 5%), pale bone (#f9e9b2 14%, #c5a07f 6%) and the banknote's greens (#63e17f 11%, #059011 5%, #3ecf4a 4%).
- **Lighting:** Top-right highlights.
- **Ambience:** Money with a Halloween twist: skulls and pumpkins fall with the coins.
- **Materials:** Gold, paper, pumpkin, bone.
- **Variants:** Four props.
- **Motion:** None in this unit (single pictures thrown by the client).
- **Construction:** One sheet, 4 frames from 85x123 to 145x137.
- **Notes:** Adding two themed props to the shower is a small change that re-themes a stock effect.
- **Measured:** bright, vivid, warm, high contrast, hard-edged, strong highlights · brightness 66% · saturation 69% · contrast 67% · warm 80% / cool 10% · brighter towards: top-right (1)
- **Palette (measured):** #f3b227 orange 22%, #f9e9b2 light gold 14%, #63e17f green 11%, #fdec5f gold 9%, #c5a07f orange 6%, #f9cf0e gold 5%


## Effects

Frame sequences, glows, particles and transitions.

### Feature transition: spattered hazard tape

`fstally` · atlas · 7 parts · largest 2130×496 · sheet `sheets/fstally.webp`

- **Role:** The transition into a feature, in landscape and portrait versions; not seen in play.
- **Subject:** Two strips of yellow and black hazard tape spattered with dark blotches, unrolled from a gold roll, with a small star.
- **Style:** The series' caution-tape transition, dirtied for the haunted theme.
- **Rendering:** Tape strips as meshes with clipping masks so they unroll, a spatter overlay ('blood' in the file names) and a screen-blended star.
- **Colour:** Measured: black (#040404 32%) and dark olive spatter (#373019 22%) with tape yellows (#edc332 20%, #fef877 15%, #feffb5 3%) and grey (#4b4b47 6%).
- **Lighting:** A gloss band along the tape.
- **Ambience:** A warning sign gone grimy: comic danger.
- **Materials:** Plastic tape, stains.
- **Variants:** Landscape and portrait, 1.75 s each.
- **Motion:** From the drawn frames: a roll runs across the screen laying one strip at a slant, a second strip follows below, and both settle while a star twinkles.
- **Construction:** Spine 4.1.24, 25 bones, 20 slots, 2 animations, 7 regions on one page (strips 2130x496 and 1692x502). Bone and animation names equal Money Mansion's.
- **Notes:** Re-dressing a shared transition takes one spatter texture.
- **Skeleton (from the file):** Spine 4.1.24 · 25 bones · 20 slots · 13 region, 2 clipping, 4 mesh · animations: transition_landscape (1.75 s), transition_portrait (1.75 s)
- **Measured:** mid-tone, saturated, warm, high contrast, strong highlights · brightness 40% · saturation 42% · contrast 69% · warm 86% / cool 0% · brighter towards: top-left (1)
- **Palette (measured):** #040404 black 32%, #373019 brown 22%, #edc332 gold 20%, #fef877 gold 15%, #4b4b47 grey 6%, #feffb5 light gold 3%

### Haunted double door

`door` · atlas · 41 parts · largest 1913×1080 · sheet `sheets/door.webp`

- **Role:** A double door that opens, shakes and closes, played over a reel area or the mansion (inference); the feature plaque named 'Door_feature' is the GRAVEYARD FEATURE's, so the door likely belongs to it (inference). Not seen in play.
- **Subject:** Tall double doors of red-brown wood with peeling green paint and round green handles.
- **Style:** Weathered painted wood in the cartoon style, more textured than the rest.
- **Rendering:** A 40-frame drawn sequence of the doors swinging (frames from 658x907 to 1913x1080), placed by a tiny rig.
- **Colour:** Measured: dark red-brown (#4f3d3e 87%) with green-grey paint (#6a6f5f 7%) and a lighter red (#94493d 4%); warm (92%).
- **Lighting:** Top light (37 parts).
- **Ambience:** A creaking door of a haunted house.
- **Materials:** Old wood, flaking paint, verdigris handles.
- **Variants:** Anticipation (0.4 s), open with glow (0.2 s and a loop), close (0.53 s).
- **Motion:** From the drawn frames: the doors rattle half open and shut (anticipation), swing outward until edge-on (open), and swing back closed (close).
- **Construction:** Spine 4.1.24, 4 bones, 2 slots, 4 animations, 41 regions on 34 pages, most pages holding one drawn frame.
- **Notes:** Money Mansion's door was gold; the rig's slot count and animation names differ, so this door was re-built, not only re-skinned.
- **Skeleton (from the file):** Spine 4.1.24 · 4 bones · 2 slots · 2 region · animations: door_anticipation_without mask (0.4 s), door_close (0.53 s), door_open_WithGlow (0.2 s), door_open_WithGlow_loop (0 s)
- **Measured:** dark, saturated, warm, low contrast, hard-edged · brightness 27% · saturation 27% · contrast 24% · warm 92% / cool 6% · brighter towards: top (37), top-left (3)
- **Palette (measured):** #4f3d3e dark red 87%, #6a6f5f grey 7%, #94493d red 4%

### Burning reel column

`touchup-paint_dripping` · atlas · 48 parts · largest 470×968 · sheet `sheets/touchup-paint_dripping.webp`

- **Role:** A reel-tall strip that fills with gold and then burns away, the torch's effect on a reel (inference from the rig name and the drawing); not seen in play.
- **Subject:** A tall rectangle that turns from white to gold with glinting specks and is eaten by fire from the top down to ash.
- **Style:** Flat graphic fire and glow.
- **Rendering:** A 47-frame drawn sequence on 5 pages plus a white shine sheet.
- **Colour:** Measured: gold (#fdc604 78%) with white (#fefef8 10%), light orange (#f3d288 4%), orange flame (#f86719 3%) and ash grey (#ada08d 3%).
- **Lighting:** Emissive.
- **Ambience:** Magic fire sweeping a reel.
- **Materials:** Fire, ash, gold light.
- **Variants:** From the bottom and from the top (3.67 s each).
- **Motion:** From the drawn frames: a white column fades in, turns gold with sparkles, then catches fire at one end and burns to ash.
- **Construction:** Spine 4.1.24, 4 bones, 3 slots, 2 animations, 48 regions on 5 pages; frames up to 470x968.
- **Notes:** In Money Mansion the same rig poured paint down the reel; here it burns it.
- **Skeleton (from the file):** Spine 4.1.24 · 4 bones · 3 slots · 2 region, 1 mesh · animations: paint_dripping_fromBottom (3.67 s), paint_dripping_fromTop (3.67 s)
- **Measured:** bright, vivid, warm, medium contrast, strong highlights · brightness 78% · saturation 84% · contrast 25% · warm 99% / cool 0% · brighter towards: top (10)
- **Palette (measured):** #fdc604 gold 78%, #fefef8 light gold 10%, #f3d288 orange 4%, #f86719 orange 3%, #ada08d orange 3%

### Hammer and reel-frame growth

`hammer` · atlas · 66 parts · largest 2054×1352 · sheet `sheets/hammer.webp`

- **Role:** The hammer of the loading card ('[torch] OR [hammer] YOUR WAY TO WINNINGS!') and the reel frame that grows from 3 to 4 rows with a wall of dust (inference from the names and the drawing); not seen in play.
- **Subject:** A rusty claw hammer with a stained wooden handle and a teal glow, a blue boarded tile with nails, a teal reel frame for 5x3 and 5x4, pale blue dust clouds, white impact sparks.
- **Style:** Painted prop over graphic white impact shapes and puffy cartoon dust.
- **Rendering:** The hammer as a still with glow and blur copies; dust (34 frames), sparks (11) and impact flashes (14) as sequences; one screen slot.
- **Colour:** Measured: pale ice blue (#cfe2ef 56%) of dust and glow and dark teal-black (#012a35 37%) of the frame, white sparks (#fefefe 3%) and blue (#20447a 2%); cool (96%).
- **Lighting:** Emissive sparks and a soft teal glow on the hammer.
- **Ambience:** A comic bang: the hammer strikes, dust bursts up.
- **Materials:** Rusty steel, stained wood, boards and nails, dust.
- **Variants:** Three hits (2.67, 2.0, 1.53 s), an idle (3.67 s), a single bang (0.33 s), anticipation of the tile and the hammer (0.67 s), and the frame growth with and without the hammer (0.97, 0.93 s).
- **Motion:** From the drawn frames: the hammer swings down and back, a white flash bursts with sparks, and on the growth animation dust clouds rise along the top of the reel frame as it grows a row.
- **Construction:** Spine 4.1.24, 12 bones, 14 slots, 11 animations, 66 regions on 2 pages; reel frames 2054x1022 and 2054x1352. Animation names equal Money Mansion's.
- **Notes:** The same hammer rig carries Money Mansion's construction hammer and this rusty one: the prop changed, the action did not.
- **Skeleton (from the file):** Spine 4.1.24 · 12 bones · 14 slots · 15 region · animations: BG_anticipation (0.67 s), Hammer_anticipation (0.67 s), hammer_bang_FX (0.33 s), hammer_bang_on_reelframe_growth (0.97 s), hammer_bang_single (0.33 s), Hammer_Hit (2.67 s), Hammer_Hit2 (2 s), Hammer_Hit3 (1.53 s), Hammer_ideal (3.67 s), reelframe_growth_static (0 s), woithOut_hammer_reelframe_growth (0.93 s)
- **Measured:** mid-tone, saturated, cool, low contrast, strong highlights · brightness 58% · saturation 46% · contrast 16% · warm 0% / cool 96% · brighter towards: top (2), top-left (1)
- **Palette (measured):** #cfe2ef light blue 56%, #012a35 black 37%, #fefefe white 3%, #20447a blue 2%

### Torch (Torch-Up)

`touchup-paint_brush` · atlas · 51 parts · largest 510×789 · sheet `sheets/touchup-paint_brush.webp`

- **Role:** The torch of the loading card and, by its rig, of the TORCH-UP FEATURE (inference: the rig is named touch-up, the feature Torch-Up); not seen in play.
- **Subject:** A burning torch with a wrapped wooden handle; a red brick tile with a white burst in a gold frame; sparkle stars and white flash shapes.
- **Style:** Cartoon fire: flat layered flame shapes, red tips over yellow-white cores.
- **Rendering:** The torch's flame is a 9-frame drawn cycle; stars (26 frames) and flashes (14) are sequences; one additive slot.
- **Colour:** Measured: pale flame yellow (#fefbcb 55%), oranges (#f9b446 16%, #e35924 14%, #f9de89 2%) and dark red tips (#a52222 10%); all warm.
- **Lighting:** The flame is the light: 8 parts lit from the bottom.
- **Ambience:** Lively and warm: the one warm light source in a cool scene.
- **Materials:** Fire, wood, cord, brick, gold.
- **Variants:** Idle (4.0 s), highlight (1.33 s), tile highlight (2.0 s), hold-and-extract (2.67 s) and three flights to the reels (0.83 to 0.87 s).
- **Motion:** From the drawn frames: the flame flickers through its cycle; on 'hold_and_extract' sparks gather and the torch tips; on 'twril_to_reel' the torch spins out and shrinks as it flies towards a reel.
- **Construction:** Spine 4.1.24, 12 bones, 9 slots, 8 animations, 51 regions on 2 pages; torch 510x789.
- **Notes:** Money Mansion's paint brush became a torch with the rig's names unchanged (touchup, paint_brush): the feature was renamed Torch-Up to fit.
- **Skeleton (from the file):** Spine 4.1.24 · 12 bones · 9 slots · 8 region, 1 mesh · animations: hold_and_extract (2.67 s), paint_brush static (0 s), Paint_brush_highlight (1.33 s), Paint_brush_ideal (4 s), Paint_tile_highlight (2 s), twril_to_reel_seq01 (0.87 s), twril_to_reel_seq03 (0.87 s), twril_to_reel_seq04 (0.83 s)
- **Measured:** bright, saturated, warm, medium contrast, strong highlights · brightness 77% · saturation 46% · contrast 47% · warm 100% / cool 0% · brighter towards: bottom (8), bottom-right (1), top (1)
- **Palette (measured):** #fefbcb light gold 55%, #f9b446 orange 16%, #e35924 orange 14%, #a52222 red 10%, #f9de89 light gold 2%

### Wolf's wind with debris

`windbrickc` · atlas · 165 parts · largest 960×540 · sheet `sheets/windbrickc.webp`

- **Role:** A second wind loop that carries clouds of debris, named for bricks (inference: the wolf blowing the coffins away); not seen in play.
- **Subject:** Beige dust clouds and white streaks swirling in a ring.
- **Style:** Flat cartoon dust and speed lines.
- **Rendering:** A 165-frame drawn sequence of 960x540 frames on 23 pages.
- **Colour:** Measured: beige (#b6aa86 63%, #887c5b 6%, #e1d9ba 3%) and white (#fefefd 27%).
- **Lighting:** None.
- **Ambience:** Destruction played for laughs.
- **Materials:** Dust, air.
- **Variants:** One loop.
- **Motion:** Dust clumps and streaks circle and spread over 165 frames.
- **Construction:** One 'Red 7 Exporter' sheet on 23 pages, 165 frames up to 960x540.
- **Notes:** The file name keeps the brick of the series' earlier houses.
- **Measured:** bright, muted, warm, medium contrast, glow or soft effect, strong highlights · brightness 75% · saturation 20% · contrast 26% · warm 81% / cool 0% · brighter towards: left (1)
- **Palette (measured):** #b6aa86 yellow 63%, #fefefd light gold 27%, #887c5b orange 6%, #e1d9ba light yellow 3%

### Coloured glints

`center_particles` · atlas · 5 parts · largest 121×112 · sheet `sheets/center_particles.webp`

- **Role:** Small four-pointed glints in five colours, used by the big win (inference from the folder).
- **Subject:** Cross-shaped star glints in green, red, violet and yellow, and a yellow star.
- **Style:** Generic sparkle.
- **Rendering:** Soft glow sprites.
- **Colour:** Measured: gold (#e8cd5a 36%, #fceb9f 6%), green (#7cff5a 11%), violet (#d956ff 10%), red (#ff4c4b 8%), light pink (#fd9ef7 4%) and white (#f9f6f1 10%).
- **Lighting:** Emissive.
- **Ambience:** Festive.
- **Materials:** Light.
- **Variants:** Five colours.
- **Motion:** None in this unit (single sprites moved by the client).
- **Construction:** One sheet, 5 frames of about 121x112.
- **Notes:** Stock sparkle, coloured per tier.
- **Measured:** bright, saturated, warm and cool mixed, low contrast, glow or soft effect, strong highlights · brightness 74% · saturation 57% · contrast 20% · warm 66% / cool 21%
- **Palette (measured):** #e8cd5a gold 36%, #7cff5a green 11%, #f9f6f1 light orange 10%, #d956ff purple 10%, #ff4c4b red 8%, #fceb9f light gold 6%

### Smoke puff

`freespins_particle` · atlas · 1 parts · largest 191×177 · sheet `sheets/freespins_particle.webp`

- **Role:** One smoke puff for the free spins (inference from the folder).
- **Subject:** A soft beige cloud.
- **Style:** Flat cartoon smoke.
- **Rendering:** One soft-edged sprite.
- **Colour:** Measured: beige (#b7ab85 87%, #867c59 13%).
- **Lighting:** None.
- **Ambience:** Dust and smoke.
- **Materials:** Smoke.
- **Variants:** One.
- **Motion:** None (moved by the client).
- **Construction:** One sprite of 191x177, byte-identical to Money Mansion's.
- **Notes:** Shared across the series unchanged.
- **Measured:** bright, saturated, warm, low contrast, glow or soft effect · brightness 64% · saturation 28% · contrast 19% · warm 100% / cool 0%
- **Palette (measured):** #b7ab85 yellow 87%, #867c59 yellow 13%

### Wolf's wind

`wind` · atlas · 136 parts · largest 960×540 · sheet `sheets/wind.webp`

- **Role:** A full-screen wind loop for the wolf's blow (inference from the names); not seen in play.
- **Subject:** White streaks swirling in a ring with flying yellow shards.
- **Style:** Graphic speed lines.
- **Rendering:** A 136-frame drawn sequence of 960x540 frames on 9 pages, soft-edged.
- **Colour:** Measured: white (#fffffc 70%) and yellow (#fedb05 24%, #fdf1a4 4%, #fce863 3%).
- **Lighting:** None.
- **Ambience:** A gust.
- **Materials:** Air, straw-like shards.
- **Variants:** One loop.
- **Motion:** The streaks circle across the frame over 136 frames.
- **Construction:** One 'Red 7 Exporter' sheet on 9 pages, 136 frames up to 960x540.
- **Notes:** Half-screen frames for a gust are a heavy way to animate wind; a particle system would weigh far less (inference).
- **Measured:** bright, saturated, warm, low contrast, glow or soft effect, strong highlights · brightness 95% · saturation 27% · contrast 10% · warm 82% / cool 0%
- **Palette (measured):** #fffffc light gold 70%, #fedb05 gold 24%, #fdf1a4 light gold 4%, #fce863 gold 3%


## Game interface

Buttons, counters and panels drawn for this game.

### Ghost Pig, pay table picture

`c_pig_sym` · atlas · 1 parts · largest 192×246 · sheet `sheets/c_pig_sym.webp`

- **Role:** The picture of the Ghost Pig on the pay table's BASE GAME page, seen on the real screens.
- **Subject:** The white ghost pig with pink ears and snout, grinning with its teal mouth open, one jack-o'-lantern on its head.
- **Style:** As the Ghost Pig rig, in one pose.
- **Rendering:** One painted picture with a cyan outline glow.
- **Colour:** Measured: pale ice blue (#b4e2f4 38%, #e9f3f9 10%), red-pink (#ef6259 7%), pumpkin gold and orange (#fbc90d 7%, #e7670b 6%, #f29723 3%) and teal (#07828e 6%, #1bc8c7 4%).
- **Lighting:** Soft, from inside the ghost; no direction measured.
- **Ambience:** Friendly.
- **Materials:** Sheet cloth, pumpkin.
- **Variants:** One.
- **Motion:** None.
- **Construction:** One PNG of 192x246.
- **Notes:** The pose matches the rig's 'pig up' pose, so the help picture and the animation agree.
- **Measured:** bright, saturated, warm and cool mixed, medium contrast, hard-edged, strong highlights · brightness 72% · saturation 50% · contrast 59% · warm 50% / cool 50%
- **Palette (measured):** #b4e2f4 light cyan 38%, #e9f3f9 light blue 10%, #ef6259 red 7%, #fbc90d gold 7%, #07828e dark cyan 6%, #e7670b orange 6%

### Prize plates on the mansion (meter rig)

`jackpot_meters` · atlas · 325 parts · largest 1010×867 · sheet `sheets/jackpot_meters.webp`

- **Role:** The plates of multipliers and jackpots laid out on the house: on the real screens red plates X3750, X4000, X750, X2500 and X1250 sit on the roof above the reels, and fainter plates (among them X250, $2,000, X500 and X40) show through the see-through reels.
- **Subject:** Small wooden plank plates in three colours (teal for X5 to X75, blue for X250 to X500, red for X750 to X4000 and X10000) with gold multiplier lettering, the GRAND, MAJOR, MINOR and MINI frames, a gold silhouette of the mansion as a highlighter, glitter and particles.
- **Style:** Cartoon carpentry, as the jackpot plaques: rough planks, nails and cobwebs, bright gold numbers.
- **Rendering:** Painted plates and lettered numbers in a normal and a highlight state, white glow cards and particle sequences (glitter 72 frames, particles 30 and 60, highlight sweeps 47 and 48) on additive and screen slots.
- **Colour:** Measured: dominated by white glow cards (#fdfefe 54%), then golds (#fdd203 9%, #fdde66 5%, #fca802 3%), dark red-black (#170607 6%, #570806 3%), grey (#807e7e 6%) and teal (#33c7bc 3%); the plates themselves are teal, blue and red with gold numbers.
- **Lighting:** Top light on the plates; highlights are added glows and sweeps rather than painted light.
- **Ambience:** A prize board you read off the house before each spin.
- **Materials:** Painted wood, nails, gold lettering, glow.
- **Variants:** Each plate in a resting, a 'day' and a highlighted state, with a stop and a sparkle version; 67 animations from 0 to 2.87 s.
- **Motion:** From the drawn frames: a plate flickers between values and stops (1.67 s, stop 0.83 s), flashes white with sparkles when awarded (1.57 s), red plates pulse a yellow glow (0.83 to 1.67 s), the GRAND and MAJOR frames fill with drifting stars (2.87 s), and the mansion silhouette glows gold (1.67 s). Each animation shows only its own plate.
- **Construction:** Spine 4.1.24, 31 bones, 47 slots (5 screen, 3 additive), 325 regions on 7 pages; plates about 104x34 to 358x150, the mansion highlight 1010x867.
- **Notes:** The multipliers on the plates are the values of the Information page's features (inference: the frames on reel positions win the plate behind them; the rule text seen covers frames and coffins, not the plates).
- **Skeleton (from the file):** Spine 4.1.24 · 31 bones · 47 slots · 78 region, 7 mesh · animations: blue_JP1 (1.67 s), blue_JP1_stop (0.83 s), blue_JP2 (1.67 s), blue_JP2_stop (0.83 s), blue_JP3 (1.67 s), blue_JP3_stop (0.83 s), blue_JP4 (1.67 s), blue_JP4_stop (0.83 s), bottom_jp_01 (1.67 s), bottom_jp_01_day (0 s), bottom_jp_01_stop (0.83 s), bottom_jp_01_stop_sparkle (1.57 s), bottom_jp_02 (1.67 s), bottom_jp_02_day (0 s), bottom_jp_02_stop (0.83 s), bottom_jp_02_stop_sprakle (1.57 s), bottom_jp_03 (1.67 s), bottom_jp_03_day (0 s), bottom_jp_03_stop (0.83 s), bottom_jp_03_stop_sparkle (1.57 s), bottom_jp_04 (1.67 s), bottom_jp_04_Day (0 s), bottom_jp_04_stop (0.83 s), bottom_jp_04_stop_sparkle (1.57 s), bottom_jp_05 (1.67 s), bottom_jp_05_Day (0 s), bottom_jp_05_stop (0.83 s), bottom_jp_05_stop_sparkle (1.57 s), bottom_jp_06 (1.67 s), bottom_jp_06_Day (0 s), bottom_jp_06_stop (0.83 s), bottom_jp_06_stop_sparkle (1.57 s), bottom_jp_07 (1.67 s), bottom_jp_07_Day (0 s), bottom_jp_07_stop (0.83 s), bottom_jp_07_stop_sparkle (1.57 s), bottom_jp_08 (1.67 s), bottom_jp_08_Day (0 s), bottom_jp_08_stop (0.83 s), bottom_jp_08_stop_sparkle (1.57 s), glitter (2.87 s), Grand (1.67 s), Grand_multiplier (2.87 s), Grand_multiplier_loop (2.47 s), Grand_stop (0.83 s), Grand_wall_highlight (1.67 s), JP_01 (1.67 s), JP_01_highlight (0.83 s), JP_02 (1.67 s), JP_02_highlight (0.83 s), JP_03 (1.67 s), JP_03_highlight (0.83 s), JP_04 (1.67 s), JP_04_highlight (0.83 s), JP_05 (1.67 s), JP_05_highlight (0.83 s), j_glow (1.57 s), loop_particle (1.17 s), Major (1.67 s), Major_multiplier_anim (2.87 s), Major_stop (0.83 s), Mini (1.67 s), Mini_sparkle (1.57 s), Mini_stop (0 s), Minor (1.67 s), Minor_sparkle (1.57 s), Minor_stop (0.8 s)
- **Measured:** bright, saturated, warm and cool mixed, low contrast, strong highlights · brightness 78% · saturation 31% · contrast 17% · warm 32% / cool 52% · brighter towards: top (15)
- **Palette (measured):** #fdfefe light green 54%, #fdd203 gold 9%, #170607 black 6%, #807e7e grey 6%, #fdde66 gold 5%, #33c7bc cyan 3%

### Prize plates on the mansion (second meter rig)

`mansion_meters` · atlas · 328 parts · largest 1010×867 · sheet `sheets/mansion_meters.webp`

- **Role:** A second copy of the plate rig with the same 67 animations; which layout the client shows when was not seen (the real screens show one set of plates).
- **Subject:** The same plates, frames and mansion highlighter as the first meter rig, with a separate MAJOR multiplier frame (285x122).
- **Style:** Identical to the first meter rig.
- **Rendering:** Identical technique: painted plates and lettering with glow cards and particle sequences.
- **Colour:** Measured: white glow (#fdfefe 53%), golds (#fdd203 9%, #fdde66 5%, #fca802 3%), dark red-black (#160608 6%, #5b0907 3%), grey (#7f7e7e 6%), teal (#33c7bc 3%).
- **Lighting:** As the first meter rig.
- **Ambience:** As the first meter rig.
- **Materials:** Painted wood, gold lettering, glow.
- **Variants:** The same 67 animation names; the drawn frames differ in the plates' values on some animations (blue_JP2 shows X400 here, X10 and X400 in the first rig).
- **Motion:** From the drawn frames: the same flicker, stop, sparkle and glow animations as the first rig, the MAJOR frame filling with drifting stars (2.87 s).
- **Construction:** Spine 4.1.24, 34 bones, 51 slots (5 screen, 3 additive), 328 regions on 7 pages.
- **Notes:** Money Mansion shipped one meter rig; this game ships two near-identical ones (inference: one per feature layout, not checked in play).
- **Skeleton (from the file):** Spine 4.1.24 · 34 bones · 51 slots · 83 region, 7 mesh · animations: blue_JP1 (1.67 s), blue_JP1_stop (0.83 s), blue_JP2 (1.67 s), blue_JP2_stop (0.83 s), blue_JP3 (1.67 s), blue_JP3_stop (0.83 s), blue_JP4 (1.67 s), blue_JP4_stop (0.83 s), bottom_jp_01 (1.67 s), bottom_jp_01_day (0 s), bottom_jp_01_stop (0.83 s), bottom_jp_01_stop_sparkle (1.57 s), bottom_jp_02 (1.67 s), bottom_jp_02_day (0 s), bottom_jp_02_stop (0.83 s), bottom_jp_02_stop_sprakle (1.57 s), bottom_jp_03 (1.67 s), bottom_jp_03_day (0 s), bottom_jp_03_stop (0.83 s), bottom_jp_03_stop_sparkle (1.57 s), bottom_jp_04 (1.67 s), bottom_jp_04_Day (0 s), bottom_jp_04_stop (0.83 s), bottom_jp_04_stop_sparkle (1.57 s), bottom_jp_05 (1.67 s), bottom_jp_05_Day (0 s), bottom_jp_05_stop (0.83 s), bottom_jp_05_stop_sparkle (1.57 s), bottom_jp_06 (1.67 s), bottom_jp_06_Day (0 s), bottom_jp_06_stop (0.83 s), bottom_jp_06_stop_sparkle (1.57 s), bottom_jp_07 (1.67 s), bottom_jp_07_Day (0 s), bottom_jp_07_stop (0.83 s), bottom_jp_07_stop_sparkle (1.57 s), bottom_jp_08 (1.67 s), bottom_jp_08_Day (0 s), bottom_jp_08_stop (0.83 s), bottom_jp_08_stop_sparkle (1.57 s), glitter (2.87 s), Grand (1.67 s), Grand_multiplier (2.87 s), Grand_multiplier_loop (2.47 s), Grand_stop (0.83 s), Grand_wall_highlight (1.67 s), JP_01 (1.67 s), JP_01_highlight (0.83 s), JP_02 (1.67 s), JP_02_highlight (0.83 s), JP_03 (1.67 s), JP_03_highlight (0.83 s), JP_04 (1.67 s), JP_04_highlight (0.83 s), JP_05 (1.67 s), JP_05_highlight (0.83 s), j_glow (1.57 s), loop_particle (1.17 s), Major (1.67 s), Major_multiplier_anim (2.87 s), Major_stop (0.83 s), Mini (1.67 s), Mini_sparkle (1.57 s), Mini_stop (0 s), Minor (1.67 s), Minor_sparkle (1.57 s), Minor_stop (0.8 s)
- **Measured:** bright, saturated, warm and cool mixed, low contrast, strong highlights · brightness 78% · saturation 32% · contrast 18% · warm 32% / cool 51% · brighter towards: top (16)
- **Palette (measured):** #fdfefe light green 53%, #fdd203 gold 9%, #160608 black 6%, #7f7e7e grey 6%, #fdde66 gold 5%, #5b0907 dark red 3%

### Coffin button

`ui` · atlas · 2 parts · largest 610×300 · sheet `sheets/ui.webp`

- **Role:** A 'click to start' button in a normal and a hover state; not seen in play in this run (inference: it starts a feature).
- **Subject:** A long hexagonal coffin lid in purple with a gold rim.
- **Style:** The game's coffin shape used as an interface element.
- **Rendering:** Painted gradient with a bevelled gold edge.
- **Colour:** Measured: purples (#503261 52%, #7c5495 13%, #220a38 5%, #a96fcd 4%) and golds (#85500c 5%, #c79918 4%, #fbe422 2%) with a pale highlight (#fbf8e6 5%).
- **Lighting:** Top light; the hover state is brighter.
- **Ambience:** Theatrical and inviting.
- **Materials:** Lacquer and gold.
- **Variants:** Base and hover.
- **Motion:** None (two stills).
- **Construction:** One sheet, two frames of 610x300.
- **Notes:** Interface buttons themed by the game's main object.
- **Measured:** mid-tone, saturated, cool, high contrast · brightness 37% · saturation 52% · contrast 80% · warm 22% / cool 77%
- **Palette (measured):** #503261 dark purple 52%, #7c5495 purple 13%, #220a38 dark purple 5%, #85500c brown 5%, #fbf8e6 light gold 5%, #a96fcd purple 4%

### Pay table and Information pictures

`help` · atlas · 8 parts · largest 224×233 · sheet `sheets/help.webp`

- **Role:** The small pictures the pay table and the Information page use; the bone frames are seen in the Information page's FRAMES table on the real screens.
- **Subject:** The pumpkin symbol on its purple backing, the three bone frames (white, red, gold, with skulls) and the three coffins (wood, red, black and gold), and a loading ring.
- **Style:** The game's symbol art at help-page size.
- **Rendering:** Painted pictures as in the reel and frame rigs, scaled down.
- **Colour:** Measured: dark brown (#281613 17%), golds and oranges (#f6bc0d 11%, #dd6b0d 9%, #fae55d 7%), reds (#67140d 8%, #ba3d39 5%, #a1100f 4%) and bone (#e0e1cd 6%); warm (91%).
- **Lighting:** Top-left and top light as the symbols.
- **Ambience:** Explanatory.
- **Materials:** Pumpkin, bone, gold, lacquer, wood.
- **Variants:** One picture per frame and coffin tier.
- **Motion:** None.
- **Construction:** One sheet, 8 frames: pumpkin 224x233, frames 213x177, coffins about 120x172, ring 104x104.
- **Notes:** The help pictures are the game's own art, so the rules teach the tiers by the same colours the player meets on the reels.
- **Measured:** mid-tone, vivid, warm, high contrast · brightness 44% · saturation 68% · contrast 71% · warm 91% / cool 5% · brighter towards: top-left (2), top (1)
- **Palette (measured):** #281613 black 17%, #f6bc0d orange 11%, #dd6b0d orange 9%, #67140d dark red 8%, #fae55d gold 7%, #e0e1cd light yellow 6%

### Neon jackpot plaques (not used in play)

`jackpot` · atlas · 18 parts · largest 301×128 · sheet `sheets/jackpot.webp`

- **Role:** A set of neon-sign plaques for GRAND, MAJOR, MINOR and MINI, each in an 'on' and a 'highlight' state with 3D thickness and shadow pieces. In play the real screens show the wooden plaques of the reel unit; plaques of this neon kind appear only inside the loading card's jackpots picture, which is one baked picture of the 'loading' unit.
- **Subject:** Rounded neon frames: a red GRAND bar with a gold rim, a blue MAJOR bar, green MINOR and magenta MINI panels, with separate edge and shadow strips.
- **Style:** Glossy casino neon, out of keeping with this game's wood and cobwebs.
- **Rendering:** Flat-shaded panels with glowing edges, built as front, thickness and shadow pieces.
- **Colour:** Measured: dark plum and green-black insets (#1d061b 26%, #023501 9%) with pure red (#fe0101 8%), blue (#0b40fc 6%), dark red (#7c0f03 5%), navy (#0e225e 5%), white (#f2fbfb 5%) and yellow (#fcec0e 3%).
- **Lighting:** Emissive neon edges, top-lit faces.
- **Ambience:** Bright arcade signage.
- **Materials:** Neon tube and enamel.
- **Variants:** Two states per tier plus thickness and shadow strips.
- **Motion:** None in this unit (stills).
- **Construction:** One 'Red 7 Exporter' sheet, 18 frames from 10x44 to 303x125.
- **Notes:** The 18 frames have the same names and sizes as Money Mansion's jackpot sheet, which that game shows in play: carried over and left unused in play here (inference). A build check would drop it.
- **Measured:** mid-tone, vivid, warm and cool mixed, high contrast, hard-edged · brightness 35% · saturation 79% · contrast 79% · warm 41% / cool 45% · brighter towards: top (7), top-right (1), top-left (1)
- **Palette (measured):** #1d061b black 26%, #023501 black 9%, #fe0101 red 8%, #0b40fc blue 6%, #f2fbfb light cyan 5%, #7c0f03 dark red 5%


## Typography

Embedded fonts and lettering.

### Creepster (display font)

`creepster-regular` · atlas · 1 parts · largest 512×512 · sheet `sheets/creepster-regular.webp`

- **Role:** A drippy horror display face shipped as a font file and as a distance-field page for the client's text; where it is used on screen was not identified.
- **Subject:** Tall capitals with blood-drip spurs, as the font sheet shows ('FREE SPINS BIG WIN 0123456789').
- **Style:** Horror-film lettering, the same family of shapes as the logo's HAUNTED MANSION.
- **Rendering:** A 512x512 multichannel distance-field page: the colours are the encoding of the glyph edges, not the art's colours.
- **Colour:** The measured palette (#868687 44%, #515050 19%, #8ad389 4%, #4cf14c 3%) is the distance-field encoding; the text's colour is set by the client.
- **Lighting:** Not applicable.
- **Ambience:** Horror flavour for numbers and words.
- **Materials:** Not applicable.
- **Variants:** One weight.
- **Motion:** None.
- **Construction:** creepster-regular.ttf plus one distance-field page with its glyph list.
- **Notes:** Creepster is a public display font; the game uses it alongside two 'MonsterFonts' faces.
- **Measured:** mid-tone, saturated, warm and cool mixed, low contrast, glow or soft effect · brightness 45% · saturation 28% · contrast 23% · warm 38% / cool 45%
- **Palette (measured):** #868687 grey 44%, #515050 grey 19%, #272626 grey 9%, #8ad389 green 4%, #4cf14c green 3%, #ec5b5b red 3%

### House Of Death (display font)

`monsterfonts-houseofdeath` · atlas · 1 parts · largest 512×512 · sheet `sheets/monsterfonts-houseofdeath.webp`

- **Role:** A second horror face shipped only as a distance-field page; where it is used on screen was not identified.
- **Subject:** Ornamented capitals with spurs and serifs, in the manner of old horror posters (read from the page).
- **Style:** Gothic poster lettering.
- **Rendering:** A 512x512 distance-field page; the greys are the encoding, not colours.
- **Colour:** The measured palette (#737373 71%, #3f403f 24%) is the distance-field encoding.
- **Lighting:** Not applicable.
- **Ambience:** Gothic.
- **Materials:** Not applicable.
- **Variants:** One.
- **Motion:** None.
- **Construction:** One distance-field page with its glyph list; no font file was served.
- **Notes:** Named 'monsterfonts', as the next face: a font set the provider names for its monster-themed games (inference).
- **Measured:** mid-tone, muted, warm and cool mixed, low contrast, glow or soft effect · brightness 39% · saturation 10% · contrast 4% · warm 30% / cool 50%
- **Palette (measured):** #737373 grey 71%, #3f403f grey 24%, #1b1b1a black 3%

### Spookhouse (display font)

`monsterfonts-spookhouse` · atlas · 1 parts · largest 512×512 · sheet `sheets/monsterfonts-spookhouse.webp`

- **Role:** A rough brush horror face shipped as a font file (named LNW_MonsterFonts-Spookhouse) and a distance-field page; where it is used on screen was not identified.
- **Subject:** Heavy, slightly wobbly capitals and numerals, as the font sheet shows.
- **Style:** Hand-made spooky lettering, less ornate than Creepster.
- **Rendering:** A 512x512 distance-field page plus the font file.
- **Colour:** The measured palette (#808080 60%, #4e4e4e 29%) is the distance-field encoding.
- **Lighting:** Not applicable.
- **Ambience:** Spooky but readable.
- **Materials:** Not applicable.
- **Variants:** One.
- **Motion:** None.
- **Construction:** monsterfonts-spookhouse.otf plus one distance-field page.
- **Notes:** The font's own name carries the provider's prefix (LNW_): a house font for spooky titles (inference).
- **Measured:** mid-tone, muted, neutral, low contrast, glow or soft effect · brightness 41% · saturation 10% · contrast 10% · warm 34% / cool 49%
- **Palette (measured):** #808080 grey 60%, #4e4e4e grey 29%, #282828 grey 9%


## Provider interface (shared)

The provider's common controls, lobby and promotion art, the same in all its games. Not this game's art direction.

- `notosans`: 4 parts
- `check`: 1 parts
- `lnw_logo`: 1 parts
- `no_check`: 1 parts
- `progressbar_ninepatch`: 1 parts
- `ui_icon_replay`: 1 parts
- `info`: 1 parts
- `autospins`: 1 parts
- `autospinsrectangle`: 1 parts
- `buypass`: 1 parts
- `buypassclicked`: 1 parts
- `buypassdisabled`: 1 parts
- `buypasshover`: 1 parts
- `turbohover`: 1 parts
- `turboon`: 1 parts
- `eclipse`: 1 parts
- `eclipse_glow`: 1 parts
- `swedish_depositlimit_icon`: 1 parts
- `swedish_selfassessment_icon`: 1 parts
- `swedish_selfexclusion_icon`: 1 parts
- `betautoplayswitchbuttons`: 8 parts
- `settings-menu`: 8 parts
- `basegameui`: 56 parts

## Typography

Typefaces embedded in the bundles (specimen: `sheets/_fonts.webp`): Creepster (Regular); Frutiger Neue LT Pro (Medium); LNW_MonsterFonts-Spookhouse (Regular); Noto Sans (Regular); icomoon (Regular).

## How this was made, and its limits

- The demo was opened in a browser at 1280×720 and every art file it loaded was kept (capture.mjs). No session key was stored.
- The files were read as the images the game loaded, split where a sprite sheet description was found (extract.py): 2977 components cut from 214 textures, upright and unscaled.
- The art is at the size this client shipped it. Atlases carry a resize percentage (many are 50 to 69% of the source art), so the studio's working files are larger than what is here.
- Only the layout this viewport loaded was captured. A phone in portrait may load other backgrounds and sizes.
- Skeleton pictures are frames of the skeleton's own animations, drawn from the shipped parts (render_spine.py): bones, constraints, mesh deformation, clipping, colour and draw order are applied. Path constraints and two-colour tint are not, so a few effects can sit slightly off.
- Measures (palette, brightness, saturation, contrast, warm and cool, where the light sits) come from the pixels with fixed thresholds (measure.py), so two runs can be compared. Style, mood and technique are a reading by eye.
- The real game screens come from play of the same demo (the Game-GDDs capture of the same day, where one exists); they are the reference for how a character or a scene looks, and the skeleton frames are the reference for what it is built from.
- The blueprint of the whole package, piece by piece, is Art-package.md and art-package.json in the run folder.
- This is a competitor's art, kept for study inside the studio. It is a reference for direction and production method, not material to reuse.
