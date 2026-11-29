# Money Stacks: art report

ags · run `2026-11-27-1548-ags-money-stacks` · captured 2026-11-27

Source: the provider's free-play demo, https://eu-rgs.gameiom.com/games/launch?operatorId=41&gameCode=money_stacks&partnerid=63&moneymode=fun&channel=desktop&language=en_US

**Extracted:** 603 named components from 40 textures in 40 atlases; 2 Spine skeletons; 16 frame sequences (376 frames); 6 fonts. Grouped into 40 units of art.

What is **measured** is computed from the pixels by `measure.py`. What is **read** is the analyst's reading of the sheets, with inference marked.

## Art direction (read)

A classic three-reel stepper dressed as engraved money: red, blue and purple sevens, BARs and gold-framed 2X and 3X wilds on silver reel drums, over an animated green banknote field heaped with bundles, with cash-value plaques as its one feature and a stock-looking blue-and-gold marquee for big wins.

**Style.** Land-based mechanical slot, redrawn glossy: the symbol set of a stepper (sevens, BARs, multiplier wilds, a blank) with every fill engraved like a banknote. The world is a money collage rather than a place: guilloche-patterned green light, floating bills and stacks of banded notes. No character. The big-win plaques (crown, bulb-lit marquee, trumpets) are drawn in a different, generic cartoon-marquee manner.

**Rendering.** Hard silhouettes and smooth gradients on the symbols, with a fine guilloche wave mesh inside the sevens, the wild ovals and the logo; bevelled gold rims with a dark green outer edge; the reels are modelled as brushed silver cylinders; the background is pre-rendered, photographic-looking money under an engraved pattern. 12% of edges measure soft over the game's own art. The coins, gems and piggy banks of the celebrations are soft 3D renders, unlike the crisp symbols.

**Colour.** Banknote green with gold, and the symbols' own colours on silver. Measured over the game's own art: dark green #1e5322 21%, black-green #06160a 20%, grey-green #53724c 13%, green #169a31 8%, sage #7ca175 7%, off-white #f7f4ef 4%, pale green #a4be9b 4%, red #fa0201 2% (the interface's invisible hit areas, never seen in play); hues green 68%, yellow 10%, orange 8%, blue 7%; saturation 0.55, cool 43% against warm 22%. The background is green only (#124019, #4e704c, #15922e). Each symbol owns its colour: the red-orange seven (#f9b41f, #b2170e), the blue seven (#16399e, #1ca2d8), the purple seven and the 3X (#b438d3, #4f0f85), the green 2X, the teal-and-cyan cash plaque (#032f49, #03aecb). The reel drums are silver and lilac (#efeefb, #c3bfe7, #8e8b93). The interface and the big-win plaques bring a royal blue (#1c20b2, #3440ed) that the game's own art does not use.

**Lighting.** A plain light from above on nearly everything (top on 165 parts measured, top-left 54); the bottom count (51) is mostly the background frames (41), whose pale bundles sit low. Gold rims carry bright upper edges; the cash plaque glows from its centre; the background glows behind the reels and darkens to the corners. Win animations add a travelling glint and, on the wilds, a burst of light.

**Ambience.** Bright, plain and nostalgic: a casino-floor stepper with money spilling around it. Calm at rest, a coin shower and a flipping wild for wins, a loud fanfare plaque for big ones.

**Shape language.** The slanted seven, the BAR plate, the oval: wilds and plaques are all ovals in gold frames, the wilds with acanthus scrolls that the logo repeats. Round pips, rounded reel windows, the diamond-shaped marquee of the big-win plaques. The background's only ornament is the guilloche wave.

**Materials.** Polished and engraved gold, banknote paper and its engraving, brushed silver drums, black enamel BAR plates, dark glass for the plaque and the meters; gold coins and cyan diamonds for celebrations.

**Typography and lettering.** The logo is MONEY in tall green engraved slab capitals over STACKS in gold, with scrolls. Symbol lettering is baked into the pictures (2X and 3X in a cream slab with a dark outline, BAR in white sans capitals); the cash values are live text set in Ultra Regular, a heavy slab serif, cream on the teal plaque. The layout file names the rest: Oswald Bold for the jackpot meters, Roboto Bold for the bet bar and the big-win count, Roboto Medium and Regular for menus and alerts; Arimo is embedded but its use was not found in the desktop layout. The big-win words are drawn letters (one sprite per letter) in white-to-ice-blue extruded sans capitals. The help pages set pays in an orange serif and headings in glowing orange capitals.

**Motion.** Frame sequences for the symbols and the scene, Spine for the two big-win plaques. The three sevens, the cash plaque and the two wilds each have a 40-frame win animation at 30 fps (sevens glow and glint, the plaque bursts with white streaks, the 2X and 3X lettering flips like a coin in a burst of light); the BARs have none; the background is a 41-frame loop at 30 fps in landscape and another in portrait; coins (16 frames) and gems (24) spin at 14 fps as particles. 362 animation frames in all (the tool counts 376, of which 15 are numbered names and not animation). The BIG WIN (9.7 s) and MEGA WIN (48.97 s) skeletons move by scale, rotation and translation only: letters, crown and trumpets pulse, the glow turns, stars fly out.

**Variants and themes.** One base game with no free spins or bonus round in this game's help: the variety is in the wilds (2X, 3X, alone, together, stacked) and in the values on the cash plaque, which are live text on one picture. Big-win tiers: BIG and MEGA. Landscape and portrait cuts of the background, reel board, logo and meters ship in the desktop pack; only the landscape desktop layout was captured.

**How it is built.** 40 textures: 32 TexturePacker atlas pages at 1x for the desktop and 8 loose pictures (the loader's logos, sparkle and scroll hint, the help page's close button), 603 named sprites. One atlas per symbol animation and one per screen part (Header, BetBar, SmartButton, HamburgerMenu, MenusContent, Alerts, Jackpots, Banners, MatrixBackground, StepperLineDisplay, CelebrationContent, CelebrationForeground, Rays). The two skeletons are Spine 3.8 JSON (exported from 4.1.23) embedded in config/asset-config.json, with their parts on their own atlas pages. Particles are configured in the same file (ten emitters; five of their textures are not in this game's files). Interface states repeat the same pictures (the spin button one picture in 11 states), and red shapes mark invisible hit areas.

**Consistency.** The game's own art is consistent and narrow: green money, gold frames, engraved fills, silver drums. Two things are foreign to it: the dark interface kit with royal-blue and lilac icons, and the blue-and-gold marquee plaques of the big wins, which look like a celebration made for any game (inference). The cyan of the cash plaque and the gems is the one cool accent inside the theme.

**What to take from it.** (1) A leading US online slot can be a three-reel stepper with nine symbols: sevens in three colours, two BARs, two multiplier wilds, one cash plaque and a blank. Its art budget goes into making a few classic symbols rich, not into a world or a character. (2) One surface treatment carries the theme: a banknote guilloche pattern engraved into the sevens, the wilds, the logo and the background. A single pattern applied everywhere makes a generic stepper read as 'money' at a glance. (3) The reel board is drawn as silver mechanical drums with lamp-like payline pips: the land-based cabinet look is kept on purpose, and the cool neutral drums make every coloured symbol stand out. (4) The cash plaque is one picture with the value as live text (Ultra Regular), against Capital Gains' 29 baked value discs drawn twice: a cheaper and more flexible way to show values, which an image pipeline can copy directly. (5) Win animations are short frame sequences on the symbol itself (40 frames, 1.3 s): glow, glint and, for the wilds, a coin-flip turn. The coin-flip of the multiplier is the game's most recognisable move and costs only a pre-rendered turn. (6) The jackpot meters sit above the reels with the winning combination drawn under each value, so the top prize is explained before the first spin. (7) Big-win plaques, coins and gems are generic and can be shared across games: they are a separate layer from the game's own art and need not follow its style. (8) From Capital Gains (AGS) to Money Stacks the provider kept its naming (H1 to H3, L4, L5, Hn_win), its atlas layout, part of its menu kit and a shared text file that still carries Capital Gains' feature names (Cash Vault, Money Charge), but moved to a newer client: per-screen atlases, Spine for big wins, an animated background loop and six fonts instead of 25.

## Colour, measured

The game's own art (provider interface left out): mid-tone, saturated, warm and cool mixed, medium contrast, hard-edged · brightness 39% · saturation 55% · contrast 59% · warm 22% / cool 43% · brighter towards: top (165), top-left (54), bottom (51)

Palette: #1e5322 dark green 21%, #06160a black 20%, #53724c green 13%, #169a31 green 8%, #7ca175 green 7%, #f7f4ef light orange 4%, #a4be9b green 4%, #fa0201 red 2%

| Art component | Units | Brightness | Saturation | Contrast | Warm / cool | Leading colours |
| --- | --- | --- | --- | --- | --- | --- |
| Backgrounds and environment | 6 | 36% | 58% | 57% | 0% / 50% | #124019 dark green 41%, #4e704c green 24%, #15922e green 19% |
| Reel board | 3 | 57% | 16% | 96% | 77% / 22% | #8e8c92 grey 25%, #efeefb light blue 21%, #c3bfe7 light blue 15% |
| Symbols | 7 | 54% | 63% | 79% | 58% / 31% | #303c0a dark green 16%, #f8f4ed light orange 11%, #f2b626 orange 9% |
| Logo and title | 2 | 51% | 46% | 80% | 31% / 34% | #b5c7a2 green 28%, #285221 dark green 18%, #7e9f6e green 16% |
| Win celebrations and banners | 6 | 39% | 46% | 55% | 41% / 33% | #020105 black 36%, #f6f8f0 light green 10%, #ebaa25 orange 10% |
| Effects | 2 | 100% | 0% | 1% | 0% / 0% | #fefefe white 100% |
| Game interface | 8 | 9% | 34% | 17% | 27% / 53% | #010102 black 64%, #fb0101 red 21%, #181cb8 blue 6% |
| Provider interface (shared) | 6 | 37% | 2% | 72% | 13% / 0% | #3b3b3b grey 79%, #fdfdfd white 15%, #f38222 orange 2% |

## Backgrounds and environment

Full-screen scenes and the animated layers that sit on them.

### Base background, landscape: frames 0 to 9

`anim_bg_land_0-1x` · atlas · 10 parts · largest 1536×864 · sheet `sheets/anim_bg_land_0-1x.webp`

- **Role:** The first ten frames of the animated full-screen background behind the reels in the landscape layout.
- **Subject:** A vivid green field of guilloche wave lines (the engraving of a banknote) with fine glints, loose dollar bills drifting at the upper corners and sides, and a heap of banded banknote bundles along the bottom; the middle, where the reels stand, is left empty.
- **Style:** Photographic-looking money collage under an engraved green pattern: real-feeling notes and bundles, not illustrated ones.
- **Rendering:** Pre-rendered frames at 1536x864, hard-edged (3% soft edges), with a green glow brightest at the upper middle and dark green to black corners; the bundles carry the same wave pattern laid over them.
- **Colour:** Green only, measured: dark green #124019 40%, grey-green #4d6f4b 23%, green #15912d 20%, pale green #7fa87d 14%, mint #afcead 2%; every hue measured is green.
- **Lighting:** A glow from behind the reel window at the upper middle; the measure puts light at the bottom (10 frames), where the pale bundles sit.
- **Ambience:** Money everywhere and nothing else: a vault-room green with notes floating in it.
- **Materials:** Banknote paper, banded bundles, an engraved light pattern.
- **Variants:** This page holds frames bg_land/000 to 009 of 41; the other four landscape pages and a portrait set follow.
- **Motion:** One loop of 41 frames at 30 fps (the client's config, loop on), split over five pages: between frames the drifting notes at the sides and the glints on the bundles shift most, the middle changes least.
- **Construction:** A frame sequence of full-screen pictures, ten to a large page, two of each ten rotated in the packing; the empty middle is transparent.
- **Notes:** Each frame is 1536x864 for a 1920x1080 stage, so the background is drawn at 80% and scaled up in the game (inference from the stage size in the config).
- **Measured:** mid-tone, saturated, warm and cool mixed, medium contrast, hard-edged · brightness 37% · saturation 58% · contrast 57% · warm 0% / cool 50% · brighter towards: bottom (10)
- **Palette (measured):** #124019 dark green 40%, #4d6f4b green 23%, #15912d green 20%, #7fa87d green 14%, #afcead green 2%

### Base background, landscape: frames 10 to 19

`anim_bg_land_1-1x` · atlas · 10 parts · largest 1536×864 · sheet `sheets/anim_bg_land_1-1x.webp`

- **Role:** Frames 10 to 19 of the landscape background loop.
- **Subject:** The same green guilloche field, drifting bills and heap of bundles, the middle left empty.
- **Style:** As frames 0 to 9.
- **Rendering:** As frames 0 to 9: 1536x864 frames, 3% soft edges.
- **Colour:** Measured: dark green #124119 40%, grey-green #4f704c 24%, green #15912d 19%, pale green #7fa87c 14%, mint #accdab 2%.
- **Lighting:** As frames 0 to 9 (light measured at the bottom on 10 frames).
- **Ambience:** As frames 0 to 9.
- **Materials:** Banknote paper and bundles.
- **Variants:** Frames bg_land/010 to 019.
- **Motion:** The same slow drift of notes and glints as the first page.
- **Construction:** Ten frames on one page, two rotated in the packing.
- **Notes:** Split into five pages only for size; the five pages are one loop.
- **Measured:** mid-tone, saturated, warm and cool mixed, medium contrast, hard-edged · brightness 37% · saturation 58% · contrast 56% · warm 0% / cool 50% · brighter towards: bottom (10)
- **Palette (measured):** #124119 dark green 40%, #4f704c green 24%, #15912d green 19%, #7fa87c green 14%, #accdab green 2%

### Base background, landscape: frames 20 to 29

`anim_bg_land_2-1x` · atlas · 10 parts · largest 1536×864 · sheet `sheets/anim_bg_land_2-1x.webp`

- **Role:** Frames 20 to 29 of the landscape background loop.
- **Subject:** The same green field, notes and bundles.
- **Style:** As frames 0 to 9.
- **Rendering:** As frames 0 to 9.
- **Colour:** Measured: dark green #124019 40%, grey-green #4f704d 23%, green #15922e 20%, pale green #7aa377 11%, mint #a0c39d 5%.
- **Lighting:** As frames 0 to 9.
- **Ambience:** As frames 0 to 9.
- **Materials:** Banknote paper and bundles.
- **Variants:** Frames bg_land/020 to 029; the middle of the loop, where the frames differ most from the first.
- **Motion:** The frames here stand furthest from frame 000: a pixel difference worked out for this reading (frames 005, 020 and 040 against 000) is largest at frame 020, mostly at the sides and along the bottom.
- **Construction:** Ten frames on one page.
- **Notes:** Mint #a0c39d rises to 5% here against 2% on the first page: more glints on the bundles in these frames.
- **Measured:** mid-tone, saturated, warm and cool mixed, medium contrast, hard-edged · brightness 37% · saturation 58% · contrast 57% · warm 0% / cool 50% · brighter towards: bottom (10)
- **Palette (measured):** #124019 dark green 40%, #4f704d green 23%, #15922e green 20%, #7aa377 green 11%, #a0c39d green 5%

### Base background, landscape: frames 30 to 39

`anim_bg_land_3-1x` · atlas · 10 parts · largest 1536×864 · sheet `sheets/anim_bg_land_3-1x.webp`

- **Role:** Frames 30 to 39 of the landscape background loop.
- **Subject:** The same green field, notes and bundles.
- **Style:** As frames 0 to 9.
- **Rendering:** As frames 0 to 9.
- **Colour:** Measured: dark green #123f19 41%, grey-green #4e704c 23%, green #158e2c 17%, pale green #7aa377 11%, mint #a1c39e 5%, bright green #1bb940 3%.
- **Lighting:** As frames 0 to 9.
- **Ambience:** As frames 0 to 9.
- **Materials:** Banknote paper and bundles.
- **Variants:** Frames bg_land/030 to 039.
- **Motion:** The drift returns toward the first frame.
- **Construction:** Ten frames on one page.
- **Notes:** A brighter green #1bb940 (3%) is among the measured colours of this page only: the glow behind the reels brightens in these frames (inference).
- **Measured:** mid-tone, saturated, warm and cool mixed, medium contrast, hard-edged · brightness 37% · saturation 58% · contrast 57% · warm 0% / cool 50% · brighter towards: bottom (10)
- **Palette (measured):** #123f19 dark green 41%, #4e704c green 23%, #158e2c green 17%, #7aa377 green 11%, #a1c39e green 5%, #1bb940 green 3%

### Base background, landscape: frame 40

`anim_bg_land_4-1x` · atlas · 1 parts · largest 1536×864 · sheet `sheets/anim_bg_land_4-1x.webp`

- **Role:** The last frame of the landscape background loop, alone on its page.
- **Subject:** The green guilloche field with bills at the corners and the heap of bundles below; the empty middle shows where the reel board sits.
- **Style:** As frames 0 to 9; this is the clearest view of the backdrop on its own.
- **Rendering:** One 1536x864 frame, 3% soft edges; a darker vignette in the corners.
- **Colour:** Measured: dark green #123f19 41%, grey-green #4d6f4b 23%, green #15932e 20%, pale green #80a97d 13%, mint #b0cfae 2%.
- **Lighting:** Glow from the upper middle, dark corners.
- **Ambience:** As frames 0 to 9.
- **Materials:** Banknote paper and bundles.
- **Variants:** Frame bg_land/040.
- **Motion:** Close to frame 000 (the smallest difference measured for this reading), so the loop closes without a jump.
- **Construction:** One frame on a page of its own, rotated in the packing.
- **Notes:** The clearest single view of the backdrop without the reels; in play the money heap shows below and beside the reel board and the guilloche glow above it (base game screens).
- **Measured:** mid-tone, saturated, warm and cool mixed, medium contrast, hard-edged · brightness 37% · saturation 58% · contrast 57% · warm 0% / cool 50% · brighter towards: bottom (1)
- **Palette (measured):** #123f19 dark green 41%, #4d6f4b green 23%, #15932e green 20%, #80a97d green 13%, #b0cfae green 2%

### Base background, portrait

`anim_bg_port_0-1x` · atlas · 41 parts · largest 216×384 · sheet `sheets/anim_bg_port_0-1x.webp`

- **Role:** The animated background of the portrait (phone upright) layout.
- **Subject:** The same money scene recomposed for a tall screen: green guilloche glow with drifting bills in the upper third, a tall empty band for the reels, and a deep heap of banknote bundles filling the lower half.
- **Style:** As the landscape background.
- **Rendering:** 41 small frames of 216x384, 2% soft edges; a thin green line edges the empty band.
- **Colour:** Measured: dark green #173c1b 44%, grey-green #3d6b3e 24%, green #169c32 14%, pale green #699265 12%, mint #90b48d 5%.
- **Lighting:** Measured from the bottom-right on all 41 frames; the glow sits at the top.
- **Ambience:** As the landscape background, with more of the money heap.
- **Materials:** Banknote paper and bundles.
- **Variants:** One loop of 41 frames, in the desktop pack.
- **Motion:** 41 frames at 30 fps, looping, the same drift as the landscape set.
- **Construction:** All 41 frames on one page; at 216x384 for a 1080x1920 portrait stage they are scaled up five times in the game, so this desktop pack's portrait background is a low-resolution stand-in (inference). The portrait layout was not captured.
- **Notes:** Shipped in the desktop pack although the desktop game was seen only in landscape.
- **Measured:** mid-tone, saturated, warm and cool mixed, medium contrast, hard-edged · brightness 34% · saturation 55% · contrast 52% · warm 0% / cool 50% · brighter towards: bottom-right (41)
- **Palette (measured):** #173c1b dark green 44%, #3d6b3e green 24%, #169c32 green 14%, #699265 green 12%, #90b48d green 5%


## Reel board

The frame, the reel backing, dividers, win lines and what holds the symbols.

### Win lines, lit

`scene_CelebrationContent_0-1x` · atlas · 10 parts · largest 1014×326 · sheet `sheets/scene_CelebrationContent_0-1x.webp`

- **Role:** The lit version of each payline shown when it pays: yellow pips and a yellow line traced across the reels.
- **Subject:** For each of the five lines a pair of bright yellow pips in gold rims and a thin yellow line: three straight ones and two diagonals.
- **Style:** Lamp-and-wire payline display, as on a cabinet.
- **Rendering:** Thin hard lines with a soft halo (52% soft edges), round pips with a glowing yellow centre.
- **Colour:** Measured: yellow #e8cd07 84%, khaki gold #d3c167 9%, ochre #bc9729 6%, pale yellow #f7f2b4 2%.
- **Lighting:** Self-lit; the pips glow from the centre.
- **Ambience:** A small bright signal that the eye follows across the reels.
- **Materials:** Lit lamps and a glowing wire (inference).
- **Variants:** Ten parts: dots and segment for line 0 to line 4.
- **Motion:** Shown while a win is presented (seen in play: the yellow line traced over the winning symbols with 'LINE 5 WINS 18.00' under the reels).
- **Construction:** One page, the same layout as the payline markers at rest, coloured yellow instead of green.
- **Notes:** Named CelebrationContent by the client; placed with the reel board here because it is the payline art.
- **Measured:** bright, vivid, warm, low contrast · brightness 76% · saturation 91% · contrast 14% · warm 100% / cool 0% · brighter towards: top (3)
- **Palette (measured):** #e8cd07 gold 84%, #d3c167 gold 9%, #bc9729 orange 6%, #f7f2b4 light gold 2%

### Reel board: three silver reel drums

`scene_MatrixBackground_0-1x` · atlas · 2 parts · largest 1012×600 · sheet `sheets/scene_MatrixBackground_0-1x.webp`

- **Role:** The backing the symbols turn on: three reel windows in a gold frame, in a landscape and a portrait cut.
- **Subject:** Three tall rounded windows side by side, each a cylinder lit like brushed silver: white and lilac at the top, a pale band across the upper middle, grey toward the bottom; a thin gold frame around each, a dark red-brown gap behind, a soft drop shadow below. Small light scallops at the top and bottom edges suggest the curve of a drum.
- **Style:** A mechanical three-reel slot cabinet, drawn clean and glossy.
- **Rendering:** Smooth vertical gradients that model a turning drum, hard gold edges; about a quarter of the edges measure soft (the shadow and the curved light).
- **Colour:** Cool silver with gold, measured: grey #8e8b93 26%, near white #efeefb 22%, lilac #c3bfe7 15%, black #020201 14% (gaps and shadow), mauve grey #695a66 10%, blue grey #a4abce 7%, brown #695123 4%.
- **Lighting:** A light from above and slightly in front: the brightest band sits in the upper middle of each drum (top on 2 parts measured).
- **Ambience:** Familiar and physical: it says land-based stepper at a glance, a quiet stage for bright symbols.
- **Materials:** Brushed or polished silver drums, gold trim.
- **Variants:** Two cuts: reel_backing_land 1068x563 and reel_backing_port 1012x600, taller for the portrait layout.
- **Motion:** None in the picture; the symbols scroll over it.
- **Construction:** Two whole pictures on one page.
- **Notes:** The only neutral, cool surface in the game, so the red, blue and purple sevens and the gold ovals stand out on it.
- **Measured:** mid-tone, muted, neutral, high contrast, strong highlights · brightness 57% · saturation 14% · contrast 98% · warm 77% / cool 23% · brighter towards: top (2)
- **Palette (measured):** #8e8b93 grey 26%, #efeefb light blue 22%, #c3bfe7 light blue 15%, #020201 black 14%, #695a66 grey 10%, #a4abce blue 7%

### Payline markers at rest

`scene_StepperLineDisplay_0-1x` · atlas · 11 parts · largest 1014×326 · sheet `sheets/scene_StepperLineDisplay_0-1x.webp`

- **Role:** The pips at both sides of the reels that mark the five paylines, and the faint lines drawn across the reels between them.
- **Subject:** Small round green pips in gold rims, ten in all (two columns of five), and five thin straight lines: three across (top, middle, bottom row) and two diagonals.
- **Style:** Cabinet-style payline indicators, like lamps on a reel glass.
- **Rendering:** Tiny hard pips with a gold ring; the lines are 2 pixels thick and mostly transparent; 78% of edges measure soft because the pieces are so thin.
- **Colour:** Measured: black-green #031004 31%, olive #61602f 19%, khaki #a1aa6a 17%, green #149222 16%, gold #a8902a 11%, pale gold #eee9ae 3%. The pips are green (#149222) in gold (#a8902a).
- **Lighting:** A small highlight on each pip's rim (top on 3 parts measured).
- **Ambience:** Quiet guides that stay out of the symbols' way.
- **Materials:** Green glass lamps in gold bezels (inference from the look).
- **Variants:** 11 parts: the dead pips (all ten at rest) and, per line 0 to 4, a 'deactivated' row of dots and a segment.
- **Motion:** Swapped for the lit set (the win-line unit) when a line pays.
- **Construction:** One page; lines 0 to 2 are flat strips of 1002x2, lines 3 and 4 diagonal pictures of about 985x299.
- **Notes:** Five lines are drawn, the stepper's 5 paylines (the 'LINE 5 WINS' message was seen in play); the shared rules text still speaks of 1, 3, 5 or 9 lines.
- **Measured:** mid-tone, saturated, warm and cool mixed, medium contrast, glow or soft effect · brightness 36% · saturation 53% · contrast 29% · warm 45% / cool 18% · brighter towards: top (3)
- **Palette (measured):** #031004 black 31%, #61602f brown 19%, #a1aa6a yellow 17%, #149222 green 16%, #a8902a gold 11%, #eee9ae light gold 3%


## Symbols

Every reel symbol: its still picture and its animated skeleton.

### Red seven: win animation

`anim_H1_win_0-1x` · atlas · 40 parts · largest 391×322 · sheet `sheets/anim_H1_win_0-1x.webp`

- **Role:** The frame-by-frame animation the red-to-orange seven plays when it is part of a win.
- **Subject:** A slanted seven with a sunset gradient fill (pale pink at the top, orange in the middle, red at the foot) under a fine guilloche wave pattern, in a gold rim with a dark green outer edge.
- **Style:** The same engraved, glossy seven as the still, redrawn frame by frame.
- **Rendering:** Pre-rendered frames: hard silhouette, smooth gradient, a white glint and a soft glow that grows on the gold rim and then fades; 11% of edges measure soft.
- **Colour:** Warm, measured: dark green #263b09 18% (the outline), orange #f9b41f 17%, light peach #f8d3a7 14%, cream #fff6df 11%, red #b2170e 8%, orange #e76511 5%, gold #fce963 4%.
- **Lighting:** Light from above (top on 21 frames measured, top-left 10, top-right 9); a travelling highlight crosses the rim during the animation.
- **Ambience:** A short, bright flash of reward; the seven itself never changes shape.
- **Materials:** Gold rim, engraved paper fill.
- **Variants:** One sequence of 40 frames (the client's config plays it at 30 fps, once).
- **Motion:** H1_win, 40 frames over about 1.3 s: the glow builds on the rim and the fill brightens to the middle frame (020, the largest at 365x320 against 365x268 at the start), then settles back to the still; the shape stays in place.
- **Construction:** One atlas page per symbol animation, 40 trimmed frames; a frame sequence, not a skeleton.
- **Notes:** The top seven: three pay 5 at total bet 1.00 (help page). The three sevens share one animation design and differ only by the colour of the fill.
- **Measured:** mid-tone, vivid, warm, high contrast, hard-edged, strong highlights · brightness 58% · saturation 64% · contrast 79% · warm 78% / cool 11% · brighter towards: top (21), top-left (10), top-right (9)
- **Palette (measured):** #263b09 dark green 18%, #f9b41f orange 17%, #f8d3a7 light orange 14%, #fff6df light orange 11%, #b2170e red 8%, #e1997e orange 7%

### Blue seven: win animation

`anim_H2_win_0-1x` · atlas · 40 parts · largest 391×322 · sheet `sheets/anim_H2_win_0-1x.webp`

- **Role:** The frame-by-frame animation the blue seven plays when it is part of a win.
- **Subject:** The same slanted seven, filled from pale ice blue at the top to deep blue at the foot under the guilloche pattern, in a gold rim with a dark green outer edge.
- **Style:** As the red seven: engraved, glossy, redrawn frame by frame.
- **Rendering:** Hard silhouette, smooth gradient, a glint and rim glow that peak in the middle frame; 11% of edges measure soft.
- **Colour:** Cool with gold, measured: dark green #2d3d0a 20%, ice white #e8f5f5 16%, light blue #afcee2 10%, gold #f3b625 8%, blue #16399e 8%, cyan #1ca2d8 8%.
- **Lighting:** Light from above (top on 22 frames measured, top-left 11, top-right 7).
- **Ambience:** Cool and clean against the warm gold of the frame.
- **Materials:** Gold rim, engraved paper fill.
- **Variants:** One sequence of 40 frames.
- **Motion:** H2_win, 40 frames at 30 fps: the same build of glow and glint to frame 020 and the return to rest as the red seven.
- **Construction:** One atlas page, 40 trimmed frames; a frame sequence.
- **Notes:** Three pay 3 (help page). A recolour of the red seven's animation (inference from the matching frame sizes, 365x320 at the middle frame in both).
- **Measured:** mid-tone, saturated, warm and cool mixed, high contrast, hard-edged, strong highlights · brightness 58% · saturation 58% · contrast 79% · warm 34% / cool 53% · brighter towards: top (22), top-left (11), top-right (7)
- **Palette (measured):** #2d3d0a dark green 20%, #e8f5f5 light cyan 16%, #afcee2 light blue 10%, #f3b625 orange 8%, #16399e blue 8%, #1ca2d8 cyan 8%

### Purple seven: win animation

`anim_H3_win_0-1x` · atlas · 40 parts · largest 391×322 · sheet `sheets/anim_H3_win_0-1x.webp`

- **Role:** The frame-by-frame animation the purple seven plays when it is part of a win.
- **Subject:** The slanted seven filled from pale pink-lilac at the top to deep purple at the foot under the guilloche pattern, in a gold rim with a dark green outer edge.
- **Style:** As the other sevens.
- **Rendering:** Hard silhouette, smooth gradient, glint and rim glow peaking mid-animation; 11% of edges measure soft.
- **Colour:** Measured: dark green #2c3c0a 19%, pale pink #fae8f5 17%, purple #b438d3 12%, light magenta #e1ade3 11%, gold #f3b625 8%, deep purple #7214a5 7%.
- **Lighting:** Light from above (top on 20 frames measured, top-left 13, top-right 7).
- **Ambience:** The richest of the three sevens; purple is also the colour of the 3X wild.
- **Materials:** Gold rim, engraved paper fill.
- **Variants:** One sequence of 40 frames.
- **Motion:** H3_win, 40 frames at 30 fps: the same glow build and return as the other sevens.
- **Construction:** One atlas page, 40 trimmed frames; a frame sequence.
- **Notes:** Three pay 2, and any three sevens 1 (help page). With the red and blue sevens it gives the classic red, blue and purple seven trio of a three-reel stepper.
- **Measured:** mid-tone, saturated, warm and cool mixed, high contrast, hard-edged, strong highlights · brightness 55% · saturation 57% · contrast 79% · warm 45% / cool 34% · brighter towards: top (20), top-left (13), top-right (7)
- **Palette (measured):** #2c3c0a dark green 19%, #fae8f5 light magenta 17%, #b438d3 purple 12%, #e1ade3 light magenta 11%, #f3b625 orange 8%, #7214a5 purple 7%

### Cash plaque: win animation

`anim_MB_win_0-1x` · atlas · 40 parts · largest 337×245 · sheet `sheets/anim_MB_win_0-1x.webp`

- **Role:** The animation of the MB plaque, the symbol that carries a cash value, when it pays in the Cash On Reels feature.
- **Subject:** An oval plaque: a dark teal field with radiating cyan lines from a bright centre, a cyan inner ring, a ribbed gold frame with small scroll ends at left and right and a dark green outer edge. No value is drawn on it.
- **Style:** A gold-framed medallion, in the same family as the wild ovals but without the acanthus leaves.
- **Rendering:** Hard-edged (3% soft edges), smooth gradients, fine radiating lines in the field; the gold frame shows ribbed concentric bands.
- **Colour:** Cool, measured: dark blue-teal #032f49 32%, olive #4d5310 13% and #263303 12% (the frame's dark bands and outline), teal #066682 8%, cyan #03aecb 7%, ochre #ae7205 6%, bright cyan #09e2fa 2%.
- **Lighting:** Measured light from the top-right (12 frames) and the left (11); the field glows from its centre.
- **Ambience:** Cool, like a lit display window in a gold mount; it lets the cream value numerals read on top.
- **Materials:** Gold frame, dark glass or enamel field.
- **Variants:** One sequence of 40 frames.
- **Motion:** MB_win, 40 frames at 30 fps: white streaks burst from the centre of the field and spread to the rim, strongest around frame 020, while the gold frame brightens; then it settles back to the still.
- **Construction:** One atlas page, 40 frames of 336x239 to 336x245; the value is live text drawn over it, so one animation serves every value.
- **Notes:** Cash On Reels (help text in the game's i18n file): three MB or wilds on an active payline pay the sum of the MB values, 0.5 to 20 times the total bet, multiplied by any 2X or 3X involved.
- **Measured:** mid-tone, vivid, warm and cool mixed, high contrast, hard-edged · brightness 36% · saturation 86% · contrast 80% · warm 33% / cool 60% · brighter towards: top-right (12), left (11)
- **Palette (measured):** #032f49 dark blue 32%, #4d5310 brown 13%, #263303 black 12%, #066682 dark cyan 8%, #03aecb cyan 7%, #ae7205 brown 6%

### 2X wild: win animation

`anim_W2_win_0-1x` · atlas · 40 parts · largest 450×297 · sheet `sheets/anim_W2_win_0-1x.webp`

- **Role:** The animation of the 2X wild when it substitutes in or completes a win.
- **Subject:** A green oval engraved with a guilloche pattern, '2X' in cream slab lettering with a dark outline, inside a gold frame flanked by large golden acanthus scrolls.
- **Style:** Ornate engraved currency ornament, the most decorated symbol in the game.
- **Rendering:** Hard silhouettes (8% soft edges), bevelled gold, a light burst that fills the oval at the turn.
- **Colour:** Gold and green, measured: olive brown #4d4f25 19%, pale gold #f5f1a4 13%, cream #fdfde5 11%, brown-gold #8d6920 10%, gold #f6e65f 9%, grey-green #81895d 7%.
- **Lighting:** No direction measured; the frame's gold carries its own highlights and the burst lights the oval from inside.
- **Ambience:** Celebratory: the coin-flip of the 2X is the game's signature move.
- **Materials:** Polished and engraved gold, engraved green banknote field.
- **Variants:** One sequence of 40 frames; the static and help-text copies are in the stills atlas.
- **Motion:** W2_win, 40 frames at 30 fps: the lettering turns about its vertical axis like a flipped coin (seen mirrored at frames 008 and 016 and edge-on at 012 and 020) while white light floods the oval, then lands facing forward and the light fades; the middle frame is the largest (450x297 against 412x236).
- **Construction:** One atlas page, 40 trimmed frames; a frame sequence.
- **Notes:** The 2X doubles a non-jackpot win, two of them pay 4X, and three on a line award the second-tier jackpot (help text).
- **Measured:** bright, saturated, warm, high contrast, hard-edged, strong highlights · brightness 64% · saturation 51% · contrast 75% · warm 85% / cool 8%
- **Palette (measured):** #4d4f25 brown 19%, #f5f1a4 light gold 13%, #fdfde5 light gold 11%, #8d6920 brown 10%, #f6e65f gold 9%, #81895d green 7%

### 3X wild: win animation

`anim_W3_win_0-1x` · atlas · 40 parts · largest 450×297 · sheet `sheets/anim_W3_win_0-1x.webp`

- **Role:** The animation of the 3X wild when it substitutes in or completes a win.
- **Subject:** A purple oval engraved with a guilloche pattern, '3X' in cream slab lettering with a dark purple outline, in the same gold frame with acanthus scrolls as the 2X.
- **Style:** As the 2X wild.
- **Rendering:** Hard silhouettes (8% soft edges), bevelled gold; a pink-white light burst in the oval.
- **Colour:** Measured: olive brown #594a13 14%, pale pink-white #fdf4ef 14%, pale gold #f5f0a3 8%, dark purple #4f0f85 8%; the burst is pink (seen on the sheet).
- **Lighting:** No direction measured; lit from inside at the turn.
- **Ambience:** The top prize symbol: three of them pay the highest jackpot.
- **Materials:** Polished gold, engraved purple field.
- **Variants:** One sequence of 40 frames.
- **Motion:** W3_win, 40 frames at 30 fps: the same coin-flip turn of the lettering as the 2X, with a pink burst instead of a white one (seen in play on 29 Nov 2026, screen of the 3X turning on reel 1 and 3).
- **Construction:** One atlas page, 40 trimmed frames; the 2X animation recoloured (inference from equal frame sizes, 450x297 at the middle frame).
- **Notes:** The 3X triples a non-jackpot win, two pay 9X, a 3X and a 2X pay 6X; three 3X on a line award the highest-tier jackpot (help text).
- **Measured:** mid-tone, saturated, warm, high contrast, hard-edged, strong highlights · brightness 61% · saturation 56% · contrast 82% · warm 75% / cool 17%
- **Palette (measured):** #594a13 brown 14%, #fdf4ef light orange 14%, #f5f0a3 light gold 8%, #4f0f85 dark purple 8%

### Reel symbols at rest, the value plaque and the paytable icons

`static_0-1x` · atlas · 29 parts · largest 404×334 · sheet `sheets/static_0-1x.webp`

- **Role:** The still picture of every reel symbol, the blank plaque the cash values are written on, the small icons the help text sets inline, the paytable's 'any' combinations, the rules page logo and three tumbling piggy-bank particles for the big win.
- **Subject:** Three sevens (H1 red to orange, H2 blue, H3 purple), single BAR (L5) and double BAR (L4), the 2X wild (W2) on a green oval and the 3X wild (W3) on a purple oval, both in a gold frame with acanthus scrolls; MB, a dark teal oval with a cyan ring and a gold frame; the composites ANY 7, ANY BAR and ANY 3X/2X; the MONEY STACKS logo; three views of a gold piggy bank with a dollar sign on its flank; an empty BL.
- **Style:** Classic three-reel stepper symbols redrawn as glossy, engraved money: the sevens and the wild ovals are filled with a banknote's guilloche line pattern, the BARs are plain black-and-white plates.
- **Rendering:** Hard silhouettes, smooth gradients and a fine engraved wave mesh inside every fill; a bevelled gold rim with a dark green outer outline on the sevens and ovals; the BARs are flat white capitals with a grey gradient on a black plate with a bevelled dark edge. The piggy banks are small, soft, blurred 3D renders unlike the rest of the sheet.
- **Colour:** Measured: black-teal #05222b 24% (the MB plaques), olive-dark #353a08 14% (outlines), orange-gold #f2b316 8% and #b3710b 7% (frames), white #f6faf7 5% (BARs), teal #025474 5% and cyan #05c3e1 3% (the plaque), purple #551188 2% (the 3X). Each seven owns one gradient; the 2X is green and the 3X purple.
- **Lighting:** A plain light from above (top on 8 parts measured); gold rims carry a bright upper edge, the plaque a centre glow of radiating cyan lines.
- **Ambience:** Bright and old-fashioned in a good way: a mechanical stepper's symbol set dressed as currency.
- **Materials:** Polished gold, engraved banknote paper (the guilloche fill), enamel black plates for the BARs, a dark glass plaque; the piggy banks read as gold metal.
- **Variants:** 29 sprites. The MB plaque is shipped ten times under the names MB and MB5 to MB200, and every copy is the same picture pixel for pixel: the cash values seen on the reels (50 to 2000 at total bet 1.00) are not baked in. W2_pt, W3_pt and MB_pt are small copies for the help text. BL is an empty 350x315 picture (the blank stop). The tool's lines 'H x3, MB x9, bigwinpig x3' are numbered names, not animation.
- **Motion:** None here: these are the stills. The sevens, the plaque and the two wilds each have a win animation on an atlas of its own (the six win-animation units); the BARs have none. The three piggy-bank views are particle pictures that the game's big-win gem emitter throws together with the coins and gems (asset-config.json, bigWin_gem).
- **Construction:** One TexturePacker page of 29 sprites. The values on the plaque are live text: the layout's SymbolValueTemplate sets them in Ultra Regular, one of the six embedded fonts. The largest still is 404x334 (the ANY 3X/2X composite).
- **Notes:** The game's whole symbol set is nine pictures: three sevens, two BARs, two multiplier wilds, the cash plaque and the blank. Pays at total bet 1.00 (help pages): red sevens 5, blue 3, purple 2, any sevens 1, double BARs 0.50, single BARs 0.40, any BARs 0.30; the wild combinations are the three jackpot meters. The piggy banks are the only animal in the files; low in detail and blurred, a different hand from the symbols (inference).
- **Measured:** mid-tone, vivid, warm and cool mixed, high contrast, hard-edged · brightness 40% · saturation 74% · contrast 78% · warm 40% / cool 50% · brighter towards: top (8), bottom-left (1)
- **Palette (measured):** #05222b black 24%, #353a08 brown 14%, #f2b316 orange 8%, #b3710b brown 7%, #f6faf7 light green 5%, #025474 dark cyan 5%


## Logo and title

The game's own wordmark.

### Logo on the loading screen

`money-stacks-loading-logo` · atlas · 1 parts · largest 170×90 · sheet `sheets/money-stacks-loading-logo.webp`

- **Role:** The game's wordmark at the centre of the loading ring while the game loads.
- **Subject:** MONEY in tall green slab capitals filled with banknote engraving, STACKS below in gold capitals, gold acanthus scrolls at both sides.
- **Style:** Classic currency lettering: a banknote's green and a coin's gold.
- **Rendering:** A small 170x90 picture; bevelled, extruded letters with fine engraved lines; 19% of edges measure soft.
- **Colour:** Measured: pale green #c2d2b2 31%, black-green #041805 14%, dark green #22561e 13%, sage #90af83 12%, gold #f4d353 6%, green #43823c 6%.
- **Lighting:** From above (top on 1 part measured).
- **Ambience:** Money, plainly said.
- **Materials:** Engraved banknote green, polished gold.
- **Variants:** One size; served from the provider's game-resource pack (game-resource-packs/money-stacks-loading-logo.png), not from the game's release folder.
- **Motion:** None; a white sparkle runs round the green ring that circles it (see the loading sparkle).
- **Construction:** One whole PNG.
- **Notes:** Seen on the loading screen of 29 Nov 2026 inside a green progress ring on black.
- **Measured:** mid-tone, saturated, warm and cool mixed, high contrast · brightness 55% · saturation 46% · contrast 85% · warm 35% / cool 32% · brighter towards: top (1)
- **Palette (measured):** #c2d2b2 light green 31%, #041805 black 14%, #22561e dark green 13%, #90af83 green 12%, #f4d353 gold 6%, #43823c green 6%

### Game logo, landscape and portrait

`scene_Banners_0-1x` · atlas · 2 parts · largest 439×211 · sheet `sheets/scene_Banners_0-1x.webp`

- **Role:** The game's wordmark shown in play: at the top left in landscape, and a larger cut for the portrait layout; also on the help pages.
- **Subject:** MONEY in tall, slightly arched green slab capitals with a pale engraved face, a darker green extrusion and a black outline; STACKS below in smaller gold capitals with a brown extrusion; two gold acanthus scrolls curling out beneath.
- **Style:** Vintage banknote and Western-poster lettering; the most 'designed' piece of the game.
- **Rendering:** Bevelled and extruded letters; the face of MONEY carries horizontal engraved lines like a note's printing; 21% of edges measure soft.
- **Colour:** Measured: pale green #b4c7a1 28%, dark green #285322 18%, sage #7e9f6f 16%, black-green #0e1e0b 13%, green #53773d 10%, gold #ebc245 6%, orange-brown #b17b23 6%, pale gold #e8edc6 2%.
- **Lighting:** From above (top on 2 parts measured); gold highlights on STACKS.
- **Ambience:** Confident and old-money.
- **Materials:** Engraved banknote paper for MONEY, polished gold for STACKS and the scrolls.
- **Variants:** logo_land 267x127 and logo_port 439x211; a third copy, rules_page_logo, is in the stills atlas.
- **Motion:** None seen.
- **Construction:** Two pictures on one page.
- **Notes:** The same scroll ornament frames the 2X and 3X wilds, so the logo and the wilds read as one set.
- **Measured:** mid-tone, saturated, warm and cool mixed, high contrast · brightness 50% · saturation 46% · contrast 79% · warm 31% / cool 34% · brighter towards: top (2)
- **Palette (measured):** #b4c7a1 green 28%, #285322 dark green 18%, #7e9f6f green 16%, #0e1e0b black 13%, #53773d green 10%, #ebc245 gold 6%


## Win celebrations and banners

Big-win tiers, feature intro and outro banners, prize bursts.

### Spinning gold coin

`anim_coin_0-1x` · atlas · 16 parts · largest 167×169 · sheet `sheets/anim_coin_0-1x.webp`

- **Role:** The coin that showers over the screen when a win is counted up, and in the big-win emitters.
- **Subject:** A thick gold coin with an embossed emblem the frames do not show clearly, spinning on its axis, with star glints on its face.
- **Style:** A 3D-rendered prop: soft, glossy and slightly blurred, unlike the crisp drawn symbols.
- **Rendering:** 16 pre-rendered frames of 136x163 to 167x169, bright specular glints; 21% of edges measure soft.
- **Colour:** Pure gold, measured: brown-gold #a35c02 35%, orange #ee9803 34%, yellow #fdee05 30%.
- **Lighting:** From the top-left (5 frames measured) and top (3); star glints on the rim.
- **Ambience:** Coins raining: the plainest promise of money.
- **Materials:** Polished gold.
- **Variants:** One sequence of 16 frames.
- **Motion:** coin/000 to 015 at 14 fps, looping (the client's config): a full turn of the coin, face-on, edge-on, back. In play (29 Nov 2026) a shower of these flew across the reels while a 45.00 win was counted up.
- **Construction:** One page of 16 frames; used as particle textures by the bigWin_coin, bigWin_gem and coinSpark emitters of the config.
- **Notes:** The same frame names as Capital Gains' coins (coin/000 to 015) but other pictures, larger (up to 167x169 against 74x70).
- **Measured:** bright, vivid, warm, medium contrast, strong highlights · brightness 62% · saturation 98% · contrast 54% · warm 100% / cool 0% · brighter towards: top-left (5), top (3), top-right (1)
- **Palette (measured):** #a35c02 brown 35%, #ee9803 orange 34%, #fdee05 gold 30%

### Spinning cyan diamond

`anim_gem_0-1x` · atlas · 24 parts · largest 125×107 · sheet `sheets/anim_gem_0-1x.webp`

- **Role:** A gem thrown with the coins by the big-win gem emitter.
- **Subject:** A brilliant-cut diamond in cyan and white, seen turning from the crown to the side.
- **Style:** A 3D-rendered prop, glossy and faceted.
- **Rendering:** 24 pre-rendered frames of about 105x114 to 126x106; strong white highlights on the table and crown; 28% of edges measure soft.
- **Colour:** Cool, measured: white #f6fdfd 20%, dark cyan #0b7375 19%, near black #040e10 14%, cyan #75f7f6 9%, dark teal #173d3d 9%, cyan #12b1b2 8%, bright cyan #20eded 5%.
- **Lighting:** From above (top on 11 frames, top-right 7).
- **Ambience:** Cold sparkle among warm gold.
- **Materials:** Cut diamond.
- **Variants:** One sequence of 24 frames.
- **Motion:** gem/000 to 023 at 14 fps, looping: one turn of the stone.
- **Construction:** One page; a particle texture of the bigWin_gem emitter with the coins and the three piggy banks.
- **Notes:** The only cyan in the game besides the cash plaque, which ties the gem to the plaque's ring (inference). Not seen in play.
- **Measured:** mid-tone, saturated, cool, high contrast, strong highlights · brightness 56% · saturation 55% · contrast 97% · warm 0% / cool 100% · brighter towards: top (11), top-right (7), right (3)
- **Palette (measured):** #f6fdfd light cyan 20%, #0b7375 dark cyan 19%, #040e10 black 14%, #75f7f6 cyan 9%, #173d3d dark cyan 9%, #12b1b2 cyan 8%

### Big-win dimmer

`scene_CelebrationForeground_0-1x` · atlas · 2 parts · largest 1440×1568 · sheet `sheets/scene_CelebrationForeground_0-1x.webp`

- **Role:** The dark veil laid over the game while a big-win plaque plays.
- **Subject:** A plain black rectangle of 1440x1568.
- **Style:** None: a technical overlay.
- **Rendering:** Uniformly 40% opaque black (alpha 102 of 255 on every pixel); the tool counts every edge as soft for that reason.
- **Colour:** Measured: black #000000 100%.
- **Lighting:** None.
- **Ambience:** Dims the reels so the plaque and the coins read on top.
- **Materials:** None.
- **Variants:** Two copies, one for the coin celebration and one for the gem celebration, identical pixel for pixel.
- **Motion:** Faded in and out by the game (inference).
- **Construction:** Two whole pictures on one page; the big-win count above it is live text in Roboto Bold (layout).
- **Notes:** Taller than wide so that one picture covers both the landscape and the portrait layouts (inference).
- **Measured:** dark, muted, neutral, low contrast, glow or soft effect · brightness 0% · saturation 0% · contrast 0% · warm 0% / cool 0%
- **Palette (measured):** #000000 black 100%

### Blue light burst for the big win

`scene_Rays_0-1x` · atlas · 1 parts · largest 494×469 · sheet `sheets/scene_Rays_0-1x.webp`

- **Role:** A bright starburst of rays named for the big win (Rays-bigwin), set behind the celebration.
- **Subject:** A white core with fine sky-blue rays radiating in every direction.
- **Style:** A soft light effect.
- **Rendering:** One 494x469 picture, almost all soft edge (96%), white core fading to transparent.
- **Colour:** Measured: sky blue #74cfff 88%, white-cyan #f2ffff 11%, pale cyan #b7f3ff 2%.
- **Lighting:** Self-lit.
- **Ambience:** A cold flash behind the warm gold plaque.
- **Materials:** Light only.
- **Variants:** One picture.
- **Motion:** Not in the picture; turned or scaled by the game (inference).
- **Construction:** One picture on one page.
- **Notes:** The same name as Capital Gains' rays (Rays-bigwin/rays) but another picture, larger (494x469 against 330x313).
- **Measured:** bright, saturated, cool, low contrast, glow or soft effect, strong highlights · brightness 78% · saturation 49% · contrast 25% · warm 0% / cool 100%
- **Palette (measured):** #74cfff blue 88%, #f2ffff light cyan 11%, #b7f3ff light cyan 2%

### BIG WIN plaque (skeleton)

`bigwin` · skeleton · 12 parts · largest 1385×1263 · sheet `sheets/bigwin.webp`

- **Role:** The first big-win tier: a plaque that pops up over the reels with the win count in its bar.
- **Subject:** BIG over WIN in chunky white-to-ice-blue sans capitals with a deep blue extrusion and outline, on a dark navy diamond-shaped marquee with a gold rim set with round white bulbs; a gold crown on top (the part is named 'cown'); an empty dark blue bar with a gold frame below for the amount; an orange starburst glow behind and gold stars that fly out.
- **Style:** Casino-marquee win plaque in a glossy cartoon manner: the generic, game-neutral look of a big-win banner rather than this game's engraved money style.
- **Rendering:** Clean vector-like shapes with smooth gradients, thick extruded letters, a hard gold rim with white bulbs; a large soft orange glow (28% of edges soft over the unit). The glow picture's faint outer edge is stored red-orange, which shows as a red fringe on the drawn frame.
- **Colour:** Blue and gold, measured: white #f6f8f0 14%, near black #060414 14% (the marquee field), orange-gold #ebaa2a 13%, dark navy #0f0e67 11%, orange #c96817 10%, pale gold #fbe9a1 9%, blue #3440ed 6%, mid blue #2326a5 3%.
- **Lighting:** Light from above on the letters and crown (top on 8 parts measured); the glow behind lights the plaque from the back.
- **Ambience:** Loud and festive, a fanfare in a picture.
- **Materials:** Polished gold crown and rim, glass bulbs, glossy enamel letters.
- **Variants:** 12 parts: glow, back (the marquee), lights (the bulb rows), cown, star, bar and the letters B, I, G2, W2, I2, N; the letter I is shipped twice under two names at one place on the page.
- **Motion:** One animation of 9.7 s (Spine 3.8 JSON exported from 4.1.23, 23 bones, 22 slots): events mark an intro of 0 to 1 s, a loop of 1 to 9 s and an outro of 9 to 9.7 s. Only scale keys move the letters, crown, marquee and bar (they pop in and pulse), the two glow bones rotate and scale, and ten star bones fly outward and shrink; no slot colour or attachment changes. The frames drawn by render_spine.py show the plaque steady while the glow turns.
- **Construction:** A Spine skeleton whose JSON is embedded in the client's asset-config.json; its 12 parts are on their own atlas page (spine_bigwin_0). Split out and bound to its page for this run (prep/prepare.py). The amount in the bar is live text (the layout sets the big-win count in Roboto Bold).
- **Notes:** Not seen in play on 29 Nov 2026: the largest win seen, 45.00 at total bet 1.00, was shown with the coin shower and the traced line only.
- **Skeleton (from the file):** Spine 3.8-from-4.0-from-4.1.23 · 23 bones · 22 slots · animations: animation (9.7 s)
- **Measured:** mid-tone, saturated, warm and cool mixed, high contrast, strong highlights · brightness 52% · saturation 60% · contrast 73% · warm 56% / cool 44% · brighter towards: top (8), top-left (1)
- **Palette (measured):** #f6f8f0 light green 14%, #060414 black 14%, #ebaa2a orange 13%, #0f0e67 dark blue 11%, #c96817 orange 10%, #fbe9a1 light gold 9%

### MEGA WIN plaque (skeleton)

`megawin` · skeleton · 15 parts · largest 1385×1263 · sheet `sheets/megawin.webp`

- **Role:** The second big-win tier, the same plaque raised with trumpets.
- **Subject:** MEGA over WIN in the same white-to-ice-blue extruded capitals on the navy bulb-lit marquee with the gold crown and the amount bar, plus four gold trumpets (two above, two below at each side) pointing outward, the orange glow and flying gold stars.
- **Style:** As the BIG WIN plaque, escalated by adding instruments.
- **Rendering:** As the BIG WIN plaque; the trumpets are polished gold with dark bells; 26% of edges measure soft over the unit.
- **Colour:** Measured: white #f6f8f0 14%, orange-gold #e9aa26 14%, near black #090513 13%, orange #c76b13 11%, dark navy #0e0d67 10%, pale gold #fbeaa1 8%, blue #3542ef 6%, mid blue #2325a2 3%.
- **Lighting:** From above (top on 8 parts measured, top-left 2); back-lit by the glow.
- **Ambience:** Louder than BIG WIN: a fanfare made literal.
- **Materials:** Polished gold (crown, rim, trumpets), glass bulbs, glossy enamel letters.
- **Variants:** 15 parts: the BIG WIN set's glow, back, lights, cown, star and bar, the letters M, E, G2, A, W2, I2, N, and horn_top and horn_bottom.
- **Motion:** One animation of 48.97 s (26 bones, 25 slots): intro 0 to 1 s, loop 1 to 48.27 s, outro to 48.97 s by its events. Scale keys only on the letters, crown, marquee, bar and trumpets (the trumpets have about 100 keys each, so they pulse all through the loop), rotate and scale on the glows, translate and scale on ten flying stars. The drawn frames show the plaque steady with the stars and glow changing.
- **Construction:** A Spine skeleton embedded in asset-config.json with its own atlas page (spine_megawin_0), split out and bound for this run. Its 'audio' field held an artist's workstation path; it is emptied in spine/megawin.json (raw/ keeps the file as shipped).
- **Notes:** The shared text file also names HUGE WIN, but the client ships only these two plaques. Not seen in play.
- **Skeleton (from the file):** Spine 3.8-from-4.0-from-4.1.23 · 26 bones · 25 slots · animations: animation (48.97 s)
- **Measured:** mid-tone, vivid, warm and cool mixed, high contrast, strong highlights · brightness 52% · saturation 62% · contrast 76% · warm 56% / cool 43% · brighter towards: top (8), top-left (2)
- **Palette (measured):** #f6f8f0 light green 14%, #e9aa26 orange 14%, #090513 black 13%, #c76b13 orange 11%, #0e0d67 dark blue 10%, #fbeaa1 light gold 8%


## Effects

Frame sequences, glows, particles and transitions.

### Loading sparkle

`shine-1.5x` · atlas · 1 parts · largest 50×50 · sheet `sheets/shine-1.5x.webp`

- **Role:** The glint that runs round the progress ring of the loading screen.
- **Subject:** A white four-pointed star with a soft halo.
- **Style:** A standard glint.
- **Rendering:** 50x50, soft (79% of edges), white.
- **Colour:** Measured: white #fdfdfd 100%; on the loading screen it showed green, over the green ring (seen 29 Nov 2026).
- **Lighting:** Self-lit.
- **Ambience:** A small sign of life while the game loads (it took about 75 s and more on this machine).
- **Materials:** Light only.
- **Variants:** One size served (1.5x).
- **Motion:** Travels round the ring with the loading progress (seen on the loading screen).
- **Construction:** A loose PNG of the loader (img/mobile/General/), with the provider's logo files.
- **Notes:** Part of AGS's loading wrapper rather than this game's art (inference); read here because it was not checked against another game.
- **Measured:** bright, muted, neutral, low contrast, glow or soft effect, strong highlights · brightness 99% · saturation 0% · contrast 1% · warm 0% / cool 0%
- **Palette (measured):** #fdfdfd white 100%

### Sparkle particle

`anim_sparkle_0-1x` · atlas · 1 parts · largest 35×32 · sheet `sheets/anim_sparkle_0-1x.webp`

- **Role:** The small four-point sparkle the particle emitters scatter: around the big win (bigWinBackground) and around a win box (winBoxSparkle).
- **Subject:** A white four-pointed star glint.
- **Style:** A standard glint.
- **Rendering:** 35x32, almost all soft edge (94%), white.
- **Colour:** Measured: white #ffffff 100%; tinted by nothing (the config's colour is white to white).
- **Lighting:** Self-lit.
- **Ambience:** Small glitter.
- **Materials:** Light only.
- **Variants:** One frame (sparkle/000), although the config lists it as an animation of one frame.
- **Motion:** Spun, scaled down and faded by the emitters (config: rotation -180 to 180, lifetime 0.4 to 1 s).
- **Construction:** One sprite on its own page.
- **Notes:** Five other particle textures the config names (HardRain, TT, DollarParticle, coinsparkle1 and coinsparkle2) are not in this game's files, so the emitters that use them draw nothing here or are not used (inference).
- **Measured:** bright, muted, neutral, low contrast, glow or soft effect, strong highlights · brightness 100% · saturation 0% · contrast 0% · warm 0% / cool 0%
- **Palette (measured):** #ffffff white 100%


## Game interface

Buttons, counters and panels drawn for this game.

### Help page close button

`btn-close-2.25x` · atlas · 1 parts · largest 60×50 · sheet `sheets/btn-close-2.25x.webp`

- **Role:** The X that closes the help and paytable overlay, at its top right.
- **Subject:** A grey bevelled letter X.
- **Style:** Plain chiselled metal look, unlike the blue close buttons of the menus.
- **Rendering:** 60x50, a light-to-grey bevel with a dark edge; 38% soft edges.
- **Colour:** Measured: grey #cdcdcd 69%, #9d9d9d 19%, #535353 11%; no hue.
- **Lighting:** A bevel lit from the top-left (seen on the sheet; the tool measured no direction).
- **Ambience:** Neutral.
- **Materials:** Brushed metal (inference).
- **Variants:** One size served (2.25x).
- **Motion:** None.
- **Construction:** A loose PNG of the loader's folder (img/mobile/General/).
- **Notes:** Seen in play on the help overlay of 29 Nov 2026, beside the game logo on a dark grey header.
- **Measured:** bright, muted, neutral, medium contrast · brightness 71% · saturation 0% · contrast 25% · warm 0% / cool 0%
- **Palette (measured):** #cdcdcd grey 69%, #9d9d9d grey 19%, #535353 grey 11%

### Alert dialogs

`scene_Alerts_0-1x` · atlas · 12 parts · largest 811×1441 · sheet `sheets/scene_Alerts_0-1x.webp`

- **Role:** The pop-ups for errors, information, the sound question and yes/no questions.
- **Subject:** Tall black click blockers, black rounded modal panels with a soft shadow, and dark buttons with a blue rim for continue and no.
- **Style:** The same dark interface kit.
- **Rendering:** Flat black, soft shadows around the panels (27% soft edges), a navy gradient in the buttons.
- **Colour:** Measured: black #010102 98%, dark blue #0e0c52 2%.
- **Lighting:** From below on the buttons' gradient (bottom on 4 parts measured).
- **Ambience:** Neutral.
- **Materials:** Dark glass.
- **Variants:** 12 sprites: a click blocker and a modal for error, info, load sounds and yes/no, three continue buttons and one no button.
- **Motion:** None.
- **Construction:** One page; text is live (Roboto Regular, per the layout).
- **Notes:** The same sprite names as Capital Gains' alerts, drawn at a smaller size here (modal 692x404 against 922x539); no alert was seen in play.
- **Measured:** dark, muted, neutral, low contrast · brightness 1% · saturation 5% · contrast 1% · warm 0% / cool 100% · brighter towards: bottom (4)
- **Palette (measured):** #010102 black 98%, #0e0c52 dark blue 2%

### Bet button and win box

`scene_BetBar_0-1x` · atlas · 12 parts · largest 287×90 · sheet `sheets/scene_BetBar_0-1x.webp`

- **Role:** The bottom bar: the bet button at the left of TOTAL BET and the dark box behind the WIN amount.
- **Subject:** A round black button with a blue-violet stack of coins and a plus sign; a dark translucent rounded box with a fine light line across its top.
- **Style:** The same generic dark interface as the spin and menu buttons.
- **Rendering:** Flat dark shapes with thin blue rims, line icons in lilac; the win box is soft and half transparent (43% soft edges over the unit).
- **Colour:** Measured: black #030303 44%, red #fb0303 34% (hit areas), grey #2d2c32 9%, blue #191da6 3% and #2f3bd2 2%, pale lilac #e6e4fc 2%, grey #62605f 2%, lavender #b7b4f3 2%.
- **Lighting:** From above (top on 8 parts).
- **Ambience:** Quiet and functional.
- **Materials:** Dark glass, line icons.
- **Variants:** 12 sprites but 3 distinct pictures (bet button, its hit area, win box), repeated for base, base with currency, free spins and free spins with currency.
- **Motion:** None; labels and amounts are live text (Roboto Bold for the numbers, per the layout).
- **Construction:** One page.
- **Notes:** TOTAL BET, WIN and BALANCE are live text in white and grey (seen in play).
- **Measured:** dark, saturated, warm and cool mixed, low contrast · brightness 15% · saturation 42% · contrast 24% · warm 34% / cool 66% · brighter towards: top (8)
- **Palette (measured):** #030303 black 44%, #fb0303 red 34%, #2d2c32 grey 9%, #191da6 blue 3%, #2f3bd2 blue 2%, #e6e4fc light blue 2%

### Side menu buttons

`scene_HamburgerMenu_0-1x` · atlas · 28 parts · largest 89×89 · sheet `sheets/scene_HamburgerMenu_0-1x.webp`

- **Role:** The menu at the bottom left: a hamburger that opens a column of sound, information and settings buttons and collapses again.
- **Subject:** Black rounded-square buttons with lilac line icons: three bars, a chevron (collapse), a speaker in on, off and loading states (the off one crossed in red), an italic i (paytable and help) and a cog (settings).
- **Style:** Generic dark interface with lilac icons.
- **Rendering:** Flat black tiles with a soft rounded shape, icons with a lilac-to-white gradient; hard-edged (5% soft edges).
- **Colour:** Measured: black #030302 80%, pale lilac #dcd8fd 5%, lavender #a9a3f7 3%, dark blue #120e69 2%, red #fc0101 2% (the muted speaker's cross), blue-violet #625ce7 2%, grey #646369 2%.
- **Lighting:** From above (top on 12 parts).
- **Ambience:** Recessive; it stays dark against the green.
- **Materials:** Black plastic, glowing icons.
- **Variants:** 28 sprites but 7 distinct pictures, repeated for base, base with currency, free spins and free spins with currency.
- **Motion:** State changes only (seen in play: the hamburger opens to sound, i and a down-chevron).
- **Construction:** One page.
- **Notes:** The settings cog was not seen in the opened menu of this demo (sound, i and collapse only).
- **Measured:** dark, muted, cool, high contrast, hard-edged · brightness 10% · saturation 22% · contrast 69% · warm 10% / cool 90% · brighter towards: top (12)
- **Palette (measured):** #030302 black 80%, #dcd8fd light blue 5%, #a9a3f7 light blue 3%, #120e69 dark blue 2%, #fc0101 red 2%, #625ce7 blue 2%

### Jackpot meters

`scene_Jackpots_0-1x` · atlas · 2 parts · largest 882×398 · sheet `sheets/scene_Jackpots_0-1x.webp`

- **Role:** The three award meters above the reels, each with the combination that wins it: three 2X (left), three 3X (centre, the largest) and any three mixed 3X and 2X (right).
- **Subject:** Three black display panels with a gold rim and clipped corners; under each a dark green tab with small gold-framed 2X and 3X ovals, and on the right tab the words ANY 3 in white-and-purple capitals.
- **Style:** Cabinet top-box meters, drawn in the game's own gold-and-green money style.
- **Rendering:** Flat black fields, bevelled gold rims, miniature copies of the wild ovals; hard-edged (11% soft edges).
- **Colour:** Measured: black #010401 65%, gold #e8c668 9%, khaki #95844c 9%, dark olive #3a3719 6%, brown-gold #6b5c24 5%.
- **Lighting:** No direction measured; gold rims carry their own highlights.
- **Ambience:** The prize is shown before anything else; the centre meter is the biggest thing above the reels.
- **Materials:** Black glass, gold trim, green felt or enamel tabs (inference).
- **Variants:** landscape_meters 1241x163 (three in a row) and portrait_meters 882x398 (the centre one above the other two).
- **Motion:** None in the picture; the values are live text (the layout sets the meters in Oswald Bold).
- **Construction:** Two whole pictures on one page; the numbers 150, 3,500 and 40 seen at total bet 1.00 are drawn by the game.
- **Notes:** Jackpot Wilds (help text): three 3X award the highest tier, three 2X the second, three mixed 3X and 2X the third. The layout names the meter texts GRAND, MAJOR, MINOR and MINI, the provider's shared tier names; this game shows three.
- **Measured:** dark, muted, warm, high contrast, hard-edged · brightness 18% · saturation 25% · contrast 79% · warm 76% / cool 14%
- **Palette (measured):** #010401 black 65%, #e8c668 orange 9%, #95844c yellow 9%, #3a3719 brown 6%, #6b5c24 brown 5%

### Menu screens: general, bet settings and autoplay

`scene_MenusContent_0-1x` · atlas · 52 parts · largest 1440×939 · sheet `sheets/scene_MenusContent_0-1x.webp`

- **Role:** The parts of the full-screen menus: the general menu (account, deposit, home, help, sound), the stake selector and the autoplay panels for the UK and other markets.
- **Subject:** Dark navy-to-black pill buttons (account, deposit, home, help), large white and grey speaker icons for sound on, off and loading, black rounded stake buttons with a blue rim when selected, round blue and black radio buttons, close buttons (a white X on a blue disc), a tall narrow autoplay strip with a small spin icon, a blue scroll bar, black panels and masks, and red hit areas.
- **Style:** AGS's generic dark menu kit, not themed to the game.
- **Rendering:** Dark gradients with a thin blue rim and glossy highlights on the radio buttons; panels and masks are flat or fading black (47% soft edges over the unit, from the fades and masks).
- **Colour:** Measured: black #010102 71%, red #fd0000 20% (hit areas and masks, not shown in play), dark navy #28253d 4%, blue #0d0fcd 3%.
- **Lighting:** From above (top on 24 parts), with a few lit from below.
- **Ambience:** Functional and dark.
- **Materials:** Dark glass and plastic, glossy blue.
- **Variants:** 52 sprites; the general menu's account, deposit, home and help buttons and its sound icons are the same pictures as in Capital Gains (equal size, mean pixel difference 1 to 2 of 255), so that part is AGS's shared kit.
- **Motion:** State changes only.
- **Construction:** One page; every label is live text (Roboto Medium for the menu buttons, per the layout).
- **Notes:** Two autoplay sets, 'autoplay_nonUK' and 'autoplay_ukgc', for markets with and without UK rules.
- **Measured:** dark, saturated, warm and cool mixed, low contrast · brightness 6% · saturation 28% · contrast 5% · warm 20% / cool 40% · brighter towards: top (24), bottom (5), right (1)
- **Palette (measured):** #010102 black 71%, #fd0000 red 20%, #28253d dark blue 4%, #0d0fcd blue 3%

### Settings panel

`scene_SettingsMenuTemplate_0-1x` · atlas · 5 parts · largest 410×591 · sheet `sheets/scene_SettingsMenuTemplate_0-1x.webp`

- **Role:** The frame of the settings menu: a tall panel, a generic pill button and a close button.
- **Subject:** A tall black panel fading to navy at the bottom, a black pill button with a blue rim and a glossy top, and a white X on a blue disc.
- **Style:** The same dark interface kit.
- **Rendering:** Hard-edged (2% soft edges), dark gradients, a glossy band on the pill.
- **Colour:** Measured: black #020208 81%, red #ff0000 14% (hit areas), dark navy #1b1b38 3%.
- **Lighting:** From above (top on 2 parts).
- **Ambience:** Neutral.
- **Materials:** Dark glass.
- **Variants:** 5 sprites: background, button and its hit area, close and its hit area.
- **Motion:** None.
- **Construction:** One page; labels are live text (Roboto Medium).
- **Notes:** Not opened in play; the menu of this demo shows no settings button.
- **Measured:** dark, saturated, cool, low contrast, hard-edged · brightness 4% · saturation 37% · contrast 6% · warm 14% / cool 86% · brighter towards: top (2), bottom (1)
- **Palette (measured):** #020208 black 81%, #ff0000 red 14%, #1b1b38 dark blue 3%

### Spin and autoplay buttons

`scene_SmartButton_0-1x` · atlas · 36 parts · largest 231×232 · sheet `sheets/scene_SmartButton_0-1x.webp`

- **Role:** The large spin button at the bottom right and the small autoplay button beside it, in every state of play.
- **Subject:** A big glossy royal-blue disc with a white-to-lilac play triangle (231x232); a small black disc with two blue-violet circling arrows (96x96) for autoplay and autoplay stop; and red squares, which are the buttons' invisible hit areas.
- **Style:** Generic glossy interface, not themed to money.
- **Rendering:** Glassy dome highlight on the blue disc, soft rim shadow; the small buttons are flat black with a thin blue rim; 8% soft edges.
- **Colour:** Measured: red #f90101 57% (the hit areas only, never seen in play), blue #1c20b2 25%, violet #564cbf 8%, near black #161519 4%, lilac grey #d0cdd6 4%, lavender #a199ca 2%.
- **Lighting:** From the top-left (11 parts) and top (7): a dome highlight on the spin disc.
- **Ambience:** Bright and inviting: the one saturated blue on a green screen.
- **Materials:** Glossy plastic or glass.
- **Variants:** 36 sprites for eleven states (base, base without autoplay, auto, bonus, bonus auto, bonus without autoplay, free spins, free spins auto, free spins without autoplay, skip, skip without autoplay), but only two visible pictures: the spin disc is one picture in all 11 states and the autoplay disc one picture in 7 (autoplay and autoplay-stop alike); the rest are hit areas. Free spins and bonus states exist although this game's help describes neither.
- **Motion:** State changes only.
- **Construction:** One page; each button a picture plus its red hit-area shape.
- **Notes:** The state names for features this game lacks suggest AGS's shared interface kit (inference); it was read because the kit was checked against one AGS game only.
- **Measured:** dark, vivid, warm and cool mixed, medium contrast, hard-edged · brightness 24% · saturation 84% · contrast 31% · warm 57% / cool 43% · brighter towards: top-left (11), top (7)
- **Palette (measured):** #f90101 red 57%, #1c20b2 blue 25%, #564cbf blue 8%, #161519 black 4%, #d0cdd6 grey 4%, #a199ca blue 2%


## Provider interface (shared)

The provider's common controls, lobby and promotion art, the same in all its games. Not this game's art direction.

- `base_logo_full-1.5x`: 1 parts
- `base_logo_full-2.25x`: 1 parts
- `base_logo_play-1.5x`: 1 parts
- `ios_scroll`: 1 parts
- `loading-logo-1.5x`: 1 parts
- `scene_Header_0-1x`: 1 parts

## Typography

Typefaces embedded in the bundles (specimen: `sheets/_fonts.webp`): Arimo (Regular); Oswald (Bold); Roboto (Bold); Roboto (Regular); Roboto Medium (Regular); Ultra (Regular).

## How this was made, and its limits

- The demo was opened in a browser at 1280×720 and every art file it loaded was kept (capture.mjs). No session key was stored.
- The files were read as the images the game loaded, split where a sprite sheet description was found (extract.py): 603 components cut from 40 textures, upright and unscaled.
- The art is at the size this client shipped it. Atlases carry a resize percentage (many are 50 to 69% of the source art), so the studio's working files are larger than what is here.
- Only the layout this viewport loaded was captured. A phone in portrait may load other backgrounds and sizes.
- Skeleton pictures are frames of the skeleton's own animations, drawn from the shipped parts (render_spine.py): bones, constraints, mesh deformation, clipping, colour and draw order are applied. Path constraints and two-colour tint are not, so a few effects can sit slightly off.
- Measures (palette, brightness, saturation, contrast, warm and cool, where the light sits) come from the pixels with fixed thresholds (measure.py), so two runs can be compared. Style, mood and technique are a reading by eye.
- The real game screens come from play of the same demo (the Game-GDDs capture of the same day, where one exists); they are the reference for how a character or a scene looks, and the skeleton frames are the reference for what it is built from.
- The blueprint of the whole package, piece by piece, is Art-package.md and art-package.json in the run folder.
- This is a competitor's art, kept for study inside the studio. It is a reference for direction and production method, not material to reuse.
