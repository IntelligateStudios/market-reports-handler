# Reads chosen PNG frames of the capture try, the run's own capture screens and the play and help sessions; writes them
# as WebP into <scratch>/screens with a screens.json in the shape tools/add_game_screens.py reads. Entries whose
# source frame does not exist are skipped and printed.
import json, os, sys
from PIL import Image
W, RUN = sys.argv[1], sys.argv[2]
S = [
 ('00-intro', 'intro', 'Intro screen', 'try/screens/01-loaded.png', 'Intro: the Collector, a pig in a tailcoat and top hat with a cigar and a pig-headed cane, stands in the middle door of the red salon between the five jackpot plates and blue, pink and gold piggy banks marked x2 and x3; the logo above and the shell\'s START button.'),
 ('01-opening-flash', 'intro', 'Opening: the gold flash after START', RUN + '/screens/02-main.png', 'After START the intro washes out in a yellow-white flash.'),
 ('02-opening-hall', 'intro', 'Opening: the empty hall of doors', RUN + '/screens/spin-01-a-turning.png', 'The figure and the plates are gone: the salon\'s hall of open glass doors, sofas and spilled coins, with the garden beyond.'),
 ('03-opening-to-garden', 'intro', 'Opening: the salon dissolves into the garden', 'play1/a-base.png', 'The salon fades into the garden while the board, the jackpot plates and the piggy banks arrive; the banks appear in bursts of gold sparkle.'),
 ('04-main', 'main', 'Base game at rest', 'play1/a-ec2.png', 'Base game at rest: 5x3 reels on a rose-marble board in a thin gold frame with a snout crest, five piggy banks above the reels (the middle one blue with x2), the five jackpot plates at the left, on the path of the lavender garden between trumpet statues.'),
 ('05-base-01-coins-on-edge', 'base', 'Golden Coins landing on edge', 'play1/s022b.png', 'Two Golden Coins stand edge-on, the snout on their back, beside a stack of three Wild money bags; the middle piggy bank is now pink with x3.'),
 ('06-base-02-wild-stacks', 'base', 'Stacked Wilds and a coin value', 'play1/s004b.png', 'Wild money bags stacked on reels 2 and 4 and a Golden Coin showing 5 in black and gold numerals.'),
 ('07-base-03-multiplier-upgrade', 'base', 'The middle piggy bank takes a new multiplier', 'play1/s005b.png', 'The middle piggy bank flashes white as its multiplier changes; two full stacks of Wilds below.'),
 ('08-base-04-coin-to-bank', 'base', 'A coin flies to the piggy bank', 'play1/s010b.png', 'Coins showing 1 and 2; from each a large coin stamped with a snout rises, turning, towards the piggy bank over its reel.'),
 ('09-base-05-line-win', 'base', 'A line win', 'play1/s032b.png', 'A gold win line with 1.00 across three coins and a Wild, while the coins turn.'),
 ('10-base-06-win-count', 'base', 'Win amount counting up', 'play1/s046a.png', 'The win counted in large black and gold numerals (3.00) over a Wild line, while coins and coloured snout tokens stream up to the piggy banks.'),
 ('11-base-07-tokens', 'base', 'Snout tokens flying', 'play1/s047a.png', 'After the win, coins and pink, red and blue snout tokens scatter over the board.'),
 ('12-bonus-01-bank-breaks', 'feature', 'A piggy bank breaks', 'play1/s079b.png', 'The piggy bank over reel 1 has burst in a yellow-white flash: a heap of coins and blue diamonds sits in its place and the screen blooms.'),
 ('13-bonus-02-splash', 'feature', 'BONUS GAME splash', 'play1/s080a.png', 'The board shrinks under BONUS GAME and EACH BROKEN PIGGY BANK AWARDS A COLLECTOR, with the shell\'s START button.'),
 ('14-bonus-03-collector-arrives', 'feature', 'The Collector arrives', 'play1/s080d-after-start.png', 'The Collector steps in front of the reels fanning purple banknotes, with coins stamped with snouts piling at his feet.'),
 ('15-bonus-04-banknotes', 'feature', 'Banknotes and a gold flash', 'play1/s081a.png', 'He throws the banknotes up and the screen washes to gold; the SPINS counter appears at the top left.'),
 ('16-bonus-05-to-the-salon', 'feature', 'The garden turns into the salon', 'play1/s082a.png', 'Banknotes fall while the backdrop changes to the red salon with its sofas; the SPINS counter shows 1 2 3.'),
 ('17-bonus-06-hold-and-win', 'feature', 'Hold & Win: Collector, Jackpot Coin, empty cells', 'play1/s086a.png', 'The Collector stands reel-high on reel 1 in his gold frame; the other cells hold small pink lozenges (the Empty symbol), a Golden Coin landing and the JACKPOT coin with its iridescent rings.'),
 ('18-bonus-07-coins-collected', 'feature', 'Hold & Win: coins fly to the Collector\'s bank', 'play1/s086b.png', 'Six Golden Coins with values; large snout coins rise from the top row.'),
 ('19-bonus-08-coins-held', 'feature', 'Hold & Win: coins held, counter at 1 2', 'play1/s087a.png', 'Six held coins (1, 3, 1, 1, 1, 3) beside the Collector; two of the three counter windows are lit red.'),
 ('20-bonus-09-running-sum', 'feature', 'Hold & Win: the Collector\'s running sum', 'play1/s093b.png', 'The Collector points at new coins; his collected sum, 10, stands at his feet in black and gold numerals.'),
 ('21-bonus-10-total', 'feature', 'Hold & Win: the total leaves the Collector', 'play1/s105a.png', 'At the end the sum 19 moves from the Collector to the middle of the empty board.'),
 ('22-bonus-11-total-count', 'feature', 'Hold & Win: total counted', 'play1/s106a.png', 'The total 19.00 in large black and gold numerals over a white glow.'),
 ('23-bigwin', 'bigwin', 'BIG WIN', 'play1/s107a.png', 'BIG WIN in blue capitals on a gold scrolled bracket: the Collector raises a cocktail in an arched gold window with the garden behind him, over coins and blue diamonds, with light rays and flying snout coins.'),
 ('30-help-01-symbols', 'paytable', 'Help: symbol wins', 'help1/h00.png', 'Help page: the logo and the pays of 10, J, Q, K, A and the cocktail.'),
 ('31-help-02-high-symbols-and-wild', 'paytable', 'Help: cane, top hat, scales, Wild', 'help1/h01.png', 'Help page: the pays of the cane, the top hat, the scales and the Wild.'),
 ('32-help-03-lines-and-wild', 'paytable', 'Help: Win Lines and Wild', 'help1/h02.png', 'Help page: a win-line picture and three Wild money bags in a row.'),
 ('33-help-04-cash-prizes', 'paytable', 'Help: Cash Prizes', 'help1/h03.png', 'Help page: Golden Coins 1x to 10x under a golden piggy bank.'),
 ('34-help-05-piggy-multiplier', 'paytable', 'Help: Piggy Multiplier', 'help1/h04.png', 'Help page: the blue x2 and pink x3 piggy banks beside two reel-high Collectors carrying x2 and x3, in the salon.'),
 ('35-help-06-hold-and-win', 'paytable', 'Help: Hold & Win', 'help1/h05.png', 'Help page: the JACKPOT coin, a 10x coin, the Collector with x3 on a heap of coins and the SPINS 1 2 3 counter, in the salon.'),
 ('36-help-07-jackpots', 'paytable', 'Help: Jackpots', 'help1/h06.png', 'Help page: the five jackpot plates in the salon.'),
 ('37-help-08-lines', 'paytable', 'Help: win lines', 'help1/h07.png', 'Help page: the jackpot awards and the five win lines.'),
]
os.makedirs(os.path.join(W, 'screens'), exist_ok=True)
out = []
for i, stage, screen, src, cap in S:
    p = src if src.startswith('/') else os.path.join(W, src)
    if not os.path.exists(p): print('skipped', i); continue
    Image.open(p).convert('RGB').save(os.path.join(W, 'screens', i + '.webp'), quality=88, method=6)
    out.append({'id': i, 'stage': stage, 'screen': screen, 'caption': cap})
json.dump({'game': 'octoplay-break-more-piggy-banks', 'captured': ['2026-11-27']}, open(W + '/screens/screens.json', 'w'))
json.dump({'game': 'octoplay-break-more-piggy-banks', 'captured': ['2026-11-27'], 'screens': out}, open(W + '/screens/screens.json', 'w'), indent=1)
print(len(out))
