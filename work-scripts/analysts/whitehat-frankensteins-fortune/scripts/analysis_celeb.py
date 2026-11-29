import json, sys
F = "title role subject style rendering colour lighting ambience materials variants motion construction notes".split()
def u(*v): assert len(v) == len(F), len(v); return dict(zip(F, v))
A = {}
A["intro-popup"] = u(
 "The intro screen",
 "The screen shown before play: the logo, the three bonus jars and two panels that explain the Collect multiplier (IT'S ALIVE!) and the random modifiers (FRANKIE TIME).",
 "A castle on a hill under a green storm sky as the backdrop; two tall dark-green panels with a neon edge, each holding a small picture of the reels; the three brain jars with their labels in the middle under the logo; a walking silhouette of Frankie on the hill; a green play button.",
 "The game's poster: everything at its loudest, in comic-horror lettering.",
 "A painted backdrop (1600x1600) kept dark and blurred at the edges; panels are flat with a glowing outline; headings are extruded green letters with drips or a 3D slab; body text is white capitals with a dark red outline.",
 "Measured: dark and vivid, 68% cool. Black-teal #061518 38%, dark teal #0b4140 19%, green #0c8a59 8% and #0a8b11 4%, purple #300852 4%. Gold is used only for BONUS GAMES and the jar labels.",
 "The sky is lit by lightning behind the castle; each jar has a flare of its own colour behind it.",
 "A stormy night at the castle, played for fun.",
 "Painted sky and stone, neon tube edges, the jars' glass and metal.",
 "27 parts; a landscape and a portrait skeleton lay out the same parts.",
 "Skeleton intro_popup, 41 bones and 34 slots, one loop of 33.3 s (a portrait copy has 42 bones). A 30-frame electric border runs round the right panel (seen in the first screen).",
 "Loose PNG and JPEG files; the two small reel pictures are flat images of the game, not live reels.",
 "The only place the castle exterior appears with the base game; the laboratory is what the player then sits in.")
A["big-win"] = u(
 "Big win celebration",
 "The win tiers: NICE, BIG, HUGE, MEGA and EPIC WIN, with the amount on a scroll plate.",
 "Tier words in the logo's green slab letters over a blue-outlined WIN; a dark plate in a thin gold frame for the amount; a green storm cloud with lightning; a blue flare; gold coins with a lightning bolt on them; five cut gems (diamond, red, yellow, green, blue) as particles; a purple-blue lightning sequence.",
 "The game's lettering with a standard coin-and-gem shower.",
 "Words are extruded with a gradient face and dark edge; coins and gems are glossy 3D-look renders; cloud, flare and lightning are soft additive layers on black.",
 "Measured over the unit: 90% cool, dark purple #330f5e 16%, purple #46249d 14%, blue #3756d2 14% (mostly the 23 lightning frames), near-white #f1fbf9 11%. The words are green, WIN is blue and white, coins gold.",
 "The cloud and the flare glow behind the words; the coins have a strong top highlight.",
 "A thunderclap of money.",
 "Glossy lettering, gold coins, cut gems, cloud, electricity.",
 "Five tier words at 962x340, WIN at 569x275, an 11-frame spinning coin (294x293), five gem particles, 23 lightning frames (866x552).",
 "Skeleton big_win, 7 bones: each tier has an 'in' animation of 2.0 s and a loop of 1.0 s; big_win_bg and big_win_panel bring in the cloud and the plate (0.67 s and 1.0 s). Coins and gems are thrown by a particle system (inference from the file names).",
 "49 loose files; the amount uses the big win font.",
 "Five tiers reuse one layout: only the word picture changes. No tier was reached in play, so this is read from the files.")
A["its-alive-modifier"] = u(
 "IT'S ALIVE! and the modifier intro",
 "The announcement played when Frankie appears to award a modifier, or when the Collect symbol expands (the intro screen names both moments; neither was reached in play).",
 "The words IT'S and ALIVE! in dripping neon-green letters, a rectangle of green lightning that frames the reels (26 frames), a wide green light, yellow-green lightning bolts and a thin cyan arc.",
 "Horror-comic lettering and pure electricity.",
 "Letters with a pale face and a strong green outer glow; the frame and bolts are JPEG frames on black for additive blending.",
 "Measured: 99% green. Dark green #0f4404 24% and #3a7a05 24%, green #099e12 10%; the arcs add cyan.",
 "Everything here is a light source; the white_light picture floods the screen green.",
 "The famous shout from the film, as a flash of green.",
 "Slime-like lettering, electricity.",
 "74 parts: two word pictures, 26 frame-light frames (878x518), 14 bolt frames (1132x537), a 30-frame arc (684x77), a light and a glow.",
 "Skeleton its_alive, 13 bones, one animation of 2.0 s. A larger skeleton, modifier_intro (88 bones, 75 slots, 'in' and 'out' of 2.33 s), names 109 pictures, among them the Frankie figure's parts: he walks on for the modifier (inference from the attachment names).",
 "Loose files; the frame of lightning is the same picture family as the intro panel's border.",
 "One shout, two uses: a single strong asset announces more than one feature.")
A["symbol-win-light"] = u(
 "Win light behind symbols",
 "Light layers used behind a winning high symbol.",
 "A dark green radial burst of rays and a cone of green light with sparks rising from a white base.",
 "Plain effect art.",
 "JPEG on black for additive blending.",
 "Measured: all green, #306106 75% and #0c1803 25%.",
 "Self-lit.",
 "A quick lift under a win.",
 "Light.",
 "Two files: light_fx_0002 at 4000x4000, far larger than its use needs, and bean_burst at 260x325.",
 "Scaled and turned by the symbol skeletons (inference; they are named in the high symbols' folder).",
 "Two loose JPEG files.",
 "A 4000x4000 texture for a glow behind a 290 px symbol looks like an oversight rather than a choice (inference).")
A["transition"] = u(
 "Screen transition",
 "The wipe between the base game and a bonus game.",
 "A teal Frankie head with a smirk, an orange lens flare, and black and white fade squares.",
 "The character's head reduced to one colour, like a stamp.",
 "The head is painted in teal monochrome with a pale outline; the flare is a JPEG on black.",
 "Measured: near-white #fefffe 34% (the fade square), dark red #6a1702 20% and orange #b44608 11% (the flare), teal #0b4342 9% and #138078 5% (the head).",
 "The flare bursts behind or through the head.",
 "A wink from the mascot between scenes.",
 "None in particular.",
 "Four files: head 332x346, flare 400x400, two fades 330x330.",
 "Skeleton transition, 5 bones, one animation of 1.73 s: the head grows over the screen while the fades cover the change (inference from the parts; the screens show the base game dimming before the bonus intro).",
 "Four loose files on a tiny rig.",
 "Cheap and on-theme: four small files cover every scene change.")
json.dump(A, open(sys.argv[1], 'w'), indent=1, ensure_ascii=False)
print(len(A))
