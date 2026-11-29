# Reads <run>/manifest.json as tools/extract.py wrote it; rewrites each component's `atlasName` to an art group
# chosen from the sprite's name (the texture page ids `atlas`/`texture` stay, so extract.py's recut still works),
# rebuilds the frame sequences with extract.py's own add_sequences, drops numbered stills from the sequences and
# font glyphs that are not on the page, fills each skeleton's animation lengths and writes the manifest back.
import json, os, re, sys, glob, collections, importlib.util
run = sys.argv[1]
spec = importlib.util.spec_from_file_location('extract', '/home/user/Games-AI-art/tools/extract.py'); ex = importlib.util.module_from_spec(spec); spec.loader.exec_module(ex)
RULES = [
 (r'^bgNormal|^bgPatternBlink$|^progressBg', 'backgrounds'),
 (r'^startScreen', 'intro-stage'),
 (r'^character', 'conductor'),
 (r'^train|^sceneCollector|^coins1$|^coinProgress$', 'train'),
 (r'^slot|^tileGuide$|^containerGuide$|^glowSquare$|^tileOverlayGlow$|^cycleWinGlow$', 'reel-board'),
 (r'^jackpot(Grand|Major|Maxi|Mini|Minor)(Plate|Txt)$|^jackpotGradientLine$', 'jackpot-panel'),
 (r'^[jJ]ackpotSplash', 'jackpot-win'),
 (r'^spinsPlate$|^icon|^arrowCounter$|^txtCounterPlate$|^progressFrame', 'train-progress'),
 (r'^spinCounter', 'spin-counter'),
 (r'^tile[123](Outline|OutlineQ)?$', 'symbols-letters'),
 (r'^tile[4-8]($|Outline)', 'symbols-high'),
 (r'^tile9(StarF|Txt)$|^tile6Highlight', 'symbol-wild'),
 (r'^tile10|^tileCollector', 'symbol-cash-train'),
 (r'^tile11Coin$|^tileCash|^tile12Empty$', 'symbols-golden-coin'),
 (r'^tile1[3-8]Txt|^[tT]ile(17)?Jackpot', 'symbols-jackpot-coins'),
 (r'^logo', 'logo'),
 (r'^(big|mega|super)WinTxt$|^win1Coins$|^win3Rays$|^tile9StarWinTotal$', 'win-tiers'),
 (r'^bonusSplash', 'feature-splashes'),
 (r'^coinParticle|Diamond_', 'coins-and-diamonds'),
 (r'Lightning|^multiplierBackplateFx', 'lightning'),
 (r'^fireCircle|^explosionEffect|^smokeParticle$|^particleSmoke2$|^mistCloud$', 'fire-and-smoke'),
]
def group(c):
    a, n = c['page'], c['name']
    if a.startswith('main-90'):
        for pat, g in RULES:
            if re.search(pat, n): return g
        return 'light-and-particles'
    if a in ('bonusSplashTxt', 'bonusSplashLabelTxt') or re.match(r'feature\d', a): return 'feature-splashes'
    if a == 'winTotalTxt': return 'win-tiers'
    if a.startswith('progressBar'): return 'train-progress'
    if a in ('line', 'lineEnd'): return 'reel-board'
    if a == 'particleSmoke': return 'fire-and-smoke'
    if a in ('glow', 'emitter_particle', 'emitter_particleWhite', 'RGBAnoise', 'displacement', 'whiteGlowTrail'): return 'light-and-particles'
    if re.match(r'tile\d+$', a): return 'help-symbol-pictures'
    if a == 'default': return 'help-logo'
    if a.startswith('Ultra'): return a.split('.')[0]
    return a
m = json.load(open(os.path.join(run, 'manifest.json')))
# glyphs the font descriptors keep in files of their own (not on the page)
dyn = set()
for f in glob.glob(run + '/raw/*/apps/assets/main/assets/fonts-v2/*/*.json'):
    d = json.load(open(f)); img = d['meta']['image'].rsplit('.', 1)[0]
    for k, v in d['frames'].items():
        if 'file' in v: dyn.add((img, k.rsplit('.', 1)[0])); dyn.add((img, k))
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
bad = lambda i: i in ('help-symbol-pictures/tile', 'spin-counter/spinCounter', 'symbols-letters/tile', 'symbols-high/tile', 'light-and-particles/circularWhiteRays', 'train/sceneCollectorWheelBlur') or i.split('/')[0].startswith('Ultra')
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
m['regrouped'] = 'atlasName is an art group set by the analyst from the sprite names; `page` is the texture page each sprite was cut from (see the record). Numbered stills the sequence finder took for animations were taken out of the sequences, and font glyphs the descriptors keep off the page were removed.'
json.dump(m, open(os.path.join(run, 'manifest.json'), 'w'), indent=1)
print(collections.Counter(c['atlasName'] for c in m['components'])); print(m['counts']); print([(s['id'], len(s['frames'])) for s in m['sequences']])
