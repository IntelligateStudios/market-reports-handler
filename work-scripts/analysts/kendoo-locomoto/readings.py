# Writes analysis/<group>.json for the Locomotoro run from the readings below (written by Claude after opening
# every unit's sheet), adding to each the measured palette (art.json) and the skeleton facts (manifest.json).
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


S = "symbols"
LOW = "Fat bevelled capital in dark gold-brown with a light cream rim, no tile behind it."
for uid, ch in [("sym1", "10"), ("sym2", "J"), ("sym3", "Q"), ("sym4", "K"), ("sym5", "A")]:
    r(S, uid, f"Low symbol {ch}", "One of the five low-paying card symbols (10, J, Q, K, A); the paytable's page 2 lists them at 1.00 for five.",
      f"The character {ch} as a heavy serif letter.", LOW,
      "Flat dark face with a narrow cream-to-gold bevel and a black drop shadow; crisp edges, no texture.",
      "Near-black face with warm cream and tan rims; the five letters share one colouring.",
      "Top-lit bevel; one white star glint is the only light effect.", "Quiet and uniform, so the western picture symbols read first.",
      "Dark lacquer inside a brushed brass rim (inference from the rim's gradient).",
      "Four copies: shadow, gold, plain and an additive copy for the win flash; a blurred spin copy sits in the main-symbols sequences.",
      "One win animation: the additive copy flashes over the letter and a star glint passes.",
      "5 parts: shadow, plain letter, gold letter, additive letter, star.", "All five royals are built the same way: one treatment, five outlines.")

r(S, "sym6", "Wanted poster", "Lowest picture symbol (1.50 for five on paytable page 1).", "A folded newspaper page headed 'Kern Times' with a WANTED notice and a bull's head drawing.",
  "Painterly 3D-look prop at a tilt, no tile behind it.", "Soft render gradients on curled paper, a dark cast shadow below, hand-drawn print on the page.",
  "Warm parchment yellows and browns.", "Top-left light, a bright sheen on the curl of the page.", "Wild West props shop; plain beside the gold.",
  "Old newsprint paper.", "Pages, shadow and a blurred sweep sequence.", "The page lifts and a light sweep runs across it.", "25 parts: shadow, two page layers, side, a 20-frame sweep, star.", "")
r(S, "sym7", "Lasso", "Picture symbol at 1.50 for five (paytable page 1).", "A coiled golden rope lasso with a brass clamp.",
  "Painterly 3D-look prop, no tile.", "Rope strands rendered strand by strand with soft shading; dark shadow under the coil.",
  "Straw gold and brown.", "Top light with highlights on each twist.", "Ranch prop; warm and tactile.", "Twisted hemp rope, brass clamp.",
  "Front and back rope layers so the loop can turn; frame sequences of the rope sweep.", "The rope coils and sways; sweep frames run along it.",
  "40 parts: front, back, top and down rope pieces, clamp, sweep sequences, star.", "")
r(S, "sym8", "Money bag", "Picture symbol at 2.00 for five (paytable page 1).", "A dark green sack spilling green banknotes and gold coins, on a green tile.",
  "Painterly 3D-look object on a square tile with a thin dark frame.", "Soft rendering, a glowing green backdrop behind the bag, small coins as separate parts.",
  "Greens: the only green picture symbol.", "Back-lit by its green tile glow; a white flare on the opening.", "Loot of a train robbery (inference from the theme).",
  "Coarse cloth sack, paper notes, gold coins.", "sym8_en_soc is the same bag with grey-white coins: a second version for another market (inference from the name 'soc', not confirmed).",
  "Notes and coins pop out of the bag in small frame sequences.", "31 parts: tile, frame, bag halves, notes, coins and their shadows.", "")
r(S, "sym8_en_soc", "Money bag (second version)", "The same picture symbol as sym8 in another build (inference from the file name).", "The green money sack with silver-white coins in place of gold.",
  "As sym8.", "As sym8.", "Greens with white instead of gold accents.", "As sym8.", "As sym8.", "Cloth, paper, silver coins.",
  "Differs from sym8 only in the coin colour (seen on the two sheets).", "As sym8.", "31 parts, the same rig as sym8.",
  "'soc' may mean a social or sweepstakes casino build where gold currency is avoided (inference).")
r(S, "sym9", "Cowboy boots", "Picture symbol at 2.00 for five.", "A pair of spurred leather cowboy boots on a blue tile.",
  "Painterly 3D-look object on a square tile.", "Soft render shading, polished highlights on the leather, a blue glow behind.",
  "Dark brown leather on steel blue.", "Top light; the tile glows from behind.", "Ranch wardrobe.", "Leather, brass buckles, steel spurs.",
  "Per-boot parts with mid and toe pieces for squash; sweep sequences.", "The boots stamp and a light sweep runs over them.", "46 parts: tile, frame, two boots in pieces, clamps, whips, sweeps.", "")
r(S, "sym10", "Cowboy hat", "Picture symbol at 2.00 for five.", "A dark brown cowboy hat with a cartridge band on a magenta tile.",
  "Painterly 3D-look object on a square tile.", "Soft render shading with a bright rim on the brim; the tile is a soft pink glow.",
  "Brown hat on magenta-pink.", "Top-left light; back glow from the tile.", "Ranch wardrobe.", "Felt, leather band, brass bullets.",
  "Hat in body, brim, cover and upper pieces; bullet parts.", "The hat tilts and the bullets catch light.", "26 parts.", "")
r(S, "sym11", "Bull bandit (top symbol)", "The top-paying symbol (4.00 for five, also pays for two).", "A grinning bull in a black cowboy hat and red bandana holding a revolver, on an orange tile.",
  "Cartoon character portrait, 3D-look painting.", "Soft render with outlined features, warm rim light, small parts for eyes, ears, horns and teeth.",
  "Orange-red tile with a dark brown bull and red bandana.", "Warm light from the front and below (inference from the highlights).", "Mischievous, comic outlaw.",
  "Fur, felt hat, cloth bandana, metal gun.", "Eyes, pupils, ear and horn pieces are separate for expression.", "The bull grins, its horns flex and the gun turns.",
  "53 parts: frame, tile, body, head and neck, bandana, gun, horn sequences, face parts.", "The game's only animal figure apart from the golden bull-train; it carries the 'Toro' name on the reels.")
r(S, "sym12", "Wild (coal)", "The Wild: on reels 2 to 5, substitutes for all but Bonus and Scatter (paytable page 3).", "A glowing coal lump split by fire with WILD lettering across it.",
  "Stylised 3D-look emblem.", "Cracked rock with lava light inside, flame sequences around it, the word in heavy gold letters.",
  "Hot orange and red on black coal.", "Lit from within; the flames are the light.", "Engine furnace (inference from the theme: coal feeds the locomotive).",
  "Coal rock, fire, gold letters.", "Letters W-I-L-D as single parts so they can land one by one; rock in eleven pieces.",
  "Fall, idle, win, add and award animations: the coal glows, fragments burst and the letters drop.", "99 parts.", "")
r(S, "sym13", "Bell (Scatter)", "The Scatter: reels 2, 3 and 4 in the base game; three trigger 5 Loco Spins (paytable page 10).", "A golden locomotive bell on a red-gold mount with a pull lever.",
  "Polished 3D-look object.", "Smooth metal render with hard specular highlights, a fire ring behind on trigger.",
  "Gold and orange with red fire.", "Strong top light, bright specular rim.", "A train's bell ringing: urgent.", "Brass, iron sphere, fire.",
  "Lever, top element and ball in pieces so the bell can swing.", "Anticipation, fall, idle and win: the bell swings, the lever pulls and fire rings burst.", "113 parts.", "")
r(S, "sym19", "Green Light", "The Green Light symbol of the Toro Bonus: it unlocks a row (paytable page 6).", "A green glowing orb in a gold ring with two gold horns.",
  "Emblem, 3D-look.", "Bright radial gradient in the orb, gold rim with highlights, additive green rings.",
  "Neon green inside gold; red rings on the 'pending' animation.", "Self-lit orb.", "A signal light: go.", "Gold metal, green glass light.",
  "Grey version (bottom_gray) for locked state.", "Fall, idle, unlock_start, unlock_pending and unlock_end: the orb lights and spins its rings.", "104 parts.",
  "The green signal light and the lock icons make the bonus's rows read as railway signals (inference).")
r(S, "coin_sym", "Bonus coin", "The Bonus symbol: a gold coin carrying a cash value or a jackpot name (Mini, Minor, Major) on the reels and in the Toro Bonus.",
  "A large gold coin with a ridged rim and, by skin, a coloured ring and jackpot word.", "3D-look coin.",
  "Smooth gold gradient, sharp specular highlights, a burst and flare kit around it.", "Gold, with blue, green and violet rings for the jackpot skins.",
  "Top-left light; strong glints.", "Treasure; the board fills with it in the bonus.", "Polished gold, coloured enamel rings.",
  "Four skins (bonus, mini, minor, major) with the same 8 animations each.", "Fall, idle, win, add, add_saver and anticipation: the coin flips (30-frame sequences), glows and bursts.",
  "96 parts.", "")
r(S, "coins", "Jackpot coin turns", "Spinning coin frames for the bonus coins by jackpot colour.", "Gold coins with green, blue, violet or plain gold rims, seen turning.",
  "3D-look coin.", "Pre-rendered turn in 30-frame sequences, not a rig.", "Gold with blue, green and violet rims.", "Top light.", "Treasure.", "Gold and enamel.",
  "Four colourings: plain, mini (green), minor (blue), major (violet).", "Each animation plays a 30-frame coin turn.", "120 parts in four sequences.", "")
r(S, "main-symbols", "Blurred symbols for spinning", "The symbols as they look on turning reels.", "Every symbol in a vertically blurred copy.",
  "As the symbols.", "Motion blur baked into the pictures.", "As the symbols.", "", "", "",
  "One blurred copy per symbol.", "Swapped in while reels spin (inference from the blur).", "80 frames named sym<n>.", "")
r(S, "sym18", "Collect symbol (fire vortex)", "The Collect symbol of the Toro Bonus: gathers the prizes of all landed Bonus and Collect symbols (paytable page 5).",
  "A swirling fire vortex in a ring.", "Painted effect object.", "Additive fire rings and swirl frames, soft glows.",
  "Orange, red and pale gold.", "Self-lit.", "A furnace mouth sucking in coins (inference).", "Fire.",
  "Ring frames at several sizes.", "Fall, idle, add, impact, win and collect: the vortex spins and pulses.", "82 parts.", "")

C = "characters"
r(C, "fake_collect", "Golden bull-train (Locomotoro)", "The game's mascot over the reels: a locomotive whose front is a golden bull's head; it collects coin values in the base game (inference from the rig's name 'fake_collect' and the impact/award animations).",
  "A gold steam locomotive with a snorting bull's head as its boiler front, a cowcatcher grille, a huge cloud of steam behind.",
  "Stylised 3D-look digital painting, heroic and comic at once.", "Polished gold rendered with hard speculars; the steam is a soft painted mass; flames and sparks are additive frame sequences.",
  "Gold and orange with cream steam; red-hot at higher levels.", "Strong warm light from top-left; red glowing eyes; inner fire at high levels.",
  "Charging, powerful, loud.", "Polished gold metal, steam, fire.",
  "Levels lvl1, lvl1_5, lvl2 and lvl3_5: at each step the horns grow, the head turns red-hot and flames lick the base (seen on the motion sheet).",
  "Idle, impact, anticipation, award and level-up for each level: steam billows, the head snorts, coins fly.",
  "352 parts: head in five level versions, horns, train front, wagons, wheels, pistons, steam and fire sequences.",
  "The real game screens show it cut off by the top edge, breaking out of the scene over the reels.")
r(C, "golden_head", "Golden bull head burst", "A full-screen burst of the golden bull's head (start of a feature, inference from 'start_ls' and 'start_pt').",
  "The golden bull's head with horns, between fire rays and smoke.", "As the mascot.", "Gold render with additive ray and smoke sequences.",
  "Gold, red and orange.", "Rays from behind the head.", "Explosive.", "Gold, smoke, fire.", "Landscape and portrait versions.",
  "start_ls and start_pt (3.1 s): the head bursts forward with rays.", "77 parts.", "")
r(C, "gates_bull_head", "Golden gate bull head", "The bull's head on the Golden Gate above the bonus board (paytable page 7).",
  "A golden bull's head with long horns and a ring through the nose.", "As the mascot.", "Gold render with specular highlights; burst sequences.",
  "Gold and light orange.", "Top light, bright speculars.", "Guardian of the gate.", "Gold metal.", "Closed, pending and open states.",
  "idle_closed, pending, open, open_end: the head lights as the gate unlocks.", "71 parts.", "")
r(C, "train_vip", "VIP Express wagons", "The golden wagons of the VIP Express feature after the Toro Bonus (paytable page 8): each wagon holds a prize.",
  "A gold steam engine and mine-cart wagons heaped with gold coins.", "3D-look painting.", "Polished gold with heaps of coins, steam and fire sequences.",
  "Gold, orange and brown.", "Warm glow behind the coin heaps.", "Riches arriving.", "Gold, iron, coins.", "Four carriages, a Grand wagon and the engine.",
  "idle, impact and pending per carriage, start_loco.", "200 parts.", "Not reached in play.")
r(C, "mini_train_vip", "VIP Express mini wagons", "Small wagons of the VIP Express (inference: the same wagons at small size).", "Gold mine carts heaped with coins.",
  "As train_vip.", "As train_vip.", "Gold and orange.", "Warm glow.", "Riches.", "Gold, coins.", "Three carriages.", "idle per carriage, speed_lines.", "50 parts.", "Not reached in play.")

B = "backgrounds"
r(B, "bg_main_game", "Main game mesas", "The base game's scene: purple desert mesas and clouds behind the reels.", "Layered mesa rocks and clouds in a night-blue haze.",
  "Painted environment cut into layers.", "Soft painterly forms with blurred edges; few details.", "Violet and blue.", "Cool moonlight from upper left.",
  "Night desert; calm under the loud foreground.", "Rock, cloud.", "The same layers as the Loco Spins scene, recoloured.", "loop (12 s): clouds drift.", "9 parts.", "")
r(B, "bg_loco_spins", "Loco Spins mesas", "The free spins scene: the same mesas in red.", "Red-orange mesas and clouds.", "As the main scene.", "As the main scene.",
  "Dark red and orange.", "Hot light low on the horizon.", "Dusk or fire.", "Rock, cloud.", "Recolour of bg_main_game.", "loop (6 s).", "9 parts.", "Free spins were not reached in play.")
r(B, "main_bg_main", "Main backdrop (portrait)", "The flat backdrop behind the main scene.", "A dark purple field with a blue-white glow in the middle.",
  "Soft gradient.", "Blur only.", "Near-black purple and blue.", "A light source behind the horizon.", "Night.", "", "Portrait size 1860x2144.", "", "1 picture.", "")
r(B, "main_bg_fs", "Free spins backdrop", "The flat backdrop of Loco Spins.", "A dark red field with a gold glow.", "Soft gradient.", "Blur only.", "Dark red and gold.", "Glow on the horizon.", "Heat.", "", "Recolour of main_bg_main.", "", "1 picture.", "")
r(B, "bg_vertical_bonus_basic", "Toro Bonus vault wall", "Backdrop of the Toro Bonus: a riveted gold metal wall.", "Riveted metal plates lit by a gold burst.",
  "Painted metal panel.", "Soft lighting over hard plate edges and rivets.", "Orange-gold and brown.", "A burst of light in the centre.", "Inside a vault.",
  "Riveted brass plates.", "", "", "1 picture.", "Seen in play during both Toro Bonuses.")
r(B, "vip_express_bg_h", "VIP Express backdrop (landscape)", "Backdrop of the VIP Express.", "Dark purple night with blue mesas.", "Soft gradient.", "Blur only.", "Purple and blue.", "Low horizon light.", "Night.", "", "Landscape and portrait copies.", "", "1 picture.", "Not reached in play.")
r(B, "vip_express_bg_v", "VIP Express backdrop (portrait)", "Portrait copy of the VIP Express backdrop.", "As vip_express_bg_h.", "Soft gradient.", "Blur only.", "Purple and blue.", "", "", "", "", "", "1 picture.", "")
r(B, "bg_vip_express", "VIP Express clouds", "Cloud and rock layers of the VIP Express scene.", "Purple clouds and dark rock bands.", "Painted layers.", "Soft edges.", "Blue-violet.", "", "Night ride.", "Cloud, rock.", "Portrait and landscape loops.", "Clouds drift (12 s loops).", "19 parts.", "")
r(B, "progress_coin_piles", "Coin heaps", "Gold coin heaps either side of the bull-train that grow (inference from 'lvl_up' animations).", "Heaps of gold coins.",
  "3D-look.", "Many coins rendered in one heap; small coins fly off.", "Gold and orange.", "Top light.", "Wealth piling up.", "Gold.", "Three sizes per heap.", "idle, impact and lvl_up for two heaps.", "26 parts.", "")
r(B, "fog", "Low clouds", "Clouds along the bottom of the scene.", "Puffy cloud bands.", "Painted.", "Soft.", "Purple for the main game, red for Loco Spins.", "", "", "Cloud.", "Two colourings.", "Slow drift (6 to 12 s).", "4 parts.", "")
r(B, "coin_trigger_bg", "Bonus board flash", "Flash of the bonus grid when the Toro Bonus starts.", "A glowing yellow-white grid.", "Light effect.", "Additive.", "Gold and white.", "", "", "Light.", "", "start (1.2 s).", "35 parts.", "")
r(B, "gates_background", "Golden Gate backdrop", "Backdrop strip behind the Golden Gate.", "Dark blue sky with red speed lines and a rail of lights.", "Painted strip.", "Soft.", "Dark violet and blue with red.", "", "Speed.", "", "", "idle (1 s).", "2 parts.", "Not reached in play.")

RL = "reels"
r(RL, "main-reel", "Base game reels", "The reel window of the base game.", "Five dark red columns in a thin orange frame.", "Flat panel.", "Dark gradient columns.", "Dark red-black.", "", "Recedes behind the symbols.", "", "Two copies.", "", "2 parts.", "")
r(RL, "reels_cut", "Reel frame", "Gold frame around the reels.", "A gold border.", "Flat.", "Bright gold edge.", "Gold on dark.", "", "", "Gold.", "", "", "1 picture.", "")
r(RL, "plate", "Bonus cell", "One empty cell of the Toro Bonus grid.", "A dark red tile with a faint circular dial.", "Flat.", "Dark.", "Dark red.", "", "", "", "", "", "1 picture.", "")
r(RL, "rails", "Rail line", "A long rail strip (inference: the track the VIP train runs on).", "A rail with sleepers.", "Flat.", "Soft.", "Dark magenta.", "", "", "Rail.", "", "", "1 picture.", "")
r(RL, "bonus-reel", "Bonus grid lines", "The gold grid of the Toro Bonus board.", "Thin gold lines.", "Flat.", "", "Gold.", "", "", "", "", "", "1 picture.", "")
r(RL, "bonus-blocker", "Locked row marker", "Marks a locked row: green light, arrow, padlock.", "Green Light symbol, arrow and lock.", "Icon.", "", "Green and gold.", "", "", "", "", "", "1 picture.", "Seen in play on every bonus row 4 to 6.")
r(RL, "toro_bonus_reels_5x6", "Toro Bonus board fire", "Fire frame around the 5x6 bonus board.", "Flaming border frames.", "Effect.", "Frame sequences.", "Red and orange.", "Self-lit.", "Heat.", "Fire.", "Landscape and portrait.", "ls/pt start and idle.", "31 parts.", "")
r(RL, "gates_bull", "Golden Gate panel", "The gold double panel above the bonus board (paytable page 7).", "Riveted gold doors.", "3D-look.", "Polished gold.", "Gold.", "Top light.", "A vault door.", "Gold plate, rivets.", "Closed, pending, open.", "idle_closed, pending, open.", "23 parts.", "")
r(RL, "locker_panel", "Locked row bar", "The bar over a locked row of the bonus board with its lights.", "A glass bar with gold ends and red/green lights.", "UI-like 3D.", "Glass and metal render.", "Dark red with green and red lights.", "Lit bulbs.", "", "Glass, gold.", "Inactive, active and unlock states, gate versions.", "16 animations.", "19 parts.", "")

L = "logo"
r(L, "logo", "LOCOMO TORO logo", "The game's title, top left in play.", "The words LOCOMO (small, gold) and TORO (big, red-gold) with bull horns curling from TORO's ends.",
  "Heavy rounded display lettering, extruded.", "Gradient faces, dark extrusion, white highlights; a shine sweep.", "Red and gold.", "Top light.", "Bold, fiery.", "Enamel and gold.",
  "Landscape and portrait idles.", "A shine sweeps the letters.", "12 parts.", "The logo splits the name as 'Locomo Toro'.")
r(L, "bonus-wagon_titles", "Wagon titles", "Titles on the VIP Express wagons: the logo and the four jackpot words.", "LOCOMO TORO, MAJOR, GRAND, MINOR and MINI words.", "Display lettering.", "Gradients with extrusion.", "Purple, gold, cyan, green.", "", "", "", "Five words.", "", "5 parts.", "")
r(L, "vip_express_logo", "VIP Express title", "Title card of the VIP Express.", "VIP EXPRESS lettering with horns, in a fire explosion.", "Display lettering.", "Fire burst sequences.", "Red, orange, yellow.", "", "Explosive.", "Fire.", "Feature and gate versions.", "start, pending and end.", "81 parts.", "")

U = "interface"
r(U, "spins_panel", "Respins counter", "The 1-2-3 respin counter under the bonus board.", "Three red cells with numbers 1, 2, 3.", "UI.", "Flat cells, fire frames on reset.", "Red and gold.", "", "", "", "Levels 0 to 3.", "lvl transitions with fire.", "75 parts.", "")
r(U, "collect_panel", "Collect panel", "Panel for collected sums.", "A dark red bar in a glowing gold frame.", "UI 3D.", "Gold frame, fire and flare effects.", "Red and gold.", "", "", "Gold, glass.", "VIP versions.", "collect, start, end, idle.", "36 parts.", "")
r(U, "jp_panel", "Jackpot panels", "The four jackpot plates left of the reels.", "GRAND, MAJOR, MINOR, MINI words over coloured plates.", "UI 3D.", "Bevelled words, gloss plates.", "Red, purple, blue and green.", "Shine sweeps.", "", "", "Per game state and orientation.", "40 animations.", "47 parts.", "Seen in every screen.")
r(U, "buy_feature_1", "TORO buy card", "Shop card to buy the Toro Bonus (75.00 at bet 1.00).", "A purple card with TORO title and the bonus board.", "UI card.", "Flat card with rendered board.", "Purple and gold.", "", "", "", "", "loop, buy.", "54 parts.", "Seen in play.")
r(U, "buy_feature_2", "VIP TORO buy card", "Shop card to buy the VIP Toro Bonus (150.00).", "An orange card with VIP TORO title, a wagon and coins.", "UI card.", "Render with rays.", "Red, orange and gold.", "", "", "", "", "loop, buy.", "112 parts.", "Bought in play.")
r(U, "buy_feature_holder", "Buy card holder", "Placeholder rig that places the cards.", "No picture.", "", "", "", "", "", "", "", "", "1 part.", "Nothing to see.")
r(U, "button", "Gamble switches", "Toggle buttons of the gamble settings.", "Green and yellow pills and round switches.", "Flat UI.", "Simple gradients.", "Green, yellow, blue.", "", "", "", "", "On, off and push states.", "29 parts.", "Same file as in 4 Gold Carts.")
r(U, "wheel", "Gamble wheel", "The gamble wheel's centre.", "A green disc in a gold ring.", "UI 3D.", "Flat discs and rings.", "Green and red.", "", "", "", "Win and loss colours.", "loop, win.", "18 parts.", "Not reached in play.")
r(U, "gamble", "Gamble wheel pointer", "Arrow and dividers of the gamble wheel.", "A gold arrow and small dots.", "UI.", "", "Gold.", "", "", "", "", "", "6 parts.", "")
r(U, "gamble_popup", "Gamble window", "The gamble popup frame.", "A purple panel with an orange edge.", "UI.", "", "Dark purple.", "", "", "", "", "start, end.", "6 parts.", "Rig shared with 4 Gold Carts.")
r(U, "gamble_only", "Gamble bar", "The 'Gamble winnings' option bar.", "A blue rounded bar.", "UI.", "", "Blue.", "", "", "", "", "", "2 parts.", "Seen in the shop.")
r(U, "mini_gamble", "Mini gamble bar", "Dark bar of the gamble offer after a win.", "A dark bar.", "UI.", "", "Black.", "", "", "", "", "", "2 parts.", "Seen after the 10.20 win.")
r(U, "gamble_load", "Gamble loader", "Three loading dots.", "Dots.", "", "", "Red.", "", "", "", "", "loop.", "1 part.", "Same file as in 4 Gold Carts.")
r(U, "load", "Loader", "Three loading dots.", "Dots.", "", "", "Light blue.", "", "", "", "", "loop.", "1 part.", "Same file as in 4 Gold Carts.")
r(U, "shop_popup", "Shop popup effects", "Effects of the shop window opening.", "Flares and glows.", "", "Additive.", "Orange-red.", "", "", "", "", "start, end.", "5 parts.", "")
r(U, "main-shop_popup", "Shop window frame", "The shop window's white frame pieces.", "White bars, arrows and a cross.", "Flat UI.", "", "White.", "", "", "", "", "", "14 parts.", "")
r(U, "paytable", "Paytable pictures", "Pictures used in the 14 paytable pages.", "Feature diagrams: rows unlocking, Golden Gate, VIP Express, Loco Spins, x2.", "Composites of game art.", "", "Orange, red and gold.", "", "", "", "", "", "14 parts.", "All 14 paytable pages were captured.")
r(U, "preloader-progress_bar", "Loading bar", "The loading bar.", "A thin blue line.", "Flat.", "", "Blue.", "", "", "", "", "", "3 parts.", "")
r(U, "postloader-progress_bar", "Second loading bar", "A thin bar after loading.", "A cyan line.", "Flat.", "", "Cyan.", "", "", "", "", "", "3 parts.", "")

T = "typography"
for uid, what in [("big_win_popup", "big win amounts"), ("cart_bm", "wagon prizes with x"), ("coins_font", "coin values"), ("collect_panel_font", "the collect panel"),
                  ("collect_sym", "Collect symbol values with x"), ("jp_panel_font", "jackpot plate amounts"), ("progress_number", "progress counts"),
                  ("spins_counter", "the respin counter with a slash"), ("trigger_coin", "coin values on trigger"), ("trigger_coin_2", "coin values, larger"), ("win_bt", "the win field")]:
    r(T, uid, f"Number font: {what}", f"Bitmap font for {what}.", "Digits 0 to 9 with comma and point" + (" and x" if "x" in what else "") + ".",
      "Heavy rounded numerals with a stroke and extrusion.", "Gradient faces with a dark outline.", "Gold to red or cream on dark red.", "Top highlight.", "", "",
      "One font per use.", "", "1 page with a glyph table.", "The fonts share one numeral design in different colourings.")

CE = "celebrations"
r(CE, "big_wins", "Big win titles", "Big win banners in rising tiers.", "LOCO WIN, BRAVO, RAGING!, RAMPAGE! and STAMPEDE! with fire rays.", "Display lettering in a burst.",
  "Additive fire and smoke sequences.", "Red, orange and gold.", "Fire from the centre.", "Wild, rising.", "Fire, smoke.", "Tiers lvl1 to lvl5 with bull versions.", "start, idle and end per tier and orientation.", "139 parts.", "RAGING! (20.96) was seen in play.")
r(CE, "bigwin-coin", "Big win coins", "Coins flying in big wins.", "Gold coin turn frames.", "3D-look.", "30-frame turn.", "Gold.", "", "", "Gold.", "", "Coins turn.", "30 frames.", "")
r(CE, "nice_great", "NICE and GREAT", "Small win titles.", "NICE and GREAT lettering.", "Display lettering.", "Gradient with glow.", "Gold and red.", "", "", "", "Nice and great.", "great, nice, num.", "14 parts.", "GREAT 10.20 seen in play.")
r(CE, "coin_trigger", "Toro Bonus trigger coin", "Coin burst announcing the Toro Bonus.", "A large gold coin with the TORO BONUS logo and fire rings.", "3D-look with effects.", "Additive bursts.", "Gold and red.", "", "Triumphant.", "Gold, fire.", "", "start, hit, end.", "159 parts.", "")
r(CE, "saver_coin", "Saver coin", "A TORO BONUS coin burst for the saver feature (inference from the name).", "A gold coin with TORO BONUS and red rays.", "As coin_trigger.", "", "Red and gold.", "", "", "", "", "saver_coin.", "88 parts.", "")
r(CE, "loco_spins_popup", "LOCO SPINS title", "Title of the free spins.", "LOCO SPINS lettering in fire.", "Display lettering.", "Fire bursts.", "Orange and gold.", "", "", "", "Landscape and portrait.", "start, loop, impact, end.", "53 parts.", "Not reached in play.")
r(CE, "freespins-spins", "SPINS word", "The word SPINS.", "SPINS lettering.", "Display.", "", "Gold and red.", "", "", "", "", "", "1 part.", "")
r(CE, "freespins-extraNumber", "Extra spins numbers", "+3 and 5 numbers.", "Numbers +3 and 5.", "Display.", "", "Gold and red.", "", "", "", "", "", "3 parts.", "")
r(CE, "end_bonus_game", "Bonus end burst", "Burst at the end of a bonus.", "A sun burst with flying coins.", "Effect.", "", "Gold.", "", "", "", "", "start.", "33 parts.", "")
r(CE, "jackpot_popup", "Jackpot coin popup", "Jackpot award popup.", "A jackpot coin with MINI, MINOR or MAJOR.", "3D-look.", "", "Gold and colours.", "", "", "", "Three jackpots.", "start per jackpot.", "72 parts.", "Not reached.")
r(CE, "x2_full_board_pop_up", "x2 full board", "Popup for a full board (30 symbols).", "X2 lettering in a burst.", "Display.", "", "Gold and red.", "", "", "", "", "start.", "18 parts.", "Not reached.")
r(CE, "ollect_popup", "Collector popup", "Popup when the Collect symbol collects.", "A fire vortex.", "Effect.", "", "Orange and red.", "", "", "", "", "start.", "88 parts.", "The shipped file name starts with a Cyrillic letter.")
r(CE, "feature_preview", "Opening feature card", "The card shown when the game opens.", "Logo, the bonus board, the VIP train and GRAND JACKPOT 1000x.", "Composite.", "", "Gold, red.", "", "", "", "Landscape and portrait.", "idle.", "243 parts.", "")

E = "effects"
r(E, "anticipation", "Reel anticipation fire", "Fire around a reel when a feature may come.", "A tall flaming frame.", "Effect.", "30-frame fire sequence.", "Red and orange.", "Self-lit.", "Tension.", "Fire.", "", "loop.", "30 parts.", "")
r(E, "rolling_anticipation", "Board anticipation fire", "Fire around the board.", "A wide flaming frame.", "Effect.", "Frame sequences.", "Orange.", "", "", "Fire.", "", "loop.", "90 parts.", "")
r(E, "winframe", "Win frame", "Fire frame around a winning symbol.", "A square flaming frame.", "Effect.", "29 frames.", "Red and orange.", "", "", "Fire.", "", "win.", "29 parts.", "")
r(E, "trails", "Fire trails", "Fire trails that carry coin values to the bull-train or panels.", "A streak of fire.", "Effect.", "", "Red.", "", "", "Fire.", "", "945 animations, one per path.", "32 parts.", "Seen in play.")
r(E, "explosion_main", "Explosions", "Explosions for collects.", "Bursts and shockwaves.", "Effect.", "", "Orange.", "", "", "Fire.", "", "explosion variants.", "35 parts.", "")
r(E, "speedlight", "Speed line", "Speed lines across the scene.", "A thin gold streak.", "Effect.", "", "Gold.", "", "", "Light.", "", "back and front.", "1 part.", "")
r(E, "transition_locospins", "Loco Spins transition", "Transition into Loco Spins.", "Fiery bull head outlines and smears.", "Effect.", "", "Red and gold.", "", "", "Fire.", "", "landscape, portrait.", "76 parts.", "Not reached.")
r(E, "add_saver_glow", "Saver glow", "Glow over a reel.", "A white glowing panel.", "Effect.", "", "White and gold.", "", "", "Light.", "", "glow, reel_glow.", "2 parts.", "")
r(E, "add_saver_explosion", "Saver explosion", "Red ring burst.", "Rings.", "Effect.", "", "Red.", "", "", "", "", "explosion.", "3 parts.", "")
r(E, "main-coin_emitter", "Coin particles", "Small coins for particle fountains.", "Tiny gold coins.", "", "", "Gold.", "", "", "Gold.", "", "", "6 parts.", "")
r(E, "shaker_fist", "Screen shake", "Control rig for screen shake.", "No picture.", "", "", "", "", "", "", "", "shaker1 to shaker6.", "5 parts.", "")
r(E, "comet_popup_wiggle", "Wiggle", "Control rig.", "No picture.", "", "", "", "", "", "", "", "wiggle.", "1 part.", "")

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
