import json, os
from PIL import Image
S=[
("intro-01","intro","Start card","001","The start card over the daytime forest: the More MAGIC APPLE logo, the bonus board with +10, X2, GOLD, X5 and +20 planks over apples worth 5 to 45 and a basket of 220, the GRAND/MAJOR/MINOR/MINI list (5, 4, 3, 2 gold apples), three multiplier wilds x5, x3, x2, and TAP ANYWHERE TO START!"),
("base-01","base","Base game at rest","003","The base game: the logo before the ripening apple at the top left, the four jackpot panels (GRAND 5,000.00, MAJOR 100.00, MINOR 50.00, MINI 20.00 at bet 1.00) under it, the 5x4 board in a wooden frame on the forest; red and gold bonus apples with values, the princess, the Evil Queen, three WILDs and the castle scatter."),
("base-02","base","Line win","005","A line win of 0.50: the WILD and two dwarfs lit in gold symbol frames, the rest dimmed, the value written on the board in gold numerals."),
("base-03","base","Bonus apples landing","089","Two red bonus apples on reel 5 with values 0.50 and 1.00, beside two WILDs and two Evil Queens."),
("base-04","base","Scatter anticipation","091","Two castle scatters landed; reel 5 spins on inside the orange anticipation frame."),
("base-05","base","Free spins triggered","092","Three castle scatters landed and lit, which starts the free spins."),
("transition-01","transition","Into the night","093","The transition to free spins: the forest gone to the blue night backdrop as blue clouds roll over."),
("freespins-01","freespins","10 FREE SPINS card","095","The free-spins card on the night castle backdrop: 10 FREE SPINS, WILD turns into x2 WILD!, 3 SCATTER symbols give additional 5 Free Spins, TAP ANYWHERE TO START! (5)."),
("freespins-02","freespins","Free spins with x2 wilds","099","Free spins on the castle backdrop: the indigo board with three x2 wilds and the counter at the right (7 FREE SPINS)."),
("transition-02","transition","Bonus Game burst","101","The Bonus Game starting from free spins: a gold light burst with green leaves flying fills the screen."),
("bonus-01","bonus","Bonus Game board","103","The Bonus Game: the night forest, the violet apple board with a crimson top row, nine red apples worth 0.50 and 1.00, the green respin counter 1-2-3 below and 3 RESPINS at the right."),
("bonus-02","bonus","An apple lands","105","A new apple (7.00) dropping into the board; the respin counter down to 2."),
("bonus-03","bonus","GOLD booster","137","A purple GOLD plank on the top row above a gold apple worth 3.00 among red apples."),
("bonus-04","bonus","X3 booster","143","An X3 plank on the top row has tripled the apples below it (1.50, 3.00, 1.50, 1.50)."),
("bonus-05","bonus","Bonus end blaze","153","The end of the Bonus Game: a gold blaze with leaves sweeps over the board as the apples are collected."),
("bonus-06","bonus","Bonus total","155","The apples counted: the green win plaque under the board reads 6.50."),
("freespins-03","freespins","Back to free spins","157","Back in free spins after the bonus, the apples still on the board, Total win 17.00."),
("freespins-04","freespins","x2 wilds in a column","164","Three x2 wilds stacked on reel 3 beside the prince and a castle scatter (3 FREE SPINS left)."),
("base-06","base","Win with wilds","174","Back in the base game: a win of 8.50 written over a board with four WILDs."),
("paytable-01","paytable","Paytable, high symbols","061","Page 1/10: WILD and princess 12.50, prince 10.00, Evil Queen 7.50, huntsman 6.00, dwarf 5.00 for five at bet 1.00."),
("paytable-02","paytable","Free Spins rules","064","Page 4/10: 3+ scatters give 10 free spins with WILD x2, x3 or x5 for 3, 4 or 5 scatters; 3 scatters in free spins give 5 more."),
("paytable-03","paytable","Bonus Game rules","065","Page 5/10: 6+ BONUS or BONUS GOLD apples trigger the Bonus Game, where only bonus, gold and collect symbols land."),
("paytable-04","paytable","Bonus symbols","067","Page 7/10: PLUS planks (+2 to +10) and MULTIPLIER planks (X2 to X10) act on all apples below them."),
("paytable-05","paytable","Jackpots","069","Page 9/10: gold apples win GRAND, MAJOR, MINOR, MINI; a full field doubles every value."),
]
os.makedirs('screens', exist_ok=True)
out={"game":"More Magic Apple (3 Oaks Gaming)","captured":"2026-11-29, a played free-play session at 1280x720 (about 70 base spins; free spins from three scatters; the Bonus Game triggered inside free spins; the paytable; play money)","screens":[]}
for i,st,sc,n,cap in S:
    Image.open(f'byn/{n}.png').convert('RGB').save(f'screens/{i}.webp',quality=88)
    out['screens'].append({"id":i,"stage":st,"screen":sc,"caption":cap})
json.dump(out,open('screens.json','w'),indent=1)
print(len(S))
