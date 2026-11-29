from an_common import *
d = {}
def font(title, role, colour, extra=""):
    return u(title, role,
     "Digits, currency signs and the letters needed for short currency codes, in a tall high-contrast serif with ball terminals (the style of a fat Didone face).",
     "Showcard numerals: classic casino gold.",
     "A bitmap font: each glyph has a chrome-like vertical gradient with a white band across the middle, a dark inner line and a coloured outer edge.",
     colour, "Each glyph is lit as polished metal, bright in the middle band.", "Money shown as jewellery.", "Polished gold.",
     "One of five prize fonts that differ only in the colour of the outer edge.", "Static glyphs; the values on the meters stood still during play.",
     "One page of about 891x893 with an XML glyph table; the reader keeps the page whole.", extra)
d["grandJPFont.63d2da"] = font("Grand prize numerals", "The figures on the Grand meter.", "Measured: red #ad2d17 21% and dark red #601a0c, gold #fcf965 and #f7d213, brown #8e5c25. Gold glyphs with a red edge.")
d["majorFont.b366ed"] = font("Major prize numerals", "The figures on the Major meter.", "Measured: brown-gold #816024 23%, dark green #226f19 15%, gold #f7d213 and #fcf95a, green #5d9929. Gold glyphs with a green edge.")
d["maxiFont.8634a9"] = font("Maxi prize numerals", "The figures on the Maxi meter.", "Measured: dark magenta #801377 13%, magenta #ba3986 11%, gold #fcf965 and #f7d213. Gold glyphs with a magenta edge.")
d["minor.83e1b7"] = font("Minor prize numerals", "The figures on the Minor meter.", "Measured: brown-gold #845c2a 20%, gold #fcf965 13%, dark cyan #1d6a78 12%, cyan #53928b. Gold glyphs with a cyan edge.")
d["mini.f00b9b"] = font("Mini prize numerals", "The figures on the Mini meter.", "Measured: orange-gold #aa6c20 36%, brown #613613 16%, gold #fbf962 and #f7d213. Gold glyphs with an orange-gold edge.")
d["coin.bc50be"] = u("Coin value numerals (ivory)", "Values shown on coins in the bonus (inference from the name; not seen in play).",
 "The same tall serif numerals and currency signs in ivory with a heavy black outline.", "Showcard numerals.", "Flat ivory face with a faint marbling and a thick black edge.",
 "Measured: black #020202 45%, ivory #ede8d8 39%.", "Flat.", "Clear and readable on a busy coin.", "Ivory or bone.", "One of three coin fonts: ivory, yellow, orange.", "Static.", "One 874x873 page with an XML glyph table.", "")
d["coinsYellow.85e518"] = u("Coin value numerals (yellow)", "Coin values, yellow version.", "The same numerals in yellow gold with a black outline.", "Showcard numerals.", "Gold gradient face, thick black edge.",
 "Measured: black 46%, gold #ebcf0a 29%, brown #5b400b, orange-gold #c68e0d.", "Light from above.", "Readable gold.", "Gold.", "Yellow variant.", "Static.", "One 874x874 page.", "")
d["coinsOrange.56c4b2"] = u("Coin value numerals (orange)", "Coin values, orange-red version, probably for the Ignite feature (inference from its fire colours).", "The same numerals in an orange-to-red fire gradient with a black outline.", "Showcard numerals.", "Hot gradient face with a pale core, thick black edge.",
 "Measured: black 47%, orange #d67613 24%, red #b52e09, brown #551e0a, gold #f2c521.", "Glows from inside.", "Heated metal.", "Molten gold.", "Orange variant.", "Static.", "One 874x874 page.", "")
d["bigWinFont.c55a7e"] = u("Win amount numerals (pink chrome)", "The amount of a win, shown over the reels.", "Tall serif digits in pink-white chrome with a dark magenta edge.", "Showcard numerals.", "Chrome gradient from white to pink with a dark magenta outline.",
 "Measured: pale pink #fce4fa 38%, dark magenta #3a071d 22%, pink #f7abf6 12%, magentas #691045 and #8c1e78.", "Polished, bright in the middle.", "The one cool-pink note on a red and gold board, so the amount cannot be missed.", "Pink chrome.",
 "Digits, comma and point only.", "Seen in the real win screen: 7.80 in these digits over the reels, counting up.", "One 580x608 page.", "Matches the magenta win frame.")
d["spinsFont.257332"] = u("Spins counter numerals", "The count of spins left in the bonus (inference from the name and the freeSpinsRemaining plate; not seen in play).", "The digits 0 to 3 only, in gold with a quilted diamond texture and a magenta edge.", "Jewelled showcard numerals.", "Textured gold face, magenta outline.",
 "Measured: gold-brown #c38d27 28%, near-black magenta #210421 17%, gold #e8cc49 15%, magenta #c91cbd 10%.", "Top light.", "Tension: the number that matters in a respin bonus.", "Hammered gold.",
 "Four digits: a counter that never shows more than 3, which fits a hold-and-respin bonus that resets to 3 (inference).", "Static.", "One 265x405 page.", "")
d["activeFont.99ac25"] = u("Feature-active lettering", "Short words in several scripts for a feature being active (inference from the name activeFont).", "Heavy slab-like capitals in yellow with an orange edge, including Latin, Cyrillic and Japanese and Chinese characters.", "Bold showcard lettering.", "Yellow-to-orange gradient with an orange outline and a soft bevel.",
 "Measured: gold #fdde0d 52%, orange #fd8006 45%.", "Top light.", "Loud and warm.", "Enamel.", "One font with only the glyphs its few words need in each language.", "Static.", "One 959x959 page; the glyph set shows the game is localised into at least Japanese, Chinese and a Cyrillic language.", "")
d["bonusBgdanim_2_png.673d17"] = u("Feature words: Collect and Ignite", "The words that hang over the blue and orange lamps, and their turn when a feature becomes active.",
 "Collect in yellow blackletter-like script with a blue extrusion and Ignite in yellow-orange with a red extrusion, each shown flat and in frames where the word swings round in 3D; a yellow fire burst is packed with them.",
 "Decorative script between blackletter and Arabic-inspired calligraphy, extruded in 3D.", "Flat yellow faces; the turning frames are 3D renders with deep coloured sides.",
 "Measured: pale gold #f7e377 36%, gold #fdf413 10%; warm 91%. The extrusions are blue for Collect and red-orange for Ignite.", "Front-lit faces.", "Storybook titles.", "Painted metal letters.",
 "Two words, each at rest and in 5 turning frames (the files call the turning sets Collect Active and Double Active).", "A 5-frame swing of the word; a 16-frame fire burst.", "27 parts; words about 340x72.", "")
d["bonusBgdanim_6_png.0d4d81"] = u("Feature word: Jackpot", "The word over the middle lamp and its turn.", "Jackpot in yellow script with a red extrusion, flat and in turning frames where the red sides dominate.", "The same decorative script.", "Flat yellow face, deep red 3D sides in the turning frames.",
 "Measured: red #f11306 20% and #a82409 15%, gold #fdf455 14%, orange #ef9515 11%.", "Front-lit.", "The loudest of the three words.", "Painted metal letters.", "At rest and two 5-frame turns.", "5-frame swings.", "11 parts; the word is 340x90.", "")
save("typography", d)
