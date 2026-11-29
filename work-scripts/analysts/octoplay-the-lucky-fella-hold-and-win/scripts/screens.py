# Reads chosen PNG frames of the capture try, the run's own capture and the play and help sessions in the scratch folder;
# writes them as WebP into <scratch>/screens with a screens.json in the shape tools/add_game_screens.py reads.
import json, os, sys
from PIL import Image
W = sys.argv[1]; R = '/home/user/Games-AI-art/runs/2026-11-27-0430-octoplay-the-lucky-fella-hold-and-win/screens/'
S = [
 ('00-intro', 'intro', 'Intro screen', 'try/screens/01-loaded.png', 'Intro: the leprechaun between the pipe and the WILD mug, the five jackpot banners with their values, the logo and the shell\'s START button, on the purple backdrop with its rainbow ribbon and coloured clovers.'),
 ('01-opening', 'intro', 'Opening: the leprechaun in front of the board', 'play1/a-base.png', 'Opening sequence: the leprechaun stands large in front of the reels; pipe, mug and symbols behind him, the five jackpots locked, five dark pots below.'),
 ('02-opening-mug-and-pipe', 'intro', 'Opening: the mug and a glowing pipe', 'try/screens/spin-03-b-landed.png', 'Early in a session: a full WILD mug over reel 5, the pipe as a yellow glowing silhouette over reel 1 and a white ray burst under the logo; the board still purple-brown.'),
 ('03-main', 'main', 'Base game at rest', 'play1/a-ec2.png', 'Base game at rest: 5x3 reels on a red-brown wooden board in a wavy gold frame, the rainbow ribbon and logo above with the Spin Progress counter (10 UNLOCK, watch and mug icon), five locked jackpot banners, five dark pots, the green clover backdrop.'),
 ('04-base-01-spinning', 'base', 'Reels spinning', R + 'spin-02-a-turning.png', 'Reels in motion; the jackpot values show before the padlocks close.'),
 ('05-base-02-line-win', 'base', 'Line win', 'play1/s004.png', 'A line win: thin lines across the paying symbols, the amount 2.00 in cream and gold numerals, a Scatter glowing on reel 1, coins by the pots, the total in the shell\'s panel.'),
 ('06-base-03-golden-coins', 'base', 'Golden Coins', 'play1/s012.png', 'Two Golden Coins with their values on the top row; a coin falls towards the pots.'),
 ('07-base-04-coin-and-board', 'base', 'Base game after the first unlock', 'play1/s120.png', 'Base game later in the session (counter 15 UNLOCK, pipe icon next): a Golden Coin on reel 2, coins dropping at the left.'),
 ('08-extra-01-panel', 'buy', 'Extra Chance panel', 'play1/b-ec1.png', 'The shell\'s Extra Chance panel with the shared Double Chance card (2x). The game has no feature buy.'),
 ('09-extra-02-confirm', 'buy', 'Double Chance confirmation', 'play1/b-ec2.png', 'The confirmation of Double Chance (free-play money, 1.50 a spin).'),
 ('10-unlock-01-wild-reels', 'feature', 'Feature unlocked: Wild Reels', 'play1/s025.png', 'FEATURE UNLOCKED after 10 spins: a small copy of the board with the mug pouring, WILD, and the caption FROM MUG TO REEL, WILD WINS REVEAL!'),
 ('11-unlock-02-pipe-swap', 'feature', 'Feature unlocked: Pipe Swap', 'play1/s150.png', 'FEATURE UNLOCKED after 25 more spins: five mushrooms on the small board, a green puff in the middle, and PUFF O\' SMOKE, SYMBOLS TRANSFORMED - LUCK AWOKE!'),
 ('12-fs-01-trigger', 'freespins', 'Free Spins: the trigger spin', 'play1/s049.png', 'Three Scatters with Wild Reels on reels 2 and 4, on the spin that starts Free Spins.'),
 ('13-fs-02-splash', 'freespins', 'Free Spins: splash', 'play1/b1-000-splash.png', 'Splash: 10 FREE SPINS over a white burst, the pipe and the WILD mug, WILDS & PUFFS INCREASED WHEN UNLOCKED! and START, the game dimmed behind.'),
 ('14-fs-03-rainbow-wash', 'freespins', 'Free Spins: rainbow transition', 'play1/b1-003.png', 'After START: a rainbow washes across the whole screen as the scene changes.'),
 ('15-fs-04-wild-announce', 'freespins', 'Free Spins: the mug announces Wild Reels', 'play1/s097.png', 'A large mug with WILD in front of the dimmed purple board before Wild Reels land.'),
 ('16-fs-05-wild-reels', 'freespins', 'Free Spins: Wild Reels', 'play1/b1-014.png', 'Free Spins on the purple scene: reels 3 and 5 are columns of beer with foam on top and three WILDs each; the board is purple, the frame white and rainbow-lit, the counter reads 1/10.'),
 ('17-fs-06-win', 'freespins', 'Free Spins: a win with Wild Reels', 'play1/s053.png', 'A 12.00 win counted in cream and gold numerals over two Wild Reels, coins flying.'),
 ('18-fs-07-retrigger', 'freespins', 'Free Spins: +5 Free Spins', 'play1/s064.png', '+5 FREE SPINS over the board after two Scatters.'),
 ('19-fs-08-big-win', 'freespins', 'Free Spins: BIG WIN', 'play1/s093.png', 'BIG WIN on the wooden plaque with clover sprigs, 15.00 below, a violet haze over the game and Golden Coins tumbling.'),
 ('20-fs-09-total-win', 'freespins', 'Free Spins: TOTAL WIN', 'play1/s105.png', 'TOTAL WIN counting up at the end of Free Spins, on a magenta haze with coins.'),
 ('30-help-01-symbols', 'paytable', 'Help: symbol wins', 'help1/h00.png', 'Help page: the logo and the pays of 10, J, Q, K, A and the barrel.'),
 ('31-help-02-props-and-lines', 'paytable', 'Help: boot, mushroom, horseshoe', 'help1/h01.png', 'Help page: the pays of the boot, the mushroom and the horseshoe, and the win-line picture, a rainbow line through five horseshoes.'),
 ('32-help-03-spin-progress', 'paytable', 'Help: Spin Progress', 'help1/h02.png', 'Help page: the Spin Progress picture, five yellow icons over what each unlocks (Wild, a mushroom, the leprechaun, GRAND 2500x, BOOST).'),
 ('33-help-04-wild-reels', 'paytable', 'Help: Wild Reels', 'help1/h03.png', 'Help page: the five levels and the Wild Reels picture.'),
 ('34-help-05-pipe-swap', 'paytable', 'Help: Pipe Swap', 'help1/h04.png', 'Help page: the pipe over a row of mushrooms, and the Collector.'),
 ('35-help-06-collector-and-cash', 'paytable', 'Help: Normal Game Collector and Cash Prizes', 'help1/h05.png', 'Help page: Golden Coins with 7x and 10x beside a pot of gold.'),
 ('36-help-07-booster', 'paytable', 'Help: Bonus Booster', 'help1/h06.png', 'Help page: the BOOST arrow with x1.5 and x3.0.'),
 ('37-help-08-jackpots', 'paytable', 'Help: Jackpots', 'help1/h07.png', 'Help page: the five jackpot banners with their values on the purple field.'),
 ('38-help-09-hold-and-win', 'paytable', 'Help: Hold & Win', 'help1/h08.png', 'Help page: the Hold & Win picture, a Jackpot Coin, a 10x coin, the leprechaun with pots of gold and the 1 2 3 counter, on the purple field.'),
 ('39-help-10-free-spins', 'paytable', 'Help: Free Spins', 'help1/h09.png', 'Help page: three Scatters on the purple field.'),
 ('40-help-11-lines', 'paytable', 'Help: win lines', 'help1/h10.png', 'Help page: the Free Spins rule and the five win lines.'),
]
extra = json.load(open(W + '/scripts/screens-extra.json')) if os.path.exists(W + '/scripts/screens-extra.json') else []
out = []
for i, stage, screen, src, cap in S + [tuple(e) for e in extra]:
    Image.open(src if src.startswith('/') else os.path.join(W, src)).convert('RGB').save(os.path.join(W, 'screens', i + '.webp'), quality=88, method=6)
    out.append({'id': i, 'stage': stage, 'screen': screen, 'caption': cap})
out.sort(key=lambda s: s['id'])
json.dump({'game': 'octoplay-the-lucky-fella-hold-and-win', 'captured': ['2026-11-27'], 'screens': out}, open(W + '/screens/screens.json', 'w'), indent=1)
print(len(out))
