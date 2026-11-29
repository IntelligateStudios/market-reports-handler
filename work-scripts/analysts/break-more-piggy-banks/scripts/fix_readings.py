# Reads and rewrites <run>/analysis/*.json and <run>/game-screens/index.json: replaces exact strings in named fields
# (the finishing pass's corrections, each checked against the sheets, the files or the screens). Fails on any miss.
import json, sys, os
run = sys.argv[1]
FIX = [
 ('analysis/game.json', None, 'colour', 'near-white #f6f3ed 7%', 'near-white #f6f3ed 8%'),
 ('analysis/game.json', None, 'colour', 'purple #7e56b9 2%', 'purple #7e56b9 3%'),
 ('analysis/celebrations-effects.json', 'coins-diamonds-and-bills', 'colour', 'pink #f480e5 and #f14be0 9% together', 'pink #f480e5 5% and #f14be0 4%'),
 ('analysis/symbols.json', 'symbols-premium', 'colour', 'green #86dd3e and #5faf2d 8% together', 'green #86dd3e 4% and #5faf2d 4%'),
 ('analysis/celebrations-effects.json', 'light-and-particles', 'notes',
  'Several names (circularWhiteRays, glowCircle, whiteGlow, radialShine) recur across the Octoplay runs; the scalloped ornamentalGlow is not in the sibling\'s list.',
  'Several names (circularWhiteRays2, whiteGlow, radialShine, ornamentalGlow) recur across the Octoplay runs; of these 20 only circularWhiteRays1 and glowCircle are not in the sibling\'s atlas.'),
 ('analysis/celebrations-effects.json', 'bursts-and-fireworks', 'notes',
  'By name the same families as in the sibling run.',
  'By name the same families as in the sibling run (its spark burst is spelt sparksExplosionEffect, with a small s); not compared pixel for pixel.'),
 ('analysis/scene.json', 'scene-life', 'notes',
  'Same approach, and by name the same files, as Break The Diamond Piggy\'s birds and building sparkle; not compared pixel for pixel.',
  'Same approach as Break The Diamond Piggy: the building sparkle has the same name there, and the birds the same frame counts under names spelt with a small p (particleBird1, particleBird2); not compared pixel for pixel. The butterfly is new in this game.'),
 ('analysis/interface.json', 'spin-counter', 'motion',
  'its windows showing 1 2 3 in cream numerals on red and emptying as spins pass.',
  'its windows lit red with 1 2 3 in black numerals with a pale gold rim (the look of UltraBlack), emptying as spins pass.'),
 ('analysis/interface.json', 'font-ultra', 'subject',
  'Fat slab-serif figures 0 to 9 with x, +, comma, period, slash, asterisk, minus, question mark and colon: one cut black with a pale gold double rim and a red-brown drop edge (UltraBlack), one cut cream-white with a wine-red outline (UltraActiveBig).',
  'Fat slab-serif figures 0 to 9 with a small x and a capital X: one cut black with a pale gold double rim and a red-brown drop edge (UltraBlack, also with +, comma, period, slash, asterisk, minus and question mark), one cut cream-white with a wine-red outline (UltraActiveBig, also with +, comma and period).'),
 ('analysis/interface.json', 'font-ultra', 'variants',
  'Two cuts, 34 glyphs kept: 20 of UltraBlack and 14 of UltraActiveBig, each with its colon on a page of its own.',
  'Two cuts, 34 glyphs kept: 19 of UltraBlack and 15 of UltraActiveBig, each with its capital X (code 58) on a page of its own.'),
 ('analysis/interface.json', 'font-korolev-blaze', 'subject',
  'Condensed sans-serif figures 0 to 9 with X, +, asterisk, slash, question mark, comma, minus, period and colon,',
  'Condensed sans-serif figures 0 to 9 with a small x and a capital X, +, asterisk, slash, question mark, comma, minus and period,'),
 ('analysis/interface.json', 'font-korolev-blaze', 'variants',
  '19 glyphs kept, the colon on a page of its own.',
  '19 glyphs kept, the capital X (code 58) on a page of its own.'),
 ('analysis/interface.json', 'font-korolev-blaze', 'notes',
  'Not among the fonts of the sibling run, which loaded only the two Ultra cuts. Inference: it sets the x2 and x3 multipliers or the Collector\'s sums, which were seen in cream and gold on the intro and base screens.',
  'Not among the fonts of the sibling run, which loaded only the two Ultra cuts. Where it is used is not known: the x2 and x3 on the banks were seen in cream with a wine outline (the look of UltraActiveBig) and the Collector\'s sums in black with a gold rim (UltraBlack).'),
 ('analysis/celebrations-effects.json', 'feature-lettering', 'variants',
  'Five pictures; the Grand Jackpot line in a one-line and a two-line cut.',
  'Five pictures; the Grand Jackpot line on two lines in a landscape cut (652x162, set left) and a portrait cut (1020x150, centred).'),
 ('game-screens/index.json', None, None,
  'Wild money bags stacked on reels 2 and 4 and a Golden Coin showing 5 in black and gold numerals.',
  'Wild money bags on reels 2 and 4 (two stacked on reel 4) and a Golden Coin showing 5 in black and gold numerals.'),
]
for f, key, field, old, new in FIX:
    p = os.path.join(run, f); s = open(p).read(); d = json.loads(s)
    if f == 'game-screens/index.json':
        hit = [x for x in d['screens'] if x['caption'] == old]
        assert len(hit) == 1, (f, old); hit[0]['caption'] = new
        open(p, 'w').write(json.dumps(d, indent=1, ensure_ascii=False)); continue
    rec = d if key is None else d[key]
    assert rec[field].count(old) == 1, (f, key, field, old)
    rec[field] = rec[field].replace(old, new)
    open(p, 'w').write(json.dumps(d, indent=1, ensure_ascii=False) + '\n')
    print('fixed', f, key, field)
