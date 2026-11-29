# Reads the chosen frames of play session A in the analyst's scratch folder; writes them as WebP into <scratch>/gs with
# <scratch>/screens.json (id, stage, screen, caption) in the shape tools/add_game_screens.py reads.
import json, os, sys
from PIL import Image
S = sys.argv[1]
L = [
 ('00-intro','intro','Intro screen','Intro: the three Snakes together (red, green in the middle, blue) over the logo SERPENT GOLD: HOLD AND WIN, in the misty jungle clearing with the waterfall, a red bird at the right, and the shell\'s START button.'),
 ('01-open-00','intro','Opening wipe: snake bodies','After START: blue, red and green snake bodies, built from repeated scale strips, slide across the whole screen between fern leaves.'),
 ('01-open-01','intro','Opening wipe parting','The green bodies part and uncover the intro picture again before the reels arrive.'),
 ('01-open-05','main','Base game arriving','The base game: 5x4 reels in the vine-bound stone frame, the stone serpent above, the logo and the five jackpot plates at the left; the three collector frames at the right are still empty.'),
 ('01-open-10','main','Collectors with locked Snakes','The three Snakes sit dark inside their collector frames (red, green, blue gems on the frames).'),
 ('s001-b','feature','New Snake Unlocked: Collect','The splash NEW SNAKE UNLOCKED: the red Collect Snake large over a blue sparkling field, with SYMBOL CAN NOW LAND ON THE REELS; the game behind is dimmed.'),
 ('s002-b','main','Base game at rest','Base game at rest: map, chest, compass, helmet and letter symbols; the red frame reads COLLECT and the green and blue frames show 0/25.'),
 ('s004-b','base','Stacked symbols','A landed screen of stacked compasses, purple 10s and red Ks.'),
 ('s007-a','base','Coins thrown, statue wakes','Golden Coins (8, 2, 2, 2) and a Collect Snake on the reels: a two-coin cluster is bound in a gold chain with a lock disc reading 3, coins fly up to the statue, whose mouth and eyes glow red, and the red collector flares.'),
 ('s010-a','base','Win amount with coin shower','A win of 10.00 in the heavy gold numerals over the reels, with coins spilling from the Collect Snake.'),
 ('s023-a','base','Win lines','Several win lines at once on green Qs: gold lines with snake-head ends at the right edge; the other symbols dim.'),
 ('s028-b','base','Coins landing','New Golden Coins landing among Ks and Qs with their jade values.'),
 ('s033-a','base','Statue full: lava cracks and a hoard','A seven-coin cluster in one chain; above, the statue is cracked with lava and gold coins are heaped on both sides of it, just before the bonus.'),
 ('s034-b','bonus','Bonus Game splash','BONUS GAME: the three Snakes in a row with CLONE, COLLECT and DOUBLE, the line GOLDEN COIN SYMBOLS LOCK ON THE REELS, and START.'),
 ('b1-002','bonus','Into the Hold & Win','The bonus scene arrives: red temple walls slide in at the sides, the jungle turns to dusk colours, the board becomes 6x6 with a green gem on each empty position, the statue\'s red eyes show above, and coins rain.'),
 ('b1-009','bonus','Hold & Win: first coins locked','Three Golden Coins locked, each in its own chain; discs beside the jackpot plates count the symbols still needed (33, 27, 22, 17, 7); the 1 2 3 spin counter sits on top of the Collect frame.'),
 ('s045-a','bonus','Hold & Win: clusters','Eleven coins locked in four chained groups; a green fire ring flies to the spin counter; the MINI disc reads 2.'),
 ('h00','help','Help: logo and letter pays','The shell\'s help page: the one-line logo and the pays of 10, J, Q, K, A.'),
 ('h01','help','Help: high symbols and Wild','The pays of the helmet, chest, compass, Wild and map.'),
 ('h03','help','Help: Cash Prizes','The Golden Coin cluster rules with an example screen.'),
 ('h04','help','Help: Coins','The statue with lava in its mouth, as the help shows it.'),
 ('h05','help','Help: Snake Progress','The three collector frames: COLLECT unlocked, 0/25 and 0/25.'),
 ('h06','help','Help: Snakes','COLLECT, CLONE and DOUBLE with their rules.'),
 ('h07','help','Help: Hold & Win','The Hold & Win rules with the jackpot plates.'),
 ('h08','help','Help: Jackpots and win lines','The five jackpots and the start of the win lines.'),
]
out = os.path.join(S, 'gs'); os.makedirs(out, exist_ok=True)
for f in os.listdir(out): os.remove(os.path.join(out, f))
screens = []; n = {}
for i, (f, stage, screen, cap) in enumerate(L):
    n[stage] = n.get(stage, 0) + 1
    sid = '%02d-%s-%02d' % (i, stage, n[stage])
    Image.open(os.path.join(S, 'playA', f + '.jpg')).convert('RGB').save(os.path.join(out, sid + '.webp'), quality=88, method=6)
    screens.append({'id': sid, 'stage': stage, 'screen': screen, 'caption': cap})
json.dump({'game': 'octoplay-serpent-gold-hold-and-win', 'captured': ['2026-11-27'], 'screens': screens}, open(os.path.join(S, 'screens.json'), 'w'), indent=1, ensure_ascii=False)
print(len(screens))
