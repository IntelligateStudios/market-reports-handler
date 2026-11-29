import json, os, shutil
from PIL import Image
S = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
L = [
 ("playB/000-intro", "intro", "Intro screen", "The intro: the logo over the three brain jars (Cash Trail, Frankie Spins, Cash Spins), the IT'S ALIVE! panel at the left and the FRANKIE TIME panel at the right, over the castle under a green storm."),
 ("playB/001-base", "main", "Base game at rest", "The base game: the 5x3 reels in a copper pipe frame, four jackpot plates above, the three brain jars at the left, the Express Bet panel at the right, the laboratory behind."),
 ("playB/s001-a", "main", "Reels turning", "Reels turning: painted blur copies of the symbols, the green arcs live at both sides of the frame."),
 ("playB/s004-c", "main", "Cash balls landed", "Gold cash balls with values on reels 3 and 5, among royals and high symbols."),
 ("playB/s005-c", "win", "Line win", "A line win: green electric win boxes round the three K symbols, the amount under the reels."),
 ("playD/s074-c", "main", "The Bride stacked", "The Bride stacked three high on reel 3."),
 ("playD/s010-c", "modifier", "Frankie Time", "Frankie Time: Frankie walks on over the dimmed reels inside a frame of green lightning."),
 ("playD/s015-c", "modifier", "Potion thrown", "The modifier: a potion flask is thrown and bursts yellow-green on the reels."),
 ("playD/s017-c", "modifier", "Wilds added", "After the potion: Wild symbols added on reels 3 and 5."),
 ("playD/s090-c", "collect", "Collect symbol landed", "The Collect Frankie on reel 1 with four cash balls in view."),
 ("playD/s091-c", "collect", "It's Alive: the frame flashes", "The reels dim and a cyan electric frame runs round them before the Collect symbol expands."),
 ("playD/s092-c", "collect", "Expanded Collect, x5", "The Collect symbol expanded to the whole reel: Frankie standing before the castle with a x5 multiplier."),
 ("playD/s095-c", "collect", "Collecting with the multiplier", "The multiplied values on the balls (17.50, 7.50, 30.00, 7.50) fly to the box at Frankie's feet."),
 ("playB/s007-b", "trigger", "Bonus trigger", "A green jar symbol lands and the green Cash Trail jar at the left lights up."),
 ("playB/s009-c", "cash-trail", "Cash Trail intro", "Cash Trail intro: Frankie with the CASH TRAIL label and two green panels."),
 ("playB/s010-b", "cash-trail", "Cash Trail board", "The Cash Trail: a winding stone path of multipliers x5 to x40 up a hill to BIG MONEY, the castle and a crow under a green storm; a round counter and the BONUS WIN box at the left."),
 ("playB/s011-c", "cash-trail", "Advance +3", "The counter shows +3 and the passed steps go dark."),
 ("playB/s014-a", "cash-trail", "Big Money reached", "The end of the trail: BIG MONEY flashes over the board."),
 ("playB/s014-b", "big-money", "Big Money pick", "Big Money: thirteen specimen jars (teeth, hearts, thumbs, eyeballs) on shelves, each with a multiplier from 50x to 1000x, round Frankie's head."),
 ("playB/s020-c", "big-money", "Big Money result", "The other jars go dark and the picked jar stays lit: 100x."),
 ("playB/s022-a", "congratulations", "Congratulations", "CONGRATULATIONS YOU HAVE WON 100.00 over a blurred laboratory."),
 ("playD/s036-c", "frankie-spins", "Frankie Spins intro", "Frankie Spins intro: Mega Frankie collects any prize that lands on him; potions give extra spins and a bigger Mega Frankie."),
 ("playD/s038-c", "frankie-spins", "Frankie Spins board", "Frankie Spins: a 5x5 board of dimmed green symbols, Mega Frankie at 2x2, cash balls landing, the level meter (2x2 to 5x5) and SPINS LEFT at the right, WINNINGS below."),
 ("playD/s040-c", "frankie-spins", "Mega Frankie collects", "A prize lands on Mega Frankie and bursts into coins."),
 ("playD/s045-c", "frankie-spins", "Level meter filling", "Potions collected: the meter tube fills with green liquid."),
 ("playD/s056-b", "frankie-spins", "Late in the bonus", "Late in the bonus, several cash balls in view."),
 ("playD/s059-b", "congratulations", "Congratulations with jars", "The end of two bonuses in a row: the total 34.00 with the two jars that paid shown under it."),
 ("playB/s024-b", "win", "Nice Win", "NICE WIN with coins over a green storm cloud."),
 ("playD/s063-c", "win", "Huge Win", "HUGE WIN 50.00 on the scroll plate, coins flying."),
 ("playB/s025-b", "win", "Epic Win", "EPIC WIN 100.50."),
 ("playD/s097-c", "win", "Mega Win", "MEGA WIN 62.50."),
] + [(f"info/{i+2:02d}-p{i:02d}", "info", f"Game information {i+1}", c) for i, c in enumerate([
 "Game information: the logo and the high symbols.",
 "Game information: pays of the royals; the Wild.",
 "Game information: the Wild and Frankie Time (Cash Reels, Bonus Boost, Wild Add, Lose to Win).",
 "Game information: the Collect feature.",
 "Game information: the jackpot balls and the three bonus jars.",
 "Game information: Cash Spins and Cash Trail.",
 "Game information: Cash Trail stages and Frankie Spins.",
 "Game information: Frankie Spins symbols.",
 "Game information: Frankie Spins levels and Express Bet.",
 "Game information: win lines, autoplay and game rules.",
])]
out = os.path.join(S, 'screens-out'); shutil.rmtree(out, ignore_errors=True); os.makedirs(out)
screens = []
for n, (src, stage, screen, caption) in enumerate(L):
    sid = f"{n:02d}-{stage}"
    Image.open(os.path.join(S, src + '.png')).convert('RGB').save(os.path.join(out, sid + '.webp'), quality=88, method=6)
    screens.append({"id": sid, "stage": stage, "screen": screen, "caption": caption})
json.dump({"game": "whitehat-frankensteins-fortune", "captured": ["2026-11-27"], "screens": screens}, open(os.path.join(S, 'screens.json'), 'w'), indent=1)
print(len(screens))
