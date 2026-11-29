# Writes analysis/<group>.json for the Zeus Power run from the readings below (written by Claude after opening
# every unit's sheet and the motion sheets named in the readings), adding to each the measured palette (art.json)
# and the skeleton facts (manifest.json). Same shape as the Locomotoro run's script.
#   python3 -I readings.py <run dir>
import json, os, sys

run = sys.argv[1]
art = {u["id"]: u for u in json.load(open(os.path.join(run, "art.json")))["units"]}
spines = {s["name"]: s for s in json.load(open(os.path.join(run, "manifest.json")))["spines"]}
F = ["title", "role", "subject", "style", "rendering", "colour", "lighting", "ambience", "materials", "variants", "motion", "construction", "notes"]
R = {}


def r(group, uid, *vals):
    assert len(vals) == 13, (uid, len(vals))
    R[uid] = (group, dict(zip(F, vals)))


def measured(uid):
    p = art[uid]["measured"].get("palette") or []
    return "Measured: " + ", ".join(f"{c['hex']} {round(c['share'] * 100)}%" for c in p[:4]) + "."


def skel(uid):
    s = spines.get(uid)
    if not s:
        return ""
    an = s["animations"]
    names = ", ".join(f"{a['name']} ({a.get('seconds', 0)} s)" for a in an[:8]) + (f" and {len(an) - 8} more" if len(an) > 8 else "")
    return f" Spine {s['version']} skeleton, {s['bones']} bones, {s['slots']} slots, {len(an)} animations as the file names them: {names}."


# ---------------------------------------------------------------- symbols
S = "symbols"
ROYAL = ("Chrome-violet bevelled capital with a pale pink-white face and a dark brown extruded back, no tile behind it.",
         "Glossy metallic gradient from pale pink-white to violet on the face, a thick dark brown extrusion and a thin violet rim; clean vector-like edges.",
         "Top light on the bevel; a white star glint and a sweep of light are the win effects.",
         "Quiet beside the painted gods and beasts, so the high symbols read first.",
         "Polished chrome or enamel with a purple tint (inference from the gradient).")
for uid, ch, n in [("sym1", "J", 13), ("sym2", "Q", 12), ("sym3", "K", 16), ("sym4", "A", 15)]:
    r(S, uid, f"Low symbol {ch}", "One of the four low-paying card symbols (J, Q, K, A) of the 5x4 reels.",
      f"The letter {ch} as a heavy slab serif capital.", ROYAL[0], ROYAL[1],
      "Pale magenta-white and violet over near-black brown; the four letters share one colouring.", ROYAL[2], ROYAL[3], ROYAL[4],
      "Separate shadow (sdw), plain letter, additive letter and short sweep sequences; the letter sits straight on the reel's purple strip.",
      "One win animation: a light sweep crosses the letter, its thick edge pieces flash and a star glint passes.",
      f"{n} parts: shadow, letter, additive copy, sweep frames, edge pieces (thick_*), star.",
      "All four royals are built the same way: one treatment, four outlines; there is no 10.")

r(S, "sym5", "Golden trophy cup", "Picture symbol on a purple tile (seen in the base game at rest).",
  "A two-handled gold cup with a lightning bolt on its bowl, on a violet tile.",
  "Painted 3D-look object centred on a square tile with a thin glowing frame.",
  "Soft painterly shading on a polished bowl; the tile is a radial violet glow; additive light ring behind the cup on a win.",
  "Gold and orange on vivid violet (#a902fd-range purple read from the sheet).", "Lit from above-left; bright speculars on the rim and the bolt.",
  "Prize and victory; Olympic trophy read through the Greek theme (inference).", "Polished gold.",
  "Bowl, handles, rim and a gold-tinted copy of each for the win flash.", "One win animation: the cup pops, a pink light ring and a glint run over it.",
  "21 parts: tile back, frame, ring, bowl pieces and their gold copies, lightning, star.", "")
r(S, "sym6", "Lightning coin", "Picture symbol on a green tile (seen in the base game at rest).",
  "A gold coin rimmed with a Greek-key band, a lightning bolt across its green enamel face, on an emerald tile.",
  "Painted 3D-look medallion on a square tile with a thin frame.", "Glossy enamel face, engraved meander rim, soft radial tile glow.",
  "Emerald green, gold and a red-orange bolt.", "Top light; a green light ring and a white flare on a win.", "Divine power as an object; the game's only green symbol.",
  "Gold, green enamel.", "Coin parts with separate rim, face, bolt and their glow copies.", "One win animation: the coin flips its bolt light and rings flash.",
  "18 parts: tile, frame, ring, coin rim and face, bolt, glows, star.", "")
r(S, "sym7", "Eagle", "Picture symbol on a blue tile (seen in the base game at rest).",
  "A white-headed eagle with gold wings raised, on a sky-blue tile.", "Painted 3D-look creature in a square tile with a thin blue frame.",
  "Painterly feathers, bright rim light on the wing edges, cut into separate wings, head, torso and gold trim for animation.",
  "Sky blue and cyan behind gold, brown and white.", "Back-lit by the tile glow; warm key light from the left on the head.",
  "Zeus's eagle (inference from the theme); proud and alert.", "Feathers, gold armour trim.",
  "Head, beak, eyes, eyebrow and wings as separate pieces.", "One win animation: the wings beat, the head turns and the eye blinks (from the bone layout; read from the sheet).",
  "21 parts: tile, frame, ring, wings, head, torso, beak and eye pieces, gold trim, star.", "")
r(S, "sym_8", "Pegasus", "Picture symbol on an orange tile (seen in the base game at rest).",
  "A white winged horse in gold armour, on a fiery orange tile.", "Painted 3D-look creature in a square tile with a thin orange frame.",
  "Painterly shading, cut into wings, mane, head, legs, armour and eyelids for animation.",
  "White and pink on orange-red, gold armour.", "Warm light from the tile behind; soft shading on the face.",
  "Mythic steed of Olympus; heroic.", "Feathers, horse hair, gold armour.", "Wings, mane, ears, eyelids as separate parts.",
  "One win animation: the wings flap, the mane and forelock sway and the eyes blink.",
  "25 parts: tile, frame, ring, wing left and right, mane, body, armour, leg, head, forelock, ears, eyelids, star.",
  "The file name has an underscore (sym_8) unlike the other symbols.")
r(S, "sym9", "Zeus (Wild)", "Wild and top symbol (5x 15.00 at bet 1.00, paytable page 1); it stacks on whole reels (seen in play).",
  "The head of Zeus: white-blue beard and hair, a gold crown, glowing pale eyes, crackling blue electricity.",
  "Painted character portrait, no tile; the hair and beard break out of the cell.",
  "Painterly blue-cyan hair in flowing locks, gold helmet with hard specular highlights, lightning sequences and shock-wave rings added in additive blend.",
  "Electric blue and cyan with gold.", "Self-lit by his own electricity, light from the right; hard white glints on the crown.",
  "Stern, powerful, storm-charged.", "Hair, gold metal, electricity.",
  "Face cut into head, helmet, beard, moustache, eyebrows, eyes, ears, nose and many hair locks; a big wild_pack burst of the same head exists apart.",
  "fall, idle and win: hair and beard locks sway, lightning arcs run and blue shock waves ring out.",
  "117 parts: a full puppet of the head plus light, wave and electricity sequences.", "")
r(S, "sym10", "Temple (Scatter)", "Scatter: three start 8 free spins and pay 2.00 at bet 1.00 (paytable pages 1 and 7).",
  "A golden Greek temple with columns, steps and a pediment, glowing from inside.", "Painted 3D-look building, no tile.",
  "Built from separate columns, walls, roof, steps and ceiling so it can rise and shine; light sweeps and a fire glow star on top.",
  "Orange and gold with near-white highlights.", "Glowing from within and from above; warm rim light round the columns.",
  "Sacred, triumphant.", "Gold, marble (inference: rendered as gold).", "Main and free-spins versions of fall and win.",
  "anticipation, fall, fall_fs, idle, win, win_fs: columns and roof light up, sweep frames cross, a ring and arcs of light rise.",
  "79 parts: walls, four columns, roof, steps, ceiling, glow copies, light and sweep sequences.", "")
r(S, "sym11", "Lightning orb (money symbol)", "The value symbol: a blue lightning ball carrying a cash value or a jackpot name (seen with 4.00, MAJOR, 5.00, 3.00 on reel 1).",
  "A sphere of blue plasma crossed by white lightning.", "Painted energy ball, no tile.",
  "A 30-frame looping ball, additive glows, orange and blue shock waves and a white starburst.",
  "Electric blue and cyan; orange shock rings on collect.", "Self-lit.", "Charged, crackling.", "Plasma, electricity.",
  "sym11_jp is the jackpot version of the same ball; the values are written over it with the number fonts.",
  "anticipation, collect, collect2, fall_bg, fall_mg, idle, idle2, multiply and win: the plasma turns, rings burst and dots fly.",
  "68 parts: ball frames, glows, shock waves, dots, flares.", "")
r(S, "sym11_jp", "Lightning orb, jackpot version", "The value ball when it carries a jackpot (MAJOR on reel 1 at rest).",
  "The blue plasma sphere of sym11, lighter and more cyan.", "As sym11.", "As sym11 without the orange shock waves.",
  "Cyan and light blue.", "Self-lit.", "As sym11.", "Plasma.", "Same nine animations as sym11.", "As sym11.",
  "40 parts.", "One part named in the skeleton is not in its atlas (render_spine reported 1 part not found).")
r(S, "sym12", "Zeus's fist orb (collector)", "The Zeus Power symbol of the bonus: landing it starts the six-cell wheel at the end of the bonus (paytable page 5); in play it sat at the board's left edge and blazed when it collected.",
  "A spinning fire vortex in a gold frame, a golden fist inside it gripping lightning.",
  "Painted 3D-look orb with heavy effects.", "Fist cut into hand, fingers and their glow copies; fire vortex sequences, rings and lightning strikes added in additive blend.",
  "Gold, orange and red; white-hot centre.", "Glowing from the centre outward.", "Explosive, the counterpart of the blue orb.",
  "Fire, gold metal.", "Main-game and bonus versions of fall, idle and the value states.",
  "Twelve animations (anticipation, collect_value_bg, fall_bg, fall_mg, idle, idle_bg, idle_value_bg, idle_value_mg, start_bonus, transition, win, win_bg): the fist clenches finger by finger, the vortex turns and lightning strikes.",
  "129 parts: vortex frames, rings, fist and finger pieces with glows, strike sequences.", "Ships in the folder sym13 (spines/symbol/sym13/sym12.*).")
r(S, "main-symbols", "Blurred spin symbols", "Motion-blurred copies used while the reels turn.",
  "The fist orb (sym13) and the eagle (sym7) in 28-frame blur sequences, and an empty sym0 frame.",
  "Same painting as the symbols, stretched with vertical blur.", "Frame sequences of soft blurred tiles.",
  "Orange, cyan and blue.", "As the symbols.", "", "", "Three sequences of 28 frames.", "Played while the reels spin.", "28 parts.", "")
r(S, "bonus-symbolNumbers", "Multiplier tags, small", "x2, x5 and x10 tags written on the bonus symbols.",
  "x2, x5, x10 in heavy rounded numerals.", "Display numerals with a thick outline.", "Gold-yellow face, red outline, dark red drop.",
  "Gold on dark red.", "Top highlight.", "", "", "Three values, each a 4-frame sequence.", "Short glint.", "4 parts.", "")
r(S, "bonus-multipliers", "Multiplier tags, large", "Bigger x2, x5 and x10 tags of the bonus.",
  "x2, x5, x10 lettering.", "As bonus-symbolNumbers, larger and brighter.", "Orange to gold face with a red rim.",
  "Orange, red and gold.", "Top highlight.", "", "", "Three values.", "4-frame glint.", "4 parts.", "")

# ---------------------------------------------------------------- characters
C = "characters"
r(C, "fake_collect", "Zeus's fist", "The game's mascot above the logo: a raised fist that grows in six power levels and strikes when the bonus collects (seen in violet above the logo in the base game).",
  "A clenched fist, violet chrome at level 1, crackling with gold lightning as it rises to level 6, where it turns gold.",
  "Painted 3D-look hand, glossy, with electricity in additive blend.",
  "The hand is cut finger by finger (thumb, pointer, middle, ring, little) in violet and gold versions with sweep and idle glow sequences.",
  "Violet and lilac at rest; orange-gold lightning; gold at level 6.", "Rim-lit in white and violet; lightning lights it from within at higher levels.",
  "Clenched power waiting to be released.", "Chrome-like violet metal, gold metal, electricity.",
  "Six levels; black and gold finger sets; lightning widens with each level (motion sheet).",
  "21 animations: an idle and an impact per level and evolutions from each level to the next and to level 6; the lightning arms lengthen level by level.",
  "219 parts: fingers and hand in two metals, sweep, electric, impact and lightning sequences.",
  "Sorted under Characters: the game has no full figure in its base game and the fist stands in for Zeus.")
r(C, "wild_pack", "Zeus apparition", "A large burst of Zeus's head (inference: the moment Wilds land or stack, from its name and start animations).",
  "The blue head of Zeus with his crown, inside a sun-burst of blue rays.", "Painted head in an energy burst.",
  "Head cut into face, helmet, hair locks, eyebrows, eyes, nose, ears; rays, glow rings and dots in additive blend.",
  "Cyan and blue only.", "Self-lit; the rays come from behind the head.", "Divine apparition.", "Hair, electricity, light.",
  "start (4.0 s) and start2 (2.83 s).", "The head grows out of a flash, holds in a ray burst and fades to a ring (motion sheet).",
  "59 parts.", "Six parts named in the skeleton are not in its atlas (render_spine reported them).")
r(C, "end_bonus_game", "Zeus of lightning", "The full figure of Zeus that rises over the board when the bonus game is triggered (seen in play, in blue, between the trigger spin and the BONUS GAME card; the file name says end_bonus_game).",
  "Zeus as a standing figure made of electricity, arms raised with lightning in both hands.",
  "Silhouette figure in light, no painted detail.", "Body cut into head, beard, shoulders, forearms, hands, hip, legs and loincloth in blue and gold copies; lightning and electricity sequences.",
  "Blue and cyan in one version, gold and orange-red in the other.", "Self-lit.", "Climactic, godlike.", "Electricity.",
  "Blue and gold versions, each for landscape and portrait.", "Each version: a spark, a flash, then the figure forms, raises its arms and flares (2.67 s, motion sheet).",
  "141 parts.", "The assembled frame shows the first flash, not the figure; the motion sheet shows it.")

# ---------------------------------------------------------------- backgrounds
B = "backgrounds"
BG = "A Greek colonnade open to the sky: tall columns either side, a stairway rising to a glowing horizon, temples on hills, clouds and broken rock in the foreground."
for uid, which, col, mood in [
    ("bg_horiz_main", "base game, landscape", "Sunset gold, orange and pink in the sky; violet columns, clouds and stones.", "Warm, heavenly sunset."),
    ("bg_vertical_main", "base game, portrait", "As the landscape picture: gold sky, violet stones.", "Warm, heavenly sunset."),
    ("bg_horiz_fs", "free spins, landscape", "Blue and violet night with a white-blue light at the horizon.", "Cool, stormy, nocturnal."),
    ("bg_vertical_fs", "free spins, portrait", "Cyan and violet with a white-cyan centre.", "Cool and electric."),
    ("bg_horiz_bonus_blue", "bonus game (blue), landscape", "Deep blue and black with a blue-white light at the horizon.", "Dark and charged."),
    ("bg_vertical_bonus_blue", "bonus game (blue), portrait", "Cyan and electric blue around a white centre.", "Charged."),
    ("bg_horiz_bonus_orange", "bonus game (orange), landscape", "Red, orange and black.", "Burning, ominous."),
    ("bg_vertical_bonus_orange", "bonus game (orange), portrait", "Orange and gold on black.", "Burning."),
]:
    r(B, uid, f"Backdrop: {which}", f"Full-screen backdrop of the {which}.", BG,
      "Painterly digital matte painting, symmetrical, with the vanishing point at the centre where the reels sit.",
      "Soft painted clouds and glow, simplified columns with smooth gradients, no fine texture; one flat picture.",
      col, "Back-lit from the horizon at the centre; columns in silhouette against it.", mood, "Marble, cloud, stone.",
      "Eight pictures: the same composition recoloured for base, free spins and two bonus colours, each in landscape and portrait.",
      "Still picture; motion comes from the rigs over it.", "1 picture of 1560x2144 px (measured).",
      "Read from the PNG; the landscape screen shows its middle band (seen in play).")
r(B, "background", "Energy portal", "An electric portal in the backdrop of the bonus (inference from its gate_open animation and the rest of the bonus art).",
  "A round blue energy gate edged with lightning, sparks and flares.", "Effect drawn in light.",
  "Additive frame sequences (portal, lightning, electricity), rings and glows.", "Electric blue and white.", "Self-lit.",
  "Mystic, charged.", "Energy.", "start, idle, gate_open, end.", "Opens from a spark into a ragged blue circle, idles with arcs of lightning, closes in a flash (motion sheet).",
  "87 parts.", "Sorted under Backgrounds as the file is; it is a scene effect, not a painting.")

# ---------------------------------------------------------------- logo
r("logo", "logo_anim", "ZEUS POWER logo", "Game logo above the jackpot plates (seen in the base game).",
  "ZEUS in jagged gold-yellow capitals over POWER in lilac-white capitals, with lightning around.",
  "Display lettering with thick bevels and extrusions.", "Gold path and bevel layers for ZEUS, violet path and bevel for POWER, additive lightning and shine sequences.",
  "Gold and orange over violet and white.", "Top light; shine sweeps cross each word.", "Bold, electric.", "Gold, chrome.",
  "Separate words so each can sweep.", "idle (3.0 s) with lightning crawling over the letters; impact (0.67 s).",
  "38 parts: word layers, bevels, glow, shine sequences, lightning, star.", "")

# ---------------------------------------------------------------- reels
RE = "reels"
r(RE, "main-reel", "Base reel frame", "The 5x4 reel window of the base game (seen in play).",
  "A rectangle of five dark violet columns in a thin silver-blue frame.", "Flat panel with a metallic edge.",
  "Vertical violet gradients separated by darker seams; light steel-blue bevel frame.", "Deep violet and indigo with a pale blue frame.",
  "Even; the frame has a soft highlight.", "Calm, so the symbols carry the colour.", "Steel or silver frame.", "As freespins-reel.", "", "1 picture.", "")
r(RE, "freespins-reel", "Free spins reel frame", "The reel window of the free spins.", "As main-reel, darker indigo.", "As main-reel.",
  "As main-reel.", "Dark indigo and navy with a pale blue frame.", "", "", "Silver frame.", "", "", "1 picture.", "Not reached in play.")
r(RE, "bonus-reel", "Bonus board pieces", "Parts of the bonus board: reel frames, grid, jackpot panel and the fist plate.",
  "Two reel frames (blue and orange pillars), a gold grid of dividers, a striped jackpot panel and round red plates with a lightning bolt.",
  "Painted UI pieces.", "Gradients and gold trim.", "Red, gold, blue and orange.", "", "", "Gold, lacquer.",
  "Blue and orange frames to match the two bonus colours.", "", "6 parts.", "")
r(RE, "reels_back", "Bonus cell back glow", "Coloured light behind bonus cells.", "Soft blue, cyan, orange and yellow arched shapes.", "Glow shapes.",
  "Blurred flat colour.", "Orange, blue, cyan, yellow.", "Self-lit.", "", "", "Blue and orange idles.", "idle_blue, idle_orange, transitions.", "4 parts.", "")
r(RE, "reels_top", "Bonus reel torches", "Flames that burn on top of the bonus reels.", "Blue or orange fire rising from two points.", "Effect.",
  "Frame sequences of fire, additive.", "Electric blue or orange.", "Self-lit.", "Ritual fire.", "Fire.", "Blue and orange.",
  "idle_blue, idle_orange and transitions: the flames flicker.", "64 parts.", "")
r(RE, "bonus_game_reel", "Bonus cell glow, blue", "The glowing back of a bonus cell.", "A cyan cell shape with sparks and a flare.", "Effect.",
  "Soft glow shapes.", "Cyan and blue.", "Self-lit.", "", "", "", "start, idle.", "4 parts.", "")
r(RE, "bonus_game_reel_red", "Bonus cell glow, orange", "As bonus_game_reel in orange.", "An orange cell shape with sparks.", "Effect.", "", "Orange and yellow.", "Self-lit.", "", "", "", "start, idle.", "4 parts.", "")
r(RE, "bonus-blocker", "Locked row tag", "Marks a locked row of the bonus board.", "Blue orb, fist orb and blue orb, an arrow and a padlock.", "Small icon composite.",
  "Painted icons.", "Blue, gold and orange.", "", "", "", "", "", "1 part.", "")
r(RE, "block_panel", "Bonus row panel", "A panel that covers or names a bonus row (inference from its start, idle and end states).",
  "A long red glass bar with gold lightning-bolt ends.", "Painted UI.", "Red glass, gold frame, glow plates.", "Red and gold.", "Self-lit glow.", "", "Glass, gold.",
  "Two idle states.", "start, idle, idle2, end and transitions.", "8 parts.", "")
r(RE, "mini_bonus_game", "Power wheel board", "The six-cell board of the Power bonus (Zeus Power feature on paytable).",
  "A round gold frame with six round windows around a dark centre, a Greek-key band inside.", "Painted ornament.",
  "Gold rings with bevels, dark brown fill, a shadow disc.", "Gold and brown.", "Top light on the gold.", "Ceremonial.", "Gold.", "",
  "start, idle, gate_open, end.", "5 parts.", "Seen in play (MIDI and value orbs in its windows, then full).")
r(RE, "center", "Power wheel centre", "The centre of the power wheel, a gate that opens to a fire or lightning core.",
  "A gold disc with a lightning bolt that splits to show blue lightning or an orange fire vortex.", "Painted 3D-look mechanism.",
  "Gold gate halves, spoke frame, vortex and plasma sequences.", "Gold, blue and orange.", "Glowing core.", "Charged.", "Gold, plasma, fire.",
  "Closed, open (blue) and full (orange) states.", "gate_open, gate_open_full, idle_close, idle_open, idle_open_full, multiplier (motion sheet).",
  "79 parts.", "Seen in play: closed with the bolt, then the fire core with x3 and the 138.00 total.")
r(RE, "bar_all", "Wheel connectors", "Y-shaped bars that link cells of the power wheel as it fills (inference from its six numbered levels).",
  "A three-armed glowing bar.", "Effect.", "Frame sequences.", "Cyan or gold.", "Self-lit.", "", "", "Six levels in cyan and gold.",
  "18 animations: a loop, a gold loop and a transition per level.", "40 parts.", "")

# ---------------------------------------------------------------- celebrations
CE = "celebrations"
r(CE, "big_win", "Big win titles", "Big win banners in eight rising tiers.",
  "THUNDER WIN and the words FLASH, STORM, DIVINE, MYTHIC, BONUS, TOTAL and ROYAL JACKPOT, with golden fists and fire rings.",
  "Heavy display lettering with bevels, extrusions and glows.", "Gold-yellow faces with red extrusions; violet-white for WIN; shock-wave rings and flares.",
  "Gold, red and orange with violet and blue accents.", "Lit from the front; white glow behind.", "Loud, triumphant.", "Gold, fire, electricity.",
  "Eight tiers (lvl_1 to lvl_8).", "Each tier: start, loop, end.", "99 parts.", "BONUS WIN 31.54 and 190.25 seen in play, with the fist and flying coins; THUNDER WIN tiers not reached.")
r(CE, "bigwin_nice_great", "Big win burst", "The energy burst behind big win titles.", "A blue or orange electric flash.", "Effect.", "Additive electricity sequences and glows.",
  "Blue or orange.", "Self-lit.", "", "Electricity.", "Blue and red loops, versions for tiers 6-7 and 8.", "loop_b, loop_b_el, loop_r, loop_r_el, loop_r_lvl6-7, loop_r_lvl8.", "81 parts.", "")
r(CE, "nice_great", "NICE and GREAT", "Small win titles.", "NICE in violet and white, GREAT in gold and red, on a blue flash.", "Display lettering.", "Gradients with glow.",
  "Violet, gold, red, blue.", "", "", "", "Two words.", "great, nice, loop.", "46 parts.", "")
r(CE, "bigwin-coin", "Big win coins", "Coins flying in big wins.", "A gold coin with a lightning bolt.", "3D-look.", "30-frame turn.", "Gold and brown.", "", "", "Gold.", "", "The coin turns.", "30 frames.", "")
r(CE, "jackpot_popup", "Jackpot orb burst", "The blue lightning ball that announces a jackpot.", "A plasma sphere with arcs.", "Effect.", "Ball frames and electricity sequences.",
  "Cyan and blue.", "Self-lit.", "", "Plasma.", "Plain and multiplier starts.", "start, start_multiplier.", "117 parts.", "Not reached in play.")
r(CE, "jackpots_panel_landscape", "Jackpot plates, landscape", "The plates ROYAL, GRAND, MAJOR, MIDI, MINOR, MINI at the left of the screen (seen in play).",
  "Bevelled plates with lightning-bolt ends and coloured names.", "Painted UI plates.", "Gold frames, coloured glass, name lettering, additive win fire.",
  "Gold, red, magenta, cyan, teal and green: one colour per jackpot.", "Top light.", "Rich.", "Gold, glass.", "Five jackpots plus ROYAL.",
  "19 animations: statics, levels and a win and win-fire per jackpot.", "60 parts.", "")
r(CE, "jackpots_panel_portrait", "Jackpot plates, portrait", "As the landscape plates for the portrait layout.", "As jackpots_panel_landscape.", "As landscape.", "As landscape.",
  "As landscape.", "", "", "", "", "19 animations.", "52 parts.", "Portrait layout not captured.")
r(CE, "main-jackpots", "Jackpot plates (flat)", "Flat pictures of the jackpot column in both orientations.", "The stacked plates ROYAL, GRAND, MAJOR, MIDI, MINOR, MINI.",
  "Painted UI.", "", "Gold, red, violet, teal.", "", "", "", "Vertical and horizontal.", "", "2 parts.", "")
r(CE, "titles", "Jackpot titles", "Titles of a jackpot award.", "GRAND, MAJOR, MIDI, MINOR, MINI in heavy lettering.", "Display lettering with strokes and glows.", "",
  "Orange, magenta, blue, teal, green.", "", "", "", "One per jackpot.", "grand, major, midi, mini, minor.", "21 parts.", "Not reached in play.")
r(CE, "feature_preview", "Opening feature card", "The card shown when the game opens: free spins, the bonus game and the ROYAL JACKPOT 10000x.",
  "The ZEUS POWER logo over three panels: FREE SPINS with symbols, the bonus board with the power wheel, ROYAL JACKPOT 10000x.",
  "Composite of the game's own art.", "Many layers, lightning and glow sequences.", "Cyan, blue and gold.", "", "Promise.", "", "Landscape and portrait.",
  "blue_landscape, blue_portrait (8.0 s).", "372 parts.", "")
r(CE, "intro_bonus", "BONUS GAME card", "Card that opens the bonus game.", "BONUS GAME title, the board and wheel, a 40 counter and ROYAL JACKPOT 10000x.",
  "Composite.", "", "Gold, red, blue.", "", "", "", "Blue and red, landscape and portrait.", "4.33 s each.", "123 parts.", "18 parts named in the skeleton are not in its atlas.")
r(CE, "start_bonus_game", "Bonus start strike", "The strike that starts the bonus.", "The golden fist with ZEUS POWER and lightning in a fire burst.", "Effect.", "",
  "Gold and orange.", "", "Explosive.", "", "", "start (3.0 s).", "49 parts.", "")
r(CE, "intro_mg_to_fs_anim", "8 FREE SPINS card", "Card that opens the free spins.", "8 FREE SPINS over the symbols: Zeus, temple, orbs, fist, pegasus, eagle, coin, cup.",
  "Composite.", "", "Gold, red, blue.", "", "", "", "Landscape and portrait.", "start, loop, end.", "30 parts.", "Not reached in play.")
r(CE, "add_fs", "FREE SPINS banner", "Banner for added free spins.", "FREE SPINS lettering.", "Display lettering.", "", "Gold and red.", "", "", "", "", "start, loop, end.", "8 parts.", "Free spins not reached in play.")
r(CE, "freespins-extraNumber", "Extra spins numbers", "+8 and +3.", "Numbers.", "Display.", "", "Gold and red.", "", "", "", "", "", "2 parts.", "")

# ---------------------------------------------------------------- effects
E = "effects"
r(E, "anticipation", "Reel anticipation", "Fire around a reel when a feature may come.", "A tall frame of gold fire.", "Effect.", "30-frame sequence.", "Orange and gold.", "Self-lit.", "Tension.", "Fire.", "", "start, loop.", "30 parts.", "")
r(E, "anticipation_1x1", "Cell anticipation", "Fire around one cell.", "A square frame of gold fire.", "Effect.", "30 frames.", "Orange and gold.", "", "", "Fire.", "", "loop.", "30 parts.", "")
r(E, "anticipation_circle", "Orb anticipation", "Blue ring around an orb.", "A ring of blue electricity.", "Effect.", "30 frames.", "Blue.", "", "", "Electricity.", "", "loop.", "30 parts.", "")
r(E, "winframe", "Win frame", "Frame around a winning symbol.", "A square frame of gold fire.", "Effect.", "44 frames.", "Orange and gold.", "", "", "Fire.", "", "win.", "44 parts.", "")
r(E, "glow_reel_wp", "Wild reel glow", "Blue glow around a reel of Wilds (inference from wp: wild pack).", "A rectangle of blue energy.", "Effect.", "", "Blue.", "", "", "Energy.", "", "loop.", "22 parts.", "")
r(E, "fx_loop", "Blue flash", "A blue electric flash.", "A burst with arcs.", "Effect.", "", "Blue and cyan.", "", "", "Electricity.", "", "loop.", "40 parts.", "")
r(E, "fx_top", "Fire ring burst", "Gold ring burst above the wheel.", "A ring of gold rays.", "Effect.", "", "Gold and orange.", "", "", "Fire.", "", "gate_open_full, multiplier.", "63 parts.", "")
r(E, "lightning", "Lightning bolt", "A bolt that strikes down.", "A golden lightning bolt with an impact.", "Effect.", "", "Gold.", "", "", "Electricity.", "", "lightning.", "34 parts.", "")
r(E, "reels_fx", "Board transition", "Transition of the bonus board.", "A gold ring opens into a gold square.", "Effect.", "", "Gold and orange.", "", "", "Fire.", "", "landscape, portrait.", "9 parts.", "4 parts named in the skeleton are not in its atlas; the first frame is empty.")
r(E, "explosion_main", "Explosion", "A burst.", "A star of orange rays.", "Effect.", "", "Orange.", "", "", "Fire.", "", "explosion.", "3 parts.", "")
r(E, "explosion_bonus", "Bonus explosion", "A burst with rings.", "Orange rays and shock rings.", "Effect.", "", "Orange.", "", "", "Fire.", "", "explosion.", "17 parts.", "")
r(E, "trails_main", "Fire trails", "Trails that carry values in the base game.", "A streak of fire.", "Effect.", "", "Orange and red.", "", "", "Fire.", "", "One animation per path.", "26 parts.", "")
r(E, "trails_bonus", "Bonus trails", "Trails in the bonus.", "A streak of fire.", "Effect.", "", "Orange.", "", "", "Fire.", "", "One per path.", "17 parts.", "")
r(E, "trails_wheel", "Wheel trails", "Trails to the power wheel.", "A streak of fire.", "Effect.", "", "Orange.", "", "", "Fire.", "", "trail1 to trail6.", "27 parts.", "")
r(E, "shaker_fist", "Screen shake", "Control rig.", "No picture.", "", "", "", "", "", "", "", "shaker1 to shaker6.", "2 parts.", "")
r(E, "comet_popup_wiggle", "Wiggle", "Control rig.", "No picture.", "", "", "", "", "", "", "", "wiggle.", "1 part.", "")

# ---------------------------------------------------------------- ui
U = "ui"
r(U, "buy_bonus_only", "Bonus buy cards", "The cards of the shop.", "BONUS (blue) and POWER BONUS (orange) cards with the board and 6x.", "Painted cards.", "", "Blue, orange, gold.", "", "", "", "Three buy states.", "start, idle, buy, end per card.", "142 parts.", "")
r(U, "respin_panel", "Respin counter", "The 1-2-3 respin counter.", "A gold panel with three red cells.", "Painted UI.", "", "Gold and red.", "", "", "", "Levels 0 to 3.", "12 animations.", "39 parts.", "")
r(U, "collect_panel", "Collect panel", "Panel of collected value.", "A red glass bar with gold bolt ends.", "Painted UI.", "", "Red and gold.", "", "", "", "", "start, idle, collect, end.", "12 parts.", "")
r(U, "paytable", "Paytable pictures", "Pictures used in the paytable pages.", "Feature diagrams: rows unlocking, free spins, Zeus Power feature, jackpots, buy and gamble options.", "Composites of game art.", "", "Blue and gold.", "", "", "", "", "", "23 parts.", "")
r(U, "button", "Gamble toggle", "Toggle buttons of the gamble and gold bet.", "Green, blue, grey and orange pill buttons.", "Flat UI.", "", "Green, blue, grey, orange.", "", "", "", "Many states.", "25 states.", "32 parts.", "")
r(U, "chance", "CHANCE label", "Label of the shop's Chance option.", "CHANCE lettering.", "Display.", "", "Violet and white.", "", "", "", "", "loop.", "3 parts.", "")
r(U, "shop_gamble", "GAMBLE label", "Label of the gamble option.", "GAMBLE lettering.", "Display.", "", "Violet and white.", "", "", "", "", "loop.", "3 parts.", "")
r(U, "shop_pop_up", "Shop popup effects", "Effects of the shop window opening.", "Flares and a ring.", "Effect.", "", "Orange.", "", "", "", "", "start, loop, end.", "5 parts.", "")
r(U, "main-shop_popup", "Shop buttons", "Play and close buttons of the shop.", "White arrow and cross.", "Flat UI.", "", "White.", "", "", "", "", "", "2 parts.", "")
r(U, "gamble", "Gamble wheel parts", "Pointer and dots of the gamble wheel.", "An arrow and dots.", "Flat UI.", "", "Orange.", "", "", "", "", "", "6 parts.", "")
r(U, "wheel", "Gamble wheel", "The gamble wheel.", "A green or red disc in a gold ring.", "UI.", "", "Green and red.", "", "", "", "", "loop, loop_inactive, win.", "14 parts.", "")
r(U, "gamble_popup", "Gamble window", "The blue window of the gamble.", "A blue panel.", "UI.", "", "Blue.", "", "", "", "", "start, loop, end.", "6 parts.", "")
r(U, "gamble_only", "Gamble bar", "The gamble option bar.", "A blue bar.", "UI.", "", "Blue.", "", "", "", "", "loop.", "2 parts.", "")
r(U, "mini_gamble", "Mini gamble bar", "Dark bar of the gamble offer.", "A dark bar.", "UI.", "", "Black.", "", "", "", "", "start, loop, end.", "2 parts.", "")
r(U, "gamble_load", "Gamble loader", "Loading dots.", "Dots.", "", "", "Red.", "", "", "", "", "loop.", "1 part.", "")
r(U, "preloader-progress_bar", "Loading bar", "The loading bar.", "A blue line.", "Flat.", "", "Blue.", "", "", "", "", "", "3 parts.", "")
r(U, "postloader-progress_bar", "Second loading bar", "A bar after loading.", "A cyan line.", "Flat.", "", "Cyan.", "", "", "", "", "", "3 parts.", "")

# ---------------------------------------------------------------- typography
T = "typography"
for uid, what in [("big_win_popup", "big win amounts"), ("blue_sphere", "values on the lightning orbs"), ("collect_panel_font", "the collect panel"),
                  ("jp_grand-mini", "the GRAND to MINI plates"), ("jp_royal", "the ROYAL plate"), ("progress_ball", "progress counts"),
                  ("royal_progress", "the ROYAL progress, with a slash")]:
    r(T, uid, f"Number font: {what}", f"Bitmap font for {what}.", "Digits 0 to 9 with comma and point.",
      "Heavy rounded numerals with a stroke and extrusion.", "Gradient faces with a dark outline.", "", "Top highlight.", "", "",
      "One font per use.", "", "1 page with a glyph table.", "")
r(T, "main-textHolders", "Jackpot names", "Names on the jackpot plates and orbs.", "MAJOR, MINOR, GRAND, MIDI, MINI.", "Heavy rounded lettering with a dark outline.", "",
  "Magenta, teal, orange, blue, green.", "", "", "", "Five names.", "", "5 parts.", "MAJOR seen on an orb in play.")

out = {}
for uid, (group, d) in R.items():
    assert uid in art, uid
    d["colour"] = (d["colour"] + " " + measured(uid)).strip()
    d["motion"] = (d["motion"] + skel(uid)).strip()
    out.setdefault(group, {})[uid] = d
missing = [u for u, x in art.items() if x["category"] != "provider-ui" and u not in R]
print("missing", missing)
os.makedirs(os.path.join(run, "analysis"), exist_ok=True)
for g, d in out.items():
    json.dump(d, open(os.path.join(run, "analysis", g + ".json"), "w"), indent=1, ensure_ascii=False)
print({g: len(d) for g, d in out.items()})
