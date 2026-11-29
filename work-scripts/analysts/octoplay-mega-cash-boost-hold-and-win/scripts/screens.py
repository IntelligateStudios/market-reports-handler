# Reads chosen PNG frames of the play sessions in the scratch folder; writes them as WebP into <scratch>/screens with a
# screens.json in the shape tools/add_game_screens.py reads.
import json, os, sys
from PIL import Image
W = sys.argv[1]
S = [
 ('00-intro', 'intro', 'Intro screen', 'play1/01-intro.png', 'Intro: six gold jackpot plates, the MEGA CASH BOOST logo, three red diamonds on red plates, nine cyan Cash plates and the shell\'s START button, over white light bursting from the centre of a red field.'),
 ('01-transition', 'intro', 'Intro to game transition', 'play1/02-transition-00.png', 'After START: the intro fades while the reel board and red beams come in.'),
 ('02-opening-01-plates-arrive', 'intro', 'Opening: the prize plates arrive', 'play1/02-transition-04.png', 'Opening sequence: the Cash plates appear above the reels one by one with lightning, then the jackpot plates at the left.'),
 ('03-opening-02-starting-boosters', 'intro', 'Opening: Starting Boosters', 'play1/02-transition-07.png', 'Opening sequence: the blue Cash Booster and the gold Jackpot Booster shown large over the board; the prizes still at their base values.'),
 ('04-opening-03-booster-fires', 'intro', 'Opening: a Booster fires', 'play1/s01-0.png', 'The gold Booster\'s bolt and the word BOOST jump forward as it fires; two Cash plates already carry x2 and x3.'),
 ('05-opening-04-red-diamond', 'intro', 'Opening: the first Red Diamond', 'play1/s03-3.png', 'The guaranteed Red Diamond shown large before it locks in the middle cell; GRAND has grown to 1600X with x3.'),
 ('06-main', 'main', 'Base game at rest', 'play5/c2.png', 'Base game at rest: 5x3 reels in a red neon frame with the logo on its top edge, six gold jackpot plates at the left, nine cyan Cash plates above, a locked Red Diamond with lightning in the middle. Double Chance is on in this frame (the DISABLE button, total bet 1.50).'),
 ('07-base-01-spinning', 'base', 'Reels spinning', 'play1/s06-1.png', 'Reels in motion around the locked Red Diamond.'),
 ('08-base-02-wilds-and-coins', 'base', 'Wilds landed, coins fly to a plate', 'play1/s07-2.png', 'Four WILD buttons on the reels; gold coins fly from the Red Diamond up to the 10X Cash plate.'),
 ('09-base-03-line-win', 'base', 'Line win', 'play1/s18-3.png', 'A line win: a lightning bolt runs along the paying line, the amount 0.50 in gold numerals, the other symbols dimmed, the win total in the shell\'s panel below.'),
 ('10-base-04-win-count', 'base', 'Win amount', 'play2/s48.png', 'A larger win counting up in big gold numerals over a blue-white glow in the middle of the board, coins rising to the Cash plates.'),
 ('11-base-05-booster-fires', 'base', 'A Cash Booster fires on the reels', 'play1/s11-3.png', 'A blue Cash Booster that landed in one cell grows over the board when it fires; two Blue Diamonds are on reel one.'),
 ('12-base-06-diamonds-lock', 'base', 'Diamonds with lightning, bonus about to start', 'play1/s35-3.png', 'Four Blue Diamonds and the Red Diamond crackle with lightning and the whole frame is electrified, on the spin that starts the Hold & Win.'),
 ('13-extra-01-panel', 'buy', 'Extra Chance panel', 'play3/c4-extra.png', 'The shell\'s Extra Chance panel with the shared Double Chance card (2x).'),
 ('14-extra-02-confirm', 'buy', 'Double Chance confirmation', 'play3/c5-activated.png', 'The confirmation of Double Chance (free-play money).'),
 ('15-hold-01-transition', 'bonus', 'Hold & Win: transition', 'play1/s36-1.png', 'Into the bonus: the base game dims, red beams and dashed red bars fan out from the centre and HOLD & WIN arrives with lightning.'),
 ('16-hold-02-splash', 'bonus', 'Hold & Win: splash', 'play1/s38-1.png', 'Bonus splash: HOLD & WIN in gold, the six jackpots, a blue, a red and a gold diamond that show sample prizes (2X, 160X), the Cash plates as a small row, DIAMONDS LOCK ON THE SLOT and START.'),
 ('17-hold-03-gold-flash', 'bonus', 'Hold & Win: the screen turns gold', 'play3/b1-001.png', 'After START: a yellow flash and yellow beams as the stage changes to its bonus colours.'),
 ('18-hold-04-board', 'bonus', 'Hold & Win: the board', 'play3/b1-003.png', 'The bonus board: gold neon frame on an orange field with yellow beams, the 1 2 3 respin counter in place of the logo, locked diamonds and small blue pips in the empty cells.'),
 ('19-hold-05-respin', 'bonus', 'Hold & Win: a respin', 'play3/b1-007.png', 'A respin: diamonds blur through the empty cells; the counter shows 1 and 2.'),
 ('30-help-01-symbols', 'paytable', 'Help: symbol wins', 'help1/h00.png', 'Help page: the logo and the pays of 10, J, Q, K, A and the cherry.'),
 ('31-help-02-fruit-and-wild', 'paytable', 'Help: fruit and Wild', 'help1/h01.png', 'Help page: orange, plum, watermelon and WILD with their pays.'),
 ('32-help-03-lines-and-wild', 'paytable', 'Help: win lines and Wild', 'help1/h02.png', 'Help page: the win-line lightning over a row of oranges, and the Wild.'),
 ('33-help-04-cash-prizes', 'paytable', 'Help: Cash Prizes', 'help1/h03.png', 'Help page: the nine Cash plates and their rule.'),
 ('34-help-05-cash-boosters', 'paytable', 'Help: Cash Boosters', 'help1/h04.png', 'Help page: the blue Booster under boosted Cash plates.'),
 ('35-help-06-jackpots', 'paytable', 'Help: Jackpot Prizes', 'help1/h05.png', 'Help page: the six jackpot plates on a gold field and their base values.'),
 ('36-help-07-jackpot-boosters', 'paytable', 'Help: Jackpot Boosters', 'help1/h06.png', 'Help page: the gold Booster beside boosted jackpot plates.'),
 ('37-help-08-starting-boosters', 'paytable', 'Help: Starting Boosters and Red Diamonds', 'help1/h07.png', 'Help page: the starting boosts and three Red Diamonds.'),
 ('38-help-09-hold-and-win', 'paytable', 'Help: Hold & Win', 'help1/h08.png', 'Help page: the Hold & Win picture, five diamonds under the 1 2 3 counter on the gold field.'),
 ('39-help-10-lines', 'paytable', 'Help: win lines', 'help1/h09.png', 'Help page: the end of the Hold & Win rule and the five win lines.'),
]
extra = json.load(open(W + '/scripts/screens-extra.json')) if os.path.exists(W + '/scripts/screens-extra.json') else []
out = []
for i, stage, screen, src, cap in S + [tuple(e) for e in extra]:
    Image.open(os.path.join(W, src)).convert('RGB').save(os.path.join(W, 'screens', i + '.webp'), quality=88, method=6)
    out.append({'id': i, 'stage': stage, 'screen': screen, 'caption': cap})
json.dump({'game': 'octoplay-mega-cash-boost-hold-and-win', 'captured': ['2026-11-26', '2026-11-27'], 'screens': out}, open(W + '/screens/screens.json', 'w'), indent=1)
print(len(out))
