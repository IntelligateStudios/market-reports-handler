# Reads chosen PNG frames of the play sessions in the scratch folder (argv[1]); writes them as WebP into
# <scratch>/screens with a screens.json in the shape tools/add_game_screens.py reads. Extra entries come from
# scripts/screens-extra.json when it exists.
import json, os, sys
from PIL import Image
W = sys.argv[1]
S = [
 ('00-intro', 'intro', 'Intro screen', 'play1/00-intro.png', 'Intro: the stacked logo, the Statue of Liberty between two flags, the four jackpot medals GLORY, FREEDOM, JUSTICE and UNITY, the three Jackpot Collectors (Lincoln, Washington, Franklin) and the shell\'s START button, on the flag backdrop.'),
 ('01-transition', 'intro', 'Intro to game transition', 'play1/01-open-0.png', 'After START: the intro fades into blue-white light with firework trails rising.'),
 ('02-opening-fireworks', 'intro', 'Opening fireworks', 'play1/01-open-1.png', 'Cyan, white and red firework bursts over the board as the game appears.'),
 ('03-main', 'main', 'Base game at rest', 'play1/02-main.png', 'Base game at rest: the 3x3 pale blue board with the gold scroll, the logo and the bunting, four jackpot medallions at the upper left (2500x GLORY on its rosette, 250x FREEDOM, 50x JUSTICE, 25x UNITY) and the Statue of Liberty at the upper right in front of two flags.'),
 ('04-base-01-stacks', 'base', 'Stacked symbols', 'play1/s004.png', 'A spin landed: stacked torches, shields, scrolls and quills.'),
 ('05-base-02-golden-coin', 'base', 'A Golden Coin lands', 'play1/s002.png', 'A Golden Coin with the value 2 on reel one; a large coin flies up to the statue, whose base has begun to turn gold.'),
 ('06-base-03-wilds-and-star-coins', 'base', 'Wilds stacked, star coins fly to the statue', 'play1/s009.png', 'Reels in motion with the Wild seal stacked on reel three and a Golden Coin under it; small star coins fly up to the statue, gold to the shoulders.'),
 ('07-base-04-jackpot-coins', 'base', 'Jackpot Coins land', 'play1/s010.png', 'Justice and Unity Jackpot Coins on the outer reels; a small coin flies up to the jackpot display, where the Justice and Unity medallions show their bare domes for a moment.'),
 ('08-base-05-jackpot-collector', 'base', 'A Jackpot Collector with a Jackpot Coin', 'play2/s026.png', 'Franklin as Jackpot Collector in the middle beside a Unity coin, while reel three still turns inside a blue-white anticipation glow.'),
 ('09-base-06-lincoln', 'base', 'Jackpot Collector: Lincoln', 'play1/s016.png', 'The Lincoln Jackpot Collector in the middle reel with the words JACKPOT COLLECTOR.'),
 ('10-base-07-washington', 'base', 'Jackpot Collector: Washington', 'play1/s021.png', 'The Washington Jackpot Collector on the middle reel.'),
 ('11-base-08-reel-lit', 'base', 'A reel lit', 'play1/s023.png', 'Reel one lit by a column of yellow-white light as it lands.'),
 ('12-base-09-cash-collected', 'base', 'Cash collected', 'play2/s022.png', 'The Cash Collector (the gold Liberty medallion) has collected a Golden Coin: a gold scroll ribbon across the board with 2.00 in the numeral font and a burst of star coins.'),
 ('13-base-10-star-coins', 'base', 'Star coins after a collection', 'play2/s024.png', 'Star coins scatter over the stage and reel one is lit while the next spin turns.'),
 ('20-jackpot-01-trigger', 'bonus', 'Jackpot Hold & Win: trigger', 'play2/s029.png', 'Two Unity coins and a Jackpot Collector on the middle row: the board washes red as the splash begins to appear.'),
 ('21-jackpot-02-splash', 'bonus', 'Jackpot Hold & Win: splash', 'play2/b1-splash-after-s030.png', 'Bonus splash: BONUS GAME in red, the three Jackpot Collectors, the four jackpot medals, JACKPOT COLLECTORS COLLECT JACKPOT PRIZES and START, over the base game washed red.'),
 ('22-jackpot-03-fireworks', 'bonus', 'Jackpot Hold & Win: fireworks', 'play2/b1-after-start-2.png', 'After START: a cyan flash and firework bursts cover the board.'),
 ('23-jackpot-04-smoke', 'bonus', 'Jackpot Hold & Win: smoke puffs', 'play2/s031.png', 'Puffs of red, white and blue smoke as the red board and backdrop arrive.'),
 ('24-jackpot-05-board', 'bonus', 'Jackpot Hold & Win: the board', 'play2/s033.png', 'The bonus board: a deep red nine-cell panel on the all-red backdrop, a gold star in each empty cell, the red 1 2 3 ribbon in place of the logo, Franklin locked on a gold plaque between two Unity coins.'),
 ('25-jackpot-06-respin', 'bonus', 'Jackpot Hold & Win: a respin', 'play2/s034.png', 'A respin: a Unity coin drops into the top row.'),
 ('26-jackpot-07-unity-won', 'bonus', 'Jackpot collected: Unity', 'play2/s036.png', 'CONGRATS! over the large purple Unity medal on a purple glow with a flag behind it, 25 in the numeral font and a shower of star coins.'),
 ('27-jackpot-08-flash', 'bonus', 'Jackpot collected: the flash', 'play2/s041.png', 'The yellow-white flash in which a jackpot picture arrives.'),
 ('28-jackpot-09-collector-sum', 'bonus', 'The collector holds the sum', 'play2/s048.png', 'Franklin holds 50 after two Unity jackpots; a Justice coin has landed and the 3 on the counter is lit.'),
 ('29-jackpot-10-justice-won', 'bonus', 'Jackpot collected: Justice', 'play2/s052.png', 'CONGRATS! with the blue Justice medal, 50 and star coins.'),
 ('40-stake', 'main', 'Stake window', 'help1/stake.png', 'The shell\'s stake window over the base game.'),
 ('50-help-01-symbols', 'paytable', 'Help: symbol wins', 'help1/h00.png', 'Help page: the logo and the first symbol pays.'),
 ('51-help-02-lines', 'paytable', 'Help: top symbols and win lines', 'help1/h01.png', 'Help page: bell, eagle and Wild pays, and a win line drawn in gold across three Capitol domes.'),
 ('52-help-03-wild-and-coins', 'paytable', 'Help: Wild and Golden Coins', 'help1/h02.png', 'Help page: three Wild seals and a row of Golden Coins with their values.'),
 ('53-help-04-cash-prizes', 'paytable', 'Help: Cash Prizes', 'help1/h03.png', 'Help page: the Cash Prizes rule above the four jackpot medals.'),
 ('54-help-05-jackpots', 'paytable', 'Help: Jackpot Prizes', 'help1/h04.png', 'Help page: the Jackpot Prizes rule.'),
 ('55-help-06-collectors', 'paytable', 'Help: Cash Collector and Jackpot Collectors', 'help1/h05.png', 'Help page: the Cash Collector between two coins, and the three Jackpot Collectors.'),
 ('56-help-07-hold-and-win', 'paytable', 'Help: Hold & Win', 'help1/h06.png', 'Help page: the Hold & Win picture on a blue board, the Cash Collector among Golden Coins under the 1 2 3 counter.'),
 ('57-help-08-jackpot-hold-and-win', 'paytable', 'Help: Jackpot Hold & Win', 'help1/h07.png', 'Help page: the Jackpot Hold & Win picture, Lincoln among jackpot coins on the red board.'),
 ('58-help-09-lines', 'paytable', 'Help: win lines', 'help1/h08.png', 'Help page: the five win lines.'),
]
extra = json.load(open(W + '/scripts/screens-extra.json')) if os.path.exists(W + '/scripts/screens-extra.json') else []
os.makedirs(W + '/screens', exist_ok=True)
for f in os.listdir(W + '/screens'): os.remove(os.path.join(W, 'screens', f))
out = []
for i, stage, screen, src, cap in sorted(S + [tuple(e) for e in extra]):
    Image.open(os.path.join(W, src)).convert('RGB').save(os.path.join(W, 'screens', i + '.webp'), quality=88, method=6)
    out.append({'id': i, 'stage': stage, 'screen': screen, 'caption': cap})
json.dump({'game': 'octoplay-freedom-250x-boost-hold-and-win', 'captured': ['2026-11-27'], 'screens': out}, open(W + '/screens/screens.json', 'w'), indent=1)
print(len(out))
