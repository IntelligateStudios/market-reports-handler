# scratch: the five extra sets of ten proposed backgrounds (1 Dec 2026). Writes sets.json and briefs/<id>.json.
import json, os, re
S = os.path.dirname(os.path.abspath(__file__))
BASE = ("Slot game background art, 16:9 landscape, 1920x1080, polished casual-casino style with soft 3D rendering. {scene} "
        "Keep the middle 60 percent of the width calm and slightly darker, with no objects, where a 5x3 reel window will sit; "
        "put detail only at the left, right and top edges. No reels, no symbols, no text, no logos, no user interface, no people.")
SETS = [
 ("leaders", "Follow the leaders",
  "Built from the top third by Theo Win Index: a place rather than an abstract field, three groups of elements at the edges, one hot light source behind the middle, edge brightness about 0.24 and saturation about 0.68. Each picture takes one leading game's idea (named), never its art.",
  [("Volcano temple at dusk", "Cash Eruption, Triple Cash Eruption", "An ancient stone temple courtyard at the foot of an erupting volcano at dusk, glowing lava rivers far behind the centre, carved pillars at both sides, smoke at the top."),
   ("Jade palace hall", "Money Gong Empress, Money Gong Emperor", "A grand palace hall in deep violet and gold, silk curtains at the sides, a huge bronze gong half seen at the left, gold lanterns along the top."),
   ("Night express station", "Fire Rail Express Hold And Win, Gold Blitz Express", "A steam railway platform at night, an ornate gold locomotive front at the left edge, sparks and steam drifting, a station roof of iron arches at the top."),
   ("Lightning laboratory", "Frankensteins Fortune", "A playful gothic laboratory at night, tesla coils crackling at both sides, glass jars of glowing liquid, a tall arched window with lightning at the top."),
   ("Furnace of fire orbs", "7s Fire Blitz Power Force 5", "A dark red forge chamber with five glowing fire orbs set in a stone arch along the top, embers rising, iron braziers at the sides."),
   ("Bankers' private vault", "Coin Collect Piggy Patrons, 333 Boom Banks 2 Power Combo", "A rich private bank vault with green leather and brass, towers of gold coins at the bottom corners, a brass vault door at the right, chandelier light at the top."),
   ("Cursed ship deck", "Dark Waters 3 Power Combo The Cursed Voyage", "The deck of a ghost pirate ship at night on a dark teal sea, tattered sails and rigging at the sides, green ghost lanterns, fog over the water."),
   ("Casino floor glamour", "Jewel Boom Xxx", "A luxurious casino floor at night out of focus, deep red carpet and gold trim, warm bokeh lights, velvet ropes at the bottom corners."),
   ("Cruise deck holiday", "Break The Diamond Piggy", "A sunny luxury cruise ship deck, turquoise pool and loungers at the sides, palm planters, bright sky with soft clouds at the top."),
   ("Canyon eagle sunset", "Mega Eagle Power Combo", "A red rock canyon at sunset, a huge eagle silhouette soaring at the top left, mesas at the sides, warm orange sky.")]),
 ("whitespace", "White space",
  "Themes and hues the list under-serves while its few games in them perform well (spooky median Theo 21.6 from 3 games; electric blue 17.6 from 5; cool hues on 13 of 75 edge bands; daylight nature 7 games). Small samples: a bet, not a finding.",
  [("Haunted carnival", "spooky (Frankensteins Fortune, Piggy Prizes Ghost Of Gambini, Dark Waters 3)", "A haunted carnival at night, a crooked big-top tent and a ferris wheel at the sides, purple fog, glowing jack-o-lanterns, a pale moon at the top."),
   ("Electric arctic aurora", "electric blue (Coin Strike, Voltage Blitz)", "A frozen arctic night, blue ice cliffs at both sides, a vivid green and blue aurora with electric sparks across the top, snow drifting."),
   ("Deep sea treasure trench", "cool hues", "A deep ocean trench in teal blue, coral and kelp at the sides, shafts of light from the surface at the top, a sunken chest glinting at the bottom left."),
   ("Sky island in daylight", "daylight nature", "Floating grassy islands in a bright blue sky, waterfalls pouring off their edges at the sides, white clouds and birds at the top."),
   ("Jungle ruins at noon", "daylight nature", "Overgrown jungle temple ruins in bright midday light, giant leaves and vines at the sides, a stepped stone pyramid top half hidden in mist."),
   ("Neon cyber city", "electric blue", "A futuristic city skyline at night in electric blue and cyan, glowing towers at the sides, holographic light beams at the top, rain."),
   ("Witch's moonlit forest", "spooky", "A moonlit forest of twisted dark trees, a witch's cottage window glowing at the left, floating green sparks, a huge full moon at the top."),
   ("Glacier crystal cave", "cool hues", "A crystal ice cave in turquoise and white, glowing crystals at the sides, icicles along the top, cold light from the far end."),
   ("Desert oasis by day", "daylight nature", "A desert oasis under a clear sky, palm trees and a blue pool at the sides, golden dunes in the distance, bright sun at the top right."),
   ("Storm over the sea cliffs", "electric blue", "Dark sea cliffs in a thunderstorm, waves crashing at the bottom corners, blue lightning forks at both sides, heavy clouds at the top.")]),
 ("mechanic", "Mechanic first",
  "The list's leaders are hold-and-win, coin-collect, jackpot-ladder and wheel games. Each background leaves its zones for the feature: a ladder column at the left, a collector or prize row at the top, a wheel or tower at one side, all kept off the reel window.",
  [("Jackpot ladder column", "Cash Eruption, Fire Rail Express", "A warm treasure hall with a tall empty ornate gold frame column at the far left for a jackpot ladder, a gold rail across the top, torches at the right."),
   ("Collector on a balcony", "Coin Collect Piggy Patrons, Wolf Prime Diamond X Up", "A grand hall with an empty stone balcony across the top centre where a collector character can stand, coin piles at the bottom corners."),
   ("Three pots over the reels", "Lucky Penny 3 Pots, 4 Pots Riches", "A green hillside under a rainbow, three empty stone plinths in a row along the top centre for prize pots, flowers at the sides."),
   ("Prize wheel at the side", "Bigger Piggy Bank Superwheel, Wolf It Up Again", "A carnival stage with a large empty circular frame at the far left for a bonus wheel, curtains at the right, spotlights at the top."),
   ("Tower that grows", "Dancing Drums Tower, Fire And Roses Fortune Tower", "A tall pagoda tower rising behind the right edge with empty floors to light up, red lanterns at the left, night sky at the top."),
   ("Express train of wagons", "Fire Rail Express, Super Grand Link Express", "A railway at sunset, a row of empty open wagons along the top edge for prizes to ride in, a locomotive at the left, rails at the bottom."),
   ("Coin rain sky", "Coin Strike, Thunder Coins", "A dark stormy sky with a wide open area at the top where gold coins can fall, lightning at the far sides, clouds framing."),
   ("Four meter plinths", "Cash Eruption, Money Gong", "A stone temple wall with four empty carved plaques along the top for Grand, Major, Minor and Mini meters, braziers at the sides."),
   ("Upgrade orbs track", "7s Fire Blitz Power Force 5, Voltage Blitz", "A dark arena with five empty glowing sockets in an arc along the top for feature orbs, energy pylons at the sides."),
   ("Bonus doors", "Huff N Puff series style of reveals", "A street of three closed ornate doors in the distance at the top centre for a pick bonus, lamp posts at the sides, evening light.")]),
 ("liveops", "Live-ops seasons",
  "One calendar for the US market: ten event backgrounds to swap in during the year, each the same layout rule, so a game can run seasonal skins. Halloween Golden Winner in the list shows providers already ship seasonal editions.",
  [("Lunar New Year", "Jan to Feb", "A night street festival with red lanterns strung across the top, a dragon dance figure at the left, fireworks at the right."),
   ("Valentine's Day", "Feb", "A romantic rooftop garden at dusk, pink roses and heart-shaped lanterns at the sides, soft pink sky at the top."),
   ("St Patrick's Day", "Mar", "A green Irish valley with a rainbow across the top, a pot of gold at the bottom left, shamrocks and stone walls at the sides."),
   ("Easter spring", "Apr", "A spring meadow with blossoming trees at the sides, painted eggs in the grass at the bottom corners, soft morning sky."),
   ("Fourth of July", "Jul", "A small-town harbour at night with fireworks in red white and blue at the top, star bunting at the sides."),
   ("Summer beach", "Jun to Aug", "A tropical beach at golden hour, palm trees at the sides, beach umbrellas at the bottom corners, calm sea in the distance."),
   ("Oktoberfest", "Sep to Oct", "A beer garden festival at evening, wooden beer hall facades at the sides, blue and white bunting across the top."),
   ("Halloween", "Oct", "A spooky village square at night, carved pumpkins at the bottom corners, bare trees at the sides, bats across a full moon at the top."),
   ("Thanksgiving harvest", "Nov", "A warm autumn farm at sunset, hay bales and pumpkins at the sides, falling orange leaves at the top."),
   ("Christmas and New Year", "Dec", "A snowy town square at night, decorated Christmas trees at the sides, string lights and falling snow at the top.")]),
 ("colour", "Colour science",
  "Ten palette pairs taken from the measured edge-band hues (orange 16, red 14, blue 13, green 9, magenta 9 of 75), each held at the measured median: edge brightness about 0.25, saturation about 0.68, a dark centre, and named reel-window colour opposite the background's hue.",
  [("Ember orange and teal", "orange edges, teal window", "An abstract field of warm ember orange glow at the edges fading to dark in the centre, faint teal light accents at the corners."),
   ("Crimson and gold", "red edges, dark gold window", "An abstract field of deep crimson silk folds at the sides with fine gold glints, dark centre."),
   ("Royal blue and amber", "blue edges, amber window", "An abstract field of royal blue light rays from the top corners, small amber sparks, dark navy centre."),
   ("Emerald and copper", "green edges, copper window", "An abstract field of emerald green smoke at the sides with copper metallic flecks, dark centre."),
   ("Magenta and cyan", "magenta edges, cyan window", "An abstract field of magenta neon haze at the edges with thin cyan light lines, near-black centre."),
   ("Violet and gold", "purple edges, gold window", "An abstract field of violet velvet with gold dust drifting at the top, dark centre."),
   ("Teal and coral", "cyan edges, coral window", "An abstract underwater-like field of teal light caustics at the sides with coral pink glints, dark centre."),
   ("Sunset gradient", "orange to purple edges, dark window", "An abstract sunset gradient from orange at the bottom corners to purple at the top, soft glow, dark centre."),
   ("Black and neon green", "black edges, neon green window", "An abstract black field with thin neon green circuit lines at the sides, faint glow, dark centre."),
   ("Jade and red", "green edges, red window", "An abstract field of jade green mist at the sides with small red lantern-like glows, dark centre.")]),
]
out = []
os.makedirs(S + '/briefs', exist_ok=True)
for key, title, why, items in SETS:
    items_out = []
    for i, (name, basis, scene) in enumerate(items, 1):
        pid = f"{key}-{i:02d}-" + re.sub(r'[^a-z0-9]+', '-', name.lower()).strip('-')
        prompt = BASE.format(scene=scene)
        json.dump({'id': pid, 'prompt': prompt, 'references': [], 'count': 1, 'aspectRatio': '16:9'}, open(f'{S}/briefs/{pid}.json', 'w'), indent=1)
        items_out.append({'id': pid, 'title': name, 'basis': basis, 'scene': scene, 'prompt': prompt})
    out.append({'key': key, 'title': title, 'why': why, 'items': items_out})
json.dump(out, open(S + '/sets.json', 'w'), indent=1)
print(sum(len(s['items']) for s in out), 'briefs')
