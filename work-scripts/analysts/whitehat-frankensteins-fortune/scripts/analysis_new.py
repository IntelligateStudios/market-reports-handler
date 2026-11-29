import json, sys, os
A = sys.argv[1]
F = "title role subject style rendering colour lighting ambience materials variants motion construction notes".split()
def u(*v): assert len(v) == len(F), len(v); return dict(zip(F, v))
sc = json.load(open(f'{A}/scene.json')); sy = json.load(open(f'{A}/symbols.json')); ce = json.load(open(f'{A}/celebrations.json'))
for k in ('symbol-cash-font', 'side-bet-font'): sc.pop(k, None)
sc['main-background'].update(
 role="The full-screen scene behind the reels in the base game, in Frankie Spins and (blurred) on the congratulations screen. Cash Trail and Big Money have scenes of their own.",
 variants="One picture, 3200x3200, square so that the same file can be cropped for landscape and portrait (inference from the size; only the landscape layout was captured). The congratulations screen ships a second 3200x3200 copy of it.")
sc['reel-board'].update(variants="One picture, 1591x936, for the 5x3 base game. Frankie Spins has its own 5x5 board (see the Frankie Spins board).")
sc['feature-counters-and-coin'].update(
 notes="There is no green set here: the green jar's game, Cash Trail, has its own counter.",
 variants="Blue and red sets of +1, +2, +3, SPIN, SPINS; one coin at 90x90; one glow particle.",
 construction="Twelve loose PNG files on three tiny rigs.")
sc['big-win-font'].update(notes="Gold with a red edge is kept for money everywhere in the base game; the bonus games add white, teal and cream numerals of their own.")
sc['bonus-fonts'] = u(
 "Prize and bonus numerals",
 "Seven small bitmap fonts: the values on the cash balls, the Express Bet panel, and in the bonus games the spins-left counter, the winnings, the values collected, the +spins popup and the congratulations amount.",
 "Digits with comma and point (the Express Bet set adds $, the popup set adds +).",
 "One fat, rounded numeral design drawn seven times, each coloured for its place.",
 "Gradient faces with a heavy outline: gold with a dark red edge (cash balls, Express Bet), white with a black edge (spins left, +spins), cream with a red edge (winnings, collected values), teal with a pale rim (congratulations).",
 "Measured over the unit: near-white #fffefe 42%, black #070503 12%, teal-cyan #18f3de 10% and #0fb49f 8% (the two largest pages are the white and the teal sets).",
 "Top-lit gloss on every face.",
 "Readable first; money is warm, counters are white, the final total is the scene's own teal.",
 "Gold, enamel white, glowing teal.",
 "Seven pages from 130x228 to 723x794.",
 "None of their own.",
 "Bitmap fonts: one PNG each with an XML table of glyph boxes.",
 "Seven fonts for digits alone, beside the big win font: every counter gets lettering drawn for its size instead of one font scaled.")
sc['frankie-spins-board'] = u(
 "Frankie Spins board",
 "The reel board of the Frankie Spins bonus and its counters.",
 "A 5x5 grid on a dark panel inside the same copper pipe frame with bulb electrodes, a navy WINNINGS plate, a SPINS LEFT box, and the words SPIN LEFT, SPINS LEFT, ALL and PAYS in green slab letters.",
 "The base board's laboratory plumbing, taller.",
 "Smooth 3D-look copper; a near-black backing with a faint green grid; green extruded lettering as in the win tiers.",
 "Measured: dark. Black-green #06100a 52%, greens #21581f 14%, #3b983f 13%, #90d093 12% (the arc frames).",
 "Unlit backing; the green arc and bulb glow are the only lights on it.",
 "The lights go down for the bonus.",
 "Copper pipe, glass bulbs, dark glass, navy enamel plates with a gold edge.",
 "Board 1432x1154; plates 600x152 and 384x162; a 30-frame arc (fs_sq) and a bulb glow, copies of the base game's.",
 "Skeleton feature_reel, 8 bones, idle 2.0 s, runs the arcs.",
 "38 loose files.",
 "Cells here are 240x190 against 290x260 in the base game: the same screen holds 25 cells by shrinking them.")
sc['frankie-spins-level-meter'] = u(
 "Mega Frankie level meter",
 "The meter at the right of the Frankie Spins board: potions collected fill it, and each level makes Mega Frankie larger, from 2x2 up to 5x5 (as the rules pages state).",
 "A tall blue glass tube in a copper stand with a hose, a dark scale plate marked 2X2, 3X3, 4X4 and 5X5 with a small Frankie marker, green liquid, bubbles and lightning; and small copies of the cash and jackpot balls.",
 "The brain jars' hardware turned into a thermometer.",
 "Painted metal and glass with clean edges; liquid, bubbles, white lightning (30 frames) and flares are separate layers.",
 "Measured over the unit: greys #393f37 32% and #6f736d 9% (bubble and glass layers), black #171815 26%, brass #826216 4%. In play the tube is blue and the liquid acid green.",
 "The liquid glows; lightning strikes the tube on a level up (read from the files: electric_strike).",
 "A charge building up.",
 "Glass, copper, rubber hose, liquid.",
 "62 regions in one Spine atlas page: three scale tubes (3x3, 4x4, 5x5), the stand, level labels, five small prize balls (cover_sym), liquid levels.",
 "Skeleton level_up_meters, 47 bones and 51 slots: for each size an idle per level (4.0 s), a level-up (1.0 s) and an upgrade to the next size (1.0 s).",
 "The second of the game's two kinds of packed art: a Spine atlas. No frame is drawn here (Spine 4.2).",
 "Progress is shown as liquid in a tube, the same picture language as the jars: no abstract bar anywhere in the game.")
sc['cash-trail-counter'] = u(
 "Cash Trail counter",
 "The round window at the left of the Cash Trail that spins and shows each result, with the BONUS WIN box and PRESS TO CONTINUE.",
 "A black disc in a green neon ring; results +1 to +5 in white numerals with a green edge, BIG MONEY, COLLECT, Frankie's head, and jar icons for Cash Spins, Frankie Spins and both; a tall blurred strip for the spin; a dark box with BONUS WIN in orange.",
 "A one-reel slot inside the bonus, in the game's sticker lettering.",
 "Flat results with outlines and a drop shadow; the ring glows; a blue-violet burst plays inside the window (11 frames on black).",
 "Measured: black #08080c 20%, blue-violet #353a96 18% (the burst), dark blue #192641 12%, white #fbfcfb 11%, green #17ec1d 3%.",
 "The neon ring is the light.",
 "A fairground wheel reduced to one window.",
 "Neon tube, enamel plate.",
 "27 parts: 13 results at 419x417, the strip 173x2767, the ring, the box, the prompt, 11 burst frames.",
 "Skeleton trail_counter, 13 bones: full, remove_all, remove_blue and remove_red of 3.0 s (the strip scrolls; jar results are taken off the strip once won, inference from the names).",
 "Loose PNG and JPEG files.",
 "The same white numerals with a coloured edge as the jar counters, here edged green for the green jar's game.")
sc['big-money-pick'] = u(
 "Big Money",
 "The second stage of Cash Trail: a screen of thirteen specimen jars, each holding a multiplier of the stake from 50x to 1000x.",
 "Laboratory shelves, darkened and blurred, with cork-stoppered jars in four colours: blue with chattering teeth, red with a heart, green with a thumbs-up hand, gold with an eyeball. Frankie's head sits in the middle over the words BIG MONEY; gold multipliers stand on the jars.",
 "The game's cartoon horror at its most playful: body parts as sweets in a shop.",
 "Glossy painted jars with strong rim light and a cork texture; the backdrop is the lab repainted darker and out of focus; multipliers are fat gold numerals with a dark edge.",
 "Measured: dark teal #094037 53% (the backdrop), black #12110f 17%, brown #72551f 8%, orange #d1770b and gold #e4b71a from the multipliers.",
 "Each jar glows in its own colour against the dark shelves; unpicked jars are replaced by a black silhouette (jar_off).",
 "A cabinet of curiosities, treats rather than threats.",
 "Glass, cork, coloured liquid, the specimens, gold lettering.",
 "Four jars at 442x401, one off silhouette, thirteen multiplier pictures (50x to 1000x), the title, a backdrop 1600x1600 and two masks for Frankie's head.",
 "Four jar skeletons of 4 bones (active 0.67 s, idle, off) and big_money_jar_bg (81 bones, 60 slots, 3.43 s), which names the Frankie figure's parts for the head in the middle.",
 "22 loose files. In the played round the jars went dark one after another until one stayed lit (100x).",
 "Tier is told by colour and content: gold eyeball jars hold the highest multipliers seen (500x, 1000x), green thumbs the lowest (50x to 80x).")
sc['cash-trail-scene'] = u(
 "Cash Trail scene",
 "The first stage of the Cash Trail bonus: a board-game path of multipliers.",
 "A stone path winding up a mound, with steps from x5 to x40 and BIG MONEY at the top; the castle on a hill at the left with lit windows; bare trees, grave crosses, bats, a crow on a branch; a green storm sky with a moon and lightning.",
 "Storybook horror, flatter and more graphic than the laboratory: strong silhouettes against a bright sky.",
 "A painted scene with dark blue-violet silhouettes on a luminous mint-green sky; the multipliers are green slab numerals with a dark extrusion, laid on the path in perspective.",
 "Measured: dark, 88% cool, high contrast. Blue-black #09162c 46%, dark teal #0a5051 20%, sea green #09986a 10%, purple #310d60 6%, mint #0fd985 5% and #a6f6d6 3%.",
 "Back-lit: the sky and the moon are the light, everything else is silhouette with a thin rim. Lightning and the castle's windows are additive layers.",
 "Outdoors on the stormy hill, the one scene that leaves the lab.",
 "Stone, dead wood, mist.",
 "Two backdrops at 3200x3200 (landscape and portrait compositions), 20 multiplier steps (x5 to x20, x22, x25, x30, x40) at 250x160, START and BIG MONEY labels, a crow in two parts, a back view of Frankie as the playing piece.",
 "Skeleton trail, 34 bones and 31 slots, with an active and a glow animation per step (1.0 s) and active_big_money (3.0 s); the crow's head is a separate part so it can turn; trail_castle_transition (2.0 s) flashes the castle.",
 "33 loose files; the path itself is painted into the backdrop, only the numbers are separate.",
 "A whole second background painting for one bonus stage, in a different composition for portrait: scene art is not economised here.")
ce['cash-trail-intro'] = u(
 "Cash Trail intro panels",
 "The words of the Cash Trail intro screen.",
 "The CASH TRAIL label and five panel texts: 'Advance along the Cash Trail, reach the end for Big Money' and four versions of 'Any spin can award …' with different jar icons.",
 "The intro screen's panel style: a dark green plate with a neon edge.",
 "White and gold capitals with a dark red outline; small jar icons baked into the text pictures.",
 "Measured: black-green #052208 50%, white #fbf9f3 8%, green #3ebc52 6%, oranges and gold #cf7a06, #ebb214, #efd744.",
 "A soft green glow round each panel (measured: 66% soft edge).",
 "Rules told as a poster.",
 "None; lettering.",
 "Five panels at 1121x406, the label at 395x235. Four 'any spin can award' versions exist because the list drops a bonus already won (inference).",
 "Skeleton ct_intro_popup, 87 bones and 80 slots, four animations of 6.57 s; it names the Frankie figure's parts, so the Frankie on this screen is the rig, not a picture.",
 "Six loose PNG files with the words baked in (_ml).",
 "Text as pictures: every language needs its own set.")
ce['frankie-spins-intro'] = u(
 "Frankie Spins intro",
 "The intro screen of the Frankie Spins bonus.",
 "A blurred laboratory backdrop, the FRANKIE SPINS label, two rule panels (Mega Frankie collects what lands on him; potions give extra spins and a bigger Mega Frankie), a red play arrow and yellow-green glows.",
 "The same poster layout as the Cash Trail intro.",
 "Panels with a neon edge and baked-in icons; the label is the jar label enlarged.",
 "Measured: black #121517 30%, teal #0b8984 23% and #103e47 10%, yellow-green #d7f917 5%.",
 "A yellow-green glow behind the panel and the play button.",
 "Bright and inviting.",
 "None; lettering and light.",
 "Seven files; backdrop 1600x1600.",
 "Skeleton fs_intro_popup, 87 bones, one animation of 6.57 s, with the Frankie rig.",
 "Loose files.",
 "The play arrow is red here and on the Cash Trail intro, green on the game's first intro.")
ce['frankie-spins-popups'] = u(
 "Frankie Spins popups",
 "The words that pop up inside Frankie Spins: +SPIN, +SPINS, BOOST and MEGA BOOST.",
 "Green slab words with a blue outline, with green lightning in four directions, a green flare and an orange flash.",
 "The win tiers' lettering.",
 "Extruded gradient letters; the lightning is 8 frames on black at 960x540.",
 "Measured: near-white #f2faf6 22%, green #219911 14%, blue #085da8 9%, pale blue #9ad0f1 7%.",
 "Lightning shoots out from behind the word.",
 "A jolt.",
 "Glossy lettering, electricity.",
 "Four words, an 8-frame lightning sequence, three light pictures.",
 "Skeleton bonus_popups, 11 bones, four animations of 2.33 s.",
 "14 loose files and a numeral font for the number of spins.",
 "None of the four was caught in a screenshot; read from the files.")
ce['bonus-congratulations'] = u(
 "Congratulations screen",
 "The total at the end of a bonus.",
 "CONGRATULATIONS YOU HAVE WON in green and teal slab letters over the laboratory, with drifting gold dust; a second backdrop has Frankie standing at the bench.",
 "Calm after the bonus: the lab, blurred.",
 "The base background softened; lettering extruded with a pale rim; the amount in the teal numerals.",
 "Measured: black #111714 43%, teal #0a8a85 30%, dark teal #0d4444 8%, green #148d36 6%, gold dust #c8a73b 2%.",
 "The green light along the bench sits right under the amount.",
 "Satisfied, quiet.",
 "As the laboratory.",
 "Backdrop 3200x3200, the Frankie version 1600x1600, dust 1600x1600, the words 1521x374.",
 "Skeleton congrats, 7 bones: congrats_popup and unlucky_congrats_popup, 10 s each; congrats_jars shows which jars paid (seen in play: two small jars with their amounts under the total).",
 "Four loose files.",
 "An 'unlucky' version exists for a bonus that pays little or nothing (inference from the animation name).")
ce['potion-modifier'] = u(
 "Potion throw (Frankie Time)",
 "The effect of the random modifier: Frankie throws a flask that bursts on the reels (seen in play adding Wild symbols).",
 "A round glass flask with a blue-white glare, green liquid in six slosh shapes, a 24-frame yellow-green explosion and a square green glow for the cell it changes.",
 "The flask is painted like the symbols; the burst is effect art.",
 "Glass with a sharp glare; liquid as separate shapes inside it; explosion frames on black.",
 "Measured: black #0a0c02 48%, olive green #415203 28%, yellow-green #6d9308 8% and #93e30d 8%.",
 "The burst is the light: it whites out the cell for a moment (seen in play).",
 "Slapstick chemistry.",
 "Glass, liquid.",
 "34 parts: flask, glare, liquid (7), explosion (24, 340x310), glow. The folder is named modifier_dynamite_blast.",
 "Skeletons potion_triggers (8 bones, 1.33 s) and symbol_glow (5 bones, 0.77 s).",
 "Loose files.",
 "The folder name suggests the effect was taken over from another game's dynamite modifier and redrawn as a potion (inference).")
ce['big-win'].update(notes="Five tiers reuse one layout: only the word picture changes. NICE, HUGE, MEGA and EPIC were seen in play.")
ce['its-alive-modifier'].update(
 role="The announcement played when Frankie appears to award a modifier (Frankie Time) and when the Collect symbol expands; both were seen in play.",
 notes="One strong asset announces two features. In play the frame of lightning ran green for Frankie Time and cyan before the Collect symbol expanded.")
ce['transition'].update(motion="Skeleton transition, 5 bones, one animation of 1.73 s: the head grows over the screen while the fades cover the change (seen in play over the congratulations screen and before a bonus intro).")
sy['frankie-spins-symbols'] = dict(sy['frankie-spins-symbols'],
 role="The symbol set of the Frankie Spins bonus, on its 5x5 board: only prizes, jars, potions and Mega Frankie are live; the paying symbols stay as dimmed decoration (seen in play).",
 subject="All the base symbols redrawn at 240x190: the paying symbols and the Wild as dim, dark-green 'off' versions, and the cash ball, four jackpot balls, seven jar symbols, the Collect Frankie and a green potion flask in full colour; potions that carry a jackpot word; plasma frames for the balls; a spill of gold coins.",
 colour="Measured: black-green #081f04 17%, orange-gold #f5af1a 12%, #c6780f 10% and #f9e446 6% (the cash ball and coins), red #f30303 5%, blue #2137ef 4%.",
 variants="175 parts: 9 off and 9 blurred symbols, 14 live symbols, 4 jackpot potions, five 21-frame plasma sequences at 123x124, a 23-frame coin spill (587x508), jackpot backs and words.",
 motion="Skeletons sym14_feature_anim (15 bones; idle 2.0 s and land 0.4 s per prize kind), sym_bonuscollect (9 bones, the potion with its prize), sym_bonuscollect_coinspill (1.0 s) and jar_anim.",
 construction="Loose PNG files at a smaller cell size than the base game.")
sy['frankie-spins-figure'].update(
 notes="These loose parts duplicate, under an fs_ prefix, what the bonus also ships packed in the Mega Frankie atlas; the bonus intro and Big Money rigs name them.",
 variants="65 parts: the same figure, with twelve left-hand and nine right-hand poses, and a potion flask.",
 motion="Used by the intro and Big Money rigs of the bonus games (their skeletons name these parts). Swapped hand pictures do the finger movement.")
sy['frankie-expanded-collect'].update(
 notes="The most expensive single symbol state in the game: 162 pictures on 138 bones. Seen in play standing the height of reel 1 with a x5 multiplier.")
sy['frankie-giant-collect'] = dict(sy['frankie-spins-figure'],
 title="Mega Frankie (the giant Collect symbol of Frankie Spins)",
 role="The rigged Frankie that sits on the Frankie Spins board as one large symbol and grows from 2x2 cells to 5x5.",
 colour="Green skin, dark blue-black hair and shoes, a brown-orange jacket, a yellow-olive shirt and a blue bow tie; glows in mint and gold. Measured: dark green #152e18 30%, greens #2b7c33 22% and #85c48d 15% (much of it the 30 arc frames), near-white #f4fbf7 6%, brown #583610 4%.",
 variants="111 regions: the figure's parts with two ready-made turned heads, arm and hand poses, a golden silhouette of the whole figure, dust and smoke puffs, sparks in orange and green, a potion flask and a 30-frame arc.",
 motion="Skeleton frankenstein_giant_symbol, 108 bones and 100 slots: idle, cheer and power_up animations of 2.0 s for each size from 1x1 to 5x5, and a throw. In play he bursts coins when a prize lands on him.",
 construction="A Spine atlas of several pages, one of three places where the game packs its art. No frame of the rig is drawn here (Spine 4.2); the game screens show him whole.",
 notes="One rig serves five sizes by animation, not by five sets of art.")
json.dump(sc, open(f'{A}/scene.json', 'w'), indent=1, ensure_ascii=False)
json.dump(sy, open(f'{A}/symbols.json', 'w'), indent=1, ensure_ascii=False)
json.dump(ce, open(f'{A}/celebrations.json', 'w'), indent=1, ensure_ascii=False)
print(len(sc), len(sy), len(ce))
