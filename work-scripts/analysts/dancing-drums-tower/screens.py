# Picks frames of the play session (play1/) and the capture (run/screens/), writes them as WebP q92 under gs/<id>.webp
# with screens.json (stage, screen, caption) in the shape tools/add_game_screens.py reads. Nothing on a frame is changed
# but the encoding.  python3 -I screens.py <scratch dir>
import json, os, sys
from PIL import Image

S = sys.argv[1]
P = os.path.join(S, 'play1')
SHOTS = [
    ('00-loading-pick-board', 'load-120', 'intro', 'Loading screen, Fu Babies Bonus card',
     "Loading screen at its end: the pick board of 15 gold coins and baby medallions on a tilted red curtain stage, 'WIN JACKPOTS OR TRIGGER FREE SPINS THROUGH THE FU BABIES BONUS!' under the DANCING drums TOWER logo, over the golden temple backdrop; the Light & Wonder mark and the load bar on the dark red strip, CLICK ANYWHERE TO CONTINUE in white."),
    ('01-loading-drums', 'load-145', 'intro', 'Loading screen, drums card',
     "Loading screen, second card: five festival drums (red, green, purple) with crossed sticks and 'LAND 3 OR MORE OF THE SAME [single drum], [double drum], [triple drum] FOR FREE SPINS.'"),
    ('02-loading-fu-babies', 'load-190', 'intro', 'Loading screen, Fu Babies card',
     "Loading screen, third card: the four Fu Babies on a gold burst (the Grand boy with his gold ornament, the Major girl with her ingot, the Mini girl with her peach, the Minor boy with his koi) and 'FU BABIES MAY TRIGGER FEATURES!'."),
    ('03-base-at-rest', 'base-rest-1', 'base', 'Base game at rest',
     "The base game as it opens: the drum tower with the four Fu Babies at the left, the open treasure bowl at the top centre between the GRAND $20,000, MAJOR $1,600, MINOR $100.00 and MINI $50.00 plaques, the small logo at the top right, 5x3 reels of gold symbols on coloured tiles and royals on dark red columns, the round spin button, BUY PASS, menu and turbo buttons. Balance $1,000.00, bet $2.00."),
    ('04-base-reels-turning', 'spin-001', 'base', 'Reels turning',
     "Reels turning with a vertical blur; the spin button has become a white stop square."),
    ('05-base-drums-dropped', 'spin-005-busy-1', 'base', 'Drums dropped onto the reels',
     "Before the reels stop, drum symbols land on reel positions: a triple drum (green, purple and red) settles oversized over the bottom of reel 1 and a double drum (red and purple) drops onto the top of reel 5. The rules call these replacements for presentation."),
    ('06-win-wild-ingots', 'spin-002-busy-2', 'win', 'Ways win with the wild',
     "A ways win: ingots on reels 1 to 3 with the FU wild on reel 2 turned gold and sparkling, the rest of the board dimmed, '6 WAYS PAY $3.00' in a strip across the bottom."),
    ('07-base-wilds-and-stacked-lions', 'buypass-01', 'base', 'Two wilds and stacked lions',
     "A landed board with two FU wilds (reels 2 and 3) and three guardian lions stacked on reel 5 inside one gold Greek-key frame; no bonus came of it."),
    ('08-menu', 'menu', 'menu', 'Menu',
     "The menu over the blurred game: Sound, Pay Table and Information in white Noto Sans, the small logo at the top."),
    ('09-paytable-payouts', 'pt-01', 'paytable', 'Pay table, high symbols',
     "Pay table, first page: the lion (5: $16.00), the junk ($8.00), the money tree ($4.00), the ingot ($3.00) and the cash coins ($2.00) at a $2.00 bet, on the provider's dark blue page."),
    ('10-paytable-royals', 'pt-02', 'paytable', 'Pay table, royals',
     "Pay table: the royals A, K, Q, J and 10 (5: $0.40 to $0.30)."),
    ('11-paytable-drums', 'pt-03', 'paytable', 'Pay table, 9 and the drums',
     "Pay table: the 9 and the single, double and triple drums, each paying 5: $100.00, 4: $20.00, 3: $10.00 as scatters; the rules under them."),
    ('12-paytable-wild', 'pt-06', 'paytable', 'Pay table, wild',
     "Pay table: the WILD tile, 'WILD symbol appears only on reels 2-4' and 'WILD symbol substitutes for all symbols'."),
    ('13-info-base-game', 'info-01', 'paytable', 'Information, base game',
     "Information page, BASE GAME: reel sets chosen before the spin, positions replaced with drums before the spin, up to three positions replaced by WILD or INGOT during it, the GOLDEN FISH and PEACH nudging one of the first three reels."),
    ('14-info-fu-babies-bonus', 'info-02', 'paytable', 'Information, Fu Babies Bonus',
     "Information page: the FU BABIES BONUS with the four babies' medallions; it may trigger when one or more WILD appear, and offers a pick field of 15."),
    ('15-info-single-drum-options', 'info-08', 'paytable', 'Information, single drum options',
     "Information page, SINGLE DRUM FREE SPINS FEATURE: five options, 15 free spins on 3,3,3,3,3 (243 ways), 10 on 4,4,4,4,4 (1024 ways), 5 on 5,5,5,5,5 (3125 ways), 3 on 6,6,6,6,6 (7776 ways), and a fifth chosen at random."),
    ('16-info-double-drum-options', 'info-11', 'paytable', 'Information, double drum options',
     "Information page, DOUBLE DRUM: four options, 15 free spins on 4,5,6,5,4 (2400 ways), 10 on 5,6,7,6,5 (6300 ways), 5 on 6,7,8,7,6 (14112 ways), and a random fourth."),
    ('17-info-triple-drum-options', 'info-14', 'paytable', 'Information, triple drum options',
     "Information page, TRIPLE DRUM: three options, 15 free spins on 5,6,7,6,5 (6300 ways), 10 on 6,7,8,7,6 (14112 ways), and a random third."),
    ('18-buypass-panel', 'buypass-02', 'feature', 'Buy Pass panel',
     "The Buy Pass panel over the dimmed game: FREE SPINS FEATURE, the three-drum card on a gold burst, $100.00 TOTAL COST at a $2.00 stake, BUY (play money in this demo)."),
    ('19-feature-three-drums-land', 'bp-a05', 'feature', 'Three single drums land',
     "After the Buy Pass spin: three single drums land on reels 1 to 3 and the scatter win shows, 'SCATTER PAYS $10.00'."),
    ('20-feature-drums-struck', 'bp-a08', 'feature', 'The drums are struck',
     "The three drums are struck: their sticks lift, white-gold flashes and gold rings burst over the drum heads, again and again until the player presses on."),
    ('21-transition-flying-drums', 'bp-c01', 'feature', 'Drums fly into the select screen',
     "The change to the Select a Feature screen: large drums in perspective tumble across the screen over the panels."),
    ('22-transition-drum-close-up', 'bp-c02', 'feature', 'A drum fills the screen',
     "One frame of that change: a green drum so close that its lion-head ring handle, gold dragon relief, studded rim and hide fill the screen."),
    ('23-select-a-feature', 'bp-c03', 'feature', 'Select a Feature',
     "SELECT A FEATURE for the single drum: five gold-framed panels, 15 FREE SPINS 3X5 REELS 243 WAYS (red), 10 4X5 1024 (magenta), 5 5X5 3125 (blue), 3 6X5 7776 (green) and MYSTERY PICK 3-15 free spins 243-7776 ways (gold), each with small reel-grid icons."),
    ('24-select-mystery-pick', 'fs-a01', 'feature', 'Mystery Pick drawn',
     "The Mystery Pick chosen: the gold panel glows and the draw lights 10 FREE SPINS from the second panel and the 3X5 REELS, 243 WAYS from the first."),
    ('25-free-spins-start', 'fs-a02', 'free spins', 'Single-drum free spins',
     "The single-drum free spins: the pagoda tower rises on a red field behind 5x3 reels under a gold crest, the Fu Bat glows at the top left, the treasure bowl stands on its pagoda stand at the bottom left, the four plaques move to a row along the top and FREE SPINS 1 OF 10 sits at the right."),
    ('26-free-spins-additional', 'fs-a08', 'free spins', 'Additional spins awarded',
     "'ADDITIONAL SPINS AWARDED!' in silver-gold lettering with sparkles over the reels; the counter becomes 1 OF 13."),
    ('27-free-spins-win', 'fs-b79', 'free spins', 'A free-spins win',
     "A free-spins win with the wild lit: '10 TOTAL WAYS PAY $16.40'; the pagoda's lattice glow brightens behind the tower; FREE SPINS 15 OF 16."),
    ('28-free-spins-end-transition', 'fs-b91', 'free spins', 'Gold transition back to the base game',
     "The end of the free spins: a gold brocade field with a band of white sparkle along its edge covers the screen, the base game showing below it. Total win $85.10."),
]


def main():
    out = os.path.join(S, 'gs')
    os.makedirs(out, exist_ok=True)
    for f in os.listdir(out):
        os.remove(os.path.join(out, f))
    extra = json.load(open(os.path.join(S, 'screens-extra.json'))) if os.path.exists(os.path.join(S, 'screens-extra.json')) else []
    shots = SHOTS + [tuple(e) for e in extra]
    screens = []
    for sid, src, stage, screen, caption in shots:
        im = Image.open(os.path.join(P, src + '.png')).convert('RGB')
        im.save(os.path.join(out, sid + '.webp'), quality=92)
        screens.append({'id': sid, 'stage': stage, 'screen': screen, 'caption': caption})
    json.dump({'game': 'lnw-dancing-drums-tower', 'captured': ['2026-11-29'], 'screens': screens}, open(os.path.join(S, 'screens.json'), 'w'), indent=1, ensure_ascii=False)
    print(len(screens), 'screens')


main()
