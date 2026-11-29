import json
F = "title role subject style rendering colour lighting ambience materials variants motion construction notes".split()
def u(*v):
    assert len(v) == len(F), len(v)
    return dict(zip(F, v))
d = {}
d["fs_panels"] = u(
 "Feature intro panels",
 "The panels that announce a feature: Kick Ball, Mega Ball, Cup and Wheel. Not seen on a real screen: no feature was triggered in 54 played spins.",
 "A top view of a football pitch as the panel (in two sizes), a large football, a rainbow prize wheel, a gold laurel wreath with a small gold trophy, a teal glass panel, light rays, and four slanted titles on a red brush stroke: KICK BALL FEATURE, MEGA BALL FEATURE, CUP FEATURE (red) and WHEEL FEATURE (blue). White brush swirls and cyan sparkle clouds are drawn sequences.",
 "Sports-broadcast title cards in cartoon form: slanted italic lettering on a torn brush band.",
 "Lettering in two colours with a dark outline and a white edge; objects painted glossy like the symbols; swirls are flat white brush marks.",
 "Measured: pitch green #77b62a 36%, greys and white #c8c9bb 12% and #ececea 11%, teal #064f73 9%, reds #a82512 and #e71e23 5% together, gold #f8e80f 2%.",
 "Flat; a soft gold ring ('panel_glow_wheel') and outline glows are separate layers.",
 "Kick-off energy: each feature is introduced like a fixture.",
 "Turf, leather, enamel, gold leaf.",
 "Four features on one skeleton; the wheel intro in landscape and portrait with a loop. File names keep the older words: megahat is Mega Ball, buzzsaw is Kick Ball, mansions is Cup.",
 "7 animations by the file's key times: each intro 1.83 s (the wheel 1.88 s with a 0.96 s loop). Drawn sequences: two brush swirls of 26 and 20 frames and a 37-frame sparkle cloud.",
 "Spine 4.1.24, 13 bones, 12 slots, 3 meshes; 104 parts on six pages; the Mega Ball pitch panel is 1730x1209, the others 796 to 894 px.",
 "One rig serves four intros by swapping panel, object and title, each kept on its own canvas size.")
d["bigwin"] = u(
 "Big win",
 "The big-win celebration in four tiers. Not seen on a real screen: the largest win caught was $10.20 at a $1.00 bet, which showed only the gold burst behind the amount (the 'fx_digits' frames here) and the line '6 ways pays $9.00'.",
 "The wolf referee again (body, five heads, blinks, whistle frames, air streaks) rising behind a hill of striped pitch, three large trophies in bronze, silver and gold with 29-frame 'out' sequences each, a wide gold light burst in 24 frames, green star and sparkle shapes, and a full-screen dark wolf silhouette with glowing blue eyes.",
 "The same flat-drawn wolf and glossy trophies as elsewhere, staged as a scene.",
 "Flat cel wolf, painted trophies, additive-looking light burst on black.",
 "Measured: pitch green #86c303 29%, cream #eeefd2 14%, wolf violet #565889 8%, black #19151a 7%, gold #f5ea5c 6%.",
 "The burst and sparkles are the light; the trophies carry their own gloss.",
 "A cup presentation interrupted by the referee: comic, with a short dark beat for the silhouette (inference from the 1920x1080 'wolf' and 'wolf_eyes' parts).",
 "Turf, fur, polished metal.",
 "Four tiers (tier_4 to tier_7) in landscape and two portrait layouts; three trophies, which by their names (House_01 to House_03, 'trophies-bronze/silver/gold_out') stand where the three houses stood in the sibling game's big win. That the wolf blows the trophies away tier by tier is inference from those names and sequences.",
 "23 animations; intros grow with the tier by the file's key times: tier 5 0.71 s, tier 6 1.08 s with a 2.08 s loop, tier 7 3.08 s with a 4.17 s loop. Drawn sequences: 29 frames for each trophy leaving, a 24-frame light burst, 5 heads, 5 whistles, 3 blinks. No skeleton frame is shown.",
 "Spine 4.1.24, 43 bones, 43 slots, no meshes; 142 parts on five pages; trophies 324 px, the burst 468x182, the pitch strip 3888x1108.",
 "The celebration is cast from the game's own characters and prizes rather than generic coins and banners.")
d["bigwin_particles"] = u(
 "Big-win particles",
 "The four pictures thrown as particles in a big win. Not seen on a real screen.",
 "A gold football coin, a gold star, a red boot and a football, each with a soft glow rim.",
 "The game's own objects at icon size.",
 "Painted, glossy, with a pale outer glow so they read over any background.",
 "Measured: cream #f6f4ea 18%, pale gold #f5d8a2 15%, gold #f7cf59 8%, dark grey #292c2f 10%, blue #86a3ca 6%.",
 "Top-left light.",
 "Confetti made of the theme.",
 "Gold, leather, synthetic boot.",
 "Four particles.",
 "Moved by the client's particle system; no frames of their own.",
 "'Red 7 Exporter' sheet, four frames of 130 to 142 px.",
 "Even the particle shower is themed: coin, star, boot and ball instead of generic coins.")
def fx(title, role, subject, colour, motion, construction, notes, style="Hand-drawn cartoon effect.", rendering="Flat shapes in two or three tones with soft edges, drawn frame by frame.", lighting="Self-lit; no directional light.", ambience="A quick accent, not a mood.", materials="Smoke, air or light.", variants="One sequence."):
    return u(title, role, subject, style, rendering, colour, lighting, ambience, materials, variants, motion, construction, notes)
d["transition"] = fx(
 "Scene transition",
 "The wipe between base game and feature. Not seen on a real screen.",
 "A torn red band and a torn blue band with a burst of white halftone dots.",
 "White #ffffff 57%, red #db2129 27%, blue #0b7dd3 15% (measured): the two team colours.",
 "Two animations, landscape and portrait, 1.42 s each by the file's key times; the dot burst is 12 drawn frames.",
 "Spine 4.1.24, 6 bones, 5 slots; 14 parts; bands 898x382 and 436x361.",
 "The sibling game wipes with caution tape; this one wipes with team colours and comic dots, the same idea in the new theme.",
 style="Comic-print graphic: torn paper bands and halftone dots.", rendering="Flat colour with a slight gradient; hard torn edges.", materials="Paper and print.", variants="Landscape and portrait.")
d["superwheelfire"] = fx(
 "Wedge highlight",
 "A glowing outline the size of one wheel wedge. On a real screen the MAJOR JACKPOT wedge flared in a yellow glow when a wheel symbol upgraded it; that this outline is part of that flare is inference.",
 "A yellow wedge outline with a soft glow.",
 "One colour, #ffff05 (measured 100%).",
 "One animation, 'wheel_upgrade_glow_anim', 1.87 s by the file's key times.",
 "Spine 4.1.24, 2 bones, 1 slot; one 668x1170 picture.",
 "A whole skeleton for one glowing outline: the pulse is animated by the rig, not drawn.",
 rendering="A blurred vector outline.", materials="Light.")
d["wheelparticles"] = fx(
 "Wheel particle blast and rim glow",
 "A burst of coloured sparks behind the wheel and a soft glow ring around it. Not identified on a real screen.",
 "Scattered green, cyan, magenta and orange sparks along an arc, and a pale gold ring.",
 "Pale gold #f8d77d 18%, cyan #72f7e3 14%, magenta #ed68c8 7%, green #38fa24 6%, orange #f86b20 4% (measured): the wheel's own rainbow.",
 "Two animations: the blast 1.60 s and the top glow 0.57 s by the file's key times; the blast is 34 drawn frames.",
 "Spine 4.1.24, 7 bones, 5 slots, all five additive; 35 parts on nine pages, frames 750x847, the ring 795 px.",
 "The only skeleton in the game whose slots are all additive: pure light.",
 materials="Light.")
d["wheel_fx"] = fx(
 "Wheel spin and pointer effects",
 "A streak of gold smoke that follows the turning wheel and a spark burst at the pointer. Not seen on a real screen.",
 "A curved gold and grey smoke streak, and a star-shaped orange spark burst around a gold arrowhead.",
 "Muted gold #bba778 34%, orange #fab936 26%, pale yellow #fbf58f 24% (measured).",
 "Two sequences: 'fx_spin' 31 frames and 'fx_clicker' 12 frames, about 1.3 s and 0.5 s at the sheets' 24 frames a second.",
 "'Red 7 Exporter' sheet on two pages, 43 frames, up to 810x390.",
 "The pointer's click gets its own drawn burst: the wheel is treated as a physical thing.",
 materials="Smoke and sparks.", variants="Two sequences.")
d["wheel"] = fx(
 "Wheel rim: fire ring and gold ring",
 "The rim of the prize wheel: an orange fire ring that animates and a plain gold ring. On the real screens an orange glow sits along the top of the wheel's arc.",
 "A thin ring of orange flame, and a thin gold circle.",
 "Orange #fab356 48%, red-orange #fd410c 38%, #f98324 10% (measured); 100% warm.",
 "17 drawn frames of the fire ring, about 0.7 s a loop at 24 frames a second.",
 "'Red 7 Exporter' sheet on five pages, 18 frames; the fire ring 862x864, the gold ring 764x765.",
 "The file is named 'skeleton-wheel_fire_Orange': inference, a Spine effect baked to frames.",
 materials="Fire and gold.", variants="Fire ring and static gold ring.")
d["wedge_upgrade_particle_anim"] = fx(
 "Wedge upgrade sparkle",
 "Gold sparkles that fill the outline of one wheel wedge when it is upgraded. One upgrade was seen on a real screen (the MAJOR JACKPOT wedge in a yellow flare); the sparkle itself cannot be told apart in that frame.",
 "A wedge-shaped swarm of small gold stars.",
 "Gold #fded2a 64%, orange #fca41e 33% (measured); 100% warm.",
 "36 drawn frames, 1.5 s at 24 frames a second.",
 "'Red 7 Exporter' sheet on five pages, frames up to 479x793.",
 "The sparkle is shaped to the wedge, so it reads as 'this prize changed'.",
 materials="Light.")
for size, n, w in (("l", 30, "1148x244"), ("m", 32, "1015x229"), ("s", 31, "836x222")):
    d["wheel_trail_particle_anim_" + size] = fx(
     "Wheel trail, " + {"l": "long", "m": "medium", "s": "short"}[size],
     "A streak of coloured sparks that travels from a reel cell toward the wheel; one of three lengths. Seen on a real screen: green, cyan and pink sparks rise from the wheel symbol on reel 4 to the wheel; which length that was is not known.",
     "A horizontal comet of green, pink, cyan and orange sparks with small white crosses.",
     "Green, magenta, pale gold and orange in near equal parts (measured, for example #32f42d, #ee71be, #e4dbb0, #f46921).",
     f"{n} drawn frames, about 1.3 s at 24 frames a second.",
     f"'Red 7 Exporter' sheet, frames up to {w}.",
     "Three lengths of one effect, for near, middle and far cells: the trail is drawn to length instead of being stretched.",
     materials="Light.", variants="Long, medium and short versions are separate units.")
d["reset_anim"] = fx(
 "Reset smoke",
 "A large puff of smoke that covers the wheel when it resets. Not seen on a real screen.",
 "A dome of cream cartoon smoke that swells into a wide cloud with flying bits and clears.",
 "Cream #f9e2cd 73%, white #fffefa 27% (measured).",
 "44 drawn frames, about 1.8 s at 24 frames a second, growing from 175x29 to 1208x650.",
 "'Red 7 Exporter' sheet on six pages.",
 "The same cream smoke as the ball trails: one smoke for the whole game.")
d["box_smoke_blast"] = fx(
 "Smoke under the goals",
 "A low spread of smoke (the folder is 'cloudunderbox', the box being the goal). Not seen clearly on a real screen.",
 "A flat bank of beige-grey smoke puffs that spreads sideways and fades.",
 "Beige #c4af88 93% (measured), semi-transparent.",
 "21 drawn frames, about 0.9 s.",
 "'Red 7 Exporter' sheet on two pages, frames up to 955x370.",
 "Darker and flatter than the trail smoke, so it sits under the goal as a shadow of dust.")
d["box_smoke_blast_hard_hat"] = fx(
 "Smoke burst, white",
 "A burst of white puffs and specks; by its name the burst of the red ball (the 'hard hat') being collected. Puffs burst at both goals on a real screen; which sheet each came from is not known.",
 "Round white puffs flying apart with small specks.",
 "White #ffffff (measured 100%).",
 "16 drawn frames, about 0.7 s.",
 "'Red 7 Exporter' sheet on two pages, frames up to 851x546.",
 "Pure white so the client can tint it; that it is tinted is inference.")
d["box_smoke_blast_reel"] = fx(
 "Smoke burst on the reels",
 "The puff where a collected ball leaves its cell. Seen on real screens: a cream puff sits on the bottom-left red ball as its trail leaves.",
 "A compact cream puff with a white core that swells and fades.",
 "Cream-white #fef8f0 65%, peach #f7d7bb 35% (measured).",
 "16 drawn frames, about 0.7 s.",
 "'Red 7 Exporter' sheet on one page, frames 65x54 to 328x238.",
 "The 'puff' of the title, kept in a game about goals.")
d["box_smoke_blast_with_sparkle"] = fx(
 "Smoke burst with sparkles",
 "The burst where a ball's trail arrives at a goal. Seen on real screens: a cream puff at the red goal after red balls were collected, and one with yellow flecks at the blue goal.",
 "A cream puff with yellow-green flecks shooting outward.",
 "Cream-white #fdf8ef 57%, peach #f7dab7 33%, yellow #fdf362 10% (measured).",
 "16 drawn frames, about 0.7 s.",
 "'Red 7 Exporter' sheet on one page, frames up to 875x456.",
 "Arrival is marked brighter than departure: the eye is led to the goal.")
for size, n, w in (("l", 21, "1166x282"), ("m", 19, "722x212"), ("s", 17, "530x167")):
    d["box_smoke_tail_" + size] = fx(
     "Ball smoke trail, " + {"l": "long", "m": "medium", "s": "short"}[size],
     "The trail of smoke a collected ball leaves on its way to a goal; one of three lengths." + (" Seen on a real screen: a long cream trail runs from the bottom-left red ball diagonally up the reels toward the red goal." if size == "l" else " The long version was seen on a real screen; which length each cell uses is not known."),
     "A rope of round cream puffs with a white core, and a second 'to reel' sequence of the same trail; grey fading puffs at the end.",
     "Cream-white #fdf5eb about 60%, peach #f3d5bb about 35%, tan #c9ac94 (measured).",
     f"Two sequences of {n} frames each (out, and 'to reel'), under a second at 24 frames a second.",
     f"'Red 7 Exporter' sheet, {2*n} frames up to {w}.",
     "The trail is the game's main base-game animation: every collected ball draws a line from the reels to its goal.",
     materials="Smoke.", variants="Long, medium and short versions are separate units; each has an out and a 'to reel' sequence.")
d["wind"] = fx(
 "Wind (the wolf's blow)",
 "The wolf's breath across the screen. Not seen on a real screen.",
 "White curved air streaks carrying yellow-green flecks, starting as thin vertical lines and widening into a gust.",
 "White #fffffc 72%, yellow #fed904 22% (measured).",
 "68 drawn frames, about 2.8 s at 24 frames a second, growing from 85x265 to 942x525.",
 "'Red 7 Exporter' sheet on eight pages.",
 "The series' signature action, kept: the wolf still blows, here across a pitch.",
 materials="Air and flecks of grass (inference from their colour).")
d["windbrickc"] = fx(
 "Wind blast with dust",
 "The heavy version of the blow, full of dust clouds. Not seen on a real screen.",
 "Dozens of tan cartoon dust puffs with a darker underside, crossed by white speed streaks, filling a 960x540 frame and thinning out.",
 "Tan #b8ac88 57%, white #fefefc 33%, darker tan #887d5c 6% (measured).",
 "165 drawn frames, about 6.9 s at 24 frames a second: the longest sequence in the game.",
 "'Red 7 Exporter' sheet on 22 pages, the largest texture budget of any effect.",
 "In the sibling game this sheet blows a brick house apart; here the same file name carries dust only. That it plays when the wolf blows the reels is inference.",
 materials="Dust.")
json.dump(d, open("/home/user/Games-AI-art/runs/2026-11-27-0814-lnw-huff-n-lots-of-goals/analysis/celebrations-effects.json", "w"), indent=1, ensure_ascii=False)
print(len(d))
