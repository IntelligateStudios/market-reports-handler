# Reads <run>/manifest.json as tools/extract.py wrote it; rewrites each component's `atlasName` to an art group
# (the texture page ids `atlas`/`texture` stay, so extract.py's recut still works), rebuilds the frame
# sequences with extract.py's own add_sequences, fills each skeleton's animation lengths and writes it back.
import json, os, re, sys, importlib.util
run = sys.argv[1]
spec = importlib.util.spec_from_file_location('extract', '/home/user/Games-AI-art/tools/extract.py'); ex = importlib.util.module_from_spec(spec); spec.loader.exec_module(ex)
RULES = [
 (r'^bg(Bonus|Normal|Special)$', 'backgrounds'),
 (r'^slotBg|^tile19$|^tileGuide|^glowSquare$', 'reel-board'),
 (r'^sceneCollector', 'statue-of-liberty'),
 (r'^tile[1-8](Back|Front|Highlight|Star)', 'symbols-emblems'),
 (r'^tile9', 'symbol-wild'),
 (r'^tile10|^tileCoinSide|^tileCashHighlight|^coinStar', 'symbol-golden-coin'),
 (r'^tile1[1-4]|^tileCollectorLock$', 'symbols-collectors'),
 (r'^tile1[5-8]|^tileRibbon|^tileJackpotHighlight', 'symbols-jackpot-coins'),
 (r'^jackpot\dTxt$|^jackpotOrnament$', 'jackpot-panel'),
 (r'^jackpot\dCoin$|^jackpot3Ribbon$', 'jackpot-win'),
 (r'^label|^winStar$|^winTotalFlag$|^jackpotRibbon$', 'win-tiers'),
 (r'^default', 'logo'),
 (r'^spinCounter', 'spin-counter'),
 (r'^firework|^confettiParticle|^explosionMotionLines$', 'fireworks-and-confetti'),
 (r'^anticipationSparks|^sparksExplosion', 'sparks'),
]
def group(c):
    a, n = c['page'], c['name']
    if a.startswith('main-90'):
        for pat, g in RULES:
            if re.search(pat, n): return g
        return 'light-and-particles'
    if a in ('bcSplashTxt','bcLabelTxt','bjSplashTxt','bjLabelTxt'): return 'feature-splashes'
    if a == 'winTotalTxt': return 'win-tiers'
    if a == 'winJackpotLabelTxt': return 'jackpot-win'
    if a in ('line','lineEnd'): return 'reel-board'
    if a in ('glow','glowParticleYellow','emitter_particle_white','RGBAnoise'): return 'light-and-particles'
    if re.match(r'tile\d+$', a): return 'help-symbol-pictures'
    if a == 'default': return 'help-logo'
    if a.startswith('MyriadPro'): return 'font-myriad-pro'
    return a
m = json.load(open(os.path.join(run, 'manifest.json')))
for c in m['components']:
    c.setdefault('page', c['atlasName']); c['atlasName'] = group(c); c.pop('sequence', None)
ex.add_sequences(m)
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
