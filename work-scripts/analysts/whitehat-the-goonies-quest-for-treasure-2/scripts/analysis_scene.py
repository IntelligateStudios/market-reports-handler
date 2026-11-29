import json, sys
F = "title role subject style rendering colour lighting ambience materials variants motion construction notes".split()
def u(*v): assert len(v) == len(F), len(v); return dict(zip(F, v))
A = {}
A["main-background"] = u(
 "The cave: main background",
 "The scene behind the reels in the base game.",
 "A cavern seen straight on: a stone stair with a broken wooden rail climbs to a cave mouth shaped like a skull that glows orange from inside; two lanterns hang on chains from the rock; teal-green daylight falls through gaps either side of the stair; a cracked flagstone floor in front; cobwebs in the corners.",
 "Stylised painted environment, between animation background and concept art: big faceted rock shapes, strong colour zones, little fine texture.",
 "Hard-edged planes of rock with flat colour and a second, lighter plane for the lit side; soft gradients only in the light shafts and the floor's pool of light. The painting fades to black at an irregular edge, so it sits on any screen shape.",
 "Measured: mid-tone, saturated, 71% warm and 22% cool. Dark magenta #281a2a 26%, dark red-brown #513d3d 19%, brown #824b2f 14%, orange #be753e 14% and #ecb653 7%, light green #c6f5da 4%, green #a2cc75 4%.",
 "Three lights by colour: orange from the skull mouth and the lanterns (top and sides), teal-green from behind the stair, and purple in the shadowed rock. The floor carries a warm pool that sits under the reels.",
 "A lit stage set of the film's cave: adventure, not horror. The reels sit where the stair is, so the skull crowns the board.",
 "Faceted rock, old timber, iron lanterns, cobweb, flagstones.",
 "bg_main (3200x3200, one square painting for landscape and portrait), bg1_highlights (2283x1694, the orange rims of the skull and chains alone), bg_dust (1600x1600), bg_lantern_glow (415x423).",
 "Skeleton bg_main (Spine 4.1.24, 8 bones, 6 slots): one animation of 233.3 s, additive slots. From the parts: the lantern glows and the orange highlights pulse and dust drifts (inference; not drawn here).",
 "One opaque painting plus three additive light layers; nothing in the scene is cut out to move.",
 "A square 3200 px master cropped by the viewport is a cheap way to serve both orientations.")
A["intro-background"] = u(
 "The cave behind the intro",
 "The scene behind the opening scroll.",
 "The same cave painting, with the stair rock and the glowing skull also supplied as separate cut-outs.",
 "As the main background.",
 "As the main background. In the intro screens the cave is shown blurred and tinted teal-blue behind the scroll; the files are not tinted, so the tint is applied by the client (inference).",
 "Measured: mid-tone, saturated, 67% warm and 25% cool. Dark magenta #281b2a 30%, dark red-brown #503d3d 21%, brown #855438 18%, orange #c88042 11%, light green #c5f5d9 4%.",
 "As the main background; the skull cut-out carries its own orange inner glow.",
 "The cave before the adventure starts: cooler and dimmer on screen than in play.",
 "Rock, timber, glowing bone.",
 "intro_popup_bg (3200x3200), intro_popup_bg_stairs (1071x1037), intro_popup_bg_skull (529x494), a black fill (400x400).",
 "Skeleton intro_popup_bg (Spine 4.1.24, 9 bones, 7 slots): one animation of 18.8 s, the length of the intro. Not drawn here.",
 "The backdrop with two cut-outs that can move apart from it (a slow push-in is the likely use: inference).",
 "The second 3200x3200 file is the same painting as bg_main as far as the sheet shows.")
A["reel-board"] = u(
 "Reel board",
 "The frame and backing of the 6-reel, 4-row board (cells of 215x180).",
 "Six columns of dark navy planks, and a thin frame around them drawn as a gold line with small ornaments at the corners.",
 "Deliberately plain: the board gets out of the way of the symbols.",
 "Flat dark planks with a faint grain and a thin lighter edge between reels; the frame is a fine painted gold cord.",
 "Measured: dark, vivid, 92% cool. One colour, dark blue #152035, is 94% of the unit.",
 "None of its own; the board is the dark hole the symbols glow out of.",
 "Ship timber at night. The only large cool area in a warm game, which is what makes the gold symbols read.",
 "Painted planks, gold cord.",
 "apps (1364x772, the frame) and app_back (1312x722, the planks).",
 "No skeleton names them: static.",
 "Two full-size layers, backing under the symbols and frame over them.",
 "Complementary contrast as a layout tool: navy board, orange world.")
A["win-box"] = u(
 "Win box (one row)",
 "The highlight drawn round a winning symbol.",
 "A line of fire running round the edge of one cell.",
 "Effect animation, hand-finished fire.",
 "A thin white-hot line with an orange bloom on black, for additive blending.",
 "Measured: mid-tone, vivid, 100% warm. Black-brown #270e05 38%, brown #742b0f 21%, orange #be5222 16% and #dd8d49 14%, light orange #f4cc7b 10%.",
 "It is the light.",
 "Embers on the board.",
 "Fire.",
 "30 frames, 350x300 (a 215x180 cell plus bloom).",
 "Frame sequence `winbox`, 30 frames played in 1.0 s by skeleton winbox (Spine 4.1.24): the lit part of the line travels once round the cell.",
 "A frame sequence on a rig that only places it.",
 "Shipped as 30 loose files rather than one sheet.")
A["win-box-3-high"] = u(
 "Win box (three rows)",
 "The same highlight for a symbol three rows tall.",
 "The fire line round a tall cell.",
 "As the one-row win box.",
 "As the one-row win box.",
 "Measured: dark, vivid, 100% warm. Black-brown #250d05 43%, brown #742b0f 21%, orange #bc5423 16% and #dc8d48 12%, light orange #eec275 8%.",
 "It is the light.",
 "Embers on the board.",
 "Fire.",
 "30 frames, 350x900.",
 "Frame sequence `winbox_3high`, 30 frames in 1.0 s (skeleton winbox).",
 "A frame sequence on a rig.",
 "A three-row box exists although the collector symbol grows to four rows; where it is used was not seen.")
A["upgrade-trail-map"] = u(
 "The Upgrade Trail map",
 "The progress meter across the top of the reels: a ship moves along a trail of 20 steps and unlocks seven upgrades.",
 "A long parchment map rolled on two gold-capped wooden rods. On it, seven stations: three round medallions of Willy over treasure (green, red, blue), a skull in a bandana, a ship's wheel with a skull hub, Willy at half length, and a skull-shaped key of copper bones. Between them, 13 small gold bars as steps; a galleon is the marker; a gold skull coin is the token that flies to it.",
 "Treasure-map illustration: the locked state is drawn as brown engraving on the parchment, the unlocked state as a full-colour painted icon laid on top.",
 "Icons are small, fully painted and sharply lit, each with a gold outline glow as its highlight; the map is a sepia wash with faint route lines.",
 "Measured: mid-tone, vivid, 98% warm. Brown #764223 46%, orange-tan #b77e48 12%, black-brown #30150a 10%, gold #fce957 8%.",
 "Icons lit from the top left; unlocking adds a star flare (unlock_flare, 288x288) and an outline glow in the icon's own shape.",
 "The film's map as the game's long-term goal: always in view above the reels.",
 "Parchment, turned wood and brass (the rods), gold, bone, coloured gems behind the medallions.",
 "32 pictures: map (1484x226), 2 rod ends, 7 station icons (108x110 to 202x222) and 5 outline highlights, 13 pips (about 43x30), ship (126x158), 2 flares, the coin (90x90).",
 "Skeleton unlock_map (Spine 4.1.24, 34 bones, 33 slots, 28 animations): `intro` 0.7 s, then `pos_1` to `pos_20` of 0.5 to 0.7 s with an `_idle` for each station. Skeleton banana_trail (8 bones, 0.7 s) throws the coin; its name looks carried over from another game (inference). Not drawn here.",
 "A static map with every icon and pip as its own slot, switched on step by step.",
 "A whole persistent meta-feature drawn in a 1484x226 strip: icons this small need the flat, high-contrast painting they have.")
A["treasure-chests"] = u(
 "The three treasure chests",
 "The side feature left of the reels: three chests named REEL ATTACK (blue), COLLECT EXPAND (red) and TRAIL BOOST (green); the intro reads OPEN A CHEST ON ANY SPIN TO TRIGGER ENHANCED BONUSES.",
 "Three wooden chests with gold bands and a skull crest, in blue, red and green, each on a stone pedestal with a carved skull. At the start they are bound in rusty chains; open, they are heaped with coins and carry their title across the front.",
 "Painted cartoon realism, the same hand as the bonus symbol.",
 "Each chest is painted in parts (lid, lid inside, base, base front) with wood grain, gold trim and a coloured lacquer panel. Titles are two-line lockups: a fat gradient block word over a gold serif word, heavy dark outline.",
 "Measured: mid-tone, vivid, 81% warm. Black-brown #160b07 24%, dark red #562111 19%, brown #88471f 10%, orange #f89b09 9% and #ba6b26 6%, gold #ffe00e 3%. Blue, red and green appear only as the three identity colours.",
 "Gold light from inside the open chest (cf_chest_glow, cf_chest_rays, sparkles); the key and each title have a soft glow in the chest's colour.",
 "The hoard, always on screen; the chains make the first unlock a small event.",
 "Wood, gold, rusty iron chain, stone, coin heaps.",
 "37 pictures: per colour a lid (452x148), lid inside (616x207), base and base front (421x175), a title (495x247), a key glow; shared: 4 coin heaps of rising size (cf_coins_1 to 4), 3 chains, the skull key (92x126), pillar (376x329) and its shadow, a dark closed silhouette (chest_off1), glow, rays, sparkles, smoke, a coin burst, an anticipation ring.",
 "Skeletons chest1, chest2, chest3 (Spine 4.1.24, 33 bones, 27 slots, 45 animations each: `stage0` to later stages with `_anticipation` 0.1 s, `_hit` 0.7 s, `_reset` 1.0 s, and `empty` 1.2 s) and portrait copies with 35 bones; chest_reveal (`*_activate` 1.3 s, `*_reveal` 2.0 s per colour), chest_key, chest_anticipation. Not drawn here; the chests are in the game screens closed, chained and open.",
 "A chest is five layers so the lid can swing and coins can sit between base and front; the fill level is four swapped coin heaps, not animation.",
 "Three persistent pots as physical objects, not meters: the state reads from across the room.")
A["logo"] = u(
 "Logo",
 "The game's wordmark.",
 "THE GOONIES in uneven, hand-cut capitals with a small i, golden yellow to orange, over a red ribbon reading QUEST FOR TREASURE and a large gold 2.",
 "The film's own logo lettering with a slot-game finish.",
 "Bevelled gradient letters with a dark outline and a navy drop shadow; a folded red ribbon with white serif text.",
 "Measured: mid-tone, vivid, 91% warm, high contrast. Orange-gold #f2b819 33%, red #b00101 13%, orange #f76a07 13%, black #0e0808 9%, dark blue #103b54 8%, dark red #640703 7%.",
 "Top light on the letter faces (the measure puts the light at the top).",
 "Loud, cheerful, 1980s adventure.",
 "Glossy enamel letters, cloth ribbon.",
 "4 sizes of one design: intro_logo_ml 1477x871, preloader_logo_ml 1040x535 (with a line of legal text under it), portrait_logo_ml 649x388, logo_ml 269x167.",
 "No skeleton of its own; it is a slot of the intro skeleton.",
 "One flat picture per size.",
 "A licensed wordmark: not something to imitate, only to note how little else on screen uses its yellow-red pair.")
A["modifier-intro-figure"] = u(
 "Sloth on the rope: HEY YOU GUYS!",
 "The figure that swings across the screen to announce a random modifier.",
 "The character the files name Sloth, at full length, hanging from a red rope by one hand: pirate hat, blue sleeveless shirt, red braces, grey trousers, boots. With it the three words HEY, YOU and GUYS! and a motion-blurred blue copy of the figure.",
 "Painted film-poster realism for the figure (likeness art, like the portrait symbols); the words are chunky 3D slab letters.",
 "The figure is painted with photographic shading and no outline; the words are white-to-grey bevelled blocks with a dark extrusion and cracks.",
 "Measured: 33% warm and 36% cool, high contrast. Blue #2a417d 26% and #5473aa 7% (the blur copy and the shirt), brown #4d3425 15%, white #f7f6f6 13%, black #100c08 11%, greys #cbcac9 8% and #959497 7%.",
 "Lit from the upper left; a warm star flare (intro_hyg_flare1, 358x348) behind the words.",
 "The film's most quoted line as the game's surprise moment.",
 "Skin, cloth, rope; stone-like lettering.",
 "6 pictures: intro_sloth (389x1370, the rope makes it tall), intro_blur (745x937), hey (503x225), you (452x220), guys (685x233), a flare.",
 "Skeletons intro_hey_you_guys (Spine 4.1.24, 6 bones, 4 slots; `animation` and `near_miss`, 2.5 s each) and intro_sloth_left (5 bones, 3 slots, 1.2 s). The figure is one picture swung as a whole with a blur copy trailing it: it is not rigged limb by limb. Not drawn here.",
 "A single painted pose, a blur twin and three word pictures.",
 "A full-figure character that is a still, swung. It came up once in the played session (spin 80): the figure swings in from the left, far larger than the reels, in front of the board.")
A["power-play-panel"] = u(
 "Power Play: the game's own panels",
 "The pop-ups and buttons of the Power Play side bet as dressed for this game.",
 "Two boards of dark wooden planks with gold italic headings: POWER PLAY UNLOCKED! ACTIVATE FOR MORE WAYS TO WIN BIG! with the skull key, and POWER PLAY ONLY ... ACTIVE, POWER STAKE, GUARANTEED UPGRADE EVERY BONUS with the bonus tiles, Willy and the three chests. Round green minus and plus buttons with gold rims, lit and unlit.",
 "Game art in the cave's palette, wrapped round Blueprint's shared Power Play feature.",
 "Painted plank texture with a vignette; headings are slanted gold-gradient capitals with a dark outline; buttons are glossy domes.",
 "Measured: dark, vivid, 98% warm. Brown #3f1b0d 57% and #824521 19%. Green appears only on the buttons.",
 "Even; the gold lettering is the brightest thing on each board.",
 "A notice nailed to the ship's planking.",
 "Wood, gold lettering, enamel buttons.",
 "popup_unlock_powerplay_ml and popup_power_play_ml (1310x720 each), 4 buttons (188x152: minus and plus, on and off).",
 "No skeleton of the game names them; the shared Power Play skeletons (Spine 3.8) animate the feature's own art, which is listed under the provider's interface.",
 "Whole-screen panels with the text painted in (`_ml` in the name marks a picture that carries language).",
 "The switch on the reel screen itself was not captured as a picture.")
A["jackpot-pots"] = u(
 "Jackpot plates: MINI, MINOR, MAJOR, MEGA",
 "The four jackpot value plates.",
 "Four wooden-framed plates of rising size with a coloured, worn metal face (yellow, green, blue-grey, orange), four words in matching colours and four neon outlines.",
 "Painted game interface in the cave's materials.",
 "A rough timber frame with nail heads around a brushed, scratched coloured plate; words are fat bevelled block capitals, each in its pot colour; highlights are single-colour neon rectangles.",
 "Measured: mid-tone, vivid, 74% warm and 20% cool. Brown #542f1b 20%, orange #d8711d 8%, gold #fcbc03 7%, cyan #02b8ff 6%, red #ff0f00 6%, green #30fd00 4%. One colour per pot: MINI yellow, MINOR green, MAJOR blue, MEGA red-orange.",
 "Flat front light; the neon outline is the win state.",
 "Prize boards on a ship's wall.",
 "Timber, painted metal, neon.",
 "4 plates (panel_1 247x131 to panel_4 330x171), 4 words (266x82), 4 highlights: 12 pictures.",
 "Skeleton pots, and portrait_pots (Spine 4.1.24, 22 and 21 bones, 16 slots): one 0.6 s animation per pot and `all_anim`. Not drawn here.",
 "Plate, word and highlight as three layers per pot; the values are live text in the pot font.",
 "The plates were not on the base-game screen in the played session; where they appear was not seen.")
A["ways-counter"] = u(
 "WAYS",
 "The label of the ways-to-win counter.",
 "The word WAYS in gold pirate lettering.",
 "Storybook pirate serif with curled, pointed terminals.",
 "Glossy yellow-gold faces with a brown bevel and a dark outline.",
 "Measured: mid-tone, vivid, 100% warm. Gold #f8eb0c 31%, brown #bf7201 22% and #6c2800 19%, black #040100 10%, light gold #fdfb75 10%.",
 "Top light, strong highlights.",
 "Treasure-map heading.",
 "Polished gold.",
 "One picture, 245x118.",
 "Skeleton ways_counter_anim (Spine 4.1.24, 8 bones, 5 slots) only sets the layout for 1 to 4 digits; no timed motion.",
 "A word picture beside live digits in the ways font.",
 "The counter was not seen in the played session.")
A["free-spins-counter"] = u(
 "SPIN",
 "The label of the free spins counter.",
 "The word SPIN in fat gold block capitals.",
 "Comic block lettering, the same family as the chest titles.",
 "Yellow-to-orange gradient faces, brown extrusion, dark outline.",
 "Measured: mid-tone, vivid, 100% warm. Gold #f8da00 37%, orange #fc8f00 31%, brown #bc6b00 18% and #6a2600 12%.",
 "Top light.",
 "Arcade-bright.",
 "Enamel.",
 "One picture, 199x89.",
 "None.",
 "A word picture beside live digits in the free spins counter font.",
 "Free spins were not reached, so the counter was not seen in place.")
A["top-messages"] = u(
 "Top messages",
 "Three small promotional cards the game rotates on screen.",
 "3 OR MORE AWARDS TREASURE SPINS over three bonus tiles; WIN UP TO 10,000x; COLLECTS ALL PRIZES beside the Willy symbol.",
 "Miniature posters in the game's lettering styles.",
 "Fat outlined gradient words (gold, orange, blue, silver-white) mixed with tiny copies of the symbols.",
 "Measured: mid-tone, vivid, 73% warm and 27% cool. Orange #f39005 20%, black #070608 10%, gold #f8df06 9%, blue #0396f3 8%, brown #6b280e 8%.",
 "Flat.",
 "Selling the features while the reels idle.",
 "Enamel lettering.",
 "3 cards, 351x196 each.",
 "No skeleton names them.",
 "Each card is one flat picture with the text painted in.",
 "The figure 10,000x is as the card states it.")
A["sloth-multiplier-figure"] = u(
 "Sloth on the rope: the respin multiplier",
 "The same figure for another feature (folder `respin_collect_sloth_multiplier`, loaded during play).",
 "The rope-swinging figure again, with a second pose in which the rope has snapped (sloth_fall), a cloud of grey smoke for the landing and an orange star burst.",
 "As the modifier intro figure: painted film-poster realism.",
 "The two poses are the same painting with the rope cut short; smoke is a soft painted cloud.",
 "Measured: 50% warm and 50% cool. Blue #2a427c 30% and #5576ac 9% (the blur copy and the shirt), brown #483128 16%, black #0f0a08 13%, orange #cf5e11 5%.",
 "Lit from the upper left; the snap is marked by an orange burst (sloth_snap_glow, 350x294).",
 "Slapstick: he swings in, the rope breaks, he lands in smoke.",
 "Skin, cloth, rope, smoke.",
 "5 pictures: sloth and sloth_fall (389x1370), blur (745x937), sloth_fall_smoke (563x326), sloth_snap_glow.",
 "Skeletons sloth_left and portrait_sloth_left (Spine 4.1). One picture swung as a whole, then swapped for the fall pose: not rigged limb by limb. Not drawn here.",
 "Two poses, a blur twin and two effects.",
 "The same painting is shipped in two folders (here and under modifier_intro).")
A["expand-collect-stepper"] = u(
 "Expand Collect stepper",
 "A marker on a reel for the Collect Expand feature (folder `win_stepper`, loaded during play).",
 "A tall cyan neon frame, a ghostly cyan Willy head trailing downward like a comet, and three cyan chevrons pointing down.",
 "Neon interface light.",
 "Soft additive glow; the head is the mascot's silhouette in one colour.",
 "Measured: bright, vivid, 100% cool. Cyan #22f2ff 51%, light cyan #bbf4f8 15%, #40b6c6 12%, dark cyan #0c5c76 10%.",
 "It is the light.",
 "A cold ghost passing down the reel.",
 "Light.",
 "expand_collect_frame (270x825), expand_collect_willy (236x743), expand_collect_arrows (270x613).",
 "Skeleton win_stepper (Spine 4.1.24, 5 bones, 3 slots): `step_up` and `step_down`, 0.7 s. Not drawn here; not seen in play.",
 "Three additive layers on a small rig.",
 "Cyan again as the signal colour for something about to happen.")
T = "typography"
A["pot-font"] = u("Pot font", "Digits for the jackpot plates.", "0 to 9, x, a full stop and a comma in a curly pirate serif.", "Storybook pirate serif.", "Orange faces with a lighter inner bevel and a dark brown outline.", "Measured: 100% warm. Orange #f5a937 33%, black-brown #271200 25%, orange-brown #b8590b 24%, #e47b19 9%.", "Soft top light.", "Treasure-map numerals.", "Carved, painted wood.", "One bitmap font page, 512x256, with a BMFont .xml beside it.", "None.", "A bitmap font: glyphs on one page, placed by the .xml.", "Same family as the ways font and the ticket font.")
A["ways-font"] = u("Ways font", "Digits for the ways counter.", "0 to 9, comma and full stop in the pirate serif.", "Storybook pirate serif with sharp, split terminals.", "Glossy yellow-gold with a white top glint, brown bevel and dark outline.", "Measured: 100% warm. Gold #f8e70b 30%, brown #6d2a00 20% and #c07502 20%, light gold #fdfb75 10%.", "Top light, strong highlights.", "Polished treasure.", "Gold.", "One page, 283x367, with its .xml.", "None.", "A bitmap font.", "Matches the WAYS word picture.")
A["count-up-font"] = u("Count-up font", "Digits of the win amount as it counts up.", "0 to 9, comma and full stop as heavy, angular slab numerals.", "Blocky faceted numerals, cut like stone or cast metal; a different family from the pirate serif.", "A gold gradient face with a fine hatched edge texture, a bright bevel, a red-brown extrusion below and a dark outline.", "Measured: 100% warm. Gold #fcd95e 28%, orange #ee9a22 22%, black-brown #180300 16%, brown #a15114 13%, dark red #631504 13%.", "Top light; the extrusion is in shadow.", "Weight and money.", "Cast gold.", "One page, 853x958 (glyphs about 200 px tall), with its .xml.", "None of its own; skeleton count_up brings the number in.", "A bitmap font.", "The largest type in the game.")
A["big-win-font"] = u("Big win font", "Digits of the amount on the big win banner.", "0 to 9, comma and full stop: the count-up numerals at a smaller size.", "As the count-up font.", "As the count-up font.", "Measured: 100% warm. Gold #fcd95b 31%, orange #ee9b22 25%, black-brown #360801 19%, brown #97350a 11%.", "Top light.", "Weight and money.", "Cast gold.", "One page, 512x512, with its .xml.", "None.", "A bitmap font.", "One design at two sizes rather than one scaled page.")
A["ticket-font"] = u("Ticket font", "Digits of the money values on the coin symbols.", "0 to 9, comma and full stop in the pirate serif, small.", "Storybook pirate serif.", "Orange-gold faces with a light bevel and dark outline, drawn to hold at about 40 px tall.", "Measured: 100% warm. Orange #f6770b 36% and #f5b23d 24%, black-brown #1e0e00 17%, gold #fde276 10%.", "Top light.", "Engraved value.", "Gold.", "One page, 186x203, with its .xml.", "None.", "A bitmap font.", "The values on the cash coins in the game screens are set in it.")
A["power-play-feature-font"] = u("Power Play feature font", "Digits and the currency sign for the Power Play stake.", "0 to 9, $, X, comma and full stop in a rounded italic sans.", "Rounded, glossy, modern: the shared feature's look, not the cave's.", "Orange gradient with a pale top glint, a light inner line and a brown outline.", "Measured: 100% warm. Orange #f6910f 33% and #f9c43a 24%, brown #582004 14%, light gold #fefcb0 11%.", "Top light, strong highlights.", "Arcade.", "Enamel.", "One page, 297x334, with its .xml.", "None.", "A bitmap font.", "It ships a dollar sign although the demo played in pounds.")
A["treasure-wheel-font"] = u("Treasure Wheel mystery win font", "Digits of the mystery win on the Treasure Wheel.", "0 to 9, comma and full stop as angular block numerals.", "The count-up family, flatter.", "A red-to-yellow vertical gradient with a thin white edge, a dark red extrusion and black outline.", "Measured: 100% warm. Gold #fecb01 29%, orange #fe6a02 26%, black #0f0b0a 17%, brown #772305 11%.", "From below: the yellow is at the bottom of each glyph.", "Fire.", "Enamel.", "One page, 306x366, with its .xml.", "None.", "A bitmap font.", "The wheel was not reached in play.")
A["free-spins-popup-font"] = u("Free spins pop-up font", "The number of spins on the free spins pop-ups.", "0 to 9 as angular block numerals.", "The count-up family in silver.", "A white-to-grey gradient face with a white bevel, black extrusion and a cyan outer glow.", "Measured: bright, muted, 100% cool. White #f7f7f7 32%, greys #cacbcb 19% and #9ea0a0 13%, black #040a0b 9%, cyan #03b0ca 9%.", "Top light; cyan glow all round.", "Cold steel against the warm pop-up: the number is the one cool thing on it.", "Brushed steel.", "One page, 716x1175 (glyphs about 180 px tall), with its .xml.", "None.", "A bitmap font.", "The only cool-coloured type in the game.")
A["free-spins-counter-font"] = u("Free spins counter font", "Digits of the spins counter during free spins.", "0 to 9, a slash, comma and full stop as angular block numerals.", "The count-up family in silver, smaller.", "White-to-grey gradient, white bevel, black extrusion; no glow.", "Measured: bright, muted, neutral. White #f8f8f8 35%, greys #9a9a9a 25% and #d0d0d0 13%, black #050505 16%.", "Top light.", "Neutral, readable.", "Brushed steel.", "One page, 352x406, with its .xml.", "None.", "A bitmap font.", "The slash is for a count such as 3/10 (inference).")
json.dump(A, open(sys.argv[1], 'w'), indent=1, ensure_ascii=False); print(len(A))
