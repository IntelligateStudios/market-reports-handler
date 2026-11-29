# Reads <run>/manifest.json as tools/extract.py wrote it; rewrites each component's `atlasName` to an art group chosen
# from the sprite's own name (the texture page stays in `page`), drops font glyphs the shell's descriptors place on
# pages this game did not load (the generic reader cut them wrongly from the main page), rebuilds the frame sequences
# with extract.py's own add_sequences, takes numbered stills out of them, fills each skeleton's animation lengths
# (the last key time in its file) and writes the manifest back. (After the Lucky Fella run's script; rules for this game.)
import json, os, re, sys, glob, importlib.util, collections
run = sys.argv[1]
spec = importlib.util.spec_from_file_location('extract', '/home/user/Games-AI-art/tools/extract.py'); ex = importlib.util.module_from_spec(spec); spec.loader.exec_module(ex)
RULES = [
 (r'^bgPickerBonus|^pickerBonus|^pbCoin', 'smash-and-win-diamond-piggy'),
 (r'^bgJackpot|^jackpot', 'jackpot-panel'),
 (r'^bgBuildingMagicEffect|^bgPetalParticle|^particleBird', 'scene-life'),
 (r'^bg|^curtainL$', 'backgrounds'),
 (r'^slot|^tileGuide$|^glowSquare$|^whiteRectangle$|^reelEffectGlow$', 'reel-board'),
 (r'^tile[1-5]$|^juniorHighlight', 'symbols-royals'),
 (r'^tile[6-9][A-Z]|^seniorsHighlights', 'symbols-premium'),
 (r'^tile10|^tileWild', 'symbol-wild'),
 (r'^tile11|^coin$|^tileMysteryShine$', 'symbol-golden-coin'),
 (r'^tile13(Major|Maxi|Mini|Minor|Back)|^tile15$', 'symbols-hold-and-win'),
 (r'^tile12', 'mr-piggy-collector'),
 (r'^tile13', 'ms-piggy-collector'),
 (r'^sceneCollector', 'diamond-piggy-bank'),
 (r'^pseudoProgress|^coinPiggy|^piggy|^glowPiggy$|^snoutParticle|^progressCollector|^ProgressCollectorHat$', 'golden-piggy-banks'),
 (r'^featureProgress|^feaureProgress|^counter', 'piggy-progress'),
 (r'^default$', 'logo'),
 (r'^winTxt|^winBig|^winBarPlate$|^coinPile$', 'win-tiers'),
 (r'^featureSplashFrame$|^fsSpecialArrow$', 'feature-splash'),
 (r'^billParticle|^blueDiamond|^pinkDiamond', 'coins-diamonds-and-bills'),
 (r'^explosi|^sparksExplosion|^firework|^anticipation|^dustCloud$|^debree', 'bursts-and-fireworks'),
]
def group(c):
    a, n = c['page'], c['name']
    if a.startswith('main-90'):
        for pat, g in RULES:
            if re.search(pat, n): return g
        return 'light-and-particles'
    if a in ('winTotalTxt', 'winBarTxt'): return 'win-tiers'
    if a.endswith('Txt'): return 'feature-lettering'
    if a in ('line', 'lineEnd'): return 'reel-board'
    if a == 'seaDisplacement': return 'backgrounds'
    if a == 'glow': return 'light-and-particles'
    if re.match(r'tile\d+$', a): return 'shared-tile0' if a == 'tile0' else 'help-symbol-pictures'
    if a == 'default': return 'help-logo'
    if a.startswith('Ultra'): return 'font-ultra'
    return a
m = json.load(open(os.path.join(run, 'manifest.json')))
dyn = set()
for f in glob.glob(run + '/raw/*/apps/assets/main/assets/fonts-v2/*/*.json'):
    if 'manifest' in os.path.basename(f): continue
    d = json.load(open(f)); img = d['meta']['image'].rsplit('.', 1)[0]
    for k, v in d['frames'].items():
        if 'file' in v: dyn.add((img, k.rsplit('.', 1)[0]))
keep = []
for c in m['components']:
    c.setdefault('page', c['atlasName'])
    if (c['page'], c['name']) in dyn:
        fp = os.path.join(run, c['file'])
        if os.path.exists(fp): os.remove(fp)
        continue
    c['atlasName'] = group(c); c.pop('sequence', None); keep.append(c)
print('font glyphs not on the page, removed:', len(m['components']) - len(keep))
m['components'] = keep; m['counts']['components'] = len(keep)
ex.add_sequences(m)
STILLS = ('font-', 'help-symbol-pictures/', 'symbols-royals/tile', 'jackpot-panel/', 'win-tiers/', 'smash-and-win-diamond-piggy/', 'golden-piggy-banks/pseudo', 'golden-piggy-banks/piggyBrokenPiece', 'golden-piggy-banks/progressCollector', 'feature-lettering/', 'scene-life/bgPetalParticle', 'light-and-particles/', 'piggy-progress/featureProgressClock', 'reel-board/')
bad = lambda i: i.startswith(STILLS)
print('sequences found:', [(s['id'], len(s['frames'])) for s in m['sequences']])
m['sequences'] = [s for s in m['sequences'] if not bad(s['id'])]
for c in m['components']:
    if bad(c.get('sequence', '')): c.pop('sequence')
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
m['regrouped'] = ('atlasName is an art group set by the analyst from the sprite names; `page` is the texture page each sprite was cut from (see the record). '
 'Numbered stills that the sequence finder took for animations (tile1 to tile5, the help pictures, jackpot plates and lettering, win lettering, the Diamond Piggy pieces and patches, the golden piggy stages and shards, petals, font glyphs) were taken out of the sequences. '
 'Glyphs the shell font descriptors place on pages this game did not load were cut wrongly from the main page and are removed.')
json.dump(m, open(os.path.join(run, 'manifest.json'), 'w'), indent=1)
print(collections.Counter(c['atlasName'] for c in m['components'])); print(m['counts']); print('kept:', [(s['id'], len(s['frames'])) for s in m['sequences']])
print('light:', sorted(c['name'] for c in m['components'] if c['atlasName']=='light-and-particles'))
