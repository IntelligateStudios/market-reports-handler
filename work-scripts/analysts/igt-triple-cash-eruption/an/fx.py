import json, sys
F = "title role subject style rendering colour lighting ambience materials variants motion construction notes".split()
def u(*v):
    assert len(v) == len(F), len(v)
    return dict(zip(F, v))
BLACK = "Frames on a black ground without alpha, meant to be added over the scene as light (inference from the black ground and the page name _jpg; the blend mode is in the binary skeleton and was not read)."
A = {}
A["bigWinAnims_png"] = u(
 "Big win lettering, coins and shines",
 "The pieces of the win celebration: the tier words and everything that flies around them. No celebration tier was reached in this run, so this is read from the parts only.",
 "The words BIG, WIN, MEGA, EPIC, HUGE and MASSIVE in letters of cracked, glowing lava rock; every letter again as a small burning glyph (20 frames each); a spinning gold coin, a diamond, a star flare, a lens shine and debris.",
 "Heavy slab lettering made of molten rock: dark crust with orange cracks, a bright rim.",
 "Painted texture inside hard letter shapes, soft orange glow outside; the coin is a smooth gold render in six turning frames.",
 "Orange #f36b26 (44%) and #faac36, dark red #5d160f; fully warm.",
 "The cracks and rims are self-lit; a separate round glow (big_win_shine0) sits behind.",
 "Weighty and hot: the words look as if they came out of the crater.",
 "Lava rock, gold, diamond.",
 "Five tier words over one WIN; per-letter burning copies for the letters a, b, c, e, g, h, i, m, n, p, s, u, v.",
 "A Spine 4.0 skeleton (binary, not drawn here); the layout names winTier1In and winIdle. The per-letter 20-frame shines suggest each letter flares in turn (inference).",
 "299 parts on a 2016x653 page: six words, 13 letters x 20 frames, coins in 6 frames, single flares.",
 "The celebration is built from lettering and light alone: no figure, no scene.")
A["bigWinAnims_jpg"] = u(
 "Big win text fire",
 "A small fire loop for the big win lettering.",
 "A knot of red and yellow flame with dark gaps, like lava seen through cracks.",
 "Hand-drawn stylised fire.", BLACK,
 "Dark red #5a1704, brown #923307, orange #da980b, gold #f6e411.",
 "Self-lit.", "Smouldering.", "Fire.", "One.",
 "big_win_txt_fire, 20 frames.",
 "20 parts of 160x144.",
 "Probably masked into the letters (inference from its name).")
A["fireworks_jpg"] = u(
 "Fireworks",
 "Gold firework bursts; the layout names an animation firework2. Not seen in play in this run.",
 "A yellow-white burst that opens into a round spray of gold dots and fades to faint specks.",
 "Photographic-looking particle burst.", BLACK,
 "Orange-gold #deb53f and #b5792f, light gold #f6ec6a, on black.",
 "Self-lit.", "Festive; the only effect in the game that is not fire or lava.", "Sparks.",
 "One burst in frames of growing size (250, 400, 700 px).",
 "firework1, 11 frames on this page and 3 more on the next.",
 "11 parts on a 2002x1552 page.", "")
A["fireworks_2_jpg"] = u(
 "Fireworks, fading frames",
 "The last frames of the firework burst.",
 "A wide, thinning spray of orange and gold dots.",
 "As the first page.", BLACK,
 "Brown and orange (#ba6330, #867151, #caa970) on black.",
 "Self-lit.", "Dying sparks.", "Sparks.", "One.",
 "firework1_00009 to _00013, 3 frames of 800x800.",
 "3 parts on a 1601x1601 page.", "")
def fx(title, role, subject, colour, motion, construction, notes="", style="Simulated-looking fire and smoke, not drawn outlines.", rendering=BLACK, lighting="Self-lit.", ambience="Heat and impact.", materials="Fire.", variants="One."):
    return u(title, role, subject, style, rendering, colour, lighting, ambience, materials, variants, motion, construction, notes)
A["buyBonusAnims_2_jpg"] = fx("Bonus buy spark burst", "The burst of sparks when a bonus buy card is shown or chosen (inference from its skeleton, buyBonusAnims).",
 "A tight knot of yellow-white sparks that scatters outwards.", "Light gold #fefdec and #f7f6a2, yellow #aea852, on black.",
 "explosion, 12 frames here (00 to 22).", "12 parts of 650x436 on a 1958x1754 page.", materials="Sparks.")
A["buyBonusAnims_3_jpg"] = fx("Bonus buy spark burst, fading frames", "The end of the same spark burst.",
 "A thin cloud of dim gold specks.", "Brown-gold #433912, #746522, #a69232 on black; measured dark (brightness 0.10).",
 "explosion, 9 frames (24 to 40).", "9 parts of 650x436.", materials="Sparks.", ambience="Fading.")
A["fgCounterCollectAnims_jpg"] = fx("Collector fire frame", "A burning rectangle that surrounds the collector plate (folder fireball_collector).",
 "A wide rounded rectangle of orange flame on black.", "Orange #d49f50, gold #f3d986, brown #9c4b19.",
 "fireball_collector, 16 frames.", "16 parts of 585x205.", "The same idea as the win frame, stretched to a plate.")
A["fgCounterCollectAnims_2_jpg"] = fx("Embers (collector)", "Rising embers behind the collector plate.",
 "A scatter of small orange sparks.", "Brown and orange (#57260f, #8a4423, #b86034) on black.",
 "fireEmbers, 22 frames (00030 to 00051).", "22 parts of 164x193.", "The same ember frames ship again with the respin counter: each atlas carries its own copy.", materials="Embers.", ambience="Background heat.")
A["fgCounterCollectAnims_3_jpg"] = fx("Hit burst (collector)", "The burst when a value hits the collector.",
 "A yellow-white star burst with an orange edge and a dark centre.", "Gold #faf249 (26%), orange #ee6f1b and #eeaf31, brown #4f3015.",
 "volcanoHit1, 22 frames.", "22 parts of 151x141.", "A copy of the volcano hit burst.")
A["collectorExplosionAnims_jpg"] = fx("Collector explosion", "The same hit burst as its own small skeleton (animation collectorExplosion in the layout); in the bonus screens a burst of this kind sits on a cell as a value is collected or multiplied.",
 "A yellow-white star burst with an orange edge.", "Gold #faf351 (25%), orange #ed6f1d, brown #4f3015.",
 "volcanoHit1, 22 frames.", "22 parts of 151x141 on a 1673x285 page.", "Third copy of this sequence in the package.")
A["freeSpinsIndicatorAnims_2_png"] = fx("Respin counter burst", "A small explosion on a socket of the respin counter when a respin is used or restored (inference from its atlas).",
 "A yellow star burst that turns into a red smoke ring.", "Gold #fdf04e (32%), orange #ee4607 and #f2b322.",
 "explosion, 25 frames.", "25 parts of at most 88x92, with alpha.", rendering="Soft-edged frames with alpha.")
A["freeSpinsIndicatorAnims_3_png"] = fx("Respin counter glow", "A glow that runs along the respin counter's edge.",
 "A short orange light bar with a soft trail, moving from the bottom edge to the top edge of a small rectangle.", "Orange #fe682d (78%) and #fec370.",
 "frameGlow, 30 frames.", "30 parts of about 125x52, with alpha.", rendering="Very soft (measured soft edge 0.96), with alpha.", materials="Light.", ambience="A small pulse.")
A["freeSpinsIndicatorAnims_jpg"] = fx("Embers (respin counter)", "Embers around the respin counter.",
 "A scatter of small orange sparks.", "Brown and orange (#552612, #84462a, #b0633f) on black.",
 "fireEmbers, 22 frames.", "22 parts of 164x193.", "The same frames as the collector's embers.", materials="Embers.", ambience="Background heat.")
A["bonusAnticipation_jpg"] = fx("Bonus anticipation frame", "A square of fire around a cell while the game waits to see whether the bonus triggers (animation bonusAnticipation in the layout).",
 "A square ring of red-orange flame with a white-hot inner line.", "Red #d33f29 (25%) and #f08261, near white #fcf3e6.",
 "bonusAnticipation, 30 frames.", "30 parts of 310x288.", "Redder and whiter than the orange win frame: the hotter of the two cell frames.", ambience="Tension.")
A["swirlAnims_jpg"] = fx("Vortex particles and pink glow", "Particle clouds that turn over the red vortex on the intro and feature panels.",
 "A round cloud of fine red particles; a cluster of pink, white and orange glowing dots.", "Red #911e11 and #e46d5e, pink #f48ea8, light magenta #facbeb.",
 "swirlParticles 10 frames here, glowParticles 22 frames.", "32 parts (420x354 and 324x316) on a 2046x2024 page.", materials="Dust, light.", ambience="A slow storm.", notes="Pink is used here and in the intro haze: the game's fire leans to magenta rather than to pure orange.")
A["swirlAnims_2_jpg"] = fx("Vortex particles, later frames", "The rest of the red particle cloud.",
 "A round cloud of fine red particles.", "Red #931b0a and dark red #360b07.",
 "swirlParticles, 13 frames (00010 to 00022).", "13 parts of 420x354.", materials="Dust.", ambience="A slow storm.")
A["volcanoAnims_jpg"] = fx("Embers (volcanoes)", "Embers rising around the feature volcanoes.",
 "A tall scatter of small orange sparks.", "Brown and orange (#552812, #844727, #b06238) on black.",
 "embers, 10 frames.", "10 parts of 146x262.", materials="Embers.", ambience="Background heat.")
A["volcanoAnims_2_jpg"] = fx("Small lava explosion", "A small burst at a volcano's crater.",
 "A ball of red and yellow fire that opens and breaks up.", "Gold #faec0f, orange #de650f and #f0a217, red #98260c.",
 "explosion, 13 frames.", "13 parts of 150x130.", style="Hand-drawn stylised fire.")
A["volcanoAnims_2_png"] = fx("Crater halo", "The ring of fire that floats over a volcano's crater when its feature is live (seen over all three volcanoes at the trigger and through the bonus).",
 "A tilted ellipse of white-hot light with a red flame trail.", "Red #fc522b (64%), light orange #fef4dd, orange #fb9663.",
 "glowArounVolcanoPng, 17 frames: the flame runs around the ring.", "17 parts of about 245x138, with alpha.", "A halo is how the game marks an active feature: one small shape, readable at thumbnail size.",
 rendering="Soft glow with alpha (measured soft edge 0.83).", ambience="Charged, ready.")
A["volcanoAnims_3_jpg"] = fx("Crater glow", "The glow inside a volcano's crater.",
 "A small yellow ellipse of light.", "Gold #fdf574 (39%), orange #c68923 and #e8ba3d, brown #471c05.",
 "glowInVolcano, 6 frames.", "6 parts of 73x43.", materials="Light.", ambience="A pilot light.")
A["volcanoAnims_3_png"] = fx("Lava fountain", "The spray of lava from a volcano when a fireball arrives.",
 "A fountain of yellow-orange droplets that rises and falls back in two arcs.", "Orange #fc9a2d (72%), gold #fef36a, near white #fefef0.",
 "lavaEruption, 19 frames.", "19 parts of about 120x225, with alpha.", rendering="Soft particles with alpha.", materials="Lava droplets.")
A["volcanoAnims_4_jpg"] = fx("Lava column", "The tall column of fire of a volcano's full eruption (seen at the bonus trigger).",
 "A rising orange fireball on a thin stem that spreads into a cloud of sparks.", "Orange #fa6c17 (50%) and #fdb83a, dark orange #be3405.",
 "lavaEruption2, 35 frames on this page (up to 329x521).", "35 parts on a 2038x1770 page.", ambience="The pay-off moment.")
A["volcanoAnims_5_jpg"] = fx("Lava column, further frames", "More frames of the same eruption column.",
 "A tall plume of orange fire with bright streaks.", "Orange #fc7e15 (55%) and #e74105, dark red #5a1903.",
 "lavaEruption2, 14 frames.", "14 parts of about 335x525 on an 1861x1391 page.", ambience="The pay-off moment.")
A["volcanoAnims_4_png"] = fx("Eruption with smoke", "A second eruption drawn with its own smoke: a yellow fire head on a column of dark brown smoke.",
 "A bright yellow flame on top of a rising, twisting brown smoke column that thins to a wisp.", "Brown #3a1b0b (61%), gold #fef433, orange #ef8821.",
 "volcanoEruption1, 34 frames, up to 148x683.", "34 parts on a 1475x1539 page, with alpha.", rendering="Painted frames with alpha; the dark smoke needs alpha because it cannot be added as light.", materials="Fire, smoke.", notes="The one dark effect among the light ones.")
A["volcanoAnims_6_jpg"] = fx("Transition fire cloud", "The fire cloud of the scene change into the bonus (folder transitionPng): in the real screens the board whites out in orange with rocks flying at the camera.",
 "A round red-orange cloud with a bright ring that grows to fill its square.", "Red #8d321f (56%) and #ce441f on near black.",
 "transitionPng, 15 frames on this page.", "16 parts up to 511x512; scaled up to cover the screen (inference).", ambience="Everything burns for a second.")
A["volcanoAnims_7_jpg"] = fx("Transition fire cloud and first masks", "More of the transition: the fullest fire-cloud frames and the first two black-and-white mask frames.",
 "A square filled with rolling red cloud; a white square with a small black blot.", "Dark red #65211a and black, with pure white on the mask frames.",
 "transitionPng 7 frames (49 to 61); transitionBW_00 and _01.", "9 parts of 512x512.", notes="The black-and-white frames are mattes for the colour frames: the picture and its mask ship as two opaque pages instead of one page with alpha (inference from the matching names and shapes).")
A["volcanoAnims_8_jpg"] = fx("Transition masks, frames 02 to 10", "Black-and-white mattes of the transition cloud.",
 "A black blot on white that grows from a dot to most of the square.", "White, greys and black only.",
 "transitionBW, 9 frames.", "9 parts of 512x512 on a 1540x1540 page. Which of the two 1540x1540 files is this page was decided by eye (the frames that start small).", materials="None: a mask.", ambience="None: a mask.", lighting="None.", rendering="Opaque greyscale.", style="A matte, not a picture.")
A["volcanoAnims_9_jpg"] = fx("Transition masks, frames 11 to 19", "The later mattes of the transition cloud.",
 "A large grey cloud shape with a black edge on white, breaking up.", "Greys, white and black only.",
 "transitionBW, 9 frames.", "9 parts of 512x512.", materials="None: a mask.", ambience="None: a mask.", lighting="None.", rendering="Opaque greyscale.", style="A matte, not a picture.")
A["volcanoAnims_10_jpg"] = fx("Transition masks, last frames", "The last three mattes of the transition.",
 "Two pale grey cloud shapes and a plain white square.", "White #fcfcfc and greys.",
 "transitionBW_20, _21 and transitionPng_22.", "3 parts of 512x512 on a 1540x514 page.", materials="None: a mask.", ambience="None: a mask.", lighting="None.", rendering="Opaque greyscale.", style="A matte, not a picture.")
A["volcanoAnims_11_jpg"] = fx("Volcano explosion with mattes", "The large explosion of a volcano, as colour frames and matching black-and-white mattes.",
 "A yellow-white fireball that swells into an orange cloud with a dark core; beside it the same shapes in black on white.", "Gold #fceb4c and browns on black; white and black on the mattes.",
 "volcanoExplosion 14 frames and volcanoExplosionBW 14 frames.", "28 parts up to 453x334 on a 1985x1879 page.", notes="Colour and matte pairs again.")
A["volcanoAnims_12_jpg"] = fx("Volcano hit bursts", "Three kinds of impact burst at a volcano, the first with mattes.",
 "A yellow star burst with a dark centre (hit 1) and its black-on-white matte; a low, wide fan of flame (hit 2); a small orange spark knot (hit 3).", "Gold #fbf03b and #fbeb8a, orange #eba959, brown #4c301a; white on the mattes.",
 "volcanoHit1 22 frames, volcanoHit1_BW 22, volcanoHit2 23, volcanoHit3 24.", "91 parts of about 151x141 on a 1930x958 page.", variants="Three hit shapes.")
json.dump(A, open(sys.argv[1], "w"), indent=1, ensure_ascii=False); print(len(A))
