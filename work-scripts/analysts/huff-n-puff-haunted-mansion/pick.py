# Copies the chosen play frames into gs/ as WebP (quality 92) and writes gs/screens.json for add_game_screens.py.
# python3 -I pick.py
import json, os
from PIL import Image
A = '../lnw-huff-n-puff-haunted-mansion/'
PICK = [
 ('00-loading-free-spins', A + 'play2/00-loading-a.png', 'intro', 'Loading screen, free spins card', "Loading screen, first card: a tilted reel board with glowing jack-o'-lanterns among the cats, candles, pigs and royals, and the line '6 [pumpkin] AWARDS THE FREE SPINS!' under the logo, over the moonlit graveyard backdrop; the Light & Wonder mark and the load bar on the blue strip."),
 ('01-loading-torch-or-hammer', A + 'play1/00-loading-a.png', 'intro', 'Loading screen, features card', "Loading screen, second card: a burning torch over a red brick tile and a rusty claw hammer over a blue boarded tile, each with white impact flashes, and '[torch] OR [hammer] YOUR WAY TO WINNINGS!'."),
 ('02-loading-jackpots', 'play3/01-loading-end.png', 'intro', 'Loading screen, jackpots card, finished', "End of loading, third card: GRAND, MAJOR, MINOR and MINI on glossy coloured plaques, 'WIN MULTIPLE JACKPOTS!', and CLICK ANYWHERE TO CONTINUE over the full load bar."),
 ('03-base-at-rest', A + 'play1/02-base-at-rest.png', 'base', 'Base game at rest', "The base game as it opens: the haunted house by moonlight fills the screen, red multiplier plates X3750, X4000, X750, X2500 and X1250 on its roof, five pumpkins on the reel tops, the wooden GRAND $10,000, MAJOR $2,000, MINOR $200 and MINI $40 plaques down the left, the logo at the top right and the see-through 5x3 reels with candles, cats, pigs and royals. Balance $1,000.00, bet $2.00."),
 ('04-base-reels-turning', 'play4/spin-01.png', 'base', 'Reels turning', "Reels turning with a vertical blur: three pumpkins on their purple cells stacked on reel 3, a Ghost Pig rising behind reel 1 with a pumpkin on its head, and the spin button turned into a white stop square."),
 ('05-base-ghost-pigs', A + 'play1/spin-14-b.png', 'base', 'Ghost Pigs carrying pumpkins', "Two Ghost Pigs peeking over the top of reels 1 and 3, one with three pumpkins stacked on its head and one with a single pumpkin; Frankenstein pigs stacked on reel 3 and the WILL on reel 5."),
 ('06-base-five-pumpkins', 'play5/spin-09-busy-2.png', 'base', 'Five pumpkins landed', "Five jack-o'-lanterns landed on their purple halftone cells, two on reel 1 and three on reel 3, one short of the six that the loading card says award the free spins; the wolf wild in its gold frame on reel 2, sack-masked pigs stacked on reel 5 and a WILL dropping in below them."),
 ('07-base-wills-and-stacks', 'play3/spin-01-busy-01.png', 'base', 'Two WILLs and stacked pigs', "Two WILLs landed on reels 1 and 2, the sack-masked pig stacked on reels 4 and 5, and a Ghost Pig rising behind reel 5."),
 ('08-win-wolf-wilds', A + 'play1/spin-02-b.png', 'win', 'Win with the wolf wild', "A small win: the wolf wild on reels 2 and 3 in gold frames, the strip '2 WAYS PAY $0.40' across the foot of the reels, Win $0.80; two pumpkins on reel 5."),
 ('09-win-wolf-howl', 'play4/spin-01-busy-03.png', 'win', 'Win with the howling wolf', "During a win the wolf's cell on reel 3 turns into a black howling-wolf silhouette against a red sky and full moon; '2 TOTAL WAYS PAY $0.60' with cats on reels 1, 2 and 4, two WILLs and two Frankenstein pigs landed."),
 ('10-win-ways-pay', A + 'play2/spin-04-b.png', 'win', 'Ways win', "'8 WAYS PAY $1.60': skeleton pigs on reels 1 to 3 with the wolf wild as a howling silhouette on reel 2, a WILL on reel 4 and a pumpkin on reel 5."),
 ('11-menu', A + 'play2/menu.png', 'menu', 'Menu', "The menu over the dimmed game: the logo, Sound, Pay Table and Information."),
 ('12-paytable-payouts', A + 'play2/paytable-00.png', 'paytable', 'Pay table, payouts', "Pay table, first page: PIGGY 1 (Frankenstein pig), PIGGY 2 (sack-masked pig), PIGGY 3 (skeleton pig), CAT and CANDLE with their pays at a $2.00 bet."),
 ('13-paytable-royals', A + 'play2/paytable-01.png', 'paytable', 'Pay table, royals', "Pay table: ACE, KING, QUEEN, JACK, TEN and NINE; A, K, Q and J each carry one prop (a knife, a skull, a bat, a spider)."),
 ('14-paytable-base-game', A + 'play2/paytable-04.png', 'paytable', 'Pay table, base game features', "Pay table, BASE GAME: the Ghost Pig with a pumpkin ('During the base game, GHOST PIG(s) may appear over any number of reels') and MYSTERY STACKED REELS ('a number of positions are randomly replaced with PIGGY 1, PIGGY 2 and PIGGY 3')."),
 ('15-paytable-wild', A + 'play2/paytable-06.png', 'paytable', 'Pay table, wild', "Pay table, WILD: the wolf in a gold frame; 'WILD symbol substitutes for all symbols except for BONUS and PUMPKIN symbols. WILD symbol appears only on reels 2-4.'"),
 ('16-info-frames', 'play3/info-01.png', 'paytable', 'Information, frames', "Information page, FRAMES: for each of the FREE SPINS, TORCH-UP, HALLOWEEN and GRAVEYARD FEATURES the current frame and its replacement, shown as the white, red and gold bone frames."),
 ('17-info-frame-effects', 'play3/info-03.png', 'paytable', 'Information, frame effects', "Information page: what a PUMPKIN landing on a gold bone frame does in each feature (a frame upgraded or added elsewhere, or 7.5x total bet)."),
 ('18-info-coffin-prizes', 'play3/info-05.png', 'paytable', 'Information, coffin prizes', "Information page, COFFIN PRIZES: at the end of each feature every white, red or gold bone frame is replaced with COFFIN 1, 2 or 3, and each coffin reveals and awards a prize."),
 ('19-base-stacked-pigs', 'play5/spin-29.png', 'base', 'Stacked skeleton pigs', "Skeleton pigs stacked on reels 1, 3 and 4 and sack-masked pigs on reels 2 and 5, as the pay table's MYSTERY STACKED REELS describes (that this spin was one is inference); a Ghost Pig with a pumpkin rises behind reel 1."),
]
os.makedirs('gs', exist_ok=True)
screens = []
for sid, src, stage, screen, caption in PICK:
    Image.open(src).convert('RGB').save(f'gs/{sid}.webp', quality=92, method=5)
    screens.append({'id': sid, 'stage': stage, 'screen': screen, 'caption': caption})
json.dump({'game': 'lnw-huff-n-puff-haunted-mansion', 'captured': ['2026-11-27', '2026-11-29'], 'screens': screens}, open('gs/screens.json', 'w'), indent=1)
print(len(screens), 'screens', sum(os.path.getsize('gs/' + f) for f in os.listdir('gs')) // 1024, 'KB')
