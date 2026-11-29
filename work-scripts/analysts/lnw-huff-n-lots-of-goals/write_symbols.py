import json
F = "title role subject style rendering colour lighting ambience materials variants motion construction notes".split()
def u(*v):
    assert len(v) == len(F), len(v)
    return dict(zip(F, v))
d = {}
d["symbols"] = u(
 "Reel symbols (stills)",
 "The still picture of every reel symbol but the wheel, 15 in one sheet. The real screens show 14 of them on the reels in cells of about 155 px at 1280x720 on a see-through dark window; the green-backed ball (sym_super_woodcutter) was not on a screen.",
 "A football on three square backings (blue with halftone dots, green, red), the wolf as a referee in a gold frame, three pigs (a fan with his face painted half red and half blue over a GOAL! caption on a yellow tile, a player in a blue shirt with a ball on a navy disc, a piglet in red kit kicking a ball on a green disc), a pair of red boots, a steel whistle, and six royals: 9, 10, J, Q, K, A. The paytable names the pigs PIGGY1 to PIGGY3 and the objects SHOES and WHISTLE.",
 "Cartoon football take on the Three Little Pigs. Pigs and wolf are rounded mascots with big heads and clear expressions; the boots and whistle are chunky and simplified; royals are heavy serif letters, each with one small ornament (a crown on Q and K, a shield on J, a gem on A).",
 "Smooth digital painting with airbrushed gradients, a thin dark outline and a pale blue-white rim on the objects so they lift off the dark window. The feature balls sit on a flat graphic backing with a halftone dot fade, a comic-print device the rest of the game repeats.",
 "Measured over the sheet: black #091516 14%, the royals' dark green #1c6c38 10%, the balls' white #eeeeeb 9%, blue #243c85 and #5d6482 8% each, red #a20504 4%. All six royals are one emerald green, so value is carried by subject and by the red and blue backings, not by letter colour. Saturated (0.51), high contrast (0.87).",
 "Top light on most pieces (7 of 10 measured), white gloss on the ball, the whistle and the boots. The wolf is lit cool from the front against a starry blue night.",
 "Bright, loud and friendly: match-day mascots. The two team colours, red and blue, are the loudest things on the reels.",
 "Stitched leather for the ball, brushed steel for the whistle, glossy synthetic leather and rubber studs for the boots, soft matte skin and cloth for the pigs, fur in broad locks for the wolf, enamelled metal for the royals.",
 "The ball comes on blue, green and red backings, three separate pictures. The file names are those of the building-site Huff N' Puff games (sym_woodcutter, sym_super_woodcutter, sym_hardhat, sym_tape, sym_toolbox): the ball stands where the saws and the hard hat stood, the whistle where the tape measure stood, the boots where the toolbox stood. That this game was made by re-dressing that game's symbol set is inference from the names.",
 "None in this unit: these are stills. The balls and the wolf have skeletons of their own (sym12-13, sym00) and the wheel symbol has drawn sequences. The client ships no skeleton for the pigs, the boots, the whistle or the royals.",
 "One 'Red 7 Exporter' sprite sheet on one page, 15 frames stored with their untrimmed size: 264 px square for the low symbols, 290 for the top pig, 317 for the royals, up to 366x381 for the ball on blue.",
 "The feature symbols are told apart from everything else by a filled square backing in a team colour; pigs sit on a disc or a tile; objects and royals are cut to their silhouette. On the real screens the red-backed balls join into one red column on reel 5.")
d["sym00"] = u(
 "Wolf symbol (skeleton parts)",
 "The parts of the wolf symbol's win animation: the referee wolf, his whistle, a ball, a full moon and a night sky inside a gold frame. The wolf still was seen on the reels, and in one win three wolves stood in for other symbols (a wild); his own win animation was not caught.",
 "A blue-violet wolf head in pieces (head base, upper and lower jaw, two ears, brows, eyes, pupils), a black-and-white striped referee shirt, a steel whistle on a ring, a football, a pale full moon, a starry blue square and a gold square frame. A second, all-black set of body parts (head, torso, arms, legs in striped socks, tail) forms a silhouette of the whole wolf.",
 "The same cartoon wolf as the still, built for squash and stretch: the muzzle is long and pointed, the ears and brows are separate so the expression can change.",
 "Soft cel-style painting with a darker contour and airbrushed highlights on the fur; the silhouette parts are flat black with white kit stripes; the moon is a soft photographic-looking disc with a blue halo.",
 "91% cool by measure: blue #063895 27%, blue-violet #444382 20%, white #f3f5f6 18%, black #060608 13%, sky blue #62b0fd 4%. The one warm accent is the gold frame.",
 "Lit from below and the front (measured: bottom-left 5, bottom 4), with the moon as a back light in the picture. A separate cyan GLOW outline of the whole symbol is kept as its own sprite.",
 "A night-match villain: comic rather than frightening, the one cool symbol among warm ones.",
 "Fur in broad locks, striped jersey cloth, polished steel, a leather ball, gilt frame.",
 "One rig, one animation. The silhouette set suggests the wolf is shown whole against the moon, kicking the ball, as well as in close-up; that is inference from the parts (Head, torso, L leg, R leg, Ball, ground, Moon), not seen.",
 "One animation, 'win', 1.67 s by the skeleton file's key times. 44 bones, 35 slots and 19 meshes: the face parts are meshes, so the face deforms rather than swaps. No skeleton frame is shown: the project's drawing tool twists Spine 4.1 rigs.",
 "Spine 4.1.24 skeleton, 33 parts on one page, the largest 565x559 (the glow outline) around a 504x500 sky and a 524x520 frame.",
 "The moonlit silhouette is the same change of register the building-site sibling gave its wolf's win; here the howl is replaced by football kit.")
d["sym12-13"] = u(
 "Feature balls (skeleton parts)",
 "The parts that animate the two feature symbols: the ball on blue and the ball on red. The stills are on the reels in most real frames; the red ones stack into a full reel, and both colours were seen being collected into their goals. The landing animations were not caught sharp on a screen.",
 "A black-and-white football in three versions (blue-toned, red set, and blurred spinning frames), square gradient backings in blue, green and red, a diagonal halftone-dot band that cycles, a soft round shadow, a white disc stroke, an orange fire swirl and a few blades of grass.",
 "Flat comic-print graphics behind a painted ball: gradients, halftone dots and a speed band, as on a sports sticker.",
 "The ball is painted with soft shading; the spin is done by eight motion-blurred drawings of the ball, not by turning one picture. Backings are plain gradients; the dots are flat white shapes used as light.",
 "Measured over the parts: white #fdfdfb 66% (balls and dots), orange #e54a0a 5% and #fcb008 4% (the fire swirl), black #0f1a24 4%, green #227928 3%. The backings are sky-to-royal blue, a flat grass green and a pure red.",
 "Flat and graphic; the only glow is the fire swirl and the white stroke disc behind the ball.",
 "Sporty and punchy, closer to a sticker album than to the storybook of the pigs.",
 "Stitched leather for the ball; everything else is print: flat colour, gradient and dots.",
 "Blue and red sets side by side with their own ball, backing, dot cycle and shadow ('bg_blue', 'bg_new', 'ball_blue', 'ball_red_new'); a green backing named 'bg_blue copy'. Animation names keep the older game's words: sym12 (the hard hat, here the red ball) lands in 1x1, 2x2, 3x3 and 3x5 'megahat' sizes, and sym13 (the saw, here the blue ball) has cut, transform and gold versions. Which of these this game uses was not seen.",
 "19 animations of 2.5 to 4.2 s by the file's key times (landings 3.25 s, wins 3.04 to 3.25 s, 'sym13_cut_exit' 4.17 s). Drawn sequences inside the rig: ball spin 8 frames in each colour, dot cycle 14 frames (blue) and 24 (red), fire swirl 14, grass 5. No skeleton frame is shown: the tool twists Spine 4.1 rigs.",
 "Spine 4.1.24, 17 bones, 19 slots, no meshes; 83 parts on three pages, all on a shared 336 to 338 px square canvas so blue and red parts swap one for one.",
 "The same symbol is a still in the symbols sheet and a kit of layers here; the kit is what allows one ball to be shown in two team colours and in block sizes.")
d["coin"] = u(
 "Prize coin and meter shine",
 "The gold coin that carries a jackpot or wheel prize, with the orange counter plate of the free spins meter and its shine. Not seen on a real screen.",
 "A gold coin embossed with a football and a ring of stars on both faces, a second front with a spoked wheel, the coin's edge as separate pieces (round and straight), a glow ring, a white stroke ring, a sparkle, a dust texture, and an orange rounded plate with a 21-frame shine.",
 "The same glossy cartoon metal as the trophies: bold emboss, simple star ornament.",
 "Painted gold with a warm gradient and a dark brown recess; the edge pieces let the coin be turned in fake 3D by scaling faces and edge.",
 "96% warm by measure: orange-gold #efa655 55%, pale gold #f9d392 14%, deep orange #db631e 10%, brown #85461e 6%, red #fe0d01 5%.",
 "Top-left light on the faces; a separate starburst sparkle and a soft white shine bar supply the glints.",
 "Reward and heat: the warmest unit in the game.",
 "Cast gold; glossy orange plastic or enamel for the plate.",
 "Two fronts on one coin body (football for the jackpots, wheel for the wheel prize). The animations name four jackpots (mini, minor, major, grand) and the wheel; how the tier is told on the coin was not seen, and no tier lettering is among the parts.",
 "7 animations by the file's key times: the four jackpot coins and the wheel coin 3.33 s each, 'particle_coin' 1.33 s, 'fs_counter_glow_anim' 1.0 s; the shine is 21 drawn frames.",
 "Spine 4.1.24, 16 bones, 14 slots, no meshes; 31 parts on one page; coin faces 280x289.",
 "The coin is the football version of the sibling game's coin: same build, new emboss.")
d["houses"] = u(
 "Trophies and their frames (Cup Feature)",
 "Three trophies in bronze, silver and gold with matching square frames and backings: the prize cells of the Cup Feature. The bronze and silver frames appear on the loading screen's sample reels; the trophies were not seen in play.",
 "A two-handled cup with a star on its bowl in bronze, silver and gold, each also as separate pieces (cup, handles, base, star); three square backings with three shooting stars; three plain metal frames and three glowing frames set with stars; small stars in three metals; white shine and sparkle sprites.",
 "Glossy cartoon trophies, rounded and thick, the same toy-metal as the coin.",
 "Painted metal with a strong white gloss and a darker outline; the backings are darker, painterly panels with soft star trails.",
 "Measured over the parts: dark brown #3c1d0d 21%, bronze #a46934 16%, silver-white #e0e6e6 12%, gold #f3db34 8%, steel blue #8ca7d2 8%, navy #1a2153 8%. Each grade keeps one metal and one backing colour: brown, blue, gold on purple-brown.",
 "Top and top-right light (measured 7 and 6); glow frames and sparkle sprites are separate layers.",
 "A prize ceremony in miniature; calm compared with the balls.",
 "Bronze, silver and gold; brushed metal frames.",
 "Three grades on one rig. File names keep the older game's houses: straw is the bronze cup, stick the silver, brick the gold ('house_straw', 'frame_stick', 'brick_build').",
 "10 animations: build 1.21 s, in 1.29 s, out 1.21 s per grade and a 'brick_loop' 1.21 s for gold only, by the file's key times. Drawn inside the rig: a 5-frame build shine, a 9-frame loop shine, 4-frame gold stars.",
 "Spine 4.1.24, 39 bones, 36 slots, no meshes; 48 parts on one page; cups 278 px, frames 279x282, backings 264 px, so the three grades swap part for part.",
 "A trophy assembled from cup, handles, base and star can be built piece by piece on screen, as the houses were in the sibling game; that the build animation does this is inference from the parts.")
d["sym_wheel_landing"] = u(
 "Wheel symbol, landing",
 "The landing of the wheel scatter: 14 drawn frames. The wheel symbol was seen at rest on reels 2 and 4 in the base-game screens.",
 "A small prize wheel of ten bright segments with a gold rim and hub on a magenta square.",
 "Toy fairground wheel, flat and glossy.",
 "Flat segments with a glass highlight across the top and a thick yellow rim; hard edges (soft edge 0.03 measured).",
 "The most saturated unit in the game (0.88 measured): yellow #fbf00c 27%, orange #f38c08 14%, cyan #08a9f7 9%, green #0dc902 6%, magenta #f30ac9 5%.",
 "No directional light; a white gloss arc only.",
 "A rainbow accent that reads as 'bonus' at once against the green and red of the rest.",
 "Enamel and gold.",
 "One sequence. The trigger sequence is a unit of its own (sym_wheel_trigger).",
 "14 frames in which the wheel overshoots its 254 px cell to 330 px and settles; the sheets state 24 frames a second, about 0.6 s.",
 "'Red 7 Exporter' frame sequence on one page, frames 254 to 330 px.",
 "The only symbol animated purely by drawn frames; the client has no skeleton for it.")
d["sym_wheel_trigger"] = u(
 "Wheel symbol, trigger",
 "The wheel scatter's trigger animation: 45 drawn frames. Not identified on a real screen: a single wheel symbol was seen upgrading a wedge of the big wheel, but no wheel feature was triggered.",
 "The same ten-segment wheel spinning, with a magenta chevron rising above it mid-sequence.",
 "Toy fairground wheel, as in the landing.",
 "Flat segments, gloss arc, yellow rim; the spin is drawn with turned and blurred segments.",
 "Yellow #faea0e 23%, orange #eb6f07 12%, blue #047be7 8%, green #0d9803 8%, magenta #bf0892 6% and #f804f8 4% (measured).",
 "No directional light.",
 "A quick, bright flourish.",
 "Enamel and gold.",
 "One sequence.",
 "45 frames, about 1.9 s at the 24 frames a second the sheets state; frames grow from 254x260 to 312x425 as the chevron shoots up.",
 "'Red 7 Exporter' frame sequence on two pages.",
 "The chevron points up at the big wheel above the reels; that this is its meaning is inference.")
json.dump(d, open("/home/user/Games-AI-art/runs/2026-11-27-0814-lnw-huff-n-lots-of-goals/analysis/symbols.json", "w"), indent=1, ensure_ascii=False)
print(len(d))
