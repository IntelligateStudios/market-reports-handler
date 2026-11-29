# Reads the chosen frames of my played sessions (play, play2, play3 in the scratch folder given); writes them as WebP into <scratch>/gs
# with <scratch>/screens.json (id, stage, screen, caption) in the shape tools/add_game_screens.py reads.
import json, os, sys
from PIL import Image
S = sys.argv[1]
L = [
 ('play/00-intro','intro','Intro screen','Intro: the chef behind the grill with the three chilis in flames, the four jackpot boards (2500x, 250x, 50x, 15x), the logo 3 BLAZING CHILIS HOLD & WIN on a green chili, and the shell\'s START button, in the day street.'),
 ('play/01-open-03','intro','Opening flash','After START: a golden flash over the scene, the chef giving two thumbs up.'),
 ('play/01-open-05','main','Base game arriving','The cabinet in place: jackpot boards at the left, the small logo sign at the right, the grill above the 5x3 reels; the green chili is on its plate and the yellow one is dropping in.'),
 ('play2/buy-1b-picked','main','Base game at rest','Base game at rest: the three chilis on the grill with SPICY, HOT and BURNS and their dials; cactus, sombreros and letters on the dark plank board.'),
 ('play2/s004-a','base','Win amount','A win line through two Wild hens: a thin gold line, and 2.00 in gold numerals on the wooden pepper plate with gold coins.'),
 ('play2/s009-b','base','Chili symbols land','A yellow Chili (2, HOT) and a red Chili (BURNS) on the reels among Wild hens; the yellow chili on the grill lifts off its plate.'),
 ('play3/buy-2','feature','Buy Feature window','The shell\'s Buy Feature window with the game\'s two cards: Hold & Win and All Chilis Hold & Win (free-play money).'),
 ('play3/tr-08','bonus','Bonus trigger: the chef','The bought bonus triggers: the three chilis burn on the grill, the words swell, and the chef holds his hands to his mouth as fire and gold coins burst out.'),
 ('play3/tr-10','bonus','Chilis activated','All three chilis activated: the words are replaced by the marks +1, x2 and an up-arrow.'),
 ('play3/tr-16','bonus','Bonus Game splash','BONUS GAME on the tall red board with a tile roof: the three effects with their rules over the three flaming chilis, FILL A REEL WITH CHILI SYMBOLS TO COLLECT THEIR CASH PRIZES, and START.'),
 ('play3/in-2','bonus','Change of scene','The change of scene: the grill alone on a red-orange fire screen, the chilis jumping in flames and smoke.'),
 ('play3/in-6','bonus','Hold & Win arriving','The night street arrives: lit windows and bulbs, the wooden pepper plate with WIN and the 1 2 3 respin counter at the right, the grill plates glowing.'),
 ('play3/hw-004','bonus','Bonus row','The red chili\'s effect: a row of locked red Chilis (5 each) arrives above the reels.'),
 ('play3/hw-028','bonus','Hold & Win: fire streak','Only Chilis and empty positions (brown diamonds) remain; a fire streak crosses the board to a landing chili; round counters beside the jackpot boards read 5, 10, 10 and 7.'),
 ('play3/hw-041','bonus','Hold & Win: +1 on every prize','The green chili\'s effect: +1 marks in black and gold fly down to every locked Chili; the bonus row sits in a gold outline; an empty position of the middle reel burns.'),
 ('play3/hx-038','bonus','A reel is collected','A full reel is collected: its Chilis (85, 26, 6) flare and fly up to the win plate while the rest of the board dims.'),
 ('play3/hx-055','bonus','Hold & Win: late','Late in the bonus: 123 on the win plate, one respin left, values grown to 346 on the bonus row, empty positions burning.'),
 ('play3/hy-001','bonus','MINI jackpot','The MINI jackpot: JACKPOT in gold across the board, the purple MINI word large over the reels, 15 in gold, coins and streamers.'),
 ('play3/hy-005','bonus','Total win','TOTAL WIN 138.00 on the tall red board, with the three chilis in flames and falling coins.'),
 ('play/h00','help','Help: logo and low pays','The shell\'s help page: the one-line logo and the pays of 10, J, Q and the next symbols.'),
 ('play/h02','help','Help: win lines and Wild','An example win line of sombreros, and three Wild hens side by side.'),
 ('play/h03','help','Help: Blazing Chilis','The three chilis on the grill and their symbols with 1x, 2x and 5x.'),
 ('play/h04','help','Help: Hold & Win','The three effects (+1x, x2, an added row) with the 1 2 3 counter.'),
 ('play/h05','help','Help: jackpots','The Hold & Win rules and the four jackpot boards.'),
]
out = os.path.join(S, 'gs'); os.makedirs(out, exist_ok=True)
for f in os.listdir(out): os.remove(os.path.join(out, f))
screens = []; n = {}
for i, (f, stage, screen, cap) in enumerate(L):
    n[stage] = n.get(stage, 0) + 1
    sid = '%02d-%s-%02d' % (i, stage, n[stage])
    Image.open(os.path.join(S, f + '.jpg')).convert('RGB').save(os.path.join(out, sid + '.webp'), quality=88, method=6)
    screens.append({'id': sid, 'stage': stage, 'screen': screen, 'caption': cap})
json.dump({'game': 'octoplay-3-blazing-chilis-hold-and-win', 'captured': ['2026-11-27'], 'screens': screens}, open(os.path.join(S, 'screens.json'), 'w'), indent=1, ensure_ascii=False)
print(len(screens))
