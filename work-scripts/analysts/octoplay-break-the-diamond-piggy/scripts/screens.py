# Reads chosen PNG frames of the capture try and the play and help sessions in the scratch folder; writes them as WebP
# into <scratch>/screens with a screens.json in the shape tools/add_game_screens.py reads.
import json, os, sys
from PIL import Image
W = sys.argv[1]
S = [
 ('00-intro', 'intro', 'Intro screen', 'try/screens/01-loaded.png', 'Intro: Mr. Piggy and Ms. Piggy with cocktails between the five jackpot plates, the blue Diamond Piggy in a captain\'s cap on a heap of coins with four golden piggy banks, in the ship\'s night-club lounge; the logo above and the shell\'s START button.'),
 ('01-opening-flash', 'intro', 'Opening: the gold flash after START', 'try/screens/02-main.png', 'After START the intro washes out in a yellow-white flash before the deck appears.'),
 ('02-main', 'main', 'Base game at rest', 'play1/a-ec1.png', 'Base game at rest: 5x3 reels on a cream board in a thin gold frame, five golden piggy banks above the reels, the chained Diamond Piggy and the five jackpot plates at the left, the Piggy Progress clock counting 10, on the white pool deck.'),
 ('03-base-01-spinning', 'base', 'Reels spinning', 'play1/s002a.png', 'Reels in motion: framed props and floating letters; the counter reads 9.'),
 ('04-base-02-coins-flipping', 'base', 'Golden Coins flipping', 'play1/s004b.png', 'Four Golden Coins turn on their axis, edge-on and with the snout on the back, before showing their values.'),
 ('05-base-03-coin-values', 'base', 'Golden Coins with values', 'play1/s005b.png', 'Golden Coins showing 1 and 3 in black and gold numerals.'),
 ('06-base-04-stacked-wilds', 'base', 'Stacked Wilds and a line win', 'play1/s006b.png', 'Seven blue-diamond Wilds on reels 2, 4 and 5; a gold win line with 10.00 and a coin flipping on reel 3.'),
 ('07-base-05-win-count', 'base', 'Win amount counting up', 'play1/s008b.png', 'The win counted in large black and gold numerals over a white-gold flash; coins and coloured snout tokens fly to the piggy banks.'),
 ('08-base-06-line-wins', 'base', 'Line wins with Wilds and coins', 'play1/s013b.png', 'Two line amounts (2.00, 5.00) over Wilds while coins with the snout back rise towards the piggy banks.'),
 ('09-base-07-win-11', 'base', 'An 11.00 win', 'play1/s015b.png', 'Crossing win lines, the amount 11.00 and snout tokens streaming to the top.'),
 ('10-extra-01-panel', 'buy', 'Extra Chance panel', 'play1/a-ec2.png', 'The shell\'s Extra Chance panel with the shared Double Chance card (2x). This demo shows no feature buy.'),
 ('11-extra-02-confirm', 'buy', 'Double Chance confirmation', 'play1/a-ec3.png', 'The confirmation of Double Chance (free-play money, 1.50 a spin).'),
 ('12-unlock-01-flash', 'feature', 'Feature unlocked: the card opens', 'play1/s031b.png', 'FEATURE UNLOCKED when the Piggy Progress counter has reached 0: the golden card appears in a white flash.'),
 ('13-unlock-02-mr-piggy', 'feature', 'Feature unlocked: Mr. Piggy Collectors', 'play1/s032a.png', 'Level 1: five reel-high Mr. Piggy figures on the golden card, coins flying out, and PIGGY COLLECTORS CAN LAND ON THE REELS.'),
 ('14-unlock-03-to-the-reels', 'feature', 'Mr. Piggy figures fly to the reels', 'play1/s034a.png', 'After the card the five Mr. Piggy figures drop onto the board.'),
 ('15-unlock-04-landing', 'feature', 'Mr. Piggy on the reels', 'play1/s035a.png', 'Mr. Piggy reel-high on reel 1 and fading on reels 2 and 3 as the reels settle, beside a stack of three Wilds.'),
 ('16-base-08-after-unlock', 'base', 'Base game after the first unlock', 'play1/s038a.png', 'Base game on level 1: the counter restarts at 25 (here 24).'),
 ('30-help-01-symbols', 'paytable', 'Help: symbol wins', 'help1/h00.png', 'Help page: the logo and the pays of 10, J, Q, K, A and the hat.'),
 ('31-help-02-high-symbols-and-wild', 'paytable', 'Help: passport, cocktail, suitcase, Wild', 'help1/h01.png', 'Help page: the pays of the passport, the cocktail, the suitcase and the Wild.'),
 ('32-help-03-lines-and-wild', 'paytable', 'Help: Win Lines and Wild', 'help1/h02.png', 'Help page: a win-line picture of five cocktails and three Wilds in a row.'),
 ('33-help-04-cash-prizes', 'paytable', 'Help: Cash Prizes', 'help1/h03.png', 'Help page: Golden Coins 1x to 10x under a golden piggy bank.'),
 ('34-help-05-piggy-progress', 'paytable', 'Help: Piggy Progress', 'help1/h04.png', 'Help page: the four levels pictured: Mr. Piggy, the Grand plate with x2, a piggy bank with x3, and Diamond Piggies with prizes.'),
 ('35-help-06-piggy-multiplier', 'paytable', 'Help: Piggy Multiplier', 'help1/h05.png', 'Help page: golden piggy banks with x2 and x3 beside Mr. Piggy and Ms. Piggy as reel-high Collectors on the night deck.'),
 ('36-help-07-smash-and-win', 'paytable', 'Help: Smash & Win', 'help1/h06.png', 'Help page: the Diamond Piggy in the lounge with prize labels (3x, 5x, MAJOR 100x, MAXI 250x) around it.'),
 ('37-help-08-hold-and-win', 'paytable', 'Help: Hold & Win', 'help1/h07.png', 'Help page: the JACKPOT coin, a 10x coin, Ms. Piggy as a Collector with x3 and the SPINS 1 2 3 counter on the night deck.'),
 ('38-help-09-jackpots', 'paytable', 'Help: Jackpots', 'help1/h08.png', 'Help page: the five jackpot plates on the night deck.'),
 ('39-help-10-lines', 'paytable', 'Help: win lines', 'help1/h09.png', 'Help page: the five win lines.'),
]
out = []
for i, stage, screen, src, cap in S:
    Image.open(os.path.join(W, src)).convert('RGB').save(os.path.join(W, 'screens', i + '.webp'), quality=88, method=6)
    out.append({'id': i, 'stage': stage, 'screen': screen, 'caption': cap})
json.dump({'game': 'octoplay-break-the-diamond-piggy', 'captured': ['2026-11-27'], 'screens': out}, open(W + '/screens/screens.json', 'w'), indent=1)
print(len(out))
