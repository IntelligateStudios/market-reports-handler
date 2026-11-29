# Reads <run>/manifest.json as tools/extract.py wrote it; rewrites each component's `atlasName` to an art group
# (the texture page ids `atlas`/`texture` stay, so extract.py's recut still works), rebuilds the frame
# sequences with extract.py's own add_sequences, fills each skeleton's animation lengths and writes it back.
import json, os, re, sys, importlib.util
run = sys.argv[1]
spec = importlib.util.spec_from_file_location('extract', '/home/user/Games-AI-art/tools/extract.py'); ex = importlib.util.module_from_spec(spec); spec.loader.exec_module(ex)
RULES = [
 (r'^bg(Normal|Special)$', 'backgrounds'),
 (r'^bgBranch|^bgNormalBird|^fgLeaves|^fgNormalLeaf|^leavesPatch$|^leaf\d|^fallinLeafParticle|^leafParticle|^gsPlateLeaves', 'foliage-and-birds'),
 (r'^fgTemple|^fgGold$', 'temple-and-gold'),
 (r'^pseudoProgress|^lavaRevealMask$|^lavalFlow|^coins\d', 'stone-serpent'),
 (r'^slotFrame|^slotBg|^tileGuide$|^logoD$', 'reel-board'),
 (r'^featureFrame', 'snake-collectors'),
 (r'^snakeSkales', 'snake-coil-transition'),
 (r'^spinCounter|^tileLockCount', 'spin-and-lock-counters'),
 (r'^jackpot(Grand|Major|Minor|Mini|Ultimate)(Plate|Txt)$', 'jackpot-win'),
 (r'^jackpotPlate|^jackpotTxt\d|^jackpotProgresBase', 'jackpot-ladder'),
 (r'^tile[1-5](Highlight\d+)?$', 'symbols-letters'),
 (r'^tile[6-9](Base|Lid)?$', 'symbols-explorer'),
 (r'^tile10', 'symbol-wild'),
 (r'^tile11|^tileCashHighlight', 'symbol-cash-coin'),
 (r'^tile1[2-4]', 'symbols-snakes'),
 (r'^tile15$', 'symbol-gem'),
 (r'^win(Txt\d|Plate\d|BarPlate|2SprayGlow|MaxSnake)$|^sprayGlowPlate$|^textDividerWhite$', 'win-tiers'),
 (r'^logo', 'logo'),
 (r'^coin_', 'coin'),
 (r'^activatorSkullFire|^fire(Circle|Glow|Pillar|Particle)', 'fire'),
 (r'^fireworkEffects|^magicBurstEffect|^sparksExplosionEffect|^starsEffect$|^blinkRealistic', 'sparks-and-bursts'),
 (r'^windEffect|^dustCloud|^steamParticle$|^stoneParticle', 'wind-dust-and-stone'),
]
def group(c):
    a, n = c['page'], c['name']
    if re.match(r'(main|preload)-90', a):
        for pat, g in RULES:
            if re.search(pat, n): return g
        return 'light-and-particles'
    if a in ('winTotalTxt',): return 'win-tiers'
    if a in ('winJackpotLabelTxt', 'winJackpotTxt', 'jackpotAnticipationTxt'): return 'jackpot-win'
    if re.match(r'(featureSplash|fsSplash)', a): return 'feature-labels'
    if a in ('line', 'lineEnd') or a.startswith('chain'): return 'reel-board'
    if a in ('glow', 'bgDisplacementMaskNormal', 'seaDisplacement'): return 'light-and-particles'
    if re.match(r'tile\d+$', a): return 'help-symbol-pictures'
    if a == 'default': return 'help-logo'
    for f in ('BlambotFXProHeavy', 'Anton', 'RubikMonoOneGold'):
        if a.startswith(f): return f
    return a
m = json.load(open(os.path.join(run, 'manifest.json')))
for c in m['components']:
    c.setdefault('page', c['atlasName']); c['atlasName'] = group({**c, 'page': c['page']}); c.pop('sequence', None)
# The shell's bitmap fonts list glyphs that live in files of their own (`file: dynamic/<code>.webp`, loaded only when a text needs them)
# with a frame of 0,0,w,h; extract.py cuts that out of the font's main page, which gives a piece of other glyphs. Those are dropped.
import glob
dyn = set()
for f in glob.glob(os.path.join(run, 'raw/*/apps/assets/main/assets/fonts-v2/*/*.json')):
    font = os.path.basename(os.path.dirname(f))
    for k, v in json.load(open(f))['frames'].items():
        if 'file' in v: dyn.add((font, k[:-4]))
before = len(m['components'])
m['components'] = [c for c in m['components'] if not ((c['atlasName'], c['name']) in dyn and c['page'].split('.')[0] == c['atlasName'])]
m['counts']['components'] = len(m['components']); m['droppedFontGlyphs'] = before - len(m['components'])
ex.add_sequences(m)
# Numbered names that are not animation frames are given as arguments (the symbols, the win words, font glyph codes, plates, counters).
NOT_SEQ = tuple(sys.argv[2:])
drop = {q['id'] for q in m['sequences'] if q['name'] in NOT_SEQ}
m['sequences'] = [q for q in m['sequences'] if q['id'] not in drop]
for c in m['components']:
    if c.get('sequence') in drop: c.pop('sequence')
for s in m['spines']:
    sk = json.load(open(os.path.join(run, s['file'])))
    def longest(o):
        t = 0
        if isinstance(o, dict):
            if isinstance(o.get('time'), (int, float)): t = o['time']
            for v in o.values(): t = max(t, longest(v))
        elif isinstance(o, list):
            for v in o: t = max(t, longest(v))
        return t
    s['animations'] = [{'name': n, 'seconds': round(longest(a), 2)} for n, a in (sk.get('animations') or {}).items()]
m['counts']['sequences'] = len(m['sequences']); m['counts']['framesInSequences'] = sum(len(s['frames']) for s in m['sequences'])
m['regrouped'] = 'atlasName is an art group set by the analyst from the sprite names; `page` is the texture page each sprite was cut from (see the record).'
json.dump(m, open(os.path.join(run, 'manifest.json'), 'w'), indent=1)
import collections
print(collections.Counter(c['atlasName'] for c in m['components'])); print(m['counts'])
