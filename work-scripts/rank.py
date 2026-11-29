import json,sys
from pathlib import Path
R=Path('/home/user/market-reports-handler/reports')
NEW={"Cash Eruption High Stakes","Cash Eruption Slingo","Huff N Puff Money Mansion","Huff N Puff High Rise","7s Fire Blitz Hot Stepper","7s Fire Blitz Hotstepper 2","Bigger Piggy Bank","Bigger Piggy Bank Superwheel","7s Fire Blitz Power Force 5","7s Fire Blitz Power 5 Jackpot Royale Express","Triple Cash Eruption","Megajackpots Cash Eruption","Mega Cash Boost Hold And Win","Super Cash Boost Big Bad Bonus","Rakin Bacon Triple Oink San Shen Zhu","Rakin Bacon Triple Oink Soda Fountain Fortunes","Lucky Fire Blitz Power 5","Huff N Even More Puff Grand","Huff N Xtra Puff","Huff N Lots Of Goals","Lightning Roulette Live","Roulette Live","American Roulette Live","Blackjack","Side Bet Blackjack","Blackjack Single Deck","Speed Blackjack Live","Baccarat Live","Speed Baccarat Live","Gold Blitz Express","Hot As Hades Power Combo","Mega Eagle Power Combo"}
IS={"Crazy Time Live":"evolution-crazy-time"}
TYPES={"Live Casino":"live","Table Game":"table"}
def entries(text, page, unit, cont=None):
    out=[]
    for line in text.strip().splitlines():
        parts=[x.strip() for x in line.split('|')]
        rank,name,prov,val=parts[:4]
        e={"rank":int(rank),"game":name,"provider":prov,"value":unit.format(val)}
        if len(parts)>4 and parts[4] in TYPES: e["type"]=TYPES[parts[4]]
        if cont and int(rank)>25: e["page"]=cont
        if name in NEW: e["new"]=True
        if name in IS: e["is"]=IS[name]
        out.append(e)
    return out
def report(folder, edition, published, through, slots, ggr, new):
    j={"title":f"Eilers-Fantini U.S. Online Game Performance Report, {edition} 2026 edition","publisher":"Eilers & Krejcik Gaming and Fantini Research","period":f"Data through {through} 2026","published":published,"markets":["United States online casino (the operators taking part in the publisher's database)"],
     "notes":"Read from the page pictures: the ranking tables are images. Taken: the slot ranking (ranks 1 to 50), the overall GGR ranking and the new-slots ranking. Only the slot ranking counts towards the leaders (weight 1); the other two re-rank the same games, by total GGR and among games under 191 days in the database, and are kept for reference (weight 0). Left out: the overall rank by Theo Win Index (page 42, the slot ranking with table and live games mixed in), the rankings of table games, live casino, video poker, lottery, instant win, bingo/keno, crash and arcade (pages 47 to 54), the other new-game rankings (pages 56, 58 to 60) and the supplier and game-type summaries. The publisher states that its data is a sample and may not represent the whole market (page 2). Theo Win Index is the publisher's measure of a game's theoretical win per site against the average game (its glossary, page 76).",
     "lists":[
      {"id":"slots","title":"Top Game Ranks – Slots","metric":"Rank by Theo Win Index","market":"United States","page":45,"weight":1,"entries":entries(slots,45,"Theo Win Index {}x",46)},
      {"id":"ggr-overall","title":"Top Games by GGR – Overall","metric":"Share of total GGR, all game types","market":"United States","page":43,"weight":0,"entries":entries(ggr,43,"{}% of total GGR")},
      {"id":"new-slots","title":"NEW Top Game Ranks – Slots","metric":"Rank by Theo Win Index, games under 191 days in the database","market":"United States","page":57,"weight":0,"entries":entries(new,57,"Theo Win Index {}x")}]}
    (R/folder/'rankings.json').write_text(json.dumps(j,ensure_ascii=False,indent=1)+"\n")
AUG_SLOTS="""1|Cash Eruption|Igt|47.65
2|Huff N Even More Puff Grand|Light & Wonder|41.28
3|Fire And Roses Gold Blitz Fortune Tower|Games Global|34.39
4|Lightning Link High Stakes|Aristocrat|34.14
5|7s Fire Blitz Power Force 5|White Hat Studios|24.67
6|Rome Fight For Gold The Tigers Rage|Games Global|23.13
7|Fire Rail Express Hold And Win|Octoplay|22.78
8|Dark Waters 3 Power Combo The Cursed Voyage|Games Global|21.57
9|Divine Fortune Gold|Evolution|21.52
10|Triple Cash Eruption|Igt|20.20
11|7s Fire Blitz Hotstepper 2|White Hat Studios|18.65
12|777 Hot Reels Megacharged|Octoplay|17.70
13|Hypernova Megaways|Reel Play|16.76
14|Capital Gains|Ags|16.35
15|Hot As Hades Power Combo|Games Global|15.69
16|Mega Eagle Power Combo|Games Global|15.52
17|Cleopatra|Igt|15.21
18|Huff N Puff Money Mansion|Light & Wonder|14.58
19|Money Gong Emperor|Igt|14.12
20|Cash Eruption High Stakes|Igt|14.11
21|Gold Blitz Express|Games Global|13.84
22|Huff N Lots Of Goals|Light & Wonder|13.72
23|Money Link Ultimate 8|Light & Wonder|13.56
24|Coin Collect Piggy Patrons|Games Global|13.21
25|88 Fortunes|Light & Wonder|12.83
26|Mystery Of The Lamp Secret Bazaar|Igt|12.30
27|(Casino Branded) Goal Goal Goal Cash Collect|Playtech|11.93
28|7s Fire Blitz Hot Stepper|White Hat Studios|11.78
29|Buffalo Triple Power|Aristocrat|11.72
30|Firework Fusion|Games Global|11.54
31|Wolf It Up Again|Inspired|11.53
32|Mega Cash Boost Hold And Win|Octoplay|11.15
33|Rakin Bacon Triple Oink San Shen Zhu|Ags|10.94
34|Mo Mummy Mighty Pyramid|Aristocrat|10.76
35|3 Apex Treasures|1x2 Network|10.59
36|12 Masks Of Fire Drum Frenzy|Games Global|10.50
37|Oink Oink Oink|Playtech|10.49
38|Quick Hit Link Fire|Light & Wonder|10.41
39|Cash Eruption Slingo|Gaming Realms|10.25
40|Candy Burst|High 5 Games|10.19
41|Lion Link Wealth Of The Dragon|Light & Wonder|10.17
42|10000 Wonders 10k Ways|Reel Play|9.81
43|7s Fire Blitz Power 5 Jackpot Royale Express|White Hat Studios|9.69
44|Huff N Puff High Rise|Light & Wonder|9.58
45|Huff N Xtra Puff|Light & Wonder|9.54
46|Jin Ji Bao Xi Endless Treasure|Light & Wonder|9.04
47|Almighty Mustang Express|White Hat Studios|9.02
48|Big Catch Even Bigger Bass 3 Megaways Jackpot Royale Express|White Hat Studios|8.62
49|Bigger Piggy Bank|Inspired|8.56
50|Parthenon Quest For Immortality|Evolution|8.33"""
AUG_GGR="""1|Cash Eruption|Igt|1.78|Slot
2|Huff N Even More Puff Grand|Light & Wonder|1.57|Slot
3|7s Fire Blitz Power Force 5|White Hat Studios|0.86|Slot
4|Crazy Time Live|Evolution|0.81|Live Casino
5|Lightning Roulette Live|Evolution|0.78|Live Casino
6|Rome Fight For Gold The Tigers Rage|Games Global|0.78|Slot
7|Lightning Link High Stakes|Aristocrat|0.75|Slot
8|Divine Fortune Gold|Evolution|0.74|Slot
9|7s Fire Blitz Hotstepper 2|White Hat Studios|0.68|Slot
10|Fire And Roses Gold Blitz Fortune Tower|Games Global|0.67|Slot
11|Hypernova Megaways|Reel Play|0.62|Slot
12|Huff N Puff Money Mansion|Light & Wonder|0.61|Slot
13|Cleopatra|Igt|0.60|Slot
14|Huff N Lots Of Goals|Light & Wonder|0.59|Slot
15|Money Gong Emperor|Igt|0.59|Slot
16|Blackjack|Igt|0.58|Table Game
17|Triple Cash Eruption|Igt|0.57|Slot
18|Speed Baccarat Live|Evolution|0.56|Live Casino
19|Craps|Internal|0.56|Table Game
20|Capital Gains|Ags|0.53|Slot
21|Dark Waters 3 Power Combo The Cursed Voyage|Games Global|0.52|Slot
22|7s Fire Blitz Hot Stepper|White Hat Studios|0.52|Slot
23|Money Link Ultimate 8|Light & Wonder|0.47|Slot
24|Magic Treasures Dragon|Igt|0.47|Slot
25|Mega Eagle Power Combo|Games Global|0.43|Slot"""
AUG_NEW="""1|Huff N Even More Puff Grand|Light & Wonder|41.28
2|Fire And Roses Gold Blitz Fortune Tower|Games Global|34.39
3|Lightning Link High Stakes|Aristocrat|34.14
4|7s Fire Blitz Power Force 5|White Hat Studios|24.67
5|Rome Fight For Gold The Tigers Rage|Games Global|23.13
6|Dark Waters 3 Power Combo The Cursed Voyage|Games Global|21.57
7|Divine Fortune Gold|Evolution|21.52
8|7s Fire Blitz Hotstepper 2|White Hat Studios|18.65
9|777 Hot Reels Megacharged|Octoplay|17.70
10|Hot As Hades Power Combo|Games Global|15.69
11|Mega Eagle Power Combo|Games Global|15.52
12|Money Gong Emperor|Igt|14.12
13|Gold Blitz Express|Games Global|13.84
14|Huff N Lots Of Goals|Light & Wonder|13.72
15|Money Link Ultimate 8|Light & Wonder|13.56
16|Wheel Of Fortune Gold Spin Deluxe Triple Stars|Igt|13.44
17|Coin Collect Piggy Patrons|Games Global|13.21
18|Mystery Of The Lamp Secret Bazaar|Igt|12.30
19|(Casino Branded) Goal Goal Goal Cash Collect|Playtech|11.93
20|Buffalo Triple Power|Aristocrat|11.72
21|Firework Fusion|Games Global|11.54
22|Mega Cash Boost Hold And Win|Octoplay|11.15
23|Rakin Bacon Triple Oink San Shen Zhu|Ags|10.94
24|3 Apex Treasures|1x2 Network|10.59
25|12 Masks Of Fire Drum Frenzy|Games Global|10.50"""
JUL_SLOTS="""1|Cash Eruption|Igt|43.30
2|Huff N Even More Puff Grand|Light & Wonder|43.12
3|Fire Rail Express Hold And Win|Octoplay|27.51
4|Coin Collect Piggy Patrons|Games Global|21.81
5|Mega Cash Boost Hold And Win|Octoplay|21.41
6|Huff N Lots Of Goals|Light & Wonder|21.36
7|Gold Blitz Express|Games Global|21.29
8|7s Fire Blitz Hotstepper 2|White Hat Studios|19.18
9|Triple Cash Eruption|Igt|17.66
10|Bigger Piggy Bank Superwheel|Inspired|17.63
11|Mega Eagle Power Combo|Games Global|16.92
12|Hypernova Megaways|Reel Play|16.59
13|12 Masks Of Fire Drum Frenzy|Games Global|16.59
14|Cleopatra|Igt|16.33
15|Mystery Of The Lamp Secret Bazaar|Igt|15.91
16|The Lucky Fella Hold And Win|Octoplay|15.79
17|Serpent Gold Hold And Win|Octoplay|14.55
18|Capital Gains|Ags|14.35
19|Super Cash Boost Big Bad Bonus|Octoplay|14.30
20|Divine Fortune Gold|Evolution|14.22
21|Huff N Puff Money Mansion|Light & Wonder|13.98
22|Quick Hit Link Fire|Light & Wonder|13.88
23|Cash Eruption High Stakes|Igt|12.62
24|(Casino Branded) Goal Goal Goal Cash Collect|Playtech|12.56
25|Huff N Puff High Rise|Light & Wonder|11.91
26|7s Fire Blitz Hot Stepper|White Hat Studios|11.91
27|Almighty Mustang Express|White Hat Studios|11.88
28|Wolf It Up Again|Inspired|11.67
29|American Star Coins Hold And Win|Octoplay|11.65
30|Blazing Bison Gold Blitz Ultimate Double X|Games Global|11.38
31|88 Fortunes|Light & Wonder|10.89
32|Lucky Fire Blitz Power 5|White Hat Studios|10.89
33|Oink Oink Oink|Playtech|10.52
34|Lion Link Wealth Of The Dragon|Light & Wonder|10.39
35|4 Dragon Pots|1x2 Network|10.09
36|Bigger Piggy Bank|Inspired|10.08
37|Jewel Boom Triple Drop|Atlantic Digital|9.94
38|7s Fire Blitz Power 5 Jackpot Royale Express|White Hat Studios|9.79
39|Break More Piggy Banks|Octoplay|9.52
40|10000 Wonders 10k Ways|Reel Play|9.20
41|Shimmering Sands Jackpot Royale Express|White Hat Studios|9.17
42|Jin Ji Bao Xi Endless Treasure|Light & Wonder|9.08
43|3x Ultra Diamond|Ags|8.88
44|The Goonies Megaways Quest For Treasure Jack..|White Hat Studios|8.51
45|Rakin Bacon Triple Oink Soda Fountain Fortunes|Ags|8.31
46|Megajackpots Cash Eruption|Igt|8.07
47|Cash Eruption Slingo|Gaming Realms|8.03
48|Big Money Frenzy Cash Gains|White Hat Studios|7.94
49|Rising Rockets Emperor|Igt|7.90
50|Mo Mummy Mighty Pyramid|Aristocrat|7.88"""
JUL_GGR="""1|Cash Eruption|Igt|1.73|Slot
2|Huff N Even More Puff Grand|Light & Wonder|1.71|Slot
3|Lightning Roulette Live|Evolution|0.93|Live Casino
4|Crazy Time Live|Evolution|0.93|Live Casino
5|Huff N Lots Of Goals|Light & Wonder|0.90|Slot
6|Cleopatra|Igt|0.69|Slot
7|Blackjack|Igt|0.64|Table Game
8|Hypernova Megaways|Reel Play|0.63|Slot
9|7s Fire Blitz Hotstepper 2|White Hat Studios|0.63|Slot
10|Huff N Puff Money Mansion|Light & Wonder|0.63|Slot
11|Speed Baccarat Live|Evolution|0.61|Live Casino
12|Coin Collect Piggy Patrons|Games Global|0.59|Slot
13|7s Fire Blitz Hot Stepper|White Hat Studios|0.56|Slot
14|Capital Gains|Ags|0.53|Slot
15|Triple Cash Eruption|Igt|0.53|Slot
16|Craps|Internal|0.53|Table Game
17|Huff N Puff High Rise|Light & Wonder|0.51|Slot
18|12 Masks Of Fire Drum Frenzy|Games Global|0.46|Slot
19|Mystery Of The Lamp Secret Bazaar|Igt|0.46|Slot
20|Almighty Mustang Express|White Hat Studios|0.46|Slot
21|Quick Hit Link Fire|Light & Wonder|0.45|Slot
22|Speed Blackjack Live|Evolution|0.42|Live Casino
23|Baccarat Live|Evolution|0.41|Live Casino
24|Gold Blitz Express|Games Global|0.41|Slot
25|The Goonies Megaways Quest For Treasure Jackp..|White Hat Studios|0.41|Slot"""
JUL_NEW="""1|Huff N Even More Puff Grand|Light & Wonder|43.12
2|Fire Rail Express Hold And Win|Octoplay|27.51
3|Coin Collect Piggy Patrons|Games Global|21.81
4|Mega Cash Boost Hold And Win|Octoplay|21.41
5|Huff N Lots Of Goals|Light & Wonder|21.36
6|Gold Blitz Express|Games Global|21.29
7|7s Fire Blitz Hotstepper 2|White Hat Studios|19.18
8|Bigger Piggy Bank Superwheel|Inspired|17.63
9|Mega Eagle Power Combo|Games Global|16.92
10|12 Masks Of Fire Drum Frenzy|Games Global|16.59
11|Mystery Of The Lamp Secret Bazaar|Igt|15.91
12|The Lucky Fella Hold And Win|Octoplay|15.79
13|Serpent Gold Hold And Win|Octoplay|14.55
14|Super Cash Boost Big Bad Bonus|Octoplay|14.30
15|Divine Fortune Gold|Evolution|14.22
16|Huff N Puff Money Mansion|Light & Wonder|13.98
17|Quick Hit Link Fire|Light & Wonder|13.88
18|(Casino Branded) Goal Goal Goal Cash Collect|Playtech|12.56
19|Almighty Mustang Express|White Hat Studios|11.88
20|American Star Coins Hold And Win|Octoplay|11.65
21|Blazing Bison Gold Blitz Ultimate Double X|Games Global|11.38
22|Lucky Fire Blitz Power 5|White Hat Studios|10.89
23|Wheel Of Fortune Gold Spin Deluxe Triple Stars|Igt|10.52
24|4 Dragon Pots|1x2 Network|10.09
25|Jewel Boom Triple Drop|Atlantic Digital|9.94"""
report('2026-11-25-eilers-fantini-us-online-game-performance-july','July','2026-07-21','June',JUL_SLOTS,JUL_GGR.replace("Jackp..","Jack.."),JUL_NEW)
report('2026-11-25-eilers-fantini-us-online-game-performance-august','August','2026-08-25','July',AUG_SLOTS,AUG_GGR,AUG_NEW)
