import json, sys
F = "title role subject style rendering colour lighting ambience materials variants motion construction notes".split()
def u(*v): assert len(v) == len(F), len(v); return dict(zip(F, v))
A = {}
A["symbols-royals"] = u(
 "Low symbols: J, Q, K, A",
 "The four low-paying symbols.",
 "Slab-serif capital letters, each pierced by a bolt through its side like the monster's neck bolts, with a marbled, veined surface.",
 "Cartoon letters made into monster parts: one idea (the bolt) ties plain royals to the theme.",
 "Extruded 3D-look letters with a copper-gold rim, a veined inner face and a soft coloured glow behind; no outline.",
 "One colour per letter: J teal-cyan, Q purple, K green, A red-orange. Measured over the unit: brown-gold rim #964e10 12% and #ca7a11 6%, dark red #631903 12%, purple #7429ad 8% and #9011ef 4%, green #04fa62, cyan #05faf5.",
 "Even front light with a top sheen on the rim; each letter carries a glow of its own colour.",
 "Bright and readable; the least spooky things on the board.",
 "Veined stone or flesh-like enamel inside a copper rim, steel bolts.",
 "Three pictures per letter at 290x260: the still, a win copy (w_sym) and a vertically smeared blur for the spinning reel.",
 "Four skeletons of 3 bones and 2 slots: land 0.67 s and win 1.0 s, a pulse of the one picture with an additive copy.",
 "Loose PNG files; the motion blur is a painted file, not a shader.",
 "A third, dimmed green copy of each exists for Frankie Spins.")
A["symbols-high"] = u(
 "High symbols: hand, ray gun, control box, the Bride",
 "The four high-paying symbols.",
 "A stitched green severed hand standing on its fingers; a grey and brass ray-gun apparatus on a stand; an orange control box with a dial, buttons and two green plasma bulbs; and the Bride, a blue-skinned girl with the tall streaked hairdo, a gold tiara, stitches and orange eyes, in a gold frame.",
 "Rounded cartoon props with a toy-like finish; the Bride is a big-headed, cute-but-cross character portrait.",
 "Smooth painted 3D-look forms, crisp silhouettes, strong speculars on metal, a soft coloured glow behind each object. The Bride fills a framed tile, the three objects float free.",
 "Measured: green #20e622 13% (glows and plasma), orange #b5471a 11%, dark blue-grey #2a2837 11%, grey-green #639a77 7%. The hand sits on a red glow, the gun and the box on green, the Bride on a green-to-yellow gradient with a gold border.",
 "Top and top-left key light on the objects with a coloured back glow; the Bride is lit from below by green (measured: light from top, top-left and bottom on three parts each).",
 "Mad-science toys; the Bride adds attitude.",
 "Stitched skin, brushed steel and brass, painted orange metal, glass bulbs, hair, gold.",
 "Per symbol at about 290x260: the still, the win art split into the object and its glow, and a blur. The Bride has a frame, separate eyelids and two small electric arcs.",
 "Skeletons sym04 to sym06 have 3 bones (land 0.67 s, win 1.0 s: the object and its glow pulse). The Bride, sym07, has 8 bones: she blinks and arcs crackle at her neck.",
 "Loose PNG parts on small Spine 4.2 rigs.",
 "Only the Bride gets a frame and a face animation: the top symbol is given more craft than the rest.")
A["symbol-wild"] = u(
 "Wild",
 "The Wild symbol.",
 "The word WILD in dripping pale-green slime letters over a green brain, in a gold-edged green tile, with the jar's lid, two bolt electrodes and green lightning.",
 "Horror-comic lettering, drippy and uneven.",
 "Letters with a pale face, darker green extrusion and a black shadow; the tile behind is a monochrome green painting of a brain.",
 "Measured: 82% green. Black-green #040e02 27%, dark green #075e07 18%, bright green #70f557 8% and #0da806 7%, pale #f1fbee 6%, brass #b47f09 5%.",
 "The word is the brightest thing in the tile; lightning adds additive flashes.",
 "Slimy and electric.",
 "Slime, glass, brass, enamelled metal.",
 "The still (290x260), the tile, the word, the lid, two bulbs, a shadow and six small lightning frames.",
 "Skeleton sym10, 12 bones and 15 slots: land 0.67 s, win 1.0 s. The six lightning frames flicker between the electrodes.",
 "13 loose PNG parts.",
 "It reuses the brain-jar hardware, so the Wild looks like part of the same machine.")
A["symbol-cash-ball"] = u(
 "Cash prize ball",
 "The symbol that carries a cash value, collected by the Collect symbol.",
 "A glowing yellow plasma ball with lightning veins running out from its centre, a pale ring edge and an orange outer halo; the value is written on it with the cash numerals.",
 "A plasma globe, the lab's version of a coin.",
 "A 21-frame animated plasma texture inside a ring, with a rim shadow and a soft halo.",
 "Measured: 97% warm. Gold #f4b803 54%, brown-gold #b68600 34%, yellow #ebfa15 4%.",
 "Self-lit: the white-hot centre is the light.",
 "Warm money against a cold green board.",
 "Plasma behind glass.",
 "One colour here; the four jackpot balls are the same design in other colours.",
 "Skeleton sym08, 10 bones: idle 1.0 s, land 0.67 s, win 0.67 s. The plasma is a 21-frame sequence (ball_00 to ball_20) and a four-point star twinkles on it.",
 "27 loose PNG files: 21 plasma frames, the ball, a shadow ring, a star and the outer glow.",
 "The flat yellow of the still makes a red-outlined number readable on it.")
A["symbol-jackpot-balls"] = u(
 "Jackpot balls",
 "The four jackpot prize symbols: MINI, MINOR, MAJOR, GRAND.",
 "The cash ball's plasma globe in four colours, each with its jackpot word across it in fat outlined letters.",
 "The same plasma globe, colour-coded.",
 "Animated plasma inside a neon ring, the word on top with a white outline and a drop shadow.",
 "MINI green, MINOR blue, MAJOR magenta, GRAND red. Measured: blue #0575ec 11%, magenta #ee06f2 10%, green #4feb04 10%, orange-red #ea4003 10%.",
 "Self-lit, with a neon ring glow of the same colour.",
 "Neon signs; the loudest colours in the game.",
 "Plasma behind glass.",
 "Four colours of everything: the still (290x315), a 21-frame plasma sequence, a shadow ring, an outer glow, a flat glow disc and the word.",
 "Four skeletons of 13 bones and 12 slots: idle, collect_idle and fade_off 1.0 s, land and win 0.67 s. A shared 23-frame lightning sequence (electric_bolt, 300x191) plays across the ball.",
 "128 loose files, most of them the four 21-frame plasma sequences.",
 "The words and colours are the ones on the jackpot plates above the reels.")
A["symbol-brain-jars"] = u(
 "Bonus symbols: brain jars",
 "The bonus scatter symbols. A jar's colour says which bonus game it feeds: green Cash Trail, blue Cash Spins, red Frankie Spins (as the game's rules pages state).",
 "The brain jar from the side of the reels at symbol size, in a gold-framed tile showing the laboratory: single jars in green, blue and red, three pairs, and all three together.",
 "The same chunky lab hardware as the big jars, simplified.",
 "A painted jar with a coloured glow, in a tile with a small blurred painting of the lab behind it.",
 "Measured: dark teal #12392d 27% and #127764 10%, brown and gold of the frame #5e3d09, #a27010, #ecaa0f, plus yellow-green #d1ef0a and blue #0aa0ef from the jars.",
 "The jars glow from inside; top-lit metal (measured on 6 parts).",
 "Specimens on display.",
 "Glass, coloured liquid, green enamelled metal, brass, a gold frame.",
 "Seven stills at 290x300: sym13 green, sym14 blue, sym15 red, sym16 to sym18 the pairs, sym19 all three. Free-standing jars for the animation and lightning in three colours.",
 "Seven skeletons (10 bones for a single jar, 19 for a pair, 28 for the triple): land and collect 0.67 s, win 1.0 s. Small 6-frame lightning sequences in the jar's colour.",
 "Loose PNG parts; the double and triple symbols are built from the same jar pictures.",
 "Pairs and a triple as symbols of their own are unusual: one cell can feed two or three meters at once.")
A["symbol-frankie-collect"] = u(
 "Collect symbol: Frankie",
 "The Collect symbol on reel 1, which gathers the cash and jackpot balls in view; it can expand to the whole reel with a multiplier (as the rules pages state).",
 "Frankie, the monster as a child-like cartoon: square green head, flat black hair, neck bolts, stitches, heavy-lidded orange eyes and a smirk, his hands gripping the bottom of the tile, with COLLECT in gold letters. Behind him a castle under a green storm sky. The expanded version is a three-cell picture of him standing in a graveyard with a gold-edged box for the multiplier.",
 "Family-animation character design: big head, small body, rounded forms, friendly menace.",
 "Soft painted 3D-look shading with clean edges; the tile is framed by dark thorny vines instead of a straight border.",
 "Measured: 58% cool. Black-teal #102224 26%, dark teal #275147 13%, mint cyan #6af7d4 9% and #13f3a5 4%, orange-gold #e39a09 7% for COLLECT and the multipliers.",
 "A mint-green rim light from behind and a top key light (measured: from the top on 7 parts).",
 "Mischievous rather than frightening.",
 "Green skin, hair, a brown jacket with a blue bow tie, brass bolts, gold lettering, vines.",
 "The still (290x304), a copy with an empty value box (1xsym11), the expanded picture (290x780), multipliers x2, x3, x4 and x5 as gold art, head, body, hands and frame pieces for the animation.",
 "Skeleton sym11, 30 bones and 27 slots: land 0.67 s, collect 0.97 s, collect_idle and win 1.0 s. Head, hands and body are separate parts, so he moves inside the frame.",
 "23 loose PNG parts. The expanded, fully rigged Frankie is its own unit under Characters.",
 "The tile's vine border breaks the grid of square frames and makes this symbol the one the eye finds first.")
A["frankie-spins-symbols"] = u(
 "Frankie Spins symbol set",
 "A second, smaller set of every symbol for the Frankie Spins bonus, where only prize, jar and Collect symbols count (inference from the files and the rules pages; the bonus was not reached).",
 "All the base symbols redrawn at 240x190: the paying symbols and the Wild as dim, dark-green 'off' versions, and the cash ball, four jackpot balls, seven jar symbols, the Collect Frankie and a green potion flask in full colour.",
 "The same art; state is shown by colour alone.",
 "The off versions are the base pictures reduced to one dark green and blurred copies of them; the live symbols keep their glow.",
 "Measured: dark, black-green #042203 65%, with dark teal #14543c 5% and gold #f1ad0c 3% from the live symbols.",
 "The off symbols have no light of their own; the live ones glow.",
 "A darkened board where only the prizes are lit.",
 "As the base symbols; the flask is glass with green liquid and a cork.",
 "32 pictures: 9 off, 9 blurred, 14 live. The flask (fs_tube) exists only in this set.",
 "No skeleton of its own was loaded for this set.",
 "Loose PNG files at a smaller cell size than the base game, which suggests a larger grid in the bonus (inference).",
 "A cheap, clear device: recolour the losers instead of removing them, so the reels still look full.")
fig = lambda title, role, notes, variants, motion: u(
 title, role,
 "Frankie as a full figure, cut into parts: face without eyes, hair, ears, eyeballs, irises, eyelids, eyebrows, nose, neck bolts, jacket, shirt, bow tie, legs, shoes and a set of hand poses.",
 "The same family-animation character as the Collect symbol: big square head, small body, chunky hands.",
 "Soft painted shading on each part, built to overlap; white-cyan silhouette copies of the head, body, hands and bolts are the glow layers.",
 "Green skin, dark blue-black hair and shoes, a brown-orange jacket, a yellow-olive shirt and a blue bow tie; glows in mint cyan. Measured: " + notes[0],
 "Parts are lit from the top and top-left; the glow copies put a mint rim light around the figure when he powers up.",
 "A toy monster come alive.",
 "Skin, hair, cloth, leather shoes, steel bolts.",
 variants, motion,
 "Loose PNG parts, one file each, for a Spine 4.2 rig. No frame of the rig is drawn here: the tools cannot draw Spine 4.2, so the game screens are the reference for how he looks whole.",
 notes[1])
A["frankie-expanded-collect"] = fig(
 "Frankie, expanded (the full-reel Collect)",
 "The rigged, full-figure Frankie of the expanded Collect symbol, three cells tall, with its setting and effects.",
 ("dark green #244f3e 22%, black #111d1e 15%, near-white cyan #f1fefc 13%, cyan #10fff4 10% and #6efde4 9%, brown #54340d 4%.",
  "The most expensive single piece in the game: 162 pictures on 138 bones for one symbol state."),
 "156 parts: the figure's parts, twelve left-hand and four right-hand poses, a graveyard setting (background 318x798, seven dead branches, fog, shadows, a ten-piece vine frame), a tall glow (434x899), flares, and two 30-frame electric arc sequences.",
 "Skeleton sym12, 138 bones and 129 slots: collect 3.0 s, three position animations of 3.0 s (pos_1 to pos_3), collect_idle and move_multiplier 1.0 s. A second small rig, sym12_expand_glow, plays the glow.")
A["frankie-spins-figure"] = fig(
 "Frankie, in Frankie Spins",
 "A second copy of the figure's parts, loaded for the Frankie Spins bonus (the folder is fortune_spins).",
 ("dark teal #1e2b2c 31%, dark green #326345 14%, near-white #fafffd 13%, brown #53340c 7%, pale cyan #a5f0dc 6%.",
  "The parts are the expanded figure's again under an fs_ prefix; no skeleton for this copy was loaded in the base game, so how he is used in the bonus is not known."),
 "64 parts: the same figure, with twelve left-hand and nine right-hand poses, without the graveyard setting.",
 "No skeleton for this set was captured. Swapped hand pictures (numbered poses) do the finger movement, as in the expanded symbol (inference).")
json.dump(A, open(sys.argv[1], 'w'), indent=1, ensure_ascii=False)
print(len(A))
