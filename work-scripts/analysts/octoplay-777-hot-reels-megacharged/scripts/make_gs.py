# Reads the chosen PNG frames of the play sessions in the analyst's scratch folder; writes them as WebP into <scratch>/gs with
# <scratch>/screens.json (id, stage, screen, caption) in the shape tools/add_game_screens.py reads.
import json, os, sys
from PIL import Image
S = sys.argv[1]
L = [
 ('playA/01-intro.png','intro','Intro screen','Intro: the gold 777 over HOT REELS MEGA CHARGED in flames on the orange ray backdrop, the three jackpot plaques (MINI, MAJOR, MINOR) above, a blue, a red and a purple seven below, yellow neon frames, and the shell\'s START button.'),
 ('playA/02-transition-02.png','intro','Intro to game transition','After START: the backdrop turns blue-violet, the logo words swell and tip, gold 777 coins pour around it and gems fall from the top.'),
 ('playA/03-base.png','main','Base game at rest','Base game: the cabinet on the purple ray backdrop with red neon frames. From the top: the MINI, MAJOR and MINOR plaques with their values, the logo between the Crown and Wild pays, the paytable rows for the sevens and the fruit, and the 5x3 reels; the shell\'s menu, autoplay, stake, BUY FEATURE and spin buttons.'),
 ('playA/s05-0.png','base','Spin in motion','A spin: reels turning inside the gold frame; the neon frames behind the cabinet have moved.'),
 ('playA/s02-2.png','base','A 777 block passes','A dark red 777 block in steep perspective slides in at the lower left behind the cabinet; red triple sevens, a Wild and crowns on the reels.'),
 ('playA/s12-2.png','base','Line win','A win: gold win lines with diamond ends across the reels, the winning grapes outlined in red-white light, a Wild in flames, the amount in the gold numerals.'),
 ('playA/s13-3.png','base','Win amount counting','The win amount large across the reels, with gold coins flying up and a cyan arc on the cabinet\'s right edge.'),
 ('playA/s42-3.png','base','Wilds and a flying seven','Three Wilds on the reels; a small gold seven leaves the left one, outside the frame, and 777 blocks cross the backdrop at the left.'),
 ('playA/90-after.png','base','Sevens win: paytable row lit, jackpots charged','A win of mixed sevens: the "any sevens" row of the paytable turns gold, a gold seven flies up from the Wild, cyan bolts strike the MINI plaque, whose value has grown (MINI 10x, MAJOR 783x, MINOR 81x).'),
 ('featC/d012.png','base','Reel anticipation','Three FREE SPINS symbols landed and the last reel still turning as a blue-violet column with white lightning.'),
 ('featB/p0-panel.png','buy','Buy Feature window','The shell\'s Buy Feature window: the Free Spins card with the game\'s key art (three sevens in flames) and the provider\'s shared Double Chance card.'),
 ('featB/p1-confirm.png','buy','Buy confirmation','Confirming the Free Spins buy with free-play money.'),
 ('featB/b005.png','feature','Free Spins trigger','Three FREE SPINS symbols on the reels; the cabinet\'s outline flashes cyan and white.'),
 ('featB/b013.png','feature','Trigger: the three sevens appear','A blue, a red and a purple seven grow out of the scatters over the reels, with fire along the paytable.'),
 ('featB/b058.png','feature','Free Spins splash','Splash over the dimmed cabinet: a gold 10, FREE SPINS between flames, three red triple sevens burning (they cycle from blue, red and purple to all red), and the shell\'s START button.'),
 ('featD/e023.png','feature','Fire transition','Into Free Spins: cartoon flames sweep the screen while the backdrop turns orange.'),
 ('featB/c018.png','free-spins','Free Spins: gold 777 blocks','Free Spins: the orange and red ray backdrop, yellow neon frames, red 777 blocks on gold extrusions at both sides, a Wild locked on the reels, and the spin counter (2/10) where the spin button was.'),
 ('featB/c023.png','free-spins','Free Spins: line win with a locked Wild','A win through the locked Wild: gold win lines, fire on the Wild, coins in the air.'),
 ('featD/e088.png','free-spins','Free Spins: win and tally','A win amount over the reels with coins, the running total on a dark plate under the reels, and the paytable row lit.'),
 ('featD/e093.png','free-spins','Free Spins: electricity','White arcs cross the orange backdrop toward the jackpots after a win with the Wild (MINI grows to 9x).'),
 ('featD/e110.png','free-spins','Free Spins: later spin','Spin 5 of 10: a second gold block passes at the right; the jackpots have grown to 9x, 783x and 81x.'),
]
L += json.load(open(os.path.join(S, 'gs-extra.json'))) if os.path.exists(os.path.join(S, 'gs-extra.json')) else []
L += [
 ('playA/h00.png','help','Help: logo and symbol wins','The shell\'s help page: the horizontal logo and the fruit pays.'),
 ('playA/h01.png','help','Help: sevens, crown and Wild pays','The pays of the mixed sevens, the blue, purple and red sevens, the crown and the Wild.'),
 ('playA/h03.png','help','Help: 777 lines and Wild','The 777 Lines rule and the Wild picture.'),
 ('playA/h04.png','help','Help: jackpots','The three jackpot plaques and the jackpot rules.'),
 ('playA/h05.png','help','Help: Free Spins','The Free Spins picture and rules.'),
 ('playA/h06.png','help','Help: win lines','The ten win lines.'),
]
out = os.path.join(S, 'gs'); os.makedirs(out, exist_ok=True)
for f in os.listdir(out): os.remove(os.path.join(out, f))
screens = []; n = {}
for i, (f, stage, screen, cap) in enumerate(L):
    n[stage] = n.get(stage, 0) + 1
    sid = '%02d-%s-%02d' % (i, stage, n[stage])
    Image.open(os.path.join(S, f)).convert('RGB').save(os.path.join(out, sid + '.webp'), quality=88, method=6)
    screens.append({'id': sid, 'stage': stage, 'screen': screen, 'caption': cap})
json.dump({'game': 'octoplay-777-hot-reels-megacharged', 'captured': ['2026-11-26'], 'screens': screens}, open(os.path.join(S, 'screens.json'), 'w'), indent=1, ensure_ascii=False)
print(len(screens))
