import json, sys
out = sys.argv[1]
F = "title role subject style rendering colour lighting ambience materials variants motion construction notes".split()
def U(*v):
    assert len(v) == len(F), len(v)
    return dict(zip(F, v))
d = {}
d["static_sym"] = U(
 "Reel symbols (stills)",
 "The still picture of every reel symbol and the logo, 20 frames in one sheet. The real screens show eleven of them on the 5x3 reels (cones, toolbox, the three pigs, the hard hat, the deed, K, J, A and Q), each in a cell of about 144 px at 1280x720 on a see-through dark window.",
 "A rolled DEED with a red seal, a gold hard hat with a pig badge (with and without its glow backing), three houses (brick mansion, log cabin, straw hut), the wolf in a gold frame, a wooden toolbox, a pair of traffic cones, three pigs (a boss in a suit on an orange backing, a worker in a blue cap and dungarees carrying an axe, a piglet in a green cap lying on a hay bale), and six royals: 9, 10, J, Q, K, A. The logo and a 3x3 blank are in the same sheet.",
 "Cartoon building-site take on the Three Little Pigs. Pigs and wolf are rounded mascots with large heads and clear expressions; the houses are doll's-house fronts; tools are chunky and simplified; royals are heavy serif letters with one small ornament each (crowns on Q and K, a shield on J, a gem on A).",
 "Smooth digital painting with airbrushed gradients, a darker outline and a pale rim so each picture lifts off the dark reel backing. Detail sits in the faces, the brickwork and the hat badge. The hat, the wolf and the boss pig carry a square backing; the other pictures are cut to their silhouette.",
 "Measured over the sheet: gold and orange lead (#f9dd0c 14%, #f7c74e 6%, #e59a0c 6%), then brick red (#750f05 10%, #b1230a 4%). All six royals are one emerald green with a silver-blue rim, so value in the set is carried by subject and by gold, not by letter colour. Vivid (saturation 68%) and high contrast (0.85).",
 "Top light on most pieces (8 of 11 measured), with hot white highlights on the hat and an orange glow behind it. The wolf is lit cool from the front against a blue backing.",
 "Bright, friendly and busy: a children's-story cast on a work site, with the gold hat shouting loudest.",
 "Glossy moulded plastic for the hard hat, parchment and wax for the deed, brick, logs and straw for the houses, painted wood for the toolbox, soft matte skin and cloth for the pigs, fur in broad locks for the wolf, enamelled metal for the royals.",
 "The hat in two states (sym_hat with its glow backing, sym_hat_withoutbg). The three pigs are named pig_one, pig_two and pig_three by the files. The three houses appear here as symbols and again, larger and animated, in the houses rig.",
 "None in this unit: these are stills. The hat, the deed and the wolf have a skeleton of their own (symbol, symbolanimations). The client ships no skeleton for the pigs, tools or royals; how they show a win was not seen (the one spin played had no win).",
 "One 'Red 7 Exporter' sprite sheet on one page, 20 frames from 106x117 (the 9) to 236x192 (the brick house), trimmed and stored with an untrimmed size of 236x236, so a cell is about 236 px at the shipped desktop size. The logo frame is 933x371.",
 "Premium symbols are told apart from royals by three things at once: gold or red, a glowing backing, and size. The base-game screen confirms it: the hard hat fills and overflows its cell while K, J, A and Q sit small in theirs.",
)
d["symbol"] = U(
 "Hard hat, deed and wolf symbol rig (base set)",
 "The animated versions of the three special symbols on the reels: the hard hat (sym12 in the animation names), the deed and the wolf. The client's text calls the hat HARD HAT and names a BONUS symbol that triggers the Money Mansion feature; that the deed is that BONUS symbol is inference from its animation names.",
 "A large gold hard hat with a round pig badge (bighat, 935x899), a medium hat (336x336), the DEED scroll as frame sequences with and without a backing, the wolf symbol as a 27-frame sequence that ends on a howl against a full moon, and the rings, swirls, sparks and dotted red and orange backings that go with them.",
 "The same cartoon as the stills, with flat hand-drawn fire swirls and glow outlines layered on.",
 "Painted objects with gloss highlights; effects are flat shapes with soft glow (a crescent swirl of flame, thin rings, a burning outline in the deed's shape). The square backings are a halftone dot pattern over red and over orange.",
 "Measured: orange #f8ad0a 27%, deep orange #e05a0a 18%, near-white #f2f9f5 16%, yellow #fef90b 9%; 75% warm. The wolf frames bring the only blue (#2d3a58).",
 "Top light on the hat with a white hot spot on its crown; the deed is lit evenly; glows are separate layers (bighat_glow, pig_pulse, ring).",
 "Hot and loud: every special symbol is announced with fire or gold light.",
 "Glossy plastic (hat), parchment with a wax seal and ribbon (deed), fur (wolf), flame drawn as flat graphic shapes.",
 "The hat at two sizes (hat 336 px, bighat 935 px; the client's text names MEGA HAT 2x2, 3x3 and 3x5) and as an 18-frame spin (hat_spin). The deed with a backing, without one, and as a glowing outline. The dotted backing in red and in orange.",
 "From the skeleton file (Spine 4.1.24, 62 bones, 61 slots, 11 animations): sym12_land 3.0 s, sym12_land_fs 1.25 s, sym12_land_megahat 2.5 s, three win animations of about 2.0 s, deed 1.8 s, deed_anticipation 0.4 s, deed_with_fire_loop 1.2 s, wolf 1.25 s. The fire swirl is 34 drawn frames, the deed 33, the wolf 27. No frame of the rig is shown: the project's drawing tool does not read Spine 4.1 correctly.",
 "One skeleton with its atlas on 8 pages, 193 named parts. The deed, the wolf, the hat spin and the swirls are frame sequences played inside the rig; the hat itself is a still with glow, pulse and blink layers.",
 "Two rigs carry the same name (hat&deed_sym) in two folders, symbol and symbolanimations; this is the one the manifest calls Game.Symbol.Spine. The prepared files keep them apart.",
)
d["symbolanimations"] = U(
 "Hard hat, deed and wolf symbol rig (longer deed)",
 "A second copy of the special-symbol rig, the one the manifest calls Game.Symbol.Animation and loads with the main slot. It differs from the base set in the deed: a longer landing sequence with a red sunburst backing.",
 "The same hard hat at two sizes, pig badge, swirls, rings and wolf frames as the symbol rig; the DEED scroll here has 76 frames (33 there), in some of which it stands on a red and gold sunburst card.",
 "As the symbol rig: glossy cartoon objects with flat graphic fire.",
 "As the symbol rig. The deed's sunburst backing is flat red rays with a gold edge.",
 "Measured: near-white #f0f9f9 29%, orange #f8ad0a 18%, deep orange #e0590a 13%, yellow #fef90c 6%, the wolf's light blue #afd0ec 4%. Cooler than the base set (63% warm against 75%) because the longer deed sequence adds white parchment.",
 "Top light and separate glow layers, as in the symbol rig.",
 "The same heat as the symbol rig, with a more showy deed.",
 "Plastic, parchment, wax, fur and flat flame, as in the symbol rig.",
 "The deed in three sequences: 76 frames with backing, 23 without, 29 as a burning outline.",
 "From the skeleton file (62 bones, 61 slots, 11 animations): deed 3.6 s (1.8 s in the other copy), deed_land 0.8 s in place of deed_anticipation, the hat and wolf animations at the same lengths as the symbol rig. Not seen on a real screen.",
 "One skeleton, atlas on 11 pages, 250 named parts. Same bones and slots as the symbol rig.",
 "Two near-identical rigs are shipped where one with one more animation would do. It reads as a late change to the deed kept beside the earlier version (inference).",
)
d["houses"] = U(
 "Houses and frames rig",
 "The three little pigs' houses and the frames that stand for them on the reels during the features. By the client's text, a hard hat that lands in a feature adds a STRAW frame to its position or upgrades it to STICK and then BRICK, and at the end each frame becomes its house and reveals a prize.",
 "A straw hut, a log cabin and a brick mansion, each about 300 to 352 px, each with a build-in and a blown-away sequence; three frames to match (plaited green straw tied with blue cord, red-painted planks nailed at the corners, gold bricks with a star sparkle); three tile backings (bricks lit orange, purple planks, red straw weave) and glow and pulse outlines in yellow, cyan and magenta.",
 "Doll's-house fronts drawn head-on, with the material exaggerated so each reads at a glance. The blow-away frames break the house into flying planks, straw and dust.",
 "Painted with fine texture inside (brick courses, log ends, straw strands), a coloured rim light round each house (yellow on brick, blue on wood, magenta on straw) and smoke puffs drawn as soft grey-beige clouds.",
 "Measured over the unit: straw and wood tans (#8d7d52 17%, #c1b79a 12%) and dark brick red (#49131c 13%); hues split between red 31%, orange 25%, yellow 25% and green 11%. Each tier has its own glow colour: magenta straw, cyan stick, yellow brick.",
 "Light from the top left on the houses (9 of 11 measured); the brick mansion's windows are lit from inside.",
 "Storybook and cosy, with comic destruction.",
 "Straw, cord, logs, painted planks with nail heads, brick, gold brick.",
 "Three tiers on one rig: straw, stick (the files say both stick and wood) and brick, each as frame, glow, pulse, backing and house.",
 "From the skeleton file (53 bones, 56 slots, 11 animations): straw_in, stick_in and brick_in 1.0 s each; Straw_house_in and Wood_house_in 1.0 s, Brick_house_in 2.3 s; the three house_out animations 1.0 to 1.3 s; brick_loop 0.8 s. House building and destruction are drawn sequences of 23 to 24 frames. Not seen on a real screen.",
 "One skeleton, atlas on 5 pages, 179 named parts. House parts share a canvas (302x303 for straw and wood, 352x351 for brick), so tiers swap part for part.",
 "The same three houses are the reel stills, the paytable pictures and, in the big-win rig, what the wolf blows down: one set of paintings reused four times.",
)
d["coin"] = U(
 "Jackpot coins and counter rig",
 "Coins and labels for the jackpot awards and the free-spin counter, loaded with the main slot (manifest name Game.Jackpot.Animation).",
 "Three gold coins with beaded rims: one stamped with a house, one with a pig's face, one with a spoked wheel; coin edge pieces for a turning coin; MINOR BONUS and MINI BONUS lettering; an orange striped counter plate with a glow version; star sparkles, a white ring of fire and a shine bar.",
 "Toy-bright cartoon gold with thick embossed line art; lettering in the tier colours used across the game.",
 "Smooth gradients with a stepped highlight band across each coin; lettering is fat, outlined and bevelled with a white rim.",
 "Measured: orange gold #f5b32b 16%, pale gold #fae878 9%, deep orange #d8700f 8%, with white and grey from the sparkle and ring layers. MINOR is green over blue, MINI magenta over blue-violet.",
 "Top light on the coins; sparkle and glow as separate additive layers.",
 "Rewarding and shiny.",
 "Polished gold, enamel-like lettering, a plastic-looking striped plate.",
 "Three coin faces on one coin; Mini and Minor labels (Major and Grand have animations in the file but no label picture in this atlas).",
 "From the skeleton file (20 bones, 24 slots, 11 animations): jackpot_mini, jackpot_minor, jackpot_major, jackpot_grand and jackpot_wheel 3.3 s each, the mini and minor intros 2.7 s, coin rings 2.5 s, fs_counter_anim 1.7 s, particle_coin 1.3 s. The sparkle is a 30-frame sequence, the fire ring 17. Not seen on a real screen.",
 "One skeleton, atlas on 3 pages, 60 named parts. The coin turns by swapping front, back and two edge pieces (coin-side-round, coin-side-straight) rather than by a 3D model.",
 "The spoked-wheel coin and a jackpot_wheel animation suggest a wheel award carried over from the earlier Huff N' Puff games (inference); the client's text for this game still names a WHEEL FEATURE in its Buy Pass lines.",
)
json.dump(d, open(out + "/symbols.json", "w"), indent=1, ensure_ascii=False)
print(len(d))
