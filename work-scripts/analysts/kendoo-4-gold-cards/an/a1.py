import sys; sys.path.insert(0, sys.argv[2]); import lib
run = sys.argv[1]
CART_STYLE = "Stylised 3D-look toy mine cart: a short, wide tub on two small wheels with a round lamp on its front, drawn chunky and rounded, under a heap of faceted nuggets taller than the cart itself."
CART_RENDER = "Smooth render-like gradients with hard, clean edges and no outline; every plane has a bright rim, and a white-to-colour halo is drawn as its own soft layers behind the cart."
CART_LIGHT = "Lit from the top and top-left with strong specular highlights on metal and nuggets; the lamp and the halo are emissive and sit on additive slots."
CART_AMB = "A treasure about to spill: loud, glossy and inviting, the game's main promise shown as an object."
def cart(colour, word, feature, gem, extra=""):
    return {
        "title": f"{colour} cart ({feature} feature)",
        "role": f"One of the four large carts that stand in a row above the reel board in the base game (seen in the game screens); the {feature} label under it lights when the feature is in play. The rig's level names (lvl_0 to lvl_9) say the heap grows in ten steps; in the bonus the active carts stand gold at the left of the board (seen in the bonus screens).",
        "subject": f"A {word} metal mine cart with a glowing lamp, heaped with gold nuggets and {gem}. The same rig holds an all-gold version of the cart (parts named gold/…), which is what the bonus screens show.",
        "style": CART_STYLE, "rendering": CART_RENDER,
        "colour": f"{colour} body against yellow-gold nuggets with white highlights; the halo repeats the body colour.",
        "lighting": CART_LIGHT, "ambience": CART_AMB,
        "materials": f"Painted, riveted metal with a glossy enamel finish, polished gold nuggets, cut {gem}, a glass lamp.",
        "variants": "Ten fill levels (idle, win and impact for each, lvl_up between them), a pending and a trigger state at level 9, and a gold 'bg' version for the bonus game. The four carts share one construction and differ in body colour, gem and a few effect parts.",
        "motion": "Read from the motion sheet: in idle the heap and lamp shimmer and light sweeps pass; win flashes the whole cart in its colour; impact squashes the cart as a prize lands and the heap grows a step.",
        "construction": "A Spine rig of many small parts: the tub in pieces (trunk, bands, wheels, lamp), nuggets and gems as separate sprites added level by level, frame sequences for flashes, light sweeps and glow, and soft glow shapes on additive slots." + extra,
        "notes": "The game has no figure character on stage; these four carts take that place, which is why they are sorted under Characters here (a sorting decision of this run). Largest single part 262x158 px or smaller: the cart is built small and never shipped as one picture.",
    }
lib.write(run, "characters", {
    "red_cart": cart("Red", "red", "Expand", "red gems", " This rig also carries a second gold set (idle_bg2, win_bg2) not present in the green and blue rigs."),
    "blue_cart": cart("Blue", "blue", "Power", "blue diamonds"),
    "green_cart": cart("Green", "green", "Collect", "green emeralds"),
    "violet_cart": cart("Violet", "violet", "Multi", "violet crystals", " Like the red rig it has the second gold set."),
})
ROYAL_STYLE = "A fat slab-serif capital, extruded and bevelled, standing alone with no tile behind it."
def royal(ch, n):
    return {"title": f"Low symbol {ch}", "role": f"One of the five low-paying card symbols (10, J, Q, K, A) on the reels; the paytable page lists them together.",
     "subject": f"The character {ch} as a dark red, gold-rimmed block letter.", "style": ROYAL_STYLE,
     "rendering": "Flat-shaded faces with a gradient from red to dark maroon, a thin bright gold rim and a darker extrusion; crisp edges, no texture.",
     "colour": "Dark red and maroon body with a yellow-gold outline; the five royals share one colouring instead of one colour each.",
     "lighting": "Top-lit bevel; a small white star glint and thin light sweeps cross the rim during the win.", "ambience": "Quiet and uniform, so the picture symbols and the gold read first.",
     "materials": "Lacquered red enamel inside a polished gold rim.", "variants": "A static letter, a gold-outline copy and a plain copy used for the win flash; a blurred copy for spinning reels is in the symbols sheet.",
     "motion": "One win animation: the rim lights in segments (the sweep frame sequences) and a star glint passes.",
     "construction": f"{n} parts: the letter in three states, a star and five-frame sweep sequences cut to follow the letter's outline.", "notes": "All five royals are built the same way, which keeps the low symbols cheap: one treatment, five outlines."}
def tile(title, subject, tilecol, mats, n, extra=""):
    return {"title": title, "role": "A mid-paying picture symbol on the reels (paytable page 1).", "subject": subject,
     "style": "Stylised 3D-look object painting, chunky and slightly toy-like, set on a flat coloured square tile with a thin frame; the object overlaps the tile's edge a little.",
     "rendering": "Smooth gradients, soft painted reflections and small sharp highlights; clean silhouette, no outline.",
     "colour": f"The object in warm leather, brass and gold tones on a {tilecol} tile; each mid symbol has its own tile colour, so symbols are told apart by colour before shape.",
     "lighting": "Lit from the top-left with a warm rim; a small glint star and a light sweep are separate additive parts.", "ambience": "Friendly prospecting gear, clean and new-looking instead of worn.",
     "materials": mats, "variants": "A static copy and a motion-blurred copy in the symbols sheet; one win animation.",
     "motion": "One win animation of 1 s: the object lifts and tilts slightly while a sweep crosses it (read from the motion sheet).",
     "construction": f"{n} parts: tile background and frame, the object in a few pieces, shadow, star and sweep frame sequences." + extra, "notes": ""}
sym = {
 "sym1": royal("10", 14), "sym2": royal("J", 14), "sym3": royal("Q", 14), "sym4": royal("K", 14), "sym5": royal("A", 14),
 "sym6": dict(tile("Gold pan symbol", "A steel prospector's pan seen from above at an angle, with small gold stones in it.", "soft red-orange blur with no hard tile (the pan and the pickaxe have a glow patch instead of a framed tile)", "Brushed steel, gold grains, a few dark stones.", 30), role="A lower picture symbol on the reels (paytable page 1, pays with the pickaxe)."),
 "sym7": dict(tile("Pickaxe symbol", "A pickaxe with a steel head and a rope-wrapped wooden handle, set diagonally.", "soft red-orange glow patch with no hard tile", "Steel, wood, rope.", 12), role="A lower picture symbol on the reels (paytable page 1, pays with the gold pan)."),
 "sym8": tile("Satchel symbol", "A blue leather satchel with tan straps and a brass buckle, a few gold nuggets spilling from it.", "blue", "Dyed leather, brass, gold.", 42),
 "sym9": tile("Lantern symbol", "A brass miner's lantern with a lit orange flame, hanging from a chain.", "magenta-purple", "Brass, glass, flame.", 33),
 "sym10": tile("Helmet symbol", "A green miner's helmet with an orange brim band and a lit head lamp.", "green", "Painted metal, leather band, glass lamp.", 29),
 "sym11": tile("Donkey symbol", "The head of a grinning cartoon donkey with big teeth, turned three-quarters.", "red-orange", "Short fur, soft ears; a cartoon face with moving eyes.", 21, " The head is cut into ears, jaw, nose, crest, eyes and pupils, so the face can move.") | {"role": "The highest-paying regular symbol (paytable page 1: the only one that pays for two of a kind).", "ambience": "The comic relief of the set: the one face that jokes."},
 "sym12": {"title": "Wild: the miner", "role": "The Wild symbol; the paytable says it lands on reels 2 to 5 and substitutes for all but Bonus and Jackpot symbols. In the game screens it stacks down a reel.",
   "subject": "The head of a laughing, red-bearded miner in a red helmet with a lit lamp, wrapped in a ring of fire-like gold glow. He is the only human figure in the game.",
   "style": "Stylised 3D-look cartoon portrait, round and jolly, with big cheeks and a sculpted beard in large locks.", "rendering": "Smooth gradients with a hot rim light all round the silhouette; no outline, no tile.",
   "colour": "Orange-red beard and helmet inside a yellow-gold halo.", "lighting": "Lit by his own lamp and by the glow behind him; the halo, lamp flare and sparks are additive layers.",
   "ambience": "Warm and welcoming, a host figure.", "materials": "Sculpted hair, painted helmet metal, glass lamp, fire-like glow.",
   "variants": "Fall, idle and win animations; a blurred copy for spinning reels.", "motion": "Read from the motion sheet: on landing a burst flashes behind the head; in idle the face moves a little (brows, moustache, eyes are separate parts); the win throws sparks and a ring of rays.",
   "construction": "67 parts: the head, helmet, moustache halves, hair strands, brows, eyes and pupils, teeth and mouth as separate pieces, plus glow shapes, a noise frame sequence for the fire edge and spark sequences.", "notes": "With the donkey, the only symbol built as a face rig; everything else is an object."},
 "sym13_gold": {"title": "Bonus symbol: gold nugget", "role": "The Bonus symbol. The paytable says it lands on all reels and awards 1x to 5x the total bet, paid only in the Bonus Game; in play its value is written across it.",
   "subject": "A round, lumpy gold nugget with a bright rim.", "style": "Stylised, almost coin-like: a nugget simplified to a disc with soft facets so that a number reads on it.", "rendering": "Glossy gradients, a white-hot rim and a broad soft glow.",
   "colour": "Yellow gold with orange shadows.", "lighting": "Self-lit: the rim and a round glow behind are additive.", "ambience": "The unit of treasure; calm until collected.",
   "materials": "Polished gold.", "variants": "Collect, fall, fall_bg, idle and multi animations; values are drawn over it with the symbol_bit font.", "motion": "Falls in with a flash and a star; pulses when a multiplier lands on it; shrinks into a light when collected (animation names; frames read from the motion sheet).",
   "construction": "46 parts: one nugget picture, glow discs, rays, particle and glow frame sequences.", "notes": "The same nugget is the pile in every cart, so symbol, cart load and coin share one gold."},
 "sym13_jackpot": {"title": "Jackpot symbols: Mini, Minor, Major gems", "role": "The three Jackpot symbols; the paytable says they land on all reels and award the Mini, Minor or Major prize, paid only in the Bonus Game.",
   "subject": "A round faceted gem in three colours, green (Mini), blue (Minor) and violet-magenta (Major), each with its word across it (the words are in the symbols sheet).",
   "style": "Stylised cut gem, rounder and fatter than a real stone, with large simple facets.", "rendering": "Bright gradients per facet, white edge lines, and an outer glow in the gem's colour.",
   "colour": "Three saturated colours with white highlights: green, cyan-blue, magenta.", "lighting": "Lit from inside: facet lines and the halo are additive, and coloured flares cross the stone.", "ambience": "The rare prize among the gold: colder and sharper than everything around it.",
   "materials": "Cut crystal with a net of facet lines.", "variants": "One rig with mini, minor and major sets, each with collect, collect_jp, fall, idle and multiplier states.", "motion": "Read from the motion sheet: on collect the gem flares with rays in its colour and settles back.",
   "construction": "166 parts: three gem pictures, three facet nets, glows, rays, flares and long glow frame sequences per colour.", "notes": "The same three colours, with red, colour-code the four features; see the game reading."},
 "sym14": {"title": "Feature symbols: Expand, Power, Collect pots", "role": "The feature symbols of the Bonus Game. The paytable says the red Expand, blue Power and green Collect symbols land when their feature is active and start it.",
   "subject": "A small round pot of nuggets in red, blue or green with its word (EXPAND, POWER, COLLECT) on a band across the front.", "style": "The big carts reduced to a pot: a rounded bowl with a rim, drawn with the same toy-like volume.",
   "rendering": "Glossy gradients with rim light and a coloured halo.", "colour": "Body and halo in the feature's colour, gold load, white lettering with a dark stroke.", "lighting": "Rim-lit; rings, rays and flares in the feature colour are additive.",
   "ambience": "A small copy of the promise above the reels, landing on the board.", "materials": "Enamelled metal, gold, small gems.", "variants": "Three colours in one rig, 33 animations: collect, fall, idle and feature states per colour, including jackpot-collect versions.",
   "motion": "Lands with a ring and a burst of rays in its colour; the word plate flashes (a bright 'add' copy of each word is among the parts).", "construction": "133 parts: three pot bodies, front nugget rows, word plates in normal, bright and blurred copies, rings, rays, flares and sparks per colour.", "notes": "There is no purple pot here: the Multi feature acts through the multiplier tag instead (see multiplier)."},
 "multiplier": {"title": "Multiplier marker", "role": "The mark of the Multi feature on a symbol; the paytable shows x2, x3 and x5 tags placed on symbols.", "subject": "A white cart-shaped stroke, a magenta glow in the same shape, a gold ring, a star flash and particles. The number itself is drawn with the multi_bit font.",
   "style": "Effect shapes only.", "rendering": "Soft glows and thin bright lines.", "colour": "Magenta with orange and white.", "lighting": "All emissive.", "ambience": "A quick magic stamp.", "materials": "Light.", "variants": "Animations empty_cell, idle, loop, multiplier, start.",
   "motion": "", "construction": "8 parts; the drawn frame shows only a placeholder point because the number is put in by the game.", "notes": "The frame this tool drew for the unit is empty apart from the placeholder: the reading is from the parts."},
 "symbols-static": {"title": "Static symbol pictures", "role": "Flat copies of the symbols for reels at rest, from the symbols sheet.", "subject": "Eleven pictures; the sheet shows the donkey, the gold pan and the 10 first.", "style": "As the animated symbols.", "rendering": "Each symbol baked to one picture.", "colour": "",
   "lighting": "", "ambience": "", "materials": "", "variants": "One per regular symbol.", "motion": "", "construction": "11 sprites of about 141x121 px in one TexturePacker sheet.", "notes": "The reels show these; the skeleton takes over when a symbol wins (inference from the two sets existing side by side)."},
 "symbols-blur": {"title": "Blurred symbol pictures", "role": "Vertically blurred copies of the symbols for spinning reels.", "subject": "Nineteen pictures: the feature pots, the three gems, the nugget and regular symbols, each smeared downward.", "style": "", "rendering": "Baked motion blur.", "colour": "", "lighting": "", "ambience": "",
   "materials": "", "variants": "One per symbol.", "motion": "", "construction": "19 sprites in the symbols sheet.", "notes": "Blur is baked art, not a shader."},
 "symbols-glow": {"title": "Symbol glow patches", "role": "Soft coloured patches placed behind feature symbols.", "subject": "Three blurred rounded rectangles in blue, green and violet.", "style": "", "rendering": "Fully soft.", "colour": "", "lighting": "Emissive.", "ambience": "", "materials": "", "variants": "Three colours.", "motion": "", "construction": "3 sprites, 139x277 px.", "notes": "No red patch is in this sheet."},
 "symbols-text_holders": {"title": "Jackpot words on symbols", "role": "The words written across the jackpot gems.", "subject": "MAJOR, MINOR and MINI as rounded capitals with a coloured glow, each with a blurred copy.", "style": "Rounded heavy sans capitals.", "rendering": "White-to-colour fill, dark stroke, outer glow.", "colour": "Magenta for MAJOR, cyan for MINOR, green for MINI.", "lighting": "", "ambience": "", "materials": "", "variants": "Three words, sharp and blurred.", "motion": "", "construction": "6 sprites.", "notes": ""},
}
lib.write(run, "symbols", sym)
