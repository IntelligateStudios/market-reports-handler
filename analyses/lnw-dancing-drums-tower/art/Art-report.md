# Dancing Drums Tower: art report

lnw · run `2026-11-27-1549-lnw-dancing-drums-tower` · captured 2026-11-27

Source: the provider's free-play demo, https://nogs-gl-stage.nyxmalta.com/game/?clienttype=html5&nogscurrency=USD&nogsgameid=71934&nogslang=en_us&nogsmode=demo&nogsoperatorid=241

**Extracted:** 1120 named components from 90 textures in 90 atlases; 13 Spine skeletons; 37 frame sequences (644 frames); 2 fonts. Grouped into 66 units of art.

What is **measured** is computed from the pixels by `measure.py`. What is **read** is the analyst's reading of the sheets, with inference marked.

## Art direction (read)

A Lunar New Year temple of gold luck: four laughing Fu Babies and a tower of red, green and purple festival drums beside 5x3 reels of gold charms on jewel-coloured tiles, under a glowing red-and-gold palace roof with a lidded treasure bowl and four colour-coded jackpot plaques, whose free spins can grow the reels upward into a tower.

**Style.** The Dancing Drums series' Asian-fortune look: polished cartoon-realism children (the Fu Babies) posed like New Year prints, auspicious gold objects (guardian lion, junk, money tree, ingot, cash coins, bat, peach, koi) and lacquered festival drums, all set in a palace of upturned eaves and red lattice. Nothing in it is ironic or stylised away from the tradition; it is the established casino-floor idiom, made glossier.

**Rendering.** Digital painting with a metallic-gold treatment on almost every object (sharp white speculars, warm bounce, dark outline) and soft, bloom-washed backdrops. The babies are cut-out Spine 4.1 puppets with mesh-deformed hair, sleeves and gifts; the drum symbols, the bowl, the coins and the bat are rigs of painted parts; the three drums of the cast are real-time 3D models (one 37,856-vertex mesh with red, green and purple colour maps and a shared normal map); effects are frame sequences rendered on black for additive blending.

**Colour.** Red and gold carry the game: the measured palette over all captured art leads with near-black #1c0f0d 20% and dark red #5f0d08 16%, then red #a8100a 5%, dark purple #280d4a 5% and warm white #f8f4ed 3%; vivid (saturation 0.774) and warm (0.701). Two colour codes run through everything: the drums (one drum red, two purple, three green: the drum symbols' tiles, the select backdrops, the free-spins pagoda's glow, the pick coins' rings) and the jackpots (GRAND red, MAJOR magenta, MINOR blue, MINI green: the plaques, the award banners, the coin rings). The high symbols are all gold and told apart by their tile colour. The normal map's lilac-blue #8080fd makes up a large share of the characters' measured table; it is surface data, not a colour on screen.

**Lighting.** A warm festival light from above everywhere: a bright bloom behind the palace roof in the base game, rays behind the pagoda in the free spins, top-left keys on the gold (measured: most parts lit from the top or top-left). Glows are separate screen-blended layers (the babies' coloured halos, the drum strike rings, the bowl's light) rather than painted in.

**Ambience.** Festive, prosperous and loud: a New Year celebration where every object is a luck charm and every win rings a drum. The base game is busy but readable (dark red reel columns let the gold symbols glow); the free spins move to a single glowing pagoda tower. In play small events came often: drums dropped onto the reels in several base spins, and the Buy Pass led straight to a drum trigger and the free spins.

**Shape language.** Round forms lead: drums, coins, the bowl, the babies' round faces and bellies, peaches. Squares frame them (symbol tiles, the wild medallion, the select panels), and the architecture adds sweeping curved eaves and scrollwork; spikes are kept for the bat's wings and the light flares.

**Materials.** Polished and cast gold, red lacquer, drum hide with brass studs, blue and red enamel, silk satin and embroidery, jade bracelets, velvet stage curtains, glazed roof tiles, paper lanterns.

**Typography and lettering.** The logo mixes 'DANCING' in gold-rimmed red-orange capitals, a playful brush-script lowercase 'drums' and 'TOWER' in red block capitals, with three drums between the words. Tier names are glossy bubble capitals in the jackpot colours (GRAND, MAJOR, MINOR, MINI, JACKPOT, PREMIO); 'SELECT A FEATURE' and the select panels' numbers are gold capitals on a scroll. The client ships Merriweather in six weights as distance-field pages; the plaques' prize values are in a heavy serif of that kind (inference). Menus, rules and messages are the provider's Noto Sans.

**Motion.** Seen in play: loading cards change in turn; before a spin drums drop onto reel positions (single, double and triple drum symbols land oversized and settle); the reels blur vertically and the spin button turns into a white stop square; the wild flashes gold on a ways win ('6 WAYS PAY $3.00'); three drums are struck again and again with white-gold flashes and rings while 'SCATTER PAYS' shows; drums fly across the screen into the Select a Feature screen; in the free spins the Fu Bat glows at the top left, the pagoda's lattice glow pulses, the reels rise to six rows with gold glitter burning along the crest (the 6X5 option), and 'ADDITIONAL SPINS AWARDED!' comes up over the reels; at their end a gold brocade field sweeps over the screen behind a band of white sparkle, covers it and gives way to the base game. From the 13 drawn rigs: the babies laugh and rock in coloured halos for 5.63 s, gifts fly in glitter arcs (1 to 1.71 s), pick coins flip edge-on to reveal a baby or drums (0.67 s), the bowl fills (5 s), closes and bursts, and the pagoda's rays sweep (3.13 s).

**Variants and themes.** Three drum features in three colours (red, purple, green) with three backdrops and three select screens offering five, four or three options; four babies for four jackpot tiers; reel grids from 3 to 8 rows by the select icons and the Information page's tables (3x5 243 ways up to 6,7,8,7,6 for 14,112 ways); every scene in landscape and portrait files; jackpot lettering in English and Spanish.

**How it is built.** Light & Wonder's GDM client: 'Red 7 Exporter' sprite sheets (frames as rows of numbers, names in an `animations` table), 13 Spine 4.1.24 rigs as JSON, three glTF drums (red.gltf, green.gltf, Purple.gltf over one shared drum.bin and normal map, exported from Blender), Merriweather as multi-channel distance-field pages. 90 textures, 1,120 named sprites after the run's prep/prepare_raw.py, 37 frame sequences (644 frames). It shares the client, the file formats and 18 byte-identical provider-interface pictures with the Huff N' Puff runs, and none of their game art.

**Consistency.** High. One palette and one gold treatment across symbols, characters and frames; the drum and jackpot colour codes are kept in every place a feature or prize appears; the babies are the same four portraits on the tower, the plaques, the pick coins and the award banners. The one seam is between 2D and 3D: on the real screens the tower's drums look more saturated than the painted cast picture they belong to, and the flying drums at the free-spins trigger are drawn far larger than any painted drum part; which pictures are the 3D models was not settled (inference).

**What to take from it.** (1) Make colour carry the rules: here every feature has one colour (red, purple, green drums) and every jackpot another (red, magenta, blue, green), repeated on tiles, backdrops, rings and banners, so a player reads what was won before reading text. (2) A small cast with jobs: the four Fu Babies are the jackpot tiers, the throwers of the reel replacements (ingot, peach, fish, bat) and the pick bonus's reveals. Our characters should hold game roles, not only decorate. (3) All-gold high symbols stay readable because each sits on its own coloured tile; ship tile, object and full symbol separately (sym01 to sym05 come as `_bg`, `_ol` and whole) so the object can lift off for wins. (4) The game's title is its mechanic: 'Tower' is the reel grid growing upward (the select screen's grid icons, the rising crest sequence, the pagoda). Give a feature a visual promise the art can grow into. (5) A hybrid pipeline in one client: painted backdrops, Spine 4.1 puppets with mesh deformation for the children, and real 3D models (one mesh, three colour maps, a normal map) for the drums that must spin and fly. Our AI art work can split the same way: paint what is still, rig what acts, model what turns. (6) Effects are cheap and separate: glitter, flashes and rings are frame sequences on black for additive blending, reused across the game; the gold look comes from the painted objects, not from the effects. (7) Portrait and landscape are planned from the start: every backdrop, the cast picture, the babies' throws and the banners ship in both.

## Colour, measured

The game's own art (provider interface left out): mid-tone, vivid, warm, medium contrast, hard-edged · brightness 34% · saturation 77% · contrast 48% · warm 70% / cool 21% · brighter towards: top (65), top-left (33), bottom (21)

Palette: #1c0f0d black 20%, #5f0d08 dark red 16%, #a8100a red 5%, #280d4a dark purple 5%, #f8f4ed light orange 3%

| Art component | Units | Brightness | Saturation | Contrast | Warm / cool | Leading colours |
| --- | --- | --- | --- | --- | --- | --- |
| Backgrounds and environment | 8 | 28% | 82% | 55% | 56% / 33% | #370d0f dark red 36%, #8b0c06 dark red 12%, #37075b dark purple 7% |
| Reel board | 3 | 32% | 87% | 45% | 95% / 2% | #430408 dark red 39%, #b95710 orange 15%, #ed9321 orange 12% |
| Symbols | 4 | 53% | 60% | 60% | 71% / 11% | #f9e8a3 light gold 10%, #f5cc6a orange 10%, #faf7e7 light gold 8% |
| Characters | 11 | 47% | 66% | 57% | 70% / 22% | #5e0d04 dark red 17%, #8080fd blue 14%, #fbe360 gold 10% |
| Logo and title | 1 | 39% | 70% | 65% | 86% / 5% | #440e16 dark red 35%, #a65a26 orange 13%, #830e0d dark red 9% |
| Win celebrations and banners | 3 | 33% | 81% | 37% | 89% / 6% | #190f03 black 28%, #53430c brown 19%, #a0881c brown 14% |
| Effects | 8 | 43% | 61% | 43% | 88% / 4% | #6b4908 brown 26%, #140e08 black 20%, #b37f07 brown 12% |
| Game interface | 3 | 31% | 85% | 37% | 54% / 36% | #060b35 black 28%, #6c0a26 dark red 14%, #c2037f magenta 6% |
| Typography | 6 | 44% | 26% | 24% | 35% / 44% | #797979 grey 66%, #484749 grey 13%, #70be70 green 4% |
| Provider interface (shared) | 19 | 54% | 21% | 16% | 21% / 34% | #838481 grey 37%, #ffffff light blue 21%, #181819 black 11% |

## Backgrounds and environment

Full-screen scenes and the animated layers that sit on them.

### Loading backdrop (landscape)

`bg_loading` · atlas · 1 parts · largest 1920×1920 · sheet `sheets/bg_loading.webp`

- **Role:** The backdrop of the three loading cards on the desktop layout (real screens): the cards' art sits on its left, the logo and the card's line on its right.
- **Subject:** A two-tier pagoda with green-glazed roofs and red pillars on the left, a large bright bloom of light on the right, and a tiled roof edge along the bottom.
- **Style:** The same temple world as the base game, used as an atmospheric ground for text and art.
- **Rendering:** Soft-focus painted architecture washed out by a large additive-looking bloom (painted into the picture, not a separate layer), with floating light motes.
- **Colour:** Measured: dark red (#601105 40%), olive gold (#ae932d 21%), bright yellow (#eee362 20%), brown (#8a4c16 8%), pale cream (#eff0b3 5%) and yellow (#c7c15e 4%); vivid (saturation 0.762) and high contrast (0.852).
- **Lighting:** Backlight from the upper right floods the scene (measured: from the top-right); the architecture is mostly silhouette with rim light.
- **Ambience:** Bright, golden and inviting: a sunrise over the temple.
- **Materials:** Glazed tiles, red lacquer, gilded carving, all softened by the glow.
- **Variants:** A portrait version, bg_loading_portrait, with the pagoda centred and redder.
- **Motion:** None in the file; the loading cards that sit on it change in turn (real screens: the pick board, the drums, the four babies).
- **Construction:** One 1920x1920 WebP.
- **Notes:** The light bloom sits where the logo and the card's text go, so the text reads on a bright ground (inference from the real screens).
- **Measured:** mid-tone, vivid, warm, high contrast, hard-edged, strong highlights · brightness 46% · saturation 76% · contrast 85% · warm 100% / cool 0% · brighter towards: top-right (1)
- **Palette (measured):** #601105 dark red 40%, #ae932d gold 21%, #eee362 gold 20%, #8a4c16 brown 8%, #eff0b3 light gold 5%, #c7c15e yellow 4%

### Loading backdrop (portrait)

`bg_loading_portrait` · atlas · 1 parts · largest 960×960 · sheet `sheets/bg_loading_portrait.webp`

- **Role:** The loading backdrop for the portrait (phone) layout; not seen in this run, which played at 1280x720.
- **Subject:** The pagoda centred: a two-tier tower with green roofs and red columns over a wide lower roof, rays of light behind it and a round medallion below on a red wall.
- **Style:** As the landscape loading backdrop, recomposed for a tall screen.
- **Rendering:** Soft painted architecture under light rays and a warm haze.
- **Colour:** Measured: dark red (#870f05 51%), red (#d93c0f 14%), orange (#b36517 12%), orange-gold (#e09830 9%), gold (#f6d663 8%) and very dark red (#440201 5%); vivid (saturation 0.903).
- **Lighting:** Top light with rays fanning down behind the pagoda (measured: from the top).
- **Ambience:** Warm and solemn: the temple as a shrine in light.
- **Materials:** Glazed tiles, red lacquer, gilded carving.
- **Variants:** The landscape version is bg_loading.
- **Motion:** None.
- **Construction:** One 960x960 WebP, half the size of the landscape file.
- **Notes:** Portrait files ship beside the desktop ones in this client (drums_portrait, the portrait animations of the babies and the big-win banner).
- **Measured:** mid-tone, vivid, warm, high contrast, hard-edged · brightness 31% · saturation 90% · contrast 75% · warm 100% / cool 0% · brighter towards: top (1)
- **Palette (measured):** #870f05 dark red 51%, #d93c0f red 14%, #b36517 orange 12%, #e09830 orange 9%, #f6d663 gold 8%, #440201 dark red 5%

### Base game backdrop: the temple hall

`bg_main` · atlas · 1 parts · largest 1920×1920 · sheet `sheets/bg_main.webp`

- **Role:** The full-screen backdrop behind the base game. On the real screens only its top (the golden roofs and the light) and its red side walls show; the reels, the drum tower and the prize plaques cover the middle.
- **Subject:** The inside of a Chinese temple or palace hall seen from below: sweeping tiled roofs with upturned eaves at the top, a carved beam and a round medallion at the centre, and a red wall covered with a repeating round lattice pattern, under a blaze of golden light.
- **Style:** Lunar New Year palace scene in the established Asian-slot manner: architecture as a warm glowing frame rather than a place to look into.
- **Rendering:** Painted digitally and then heavily lit: soft light bloom from the top, a fine round-lattice pattern laid over the red, the architecture kept soft so it never competes with the reels.
- **Colour:** Measured: red (#c81a07 36%), dark red (#810f06 20%), orange-gold (#eaa928 20%), pale gold (#f5e570 16%) and orange (#d36719 7%); vivid (saturation 0.859) and entirely warm (warm 1.0).
- **Lighting:** A strong light source above and behind the roof line (measured: from the top), with rays falling into the hall; the lower half darkens to deep red.
- **Ambience:** Celebratory warmth: a festival hall lit for the New Year.
- **Materials:** Glazed roof tiles, gilded carving, red lacquered walls with a lattice relief.
- **Variants:** One version for the base game; the loading screens have their own (bg_loading, bg_loading_portrait) and the features have plain coloured grounds (bg_select_a to c, bg_pick).
- **Motion:** None in this file. On the real screens the backdrop does not move during play (inference from the stills).
- **Construction:** One 1920x1920 WebP, square so that the same picture serves the landscape and portrait layouts by cropping (inference from its shape and the portrait files beside it).
- **Notes:** The manifest names it as the main slot background; it is not a skeleton.
- **Measured:** mid-tone, vivid, warm, high contrast, hard-edged · brightness 43% · saturation 86% · contrast 78% · warm 100% / cool 0% · brighter towards: top (1)
- **Palette (measured):** #c81a07 red 36%, #810f06 dark red 20%, #eaa928 orange 20%, #f5e570 gold 16%, #d36719 orange 7%

### Fu Babies Bonus backdrop: red stage curtain

`bg_pick` · atlas · 1 parts · largest 1920×1920 · sheet `sheets/bg_pick.webp`

- **Role:** The ground of the pick bonus (the manifest names it for the pick feature). The loading card shows the pick board of 15 coins on a red curtain stage.
- **Subject:** Folds of a heavy red stage curtain, brighter in the middle.
- **Style:** Theatre stage: the bonus is presented as a show.
- **Rendering:** Painted soft vertical folds with a central glow; no detail that would compete with the coins.
- **Colour:** Measured: almost one hue, dark red (#490200 68%), red (#8c0201 26%) and bright red (#c10201 6%); dark (brightness 0.086).
- **Lighting:** A soft spotlight in the middle; the edges fall to near-black.
- **Ambience:** Anticipation: a curtain about to rise.
- **Materials:** Velvet or heavy silk curtain.
- **Variants:** The pick feature's own sheet adds swagged curtain overlays (pick_feature: bg_overlay and its portrait parts).
- **Motion:** None in the file.
- **Construction:** One 1920x1920 WebP.
- **Notes:** Not seen in play: the bonus did not come in this run.
- **Measured:** dark, vivid, warm, low contrast, hard-edged · brightness 9% · saturation 100% · contrast 10% · warm 100% / cool 0%
- **Palette (measured):** #490200 dark red 68%, #8c0201 dark red 26%, #c10201 red 6%

### Select a Feature backdrop: single drum (red)

`bg_select_a` · atlas · 1 parts · largest 1920×1920 · sheet `sheets/bg_select_a.webp`

- **Role:** The ground of the 'Select a Feature' screen after the SINGLE DRUM free spins are won (the manifest names it SelectFeature.Background.SingleDrum).
- **Subject:** A dark ground with a tall red glow in the middle and a faint repeating round pattern.
- **Style:** Plain colour-coded stage ground: the colour tells which drum feature is being set up.
- **Rendering:** A soft radial gradient with a very faint lattice texture.
- **Colour:** Measured: dark red (#4a0311 60%), red (#8c030a 29%) and bright red (#bb0305 11%); dark (brightness 0.102).
- **Lighting:** A single soft glow at the centre.
- **Ambience:** Quiet, expectant.
- **Materials:** None readable; a lit backdrop.
- **Variants:** One of three: red for one drum (this), purple for two (bg_select_b), green for three (bg_select_c), the same colours as the drum symbols' tiles.
- **Motion:** None in the file.
- **Construction:** One 1920x1920 WebP.
- **Notes:** The tool's first sorting put it among symbols; it is a backdrop. Not seen in play.
- **Measured:** dark, vivid, warm, low contrast, hard-edged · brightness 10% · saturation 96% · contrast 11% · warm 100% / cool 0%
- **Palette (measured):** #4a0311 dark red 60%, #8c030a dark red 29%, #bb0305 red 11%

### Select a Feature backdrop: double drum (purple)

`bg_select_b` · atlas · 1 parts · largest 1920×1920 · sheet `sheets/bg_select_b.webp`

- **Role:** The ground of the 'Select a Feature' screen after the DOUBLE DRUM free spins (manifest: SelectFeature.Background.DoubleDrum). Seen on the real screens when three double drums landed in a base spin: the four option panels stand on it.
- **Subject:** A dark ground with a purple glow in the middle and a faint round pattern.
- **Style:** Colour-coded stage ground, as bg_select_a.
- **Rendering:** A soft radial gradient with a faint lattice texture.
- **Colour:** Measured: dark purple (#290345 59%) and purple (#550391 41%); cool (1.0) and dark (brightness 0.087).
- **Lighting:** A soft glow at the centre.
- **Ambience:** Quiet, expectant.
- **Materials:** None readable.
- **Variants:** Purple for the double drum; red and green are bg_select_a and bg_select_c.
- **Motion:** None.
- **Construction:** One 1920x1920 WebP.
- **Notes:** Seen in play once; the double-drum free spins themselves were not reached (the session ended on this screen).
- **Measured:** dark, vivid, cool, low contrast, hard-edged · brightness 9% · saturation 96% · contrast 10% · warm 0% / cool 100%
- **Palette (measured):** #290345 dark purple 59%, #550391 dark purple 41%

### Select a Feature backdrop: triple drum (green)

`bg_select_c` · atlas · 1 parts · largest 1920×1920 · sheet `sheets/bg_select_c.webp`

- **Role:** The ground of the 'Select a Feature' screen after the TRIPLE DRUM free spins (manifest: SelectFeature.Background.TripleDrum).
- **Subject:** A near-black ground with a green glow in the middle and a faint round pattern.
- **Style:** Colour-coded stage ground, as bg_select_a.
- **Rendering:** A soft radial gradient with a faint lattice texture.
- **Colour:** Measured: near-black green (#162415 74%), dark green (#206e0b 21%) and green (#269806 5%).
- **Lighting:** A soft glow at the centre (measured: from the top).
- **Ambience:** Quiet, expectant.
- **Materials:** None readable.
- **Variants:** Green for the triple drum; red and purple are bg_select_a and bg_select_b.
- **Motion:** None.
- **Construction:** One 1920x1920 WebP.
- **Notes:** Not seen in play.
- **Measured:** dark, saturated, warm and cool mixed, medium contrast, hard-edged · brightness 19% · saturation 53% · contrast 36% · warm 0% / cool 50% · brighter towards: top (1)
- **Palette (measured):** #162415 black 74%, #206e0b dark green 21%, #269806 green 5%

### Free-spins backdrop: the glowing pagoda tower (animated)

`bg_idle_v01` · atlas · 26 parts · largest 1920×2199 · sheet `sheets/bg_idle_v01.webp`

- **Role:** The animated backdrop of the free spins, with three colour states named for one, two and three drums. The real screens of the single-drum free spins show its red state: the pagoda rises behind the reels on a red field with the round lattice pattern. The purple and green states (two and three drums) were not seen; that they go with those features is inference from the names and colours.
- **Subject:** A tall pagoda tower with green-glazed roofs, red pillars, hanging red lanterns and a carved balcony, its middle storey glowing white-gold, a round medallion and a drum below it, over a field of coloured light with a round lattice pattern.
- **Style:** The temple world made into a beacon: one monumental building, centred and symmetrical.
- **Rendering:** Layered: three full-screen coloured grounds (bg_a red, bg_b purple, bg_c green), the painted tower cut out, two outline glows of the tower's silhouette, a glow for its centre, light rays and drifting particle sequences, many layers screen-blended.
- **Colour:** Measured over the parts: brown (#371507 27%), dark purple (#330b51 13%), dark green (#315506 10%), near-white (#f0e4e6 8%), purple (#701ab0 6%), reds (#9b1d05 4%, #e32f0b 4%) and green (#5e9d05 4%): the three grounds share the table.
- **Lighting:** Light from within: the tower's middle storey is the brightest point and rays rise from it; a dark vignette at the bottom.
- **Ambience:** Triumphant and a little mystical: the tower lit up as the reward.
- **Materials:** Glazed tiles, red lacquer, gilt, paper lanterns, light.
- **Variants:** Three animations, `bg_1_drum`, `bg_2_drums`, `bg_3_drums` (3.13 s each), one per ground colour.
- **Motion:** From the motion sheet: in each loop the tower stays still while the rays sweep, the centre glow breathes and particles drift up through the coloured field.
- **Construction:** Spine 4.1.24 rig: 25 bones, 30 slots, 32 region attachments, screen-blended light; frame sequences of particles (15) and rays (3); five atlas pages up to 2085x2093. Drawn with Spine's own 4.1 runtime (prep/skel.js).
- **Notes:** The game's title, Tower, is this building and the free spins' growing reels (inference from select_feature's grid heights).
- **Skeleton (from the file):** Spine 4.1.24 · 25 bones · 30 slots · 32 region · animations: bg_1_drum (3.13 s), bg_2_drums (3.13 s), bg_3_drums (3.13 s)
- **Measured:** mid-tone, vivid, warm and cool mixed, high contrast, hard-edged · brightness 36% · saturation 78% · contrast 82% · warm 35% / cool 48% · brighter towards: bottom (2), top (1)
- **Palette (measured):** #371507 brown 27%, #330b51 dark purple 13%, #315506 dark green 10%, #f0e4e6 light red 8%, #701ab0 purple 6%, #9b1d05 red 4%


## Reel board

The frame, the reel backing, dividers, win lines and what holds the symbols.

### Free-spins reel board and the pagoda pot stand

`freespins` · atlas · 12 parts · largest 658×824 · sheet `sheets/freespins.webp`

- **Role:** The pieces of the free-spins board: tall reel columns, coloured border lines, a counter plate, five carved gold reel strips for a transition, and a pagoda that holds the bowl (pot_stand). The real screens of the single-drum free spins show the pagoda stand with the bowl at the bottom left, the counter at the right, and the reel columns at three and at six rows (the 6X5 option), the six-row reels reaching from the crest at the top of the screen to the bottom. The carved reel strips were not seen.
- **Subject:** A multi-storey pagoda with green-glazed roofs, red columns and gold medallions (658x824), tall dark red reel columns (236x1846 and 236x1384), five gold relief panels (a coiled dragon, cloud scrolls, a lion face with red eyes in the middle one, mirrored), thin gold, purple and green border lines (38x1896) and a gold-framed counter plate (289x80).
- **Style:** Temple carving: the transit reels look like gilded wood relief panels from a shrine door.
- **Rendering:** Painted; the gold panels are rendered as deep relief with strong highlights and dark recesses.
- **Colour:** Measured: dark red (#450406 41%), orange (#f5891f 17%), red (#aa0f03 11%), gold (#fddf25 7%), brown (#b15210 7%), dark red-brown (#791e08 5%) and dark green (#124712 5%).
- **Lighting:** Top light on the relief panels (measured: 3 parts from the top); the reel columns darken towards the bottom.
- **Ambience:** Ceremonial: the temple doors open for the feature.
- **Materials:** Gilded carved wood, red lacquer, glazed tile.
- **Variants:** Three border lines in gold, purple and green (inference: for the three drum features); two reel heights.
- **Motion:** None in this unit; the expanding crest over the reels is freespins_animations.
- **Construction:** One 'Red 7 Exporter' sheet on one 1492x2034 page, 12 frames. The reel columns are 1846 px tall, more than twice the base reels' 696: room for the taller grids, up to 8 rows by the select icons and the Information page.
- **Notes:** The rules state that alternate reel sets are used during the free spins and that the Fu Bat at the top may add a WILD. In the free spins seen (Mystery Pick: 10 spins on 3x5 reels, 13 after additional spins) the plaques moved to a row along the top.
- **Measured:** mid-tone, vivid, warm, medium contrast, hard-edged · brightness 29% · saturation 92% · contrast 33% · warm 89% / cool 6% · brighter towards: top (3), right (1), top-left (1)
- **Palette (measured):** #450406 dark red 41%, #f5891f orange 17%, #aa0f03 red 11%, #fddf25 gold 7%, #b15210 brown 7%, #791e08 dark red 5%

### Base game reel board and prize plaques

`basegame` · atlas · 13 parts · largest 1196×696 · sheet `sheets/basegame.webp`

- **Role:** The base game's reel frame and the pieces around it, as the real screens show them: a 5x3 reel window on dark red, a gold filigree crest over it, thin gold side borders, the four jackpot plaques and the small logo at the top right.
- **Subject:** The dark red reel backing in five columns (1196x696), a win panel (1092x319), a gold scrollwork crest the width of the reels (1291x152), vertical gold border strips, a start button frame in two states, the GRAND, MAJOR, MINOR and MINI plaques (each a coloured title with a small baby portrait over a dark red value box with a gold rim and coin ends) and the small game logo.
- **Style:** Palace ornament: lacquer red panels framed in gold scrollwork, prize names in glossy bubble capitals.
- **Rendering:** Painted panels with bevelled gold edges, subtle vertical gradients on the reel columns, glossy highlights on the titles.
- **Colour:** Measured: very dark red (#410309 63%), brown-gold (#ae520b 14%), dark crimson (#7b0d1f 12%), grey (#464541 3%) and orange-gold (#dc8d15 3%). The plaque titles are colour-coded on screen: red GRAND, magenta MAJOR, blue MINOR, green MINI.
- **Lighting:** Top light on the gold edges and plaque titles (measured: 7 parts lit from the top); the reel columns are dark so the symbols glow on them.
- **Ambience:** Rich and formal: a gold-framed altar for the reels.
- **Materials:** Red lacquer, gilded scrollwork, polished gold coins on the plaque ends.
- **Variants:** Two border strips (landscape 62x1920 and portrait 38x1920); the start button in base and hover states; four plaques.
- **Motion:** None in this unit. On the real screens the prize values on the plaques are live numbers ($20,000 GRAND, $1,600 MAJOR, $100.00 MINOR, $50.00 MINI at a $2.00 bet).
- **Construction:** One 'Red 7 Exporter' sheet on one 1431x1936 page, 13 frames.
- **Notes:** The plaques' baby portraits match the four Fu Babies: the Grand boy, the Major girl with flowers, the Minor boy with the fish and the Mini girl with the peach.
- **Measured:** dark, vivid, warm, medium contrast, hard-edged · brightness 16% · saturation 88% · contrast 29% · warm 96% / cool 0% · brighter towards: top (7)
- **Palette (measured):** #410309 dark red 63%, #ae520b brown 14%, #7b0d1f dark red 12%, #464541 grey 3%, #dc8d15 orange 3%

### Free-spins crest that rises over growing reels

`freespins_animations` · atlas · 21 parts · largest 1290×514 · sheet `sheets/freespins_animations.webp`

- **Role:** A frame sequence of the gold scrollwork crest over the reels growing from a flat bar into a stepped arch, 21 frames: the crest follows the reels as the free-spins grid gets taller (the 'Tower'). On the real screens, when the 6X5 option was chosen, the crest stood at the top of the screen over six-row reels, burning with gold glitter; its stepped shapes for uneven grids (such as 6,7,8,7,6) were not seen.
- **Subject:** The gold filigree crest (cloud scrolls and a central knot) at 1290x152 in its first frame, stepping upward in its middle until it is 1290x514.
- **Style:** Palace ornament, as the base game's crest.
- **Rendering:** Painted gold scrollwork with dark outlines, redrawn frame by frame.
- **Colour:** Measured: orange (#b65211 28%), pale orange-gold (#ecbf6f 21%), gold (#e29b20 20%), dark red (#6e0e09 16%), tan (#c78560 6%), bright gold (#f8db10 6%) and black (#0f0202 3%).
- **Lighting:** Even top light on the gold.
- **Ambience:** Growth and reward: the frame literally building upwards.
- **Materials:** Gilded scrollwork.
- **Variants:** 21 frames of one growth (filligree_expand_00 to _20).
- **Motion:** Frame by frame the middle of the crest rises in steps, like storeys added to a tower.
- **Construction:** One 'Red 7 Exporter' sheet on one 3910x2313 page; a 21-frame sequence, not a rig.
- **Notes:** The steps match the uneven grid heights of the double and triple drum options (inference from the Information page's tables).
- **Measured:** mid-tone, vivid, warm, high contrast · brightness 50% · saturation 80% · contrast 75% · warm 100% / cool 0%
- **Palette (measured):** #b65211 orange 28%, #ecbf6f orange 21%, #e29b20 orange 20%, #6e0e09 dark red 16%, #c78560 orange 6%, #f8db10 gold 6%


## Symbols

Every reel symbol: its still picture and its animated skeleton.

### Fu Babies Bonus pick coins

`coins` · atlas · 42 parts · largest 276×276 · sheet `sheets/coins.webp`

- **Role:** The 15 pick pieces of the FU BABIES BONUS: a gold cash coin that flips to reveal one of the four babies (GRAND, MAJOR, MINOR, MINI) or one, two or three drums, ringed in that prize's colour. Seen on the loading card's 5x3 pick board on a red curtain stage.
- **Subject:** A round gold coin with a square hole and red floral relief; on its other side, round medallions with a gold Greek-key border holding one Fu Baby or a drum group; coloured light rings.
- **Style:** Traditional Chinese cash coin turned into a game piece; the reveals reuse the babies' portraits and the drum symbols as round badges.
- **Rendering:** Painted coin faces and portrait medallions, a separate coin edge for the flip, coloured glow rings and saber-like light sweeps drawn additively.
- **Colour:** Measured: grey (#959493 25%, the white rings and shine read on grey), light (#f8f7f4 15%), pale grey (#c7c3c0 13%), dark red (#47180a 8%) and gold (#fbe00e 4%). The prize colours are set by the rings: orange GRAND, pink MAJOR, green MINI, blue MINOR, red one drum, purple two drums, green three drums.
- **Lighting:** Glossy gold under a top-left key light, with a white shine burst at the flip.
- **Ambience:** A lucky dip: bright, simple, readable at a glance.
- **Materials:** Polished gold, red enamel, the babies' painted skin and silk.
- **Variants:** Seven reveals (grand_baby, major_baby, minor_baby, mini_baby, drum, 2drums, 3drums), each with `picked`, `picked_…_loop`, `anticipation` and `match` animations in its colour.
- **Motion:** From the motion sheet: `idle_coin` (1 s) a slow shine on the coin; `picked_…` (0.67 s) the coin flips edge-on through a coloured sparkle swipe to the reveal; `…_loop` (0.5 s) the reveal pulses in its ring; `anticipation_…` and `match_…` (0.75 s) a coloured ring grows and fades.
- **Construction:** Spine 4.1.24 rig: 7 bones, 13 slots, 19 region and one mesh attachment, screen-blended rings; frame sequences fx_flip (14) and fx_saber (12); one 2048x1024 page. Drawn with Spine's own 4.1 runtime (prep/skel.js).
- **Notes:** The rules state: a pick field of 15 options; picks reveal MINI, MINOR, MAJOR, GRAND or a drum symbol until 3 like symbols are revealed; three drums award that drum's free spins after the bonus. The bonus itself did not come in play in this run (see the record).
- **Skeleton (from the file):** Spine 4.1.24 · 7 bones · 13 slots · 19 region, 1 mesh · animations: anticipation_2drums (0.75 s), anticipation_drum (0.75 s), anticipation_grand (0.75 s), anticipation_major (0.75 s), anticipation_mini (0.75 s), anticipation_minor (0.75 s), idle_coin (1 s), match_2drums (0.75 s), match_drum (0.75 s), match_grand (0.75 s), match_major (0.75 s), match_mini (0.75 s), match_minor (0.75 s), picked_2drum (0.67 s), picked_2drums_loop (0.5 s), picked_3drums (0.67 s), picked_3drums_loop (0.5 s), picked_drum (0.67 s), picked_drum_loop (0.5 s), picked_grand (0.67 s), picked_grand_loop (0.5 s), picked_major (0.67 s), picked_major_loop (0.5 s), picked_mini (0.67 s), picked_mini_loop (0.5 s), picked_minor (0.67 s), picked_minor_loop (0.5 s)
- **Measured:** mid-tone, saturated, warm and cool mixed, medium contrast, strong highlights · brightness 62% · saturation 36% · contrast 59% · warm 59% / cool 5% · brighter towards: top-left (3), top (2), bottom-left (1)
- **Palette (measured):** #959493 grey 25%, #f8f7f4 light orange 15%, #c7c3c0 grey 13%, #47180a dark red 8%, #fbe00e gold 4%

### Drum symbols (animated): single, double and triple

`drum_v02` · atlas · 68 parts · largest 350×342 · sheet `sheets/drum_v02.webp`

- **Role:** The scatter drums that award the three free-spins features: their landing, idle loop and win animations, and a transition in which the drums fly.
- **Subject:** Chinese festival drums with pale hide tops, studded rims, gold lion-head ring handles and gold dragon relief on lacquered bodies, each pair of drumsticks in the drum's own colour: one red drum (single), a red drum in front of a purple one (double), and red, purple and green drums stacked (triple), each over a framed tile of matching colour.
- **Style:** The series' signature object, painted in the same jewel-tone-and-gold manner as the high symbols.
- **Rendering:** Cut-out painted parts (drum body, separate drum top, left and right sticks, frame, glow frame, backing tile, soft black shadows) assembled by the rig, with additive shine, ring and hit flashes.
- **Colour:** Measured: pale gold leads (#fceeaf 28%), then orange-gold (#f6cc6d 13%), black (#050501 11%, the shadows), orange (#f5b013 5%), green (#2ed62d 4%) and purple (#d45cf9 4%). Each drum set is keyed to one colour: red for one drum, purple for two, green for three.
- **Lighting:** Bright, glossy key light on the drum tops; the win adds a hot white flash and a gold ring over the hide (measured light from the left and right).
- **Ambience:** Festive percussion: the drums are struck and the whole symbol bursts with light.
- **Materials:** Stretched hide, red, purple and green lacquer, gold relief and ring handles, lacquered sticks with gold caps.
- **Variants:** Three symbol sets (sym12 single, sym13 double, sym14 triple), each with `land`, `loop` and `win`; and `transition_drums`, where small drums tumble in and grow.
- **Motion:** From the motion sheet: `land` and `loop` (0.5 s each) pulse the glow around the still symbol; `win` (3 s) lifts the sticks off, strikes the drum with a white hit flash and a gold ring, scatters sparks and settles back; `transition_drums` (2.21 s) throws the drums in from a distance growing larger.
- **Construction:** Spine 4.1.24 rig: 33 bones, 44 slots, 48 region and 3 path attachments, screen-blended light; frame sequences fx_shine (12) and fx_sticks (25); one 2048x2048 page. Drawn with Spine's own 4.1 runtime (prep/skel.js).
- **Notes:** The rules state that 3 or more scattered SINGLE, DOUBLE or TRIPLE DRUM and/or WILD on adjacent reels from the leftmost award that drum's free spins, and that a number of positions may be replaced by drum symbols before a spin. On the real screens three single drums (after a Buy Pass) and, in a base spin, three double drums landed on reels 1 to 3, each set struck in turn while 'SCATTER PAYS $10.00' showed; the triple drum was not seen landing three across.
- **Skeleton (from the file):** Spine 4.1.24 · 33 bones · 44 slots · 48 region, 3 path · animations: sym12_land (0.5 s), sym12_loop (0.5 s), sym12_win (3 s), sym13_land (0.5 s), sym13_loop (0.5 s), sym13_win (3 s), sym14_land (0.5 s), sym14_loop (0.5 s), sym14_win (3 s), transition_drums (2.21 s)
- **Measured:** mid-tone, saturated, warm and cool mixed, medium contrast, strong highlights · brightness 59% · saturation 56% · contrast 42% · warm 70% / cool 15% · brighter towards: left (5), right (3), top-left (2)
- **Palette (measured):** #fceeaf light gold 28%, #f6cc6d orange 13%, #050501 black 11%, #f5b013 orange 5%, #2ed62d green 4%, #d45cf9 purple 4%

### WILD (animated)

`sym00_wild_v01` · atlas · 28 parts · largest 230×230 · sheet `sheets/sym00_wild_v01.webp`

- **Role:** The wild's win animation: the red FU medallion tile flashes, turns gold and settles back. Seen on the real screens on reel 2 during a 6-ways ingot win.
- **Subject:** A square tile: a gold FU character (福) with a dark red outline at the centre of a symmetrical red-orange lacquer medallion, four red scroll motifs pointing to the corners, teal and gold filigree between them, on a near-black square.
- **Style:** Chinese New Year decoration: symmetrical papercut-like ornament around a single luck character, like a door charm.
- **Rendering:** Painted tile in two states (wild, red; wild_gold, gold) cross-faded, with additive star, shine and sparkle layers drawn on top.
- **Colour:** Measured: warm orange dominates (#f7b65d 43%), then gold (#f7d211 8%), pale gold (#fde995 7%), dark red (#5e1707 7%), near-black (#1c0a0a 6%) and red (#e70c09 5%); vivid (saturation 0.716) and warm (0.97).
- **Lighting:** Lit from the centre outwards: the FU character carries the brightest highlight, and during the win a white shine sits on it (measured: light from the top).
- **Ambience:** Celebratory and ceremonial: the luck charm lighting up.
- **Materials:** Red and gold lacquer, gilded relief, a glossy gold character.
- **Variants:** Two tile states, `wild` (red ground) and `wild_gold` (gold ground), plus a separate `text` part for the FU character alone.
- **Motion:** From the motion sheet (one animation, `win`, 1.5 s): the tile flashes white-gold with stars and sparkles in the first half, shows the gold version, then returns to the red tile.
- **Construction:** Spine 4.1.24 rig: 23 bones, 41 slots, 32 region attachments and 8 path attachments, screen-blended light slots, a 23-frame sparkle sequence; one 2048x256 atlas page. Drawn here with Spine's own 4.1 runtime (prep/skel.js).
- **Notes:** The rules state that the WILD appears only on reels 2 to 4 and that one or more WILD on screen may trigger the FU BABIES BONUS.
- **Skeleton (from the file):** Spine 4.1.24 · 23 bones · 41 slots · 32 region, 8 path · animations: win (1.5 s)
- **Measured:** mid-tone, vivid, warm, high contrast · brightness 57% · saturation 72% · contrast 63% · warm 97% / cool 3% · brighter towards: top (1)
- **Palette (measured):** #f7b65d orange 43%, #f7d211 gold 8%, #5e1707 dark red 7%, #fde995 light gold 7%, #1c0a0a black 6%, #e70c09 red 5%

### Reel symbols (stills)

`symbols` · atlas · 25 parts · largest 300×390 · sheet `sheets/symbols.webp`

- **Role:** The still picture of every reel symbol: 15 symbols, five of them also as a backing tile and a cut-out object. The real screens show them on the 5x3 reels a cell about 160 px wide at 1280x720; the client's rules name the WILD, the SINGLE, DOUBLE and TRIPLE DRUM, the INGOT, the GOLDEN FISH and the PEACH.
- **Subject:** A gold FU character (福) on a red and gold lacquer medallion tile (the wild, sym00); five high symbols, each a gold object on its own coloured tile: a gold guardian lion on red with a Greek-key border (sym01), a gold Chinese junk with full sails on blue (sym02), a gold-coin money tree in an ingot pot on magenta (sym03), a gold ingot on a carved red stand on green lattice (sym04) and three gold cash coins with red cord and tassel on plum (sym05); six royals A, K, Q, J, 10 and 9; and three drum symbols: one red drum on a red tile (sym12), red and purple drums on a purple tile (sym13), and red, purple and green drums on a green tile (sym14).
- **Style:** Classic Asian-fortune slot iconography in the Dancing Drums manner: auspicious gold objects (lion, junk, money tree, ingot, cash coins) each set on a saturated jewel-coloured square, with bubble-cut royals that each carry three small stars.
- **Rendering:** Polished digital painting with a metallic gold treatment on every high symbol (sharp specular highlights, warm bounce, dark outline), flat-gradient tiles with a faint embossed pattern (cloud scrolls, waves, lattice) and a thin light border, and glossy plastic-like royals with a white outline and a dark drop edge.
- **Colour:** Measured over the sheet: dark red leads (#750f0a 16%), then pale gold (#f6e182 9%), near-black (#1b0b0b 7%), red (#c5110c 5%), dark magenta (#401c31 5%, #8a0e6a 4%) and green (#11a943 4%); vivid (saturation 0.765) and high contrast (0.762). Each high symbol is told apart by its tile colour (red, blue, magenta, green, plum) since the objects are all gold; the royals are one colour each (pink A, orange K, yellow Q, blue J, red 10, green 9).
- **Lighting:** Top and top-left key light on nearly every piece (10 of the measured parts from the top, 7 from the top-left), with hot white specular spots on the gold and soft radial light in the middle of each tile.
- **Ambience:** Festive, prosperous and loud: a Lunar New Year shop window of gold luck charms, every cell glowing.
- **Materials:** Polished and cast gold (lion, junk, ingot, coins, money-tree coins), red lacquered wood (the ingot stand), silk cord and tassel, drum hide and lacquered drum bodies with gold dragon relief, glossy enamel for the royals.
- **Variants:** sym01 to sym05 each come in three files: the full symbol, the tile alone (`_bg`) and the object alone (`_ol`), so the object can be lifted off its tile (inference: for the win or a nudge). The three drum symbols are one series: one, two and three drums, each on its own tile colour (red, purple, green); all three are stored taller than the rest, 300x390, and the double and triple spill over the top of their tile.
- **Motion:** None in this unit: these are stills. The wild and the drums have their own rigs (sym00_wild_v01, drum_v02). On the real screens the reels blur vertically while they turn and a ways win names itself in a dark strip ('6 WAYS PAY $3.00') while the wild tile flashes.
- **Construction:** One 'Red 7 Exporter' sprite sheet on one 3490x472 page: 22 frames stored at 230x230 and the three drum symbols at 300x390, each frame under its symbol's code (sym00 to sym14). The pay names come from the client's rules; which code is which object is read from the pictures.
- **Notes:** The rules state that the WILD substitutes for all symbols and appears only on reels 2 to 4, that 3 or more scattered SINGLE, DOUBLE or TRIPLE DRUM (or WILD) on adjacent reels from the left award that drum's free spins, and that ways pay from the leftmost reel. The INGOT, GOLDEN FISH and PEACH named in the rules as reel replacements and nudges are the babies' thrown gifts (baby_grand), not frames of this sheet.
- **Measured:** mid-tone, vivid, warm, high contrast, hard-edged · brightness 42% · saturation 76% · contrast 76% · warm 76% / cool 14% · brighter towards: top (10), top-left (7), left (1)
- **Palette (measured):** #750f0a dark red 16%, #f6e182 gold 9%, #1b0b0b black 7%, #c5110c red 5%, #401c31 dark magenta 5%, #8a0e6a dark magenta 4%


## Characters

Mascots and full-figure character art, as skeletons and as painted poses.

### 3D drum texture: green

`DDUE_drum_GREEN_dif` · atlas · 1 parts · largest 1024×1024 · sheet `sheets/DDUE_drum_GREEN_dif.webp`

- **Role:** The colour map of the green 3D drum (GreenDrum3D).
- **Subject:** The same layout as the red map: lion-head handle, flame and cloud ornaments, the coiled dragon, the hide disc, a green body panel with a dark centre, a dark stick with blue and gold bands and a green gem dot.
- **Style:** As the red map.
- **Rendering:** Painted texture with baked shading.
- **Colour:** Measured: brown (#5f1c01 34%), dark green (#182920 14%), green (#02a049 10%), red (#b32a02 9%), pale gold (#fde983 9%), orange (#db6003 7%), bright green (#00df78 6%) and gold (#facd0e 4%).
- **Lighting:** Baked light from the right (measured).
- **Ambience:** Festive.
- **Materials:** Hide, green lacquer, gilded relief.
- **Variants:** One of three colour maps on one mesh.
- **Motion:** None in the texture; see DDUE_drum_RED_dif.
- **Construction:** One 1024x1024 JPEG, used by green.gltf (same mesh and normal map as the red drum).
- **Notes:** The tool's sorting left it in Other.
- **Measured:** mid-tone, vivid, warm, high contrast, hard-edged · brightness 36% · saturation 84% · contrast 82% · warm 75% / cool 13% · brighter towards: right (1)
- **Palette (measured):** #5f1c01 brown 34%, #182920 dark green 14%, #02a049 green 10%, #b32a02 red 9%, #fde983 light gold 9%, #db6003 orange 7%

### 3D drum texture: red

`DDUE_drum_RED_dif` · atlas · 1 parts · largest 800×800 · sheet `sheets/DDUE_drum_RED_dif.webp`

- **Role:** The colour map of the red 3D drum (the manifest's RedDrum3D, in the base game's group).
- **Subject:** The drum laid flat as a texture: a gold lion-head ring handle, gold flame and cloud ornaments, a coiled gold dragon with scales and teeth, a pale hide disc with a black rim, a red body panel with a dark centre, and a red drumstick with blue and gold bands.
- **Style:** The drum symbols' ornament (dragon relief, lion handles) unwrapped for a 3D model.
- **Rendering:** Painted texture with the shading baked in (highlights and shadows painted on the gold), meant to be lit again by a normal map in 3D.
- **Colour:** Measured: dark red (#670604 43%), red (#b30918 14%), brown-orange (#b44a0a 10%), pale gold (#fde983 9%), orange (#e0790c 6%), bright red (#e70914 4%), gold (#f8cb14 4%) and black (#1d1b1a 4%).
- **Lighting:** Baked top-right light on the relief (measured).
- **Ambience:** Festive, as the drums everywhere.
- **Materials:** Hide, red lacquer, gilded relief.
- **Variants:** Red, green and purple maps share one layout; only the body colour, a gem dot and the stick change.
- **Motion:** None in the texture. The model it dresses has one animation, `drum_meshAction`, 0.46 s long (read from the .gltf the client loaded in this run's play session).
- **Construction:** One 800x800 JPEG (the green and purple maps are 1024x1024). Its model, read from the client's red.gltf in the play session: one mesh of 37,856 vertices and 146,403 indices in drum.bin (1.5 MB, shared by the three drums), one PBR material with this colour map and DDUE_drum_normal, nodes for five handle controls, two sticks and the drum, exported by the Khronos glTF Blender I/O 4.4.55.
- **Notes:** The .gltf files were not kept by the capture; the play session saved them to the scratchpad only. Where the 3D drums are drawn: when three drums triggered the free spins, large drums in perspective flew across the screen into the Select a Feature screen, one so close that it filled the frame (real screens), far larger than the drum rig's parts (its largest is 265 px wide); by inference those are the 3D drums, and the tower's drums, which look more saturated on screen than in the painted cast picture, may be too.
- **Measured:** mid-tone, vivid, warm, high contrast, hard-edged · brightness 30% · saturation 88% · contrast 83% · warm 99% / cool 1% · brighter towards: top-right (1)
- **Palette (measured):** #670604 dark red 43%, #b30918 red 14%, #b44a0a brown 10%, #fde983 light gold 9%, #e0790c orange 6%, #e70914 red 4%

### 3D drum normal map

`DDUE_drum_normal` · atlas · 1 parts · largest 1024×1024 · sheet `sheets/DDUE_drum_normal.webp`

- **Role:** The normal map shared by the three 3D drums: it gives the flat colour maps their relief under the client's light.
- **Subject:** The drum's ornaments as relief: the dragon's scales, the flames and clouds, the lion handle's ring and a fine grain over the hide disc.
- **Style:** Technical texture, not a picture.
- **Rendering:** A tangent-space normal map (the lilac-blue ground is a flat surface; the coloured edges are slopes).
- **Colour:** Measured: lilac-blue (#8080fd 94%) with blues (#87bee2 2%, #5b4edf 2%). These are surface directions, not colours anyone sees; they make up 14% of the characters' measured table.
- **Lighting:** None of its own; it shapes how light falls on the drums.
- **Ambience:** None.
- **Materials:** Describes raised gold relief and hide grain.
- **Variants:** One map for all three drums.
- **Motion:** None.
- **Construction:** One 1024x1024 PNG, named by each .gltf as its normalTexture.
- **Notes:** Sorted with the drums it belongs to; it carries no art direction of its own.
- **Measured:** mid-tone, saturated, cool, low contrast, hard-edged · brightness 54% · saturation 51% · contrast 17% · warm 0% / cool 100%
- **Palette (measured):** #8080fd blue 94%, #87bee2 blue 2%, #5b4edf blue 2%

### 3D drum texture: purple

`DDUE_drum_purple_dif` · atlas · 1 parts · largest 1024×1024 · sheet `sheets/DDUE_drum_purple_dif.webp`

- **Role:** The colour map of the third 3D drum, which the manifest calls GoldDrum3D and whose file is Purple.gltf.
- **Subject:** The same layout: lion-head handle, ornaments, dragon, hide disc, a magenta-purple body panel with a dark centre, a dark stick and a magenta gem dot.
- **Style:** As the red map.
- **Rendering:** Painted texture with baked shading.
- **Colour:** Measured: dark red (#630402 24%), red (#af1202 13%), dark purple (#22182b 12%), red-orange (#e03803 10%), pale gold (#fdea83 9%), magenta (#db07f3 9%), orange (#fbba08 8%) and purple (#9902cb 7%).
- **Lighting:** Baked top-right light (measured).
- **Ambience:** Festive.
- **Materials:** Hide, purple lacquer, gilded relief.
- **Variants:** One of three colour maps on one mesh.
- **Motion:** None in the texture; see DDUE_drum_RED_dif.
- **Construction:** One 1024x1024 JPEG, used by Purple.gltf.
- **Notes:** Its id in the manifest says gold while its colour is purple: a leftover name (inference).
- **Measured:** mid-tone, vivid, warm, high contrast, hard-edged · brightness 31% · saturation 84% · contrast 83% · warm 80% / cool 14% · brighter towards: top-right (1)
- **Palette (measured):** #630402 dark red 24%, #af1202 red 13%, #22182b dark purple 12%, #e03803 red 10%, #fdea83 light gold 9%, #db07f3 magenta 9%

### The drum tower with the four Fu Babies (landscape)

`drums_landscape` · atlas · 1 parts · largest 779×1307 · sheet `sheets/drums_landscape.webp`

- **Role:** The painted cast that stands at the left of the base game on the desktop layout: the real screens show the same composition beside the reels.
- **Subject:** A green drum on top with the Grand boy sitting on it, a purple drum and a red drum stacked below, the Major girl at the left of the green drum, the Mini girl with her peach at the bottom left and the Minor boy with his koi at the bottom right.
- **Style:** A group portrait in the series' manner: festival drums and lucky children piled into a tower.
- **Rendering:** One flattened painted picture with a transparent ground (35% of its pixels clear), drums shaded as smooth glossy 3D forms.
- **Colour:** Measured: pale gold (#f8ed9e 22%, the drum tops), brown (#8c4d33 14%), orange (#c4864b 11%), dark brown (#372c28 10%), skin (#d6ac90 10%), cream (#f2eddc 4%), gold (#e8c253 4%) and green (#7bef94 2%).
- **Lighting:** Soft top light on the drum heads, rosy faces.
- **Ambience:** Cheerful and busy: the whole cast on show.
- **Materials:** Drum hide, lacquered drum bodies with gold dragon relief and lion-ring handles, the babies' silk and skin.
- **Variants:** A portrait version, drums_portrait.
- **Motion:** None in the picture. On the real screens the drums in the tower look more saturated than in this file; by inference the client draws its three 3D drums (DDUE_drum_*) over this picture's drums.
- **Construction:** One 779x1307 PNG.
- **Notes:** The tool's sorting left it in Other.
- **Measured:** mid-tone, saturated, warm, high contrast, hard-edged, strong highlights · brightness 60% · saturation 44% · contrast 79% · warm 84% / cool 9%
- **Palette (measured):** #f8ed9e light gold 22%, #8c4d33 brown 14%, #c4864b orange 11%, #372c28 brown 10%, #d6ac90 orange 10%, #f2eddc light yellow 4%

### The drum tower with the four Fu Babies (portrait)

`drums_portrait` · atlas · 1 parts · largest 947×857 · sheet `sheets/drums_portrait.webp`

- **Role:** The cast picture for the portrait (phone) layout; not seen in this run.
- **Subject:** The same cast spread wider and lower: the green drum with the Grand boy at the back, the purple and red drums in front, the Major girl at the left, the Mini girl at the bottom left, the Minor boy and his koi at the right.
- **Style:** As drums_landscape.
- **Rendering:** One flattened painted picture on a transparent ground.
- **Colour:** Measured: pale gold (#f9f2ad 22%), orange-brown (#935036 12%), dark brown (#413631 12%), orange (#c17b4a 10%), skin (#d6af93 9%), cream (#f9f8f1 4%), gold (#f6e763 4%) and magenta (#df47f0 3%).
- **Lighting:** Top-right light (measured) on the drum heads.
- **Ambience:** As the landscape version.
- **Materials:** As the landscape version.
- **Variants:** The landscape version is drums_landscape.
- **Motion:** None.
- **Construction:** One 947x857 PNG.
- **Notes:** The tool's sorting left it in Other.
- **Measured:** bright, saturated, warm, high contrast, hard-edged, strong highlights · brightness 62% · saturation 41% · contrast 79% · warm 80% / cool 10% · brighter towards: top-right (1)
- **Palette (measured):** #f9f2ad light gold 22%, #935036 orange 12%, #413631 brown 12%, #c17b4a orange 10%, #d6af93 orange 9%, #f9f8f1 light yellow 4%

### Minor Fu Baby

`baby_minor` · atlas · 43 parts · largest 278×269 · sheet `sheets/baby_minor.webp`

- **Role:** The Minor baby: in the base game's tower he sits at the bottom right by the purple drum (real screens), and his portrait marks the MINOR plaque.
- **Subject:** A smiling boy with a shaved head, a black top-knot tied with a red bow and a small blue forehead mark, in a purple and blue outfit with jade bracelets, hugging an iridescent blue-and-pink koi fish.
- **Style:** Fu Baby portrait, as the others.
- **Rendering:** Cut-out painted parts with mesh deformation (fish body, fins and whiskers in several pieces, sleeves, trousers), soft drop shadow, additive glow and fireworks.
- **Colour:** Measured: near-black (#180c0d 20%), near-white (#fbfcfa 16%), skin (#ecc2a1 13%), grey (#adaaaa 12%), dark magenta (#450b43 5%), pale cream (#e0dfce 4%), cyan (#10b3e9 2%) and red (#e70405 2%).
- **Lighting:** Light from the right (measured: 4 parts), with a pearly sheen on the fish scales.
- **Ambience:** Content and calm, the quietest of the four.
- **Materials:** Skin, hair, silk, jade, glossy fish scales and fins.
- **Variants:** Landscape and portrait throws.
- **Motion:** From the motion sheet (`minor_throw`, 5.63 s): he rocks and smiles in a purple glow with rays and fireworks; the fish's fins and whiskers move as separate pieces. The purple sits with the purple drum beside him (inference).
- **Construction:** Spine 4.1.24 rig: 132 bones, 42 slots, 13 region and 29 mesh attachments, the most bones of the four; fireworks sequence (8); one 2048x512 page. Drawn with Spine's own 4.1 runtime (prep/skel.js).
- **Notes:** The koi is an abundance symbol; the rules name the GOLDEN FISH as a gift that can nudge one of the first three reels.
- **Skeleton (from the file):** Spine 4.1.24 · 132 bones · 42 slots · 13 region, 29 mesh · animations: minor_throw_landscape (5.63 s), minor_throw_portrait (5.63 s)
- **Measured:** mid-tone, saturated, warm and cool mixed, medium contrast, strong highlights · brightness 52% · saturation 42% · contrast 44% · warm 59% / cool 17% · brighter towards: right (4), left (1), top-left (1)
- **Palette (measured):** #180c0d black 20%, #fbfcfa light green 16%, #ecc2a1 light orange 13%, #adaaaa grey 12%, #450b43 dark magenta 5%, #e0dfce light yellow 4%

### Fu Bat

`bat_v01` · atlas · 73 parts · largest 604×960 · sheet `sheets/bat_v01.webp`

- **Role:** The Fu Bat of the free spins: the real screens of the single-drum free spins show it at the top left, glowing in a gold burst; the rules state that during free spins the Fu Bat at the top may add a WILD to the reels and may trigger the FU BABIES BONUS (not seen).
- **Subject:** A red bat in ornamental form: scrolled flame-like wings studded with gold, a slim red body and a round gold coin with a square hole held over its head; and a red square ground for a transition.
- **Style:** The bat as a Chinese luck emblem (a pun on 'fu', fortune), drawn as decorative ornament rather than an animal.
- **Rendering:** Painted glossy red lacquer wings and body with gold studs, separate blurred copies of wings and body for fast motion, black shadow shapes, additive shine, lightning and particle sequences.
- **Colour:** Measured: gold (#fde45b 34%), dark red (#540303 20%), orange (#fb9e0b 17%), red (#990e0d 6%), black (#000000 6%, the shadows), cream (#fffbee 5%), bright red (#ef200d 4%) and yellow (#fded05 3%).
- **Lighting:** Top-left and top-right light (measured: 3 each), a hot glow behind the coin.
- **Ambience:** Lucky and lively: a charm that brings the wild.
- **Materials:** Red lacquer, gold studs and coin, light.
- **Variants:** Sharp and blurred wings and body; a coin and a blurred coin.
- **Motion:** From the motion sheet: `collect` (0.33 s) a quick pulse; `freespins` (1.33 s) the bat flashes in and settles; `freespins_loop` (41.67 s) a slow breathing glow; `transition_bat` (1.5 s) a flock of bats fills a red square and dissolves into gold particles.
- **Construction:** Spine 4.1.24 rig: 29 bones, 54 slots, 57 region attachments, screen-blended light; sequences of lightning (15) and particles (20 and 21); five 2048x2048 pages. Drawn with Spine's own 4.1 runtime (prep/skel.js).
- **Notes:** The tool's sorting left it in Other; it is a feature character. The gold bat that the Grand baby throws is a separate picture (baby_grand, trail).
- **Skeleton (from the file):** Spine 4.1.24 · 29 bones · 54 slots · 57 region · animations: collect (0.33 s), freespins (1.33 s), freespins_loop (41.67 s), transition_bat (1.5 s)
- **Measured:** mid-tone, vivid, warm, low contrast, strong highlights · brightness 55% · saturation 74% · contrast 20% · warm 96% / cool 0% · brighter towards: top-left (3), top-right (3), bottom-left (1)
- **Palette (measured):** #fde45b gold 34%, #540303 dark red 20%, #fb9e0b orange 17%, #990e0d red 6%, #000000 black 6%, #fffbee light gold 5%

### Grand Fu Baby and the babies' thrown gifts

`baby_grand` · atlas · 212 parts · largest 377×254 · sheet `sheets/baby_grand.webp`

- **Role:** The Grand baby, who sits on top of the green drum in the base game's tower (real screens), with the throw that marks the GRAND, and the gifts the babies throw onto the reels: ingots, gold bats, golden fish and peaches with their glitter trails.
- **Subject:** A laughing chubby boy with a shaved head, black hair tufts, a red jewelled headband with ribbons, a yellow-gold silk tunic, green trousers and embroidered shoes, holding a gold ingot-shaped ornament; and the gifts: a gold ingot, a gold bat with a FU coin, a gold and a natural koi fish, a pink and a gold peach.
- **Style:** The Fu Babies of the Dancing Drums series: round-faced lucky children in a polished cartoon realism, posed like New Year prints.
- **Rendering:** Cut-out painted parts (head, hair pieces, eyes, eye whites, closed eyes, mouth, teeth, tongue, body, arms, hands, legs, feet, scarf, ribbons) with mesh deformation for the soft parts, separate soft shadows, and gold gifts rendered as glossy metal with white highlights; glitter trails and fireworks as frame sequences.
- **Colour:** Measured: gold (#f8e123 23%), dark red (#551006 12%), orange (#e2980d 11%), near-white (#fbf8f3 8%), dark orange (#bc600b 7%), near-black (#16120f 6%), grey (#aba9ac 5%) and brown-red (#942d0a 4%); vivid (saturation 0.674) and warm.
- **Lighting:** Warm top and top-left light (measured), rosy cheeks and a hot shine on the gold; during the throw a gold glow surrounds him.
- **Ambience:** Joyful and generous: a child throwing luck around.
- **Materials:** Skin, black hair, silk, embroidered cloth, polished gold, peach skin, fish scales.
- **Variants:** Landscape and portrait versions of every throw; gifts thrown to the side or onto the reels (`throw_ingot_reels`, `throw_bat_reels`); gifts in natural colour and in gold (Thrown_Fish and Thrown_Fish_Gold, Thrown_Peach and Thrown_Peach_Gold).
- **Motion:** From the motion sheet: `grand_throw` (5.63 s) he rocks and laughs inside a gold glow; each `throw_…` (1 to 1.71 s) sends a gift along an arc with a glitter trail, the reel versions growing the gift as it lands; ten trail animations (1.17 s) are the arcs alone.
- **Construction:** Spine 4.1.24 rig: 105 bones, 56 slots, 47 region, 18 mesh and 2 path attachments, screen-blended light; frame sequences of fireworks (8) and six trail sets (20 to 30 frames); one 2048x1024 page. Drawn with Spine's own 4.1 runtime (prep/skel.js).
- **Notes:** The rules state that during a spin up to three positions may be replaced by WILD or INGOT and that the GOLDEN FISH and PEACH can nudge one of the first three reels: these gifts are those replacements (inference from the names). The rig sits in a folder at half scale (`babies/0.5`).
- **Skeleton (from the file):** Spine 4.1.24 · 105 bones · 56 slots · 47 region, 18 mesh, 2 path · animations: grand_throw_landscape (5.63 s), grand_throw_portrait (5.63 s), throw_bat_freespins (0 s), throw_bat_landscape (1.29 s), throw_bat_portrait (1.38 s), throw_bat_reels_landscape (1 s), throw_bat_reels_portrait (1 s), throw_fish_landscape (1.71 s), throw_fish_portrait (1.71 s), throw_ingot_landscape (1.25 s), throw_ingot_portrait (1.25 s), throw_ingot_reels_landscape (1 s), throw_ingot_reels_portrait (1 s), throw_peach_landscape (1.71 s), throw_peach_portrait (1.58 s), trails/trail_landscape_a (1.17 s), trails/trail_landscape_b (1.17 s), trails/trail_landscape_c (1.17 s), trails/trail_landscape_d (1.17 s), trails/trail_landscape_e (1.17 s), trails/trail_portrait_a (1.17 s), trails/trail_portrait_b (1.17 s), trails/trail_portrait_c (1.17 s), trails/trail_portrait_d (1.17 s), trails/trail_portrait_e (1.17 s)
- **Measured:** mid-tone, vivid, warm, medium contrast, strong highlights · brightness 59% · saturation 67% · contrast 44% · warm 84% / cool 6% · brighter towards: top-left (3), top (3), bottom (2)
- **Palette (measured):** #f8e123 gold 23%, #551006 dark red 12%, #e2980d orange 11%, #fbf8f3 light orange 8%, #bc600b orange 7%, #16120f black 6%

### Major Fu Baby

`baby_major` · atlas · 44 parts · largest 278×269 · sheet `sheets/baby_major.webp`

- **Role:** The Major baby: in the base game's tower she sits at the left of the green drum (real screens), and her portrait marks the MAJOR plaque.
- **Subject:** A laughing girl with black hair in two buns, a pearl headband with red flowers, a pink jacket with white fur trim and gold pattern, hugging a gold ingot.
- **Style:** Fu Baby portrait in the series' polished cartoon realism.
- **Rendering:** Cut-out painted parts with mesh deformation (separate eyes open, eyes looking down, fur pieces, ribbons, flowers), a soft drop shadow, additive glow, rays and fireworks.
- **Colour:** Measured: near-black (#180c0c 21%, hair and shadow), near-white (#f8faf8 17%, the glow), red-brown (#89331f 11%), grey (#a7aaaa 8%), skin (#efd9b7 8%), pink (#d64979 7%), gold (#f6cf11 5%) and peach (#eca78d 4%).
- **Lighting:** Top-left light (measured: 6 parts), pink cheeks, a white shine on the ingot.
- **Ambience:** Sweet and cheerful.
- **Materials:** Skin, hair, pearls, silk with fur trim, gold.
- **Variants:** Landscape and portrait throws.
- **Motion:** From the motion sheet (`major_throw_landscape` and `_portrait`, 5.63 s): she laughs and bounces inside a green glow with rays and fireworks, and settles. The green matches the drum she sits by in the tower (inference).
- **Construction:** Spine 4.1.24 rig: 97 bones, 36 slots, 19 region and 19 mesh attachments; fireworks sequence (8); one 2048x512 page. Drawn with Spine's own 4.1 runtime (prep/skel.js).
- **Notes:** In the pick bonus her coin glows pink and the MAJOR plaque title is magenta; her throw glow is green (as drawn).
- **Skeleton (from the file):** Spine 4.1.24 · 97 bones · 36 slots · 19 region, 19 mesh · animations: major_throw_landscape (5.63 s), major_throw_portrait (5.63 s)
- **Measured:** mid-tone, saturated, warm, medium contrast, strong highlights · brightness 51% · saturation 46% · contrast 50% · warm 75% / cool 6% · brighter towards: top-left (6), bottom-right (2), top (2)
- **Palette (measured):** #180c0c black 21%, #f8faf8 light green 17%, #89331f red 11%, #a7aaaa grey 8%, #efd9b7 light orange 8%, #d64979 red 7%

### Mini Fu Baby

`baby_mini` · atlas · 42 parts · largest 278×269 · sheet `sheets/baby_mini.webp`

- **Role:** The Mini baby: in the base game's tower she sits at the bottom left by the red drum (real screens), and her portrait marks the MINI plaque.
- **Subject:** A girl with closed laughing eyes, two black ponytails with blue bows, a blue silk outfit with gold roundels and a red apron, hugging a large pink peach with green leaves.
- **Style:** Fu Baby portrait, as the others.
- **Rendering:** Cut-out painted parts with mesh deformation (ponytails, bows, leaves, sleeves), soft drop shadow, additive glow and fireworks.
- **Colour:** Measured: near-black (#190d0d 22%), near-white (#fdf9f7 17%), skin (#f0cfaf 8%), pink (#e99588 8%), grey (#aba8a7 8%), deep blue (#151e91 7%), dark red (#831310 7%) and grey-brown (#433d39 3%).
- **Lighting:** Soft light from below-left and top-right (measured), rosy cheeks, a glossy peach.
- **Ambience:** Gentle and happy.
- **Materials:** Skin, hair, silk satin, a velvety peach, leaves.
- **Variants:** Landscape and portrait throws.
- **Motion:** From the motion sheet (`mini_throw`, 5.63 s): she sways and laughs in a pink glow with rays and fireworks. The pink sits with the red drum beside her (inference).
- **Construction:** Spine 4.1.24 rig: 114 bones, 37 slots, 13 region and 25 mesh attachments; fireworks sequence (8); one 2048x512 page. Drawn with Spine's own 4.1 runtime (prep/skel.js).
- **Notes:** The peach is a longevity symbol; the rules name the PEACH as a gift that can nudge one of the first three reels.
- **Skeleton (from the file):** Spine 4.1.24 · 114 bones · 37 slots · 13 region, 25 mesh · animations: mini_throw_landscape (5.63 s), mini_throw_portrait (5.63 s)
- **Measured:** mid-tone, saturated, warm and cool mixed, medium contrast, strong highlights · brightness 47% · saturation 47% · contrast 47% · warm 63% / cool 16% · brighter towards: bottom-left (4), bottom (3), top-right (3)
- **Palette (measured):** #190d0d black 22%, #fdf9f7 light orange 17%, #f0cfaf light orange 8%, #e99588 red 8%, #aba8a7 grey 8%, #151e91 blue 7%


## Logo and title

The game's own wordmark.

### Loading cards and the game logo

`loading` · atlas · 9 parts · largest 800×788 · sheet `sheets/loading.webp`

- **Role:** The pieces of the three loading cards the real screens show in turn (the four babies, the pick board on a curtain, the five drums), the large game logo, the load bar and the provider's mark.
- **Subject:** The DANCING drums TOWER logo (720x393): 'DANCING' in red-orange capitals with a gold outline, 'drums' in a brush-like lowercase, three drums (red, green, purple) with crossed sticks between, and 'TOWER' in red block capitals with a gold outline and a TM; the four Fu Babies grouped on a gold burst (800x788); the pick board on a red curtain, tilted (827x730); five drums with sticks, red, green and purple (652x642); a dark red strip, the load bar parts and the Light & Wonder mark.
- **Style:** The series' brand: Chinese-fortune display lettering mixing a classic serif-like capital with a playful brush lowercase.
- **Rendering:** Painted cards with soft glows behind; the logo letters bevelled and glossy with a thick gold rim.
- **Colour:** Measured: dark red (#440e16 35%), orange-brown (#a65a26 13%), dark red (#830e0d 9%), pale gold (#f2dc98 8%), gold (#f6d33e 8%), cream (#f6f0e0 2%) and red (#cb0a06 2%).
- **Lighting:** Light from the right and the top (measured), gold bursts behind each card.
- **Ambience:** A bright welcome that states the three promises: Fu Babies trigger features, the pick bonus wins jackpots or free spins, and three like drums give free spins (the cards' own lines).
- **Materials:** Gold, lacquer, silk, drum hide, all glossy.
- **Variants:** Three cards (feature_a, b, c); the logo here and a small logo in the base game (basegame: game_logo).
- **Motion:** None in the files; the cards change in turn on the real screens while the bar fills, and CLICK ANYWHERE TO CONTINUE turns white when loading ends.
- **Construction:** One 'Red 7 Exporter' sheet on one 2048x2048 page, 9 frames.
- **Notes:** The loading lines are the client's own text (translations): 'FU BABIES MAY TRIGGER FEATURES!', 'WIN JACKPOTS OR TRIGGER FREE SPINS THROUGH THE FU BABIES BONUS!', 'LAND 3 OR MORE OF THE SAME [drums] FOR FREE SPINS.'
- **Measured:** mid-tone, vivid, warm, high contrast · brightness 39% · saturation 70% · contrast 65% · warm 86% / cool 5% · brighter towards: right (1), top (1)
- **Palette (measured):** #440e16 dark red 35%, #a65a26 orange 13%, #830e0d dark red 9%, #f2dc98 light gold 8%, #f6d33e gold 8%, #f6f0e0 light orange 2%


## Win celebrations and banners

Big-win tiers, feature intro and outro banners, prize bursts.

### WINNER banner (animated)

`winner` · atlas · 16 parts · largest 307×305 · sheet `sheets/winner.webp`

- **Role:** A short 'WINNER' title with flares and sparkles, in landscape and portrait timing; where the client shows it was not seen in this run (inference: over a prize award).
- **Subject:** The word WINNER in bronze-gold serif capitals with a dark outline (305x66), a horizontal lens flare (350x167), a four-point star flare (307x305) and a 13-frame ring of gold sparkles.
- **Style:** Classic casino award title: metallic serif capitals on a light flare.
- **Rendering:** A painted lettering sprite scaled by the rig, flares and sparkles drawn on black for screen blending.
- **Colour:** Measured: black (#0d0702 48%, the flares' ground), orange (#f2a045 12%), gold (#fae26d 10%), brown (#572f06 10%), bronze (#984d10 6%), salmon (#ee9982 5%), dark gold (#c6820b 2%) and yellow (#f9e112 2%).
- **Lighting:** Lit by its own flare from behind (measured: top light on the letters).
- **Ambience:** A short, bright fanfare.
- **Materials:** Polished bronze and gold lettering, light.
- **Variants:** `landscape` and `portrait` intros and loops, the same art.
- **Motion:** From the motion sheet: the intro (0.79 s) drops the word in from a large size to its place while a sparkle ring bursts round it; the loop (20.83 s) keeps a horizontal flare gleaming behind the word.
- **Construction:** Spine 4.1.24 rig: 4 bones, 5 slots, 4 region attachments, screen-blended; one 13-frame sparkle sequence; one 2048x512 page. Drawn with Spine's own 4.1 runtime (prep/skel.js).
- **Notes:** The tool's sorting left it in Other.
- **Skeleton (from the file):** Spine 4.1.24 · 4 bones · 5 slots · 4 region · animations: landscape (0.79 s), landscape_loop (20.83 s), portrait (0.79 s), portrait_loop (20.83 s)
- **Measured:** mid-tone, vivid, warm, medium contrast · brightness 32% · saturation 71% · contrast 54% · warm 100% / cool 0% · brighter towards: top (1)
- **Palette (measured):** #0d0702 black 48%, #f2a045 orange 12%, #fae26d gold 10%, #572f06 brown 10%, #984d10 brown 6%, #ee9982 red 5%

### Big-win effects

`bigwin_fx` · atlas · 44 parts · largest 627×625 · sheet `sheets/bigwin_fx.webp`

- **Role:** The light effects of the big-win presentation (the folder is named bigwin_new): an expanding ring of gold sparks, a horizontal gold flare behind the win amount and a shine strip. No big-win lettering ships in this unit, and no big win came in play.
- **Subject:** explosion_fx: a ring of gold sparks that grows and thins (19 frames, up to 634x604); digits_fx: a long horizontal burst of gold light with sparks (24 frames, up to 841x288; the name says it sits behind the digits); shine_fx: a soft gold strip (798x299).
- **Style:** Generic gold casino light, matching the game's gold.
- **Rendering:** Frame-by-frame particle renders on black, meant for additive or screen blending.
- **Colour:** Measured: near-black (#141003 29%) and olive browns (#53440c 26%, #9f8a1c 19%), the gold light itself (#dedd54 18%) and gold (#c6c031 2%).
- **Lighting:** The parts are light sources.
- **Ambience:** A burst of celebration.
- **Materials:** Light and sparks.
- **Variants:** Three effects; four atlas pages.
- **Motion:** Frame sequences: the ring expands and fades over 19 frames; the flare flickers and stretches over 24.
- **Construction:** One 'Red 7 Exporter' sheet on four pages (up to 1901x1887), 44 frames.
- **Notes:** The big win's title and amount are probably set in a font rather than drawn (inference: no big-win lettering ships, and the client carries the Merriweather pages).
- **Measured:** mid-tone, vivid, warm, medium contrast, hard-edged · brightness 38% · saturation 78% · contrast 35% · warm 98% / cool 0%
- **Palette (measured):** #141003 black 29%, #53440c brown 26%, #9f8a1c brown 19%, #dedd54 gold 18%, #c6c031 gold 2%

### Fu Babies Bonus dressing and jackpot awards

`pick_feature` · atlas · 18 parts · largest 1920×1920 · sheet `sheets/pick_feature.webp`

- **Role:** The pieces of the FU BABIES BONUS screen and its prize: swagged red curtains that frame the pick board (the loading card shows the board on a curtain stage), a row of the four babies' medallions, the four jackpot award banners in a gold frame and the word JACKPOT in four colours, with Spanish PREMIO versions.
- **Subject:** Red velvet curtains with swags at the top and sides (1920x1920 overlay and portrait pieces); a gold award frame with coin studs (1280x585); four award banners (1206x546) each with a baby medallion and the tier name on a textured ground: red GRAND (the Grand boy), magenta MAJOR (the girl with flowers), green MINI (the girl with the peach), blue MINOR (the boy with the fish); JACKPOT and PREMIO in bevelled capitals in red-orange, pink, green and blue; the four medallions in a row (630x200).
- **Style:** Theatre stage meets lucky-dip prize card: velvet, gold frames and glossy colour-coded titles.
- **Rendering:** Painted curtains with soft folds, banners with a mottled silk ground and a painted medallion, lettering with a thick light outline, a bevel and a dark drop edge.
- **Colour:** Measured: near-black brown (#330b04 37%), dark red (#790407 13%), dark magenta (#750451 8%), dark green (#0a5c02 7%), dark blue (#08466c 7%), blue (#0d6b9f 4%), magenta (#a5067e 3%) and crimson (#af0a2c 2%): the four tier colours on the red stage.
- **Lighting:** Top light (measured: 9 parts) on the curtains' swags and the lettering's bevel.
- **Ambience:** A stage show where a prize is revealed.
- **Materials:** Velvet, gold, silk.
- **Variants:** Four tiers in English and Spanish; landscape and portrait curtain pieces.
- **Motion:** None in the sheet; the coins flip in the coins rig.
- **Construction:** One 'Red 7 Exporter' sheet on one 3708x3302 page, 18 frames.
- **Notes:** Not seen in play: the bonus did not come in this run. The tier colours here (red GRAND, magenta MAJOR, blue MINOR, green MINI) match the base game's plaques.
- **Measured:** dark, vivid, warm and cool mixed, medium contrast · brightness 22% · saturation 90% · contrast 41% · warm 70% / cool 18% · brighter towards: top (9), top-left (3), left (1)
- **Palette (measured):** #330b04 black 37%, #790407 dark red 13%, #750451 dark magenta 8%, #0a5c02 dark green 7%, #08466c dark blue 7%, #0d6b9f blue 4%


## Effects

Frame sequences, glows, particles and transitions.

### Gold curtain transition

`transition` · atlas · 25 parts · largest 1440×1440 · sheet `sheets/transition.webp`

- **Role:** A full-screen wipe between scenes (one animation, `transition`): seen on the real screens at the end of the free spins, where a gold patterned field with a band of white sparkle along its edge swept over the base game, covered the whole screen and gave way to the base game.
- **Subject:** A square gold field with a fish-scale (wave) pattern and a bright centre (1440x1440), with two 12-frame sparkle sequences: a rising wipe edge and a loop of drifting sparkles.
- **Style:** Festive gold brocade.
- **Rendering:** A painted patterned ground under a clipping mask, with screen-blended sparkle frames along the moving edge.
- **Colour:** Measured: dark gold (#7c5103 55%), gold (#b57703 30%) and white (#ffffff 14%, the sparkle).
- **Lighting:** Glow from the middle of the field and from the sparkling edge.
- **Ambience:** A curtain of luck sweeping the screen.
- **Materials:** Gold brocade, light.
- **Variants:** None.
- **Motion:** From the motion sheet (1.71 s): the gold field grows behind a band of white sparkle at its edge until it fills the frame, holds with drifting sparkles, then fades. On the real screens one frame caught the sparkle band across the middle of the screen with the gold above it; the direction of travel was not settled between frames.
- **Construction:** Spine 4.1.24 rig: 4 bones, 18 slots, 16 region attachments and one clipping attachment, screen-blended; two 2048x2048 pages. Drawn with Spine's own 4.1 runtime (prep/skel.js).
- **Notes:** The change into the Select a Feature screen used flying drums instead (real screens).
- **Skeleton (from the file):** Spine 4.1.24 · 4 bones · 18 slots · 1 clipping, 16 region · animations: transition (1.71 s)
- **Measured:** mid-tone, vivid, warm, low contrast, hard-edged, strong highlights · brightness 48% · saturation 84% · contrast 22% · warm 85% / cool 14%
- **Palette (measured):** #7c5103 brown 55%, #b57703 brown 30%, #ffffff light purple 14%

### Select-a-Feature sparkles

`select_panel` · atlas · 1 parts · largest 83×85 · sheet `sheets/select_panel.webp`

- **Role:** Orange-gold glints that twinkle over the 'Select a Feature' panels (the rig's folder is volatilityscreenanimation).
- **Subject:** One four-point star glint (83x85) placed six times.
- **Style:** Generic glint.
- **Rendering:** One sprite, screen-blended, scaled and faded by the rig.
- **Colour:** Measured: orange (#fc8a08 66%), gold (#fcc60e 22%), yellow (#fedb51 8%), pale yellow (#fff98d 3%) and near-white (#fdfed3 2%).
- **Lighting:** A light source.
- **Ambience:** A twinkle over the choice.
- **Materials:** Light.
- **Variants:** None.
- **Motion:** From the motion sheet (`idle`, 2.42 s): glints appear in turn at different places and fade.
- **Construction:** Spine 4.1.24 rig: 7 bones, 7 slots, 6 region attachments, screen-blended; one 128x128 page. Drawn with Spine's own 4.1 runtime (prep/skel.js).
- **Notes:** The panels themselves are the select_feature sheet.
- **Skeleton (from the file):** Spine 4.1.24 · 7 bones · 7 slots · 6 region · animations: idle (2.42 s)
- **Measured:** bright, vivid, warm, medium contrast, glow or soft effect · brightness 67% · saturation 91% · contrast 41% · warm 100% / cool 0%
- **Palette (measured):** #fc8a08 orange 66%, #fcc60e gold 22%, #fedb51 gold 8%, #fff98d light gold 3%, #fdfed3 light gold 2%

### Red confetti

`particle_square` · atlas · 25 parts · largest 33×35 · sheet `sheets/particle_square.webp`

- **Role:** A tumbling dark red square, 25 frames, for confetti emitters in the pick feature (its folder).
- **Subject:** A small dark red square seen turning in 3D, from face-on (up to 33x35) to edge-on.
- **Style:** Paper confetti.
- **Rendering:** Pre-rendered rotation frames.
- **Colour:** Measured: dark red (#6c0204 100%).
- **Lighting:** Flat.
- **Ambience:** Celebration.
- **Materials:** Paper.
- **Variants:** One.
- **Motion:** Frame by frame, one full tumble.
- **Construction:** One 'Red 7 Exporter' sheet on one 247x125 page, 25 frames.
- **Notes:** None.
- **Measured:** dark, vivid, warm, low contrast · brightness 10% · saturation 99% · contrast 1% · warm 100% / cool 0%
- **Palette (measured):** #6c0204 dark red 100%

### Base game drum and reveal effects

`basegame_fx` · atlas · 48 parts · largest 358×319 · sheet `sheets/basegame_fx.webp`

- **Role:** Frame sequences named for the drums and a reveal (fx_drum_a, fx_drum_b, fx_reveal): by their names and shapes, the flash when a drum strikes or lands and the burst when a symbol is revealed (inference). On the real screens drums dropped onto the reels before a spin and flashed white-gold when struck.
- **Subject:** fx_drum_a: a thin pink-white arc like a sweep of light (11 frames, up to 330x109); fx_drum_b: a firework of pink and gold sparks that opens and falls (19 frames, up to 358x319); fx_reveal: a white-pink bloom that breaks into a cluster of glowing dots (18 frames, up to 306x302).
- **Style:** Soft festive light, pinker than the gold elsewhere.
- **Rendering:** Frame-by-frame renders on black for additive blending.
- **Colour:** Measured: black (#120c0a 24%), dusky pinks and browns (#896359 22%, #4b352f 19%), near-white (#fdf7f6 14%), tan (#b98877 10%), pale pink (#d3afa3 7%) and cream (#f0d3bd 3%).
- **Lighting:** The parts are light sources.
- **Ambience:** Light pops of excitement.
- **Materials:** Light and sparks.
- **Variants:** Three sequences.
- **Motion:** Frame by frame: the arc sweeps and fades; the firework opens and drops; the bloom flashes and scatters.
- **Construction:** One 'Red 7 Exporter' sheet on one 2032x1690 page, 48 frames.
- **Notes:** The tool's sorting left it among effects by its name; kept there.
- **Measured:** mid-tone, saturated, warm, medium contrast, hard-edged, strong highlights · brightness 42% · saturation 32% · contrast 47% · warm 90% / cool 1%
- **Palette (measured):** #120c0a black 24%, #896359 red 22%, #4b352f dark red 19%, #fdf7f6 light red 14%, #b98877 orange 10%, #d3afa3 red 7%

### Spinning gold coin particle

`particle_coin` · atlas · 16 parts · largest 144×157 · sheet `sheets/particle_coin.webp`

- **Role:** A gold cash coin turning on its axis, 16 frames, for coin showers (folder coin_particle).
- **Subject:** A round gold coin with a square hole and relief, seen from face-on to edge-on.
- **Style:** The game's cash coin.
- **Rendering:** Pre-rendered rotation frames, glossy gold.
- **Colour:** Measured: orange-gold (#e89514 34%), gold (#fad317 34%), dark orange (#c85b0b 17%), light orange (#f7a94f 8%) and yellow (#fef368 4%).
- **Lighting:** Glossy, top-lit.
- **Ambience:** Money raining.
- **Materials:** Gold.
- **Variants:** One.
- **Motion:** Frame by frame, one full turn.
- **Construction:** One 'Red 7 Exporter' sheet on one 666x512 page, 16 frames.
- **Notes:** None.
- **Measured:** bright, vivid, warm, medium contrast, hard-edged · brightness 67% · saturation 87% · contrast 52% · warm 100% / cool 0%
- **Palette (measured):** #e89514 orange 34%, #fad317 gold 34%, #c85b0b orange 17%, #f7a94f orange 8%, #fef368 gold 4%

### Free-spins effects

`freespins_fx` · atlas · 76 parts · largest 393×423 · sheet `sheets/freespins_fx.webp`

- **Role:** Frame sequences of the free spins: a sparkle on the counter, rising streams of gold glitter and a transforming burst (fx_counter, fx_raise_a, fx_raise_b, fx_transform). On the real screens an 'ADDITIONAL SPINS AWARDED!' title came up over the free-spins reels.
- **Subject:** fx_counter: a streak of white and lilac sparkles (23 frames, up to 398x126); fx_raise_a: a low band of gold glitter (15 frames); fx_raise_b: gold glitter shapes rising (16 frames, up to 404x382); fx_transform: a hot gold burst with flying sparks (22 frames, up to 453x182).
- **Style:** Gold festive glitter, as the rest of the game.
- **Rendering:** Frame-by-frame renders on black for additive blending.
- **Colour:** Measured: near-black (#191106 31%), browns (#533e0d 19%, #93740c 11%), gold (#faf363 9%), cream (#fcfaed 5%) and grey-mauve (#564953 4%).
- **Lighting:** The parts are light sources.
- **Ambience:** A shower of luck.
- **Materials:** Light and glitter.
- **Variants:** Four sequences.
- **Motion:** Frame by frame: glitter rises and dissolves; the burst flares and throws sparks; the counter sparkle runs left to right (inference from the frames' shapes).
- **Construction:** One 'Red 7 Exporter' sheet on one 2022x2956 page, 76 frames.
- **Notes:** On the real screens, when the reels grew to six rows, gold glitter flames ran along the crest at the top: by inference fx_raise. The counter sparkle was not caught on a frame.
- **Measured:** mid-tone, vivid, warm, medium contrast, hard-edged, strong highlights · brightness 41% · saturation 66% · contrast 50% · warm 88% / cool 0%
- **Palette (measured):** #191106 black 31%, #533e0d brown 19%, #93740c brown 11%, #faf363 gold 9%, #fcfaed light gold 5%, #564953 grey 4%

### Pink sparkle particle

`particle` · atlas · 1 parts · largest 82×82 · sheet `sheets/particle.webp`

- **Role:** A single particle sprite, a soft pink-white star, for particle emitters (free-spins folder).
- **Subject:** A four-point star glint with a soft halo (82x82).
- **Style:** Generic sparkle.
- **Rendering:** A soft-edged sprite for additive blending.
- **Colour:** Measured: light pink (#fdb4f7 81%) and near-white pink (#ffefff 19%).
- **Lighting:** A light source.
- **Ambience:** Twinkle.
- **Materials:** Light.
- **Variants:** One.
- **Motion:** None in the file; it is emitted by the client.
- **Construction:** One 'Red 7 Exporter' sheet on one 98x98 page, 1 frame.
- **Notes:** None.
- **Measured:** bright, muted, warm and cool mixed, low contrast, glow or soft effect, strong highlights · brightness 82% · saturation 24% · contrast 13% · warm 50% / cool 0%
- **Palette (measured):** #fdb4f7 light magenta 81%, #ffefff light magenta 19%

### Thrown gifts: gold bat and gold ingot

`trail` · atlas · 2 parts · largest 292×211 · sheet `sheets/trail.webp`

- **Role:** Two gift pictures used along the babies' throw trails (the folder is named trail); the Grand baby's rig carries the same gifts.
- **Subject:** A gold bat with spread scrolled wings and a FU coin on its chest (292x211) and a gold ingot (298x202).
- **Style:** Auspicious gold charms, as on the reels.
- **Rendering:** Painted glossy gold with a soft glow and white highlights.
- **Colour:** Measured: gold (#f2c50f 58%), bright yellow (#fdf54b 20%), orange (#d1790a 17%) and pale yellow (#fefeb3 3%).
- **Lighting:** Bright, as if lit from within.
- **Ambience:** Lucky gifts in flight.
- **Materials:** Polished gold.
- **Variants:** Two gifts.
- **Motion:** None in the sheet; the throws are in baby_grand.
- **Construction:** One 'Red 7 Exporter' sheet on one 314x441 page, 2 frames.
- **Notes:** The rules state that up to three positions may become WILD or INGOT during a spin: the ingot is that replacement; the bat's role is inference (the Fu Bat's wild).
- **Measured:** bright, vivid, warm, medium contrast, strong highlights · brightness 76% · saturation 87% · contrast 48% · warm 100% / cool 0%
- **Palette (measured):** #f2c50f gold 58%, #fdf54b gold 20%, #d1790a orange 17%, #fefeb3 light gold 3%


## Game interface

Buttons, counters and panels drawn for this game.

### Buy Pass panel

`buypass` · atlas · 4 parts · largest 1500×764 · sheet `sheets/buypass.webp`

- **Role:** The game's own Buy Pass pieces: the button the real screens show at the lower left of the base game, the card art and the dark panels of the purchase screen.
- **Subject:** A blue BUY PASS badge with a gold rim and white bevelled letters (110x100); a card picture of three drums (green, purple, red) on a gold burst (580x420); a dark navy card (760x1054) and a dark navy confirm panel (1500x764).
- **Style:** Provider-standard purchase screen dressed with the game's drums.
- **Rendering:** Flat dark gradients for the panels, painted art for the card, a glossy bevelled badge.
- **Colour:** Measured: dark navy (#020c3b 88%) and gold (#f6e087 4%).
- **Lighting:** Soft top and bottom gradients on the panels (measured).
- **Ambience:** A quiet shop counter beside the loud game.
- **Materials:** Flat panels; the card's drums are lacquer and gold.
- **Variants:** The button's hover, pressed and disabled states are the provider's shared files (buypasshover, buypassclicked, buypassdisabled).
- **Motion:** None.
- **Construction:** One 'Red 7 Exporter' sheet on one 1508x1830 page with three frames, plus the 110x100 button PNG of the shared interface.
- **Notes:** The rules state: the BUY PASS gives direct access to the FREE SPINS FEATURE and the WILD does not appear in the base game during it.
- **Measured:** dark, vivid, cool, low contrast · brightness 11% · saturation 92% · contrast 14% · warm 10% / cool 89% · brighter towards: top (2), bottom (2)
- **Palette (measured):** #020c3b dark blue 88%, #f6e087 gold 4%

### The treasure bowl

`pot` · atlas · 27 parts · largest 376×256 · sheet `sheets/pot.webp`

- **Role:** The lidded bowl that sits at the top centre of the base game between the prize plaques (real screens), filling with gold coins over time; in the free spins it stands on its pagoda stand at the bottom left (real screens). The rules state that the coins in the bowl have no effect on triggering the FU BABIES BONUS.
- **Subject:** A round red lacquer bowl with a blue cloud-scroll band, gold rims and a round gold FU medallion, a domed red and gold lid topped with a gold ingot, and a heap of gold coins and ingots inside.
- **Style:** A Chinese treasure box in the series' red-blue-gold palette.
- **Rendering:** Painted parts (bowl, bowl back, lid, closed lid, lid back, coins, shadow, light, sparkle) with a clipping mask for the coin heap, and a 17-frame coin explosion.
- **Colour:** Measured: orange-gold (#dc8f1e 35%), black (#090505 18%, the shadow), gold (#fbd21b 13%), dark red (#6f1608 8%), red (#c71609 6%), brown (#ac4a14 3%), gold (#eaba53 3%) and pale gold (#faeaa7 2%).
- **Lighting:** Top and top-left light (measured) on lacquer and gold; a glow rises from the coins.
- **Ambience:** Prosperity building up.
- **Materials:** Red and blue lacquer, gold, coins.
- **Variants:** Lid open and lid closed.
- **Motion:** From the motion sheet: `fill` (5 s) the heap of coins rises in the open bowl; `close` (1.38 s) the lid drops shut; `pulse` (0.88 s) the closed bowl throbs; `explode` (3.08 s) coins burst out; `sparkle` (1.25 s) sparks around it.
- **Construction:** Spine 4.1.24 rig: 29 bones, 22 slots, 52 region, 2 mesh and one clipping attachment; one 2048x1024 page. Drawn with Spine's own 4.1 runtime (prep/skel.js).
- **Notes:** On the real screens the lid stands open with coins showing. Sorted with the game's interface because it works as a meter (it does not change the odds, by the rules).
- **Skeleton (from the file):** Spine 4.1.24 · 29 bones · 22 slots · 52 region, 2 mesh, 1 clipping · animations: close (1.38 s), explode (3.08 s), fill (5 s), pulse (0.88 s), sparkle (1.25 s)
- **Measured:** mid-tone, vivid, warm, medium contrast · brightness 44% · saturation 72% · contrast 59% · warm 96% / cool 4% · brighter towards: top (2), bottom (2), top-left (2)
- **Palette (measured):** #dc8f1e orange 35%, #090505 black 18%, #fbd21b gold 13%, #6f1608 dark red 8%, #c71609 red 6%, #ac4a14 brown 3%

### 'Select a Feature' screen

`select_feature` · atlas · 41 parts · largest 420×929 · sheet `sheets/select_feature.webp`

- **Role:** The panels of the screen the rules describe: when a drum's free spins are won, five (one drum), four (two drums) or three (three drums) options are shown, each a number of free games and a grid height, the last one random.
- **Subject:** Five tall panels (a to e) in red, magenta, blue, green and gold, each with a gold filigree frame, an upper and a lower section in normal and selected states, highlight frames and red sparkle fields; small icons of reel grids 3x5, 4x5, 5x5, 6x5 (two), 7x5 and 8x5 drawn as dark red columns with gold tops stepping up in the middle; three mystery grid icons; and gold scroll supports for text.
- **Style:** Jewel-coloured lanterns or banners in gold frames; the grid icons draw the 'tower' of growing reels.
- **Rendering:** Smooth vertical gradients with a faint cloud-scroll emboss, gold filigree frames, glowing highlight frames.
- **Colour:** Measured: dark crimson (#6b0927 20%), magenta (#c2027f 9%), pale gold (#f7ee74 7%), orange (#e4930e 6%), red (#d00216 5%), near-black (#1e0d09 5%), lime green (#88d819 4%) and yellow (#e4e125 3%).
- **Lighting:** Lit from the top (measured: 14 parts), the selected states brighter and paler.
- **Ambience:** A choice made festive: five lit banners.
- **Materials:** Silk or lacquer panels in gilded frames.
- **Variants:** Five colours, each with normal and selected top and bottom; two highlight frames; seven grid icons and three mystery icons.
- **Motion:** None in the sheet; the select_panel rig adds sparkles.
- **Construction:** One 'Red 7 Exporter' sheet on one 1820x3672 page, 41 frames.
- **Notes:** Seen three times in play (real screens): five panels for the single drum (the Mystery Pick drawing 10 free spins on 3X5 reels; the 6X5 option, 3 free spins, after which the reels grew to six rows) and four panels on the purple ground for the double drum: 15 free spins 4X5 2400 ways, 10 5X5 6300 ways, 5 6X5 14112 ways and MYSTERY PICK 5-15 free spins 2400-14112 ways, their grid icons drawn as stepped columns with gold tops (the grid_…_a/b icons). The double drum's panels are labelled by the outer reels' height (4X5) while the Information page gives its grids as 4,5,6,5,4 and so on. The icons go up to 8 rows.
- **Measured:** mid-tone, vivid, warm and cool mixed, medium contrast, hard-edged · brightness 39% · saturation 83% · contrast 45% · warm 68% / cool 17% · brighter towards: top (14), bottom (7), top-left (1)
- **Palette (measured):** #6b0927 dark red 20%, #c2027f magenta 9%, #f7ee74 gold 7%, #e4930e orange 6%, #d00216 red 5%, #1e0d09 black 5%


## Typography

Embedded fonts and lettering.

### Merriweather Italic (distance-field font)

`merriweather24pt-italic` · atlas · 1 parts · largest 1024×1024 · sheet `sheets/merriweather24pt-italic.webp`

- **Role:** A display font page; where the client uses it was not seen.
- **Subject:** The glyphs of Merriweather Italic.
- **Style:** The regular serif slanted, with cursive forms.
- **Rendering:** Multi-channel signed distance field.
- **Colour:** Measured: grey (#777876 67%) and dark grey (#434245 11%), with green (#65c065 4%): the encoding.
- **Lighting:** None.
- **Ambience:** Soft emphasis.
- **Materials:** None.
- **Variants:** One of six weights.
- **Motion:** None.
- **Construction:** One 1024x1024 PNG with its glyph json.
- **Notes:** None.
- **Measured:** mid-tone, saturated, warm and cool mixed, low contrast, glow or soft effect · brightness 44% · saturation 27% · contrast 25% · warm 36% / cool 42%
- **Palette (measured):** #777876 grey 67%, #434245 grey 11%, #65c065 green 4%, #483e82 blue 3%, #3dd83d green 3%, #c16464 red 3%

### Merriweather Bold (distance-field font)

`merriweather24pt-bold` · atlas · 1 parts · largest 1024×1024 · sheet `sheets/merriweather24pt-bold.webp`

- **Role:** A display font page; where the client uses it was not seen.
- **Subject:** The glyphs of Merriweather Bold: Latin with accents, Greek and Cyrillic.
- **Style:** The serif at a lighter heavy weight.
- **Rendering:** Multi-channel signed distance field.
- **Colour:** Measured: grey (#787979 66%) and dark grey (#494749 13%), with green (#71be70 4%): the encoding.
- **Lighting:** None.
- **Ambience:** Readable and calm.
- **Materials:** None.
- **Variants:** One of six weights.
- **Motion:** None.
- **Construction:** One 1024x1024 PNG with its glyph json.
- **Notes:** None.
- **Measured:** mid-tone, saturated, warm and cool mixed, medium contrast, glow or soft effect · brightness 44% · saturation 26% · contrast 29% · warm 33% / cool 45%
- **Palette (measured):** #787979 grey 66%, #494749 grey 13%, #71be70 green 4%, #802080 magenta 2%

### Merriweather Bold Italic (distance-field font)

`merriweather24pt-bolditalic` · atlas · 1 parts · largest 1024×1024 · sheet `sheets/merriweather24pt-bolditalic.webp`

- **Role:** A display font page; where the client uses it was not seen.
- **Subject:** The glyphs of Merriweather Bold Italic, packed in tall columns.
- **Style:** The bold serif slanted.
- **Rendering:** Multi-channel signed distance field.
- **Colour:** Measured: grey (#7a7a79 65%) and dark grey (#454345 11%), with green (#65c064 5%) and red (#c75b5a 5%): the encoding.
- **Lighting:** None.
- **Ambience:** Emphasis.
- **Materials:** None.
- **Variants:** One of six weights.
- **Motion:** None.
- **Construction:** One 1024x1024 PNG with its glyph json.
- **Notes:** None.
- **Measured:** mid-tone, saturated, warm and cool mixed, low contrast, glow or soft effect · brightness 45% · saturation 26% · contrast 22% · warm 36% / cool 42%
- **Palette (measured):** #7a7a79 grey 65%, #454345 grey 11%, #65c064 green 5%, #c75b5a red 5%, #4b4084 blue 3%, #6f70c3 blue 2%

### Merriweather Black Italic (distance-field font)

`merriweather24pt-blackitalic` · atlas · 1 parts · largest 1024×1024 · sheet `sheets/merriweather24pt-blackitalic.webp`

- **Role:** A display font page; where the client uses it was not seen.
- **Subject:** The glyphs of Merriweather Black Italic: Latin with accents, Greek and Cyrillic, packed in tall columns.
- **Style:** The heavy serif slanted: emphatic and lively.
- **Rendering:** Multi-channel signed distance field, as the other Merriweather pages.
- **Colour:** Measured: grey (#818180 60%) and dark grey (#535355 18%), with red (#c06262 4%) and green (#6cc56c 3%) fringes: the encoding.
- **Lighting:** None.
- **Ambience:** Emphasis.
- **Materials:** None.
- **Variants:** One of six weights.
- **Motion:** None.
- **Construction:** One 1024x1024 PNG with its glyph json.
- **Notes:** None.
- **Measured:** mid-tone, saturated, warm and cool mixed, low contrast, glow or soft effect · brightness 46% · saturation 25% · contrast 23% · warm 35% / cool 43%
- **Palette (measured):** #818180 grey 60%, #535355 grey 18%, #c06262 red 4%, #6cc56c green 3%, #44e944 green 3%, #312831 grey 2%

### Merriweather Black (distance-field font)

`merriweather24pt-black` · atlas · 1 parts · largest 1024×1024 · sheet `sheets/merriweather24pt-black.webp`

- **Role:** A display font page the client draws text from. The prize values on the plaques ($20,000, $1,600, $100.00, $50.00 on the real screens) are in a heavy serif of this kind; that this weight sets them is inference.
- **Subject:** The glyphs of Merriweather Black: Latin with accents, Greek and Cyrillic, digits and symbols.
- **Style:** A sturdy transitional serif with large x-height and wedge serifs: bookish, warm, very readable.
- **Rendering:** Multi-channel signed distance field (the json says 'mtsdf', distance range 16, size 32): each glyph is stored as distances in the red, green and blue channels, which is why the page looks grey with coloured fringes.
- **Colour:** Measured: grey (#7f8080 58%) and dark grey (#555355 21%), with green (#51a854 3%): the encoding, not a colour of the game.
- **Lighting:** None.
- **Ambience:** Formal and trustworthy beside the playful lettering.
- **Materials:** None.
- **Variants:** One of six Merriweather weights shipped (regular, italic, bold, bold italic, black, black italic).
- **Motion:** None.
- **Construction:** One 1024x1024 PNG with a json of glyph metrics (font name Merriweather24pt-Black).
- **Notes:** Noto Sans, the client's running-text font, is the provider's and sorted with its interface.
- **Measured:** mid-tone, saturated, warm and cool mixed, medium contrast, glow or soft effect · brightness 45% · saturation 27% · contrast 26% · warm 34% / cool 45%
- **Palette (measured):** #7f8080 grey 58%, #555355 grey 21%, #51a854 green 3%, #302730 grey 2%, #833c85 magenta 2%

### Merriweather Regular (distance-field font)

`merriweather24pt-regular` · atlas · 1 parts · largest 1024×1024 · sheet `sheets/merriweather24pt-regular.webp`

- **Role:** A display font page; where the client uses it was not seen.
- **Subject:** The glyphs of Merriweather Regular.
- **Style:** The base weight of the serif: bookish and plain.
- **Rendering:** Multi-channel signed distance field.
- **Colour:** Measured: grey (#767776 66%) and dark grey (#444245 13%), with green (#5fbc5e 4%): the encoding.
- **Lighting:** None.
- **Ambience:** Plain and readable.
- **Materials:** None.
- **Variants:** One of six weights.
- **Motion:** None.
- **Construction:** One 1024x1024 PNG with its glyph json.
- **Notes:** None.
- **Measured:** mid-tone, saturated, warm and cool mixed, low contrast, glow or soft effect · brightness 43% · saturation 27% · contrast 20% · warm 34% / cool 44%
- **Palette (measured):** #767776 grey 66%, #444245 grey 13%, #5fbc5e green 4%, #6f276f dark magenta 4%


## Provider interface (shared)

The provider's common controls, lobby and promotion art, the same in all its games. Not this game's art direction.

- `notosans`: 12 parts
- `eclipse`: 1 parts
- `eclipse_glow`: 1 parts
- `check`: 1 parts
- `lnw_logo`: 1 parts
- `no_check`: 1 parts
- `progressbar_ninepatch`: 1 parts
- `ui_icon_replay`: 1 parts
- `info`: 1 parts
- `autospins`: 1 parts
- `autospinsrectangle`: 1 parts
- `buypassclicked`: 1 parts
- `buypassdisabled`: 1 parts
- `buypasshover`: 1 parts
- `turbohover`: 1 parts
- `turboon`: 1 parts
- `betautoplayswitchbuttons`: 8 parts
- `settings-menu`: 8 parts
- `basegameui`: 56 parts

## Typography

Typefaces embedded in the bundles (specimen: `sheets/_fonts.webp`): Frutiger Neue LT Pro (Medium); Noto Sans (Regular).

## How this was made, and its limits

- The demo was opened in a browser at 1280×720 and every art file it loaded was kept (capture.mjs). No session key was stored.
- The files were read as the images the game loaded, split where a sprite sheet description was found (extract.py): 1120 components cut from 90 textures, upright and unscaled.
- The art is at the size this client shipped it. Atlases carry a resize percentage (many are 50 to 69% of the source art), so the studio's working files are larger than what is here.
- Only the layout this viewport loaded was captured. A phone in portrait may load other backgrounds and sizes.
- Skeleton pictures are frames of the skeleton's own animations, drawn from the shipped parts (render_spine.py): bones, constraints, mesh deformation, clipping, colour and draw order are applied. Path constraints and two-colour tint are not, so a few effects can sit slightly off.
- Measures (palette, brightness, saturation, contrast, warm and cool, where the light sits) come from the pixels with fixed thresholds (measure.py), so two runs can be compared. Style, mood and technique are a reading by eye.
- The real game screens come from play of the same demo (the Game-GDDs capture of the same day, where one exists); they are the reference for how a character or a scene looks, and the skeleton frames are the reference for what it is built from.
- The blueprint of the whole package, piece by piece, is Art-package.md and art-package.json in the run folder.
- This is a competitor's art, kept for study inside the studio. It is a reference for direction and production method, not material to reuse.
