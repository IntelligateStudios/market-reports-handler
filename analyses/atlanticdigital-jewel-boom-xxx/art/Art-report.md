# Jewel Boom XXX: art report

atlanticdigital · run `2026-11-27-1509-atlanticdigital-jewel-boom-xxx` · captured 2026-11-27

Source: the provider's free-play demo, https://demo.playzido.com/?language=en&ccy=GBP&mode=demoplay&host=demo-host&game=jewelboomxxxrtp94&variant=standard

**Extracted:** 820 named components from 37 textures in 37 atlases; 10 Spine skeletons; 39 frame sequences (384 frames); 7 fonts. Grouped into 37 units of art.

What is **measured** is computed from the pixels by `measure.py`. What is **read** is the analyst's reading of the sheets, with inference marked.

## Art direction (read)

A classic three-reel stepper rebuilt as a jeweller's treasure machine: one gold cabinet with a chained chest on top, red sevens and blue bars on chrome drums, and a five-colour ladder of gem jackpots, all on a dark red backdrop of drifting coins with no place or character at all.

**Style.** Glossy casino-classic illustration with a 3D look. Everything is an object: extruded gold lettering, faceted gems, a rounded riveted cabinet, a domed chest. There is no character, creature or landscape; the theme is carried by materials (gold, ruby, cut diamond) and by marquee motifs (bulbs, neon, flames).

**Rendering.** Smooth gradient painting over 3D-rendered forms, with hard clean silhouettes and no line outlines. Coins and tumbling diamonds are true 3D renders shipped as frame sequences; flames and explosion shards are flat cartoon shapes; every glow is a separate soft picture on black.

**Colour.** Warm and dark with a strict code. Measured over the game's art: black-brown #16100c 22%, brown #453a2f 13%, grey #8e8880 8%, gold-brown #7e500e 6%, near-white #faf9f1 5%, dark red #641108 4%, light gold #f8e89c 4%; the greys and whites are the chrome drums and the grey light pages. Gold (#f3cc45, #cf8a2c) is the frame of everything, dark red (#83071a, #5a0702, #3d0706) is every ground and panel. Rank is told by hue: bars blue (#365c8b, #acd1f6), sevens red (#ab151c), and the same five colours order the jackpots (MINI blue, MINOR green, MAJOR magenta-purple, MEGA orange, MAX red) and reappear on the multipliers (2x blue, 3x green, 5x orange) and the win glows (BIG blue, HUGE green, MEGA red, DIAMOND magenta). The collectable diamond is the only cool, many-hued object (#5081d7, #9646c5, #f082f9).

**Lighting.** Objects are top-left lit with a bright yellow upper edge and an orange-brown lower edge on all gold. Light itself is a layer: each atlas has an alpha page of solid parts and a JPEG page of glows, neon outlines, sweeps and bursts added on top. The background's lights are grey and tinted in the rig; the win and jackpot lights are pre-coloured per tier.

**Ambience.** Old Vegas after dark, made rich: a lit sign, a gold machine, money in the air. Calm and dim between spins (the backdrop stays low: brightness 0.27 measured on the intro's backdrop painting), then neon, bulbs and coin heaps for a win.

**Shape language.** Rounded and heavy: pill-shaped plaques and bars, a barrel-fronted cabinet, a domed chest lid, round medallions, thick extruded letters. The sharp shapes are kept for value: gem facets, flames, star glints.

**Materials.** Polished yellow gold with rivets, beading and scrollwork; black lacquer plaques; ruby glass (sevens, wild lozenge); blue cut glass (bars); cut gemstones in six colours; chrome (the reel drums, the word sweeps); neon tube and marquee bulbs; flat cartoon fire; smoke and bokeh.

**Typography and lettering.** Display lettering is drawn, not typed: heavy extruded capitals with a two-tone face and a gold lower edge for WILD, BAR, the jackpot tiers, JACKPOT and the win titles, and a gold bitmap digit font with a brushed band for amounts. Live text uses Poppins (Medium, ExtraBold, Black) and Roboto Condensed Bold; the bottom bar and wrapper use Open Sans and Quicksand. Messages under the reels are gold Poppins capitals on a black pill.

**Motion.** Ten Spine rigs, all drawn for this report with Spine's own 4.1 runtime (nine 4.1.24 binaries and the button as JSON exported for 4.1 from 4.2.40): 235 animations, 226 of which show something at five sampled moments. The backdrop breathes in a 13.33 s loop under a rain of tumbling coins; the cabinet runs dotted lights down its pillars on a spin and along its rails on a win, lights a reel window with a sweep, and lights each jackpot plaque's neon in its colour. Each jackpot medallion has seven animations per tier (anticipate, land, nudge from above or below with a cone of its colour, collect to either side in a burst of gems, win). The chest has seven still fill states that grow, a collect flash per step, a heave that does not open it (win-fake) and an opening with blue-white beams. Win banners come in five levels and jackpot banners in five, each opened by a white flash that fills the screen and held in a breathing loop; paylines draw from left to right and light their three cells in turn. Organic motion is frame art inside the rigs (a 30-frame coin turn, 22-frame fire on the seven, a 22-frame shimmer on the bar, a 31-frame sparkle trail split over two pages, a 16-frame bulb trail), measured as 39 sequences of 384 frames.

**Variants and themes.** One design, many colours. Five jackpot tiers share one medallion; three bars share one lozenge; three multipliers share one numeral style; every reel symbol has a painted blurred copy; the win tiers swap title, coin heap and glow colour on one rig; the logo comes wide, stacked and portrait. Desktop and mobile have separate atlases by the manifest (only desktop was loaded).

**How it is built.** A WebGL client (which engine was not checked) on the Playzido platform (the wrapper shows 'Light & Wonder Spark') with nine Spine atlases, each split into a WebP page with alpha for solid parts and JPEG pages of light on black for additive and screen slots, plus three TexturePacker atlases (intro, game elements, controls), two bitmap fonts and loose WebP pictures for the rules page. 37 textures, 820 named parts. 1x1 'placeholder' parts mark where the client puts live values, strips and emitters. The reel is a chrome gradient band with symbol pictures over it; the symbol rig composes every symbol with its 2x, 3x or 5x tag as one of 32 skins. The rigs' headers name a sibling project's folder (jewel-boom-super-drop-art) for four of them (win-messages, reels-gold-pile, win-lines, pop-ups), so they were likely built with or from that project's rigs (inference); the symbol rig names a JewelBoom folder.

**Consistency.** Very tight. One gold, one dark red and one black plaque shape are reused for the cabinet, intro cards, pop-up, settings panel and message bar; the bulb-studded rim appears on the logo, the wild, the collector, the cards and the pop-up. The only parts outside the system are the monochrome white-on-black controls, which look like a shared kit (inference from the common_media folder).

**What to take from it.** (1) A game can be all props. With no character and no painted place, the art budget goes into one cabinet, one chest, about ten symbols and a deep layer of light: a realistic scope for a classic-style game of ours. (2) Colour as rank, used everywhere: the same blue, green, purple, orange, red ladder orders bars against sevens, the multipliers, the five jackpots and the win titles. Decide such a ladder once per game and apply it to every tiered element. (3) Five jackpot symbols from one medallion: ring, inner disc, gem, word and glow as separate layers, recoloured per tier. Any tiered set (jackpots, multipliers, bars) should be built as one layered master. (4) Split solid art and light at export: an alpha page for parts, a JPEG page on black for everything additive. It keeps files small and makes every glow a layer an animator can time. (5) Blurred reel copies are painted assets, shipped smaller than the sharp ones, and blank stops have their own small picture: both make a stepper reel feel mechanical at almost no cost. (6) The chrome drum is one 304x430 gradient: the 'physical machine' feeling comes from a single stretched band and a frame with cut-out windows. (7) Frame sequences inside rigs for organic motion (a 30-frame coin turn, 22-frame fire, sparkle trails), rig motion for everything rigid. For AI-made art this is the practical split: generate stills and layers, render short loops for fire and coins. (8) Grey, tintable light elements for the backdrop (smoke, rays, dots) against pre-coloured ones for wins: reusable stock for ambience, bespoke colour where the moment matters. (9) Make the prop the progress meter: the chest grows through seven fill states as diamonds come in and has a heave that does not open it, so the collection reads on every spin without a bar or counter. (10) The feature is always in view: the chained chest and the jackpot ladder sit on the cabinet through every spin, so the base screen already advertises the bonus.

## Colour, measured

The game's own art (provider interface left out): mid-tone, saturated, warm and cool mixed, medium contrast, hard-edged · brightness 40% · saturation 55% · contrast 51% · warm 65% / cool 12% · brighter towards: top-left (59), top (44), bottom-left (26)

Palette: #16100c black 22%, #453a2f brown 13%, #8e8880 grey 8%, #7e500e brown 6%, #faf9f1 light yellow 5%, #641108 dark red 4%, #f8e89c light gold 4%, #c7c0b4 orange 3%

| Art component | Units | Brightness | Saturation | Contrast | Warm / cool | Leading colours |
| --- | --- | --- | --- | --- | --- | --- |
| Backgrounds and environment | 3 | 39% | 36% | 42% | 45% / 0% | #271f1e dark red 32%, #a2a09e grey 17%, #925f0c brown 16% |
| Reel board | 2 | 54% | 62% | 61% | 96% / 3% | #8f4d1a brown 24%, #c7862e orange 20%, #f7e26d gold 16% |
| Symbols | 12 | 52% | 66% | 67% | 67% / 25% | #ce771a orange 16%, #f9dd7d gold 9%, #f5f6f5 white 7% |
| Logo and title | 2 | 54% | 72% | 78% | 91% / 5% | #e7b92a gold 33%, #5d160c dark red 20%, #c26c1e orange 10% |
| Win celebrations and banners | 5 | 34% | 72% | 51% | 61% / 26% | #120a08 black 17%, #5d0f06 dark red 10%, #444045 grey 6% |
| Effects | 7 | 39% | 52% | 49% | 77% / 8% | #16110a black 28%, #473621 brown 16%, #776a54 orange 10% |
| Game interface | 3 | 41% | 44% | 80% | 40% / 9% | #110e09 black 35%, #fefefd light yellow 18%, #560f07 dark red 8% |
| Typography | 2 | 55% | 69% | 78% | 91% / 0% | #cb751a orange 41%, #fbc832 orange 29%, #1f1d19 black 13% |
| Provider interface (shared) | 1 | 49% | 34% | 100% | 0% / 100% | #ffffff light blue 36%, #010205 black 27%, #2262f9 blue 22% |

## Backgrounds and environment

Full-screen scenes and the animated layers that sit on them.

### Backdrop, whole painting (intro page)

`splash_background` · atlas · 1 parts · largest 1280×1280 · sheet `sheets/splash_background.webp`

- **Role:** The full-screen background behind the intro page; the same scene the game builds live from parts in play.
- **Subject:** A dark maroon space with out-of-focus red discs and red haze rising from the lower corners, and gold coins stamped with a faceted diamond tumbling at many angles around an empty centre.
- **Style:** 3D-rendered coins over a painted bokeh ground; no place, no horizon.
- **Rendering:** The coins are true 3D renders with correct perspective at each angle and depth blur on the far ones; the ground is soft discs and smoke with a faint vertical stripe texture.
- **Colour:** Dark and all warm (brightness 0.27, warm 1.0, saturation 0.80): dark red #83071a 27%, near-black maroon #250608 27%, coin browns and golds #7c4a0d 19%, #b4834a 14%, #cfae8c, and a few pure red discs #cf0828.
- **Lighting:** Coins lit from above with a red bounce on their undersides; the red haze glows from the bottom corners; the centre is left dark for the board.
- **Ambience:** A casino night with money in the air: rich, warm, dim.
- **Materials:** Brushed and polished gold coins, smoke, lights out of focus.
- **Variants:** One 1280x1280 picture, square so that it covers landscape and portrait (inference from its shape and the manifest's shared intro entry for desktop and mobile).
- **Motion:** Still.
- **Construction:** A single 1280x1280 WebP, loaded in the intro phase before the animated background's atlases.
- **Notes:** The game has no painted location at all. The backdrop is colour, bokeh and coins, which costs little and never competes with the board.
- **Measured:** dark, vivid, warm, medium contrast, hard-edged · brightness 26% · saturation 80% · contrast 49% · warm 100% / cool 0%
- **Palette (measured):** #83071a dark red 27%, #250608 black 27%, #7c4a0d brown 19%, #b4834a orange 14%, #cfae8c orange 6%, #ead7bd light orange 3%

### Animated backdrop: coins, red gems and glow (background skeleton and its alpha page)

`background` · skeleton · 37 parts · largest 941×958 · sheet `sheets/background.webp`

- **Role:** The live background of the base game: tumbling gold coins, blurred far coins, the pile of red gems at the foot of the board and soft ambient glows.
- **Subject:** A gold coin with a faceted diamond emblem in 30 rendered turn positions (face-on to edge-on), four blurred coin blobs, a scatter of tiny blurred far coins, a long heap of small red and orange cut gems (JemsRed, 1264x389), and a large soft white glow disc that the game tints.
- **Style:** 3D-rendered prop frames with painted soft elements.
- **Rendering:** The coin frames are clean 3D renders, edge thickness and emblem relief correct at every angle; the gem heap is a dense render or painting of many small faceted stones; glows are plain soft gradients.
- **Colour:** Warm 0.83: coin gold-brown #93620a 44%, #ca944a, #542f0c, with white #fffefc 18% from the glow masks. In the game the screens show the glows tinted red, pink and orange.
- **Lighting:** Coins top-lit with a darker lower rim; the gem heap is lit from above with small white glints.
- **Ambience:** Wealth as weather: coins drift like confetti, gems pile like embers.
- **Materials:** Gold with a satin face and polished rim; ruby and garnet-like cut stones.
- **Variants:** One coin design in 30 angles and four blur shapes; the same coin appears silver in the win effects (game_elements).
- **Motion:** Drawn from background.skel (motion sheet): ambient-in (1.67 s) fades the scene up from nothing; ambient-loop (13.33 s) keeps it breathing, the red haze at the foot pulsing and pink and orange flecks and small gold confetti drifting; coins-ambient-in and coins-ambient-loop (13.33 s) rain tumbling gold coins with red and orange petals over everything. The measure also finds the coin as a 30-frame sequence (0001 to 0030), a full tumble as a flip-book that the rain plays; ambient-out and coins-ambient-out drew nothing at the five sampled moments.
- **Construction:** 37 parts on the rig's alpha page; the rig has 287 bones, 185 slots and one named skin, Red. Depth is faked by three coin layers: sharp frame-animated coins, BlurCoin blobs, and a far BlurBackCoins scatter. The drawn frame shows the backdrop laid out as a square (the client fits it to the screen: inference from the screens, which are wide); the white glow masks come out red and pink there, so the rig colours them.
- **Notes:** A 30-frame rendered turn of one coin, reused at different sizes, speeds and blurs, makes a whole moving backdrop out of one model.
- **Skeleton (from the file):** Spine 4.1.24 · 287 bones · 185 slots · 310 region, 45 mesh · animations: ambient-in (1.67 s), ambient-loop (13.33 s), ambient-out (0.67 s), coins-ambient-in (1.67 s), coins-ambient-loop (13.33 s), coins-ambient-out (0.67 s)
- **Measured:** mid-tone, vivid, warm, medium contrast, strong highlights · brightness 54% · saturation 66% · contrast 47% · warm 83% / cool 0% · brighter towards: bottom-left (11), bottom-right (8), left (2)
- **Palette (measured):** #93620a brown 44%, #fffefc light orange 18%, #ca944a orange 12%, #542f0c brown 11%, #e9c49a light orange 6%, #a4948c grey 2%

### Animated backdrop: smoke, rays and particles (background atlas, additive page)

`background1-0` · atlas · 16 parts · largest 1005×535 · sheet `sheets/background1-0.webp`

- **Role:** The light and atmosphere layers of the background, shipped as grey pictures on black to be added over the scene and tinted.
- **Subject:** Two smoke banks (left 1005x535, right 553x521), two round cloud puffs, two tall light rays, two spot flares with streaks, soft round glows, fields of small and large dots, a spark strip, and two plain squares named Confetti and Solid.
- **Style:** Stock-like light and smoke elements, photographic in look.
- **Rendering:** Greyscale, soft; smoke with real turbulence detail, flares with fine streaks.
- **Colour:** Measured saturation 0.0: greys #252525 47%, #a0a0a0 30%, #686868. All colour comes from tint in the rig; on screen the smoke is red and the particles pink and orange.
- **Lighting:** These are the lights: rays and spots from the top (TopSpot, TopGlow by name).
- **Ambience:** Stage haze and spotlights.
- **Materials:** Smoke, light, dust.
- **Variants:** Left and right smoke, inner and outer ray, two spots, two cloud puffs, two dot fields.
- **Motion:** Played by the background rig (drawn; see background): smoke, cloud puffs and particle fields fade and drift in the ambient loop. In the rig the Solid square is the plate behind the whole scene, drawn dark maroon, and the Confetti squares fall over it as small gold flecks (read from which parts are visible in the ambient loop and from the drawn frames).
- **Construction:** 16 parts on a JPEG page with no alpha: the black is dropped by additive blending. Splitting each atlas into an alpha page (WebP) and an additive page (JPEG) is this game's rule throughout.
- **Notes:** Keeping every glow grey and tinting it in the rig lets one smoke picture serve red in the base game and any other colour elsewhere.
- **Measured:** mid-tone, muted, neutral, medium contrast, hard-edged · brightness 36% · saturation 0% · contrast 36% · warm 0% / cool 0%
- **Palette (measured):** #252525 grey 47%, #a0a0a0 grey 30%, #686868 grey 19%, #e3e3e3 white 4%


## Reel board

The frame, the reel backing, dividers, win lines and what holds the symbols.

### Reel cabinet and jackpot panel (reels atlas, page 1)

`reels` · skeleton · 40 parts · largest 1221×836 · sheet `sheets/reels.webp`

- **Role:** The board itself: the gold cabinet front with three windows, the message bar under it, and the jackpot ladder across its top (MAX in a large plaque, MEGA, MAJOR, MINOR, MINI in a row).
- **Subject:** A heavy gold frame, 1221x836, with three tall windows separated by riveted pillars and a studded top rail; a black pill-shaped bar with a gold rim for messages; a round gold-rimmed black disc and a black value plaque for MAX; a loose red gem for MAX and four smaller gems in orange, magenta, green and blue, each with its tier word and a dark backing shape for the word; star glints.
- **Style:** 3D-look slot machine cabinet, rounded and chunky, closer to a jewellery box than to a real machine.
- **Rendering:** Smooth metal gradients with fine rivet and bead detail, hard silhouettes, no outlines.
- **Colour:** Warm 0.97: gold #f3cc45 23%, orange #cf8a2c 17%, brown shadow #844213 16%, black #1c130f 18% for the plaques.
- **Lighting:** Top-left key (6 of 8 lit parts): bright yellow upper faces, orange-brown lower faces, a light strip (max-bg-value-light) laid over the MAX plaque as a gloss.
- **Ambience:** A gold one-armed bandit turned into a treasure chest front.
- **Materials:** Polished yellow gold with rivets and beading, black lacquer plaques, cut gems.
- **Variants:** Tier gems and words by five colours; MAX is larger and sits alone above the row.
- **Motion:** Drawn from reels.skel (motion sheet): reels/static is the whole cabinet at rest; reels/spin (0.5 s), reel-1 to reel-3 and respin run lines of lit dots down the pillars; reels/win and win-gold run dotted light along the top and bottom rails; reel-highlight-1 to -3 light one window's frame with a sweep down it; collect (1.8 s) runs dots round all windows; idle-1-1 to idle-1-3 are single star glints and idle-2 (2 s) a gold light sweeping across the frame. Per jackpot tier: jp-idle (a glint on the gem), jp-highlight (the plaque's neon outline lights in the tier colour), jp-win (the gem flares and sparks over the lit plaque) and jp-fade. info-box-win-bronze, -silver and -gold light the message bar's rim (the gold one with a fan of rays), each with a short turbo version.
- **Construction:** 40 parts, 12 of them 1x1 placeholders that mark where the client puts values, the coin burst, the mini paytable and the reel strips; the rig has 729 bones and 757 slots. The frame is one picture with the windows cut out; the chrome reel band behind them (reels-back-1) is on the JPEG page and drawn in normal blend, the only opaque picture there.
- **Notes:** The jackpot ladder is part of the cabinet, always in view above the reels, so the five prizes frame every spin.
- **Skeleton (from the file):** Spine 4.1.24 · 729 bones · 757 slots · 1051 region, 3 clipping · animations: info-box/info-box-win-bronze (0.9 s), info-box/info-box-win-bronze-turbo (0.23 s), info-box/info-box-win-gold (0.9 s), info-box/info-box-win-gold-turbo (0.23 s), info-box/info-box-win-silver (0.9 s), info-box/info-box-win-silver-turbo (0.23 s), jackpot-panel/jp-fade-major (0 s), jackpot-panel/jp-fade-max (0 s), jackpot-panel/jp-fade-mega (0 s), jackpot-panel/jp-fade-mini (0 s), jackpot-panel/jp-fade-minor (0 s), jackpot-panel/jp-highlight-major (1.67 s), jackpot-panel/jp-highlight-max (1.67 s), jackpot-panel/jp-highlight-mega (1.67 s), jackpot-panel/jp-highlight-mini (1.67 s), jackpot-panel/jp-highlight-minor (1.67 s), jackpot-panel/jp-idle-major (2 s), jackpot-panel/jp-idle-max (2 s), jackpot-panel/jp-idle-mega (2 s), jackpot-panel/jp-idle-mini (2 s), jackpot-panel/jp-idle-minor (2 s), jackpot-panel/jp-win-major (1.5 s), jackpot-panel/jp-win-max (1.5 s), jackpot-panel/jp-win-mega (1.5 s), jackpot-panel/jp-win-mini (1.5 s), jackpot-panel/jp-win-minor (1.5 s), reels/collect (1.8 s), reels/idle-1-1 (3 s), reels/idle-1-2 (2.33 s), reels/idle-1-3 (3.47 s), reels/idle-2 (2 s), reels/reel-1 (1.17 s), reels/reel-2 (1 s), reels/reel-3 (1.17 s), reels/reel-highlight-1 (0.5 s), reels/reel-highlight-1-fade (0.23 s), reels/reel-highlight-2 (0.5 s), reels/reel-highlight-2-fade (0.23 s), reels/reel-highlight-3 (0.5 s), reels/reel-highlight-3-fade (0.23 s), reels/respin (2 s), reels/spin (0.5 s), reels/static (0 s), reels/win (1.17 s), reels/win-gold (0.53 s)
- **Measured:** mid-tone, vivid, warm, high contrast · brightness 48% · saturation 62% · contrast 68% · warm 97% / cool 2% · brighter towards: top-left (6), top (2)
- **Palette (measured):** #f3cc45 gold 23%, #1c130f black 18%, #cf8a2c orange 17%, #844213 brown 16%, #ac6f26 orange 7%, #41352b brown 5%

### Jackpot chest on top of the cabinet (reels-gold-pile atlas, page 1)

`reels-gold-pile` · skeleton · 20 parts · largest 609×235 · sheet `sheets/reels-gold-pile.webp`

- **Role:** The treasure chest that sits on the cabinet and collects diamonds; it opens for the jackpot round.
- **Subject:** A gold chest in parts: front and back of the body, a closed domed lid with scrollwork and studs, an open lid in back and front pieces, a slab of glowing gold for the inside and a heap of gold nuggets, two chains, a shield-shaped gold plate holding the iridescent diamond with its shadow, a gold crown, stacks of coins, a loose coin, and small red, green and iridescent gems.
- **Style:** 3D-look treasure prop, rounded and ornate.
- **Rendering:** Smooth gold gradients with embossed scrollwork on the lid; chains link by link; gems faceted.
- **Colour:** Warm 0.96 and bright (0.61): orange gold #ab6926 36%, yellow #f7e178 17%, #dea941, near-white gold #fcfaea 12% for the lit inside.
- **Lighting:** Top-left key on the outside; the inside is emissive (the gold slab is almost white), so the open chest lights itself.
- **Ambience:** The promise above the reels: a locked hoard.
- **Materials:** Embossed polished gold, iron-free gold chain, coins, gems.
- **Variants:** Lid closed and open; six loose gem pictures d-1 to d-6 (the measure's 'd x6'; the sheet shows a red, a green and an iridescent one), which are different stones, not an animation.
- **Motion:** Drawn from reels-gold-pile.skel (motion sheet). idle-1 to idle-7 are seven still states in which the coin stacks and the gems around the chest grow from step to step; collect-1 to -7 and transition-1 to -6 (0.53 s) flash a ring of gold light round the chest as a diamond comes in and step it up; idle-N-fx (10 s) add glints and a glow over the lid. win-1 to win-7 (1.5 to 2.5 s) flash the chest, open it and throw blue-white beams; win-idle holds the open chest between the beams. win-fake-1 to -7 heave the chest up and let it settle without opening: the tease the first reading inferred from the name is what the drawing shows. anticipation-in, -loop and -out are the blue beams alone.
- **Construction:** 20 parts. The chest is built front-to-back: back wall, gold fill, lid back, chains, front wall, lid front, diamond plate, so the lid can swing and things can rise from inside.
- **Notes:** The chest is a progress meter as well as a prize: seven fill states and a tease make the collection visible on every spin. The chained lid tells the rule without words: something has to break it open.
- **Skeleton (from the file):** Spine 4.1.24 · 215 bones · 169 slots · 256 region, 10 mesh, 4 path · animations: anticipation-in (0.33 s), anticipation-loop (3 s), anticipation-out (0.5 s), collect-1 (0.53 s), collect-2 (0.53 s), collect-3 (0.53 s), collect-4 (0.53 s), collect-5 (0.53 s), collect-6 (0.53 s), collect-7 (0.53 s), idle-1 (0 s), idle-1-fx (10 s), idle-2 (0 s), idle-2-fx (10 s), idle-3 (0 s), idle-3-fx (10 s), idle-4 (0 s), idle-4-fx (10 s), idle-5 (0 s), idle-5-fx (10 s), idle-6 (0 s), idle-6-fx (10 s), idle-7 (0 s), idle-7-fx (10 s), transition-1 (0.53 s), transition-2 (0.53 s), transition-3 (0.53 s), transition-4 (0.53 s), transition-5 (0.53 s), transition-6 (0.53 s), win-1 (2.5 s), win-2 (2.33 s), win-3 (2.17 s), win-4 (2 s), win-5 (1.83 s), win-6 (1.67 s), win-7 (1.5 s), win-fake-1 (2.07 s), win-fake-2 (1.9 s), win-fake-3 (1.73 s), win-fake-4 (1.57 s), win-fake-5 (1.4 s), win-fake-6 (0.93 s), win-fake-7 (0.77 s), win-idle-1 (10 s), win-idle-2 (10 s), win-idle-3 (10 s), win-idle-4 (10 s), win-idle-5 (10 s), win-idle-6 (10 s), win-idle-7 (10 s)
- **Measured:** mid-tone, vivid, warm, medium contrast, hard-edged, strong highlights · brightness 61% · saturation 62% · contrast 53% · warm 96% / cool 3% · brighter towards: top-left (8), top (2), left (2)
- **Palette (measured):** #ab6926 orange 36%, #f7e178 gold 17%, #dea941 orange 15%, #fcfaea light gold 12%, #652e14 brown 10%, #f9eeb8 light gold 2%


## Symbols

Every reel symbol: its still picture and its animated skeleton.

### Reel symbols, sharp and blurred (symbols atlas)

`symbols` · skeleton · 39 parts · largest 341×444 · sheet `sheets/symbols.webp`

- **Role:** The whole set the three reels show: wild, blazing seven, seven, triple, double and single bar, the 2x, 3x and 5x multiplier tags, the diamond overlay, the blank stop, and for the jackpot round the five jackpot gems and the collector. Each has a motion-blurred copy for the turning reel.
- **Subject:** Classic stepper icons: a gold WILD word on a red jewelled lozenge with flames, a red seven standing in fire, a plain red seven with a gold rim, blue glass BAR lozenges stacked one to three high between gold fleur-de-lis clips, chunky 2x, 3x, 5x numerals, an iridescent brilliant-cut diamond, a small gold four-point stud for the blank stop, five round gold medallions each holding a coloured gem under its tier word (MAX, MEGA, MAJOR, MINOR, MINI), and a crowned COLLECTOR badge over a white diamond.
- **Style:** Glossy casino-classic illustration with a 3D look: extruded letters and numerals with bevelled gold rims, faceted gems, cartoon flames with flat inner shapes.
- **Rendering:** Smooth gradient painting with hard clean silhouettes and no line outlines; the gems are faceted with crisp planes, the flames are flat-shaded in three or four tones. The blurred copies are the same pictures smeared vertically and shipped smaller (seven 207x241 sharp, 124x157 blurred).
- **Colour:** Measured vivid (saturation 0.66) and warm 69% against cool 25%. Gold and orange lead (#c9781e 20%, #f2b936 11%, #f6dc93), red for the sevens (#c71b11), and the bars carry the only large cool area (#415f9b, #aaccf1). Jackpot tiers are colour-coded: MAX red, MEGA orange, MAJOR magenta-purple, MINOR green, MINI blue; multipliers 2x blue, 3x green, 5x orange.
- **Lighting:** Lit from the top left by the measure (14 of 18 lit parts); every gold rim has a bright upper edge and an orange-brown lower edge. Gems have white specular facets; nothing here is emissive, the glows are on the separate effects page.
- **Ambience:** Old Vegas stepper machine dressed up in jewels: familiar, loud and rich rather than themed around a story.
- **Materials:** Polished yellow gold, red enamel or ruby glass on the sevens, blue faceted glass on the bars (a cut-gem pattern shows through the lozenge), cut gemstones, cartoon fire.
- **Variants:** Seven by two (plain, blazing); bar by three counts on one lozenge design; multiplier by three colours; jackpot medallion by five colours on one layout; every symbol by sharp and blurred. The collector exists only for the jackpot round (the rules page: diamond collectors only exist on reel 2 in the jackpot round).
- **Motion:** Drawn from symbols.skel (motion sheet): six still poses of 0 s, static, blured, highlighted (lighter), fade (darker), blured-highlighted and blured_fade, which the reel switches between, and one animation, win (1.5 s), in which the symbol swells and brightens twice and settles. The frame sequence the measure names (bar x3) is the three bar counts, not an animation; the land and win motion of the high symbols is in symbols-win.
- **Construction:** One 1024x2048 page of whole pictures, 39 parts, five of them 1x1 placeholders where the client places values, multipliers and trails. The rig (10 bones, 13 slots) has 32 named skins: each bar, seven, blazing seven and wild plain and with its 2x, 3x or 5x tag laid on top, the five jackpot medallions, the collector, the trigger diamond and the blank stop (the drawn frame shows them all). So any symbol carries a tag by a skin, not by a new picture.
- **Notes:** Blank stops are a designed picture (a gold stud), not an empty cell: a stepper shows positions between symbols and the game draws them. The blurred copies are painted assets, not a shader, which keeps the turning reel cheap.
- **Skeleton (from the file):** Spine 4.1.24 · 10 bones · 13 slots · 205 region · animations: blured (0 s), blured-highlighted (0 s), blured_fade (0 s), fade (0 s), highlighted (0 s), static (0 s), win (1.5 s)
- **Measured:** mid-tone, vivid, warm and cool mixed, high contrast, hard-edged · brightness 53% · saturation 66% · contrast 72% · warm 69% / cool 25% · brighter towards: top-left (14), top (2), bottom-left (2)
- **Palette (measured):** #c9781e orange 20%, #f2b936 orange 11%, #6e3311 brown 8%, #f6dc93 light orange 6%, #415f9b blue 6%, #f1f2ef white 5%

### Jackpot round symbols in parts (jackpot-symbols atlas, page 1)

`jackpot-symbols` · skeleton · 36 parts · largest 292×293 · sheet `sheets/jackpot-symbols.webp`

- **Role:** The jackpot medallions of the jackpot round and the triggering diamond, shipped as layers so they can be animated: ring, inner disc, gem, tier word, word glow.
- **Subject:** A thick gold ring around a black disc; five tinted inner discs (red, purple, orange, green, blue smoke at the rim) and a purple one for the trigger holding a ghosted diamond; six brilliant-cut gems (red, orange, magenta, green, blue and the iridescent trigger diamond); the five tier words in two versions; a white diamond silhouette; five tiny gems for splashes.
- **Style:** Same glossy 3D-look illustration as the reel symbols; the words are heavy extruded sans capitals with a gold lower edge.
- **Rendering:** Crisp faceted gems with flat planes and white edge highlights; soft airbrushed colour inside the discs; the words have a two-tone face (lighter top, darker bottom) and a hard extrusion.
- **Colour:** Measured warm 59%, cool 25%, saturation 0.62. White highlights #fbfafa 12% and gold #fde27c 12% lead, then black #14100e 10% for the discs; tier colours #e4170d red, #d46b0e orange, #1658d1 blue, #097c0f green.
- **Lighting:** Top-left key on gems and ring (8 of 14 lit parts); the ring has a second version with a yellow emissive rim (bg-glow) for the lit state.
- **Ambience:** Prize tokens: each tier is a jewel in a gold setting, colour first, word second.
- **Materials:** Cut gemstones, polished gold, black lacquer disc with coloured smoke.
- **Variants:** Five tiers by colour on identical geometry (gems are all 320x252), plus the trigger diamond. Each word comes plain and as a brighter 'glow' version with a blurred yellow backing shape.
- **Motion:** Drawn from jackpot-symbols.skel (motion sheet), seven animations per tier and the same in every colour: anticipate (1 s, the ring's rim lights yellow and the gem brightens), land (0.5 s, a flash on the rim), nudge-top and nudge-bot (0.73 s, the gem slides into the ring from above or below trailing a cone of its own colour and sparks), collect-left and collect-right (1.67 s, a star flash, the gem lifts off the ring to one side over a glitter disc, then bursts into a diamond-shaped ring of light and small gems that scatter) and win (1.5 s, the gem lifts out of the ring and pulses); jackpot-trigger-collect (1.07 s) bursts the trigger diamond into a ring of gems of all five colours.
- **Construction:** 36 parts on one page. A medallion is assembled from bg, bg-inside-<tier>, diamond-<tier>, <tier>-text and its glow, so one rig serves five tiers by swapping three pictures. diamond-stroke is a white mask shape used for flashes (inference).
- **Notes:** The reel-ready medallions in the symbols atlas are the same design flattened; this page is the animated build. Colour-coding five tiers on one geometry is the cheapest way to get five jackpots' worth of symbols.
- **Skeleton (from the file):** Spine 4.1.24 · 149 bones · 108 slots · 295 region, 27 mesh · animations: jackpot-major-anticipate (1 s), jackpot-major-collect-left (1.67 s), jackpot-major-collect-right (1.67 s), jackpot-major-land (0.5 s), jackpot-major-nudge-bot (0.73 s), jackpot-major-nudge-top (0.73 s), jackpot-major-win (1.5 s), jackpot-max-anticipate (1 s), jackpot-max-collect-left (1.67 s), jackpot-max-collect-right (1.67 s), jackpot-max-land (0.5 s), jackpot-max-nudge-bot (0.73 s), jackpot-max-nudge-top (0.73 s), jackpot-max-win (1.5 s), jackpot-mega-anticipate (1 s), jackpot-mega-collect-left (1.67 s), jackpot-mega-collect-right (1.67 s), jackpot-mega-land (0.5 s), jackpot-mega-nudge-bot (0.73 s), jackpot-mega-nudge-top (0.73 s), jackpot-mega-win (1.5 s), jackpot-mini-anticipate (1 s), jackpot-mini-collect-left (1.67 s), jackpot-mini-collect-right (1.67 s), jackpot-mini-land (0.5 s), jackpot-mini-nudge-bot (0.73 s), jackpot-mini-nudge-top (0.73 s), jackpot-mini-win (1.5 s), jackpot-minor-anticipate (1 s), jackpot-minor-collect-left (1.67 s), jackpot-minor-collect-right (1.67 s), jackpot-minor-land (0.5 s), jackpot-minor-nudge-bot (0.73 s), jackpot-minor-nudge-top (0.73 s), jackpot-minor-win (1.5 s), jackpot-trigger-collect (1.07 s)
- **Measured:** mid-tone, vivid, warm and cool mixed, medium contrast, strong highlights · brightness 50% · saturation 62% · contrast 60% · warm 59% / cool 25% · brighter towards: top-left (8), bottom-right (4), top (2)
- **Palette (measured):** #fbfafa light orange 12%, #fde27c gold 12%, #14100e black 10%, #d46b0e orange 9%, #2f2c21 brown 8%, #1658d1 blue 4%

### Symbols in parts for landing and win animation (symbols-win atlas, page 1)

`symbols-win` · skeleton · 16 parts · largest 260×223 · sheet `sheets/symbols-win.webp`

- **Role:** The layered builds of the paying symbols for their land and win animations.
- **Subject:** The wild split into a red jewelled lozenge (crystal), the gold WILD word and four flame pieces in front and behind; the seven as full symbol and bare numeral; an empty blue glass bar lozenge, a gold BAR word and two gold fleur-de-lis side clips; the three multiplier numerals; the diamond.
- **Style:** Identical to the reel symbols: these are the same paintings cut into layers.
- **Rendering:** Hard-edged, smooth gradients; the flames are flat cartoon shapes with a darker red back layer and a yellow front layer.
- **Colour:** Measured very warm (0.87) and vivid (saturation 0.81): reds #a01609 and #da2a12, gold #f6c314, orange #df6f11; the bar's light blue (#a4cef5) is the only cool note.
- **Lighting:** Top and top-left; the lozenge has small light bulbs around its rim, drawn unlit here (their lit dots are on the effects page).
- **Ambience:** Marquee signage: bulbs, flames and gold lettering.
- **Materials:** Ruby glass with a bulb-studded gold rim, polished gold lettering, blue cut glass, flat fire.
- **Variants:** One build per symbol family: wild, seven (the blazing seven reuses the seven numeral with flames), bar (one lozenge and one word, stacked by the rig for double and triple: inference from one BarBg and bones named Bar1 to Bar8 in the skeleton), multipliers, diamond.
- **Motion:** Drawn from symbols-win.skel (motion sheet). Land (0.5 s) for the blazing seven, the wild, the trigger diamond and the 2x, 3x and 5x tags: a quick swell with a bright rim. Win (1.47 s) for every paying symbol, the tags and the diamond: the symbol pulses, its outline glow and bulbs light, the seven's flames flare and embers rise. A folder named 'For Video Prev' holds three more lands of the blazing seven with 2x, 3x and 5x, made for a preview video by their name.
- **Construction:** 16 parts. The wild is five layers (fire back, crystal, word, fire front twice); the bar is three (lozenge, word, clips). Glows, bulbs and sweeps are additive pictures on the second page.
- **Notes:** Only the high symbols have a 'land' animation by name; the bars and plain seven only 'win'. That matches a stepper's quick stops: attention is saved for the pieces that matter.
- **Skeleton (from the file):** Spine 4.1.24 · 122 bones · 137 slots · 301 region, 5 mesh · animations: bar-1-win (1.47 s), bar-2-win (1.47 s), bar-3-win (1.47 s), blazing-seven-land (0.5 s), blazing-seven-win (1.47 s), jackpot-trigger-land (0.5 s), jackpot-trigger-win (1.47 s), multiplier-2x-land (0.5 s), multiplier-2x-win (1.47 s), multiplier-3x-land (0.5 s), multiplier-3x-win (1.47 s), multiplier-5x-land (0.5 s), multiplier-5x-win (1.47 s), seven-win (1.47 s), wild-land (0.5 s), wild-win (1.47 s), For Video Prev/seven-blazind-x2-land (0.5 s), For Video Prev/seven-blazind-x3-land (0.5 s), For Video Prev/seven-blazind-x5-land (0.5 s)
- **Measured:** mid-tone, vivid, warm, high contrast, hard-edged · brightness 51% · saturation 81% · contrast 62% · warm 87% / cool 12% · brighter towards: top-left (3), top (3), bottom-left (1)
- **Palette (measured):** #a01609 red 18%, #f6c314 gold 18%, #df6f11 orange 15%, #da2a12 red 13%, #fae058 gold 5%, #fceca9 light gold 4%

### Diamond (paytable picture)

`diamond` · atlas · 1 parts · largest 300×236 · sheet `sheets/diamond.webp`

- **Role:** The collectable diamond as shown on the rules page.
- **Subject:** A brilliant-cut diamond seen from the front, table up, point down.
- **Style:** Glossy faceted gem illustration.
- **Rendering:** Flat facet planes with sharp edges and a white rim line; no outline.
- **Colour:** Cool, the one cool hero piece of the game: measured cool 0.91; #f1f5fd 23%, blue #5081d7 18%, purple #9646c5, magenta #f082f9, cyan #ace0f8.
- **Lighting:** Bright from the top left with white facets; the lower pavilion is the darkest part (#142061).
- **Ambience:** The prize: cold and bright against a hot red and gold game.
- **Materials:** Iridescent cut crystal, blue to magenta.
- **Variants:** One picture; the same diamond is in the symbols atlas at 121x96.
- **Motion:** None in this file.
- **Construction:** A single 300x236 WebP loaded by the paytable page, not from an atlas.
- **Notes:** Making the collect symbol the only cool, multi-hue object means it reads at once over any symbol it overlays.
- **Measured:** mid-tone, saturated, cool, high contrast, hard-edged, strong highlights · brightness 62% · saturation 48% · contrast 81% · warm 5% / cool 91% · brighter towards: top-left (1)
- **Palette (measured):** #f1f5fd light blue 23%, #5081d7 blue 18%, #9646c5 purple 9%, #1e4497 blue 8%, #ace0f8 light cyan 7%, #f082f9 magenta 6%

### Five jackpots and the collector (paytable picture)

`jackpots` · atlas · 1 parts · largest 366×314 · sheet `sheets/jackpots.webp`

- **Role:** Rules-page illustration of the jackpot round's symbols.
- **Subject:** The five jackpot medallions arranged in an arc (MAX on top, MAJOR and MEGA beside it, MINI and MINOR below) around the crowned COLLECTOR badge with its white diamond.
- **Style:** Same glossy illustration; a composed group.
- **Rendering:** Hard-edged, smooth gradients, faceted gems.
- **Colour:** Warm 0.75: gold and orange #c77c23 22%, #e8b048, brown shadow #3b2815, with the collector's diamond in light blue #aec7e8.
- **Lighting:** Top-lit gold; bulbs around the collector badge drawn lit.
- **Ambience:** A prize ladder shown as a cluster of jewels.
- **Materials:** Gold, gems, a black enamel plaque with a gold word.
- **Variants:** One picture.
- **Motion:** None.
- **Construction:** A single 366x314 WebP for the paytable page.
- **Notes:** MAX sits on top and is red: the tier order is carried by position and by colour temperature (red and orange on top, green and blue at the bottom).
- **Measured:** mid-tone, vivid, warm, high contrast, hard-edged · brightness 52% · saturation 62% · contrast 79% · warm 75% / cool 18%
- **Palette (measured):** #c77c23 orange 22%, #3b2815 brown 11%, #e8b048 orange 9%, #f1daa0 light orange 7%, #f2f2ea light yellow 6%, #81471d brown 6%

### Multipliers 5x, 3x, 2x (paytable picture)

`multipliers` · atlas · 1 parts · largest 300×236 · sheet `sheets/multipliers.webp`

- **Role:** Rules-page illustration of the win multipliers.
- **Subject:** Three chunky italic numerals with an x: 5x on top, 2x and 3x below.
- **Style:** Extruded cartoon lettering.
- **Rendering:** Two-tone face with a bright top edge, thick orange extrusion, hard edges.
- **Colour:** Measured saturation 0.89, the most vivid unit: orange #e8610a 30% and #f4980f for 5x and for all three extrusions, green #05b459 for 3x, blue #0b9cf1 for 2x.
- **Lighting:** Top-lit; a light line along the upper edge of each face.
- **Ambience:** Arcade-bright, made to be read small on top of another symbol.
- **Materials:** Glossy plastic or enamel.
- **Variants:** Three values, colour-coded; all share the orange extrusion.
- **Motion:** None here.
- **Construction:** A single 300x236 WebP for the paytable page.
- **Notes:** The shared orange side makes a blue or green tag still belong to the gold game.
- **Measured:** mid-tone, vivid, warm, high contrast, hard-edged · brightness 51% · saturation 89% · contrast 63% · warm 71% / cool 22%
- **Palette (measured):** #e8610a orange 30%, #a4460c brown 14%, #f4980f orange 11%, #05b459 green 10%, #0b9cf1 blue 8%, #652405 brown 6%

### Seven (paytable picture)

`7` · atlas · 1 parts · largest 338×226 · sheet `sheets/7.webp`

- **Role:** The plain seven on the rules page.
- **Subject:** A red numeral 7 with a gold bevelled rim.
- **Style:** Classic slot numeral, extruded.
- **Rendering:** Smooth red face with soft mottling like cut glass, hard gold rim.
- **Colour:** All warm: red #ab151c 44%, #cb374d 16%, dark red #641705.
- **Lighting:** Lit from the left by the measure; lighter upper face.
- **Ambience:** Traditional.
- **Materials:** Ruby glass in a gold setting.
- **Variants:** One; the blazing seven adds fire.
- **Motion:** None.
- **Construction:** A single 338x226 WebP.
- **Notes:** The paytable pictures share one 338x226 canvas, so the rules page lays them out without per-picture rules.
- **Measured:** mid-tone, vivid, warm, high contrast, hard-edged · brightness 37% · saturation 79% · contrast 71% · warm 100% / cool 0% · brighter towards: left (1)
- **Palette (measured):** #ab151c red 44%, #cb374d red 16%, #641705 dark red 7%, #f1b9b6 light red 6%

### Single bar (paytable picture)

`bar` · atlas · 1 parts · largest 338×226 · sheet `sheets/bar.webp`

- **Role:** The lowest paying symbol on the rules page.
- **Subject:** A blue glass lozenge with a gold rim and a gold BAR word.
- **Style:** Classic slot bar, redrawn as a jewel.
- **Rendering:** Faceted pattern inside the lozenge, hard gold rim, extruded word.
- **Colour:** Half cool, half warm (0.49 against 0.51): blue #365c8b and #acd1f6, gold #d48e30 and #faeeaf.
- **Lighting:** Top-lit; a white band along the top of the lozenge.
- **Ambience:** Cool and calm beside the red sevens, which marks it as the low symbol.
- **Materials:** Blue cut glass, polished gold.
- **Variants:** Single, double (bar2), triple (bar3).
- **Motion:** None.
- **Construction:** A single 338x226 WebP.
- **Notes:** Value is carried by temperature: low symbols are blue, high symbols red and gold.
- **Measured:** mid-tone, saturated, warm and cool mixed, high contrast, hard-edged · brightness 58% · saturation 52% · contrast 69% · warm 51% / cool 49%
- **Palette (measured):** #365c8b blue 19%, #acd1f6 light blue 19%, #81461c brown 12%, #d48e30 orange 10%, #749ac4 blue 10%, #eecf7b orange 9%

### Double bar (paytable picture)

`bar2` · atlas · 1 parts · largest 338×226 · sheet `sheets/bar2.webp`

- **Role:** The middle bar on the rules page.
- **Subject:** Two blue glass BAR lozenges stacked, held by gold fleur-de-lis clips on both sides.
- **Style:** As the single bar.
- **Rendering:** As the single bar; the clips are small sculpted gold ornaments.
- **Colour:** Blue #325886, #b6d8f8, #789fcb with gold #ce9d4e and #f9e8a8.
- **Lighting:** Top-lit.
- **Ambience:** As the single bar.
- **Materials:** Blue cut glass, gold.
- **Variants:** One of three counts.
- **Motion:** None.
- **Construction:** A single 338x226 WebP.
- **Notes:** The clips appear only on the double and triple: they explain why the bars hold together and widen the silhouette.
- **Measured:** mid-tone, saturated, warm and cool mixed, high contrast, hard-edged · brightness 59% · saturation 49% · contrast 65% · warm 50% / cool 50%
- **Palette (measured):** #b6d8f8 light blue 19%, #ce9d4e orange 15%, #325886 blue 15%, #789fcb blue 13%, #844f21 brown 12%, #f9e8a8 light gold 8%

### Triple bar (paytable picture)

`bar3` · atlas · 1 parts · largest 338×226 · sheet `sheets/bar3.webp`

- **Role:** The highest bar on the rules page.
- **Subject:** Three stacked blue glass BAR lozenges with gold fleur-de-lis clips.
- **Style:** As the single bar.
- **Rendering:** As the single bar.
- **Colour:** Blue #365d8a, #b9dbfb, #82a8d4 with gold #c99a53 and #eccb79.
- **Lighting:** Top-lit.
- **Ambience:** As the single bar.
- **Materials:** Blue cut glass, gold.
- **Variants:** One of three counts.
- **Motion:** None.
- **Construction:** A single 338x226 WebP.
- **Notes:** The three bars differ by count alone, which is how the mixed-bar pay (any bars) stays readable.
- **Measured:** mid-tone, saturated, warm and cool mixed, high contrast, hard-edged · brightness 59% · saturation 49% · contrast 65% · warm 47% / cool 53%
- **Palette (measured):** #365d8a blue 18%, #b9dbfb light blue 17%, #82a8d4 blue 13%, #c99a53 orange 12%, #854e22 brown 11%, #eccb79 orange 8%

### Blazing seven (paytable picture)

`blazing_7` · atlas · 1 parts · largest 338×226 · sheet `sheets/blazing_7.webp`

- **Role:** The second-highest paying symbol on the rules page.
- **Subject:** The red seven standing in yellow and orange flames, with one loose flame at its upper right.
- **Style:** Classic numeral with cartoon fire.
- **Rendering:** Flat-shaded flames in yellow, orange and a red back layer; the numeral as the plain seven.
- **Colour:** Warm only (measured warm 1.0, saturation 0.83): fire gold #f9cb14 25% and orange #ee8611 15%, numeral red #ce1718 24% with dark red #7f120a.
- **Lighting:** The fire is drawn as its own light: lighter at the base.
- **Ambience:** Hot, the 'boom' of the title.
- **Materials:** Ruby glass, gold, flat fire.
- **Variants:** The seven's upgraded version.
- **Motion:** None here; see symbols-win for blazing-seven-land and -win.
- **Construction:** A single 338x226 WebP.
- **Notes:** An upgrade is made by adding one element (fire) to an existing symbol, not by drawing a new one.
- **Measured:** mid-tone, vivid, warm, high contrast, hard-edged · brightness 53% · saturation 83% · contrast 73% · warm 100% / cool 0% · brighter towards: bottom (1)
- **Palette (measured):** #f9cb14 gold 25%, #ce1718 red 24%, #ee8611 orange 15%, #d24144 red 7%, #7f120a dark red 6%, #f6d659 gold 6%

### Wild (paytable picture)

`wild` · atlas · 1 parts · largest 338×226 · sheet `sheets/wild.webp`

- **Role:** The top symbol on the rules page.
- **Subject:** A gold WILD word across a red jewelled lozenge with a bulb-studded gold rim, flames licking out on both sides.
- **Style:** Marquee sign as a symbol.
- **Rendering:** Extruded gold letters with vertical highlight bands, flat flames, small round bulbs.
- **Colour:** Warm only and bright (brightness 0.64): orange-gold #f0ae15 45%, yellow #fadf4a 16%, light gold #fdf0a5, with the lozenge's red #c2310a and #912304.
- **Lighting:** Top-lit gold; the bulbs are lit.
- **Ambience:** The loudest piece on the reels.
- **Materials:** Polished gold, ruby glass, bulbs, fire.
- **Variants:** One; the rules give it 2x, 3x and 5x versions by overlaying a multiplier tag.
- **Motion:** None here; wild-land is named in symbols-win.skel.
- **Construction:** A single 338x226 WebP.
- **Notes:** It combines every motif of the game in one symbol: gold lettering, red jewel, bulbs and fire.
- **Measured:** bright, vivid, warm, high contrast, hard-edged, strong highlights · brightness 64% · saturation 82% · contrast 76% · warm 100% / cool 0%
- **Palette (measured):** #f0ae15 orange 45%, #fadf4a gold 16%, #c2310a red 10%, #912304 dark red 9%, #fdf0a5 light gold 9%


## Logo and title

The game's own wordmark.

### Atlantic Digital wordmark

`at_logo` · atlas · 1 parts · largest 302×80 · sheet `sheets/at_logo.webp`

- **Role:** The studio's mark on the rules page.
- **Subject:** ATLANTIC in thin white capitals, the A without crossbars, over a widely spaced DIGITAL.
- **Style:** Flat corporate wordmark.
- **Rendering:** Flat white, anti-aliased.
- **Colour:** White #fbfbfb 95%.
- **Lighting:** None.
- **Ambience:** Neutral.
- **Materials:** None.
- **Variants:** One.
- **Motion:** Still.
- **Construction:** A single 302x80 WebP.
- **Notes:** Not game art; listed for completeness.
- **Measured:** bright, muted, neutral, low contrast, strong highlights · brightness 97% · saturation 0% · contrast 9% · warm 0% / cool 0%
- **Palette (measured):** #fbfbfb white 95%, #cdcdcd grey 4%

### Game logo, wide version (paytable picture)

`logo` · atlas · 1 parts · largest 750×308 · sheet `sheets/logo.webp`

- **Role:** The title as the rules page and the intro show it.
- **Subject:** JEWEL BOOM in gold capitals on a red plaque with a bulb-studded gold rim and flames at both ends, three gold X on top in front of three iridescent diamonds, and a red shield below reading STEPPER SERIES with a trademark sign.
- **Style:** Marquee sign logo: extruded lettering, bulbs, fire.
- **Rendering:** Hard-edged, smooth gradients, vertical highlight bands across the letters; flames flat-shaded.
- **Colour:** Warm 0.94: gold #e7b92a 34%, dark red #5d160c 20%, orange #c26c1e, yellow #fdf33a, with the diamonds' pale purple #ede7f3 the only cool note.
- **Lighting:** Top-lit letters; lit bulbs along the rim.
- **Ambience:** Vegas sign.
- **Materials:** Polished gold, red enamel, bulbs, cut diamonds, fire.
- **Variants:** This wide one (750x308) and a stacked one in game_elements (283x360) for the corner of the base game.
- **Motion:** Still.
- **Construction:** A single flat WebP.
- **Notes:** 'Stepper Series' is a sub-brand shield that can be kept across games while the plaque above changes (inference from its separate shape).
- **Measured:** mid-tone, vivid, warm, high contrast, hard-edged · brightness 52% · saturation 74% · contrast 80% · warm 94% / cool 5% · brighter towards: top (1)
- **Palette (measured):** #e7b92a gold 34%, #5d160c dark red 20%, #c26c1e orange 10%, #923615 brown 8%, #f3da79 gold 4%, #fdf33a gold 4%


## Win celebrations and banners

Big-win tiers, feature intro and outro banners, prize bursts.

### Jackpot round dressing, corner logo and coin sequences (game_elements atlas)

`game_elements` · atlas · 54 parts · largest 940×590 · sheet `sheets/game_elements.webp`

- **Role:** A mixed page: the JACKPOT title of the jackpot round, large gems for it, the stacked corner logo and the portrait logo, the settings backplate, message boxes, small pay hints, and the falling and bursting coin sequences of win celebrations.
- **Subject:** A gold arched JACKPOT word, plain and with a small crown on the J (jackpot_title_max); five large glossy gems (magenta, red, orange, blue, green) and a small white-blue trigger gem; four big iridescent diamonds at tumbling angles (gem-tex-1 to -4; the sheet shows three); the stacked JEWEL BOOM XXX STEPPER SERIES logo; a dark red panel in a bulb-studded gold frame; black and green pill boxes; rows of three wilds, three blazing sevens and wild plus seven; a red round close button with a gold cross; a gold coin in 15 fall frames and a silver coin in 16 burst frames.
- **Style:** The game's glossy 3D-look illustration; the big gems are smoother and more saturated than the reel gems, like blown glass.
- **Rendering:** Hard silhouettes, smooth gradients; the tumbling diamonds are 3D renders with refraction; coin frames are 3D renders.
- **Colour:** Warm 0.83, saturation 0.79: dark red #5a0702 27% (the backplate), orange gold #e7961d 18%, #b85713, yellow #fada3b.
- **Lighting:** Mixed, as the measure shows (top-left, bottom-left and bottom-right about equally): the coin frames turn through the light. Gold words are top-lit.
- **Ambience:** Show time: the jackpot round's own signage.
- **Materials:** Gold lettering, glass gems, cut diamonds, gold and silver coins, red velvet-dark panel.
- **Variants:** Jackpot title plain and MAX (crowned); logo stacked (283x360) and portrait-wide (675x270); message box idle, over and pick (black, green, green); gems by five tiers.
- **Motion:** Three frame sequences by the measure: coin-fall x15 (a gold coin turning as it falls), coin-burst x16 (a silver coin spinning), and gem-tex x4, which is four different diamond renders rather than one animation.
- **Construction:** 54 parts in a TexturePacker atlas, loaded in the init phase for desktop; the manifest lists a separate game_elements-mobile for phones. Coins here are flip-books, unlike the Spine-driven pieces elsewhere.
- **Notes:** Sorted under celebrations because most of its area serves the jackpot round and win coins; the two logos on it belong to the logo component. The silver coin is the only silver object in the game (it reads as a tinted or secondary burst: inference).
- **Measured:** mid-tone, vivid, warm, high contrast, hard-edged · brightness 40% · saturation 78% · contrast 66% · warm 83% / cool 11% · brighter towards: top-left (10), bottom-left (10), bottom-right (9)
- **Palette (measured):** #5a0702 dark red 27%, #e7961d orange 18%, #b85713 orange 11%, #1e0703 black 6%, #fada3b gold 4%, #f8f6f3 light orange 4%

### Win banner glows and bursts (win-messages atlas, additive page)

`win-messages-1` · atlas · 45 parts · largest 353×917 · sheet `sheets/win-messages-1.webp`

- **Role:** The light behind and around the win banners and jackpot words.
- **Subject:** Coloured soft blobs for each jackpot tier (MAX red, MEGA orange, MAJOR purple, MINI blue, MINOR green); per win tier a wide ellipse glow, left, right and middle bokeh clusters and a thin horizontal line flare in the tier's colour; blurred radial copies of the HUGE, MEGA and DIAMOND titles; a tall blue light ray; white star bursts, a shock ring, a four-point star, a coin glow; a plain white square and a white-to-black gradient band; five 1x1 placeholders.
- **Style:** Photographic-look light elements: bokeh, flares, rays.
- **Rendering:** Soft, on black, no alpha.
- **Colour:** Mixed by design (cool 0.48, warm 0.35): red #d31a06, blue #0e2794, green #0e9411, purple #9b08d3 and #56076e on black #0f0d0e.
- **Lighting:** All emissive.
- **Ambience:** Stage lights in the win's colour.
- **Materials:** Light only.
- **Variants:** One glow set per win tier and per jackpot tier, same shapes, different colour.
- **Motion:** Played by the win-messages rig (drawn; see win-messages): the tier's ellipse glow and bokeh breathe under the banner, the line flare runs along the title, and the white square is the full-screen flash of every intro and outro.
- **Construction:** 45 parts on a JPEG page, added over the banner. Unlike the grey background lights, these are pre-coloured per tier.
- **Notes:** Zoom-blurred copies of the title itself (the '_radial' pictures) are a cheap way to make a word flash: the blur is baked, the rig only scales and fades it (inference).
- **Measured:** mid-tone, vivid, warm and cool mixed, medium contrast, hard-edged · brightness 29% · saturation 74% · contrast 36% · warm 35% / cool 48% · brighter towards: top (2)
- **Palette (measured):** #0f0d0e black 17%, #d31a06 red 9%, #3e3d47 grey 9%, #0e2794 blue 8%, #0e9411 green 6%, #56076e dark purple 5%

### Win tier banners and jackpot win words (win-messages atlas, page 1)

`win-messages` · skeleton · 26 parts · largest 843×532 · sheet `sheets/win-messages.webp`

- **Role:** The celebration that names a win: BIG WIN, HUGE WIN, MEGA WIN, DIAMOND WIN, and the tier word for a jackpot win, with coin heaps and a frame.
- **Subject:** Four win titles in heavy italic capitals (BIG WIN blue and gold, HUGE WIN green and gold, MEGA WIN orange and gold, DIAMOND WIN in a pink-to-cyan gradient over gold); four heaps of gold coins growing in size from BIG to DIAMOND; a shield-shaped frame in red-gold neon, in two brightness versions; the five jackpot words large; a gold crown; four iridescent diamond renders (the sheet shows three).
- **Style:** Extruded glossy lettering and 3D-rendered coin heaps.
- **Rendering:** Letters with a two-tone face and a gold extrusion; coin heaps rendered coin by coin with highlights; the frame is a soft glowing tube.
- **Colour:** Warm 0.83: coin browns and golds #a4551d 23%, #dc8b26 14%, #f4c760 12%, black #030000 15% inside the frame; title colours follow the tier ladder (blue, green, orange) and the diamond's pink-cyan.
- **Lighting:** Top-lit (7 of 12 lit parts from the top); the frame is emissive.
- **Ambience:** Jackpot hall fanfare: bigger pile, hotter colour, at each step.
- **Materials:** Gold coins, enamel lettering, neon tube, cut diamonds.
- **Variants:** Four win tiers with matching coin heaps (512x291 for BIG up to 843x532 for DIAMOND); five jackpot words; frame in two states.
- **Motion:** Drawn from win-messages.skel (motion sheet), 41 animations. Five win levels: level_0 is a blue glow with particles and no title (a win below BIG), level_1 BIG WIN on blue, level_2 HUGE WIN on green, level_3 MEGA WIN on red, level_4 DIAMOND WIN on magenta; each has an intro (0.5 s: a white flash that fills the screen and shrinks to the banner), a loop (3 s: the glow breathes, bokeh drifts and sparkles over the coin heap) and an outro (0.5 s: a flash and the banner gone). Five jackpot levels the same way, longer (intro 1.67 s, loop 6.67 s): MINI and MINOR as a glowing word, MAJOR, MEGA and MAX inside the neon shield frame. rays_intro, rays_loop and rays_outro are two pairs of blue spotlights. Seven more (level_1 to 4_fullAmount, landscape, portrait, noBigWin) draw nothing once the amount placeholder is left out.
- **Construction:** 26 parts, six of them 1x1 placeholders for the amount, the jackpot amount, the jackpot title, a button and two particle emitters; the rig has 85 bones and 79 slots. Title, coin heap and glows are separate, so one rig plays all tiers by swapping pictures.
- **Notes:** The win titles reuse the tier colours of the multipliers and jackpots (blue low, green, then hotter), so colour means rank everywhere in the game; the shield frame is kept for the three top jackpots.
- **Skeleton (from the file):** Spine 4.1.24 · 85 bones · 79 slots · 139 region · animations: jackpot_level_0_intro (1.67 s), jackpot_level_0_loop (6.67 s), jackpot_level_0_outro (0.67 s), jackpot_level_1_intro (1.67 s), jackpot_level_1_loop (6.67 s), jackpot_level_1_outro (0.67 s), jackpot_level_2_intro (1.67 s), jackpot_level_2_loop (6.67 s), jackpot_level_2_outro (0.67 s), jackpot_level_3_intro (1.67 s), jackpot_level_3_loop (6.67 s), jackpot_level_3_outro (0.67 s), jackpot_level_4_intro (1.67 s), jackpot_level_4_loop (6.67 s), jackpot_level_4_outro (0.67 s), landscape (0 s), level_0_intro (0.5 s), level_0_loop (3 s), level_0_outro (0.5 s), level_1_fullAmount (1.33 s), level_1_intro (0.53 s), level_1_intro_2 (0.53 s), level_1_loop (3 s), level_1_outro (0.5 s), level_2_fullAmount (1.33 s), level_2_intro (0.5 s), level_2_loop (3 s), level_2_outro (0.5 s), level_3_fullAmount (1.33 s), level_3_intro (0.5 s), level_3_loop (3 s), level_3_outro (0.5 s), level_4_fullAmount (1.33 s), level_4_intro (0.5 s), level_4_loop (3.03 s), level_4_outro (0.5 s), noBigWin (0 s), portrait (0 s), rays_intro (1.07 s), rays_loop (6.67 s), rays_outro (0.47 s)
- **Measured:** mid-tone, vivid, warm, high contrast · brightness 40% · saturation 68% · contrast 65% · warm 82% / cool 13% · brighter towards: top (7), top-right (4), top-left (1)
- **Palette (measured):** #a4551d brown 23%, #030000 black 15%, #dc8b26 orange 14%, #f4c760 orange 12%, #6a1a08 dark red 6%, #14730c dark green 3%

### Jackpot pop-up back and lights (pop-ups atlas, additive page)

`pop-ups-1` · atlas · 16 parts · largest 631×436 · sheet `sheets/pop-ups-1.webp`

- **Role:** The pop-up's dark red back, its neon outline and its flares.
- **Subject:** A dark red gradient panel, a double yellow neon rounded rectangle, a gold many-point flare, white stars, a pink lens flare, a four-point sparkle, a warm glow dot.
- **Style:** Light elements.
- **Rendering:** Soft glows on black; the neon is a clean double line with bloom.
- **Colour:** Black #1d1007 37% and dark red #530702 17% with yellow-brown #987d17 from the neon and flare.
- **Lighting:** Emissive.
- **Ambience:** Neon sign at night.
- **Materials:** Neon tube, light.
- **Variants:** One of each.
- **Motion:** Played by the pop-ups rig (drawn): the back and neon line make the card, the flares and stars ring it in jackpot-in and jackpot-loop.
- **Construction:** 16 parts on a JPEG page, seven of them 1x1 text and button placeholders.
- **Notes:** The same dark red as the settings backplate and intro cards: one panel colour for every overlay.
- **Measured:** mid-tone, vivid, warm, medium contrast, hard-edged · brightness 29% · saturation 62% · contrast 52% · warm 79% / cool 0%
- **Palette (measured):** #1d1007 black 37%, #530702 dark red 17%, #5f5547 brown 13%, #987d17 brown 7%, #d3d0c9 grey 5%, #9a9594 grey 5%

### Jackpot pop-up frame and banner pieces (pop-ups atlas, page 1)

`pop-ups` · skeleton · 11 parts · largest 1046×657 · sheet `sheets/pop-ups.webp`

- **Role:** The panel that announces the jackpot round and its result, and the row of jackpot medallions shown on it.
- **Subject:** A large rounded gold frame with bulbs all round (1046x657), the crowned COLLECTOR badge, the five jackpot medallions at 165x150, a gold crown, a warm glow dot and a spark.
- **Style:** Marquee frame; same medallions as the reels.
- **Rendering:** Hard-edged gold with painted bulb glows.
- **Colour:** Warm 0.89: orange gold #b3621c 44%, #f0be5e 13%, #da932d 11%, brown #6d2f11.
- **Lighting:** Top-left on the frame; bulbs lit.
- **Ambience:** A lit theatre board.
- **Materials:** Gold, bulbs, gems.
- **Variants:** One frame; five medallions.
- **Motion:** Drawn from pop-ups.skel (motion sheet): jackpot-in (0.8 s) bursts a gold star and grows the dark red card in its bulb frame out of it; jackpot-loop (2.37 s) holds the card with gold rays and glints round the frame; jackpot-out (0.93 s) flashes and drops it. jp-banner-in (0.33 s) and jp-banner-loop (4.67 s) show the crowned COLLECTOR between two matching medallions and step through the tiers, MINI, MINOR, MAJOR, MEGA, MAX. The about 140 numbered light and light-glow slots are the frame's bulbs (inference from the count and names).
- **Construction:** 11 parts, one of them a 1x1 placeholder for the jackpot title; the rig has 355 bones and 356 slots. The card's dark red back and neon line are on the JPEG page. Texts are live (placeholders text-1, text-2, congratulations, max, wip on the second page).
- **Notes:** The bulbs are individually rigged rather than painted lit, which is what gives a marquee its running-light motion.
- **Skeleton (from the file):** Spine 4.1.24 · 355 bones · 356 slots · 356 region · animations: jackpot-in (0.8 s), jackpot-loop (2.37 s), jackpot-out (0.93 s), jp-banner-in (0.33 s), jp-banner-loop (4.67 s)
- **Measured:** mid-tone, vivid, warm, high contrast, hard-edged · brightness 50% · saturation 74% · contrast 65% · warm 89% / cool 8% · brighter towards: top-left (6), top (1)
- **Palette (measured):** #b3621c orange 44%, #f0be5e orange 13%, #da932d orange 11%, #6d2f11 brown 8%, #f7f5e9 light yellow 4%, #9f8056 orange 3%


## Effects

Frame sequences, glows, particles and transitions.

### Cabinet lights, highlights and sweeps (reels atlas, additive page)

`reels-1` · atlas · 131 parts · largest 614×277 · sheet `sheets/reels-1.webp`

- **Role:** Everything that lights the cabinet: the chrome reel band, neon outlines of the plaques per tier, gem highlights, sweeps over the tier words, the message bar's glow, rays and particle strips, and the reel frame trails.
- **Subject:** A vertical chrome gradient band (reels-back-1, 304x430: the reel's own surface, dark at top and bottom and white in the middle); pill-shaped neon outlines in red, blue, magenta, orange, green, gold and silver; glowing copies of each tier gem; four-point star glows per tier; metallic sweep pictures of the words MAX, MAJOR, MEGA, MINOR, MINI in three steps each; a fan of yellow rays; dotted yellow U-shaped trails around a reel window in 16 frames; thin neon lines in 13 frames; particle strips in 41 frames; chrome frame pieces with rivets.
- **Style:** Neon and chrome light elements.
- **Rendering:** On black, soft bloom with hard cores; the word sweeps are chrome renders of the letters.
- **Colour:** Black #19130b 28% with browns and golds #6f4707, #a27819, #efda6b and chrome greys #b5b5b3, #767573; tier neons as accents.
- **Lighting:** Emissive; the reel band is a baked cylinder highlight.
- **Ambience:** A machine whose trim is all lamps.
- **Materials:** Chrome, neon, light.
- **Variants:** Every highlight by five tiers; message bar glow in gold, silver (and bronze by the animation names).
- **Motion:** Frame sequences by the measure: reel-trail x16 (a dotted light running round a reel window), neon x13, info-box-trail x13, info-box-particles x41, three-step sweeps per tier word, diamond-sweep in four frames. Played by the reels rig (drawn; see reels): the dotted lights on the pillars and rails during spin and win, the tier neons in jp-highlight, the gem highlights in jp-win, and the bronze, silver and gold glows of the message bar.
- **Construction:** 131 parts on a JPEG page, the largest unit. The reel strip's silver look is one small gradient stretched behind the symbols, not a painted reel.
- **Notes:** The chrome reel band is what makes the game read as a mechanical stepper: a single 304x430 gradient gives the curved-drum illusion. The message bar has three win ranks (bronze, silver, gold) for small wins before any banner appears.
- **Measured:** mid-tone, saturated, warm and cool mixed, medium contrast, hard-edged · brightness 37% · saturation 58% · contrast 50% · warm 67% / cool 5% · brighter towards: top (1)
- **Palette (measured):** #19130b black 28%, #473626 brown 14%, #6f4707 brown 11%, #a27819 brown 10%, #efda6b gold 8%, #c7a638 gold 6%

### Jackpot symbol lights (jackpot-symbols atlas, additive page)

`jackpot-symbols-1` · atlas · 33 parts · largest 354×354 · sheet `sheets/jackpot-symbols-1.webp`

- **Role:** The lights of the jackpot round's symbols: collect burst, nudge shines, tier star glows, rays behind MAX and MEGA.
- **Subject:** A white star burst and rainbow ray burst for collecting; a smoke ring in the diamond's outline; particle dots; for each tier a cone of light above and a dome of light below the gem (nudge-shine top and bot) in blue, purple, red, gold and green; a red-white swirl (max-back-rays) and an orange ring of rays (mega-rays); tier-coloured four-point star glows; a shock ring; facet sweeps of the diamond in five frames.
- **Style:** Light elements, several of them shaped to the gem.
- **Rendering:** Soft on black; the swirl is a hard-edged spiral, the only graphic shape here.
- **Colour:** Greys and white lead (#131410 23%, #3d393c, #969694) with tier colours as accents: blue #24588c, green #105a13.
- **Lighting:** Emissive.
- **Ambience:** Spotlights on a jewel.
- **Materials:** Light, smoke.
- **Variants:** Top and bottom shine by five tiers; star glow by five tiers plus white; back rays only for MAX and MEGA, the two highest.
- **Motion:** diamond-sweep-1 and -2 are five-frame facet glints. In the drawn jackpot-symbols rig the nudge shines are the cones of tier-coloured light that trail a gem as it slides in from above or below (nudge-top, nudge-bot), and the collect star, rays and smoke ring make the collect burst.
- **Construction:** 33 parts on a JPEG page.
- **Notes:** Only the top two tiers get their own back rays: the extra effect is spent where the prize is biggest.
- **Measured:** mid-tone, saturated, warm and cool mixed, medium contrast, hard-edged · brightness 39% · saturation 48% · contrast 48% · warm 36% / cool 22%
- **Palette (measured):** #131410 black 23%, #3d393c grey 14%, #969694 grey 9%, #f5eff0 light red 6%, #d8cccd light red 4%, #24588c blue 4%

### Symbol win glows (symbols-win atlas, additive page)

`symbols-win-1` · atlas · 63 parts · largest 337×335 · sheet `sheets/symbols-win-1.webp`

- **Role:** The lights of the symbols' land and win animations.
- **Subject:** Glow outlines shaped to each symbol (fire back and front, the letters W, I, L, D one by one, the bar's outline, the fleur-de-lis clip, the 2x, 3x, 5x numerals in blue, green and orange, a purple diamond outline), rings of bulb dots for the wild's rim, a 22-frame burning seven (7Glow), a 22-frame blue shimmer sweep for the bar, diamond facet sweeps, a star glow.
- **Style:** Neon outline glows and one fire sequence.
- **Rendering:** Soft bloom around a hard bright core, on black.
- **Colour:** Warm 0.71: orange-yellow #f8c033 18%, #fbed75, on black #180e09, with blue #5173d4 for the bar sweep and cyan, green and purple for the multiplier and diamond outlines.
- **Lighting:** Emissive.
- **Ambience:** Each symbol lights up like its own neon sign when it wins.
- **Materials:** Neon, fire, glints.
- **Variants:** One glow per symbol shape; the WILD letters are separate so they can light in turn (inference).
- **Motion:** Two real frame sequences by the measure: 7Glow x22 (fire running over the seven) and Sweep x22 (a shimmer across the bar); diamond-sweep in three facets. The rest is moved by the symbols-win rig (drawn): the outline glows and bulb rings light in its win animations.
- **Construction:** 63 parts on a JPEG page. Outline glows are drawn per symbol rather than made by a filter, so they follow the letter shapes exactly.
- **Notes:** Fire on the seven is a 22-frame flip-book inside a Spine animation: frame art where the motion is organic, rig motion elsewhere.
- **Measured:** mid-tone, vivid, warm, medium contrast, hard-edged · brightness 45% · saturation 70% · contrast 41% · warm 71% / cool 17%
- **Palette (measured):** #f8c033 orange 18%, #180e09 black 16%, #57260b brown 10%, #fbf8ef light gold 5%, #57555a grey 5%, #5173d4 blue 4%

### Chest lights and bursts, first additive page (reels-gold-pile atlas)

`reels-gold-pile-1-0` · atlas · 53 parts · largest 338×937 · sheet `sheets/reels-gold-pile-1-0.webp`

- **Role:** Lights for the chest: a tall beam, gold glitter, sparkle trails, explosion flashes and glow passes over the chest's lid.
- **Subject:** A tall blue-white light beam (338x937), a crossing sparkle trail in 15 frames (splash3), a rainbow-speckled gold glow strip, a gold shine fan, a four-point gold sparkle, a ring, bokeh discs, cartoon explosion shards in orange and yellow (expl), glitter dot strips in 19 frames, and partial pictures of the chest lid's relief lit from one side (chest-glow).
- **Style:** Light elements, plus hand-drawn cartoon explosion shapes.
- **Rendering:** Soft glows on black; the explosion is flat-shaded hard shapes; the chest-glow pieces are renders of the lid's relief in gold-grey.
- **Colour:** Warm 0.85: black #17120a 21%, gold-browns #a58957 18%, #463822, light gold #f4e5a3 and #fcfce7; the beam is the one blue thing.
- **Lighting:** Emissive.
- **Ambience:** The hoard glinting and, when it opens, bursting.
- **Materials:** Light, glitter, fire.
- **Variants:** Chest-glow passes by region (4-3, 4-4, 5-2, 5-3, 5-4).
- **Motion:** Frame sequences by the measure: splash3 x15, gold-glitter x19, expl x4, chest-glow-5 x3. In the drawn chest rig the tall blue-white ray makes the beams of the anticipation and win states, and the glow passes and glitter light the lid in the idle-N-fx loops.
- **Construction:** 53 parts on a JPEG page; the atlas has two additive pages because of the long sequences.
- **Notes:** The chest-glow pictures are light passes rendered from the chest model: a moving gleam across the embossed lid without re-rendering the lid.
- **Measured:** mid-tone, saturated, warm, medium contrast, hard-edged, strong highlights · brightness 46% · saturation 46% · contrast 56% · warm 85% / cool 8%
- **Palette (measured):** #17120a black 21%, #a58957 orange 18%, #463822 brown 15%, #5d5347 brown 11%, #f4e5a3 light gold 9%, #fcfce7 light gold 8%

### Chest lights and bursts, second additive page (reels-gold-pile atlas)

`reels-gold-pile-1-1` · atlas · 46 parts · largest 493×362 · sheet `sheets/reels-gold-pile-1-1.webp`

- **Role:** The rest of the chest's sequences.
- **Subject:** The later frames of the sparkle trail and glitter, a large yellow star burst (Shine-1), explosion shards and embers in 10 frames, dot fields, bokeh discs, a blurred glowing copy of the whole chest (body_glow), and three more lid light passes.
- **Style:** As the first page.
- **Rendering:** As the first page.
- **Colour:** Warm 0.99 and dark: black #130f08 41%, browns #443723, #73613f, light gold #f6efa9.
- **Lighting:** Emissive.
- **Ambience:** As the first page.
- **Materials:** Light, glitter, fire.
- **Variants:** Continuation of the first page's sets.
- **Motion:** Frame sequences by the measure: splash3 x16, gold-glitter x11, expl x10, Dot x3. In the drawn chest rig Shine-1 and body_glow are the flash over the chest when a diamond comes in and when it opens.
- **Construction:** 46 parts on a JPEG page.
- **Notes:** A sequence split over two pages is one animation: the reader lists the halves apart.
- **Measured:** mid-tone, saturated, warm, medium contrast, hard-edged · brightness 31% · saturation 46% · contrast 44% · warm 99% / cool 0% · brighter towards: top (1)
- **Palette (measured):** #130f08 black 41%, #443723 brown 19%, #73613f brown 14%, #a59062 orange 11%, #f6efa9 light gold 8%, #cfba82 orange 5%

### Win lines and cell frame (win-lines atlas, page 2)

`win-lines-1` · atlas · 33 parts · largest 504×304 · sheet `sheets/win-lines-1.webp`

- **Role:** The lines drawn across the 3x3 window for the nine paylines, their travelling head, and the frame around a winning cell.
- **Subject:** Thin pale-yellow lines in three shapes (straight, a V-like bend, a long diagonal with a short level end), each as a 14-frame draw-on sequence and a faint 3-frame static line; a small bright comet head; a rounded-rectangle orange glow frame for a cell.
- **Style:** Minimal light lines.
- **Rendering:** Thin core with a soft halo; with alpha (this page is WebP).
- **Colour:** Bright and nearly one hue: #fdf36c 46%, #fefdd8 36%, with the cell frame's orange #febe81.
- **Lighting:** Emissive.
- **Ambience:** Discreet: the lines mark, they do not decorate.
- **Materials:** Light.
- **Variants:** Three line shapes by number (1, 4, 8); the nine paylines are made from these by mirroring and moving (inference from nine win-line animations and three shapes).
- **Motion:** win-line-4 and win-line-8 x14: the line draws itself from left to right behind a comet head. The drawn win-lines rig shows nine different paylines; that they are these three shapes moved and mirrored is inference from three shapes for nine lines. cell-a-frame is the gold frame round each lit cell.
- **Construction:** 33 parts.
- **Notes:** Three drawn shapes serve nine paylines: a saving worth copying for any small grid.
- **Measured:** bright, saturated, warm, low contrast, glow or soft effect, strong highlights · brightness 94% · saturation 43% · contrast 6% · warm 98% / cool 0%
- **Palette (measured):** #fdf36c gold 46%, #fefdd8 light gold 36%, #febe81 light orange 7%, #fdfc1b gold 6%, #fdfda7 light gold 5%

### Reel sweep and anticipation trail (win-lines atlas, page 1)

`win-lines` · skeleton · 18 parts · largest 378×243 · sheet `sheets/win-lines.webp`

- **Role:** The light that runs round a reel window and across a reel.
- **Subject:** A horizontal white-to-brown light band (reel-sweep), a small white star glow, and a dotted yellow U-shaped trail in 16 frames.
- **Style:** Light elements; the dotted trail echoes the marquee bulbs.
- **Rendering:** Soft band; the trail is rows of small round dots with bloom.
- **Colour:** Yellow hues 0.96: #635205, #b19d2e, #f6e56c on black #15120c.
- **Lighting:** Emissive.
- **Ambience:** Running lights.
- **Materials:** Bulb light.
- **Variants:** One trail in 16 frames.
- **Motion:** Drawn from win-lines.skel (motion sheet), 18 animations of 0.73 s. win-line-1 to -9 draw one payline from left to right behind a bright head and fade it; win-line-frame-1 to -9 do the same and light the three cells of the line one after the other with a gold rounded frame and a chrome-white sweep across each cell, then fade them. The page's own reel-trail x16 (a line of lit dots round a window) is the anticipation trail.
- **Construction:** 18 parts on a JPEG page with black behind the pictures; the rig (317 bones, 343 slots) draws them in additive and screen blend, 108 attachments in screen.
- **Notes:** The same trail is in the reels atlas at twice the size (197x261 against 99x131), so one of the two is a reduced copy for another layout (inference).
- **Skeleton (from the file):** Spine 4.1.24 · 317 bones · 343 slots · 1 clipping, 825 region · animations: win-line-1 (0.73 s), win-line-2 (0.73 s), win-line-3 (0.73 s), win-line-4 (0.73 s), win-line-5 (0.73 s), win-line-6 (0.73 s), win-line-7 (0.73 s), win-line-8 (0.73 s), win-line-9 (0.73 s), win-line-frame-1 (0.73 s), win-line-frame-2 (0.73 s), win-line-frame-3 (0.73 s), win-line-frame-4 (0.73 s), win-line-frame-5 (0.73 s), win-line-frame-6 (0.73 s), win-line-frame-7 (0.73 s), win-line-frame-8 (0.73 s), win-line-frame-9 (0.73 s)
- **Measured:** mid-tone, saturated, warm and cool mixed, high contrast, hard-edged · brightness 42% · saturation 54% · contrast 65% · warm 64% / cool 0%
- **Palette (measured):** #15120c black 23%, #635205 brown 22%, #b19d2e gold 18%, #f6e56c gold 10%, #555450 grey 7%, #d8c450 gold 5%


## Game interface

Buttons, counters and panels drawn for this game.

### Control buttons (common_media)

`ui_elements` · atlas · 55 parts · largest 718×370 · sheet `sheets/ui_elements.webp`

- **Role:** The game's controls: spin, stop, autospin, bet, history, home, help, info, settings, sound, turbo, wallet, exit, toggles, and the sound and turbo question panels.
- **Subject:** Round black buttons with a thick white ring and a white pictogram, each in normal, disabled (greyed) and over states; white toggle switches; a green tick and a red cross; two black speech-panel shapes with a white outline.
- **Style:** Flat monochrome pictograms; no theme.
- **Rendering:** Flat fills with a soft inner shade on the disc; thick even strokes.
- **Colour:** Measured saturation 0.02: black #0c0c0c 46%, white #fefefe 36%, grey #828383 12%; the only colours are the tick's green and the cross's red.
- **Lighting:** None beyond a faint radial shade.
- **Ambience:** Neutral utility, deliberately outside the gold world.
- **Materials:** None.
- **Variants:** 15 round buttons, each in three states (normal, disabled, over); spin 174x174, exit 78x80, the rest 115x118; plus on and off switches, a white stop square for autospin, ticks and crosses, and two panel shapes.
- **Motion:** None in the files.
- **Construction:** 55 parts in a TexturePacker atlas under img/common_media, a folder name that suggests a kit shared across the studio's games (inference; this is the first Atlantic Digital game in the project, so it is read here rather than set aside).
- **Notes:** The controls are white on black with no gold at all, so they never read as part of the prize display. The sound question at start (a speaker between a red cross and a green tick) is the first thing a player sees.
- **Measured:** mid-tone, muted, neutral, high contrast, strong highlights · brightness 47% · saturation 2% · contrast 87% · warm 2% / cool 2% · brighter towards: left (1), right (1)
- **Palette (measured):** #0c0c0c black 46%, #fefefe white 36%, #828383 grey 12%

### Intro page panels

`splash` · atlas · 7 parts · largest 400×430 · sheet `sheets/splash.webp`

- **Role:** The feature cards and pay hints of the intro page.
- **Subject:** Four gold-framed dark red cards with bulbs down the sides (box_1 to box_4; the sheet shows three of them: the cabinet with its chest, the diamond, and the five jackpot medallions; the fourth, the multipliers card, is seen on the intro screen), and three black pill plaques with gold rims reading 500x, 250x and 100x under rows of three wilds or three blazing sevens.
- **Style:** Same marquee look: gold frames with bulbs, red velvet-dark panels.
- **Rendering:** Hard-edged frames with soft bulb glows painted in; the pictures inside are the game's own art reduced.
- **Colour:** Warm 0.94 and dark: maroon #3d0706 37%, golds #b8641d, #f1be4f, #e49322.
- **Lighting:** Bulbs along both sides light the frame edges; top-lit gold.
- **Ambience:** A lit showcase.
- **Materials:** Gold, bulbs, dark red panel.
- **Variants:** Four cards and three pay plaques. The measure's 'box x4' and 'minipaytable x3' are these sets, not animations.
- **Motion:** Still pictures; the intro text PRESS ANYWHERE TO PLAY is live text.
- **Construction:** 7 parts in a TexturePacker atlas; the desktop and mobile intro each have their own atlas by the manifest.
- **Notes:** The intro states the whole game in four cards: the machine, the multipliers, the diamond and the jackpots.
- **Measured:** mid-tone, vivid, warm, high contrast, hard-edged · brightness 36% · saturation 76% · contrast 82% · warm 94% / cool 5% · brighter towards: top (6)
- **Palette (measured):** #3d0706 dark red 37%, #b8641d orange 15%, #f1be4f orange 12%, #66331b brown 9%, #e49322 orange 6%, #a5825d orange 4%

### Green message button (button atlas and skeleton)

`button` · skeleton · 10 parts · largest 321×321 · sheet `sheets/button.webp`

- **Role:** The wide button of the jackpot cards and pop-ups (CONTINUE on the jackpot card in the screens).
- **Subject:** A long green glass pill with a gold-orange rim in four states (static, over, active, disabled), a brighter faceted green inner piece, a blurred yellow pill for its glow, a gold four-point star glint and a white-to-grey gradient band; two 1x1 parts mark the click area and the text.
- **Style:** Glossy gem-like button, matching the bars and plaques.
- **Rendering:** Smooth gradients with a dark lower half and a bright band along the top; a faceted pattern on the inner crystal piece; the glow is a soft blur.
- **Colour:** Green and yellow, measured vivid (saturation 0.91): near-black green #041f02 35%, dark green #055b04 22%, green #049805 9%, the yellow glow pill #f8d901 14%, and the rim's gold-orange #e8b038.
- **Lighting:** Top-lit with a hard gloss band; the yellow pill is an emissive backing.
- **Ambience:** The one green object: go.
- **Materials:** Green glass, gold rim.
- **Variants:** Four states as pictures (static, over, active, dis) and seven animations: normal, hover, pressed, disable, in, out, loop.
- **Motion:** Drawn from button.json (motion sheet): normal, hover, pressed and disable are 0 s poses (pressed and disable darker); in (0.57 s) grows the pill from a sliver with a yellow glow and settles; out (0.23 s) fades it; loop (2.83 s) runs the white gradient across the glass as a sweep with star glints.
- **Construction:** 10 parts on a premultiplied-alpha page (pma:true) whose atlas is in Spine 4's short form; the rig is Spine JSON exported for 4.1 from 4.2.40, 9 bones and 15 slots with 13 region attachments, one mesh and one clipping attachment, which keeps the sweep inside the pill in the drawn loop. It is the only rig shipped as JSON.
- **Notes:** A sweep made of one grey gradient picture moved across a mask is the whole idle animation: a cheap way to make a button look alive.
- **Skeleton (from the file):** Spine 4.1-from-4.2.40 · 9 bones · 15 slots · 13 region, 1 clipping, 1 mesh · animations: disable (0 s), hover (0 s), in (0.57 s), loop (2.83 s), normal (0 s), out (0.23 s), pressed (0 s)
- **Measured:** mid-tone, vivid, warm and cool mixed, medium contrast, hard-edged · brightness 35% · saturation 91% · contrast 58% · warm 35% / cool 32% · brighter towards: top (4), top-left (1)
- **Palette (measured):** #041f02 black 35%, #055b04 dark green 22%, #f8d901 gold 14%, #049805 green 9%, #e8b038 orange 3%


## Typography

Embedded fonts and lettering.

### Interface digits (bitmap font)

`ui_digits` · atlas · 1 parts · largest 669×72 · sheet `sheets/ui_digits.webp`

- **Role:** Numbers in the control area.
- **Subject:** White condensed bold digits with a dark soft outline, plus +, an infinity sign, comma, point and dash.
- **Style:** Plain condensed sans.
- **Rendering:** Flat white with a soft dark edge.
- **Colour:** White #fcfbed 43% with greys and black #060606 from the outline.
- **Lighting:** None.
- **Ambience:** Neutral.
- **Materials:** None.
- **Variants:** One size, 15 glyphs. The infinity sign serves autospin without a limit (inference).
- **Motion:** None.
- **Construction:** One 669x72 page with an XML glyph map (ui_digits.xml).
- **Notes:** Belongs with the monochrome controls, not with the gold game.
- **Measured:** bright, muted, neutral, high contrast, strong highlights · brightness 62% · saturation 5% · contrast 99% · warm 0% / cool 0%
- **Palette (measured):** #fcfbed light gold 43%, #7b7b74 grey 18%, #060606 black 16%, #43433f grey 12%, #bebdb2 grey 10%

### Gold win digits (bitmap font)

`digitsFont` · atlas · 1 parts · largest 604×660 · sheet `sheets/digitsFont.webp`

- **Role:** The numbers of win amounts and jackpot values in celebrations.
- **Subject:** Heavy rounded gold digits 0 to 9 with x, comma and point.
- **Style:** Extruded gold numerals, same family as the gold lettering of the logo.
- **Rendering:** A horizontal brushed-gold gradient with a bright band across the middle of each glyph, a thin dark bevel and a soft drop shadow.
- **Colour:** Warm only: orange gold #cb751a 45%, yellow #fbc832 32%, #eb9a25, shadow #221f1a.
- **Lighting:** A light band across the middle, as on a polished bar, rather than top-lit like the symbols.
- **Ambience:** Bullion.
- **Materials:** Polished gold.
- **Variants:** 13 glyphs, one size (the page is 604x660).
- **Motion:** None in the file.
- **Construction:** One WebP page with an XML glyph map (digitsFont.xml). No currency sign: amounts on screen use live text for it (inference).
- **Notes:** The embedded fonts are Poppins (Black, ExtraBold, Medium) and Roboto Condensed Bold for live text; the wrapper adds Open Sans and Quicksand.
- **Measured:** mid-tone, vivid, warm, high contrast · brightness 55% · saturation 76% · contrast 76% · warm 100% / cool 0%
- **Palette (measured):** #cb751a orange 45%, #fbc832 orange 32%, #221f1a black 12%, #eb9a25 orange 6%, #73511d brown 4%


## Provider interface (shared)

The provider's common controls, lobby and promotion art, the same in all its games. Not this game's art direction.

- `lnw_spark_logo.133fc456`: 1 parts

## Typography

Typefaces embedded in the bundles (specimen: `sheets/_fonts.webp`): Open Sans (Regular); Poppins (Black); Poppins (ExtraBold); Poppins (Medium); Quicksand (Bold); Quicksand (Regular); Roboto Condensed (Bold).

## How this was made, and its limits

- The demo was opened in a browser at 1280×720 and every art file it loaded was kept (capture.mjs). No session key was stored.
- The files were read as the images the game loaded, split where a sprite sheet description was found (extract.py): 820 components cut from 37 textures, upright and unscaled.
- The art is at the size this client shipped it. Atlases carry a resize percentage (many are 50 to 69% of the source art), so the studio's working files are larger than what is here.
- Only the layout this viewport loaded was captured. A phone in portrait may load other backgrounds and sizes.
- Skeleton pictures are frames of the skeleton's own animations, drawn from the shipped parts (render_spine.py): bones, constraints, mesh deformation, clipping, colour and draw order are applied. Path constraints and two-colour tint are not, so a few effects can sit slightly off.
- Measures (palette, brightness, saturation, contrast, warm and cool, where the light sits) come from the pixels with fixed thresholds (measure.py), so two runs can be compared. Style, mood and technique are a reading by eye.
- The real game screens come from play of the same demo (the Game-GDDs capture of the same day, where one exists); they are the reference for how a character or a scene looks, and the skeleton frames are the reference for what it is built from.
- The blueprint of the whole package, piece by piece, is Art-package.md and art-package.json in the run folder.
- This is a competitor's art, kept for study inside the studio. It is a reference for direction and production method, not material to reuse.
