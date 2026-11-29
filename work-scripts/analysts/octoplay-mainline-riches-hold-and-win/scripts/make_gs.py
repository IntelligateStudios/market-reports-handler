# Reads chosen PNG frames of the play session (<scratch>/play1) and of the run's own capture (<run>/screens);
# writes them as WebP into <scratch>/gs with a screens.json in the shape tools/add_game_screens.py reads.
import json, os, sys
from PIL import Image
W, RUN = sys.argv[1], sys.argv[2]
P, C = W + '/play1/', RUN + '/screens/'
S = [
 ('00-intro', 'intro', 'Intro screen', P + '00-intro.png', 'Intro: the conductor waving in front of the Cash Train, five scenery panels behind them on a round floor, the five jackpot medallions GRAND, MAXI, MAJOR, MINOR and MINI, the logo and the shell\'s START button, on the world map.'),
 ('01-opening-light', 'intro', 'Opening: the stage in light', P + '01-open-1.png', 'After START: the conductor on the stage in a flood of pale yellow light with sparkles.'),
 ('02-opening-train', 'intro', 'Opening: the train rolls in', C + '02-main.png', 'The Cash Train rolls in from the left while the conductor waves in front of the scenery panels.'),
 ('03-main', 'main', 'Base game at rest', P + 'ec1.png', 'Base game at rest: the 5x3 charcoal board in its gold frame on the world map; above it the sunset mountain strip with the five jackpot plates (500x, 100x, 50x, 25x, 15x), the Cash Train, the logo, and the Train Progress dial reading 10 SPINS TO UNLOCK over four dark feature lamps.'),
 ('04-base-01-cash-train', 'base', 'A Cash Train lands', P + 's003.png', 'A Cash Train symbol on the middle reel among caps, watches, whistles and letters; Extra Chance is on (the DISABLE button).'),
 ('05-base-02-golden-coins', 'base', 'Golden Coins land', C + 'spin-06-b-landed.png', 'Golden Coins with the value 1 land and tip on their edge; coins fly up to the train.'),
 ('06-base-03-line-win', 'base', 'A line win', C + 'spin-07-b-landed.png', 'A line win of 2.00 on the Q: the board dims, a thin gold line joins the winning symbols and the amount sits on the line.'),
 ('07-base-04-coin-heap', 'base', 'The coin heap grows', P + 's011.png', 'A Cash Train holding 5 on the middle reel; the heap of gold around the train and the logo has grown; the dial reads 8.'),
 ('10-bonus-01-splash', 'bonus', 'Hold & Win: Bonus Game splash', P + 'b1-splash-after-s013.png', 'Bonus Game splash: the red sunset panel with gold filigree corners, the five jackpot medallions around the Cash Train, CASH TRAINS COLLECT CASH PRIZES and START.'),
 ('11-bonus-02-transition', 'bonus', 'Hold & Win: the train in the storm', P + 'b1-after-start-1.png', 'The transition: the Cash Train large on the darkened screen, in grey mist with blue-white lightning.'),
 ('12-bonus-03-smoke', 'bonus', 'Hold & Win: smoke clears', P + 's014.png', 'White smoke and a burst of coins clear from the board as the red sky arrives.'),
 ('13-bonus-04-board', 'bonus', 'Hold & Win: the board', P + 's016.png', 'The bonus board: an orange stud in every empty cell, Golden Coins of 10, 1, 1 and 7 around the Cash Train holding 5, the train on a full heap of gold under a red sky, the map tinted red-orange with two suns of light, and the 1 2 3 counter in place of the dial.'),
 ('14-bonus-05-counter-reset', 'bonus', 'Hold & Win: the counter resets', P + 's017.png', 'A pale smoke trail shoots from the board to the counter as the respins reset.'),
 ('15-bonus-06-collected', 'bonus', 'Hold & Win: coins collected', P + 's020.png', 'The coins are gone and the Cash Train holds 24.'),
 ('16-bonus-07-second-train', 'bonus', 'Hold & Win: a second Cash Train', P + 's059.png', 'A second Cash Train is locked above the first; a coin of 3 is drawn to it on a white trail.'),
 ('17-bonus-08-three-trains', 'bonus', 'Hold & Win: three Cash Trains', P + 's073.png', 'Three Cash Trains fill the middle reel, the lowest holding 51.'),
 ('18-bonus-09-jackpot-coin-passing', 'bonus', 'Hold & Win: a MAXI coin passes', P + 's077.png', 'A red MAXI Jackpot Coin with its gold stars passes through a turning reel; it did not land.'),
 ('19-bonus-10-super-win-count', 'bonus', 'SUPER WIN: the count', P + 's083.png', 'SUPER WIN counting up on the dark plate with a gold rim; the conductor has risen from the coin heap, the board is tinted green, gold coins and green gems fall.'),
 ('20-bonus-11-super-win', 'bonus', 'SUPER WIN 55.00', P + 's086.png', 'SUPER WIN 55.00 with green rays; the sum in the large gold numerals.'),
 ('21-bonus-12-return', 'bonus', 'Back to the base game', P + 's090.png', 'The way back: the train in mist and lightning again, the win shown in the footer.'),
 ('30-extra-chance', 'feature', 'Extra Chance window', P + 'ec2.png', 'The shell\'s Extra Chance window with the shared Double Chance card.'),
 ('40-help-01', 'paytable', 'Help: symbol wins', P + 'h00.png', 'Help: the logo and the pays of Q, K and A.'),
 ('41-help-02', 'paytable', 'Help: suitcase, watch and a win line', P + 'h01.png', 'Help: suitcase and watch pays, and a win line across five watches.'),
 ('42-help-03', 'paytable', 'Help: Wild', P + 'h02.png', 'Help: three Wild stars on mist.'),
 ('43-help-04', 'paytable', 'Help: Cash Prizes', P + 'h03.png', 'Help: Golden Coins with the values 1x, 3x, 10x, 5x, 2x.'),
 ('44-help-05', 'paytable', 'Help: Cash Train and jackpots', P + 'h04.png', 'Help: a coin, the Cash Train and a MAXI coin; the jackpot plates below.'),
 ('45-help-06', 'paytable', 'Help: Jackpot Prizes and Train Progress', P + 'h05.png', 'Help: the jackpot awards and the Train Progress dial.'),
 ('46-help-07', 'paytable', 'Help: Train Progress and Steam', P + 'h06.png', 'Help: the four levels, and the Steam feature picture.'),
 ('47-help-08', 'paytable', 'Help: Steam and Tunnel', P + 'h07.png', 'Help: the Steam rule and the Tunnel picture, coins and the train at the brick tunnel.'),
 ('48-help-09', 'paytable', 'Help: Tunnel and Storm', P + 'h08.png', 'Help: the Tunnel rule and the Storm picture, letters with x2 and x3 on storm blue.'),
 ('49-help-10', 'paytable', 'Help: Conductor', P + 'h09.png', 'Help: the win lines of the 5x5 board and the Conductor rule.'),
 ('50-help-11', 'paytable', 'Help: Hold & Win', P + 'h10.png', 'Help: the Hold & Win picture and rule.'),
 ('51-help-12', 'paytable', 'Help: win lines', P + 'h11.png', 'Help: the five win lines.'),
]
os.makedirs(W + '/gs', exist_ok=True)
for f in os.listdir(W + '/gs'): os.remove(os.path.join(W, 'gs', f))
out = []
for i, stage, screen, src, cap in S:
    Image.open(src).convert('RGB').save(os.path.join(W, 'gs', i + '.webp'), quality=88, method=6)
    out.append({'id': i, 'stage': stage, 'screen': screen, 'caption': cap})
json.dump({'game': 'octoplay-mainline-riches-hold-and-win', 'captured': ['2026-11-27'], 'screens': out}, open(W + '/gs/screens.json', 'w'), indent=1)
print(len(out))
