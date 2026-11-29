# Reads the chosen PNG frames of the play sessions in the analyst's scratch folder; writes them as WebP into <scratch>/gs with
# <scratch>/screens.json (id, stage, screen, caption) in the shape tools/add_game_screens.py reads.
import json, os, sys
from PIL import Image
S = sys.argv[1]
L = [
 ('playA/01-intro.png','intro','Intro screen','Intro: the wolf in dungarees, hands on hips, before the village at sunset (straw house and plank house at the left, brick house at the right), the logo above, the three Wild pigs in their frames (Builder x3, Woodworker x2, Straw Farmer) and the shell\'s START button.'),
 ('playA/02-transition-04.png','intro','Into the game: the logo assembles','After START: the meadow scene, the brick jackpot row and the hay and wood prize ladders in place, and the logo\'s words dropping in one by one over the coin heap.'),
 ('playA/02-transition-11.png','intro','Opening Boost','The opening sequence lands a Boost signpost: it grows across the reels inside a white air ring while the other symbols dim.'),
 ('playA/s06-3.png','main','Base game at rest','Base game: 5x3 reels in a thin gold frame on the meadow path. Five brick plates across the top hold MINI, MAJOR, GRAND, MEGA and MINOR; five hay plates at the left and five wood plates at the right hold cash multipliers and two jackpots; the logo with the wolf\'s head sits on a heap of coins. The shell\'s menu, autoplay, stake, EXTRA CHANCE and spin buttons are at the lower right.'),
 ('playA/s05-0.png','base','Spin in motion','A spin: the reels turning, toolboxes passing.'),
 ('playA/s11-1.png','base','A Wild lands','The Woodworker Wild (x2) lands on reel 1; the reel flashes pink-white under it.'),
 ('playB/s004-3.jpg','base','Builder Wild','The Builder Wild (x3), in a red hard hat and goggles, on the middle reel between hard hats.'),
 ('playA/s20-1.png','base','Two Wilds, a toolbox and a Boost sign','Two Straw Farmer Wilds in steel frames, the gold toolbox with its tools and a Boost signpost at rest on the reels.'),
 ('playA/s03-1.png','base','Line win','A win: a gold line across the middle row, the winning toolboxes enlarged with the amount on them, the other symbols dimmed.'),
 ('playC/s036-3.jpg','base','Win with air rings','Three tape measures win on a bent line; each sits in a white hand-drawn air ring.'),
 ('playB/s009-3.jpg','base','Win amount','The win amount in the gold numerals over the reels; five hard hats on the bottom row and the Woodworker Wild dimmed behind.'),
 ('playA/s08-2.png','base','Boost: the reels bleach','A Boost signpost lands and grows; every other symbol and the panel bleach to cream.'),
 ('playA/s09-1.png','base','Boost: the word flies to a plate','White BOOST words leave the signpost for the prize plates; the GRAND plate has risen to 2500x.'),
 ('playC/s004-3.jpg','base','Boost with three Wilds','A grown Boost signpost between three Straw Farmer Wilds; the lowest wood plate glows as it rises to 7x.'),
 ('playB/s011-3.jpg','big-win','BIG WIN','BIG WIN: the Straw Farmer pig rises over the reels beside a hay bale and a board with daisies, the pink BIG WIN words, the amount on a straw plate, piggy coins in the air and the reels dimmed purple behind.'),
]
L += [tuple(x) for x in json.load(open(os.path.join(S, 'gs-extra.json')))] if os.path.exists(os.path.join(S, 'gs-extra.json')) else []
L += [
 ('playA/h00.png','help','Help: logo and symbol wins','The shell\'s help page: the flat logo and the letter pays.'),
 ('playA/h01.png','help','Help: tool pays','The pays of the trowel, tape measure, hard hat and toolbox.'),
 ('playA/h03.png','help','Help: Piggy Wilds','The three Wild pigs and their rules: Straw Farmer, Woodworker (x2) and Builder (x3).'),
 ('playA/h04.png','help','Help: cash prizes','The hay and wood prize plates.'),
 ('playA/h05.png','help','Help: Booster','The Boost rules, with the brick jackpot plates.'),
 ('playA/h07.png','help','Help: Hold & Win','The Hold & Win picture: the three houses over their prizes, the 1 2 3 spin counter, and the wolf blowing a white cloud.'),
 ('playA/h08.png','help','Help: win lines','The win lines.'),
]
out = os.path.join(S, 'gs'); os.makedirs(out, exist_ok=True)
for f in os.listdir(out): os.remove(os.path.join(out, f))
screens = []; n = {}
for i, (f, stage, screen, cap) in enumerate(L):
    n[stage] = n.get(stage, 0) + 1
    sid = '%02d-%s-%02d' % (i, stage, n[stage])
    Image.open(os.path.join(S, f)).convert('RGB').save(os.path.join(out, sid + '.webp'), quality=88, method=6)
    screens.append({'id': sid, 'stage': stage, 'screen': screen, 'caption': cap})
json.dump({'game': 'octoplay-super-cash-boost-big-bad-bonus', 'captured': ['2026-11-26', '2026-11-27'], 'screens': screens}, open(os.path.join(S, 'screens.json'), 'w'), indent=1, ensure_ascii=False)
print(len(screens))
